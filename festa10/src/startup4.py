# stage 5 — promo-video look (INFU-RETRO 홍보영상): clinical white stage + faint grid, CHAPTER kickers,
# INFU▼RETRO wordmark; promo-style cover / solution / end; demo slide = the promo's live-demo cut, full screen.

MARK = '<img class="mki" src="media/mark-infuretro.png" alt="INFU RETRO">'

# ── cover: promo cover layout (photo fading in from the right), human-hospital copy, no badges ──
secs['s-cover'] = '''<section class="slide pcv" id="s-cover" data-sec="0" data-title="INFU RETRO — 지능형 수액 모니터링 링거 폴대">
  <div class="frame">
    <img class="cvbg" src="media/cover-fade.webp" alt="링거폴대 상단에 결합한 INFU RETRO 모듈과 수액백">
    <div class="cvl">
      <p class="cap">TEAM WON SHOT</p>
      <p class="k">링거폴대 교체 없이 활용가능한 스마트 수액 모니터링 솔루션</p>
      <h1 class="mark">''' + MARK + '''</h1>
      <p class="s">쓰던 폴대에 <b>끼우기만 하면</b>, 수액 이상을 먼저 알립니다</p>
    </div>
  </div>
  <div class="note" hidden><p>안녕하십니까, 팀 WON SHOT 대표 권용현입니다.</p><p>저희는 쓰던 링거폴대에 끼우기만 하면 수액 이상을 먼저 알려 주는 모듈, INFU RETRO를 만듭니다.</p></div>
</section>'''

# ── solution: promo "reveal" scene, simplified ──
secs['s-product'] = '''<section class="slide prv" id="s-product" data-sec="3" data-title="INFU RETRO — 쓰던 폴대에 끼우기만 하면">
  <div class="frame">
    <div class="tx">
      <p class="crumb"><b>솔루션 소개</b></p>
      <h2 class="mark">''' + MARK + '''</h2>
      <p class="s"><b>쓰던 폴대에 끼우기만 하면,</b><br>수액 이상을 먼저 알립니다</p>
      <ul>
        <li><span>01</span>갈고리 4개 · 수액백 4개 동시 측정</li>
        <li><span>02</span>줄 분리 · 소진 5초 안에 판정</li>
        <li><span>03</span>휴대폰 · 스테이션 알림 · 자동 기록</li>
        <li><span>04</span>폴대 · 수액 세트 교체 없음</li>
      </ul>
    </div>
    <figure class="rcard"><video src="media/assembly.mp4" poster="media/assembly-poster2.jpg" muted loop autoplay playsinline preload="auto" aria-label="INFU RETRO 하우징이 폴대 위에서 결합되는 3D 렌더 영상"></video><figcaption>하우징 3D 렌더</figcaption></figure>
    <p class="pg">7</p>
  </div>
  <div class="note" hidden><p>그래서 만든 것이 INFU RETRO입니다. 쓰던 링거폴대 위에 끼우기만 하면 됩니다.</p><p>갈고리 4개로 수액백 4개를 동시에 재고, 줄이 빠지거나 수액이 다 떨어지면 5초 안에 판정해 휴대폰과 스테이션에 알리고 자동으로 기록합니다. 폴대도, 수액 세트도 바꿀 필요가 없습니다.</p></div>
</section>'''

# ── demo: the promo's live-demo cut, full screen ──
secs['s-demo'] = '''<section class="slide fsv" id="s-demo" data-sec="4" data-title="실제 시연 — 결합 · 수액 · 위험 상황별 알림">
  <div class="frame">
    <video class="fs" src="media/demo-promo.mp4" poster="media/demo-promo-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="INFU RETRO 실제 시연 — 폴대에 끼우고 수액백을 걸면 측정 시작, 유속 빠름(줄 빠짐 의심) · 유속 느림(혈액 역류 위험) · 유속 정지(공기 색전 위험) 알림"></video>
    <p class="pg">8</p>
  </div>
  <div class="note" hidden><p>실제 시연입니다. 쓰던 폴대에 끼우고, 수액백을 걸면 바로 측정을 시작합니다.</p><p>조절기가 풀리거나 줄이 빠져 빨라지면 ‘유속 빠름’, 줄이 꺾이거나 막혀 느려지면 혈액 역류로 이어지기 전에 ‘유속 느림’, 수액이 떨어져 멈추면 공기가 들어가기 전에 ‘유속 정지’를 휴대폰과 스테이션에 바로 알립니다.</p><p>※ 실제 환자 대신 수액 조절기로 유속 이상을 재현했습니다. 영상 9초, 반복 재생.</p></div>
</section>'''

# ── end: promo close card ──
secs['s-end'] = '''<section class="slide pend" id="s-end" data-sec="12" data-title="폴대는 그대로, 수액은 놓치지 않게">
  <div class="frame">
    <div class="c">
      <p class="mark">''' + MARK + '''</p>
      <p class="sl">폴대는 그대로, 수액은 놓치지 않게</p>
      <p class="ty">사회적 약자도 안심할 수 있는 병상, INFUTECH가 기술로 기여하겠습니다</p>
      <p class="th">감사합니다 · TEAM WON SHOT</p>
    </div>
  </div>
  <div class="note" hidden><p>폴대는 그대로, 수액은 놓치지 않게. 팀 WON SHOT이 사회적 약자도 안심할 수 있는 병상을 만들겠습니다. 감사합니다.</p></div>
</section>'''

# ── CHAPTER kickers on every crumb ──
for sid, sec in ORDER:
    s = secs[sid]
    if sec == 13:
        s = re.sub(r'<p class="crumb"><b>부록 (A\d+)</b>', r'<p class="crumb"><span class="kk">Appendix \1</span>', s, count=1)
    else:
        s = s.replace('<p class="crumb"><b>', f'<p class="crumb"><span class="kk">Chapter {sec:02d}</span><b>', 1)
    secs[sid] = s

STARTUP_CSS += '''
/* ================= promo-video look ================= */
:root { --pv-tx: #0F1B2D; --pv-sub: #4A5568; --pv-acc: #1D4ED8; --pv-navy: #1E3A8A; --pv-cy: #0EA5C6; }
.slide { background: #EAF0F8; }
.slide:not(.dark) .frame { background:
  linear-gradient(rgba(30, 58, 138, .035) 1px, transparent 1px) 0 0 / 48px 48px,
  linear-gradient(90deg, rgba(30, 58, 138, .035) 1px, transparent 1px) 0 0 / 48px 48px,
  radial-gradient(110% 90% at 65% 30%, #FFFFFF 0%, #F6F9FD 55%, #EAF0F8 100%); }
.frame::before { display: none; }
.frame::after { content: "INFUTECH"; position: absolute; top: 54px; right: 96px; font-size: 16px; font-weight: 800; letter-spacing: .42em; color: #A3AEC4; pointer-events: none; }
.dark .frame::after { color: rgba(255, 255, 255, .45); }
.crumb { top: 52px; font-size: 20px; font-weight: 600; color: #7A8699; }
.crumb .kk { font-size: 17px; font-weight: 700; letter-spacing: .3em; text-transform: uppercase; color: var(--pv-cy); margin-right: 16px; }
.frame .crumb b, .ax .frame .crumb b, #s-a4.ax .crumb b, #s-a5.ax .crumb b, #s-cost .crumb b { padding: 0; background: none; color: var(--pv-navy); font-weight: 800; letter-spacing: .02em; margin-right: 14px; }
.dark .crumb .kk { color: #67E3F5; } .dark .frame .crumb b { color: #FFFFFF; }
.ttl::before { display: none; }
.ttl { letter-spacing: -.035em; color: var(--pv-tx); }
.ttl em { color: var(--pv-acc); }
.pg { color: #A3AEC4; }
.src { color: #7A8699; }
.mark { font-weight: 860; letter-spacing: -.045em; display: inline-flex; align-items: center; gap: .06em; line-height: 1; color: var(--pv-tx); white-space: nowrap; }
.mark .mki { display: block; height: auto; max-width: none; }
.mark svg.tri { display: inline-block; flex: none; width: .34em; height: .3em; margin: 0 .04em; transform: translateY(-.06em); }

/* cover */
.pcv .frame { background: #FFFFFF !important; }
.pcv .cvbg { position: absolute; right: 0; top: 0; width: 1140px; height: 1080px; }
.pcv .cvl { position: absolute; left: 140px; top: 0; bottom: 0; width: 1000px; display: flex; flex-direction: column; justify-content: center; z-index: 2; }
.pcv .cap { align-self: flex-start; padding: 10px 26px; border: 2px solid var(--pv-navy); border-radius: 10px; background: #FFFFFF; font-size: 26px; font-weight: 800; color: var(--pv-navy); letter-spacing: .01em; }
.pcv .k { margin-top: 48px; font-size: 32px; font-weight: 650; color: #3F4651; letter-spacing: -.02em; }
.pcv h1.mark { margin-top: 30px; font-size: 150px; } .pcv .mark .mki { width: 855px; }
.pcv .s { margin-top: 40px; font-size: 40px; font-weight: 600; color: #3F4651; letter-spacing: -.03em; }
.pcv .s b { color: var(--pv-navy); font-weight: 800; }
.pcv .tm { margin-top: 64px; display: grid; grid-template-columns: auto 1fr; gap: 12px 22px; padding: 26px 34px; border-radius: 16px; background: rgba(255, 255, 255, .88); border: 1px solid #E3E8F0; box-shadow: 0 16px 44px rgba(16, 34, 74, .08); font-size: 25px; font-weight: 550; color: #3F4651; align-self: flex-start; }
.pcv .tm dt { font-weight: 800; color: var(--pv-navy); }
.pcv .tm dd { margin: 0; }

/* solution (promo reveal) */
.prv .tx { position: absolute; left: 140px; top: 0; bottom: 0; width: 780px; display: flex; flex-direction: column; justify-content: center; }
.prv .crumb { position: static; margin-bottom: 30px; }
.prv .tx .mark { font-size: 132px; } .prv .mark .mki { width: 753px; }
.prv .s { margin-top: 52px; font-size: 40px; font-weight: 600; line-height: 1.4; color: var(--pv-sub); letter-spacing: -.03em; }
.prv .s b { color: var(--pv-tx); font-weight: 800; }
.prv ul { margin-top: 56px; display: grid; gap: 22px; }
.prv li { display: flex; align-items: center; gap: 22px; font-size: 30px; font-weight: 650; color: var(--pv-tx); letter-spacing: -.02em; }
.prv li span { flex: none; width: 48px; height: 48px; border-radius: 12px; background: var(--pv-navy); color: #FFFFFF; font-size: 19px; font-weight: 800; display: grid; place-items: center; letter-spacing: 0; }
.prv .rcard { position: absolute; left: 980px; top: 120px; width: 840px; height: 840px; border-radius: 28px; overflow: hidden; background: #6E6E6E; box-shadow: 0 30px 80px rgba(16, 34, 74, .16), 0 0 0 1px rgba(16, 34, 74, .06); }
.prv .rcard video { width: 100%; height: 100%; object-fit: cover; display: block; }
.prv .rcard figcaption { position: absolute; right: 22px; bottom: 22px; padding: 6px 16px; border-radius: 99px; background: rgba(15, 27, 45, .55); color: #FFFFFF; font-size: 18px; font-weight: 650; letter-spacing: .06em; }
.prv .frame::after { top: 54px; }
.prv .pg { right: 40px; }

/* demo: full screen */
.fsv .frame { background: #000000 !important; }
.fsv .frame::after { display: none; }
.fsv video.fs { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; object-fit: cover; display: block; }
.fsv .pg { display: none; }

/* end (promo close) */
.slide.pend .frame { background: radial-gradient(560px 300px at 50% 40%, rgba(42, 74, 176, .16), rgba(42, 74, 176, 0) 100%), linear-gradient(rgba(30, 58, 138, .035) 1px, transparent 1px) 0 0 / 48px 48px, linear-gradient(90deg, rgba(30, 58, 138, .035) 1px, transparent 1px) 0 0 / 48px 48px, radial-gradient(110% 90% at 65% 30%, #FFFFFF 0%, #F6F9FD 55%, #EAF0F8 100%); }
.pend .c { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
.pend .c .mark { font-size: 176px; } .pend .mark .mki { width: 1000px; }
.pend .sl { margin-top: 44px; font-size: 52px; font-weight: 750; letter-spacing: -.035em; color: var(--pv-tx); }
.pend .ty { margin-top: 26px; font-size: 27px; font-weight: 550; color: var(--pv-sub); }
.pend .th { margin-top: 70px; padding: 14px 34px; border-radius: 99px; background: var(--pv-navy); color: #FFFFFF; font-size: 26px; font-weight: 750; letter-spacing: .02em; }
.pend .frame::after { top: auto; bottom: 64px; right: 50%; transform: translateX(calc(50% + .21em)); }
'''

# 팀장 → 대표 (whole deck)
for sid in secs:
    secs[sid] = secs[sid].replace('팀장 · 대표', '대표').replace('팀장', '대표')
