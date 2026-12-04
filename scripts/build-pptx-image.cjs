#!/usr/bin/env node
// Image-type PPTX: every slide is one full-resolution picture of the HTML slide (nothing can reflow or swap fonts),
// with the slide's videos placed on top at their exact position, muted, auto-playing and looping.
// Speaker notes carry over. Usage: node scripts/build-pptx-image.cjs <deck dir> <out.pptx>
'use strict';
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = require('playwright');
const PptxGenJS = require('pptxgenjs');
const sharp = require('sharp');
const JSZip = require('jszip');

const DECK = path.resolve(process.argv[2] || '.');
const OUT = path.resolve(process.argv[3] || path.join(DECK, 'export', 'deck_image.pptx'));
const BW = 1920, BH = 1080, SCALE = 2, PX = 13.333 / BW;

const MIME = { '.html': 'text/html; charset=utf-8', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.mp4': 'video/mp4', '.woff2': 'font/woff2' };
function serve(dir) {
  return new Promise(resolve => {
    const srv = http.createServer((req, res) => {
      let p = decodeURIComponent(req.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html';
      const file = path.join(dir, path.normalize(p));
      if (!file.startsWith(dir) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); return res.end(); }
      const size = fs.statSync(file).size, type = MIME[path.extname(file)] || 'application/octet-stream';
      const m = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
      if (m) { const s = m[1] ? +m[1] : 0, e = m[2] ? +m[2] : size - 1;
        res.writeHead(206, { 'Content-Type': type, 'Content-Range': `bytes ${s}-${e}/${size}`, 'Content-Length': e - s + 1, 'Accept-Ranges': 'bytes' });
        return fs.createReadStream(file, { start: s, end: e }).pipe(res); }
      res.writeHead(200, { 'Content-Type': type, 'Content-Length': size, 'Accept-Ranges': 'bytes' }); fs.createReadStream(file).pipe(res);
    });
    srv.listen(0, '127.0.0.1', () => resolve(srv));
  });
}

// video boxes: the picture's own rectangle inside the element (object-fit), clipped by any overflow:hidden parent
function videoBoxes(id) {
  const sec = document.getElementById(id), fr = sec.querySelector('.frame').getBoundingClientRect();
  return [...sec.querySelectorAll('.frame video')].map(v => {
    const r = v.getBoundingClientRect(), cs = getComputedStyle(v);
    const vw = v.videoWidth || 16, vh = v.videoHeight || 9;
    let x = r.left, y = r.top, w = r.width, h = r.height;
    const k = cs.objectFit === 'cover' ? Math.max(w / vw, h / vh) : cs.objectFit === 'fill' ? null : Math.min(w / vw, h / vh);
    if (k) { const nw = vw * k, nh = vh * k; x += (w - nw) / 2; y += (h - nh) / 2; w = nw; h = nh; }
    let c = { left: -1e9, top: -1e9, right: 1e9, bottom: 1e9 };
    for (let e = v.parentElement; e && e !== sec; e = e.parentElement) if (getComputedStyle(e).overflow === 'hidden') { c = e.getBoundingClientRect(); break; }
    const L = Math.max(x, c.left), T = Math.max(y, c.top), R = Math.min(x + w, c.right), B = Math.min(y + h, c.bottom);
    return { src: v.getAttribute('src'), poster: v.getAttribute('poster'), loop: v.loop, x: L - fr.left, y: T - fr.top, w: R - L, h: B - T,
      crop: { l: (L - x) / w, t: (T - y) / h, r: (x + w - R) / w, b: (y + h - B) / h } };
  });
}


// elements painted over a video (caption chips): marked so they can be captured as a transparent layer above the video
function markOverlays(id) {
  const sec = document.getElementById(id); let n = 0;
  const vids = [...sec.querySelectorAll('.frame video')].map(v => ({ v, r: v.getBoundingClientRect() }));
  for (const el of sec.querySelectorAll('.frame *')) {
    if (el.tagName === 'VIDEO' || el.closest('.note') || !el.getBoundingClientRect().width) continue;
    const pos = getComputedStyle(el).position; if (pos !== 'absolute' && pos !== 'fixed') continue;
    const r = el.getBoundingClientRect();
    const hit = vids.some(({ v, r: q }) => !el.contains(v) && r.left < q.right && r.right > q.left && r.top < q.bottom && r.bottom > q.top && r.width < q.width * .9);
    if (hit) { el.setAttribute('data-ovl', ''); n++; }
  }
  return n;
}
const ISO = `*{visibility:hidden !important;transition:none !important;animation:none !important} html,body,.slide,.frame{background:transparent !important;box-shadow:none !important} [data-ovl],[data-ovl] *{visibility:visible !important}`;

// unique shape ids + crop + "play automatically, muted, loop" timing for each video
async function finish(file, media, fades = []) {
  const zip = await JSZip.loadAsync(fs.readFileSync(file));
  const bySlide = new Map(); media.forEach(m => bySlide.set(m.slide, [...(bySlide.get(m.slide) || []), m]));
  for (const name of Object.keys(zip.files).filter(n => /^ppt\/slides\/slide\d+\.xml$/.test(n))) {
    const n = +/slide(\d+)\.xml$/.exec(name)[1];
    let xml = await zip.file(name).async('string');
    let next = 2; const mediaIds = [];
    xml = xml.replace(/<p:cNvPr id="\d+" name="([^"]*)"/g, (m, nm) => { const id = next++; if (/^Media \d+$/.test(nm)) mediaIds.push(id); return `<p:cNvPr id="${id}" name="${nm}"`; });
    if (fades.includes(n) && !xml.includes('<p:transition')) xml = xml.replace('</p:clrMapOvr>', '</p:clrMapOvr><p:transition spd="med"><p:fade/></p:transition>');
    const list = bySlide.get(n) || [];
    if (list.length) {
      let mi = 0;
      xml = xml.replace(/<p:pic>[\s\S]*?<\/p:pic>/g, pic => {
        if (!/name="Media \d+"/.test(pic)) return pic; const c = (list[mi++] || {}).crop; if (!c) return pic;
        const f = v => Math.max(0, Math.round(v * 100000));
        if (!(f(c.l) || f(c.t) || f(c.r) || f(c.b))) return pic;
        const rect = `<a:srcRect l="${f(c.l)}" t="${f(c.t)}" r="${f(c.r)}" b="${f(c.b)}"/>`;
        if (/<a:srcRect\b[^>]*\/>/.test(pic)) return pic.replace(/<a:srcRect\b[^>]*\/>/, rect);   // one srcRect per picture
        return pic.replace(/(<a:blip [^>]*?(?:\/>|>[\s\S]*?<\/a:blip>))/, `$1${rect}`);
      });
      let id = 3; const grp = id++, sub = id++;
      const calls = mediaIds.map(spid => `<p:par><p:cTn id="${id++}" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="withEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="${id++}" dur="1" fill="hold"/><p:tgtEl><p:spTgt spid="${spid}"/></p:tgtEl></p:cBhvr></p:cmd></p:childTnLst></p:cTn></p:par>`).join('');
      const nodes = mediaIds.map((spid, i) => `<p:video><p:cMediaNode vol="80000" mute="1"><p:cTn id="${id++}" fill="hold" display="0"${list[i] && list[i].loop ? ' repeatCount="indefinite"' : ''}><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:endCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst></p:cTn><p:tgtEl><p:spTgt spid="${spid}"/></p:tgtEl></p:cMediaNode></p:video>`).join('');
      const timing = `<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par><p:cTn id="${grp}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst><p:par><p:cTn id="${sub}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>${calls}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>${nodes}</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>`;
      xml = xml.replace('</p:sld>', timing + '</p:sld>');
    }
    zip.file(name, xml);
  }
  for (const name of Object.keys(zip.files).filter(n => /^ppt\/notesSlides\/notesSlide\d+\.xml$/.test(n))) {
    const xml = await zip.file(name).async('string');
    zip.file(name, xml.replace(/lang="en-US"/g, 'lang="ko-KR" altLang="en-US"').replace(/<a:t>([^<]*)<\/a:t>/g, (m, t) => m.includes('\n') ? '<a:t>' + t.split('\n').join('</a:t></a:r><a:br/><a:r><a:rPr lang="ko-KR" dirty="0"/><a:t>') + '</a:t>' : m));
  }
  fs.writeFileSync(file, await zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE', compressionOptions: { level: 6 } }));
}

(async () => {
  const html = fs.readFileSync(path.join(DECK, 'index.html'), 'utf8');
  const SECTIONS = JSON.parse(/const SECTIONS = (\[[^\]]*\])/.exec(html)[1].replace(/'/g, '"'));
  const APPX = +(/const APPX = (\d+)/.exec(html) || [0, SECTIONS.length - 1])[1];
  const srv = await serve(DECK);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ viewport: { width: BW, height: BH }, deviceScaleFactor: SCALE })).newPage();
  await page.goto(`http://127.0.0.1:${srv.address().port}/`, { waitUntil: 'load' }); await page.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => {}); // a long looping video can keep its request open
  await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(800);
  const slides = await page.evaluate(() => [...document.querySelectorAll('.slide')].map(s => ({ id: s.id, title: s.dataset.title, sec: +s.dataset.sec, time: s.dataset.time || '',
    note: [...s.querySelectorAll('.note p')].map(p => p.textContent.trim()).join('\n') })));
  const mainCount = slides.filter(s => s.sec !== APPX).length;
  const META = n => (new RegExp('<meta name="pptx-' + n + '" content="([^"]*)"').exec(html) || [])[1];
  const pres = new PptxGenJS(); pres.layout = 'LAYOUT_WIDE';
  pres.title = (/<title>([^<]*)<\/title>/.exec(html) || [])[1] || 'deck'; pres.author = META('author') || 'WON SHOT'; pres.company = pres.author;
  const media = []; let section = ''; let pi = 0; const fades = [];
  for (const [k, s] of slides.entries()) {
    await page.evaluate(id => { location.hash = id; }, s.id);
    await page.waitForTimeout(2400);                                   // entrance animations settle
    const NS = await page.evaluate(id => +document.getElementById(id).dataset.steps || 0, s.id);   // step build → one slide per step
    for (let step = NS ? 1 : 0; step <= NS; step++) {
    if (step) { await page.evaluate(([id, n]) => setStep(document.getElementById(id), n), [s.id, step]); await page.waitForTimeout(1000); }
    pi++; if (step > 1) fades.push(pi);
    await page.evaluate(() => { document.querySelector('#chrome')?.classList.add('idle');
      document.querySelectorAll('video').forEach(v => { v.pause(); try { v.currentTime = 0; } catch {} }); });
    await page.waitForTimeout(300);
    const box = await page.evaluate(id => { const r = document.querySelector('#' + CSS.escape(id) + ' .frame').getBoundingClientRect(); return { x: r.left, y: r.top, width: r.width, height: r.height }; }, s.id);
    const shot = await page.screenshot({ type: 'png', clip: box });
    const jpg = await sharp(shot).resize(BW * SCALE, BH * SCALE).jpeg({ quality: 92, mozjpeg: true, chromaSubsampling: '4:4:4' }).toBuffer();
    const vids = await page.evaluate(videoBoxes, s.id);

    const title = (s.sec >= 1 && s.sec < APPX - 1 ? String(s.sec).padStart(2, '0') + ' ' : '') + SECTIONS[s.sec];
    if (title !== section) { pres.addSection({ title }); section = title; }
    const slide = pres.addSlide({ sectionTitle: title });
    slide.background = { data: 'image/jpeg;base64,' + jpg.toString('base64') };
    for (const v of vids) {
      // cover frame = the slide picture's own pixels at the video's spot, so the slide looks identical before playback starts
      const cover = v.poster && fs.existsSync(path.join(DECK, v.poster))   // the poster: a real frame (a first frame can be a fade from black); full frame because a crop applies to the cover too
        ? await sharp(path.join(DECK, v.poster)).png().toBuffer()
        : await sharp(jpg).extract({ left: Math.round(v.x * SCALE), top: Math.round(v.y * SCALE), width: Math.round(v.w * SCALE), height: Math.round(v.h * SCALE) }).png().toBuffer();
      slide.addMedia({ type: 'video', path: path.join(DECK, v.src), cover: 'image/png;base64,' + cover.toString('base64'), x: v.x * PX, y: v.y * PX, w: v.w * PX, h: v.h * PX });
      media.push({ slide: pi, loop: v.loop, crop: v.crop });
    }
    if (vids.length && await page.evaluate(markOverlays, s.id)) {
      const st = await page.addStyleTag({ content: ISO }); await page.waitForTimeout(120);
      const png = await page.screenshot({ type: 'png', omitBackground: true, clip: box });
      await st.evaluate(n => n.remove()); await page.evaluate(() => document.querySelectorAll('[data-ovl]').forEach(e => e.removeAttribute('data-ovl')));
      const trimmed = await sharp(png).resize(BW * SCALE, BH * SCALE).png().toBuffer();
      slide.addImage({ data: 'image/png;base64,' + trimmed.toString('base64'), x: 0, y: 0, w: BW * PX, h: BH * PX });
      console.log('   + 영상 위 캡션 레이어');
    }
    const label = s.sec === APPX ? `부록 A${k - mainCount + 1}` : `${k + 1} / ${mainCount}`;
    slide.addNotes(step > 1 ? `${label} · 단계 ${step}/${NS} (이어서 말하기 · 클릭하면 다음 단계)` : `${label}${s.time ? ` · 대본 약 ${s.time}초` : ''}${NS ? ` · 단계 ${NS}개(클릭마다 하나씩)` : ''}\n${s.note}`);
    console.log(`${String(k + 1).padStart(2)} ${s.id.padEnd(13)}${step ? ' · 단계 ' + step + '/' + NS : ''}${vids.length ? ' · 영상 ' + vids.map(v => path.basename(v.src)).join(', ') : ''}`);
    }
  }
  await browser.close(); srv.close();
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  await pres.writeFile({ fileName: OUT });
  await finish(OUT, media, fades);
  console.log(`${OUT} · ${pi}장 · 영상 ${media.length}개 · ${(fs.statSync(OUT).size / 1048576).toFixed(1)} MB`);
})().catch(e => { console.error(e); process.exit(1); });
