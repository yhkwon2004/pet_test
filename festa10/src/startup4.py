# stage 5 — promo-video look (INFU-RETRO 홍보영상): clinical white stage + faint grid, CHAPTER kickers,
# INFU▼RETRO wordmark; promo-style cover / solution / end; demo slide = the promo's live-demo cut, full screen.

MARK = '<img class="mki" src="media/mark-infuretro.png" alt="INFU RETRO">'


# ── appendix → main flow (the talk ran ~8 min; these five fill it to 10) ──
to_main('s-a2', '시장 · 비즈니스 모델', '적용 범위 · 인퓨전 펌프와의 관계', keep_ax=True)
to_main('s-cost', '시장 · 비즈니스 모델', '단위 경제성 · 제작비 · 유통 마진', keep_ax=True)
to_main('s-bm', '시장 · 비즈니스 모델', '구독 요금 구조', keep_ax=True)
to_main('s-why', '기대효과', '간호사가 써야 하는 이유 · 사용 전 vs 사용 후', keep_ax=True)
to_main('s-a3', '팀 소개', '팀원 역할 · 협력 관계도', keep_ax=True)
for sid, t in [('s-why', '간호사에게는 시간을, 병원에는 사고 비용 절감을'), ('s-a2', '인퓨전 펌프를 대체하지 않고, 펌프가 닿지 않는 병상을 채웁니다'),
               ('s-a3', '개발 · 의료 실증 · 유통이 한 흐름으로 협력합니다'), ('s-bm', '구독 관리로 매달 수익을 만듭니다'), ('s-cost', '판매가 25만 원 중 17만 원이 남습니다')]:
    secs[sid] = re.sub(r'data-title="[^"]*"', f'data-title="{t}"', secs[sid], count=1)
set_note('s-a2', '그렇다면 인퓨전 펌프가 있는데 왜 필요할까요? 저희는 펌프를 대체하지 않습니다.',
         '펌프는 대당 100만 원 안팎이라 정밀 투여가 꼭 필요한 병상에만 쓰이고, 나머지 대부분의 병상은 간호사가 눈으로 확인합니다. INFU RETRO는 유량을 제어하지 않고 감시와 알림만 하는 25만 원 모듈로, 펌프가 닿지 않는 그 나머지 병상을 채웁니다.')
set_note('s-cost', '판매가 25만 원이 어떻게 나뉘는지 보겠습니다. 만 대 생산 기준으로 하드웨어 · 조립 · 검수 · 포장까지 제조 원가가 3만 5천 원, 인증비 배분과 클라우드, A/S 충당금이 2만 원, 물류와 유통 수수료가 2만 5천 원입니다.',
         '모두 더해 대당 8만 원이고, 25만 원 중 17만 원, 68퍼센트가 남습니다. 유통사는 수수료로 판로를 열고, 저희는 원가를 회수한 뒤 병상마다 구독 매출을 쌓습니다.')
set_note('s-bm', '그리고 한 번 팔고 끝나는 구조가 아닙니다. 병원은 모듈을 설치한 뒤 병상당 월 관리비를 내고, 유지보수와 A/S, 교체까지 받습니다.',
         '여기에 스테이션 대시보드와 앱을 묶은 관제 SaaS, 공공 사업과 수액 데이터 사업으로 넓혀 갑니다. 병원은 초기 부담을 덜고, 저희는 매달 반복 매출을 쌓습니다.')
set_note('s-why', '도입하면 현장은 무엇이 달라질까요? 지금은 순회 때마다 병상을 돌며 눈으로 확인하고, 순회 사이 10분에서 30분은 공백입니다. INFU RETRO를 쓰면 스테이션에서 전 병상을 보고, 이상은 평균 2.3초 안에 알림으로 받습니다.',
         '수액 병상 20개를 30분마다 확인한다고 가정하면 한 근무에 약 107분이 확인에 들지만, 교체와 알림 때만 가면 약 13분이면 됩니다. 사고가 나면 재원일수가 약 2.8배 늘고, 의료분쟁 배상은 1건 평균 891만 원으로 모듈 약 35병상 값입니다.')
set_note('s-a3', '저희는 혼자 움직이지 않습니다. 원광대 간호학과가 현장 문제와 임상 피드백을, 저희 개발팀이 제품을, 의료기기 유통 지원 업체가 판로를 맡습니다.',
         '개발부터 의료 실증, 유통까지 한 흐름으로 이어지고, 유통 업체와는 5천만 원 규모의 구매의향 협약도 맺었습니다.')

ORDER = [('s-cover', 0), ('s-nurse', 1), ('s-safety', 1), ('s-gap', 1), ('s-limits', 2), ('s-interview', 2),
         ('s-product', 3), ('s-demo', 4), ('s-pcb', 5), ('s-a4', 5), ('s-a5', 5), ('s-paper', 6), ('s-proof', 6),
         ('s-market', 7), ('s-a2', 7), ('s-price', 7), ('s-bmcost', 7), ('s-cost', 7), ('s-bm', 7),
         ('s-deal', 8), ('s-road', 9), ('s-why', 10), ('s-impact', 10), ('s-team', 11), ('s-a3', 11), ('s-end', 12)]
TIMES = {'s-cover': 10, 's-nurse': 20, 's-safety': 20, 's-gap': 32, 's-limits': 24, 's-interview': 18, 's-product': 16, 's-demo': 22,
         's-pcb': 20, 's-a4': 28, 's-a5': 26, 's-paper': 30, 's-proof': 28, 's-market': 26, 's-a2': 24, 's-price': 28, 's-bmcost': 30,
         's-cost': 26, 's-bm': 20, 's-deal': 26, 's-road': 20, 's-why': 28, 's-impact': 20, 's-team': 30, 's-a3': 20, 's-end': 8}
assert sum(TIMES.values()) == 600 and len(ORDER) == len(TIMES)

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


SECNAME = {1: '문제 배경', 2: '기존 장비의 한계', 3: '솔루션 소개', 4: '제품 시연', 5: '기술 소개', 6: '검증 · 성과',
           7: '시장 · 비즈니스 모델', 8: 'MOU · LOI', 9: '진입 계획', 10: '기대효과', 11: '팀 소개'}
for sid, sec in ORDER:
    if sec in SECNAME:
        secs[sid] = re.sub(r'<p class="crumb"><b>[^<]*</b>', f'<p class="crumb"><b>{SECNAME[sec]}</b>', secs[sid], count=1)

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

STARTUP_CSS += """
/* appendix pages promoted to the main flow — fill the frame */
#s-a3 .body { justify-content: space-between; gap: 22px; bottom: 100px; }
#s-a3 .a3s ul { gap: 14px; }
#s-a3 .a3g { flex: 1; min-height: 0; align-items: stretch; }
#s-a3 .a3s, #s-a3 .a3m { height: auto; }
#s-a3 .a3x { align-self: center; }
#s-a3 .a3s ul { flex: 1; justify-content: space-evenly; }
#s-a3 .a3m .mm { flex: 1; }
#s-a3 .a3m .mm > div { align-content: center; }
#s-bm .s15t { height: 136px; }
#s-bm .s15t .o b { font-size: 34px; } #s-bm .s15t .n b { font-size: 36px; }
#s-bm .s15c { height: 460px; margin-top: 34px; }
#s-bm .s15c .bd { gap: 20px; }
#s-bm .s15c .h { padding: 24px 28px; } #s-bm .s15c .h b { font-size: 30px; }
#s-bm .s15c .bd .k { font-size: 32px; }
#s-bm .s15c .bd li { font-size: 28px; }
#s-bm .s15c .bd li::before { top: 15px; }
#s-bm .s15-q { margin-top: 34px; }
"""

for sid, t in [('s-a4', '핵심 알고리즘 — 칼만 필터 + 4×4 패턴 이미지 + 경량 2D CNN'), ('s-a5', '수액 이상 탐지 — 유형 구분과 스테이션 알림')]:
    secs[sid] = re.sub(r'data-title="[^"]*"', f'data-title="{t}"', secs[sid], count=1)

# ───────── design polish pass: one title line, one pill style, fuller layouts ─────────
STARTUP_CSS += """
/* 1. same title baseline on every content slide (main + promoted appendix) */
.ttl, .ax .ttl { top: 104px; }
.axk { top: 182px; }
.ax .body { top: 240px; }

/* 2. one takeaway-pill style (promo navy) */
.pill-o, .pill-n { height: 76px; line-height: 76px; border: 0; border-radius: 99px; background: linear-gradient(90deg, #13307E, #1E3A8A 55%, #1D4ED8); color: #FFFFFF; font-size: 27px; font-weight: 700; letter-spacing: -.01em; box-shadow: 0 14px 30px rgba(17, 40, 110, .22); }
.pill-o em, .pill-n em, .pill-o b, .pill-n b { font-style: normal; color: #7FE6F5; }

/* 3. cards — one radius / border / shadow */
.card { border-radius: 22px; border-color: #DCE4F2; box-shadow: 0 16px 40px rgba(15, 35, 90, .07); }
.ncard { border-radius: 22px; }

/* 4. fill the frame — slides that ended ~100px short */
#s-nurse .s2 { height: 640px; }
#s-nurse .s2 .big { font-size: 230px; }
#s-nurse .s2 .bar { height: 88px; }
#s-safety .s3 { height: 652px; }
#s-gap .s4tl { height: 160px; }
#s-gap .s4c { height: 470px; }
#s-gap .s4c .ph { height: 168px; }
#s-limits .s8 { height: 640px; }
#s-limits .s8 .it b { font-size: 30px; } #s-limits .s8 .it span { font-size: 22px; }
#s-market .s14 { height: 740px; }
#s-road .rd10 { height: 660px; }

/* 5. s-proof — wider video column so the broadcast subtitles are not cropped */
#s-proof .pf9 { grid-template-columns: 1.22fr .95fr 1.03fr; }
#s-proof .pf9 .c3 video { object-position: 50% 50%; }

/* 6. s-impact — taller photos, SDG strip as a card band */
#s-impact .s17 { height: 640px; }
#s-impact .s17 .c .ph { height: 300px; }
#s-impact .s17 .c .no { top: 268px; }
#s-impact .s17 .c .tx { padding: 48px 34px 28px; gap: 10px; }
#s-impact .s17 .c p { font-size: 22px; line-height: 1.55; }
#s-impact .sdg { bottom: 66px; padding: 14px 22px; border-radius: 18px; background: #FFFFFF; border: 1.5px solid #DCE4F2; box-shadow: 0 12px 30px rgba(15, 35, 90, .06); justify-content: space-between; }

/* 7. s-cost — right-bottom card reads as a callout */
#s-cost .ct9 .be { border-left: 8px solid #0EA5C6; padding: 26px 34px; justify-content: center; }
#s-cost .ct9 .be .h { font-size: 22px; font-weight: 800; color: #0EA5C6; letter-spacing: .02em; }
#s-cost .ct9 .be .t { font-size: 32px; font-weight: 800; }
#s-cost .ct9 .be .s { font-size: 20px; }
"""
STARTUP_CSS += """
#s-a2 .a2k { background: linear-gradient(90deg, #13307E, #1E3A8A 55%, #1D4ED8); box-shadow: 0 14px 30px rgba(17, 40, 110, .22); }
#s-a2 .a2k b { color: #7FE6F5; }
"""
