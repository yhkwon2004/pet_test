# Stage 6 (exec'd after startup4.py)
# - subscription / before-after / team-roles slides back to the appendix (A1–A3)
# - algorithm slide = new 4×4 process video · anomaly slide with fewer words · no sources on both
# - new: nursing-school experiment data (2,000 h · 250 field checks) · competitor comparison table
# - awards split into three one-visual slides · price without the 300-bed example
# - business slide shows the relationship diagram only · unit-economics slide regrouped into one bar + four cards

def kick(sid, kicker, b, sub):
    secs[sid] = re.sub(r'<p class="crumb">.*?</p>', f'<p class="crumb"><span class="kk">{kicker}</span><b>{b}</b>{sub}</p>', secs[sid], count=1, flags=re.S)

def drop_src(sid):
    secs[sid] = re.sub(r'\s*<p class="src">.*?</p>', '', secs[sid], count=1, flags=re.S)

# ── appendix A1–A3 ──
for sid, k, t in [('s-bm', 'A1', '구독 요금 구조'), ('s-why', 'A2', '간호사가 써야 하는 이유 · 사용 전 vs 사용 후'), ('s-a3', 'A3', '팀원 역할 · 협력 관계도')]:
    kick(sid, f'Appendix {k}', '부록', t)
    secs[sid] = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda m, k=k: f'<p class="pg"{m.group(1)}>{k}</p>', secs[sid], count=1)
    if 'class="slide ax"' not in secs[sid]:
        secs[sid] = secs[sid].replace('class="slide"', 'class="slide ax"', 1)

# ── 10 · algorithm: the 4×4 process as a video ──
secs['s-a4'] = '''<section class="slide" id="s-a4" data-sec="5" data-title="핵심 알고리즘 — 무게 신호를 4×4 그림으로, 경량 CNN이 판별">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 05</span><b>기술 소개</b>핵심 알고리즘 · 4×4 상태 패턴 + 경량 CNN</p>
    <h2 class="ttl">무게 신호를 <em>4×4 그림</em>으로 바꿔 경량 CNN이 판별합니다</h2>
    <div class="al10">
      <figure class="vd"><video src="media/algo-4x4.mp4" poster="media/algo-4x4-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="알고리즘 과정 영상 — 1초마다 잰 무게를 칼만 필터로 거른 뒤 느림 −1 · 정상 0 · 빠름 +1로 바꾸고, 최근 16초를 4×4 그림으로 쌓아 경량 2D CNN이 정상 · 급속 · 폐색을 판별"></video></figure>
      <div class="kp">
        <div class="ncard"><span>모의 데이터 검증 정확도</span><b>97.3<small>%</small></b></div>
        <div class="card"><span>판별 시간</span><b>5<small>초 이내</small></b></div>
        <div class="card"><span>모델 크기</span><b>659<small>개</small></b><i>파라미터 · 약 10KB</i></div>
        <div class="card"><span>실행 위치</span><b class="s">ESP32 칩</b><i>서버 없이 기기 안에서 추론</i></div>
      </div>
    </div>
    <p class="pg">10</p>
  </div>
  <div class="note" hidden><p>핵심 알고리즘을 영상으로 보겠습니다. 로드셀이 1초마다 무게를 재고, 칼만 필터로 흔들림을 걸러 냅니다. 무게가 줄어드는 속도를 평소와 비교해 느림은 −1, 정상은 0, 빠름은 +1로 바꿉니다.</p><p>최근 16초를 4×4 그림으로 쌓으면 순간 노이즈는 고립된 한 칸, 지속 이상은 뭉친 덩어리로 보입니다. 파라미터 659개짜리 경량 CNN이 이 모양을 보고 정상, 급속, 폐색을 5초 안에 판별하고, 칩 안에서 바로 알림을 보냅니다.</p></div>
</section>'''

# ── 11 · anomaly types: icons + dashboard, few words ──
_a5 = secs['s-a5']
_ic = [m.group(1) for m in re.finditer(r'<li><i>(<svg.*?</svg>)</i>', _a5, re.S)]
_ty = [('투여 중단', '막힘 · 꺾임'), ('급속 감소', '조절기 풀림 · 줄 빠짐'), ('역류 · 외력', '무게 역증가'), ('잔량 부족', '50 mL 이하'), ('폴대 전도', '넘어짐 · 충격'), ('기기 오프라인', '신호 끊김')]
_tiles = ''.join(f'<li><i>{_ic[i]}</i><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(_ty))
secs['s-a5'] = f'''<section class="slide" id="s-a5" data-sec="5" data-title="수액 이상 탐지 — 유형 구분과 스테이션 알림">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 05</span><b>기술 소개</b>수액 이상 탐지 · 이상 유형 구분 · 스테이션 알림</p>
    <h2 class="ttl">느림 · 빠름을 넘어 <em>무슨 이상인지</em> 구분해 알립니다</h2>
    <div class="ty11">
      <div class="lt">
        <ul>{_tiles}</ul>
        <div class="st"><div><b>2.3<small>초</small></b><span>평균 감지</span></div><div><b>2.9<small>%</small></b><span>위양성</span></div><div><b>1.3<small>%</small></b><span>위음성</span></div></div>
      </div>
      <div class="rt">
        <div class="fl"><span>병상 모듈</span><i>→</i><span>서버</span><i>→</i><span class="on">간호사 스테이션 · 보호자 앱</span></div>
        <figure class="card ds"><img src="media/dash.webp" alt="간호사 스테이션 대시보드 — 병실·병상별 잔량·유속·종료 예상 시각과 실시간 알림, 보호자 앱 화면"><figcaption>어느 병실 · 몇 번 병상 · 어떤 이상인지 바로 표시</figcaption></figure>
      </div>
    </div>
    <p class="pg">11</p>
  </div>
  <div class="note" hidden><p>그래서 느리다, 빠르다가 아니라 무슨 이상인지를 구분합니다. 투여 중단, 급속 감소, 역류와 외력, 잔량 부족, 폴대 전도, 기기 오프라인까지 여섯 가지입니다.</p><p>어느 병실 몇 번 병상인지 스테이션과 보호자 앱에 바로 뜨고, 시제품 실험에서 평균 2.3초 만에 감지했습니다.</p></div>
</section>'''

# ── new · experiment data with the nursing school ──
_I = {
 'vein': '<svg viewBox="0 0 48 48"><path d="M10 38c6-4 8-10 14-14s12-4 16-12"/><path d="M30 8l10 10"/><path d="M33 11l-9 9"/><path d="M22 22l4 4"/><circle cx="14" cy="34" r="3"/></svg>',
 'clock': '<svg viewBox="0 0 48 48"><circle cx="24" cy="26" r="16"/><path d="M24 17v9l6 4"/><path d="M18 5h12"/><path d="M24 5v5"/></svg>',
 'flask': '<svg viewBox="0 0 48 48"><path d="M14 6h8M17 6v12L8 38a4 4 0 0 0 4 5h10"/><path d="M28 6h10M33 6v12l9 20a4 4 0 0 1-4 5H28"/><path d="M12 30h8M30 30h8"/></svg>',
 'check': '<svg viewBox="0 0 48 48"><rect x="10" y="8" width="28" height="34" rx="4"/><path d="M18 8V5h12v3"/><path d="M17 26l5 5 9-10"/></svg>',
}
secs['s-exp'] = f'''<section class="slide" id="s-exp" data-sec="6" data-title="간호학과와 함께 만든 데이터 — 2,000시간 학습 · 250회 현장 검증">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 06</span><b>검증 · 성과</b>간호학과 협력 실험 · 학습 데이터 · 현장 검증</p>
    <h2 class="ttl">간호학과와 함께 <em>2,000시간</em> 학습하고, <em>250회</em> 현장 검증했습니다</h2>
    <div class="ex12">
      <ol class="pp">
        <li><i>{_I['vein']}</i><p class="n">01 · 간호학과 모형</p><b>혈관 삽입 모의 환경</b><span>실제 투여와 같은 조건으로 데이터 구축</span></li>
        <li><i>{_I['clock']}</i><p class="n">02 · 학습</p><b>2,000시간 + 강화학습</b><span>가상 환경 강화학습으로 데이터 축적</span></li>
        <li><i>{_I['flask']}</i><p class="n">03 · 용액 검증</p><b>물성이 다른 용액</b><span>순수 무게 기반 낙하 데이터 검증</span></li>
        <li><i>{_I['check']}</i><p class="n">04 · 현장 테스트</p><b>동물병원 250회 검증</b><span>실제 병상 환경에서 반복 검증</span></li>
      </ol>
      <div class="kpi">
        <div class="card"><b>2,000<small>시간</small></b><span>모의 데이터 학습</span></div>
        <div class="card"><b>250<small>회</small></b><span>현장 데이터 검증</span></div>
        <div class="ncard hl"><div><p class="k">현장 성과</p><p class="t">수의사 순회가 끝난 뒤<br><em>줄 빠짐을 먼저 발견</em></p><p class="s">사람이 없는 시간, 모듈이 먼저 감지</p></div><img src="media/mod-mounted.webp" alt="링거폴대 상단에 결합한 INFU RETRO 모듈과 수액백"></div>
      </div>
    </div>
    <p class="pg">12</p>
  </div>
  <div class="note" hidden><p>이 알고리즘은 간호학과와 함께 만든 데이터로 학습했습니다. 간호학과 모형에 혈관을 삽입해 실제와 같은 투여 환경을 만들고, 모의 데이터를 구축해 2,000시간을 학습했고, 가상 환경 강화학습으로 데이터를 더 쌓았습니다.</p><p>물성이 다른 용액으로도 학습해 순수하게 무게만으로 수액 낙하를 검증했습니다. 동물병원 현장 테스트에서 250회 검증했고, 수의사 순회가 끝난 뒤 줄이 빠진 상황을 실제로 찾아내는 성과도 거뒀습니다.</p></div>
</section>'''

# ── awards split into three ──
secs['s-proof'] = '''<section class="slide" id="s-proof" data-sec="6" data-title="성과 ① — 산업통상부장관상 최우수상">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 06</span><b>검증 · 성과</b>정부 포상</p>
    <h2 class="ttl">산업통상부장관상 <em>최우수상</em> — 전국 73개 대학 149팀 중 공동 2위</h2>
    <div class="pa14">
      <figure class="card"><img src="media/award-newturn.webp" alt="청년 뉴턴 2026 창의적종합설계경진대회 산업통상부장관상 최우수상 시상식"><figcaption>시상식 · 2026.11.19</figcaption></figure>
      <figure class="card"><img src="media/booth-newturn.webp" alt="청년 뉴턴 2026 인퓨테크 전시 부스 — 지능형 수액 모니터링 링거 폴대"><figcaption>전시 부스 · INFUTECH</figcaption></figure>
    </div>
    <p class="pill-n pa14-q">청년 뉴턴 2026 창의적종합설계경진대회 · <em>산업통상부장관상 최우수상</em></p>
    <p class="src">출처: 산업통상부 「청년 뉴턴(NEW:TURN) 2026」(2026.11.19)</p>
    <p class="pg">14</p>
  </div>
  <div class="note" hidden><p>성과입니다. 전국 73개 대학 149팀이 겨룬 청년 뉴턴 창의적종합설계경진대회에서 산업통상부장관상 최우수상을 받았습니다.</p></div>
</section>'''
secs['s-proof2'] = '''<section class="slide" id="s-proof2" data-sec="6" data-title="성과 ② — 모두의창업 2R 진출 · U300 선발 · 지역 방송">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 06</span><b>검증 · 성과</b>창업 프로그램 선발 · 지역 방송</p>
    <h2 class="ttl">모두의창업 1기 2R 진출 · <em>학생 창업유망팀 U300</em> 최종 선발</h2>
    <div class="pb15">
      <div class="card lg"><img src="media/modu-logo.webp" alt="모두의창업"><img src="media/yumang300.png" alt="학생 창업유망팀 300+"><div class="tg"><span>1기 · 2R 진출</span><span>U300 최종 선발</span></div></div>
      <figure class="card tv"><img src="media/tv-kwon.webp" alt="지역 방송 인터뷰 — 권용현, 링거 폴대 위에 끼우는 모듈형 제품 설명"><figcaption>지역 방송 인터뷰 · 대표 권용현</figcaption></figure>
    </div>
    <p class="src">출처: 모두의창업 · 학생 창업유망팀 300+ 선정 · 지역 방송 인터뷰 화면</p>
    <p class="pg">15</p>
  </div>
  <div class="note" hidden><p>모두의창업 1기 2라운드에 진출했고, 학생 창업유망팀 U300에 최종 선발됐습니다. 지역 방송 인터뷰로도 제품을 소개했습니다.</p></div>
</section>'''
secs['s-proof3'] = '''<section class="slide" id="s-proof3" data-sec="6" data-title="성과 ③ — 모두의창업 전북 홍보 영상">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 06</span><b>검증 · 성과</b>모두의창업 전북 홍보 영상</p>
    <h2 class="ttl">모두의창업 전북 홍보 영상 — <em>AI 수액 모니터링</em> 대표 사례</h2>
    <div class="pc16">
      <figure class="vd"><video src="media/modu-tv.mp4" poster="media/modu-tv-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="모두의창업 전북 홍보 영상 — AI 수액 모니터링 인퓨테크 권용현 청년예비창업자"></video></figure>
      <div class="ncard q"><p class="k">모두의창업 전북 · 홍보 영상</p><p class="t">“AI 수액 모니터링”</p><p class="s">전북 대표 청년예비창업자로 소개</p></div>
    </div>
    <p class="src">출처: 모두의창업 전북 홍보 영상</p>
    <p class="pg">16</p>
  </div>
  <div class="note" hidden><p>모두의창업 전북 홍보 영상에서는 AI 수액 모니터링을 하는 전북 대표 청년예비창업자로 소개됐습니다.</p></div>
</section>'''

# ── new · competitor comparison ──
_Y, _P, _N, _U = '<i class="y">●</i>', '<i class="p">▲</i>', '<i class="x">✕</i>', '<i class="u">—</i>'
_DRIP = '<svg viewBox="0 0 48 48"><path d="M18 4h12v6H18z"/><path d="M16 10h16v22a8 8 0 0 1-16 0z"/><path d="M24 16v4"/><circle cx="24" cy="26" r="2.5"/><path d="M24 40v6"/><rect x="30" y="18" width="10" height="12" rx="2"/></svg>'
_POLE = '<svg viewBox="0 0 48 48"><path d="M24 10v34"/><path d="M14 8h20"/><path d="M14 8v4M34 8v4"/><rect x="19" y="20" width="10" height="14" rx="2"/><path d="M16 44h16"/></svg>'
_PUMP = '<svg viewBox="0 0 48 48"><rect x="8" y="8" width="32" height="32" rx="5"/><rect x="13" y="13" width="22" height="12" rx="2"/><circle cx="17" cy="32" r="2.5"/><circle cx="24" cy="32" r="2.5"/><circle cx="31" cy="32" r="2.5"/></svg>'
_ME = '<img src="media/mark-infuretro.png" alt="INFU RETRO">'
_rows = [
  ('감지 방식', ['유량 제어 · 내부 센서', '적외선 · 자이로', '광센서 · 방울 계수', '광센서 · 방울 계수', '<b>무게(로드셀) + AI</b>']),
  ('쓰던 폴대 · 수액세트', [_N + '전용 세트 · 장비', _N + '폴대 일체형', _Y + '점적통 부착', _Y + '점적통 클립', _Y + '<b>폴대 상단 끼움</b>']),
  ('1대가 보는 수액', ['1줄', _U, '1줄', '1줄', '<b class="big">4줄 동시</b>']),
  ('가격 (1대)', ['약 100만 원+', '개발 사례', '미공개', '약 $400', '<b class="big">25만 원</b>']),
  ('이상 유형 구분', [_P + '폐색 · 공기 경보', _U, _P + '속도 변화 · 미투여', _P + '유속 변화 · 정지', _Y + '<b>6가지 유형</b>']),
  ('원격 알림', [_P + '연동 모델 한정', _U, _Y + 'IoT 알림', _N + '기기 자체 경보', _Y + '<b>스테이션 · 보호자 앱</b>']),
]
_hd = [('인퓨전 펌프', '판매 중 · 중환자실 중심', _PUMP), ('스마트 링거폴대', '삼성전자 C랩 토킹폴 · 2017', _POLE), ('아이링거', '신성티케이 · KIMES 2021', _DRIP), ('DripAssist', 'Shift Labs · 美 FDA 2015', _DRIP)]
_head = '<div class="c0"></div>' + ''.join(f'<div class="hd"><i>{ic}</i><b>{n}</b><span>{d}</span></div>' for n, d, ic in _hd) + f'<div class="hd me">{_ME}<span>INFUTECH · 2026 MVP</span></div>'
_body = ''.join(f'<div class="c0">{r}</div>' + ''.join(f'<div class="cl{" me" if j == 4 else ""}">{v}</div>' for j, v in enumerate(vals)) for r, vals in _rows)
secs['s-comp'] = f'''<section class="slide" id="s-comp" data-sec="7" data-title="제품 비교 — 판매 · 개발 중인 수액 감시 제품과 INFU RETRO">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 07</span><b>시장 · 비즈니스 모델</b>제품 비교 · 판매 · 개발 중인 수액 감시 제품</p>
    <h2 class="ttl">폴대는 그대로, <em>4줄 동시 · 이상 유형까지</em> — 다른 제품과 비교</h2>
    <div class="cp17">{_head}{_body}</div>
    <p class="lgd">{_Y}지원 {_P}일부 {_N}미지원 {_U}공개 자료 미확인</p>
    <p class="src">출처: 펌프 – 국산 범용 인퓨전 펌프 국내 판매가 약 99만~121만 원(2026.11 검색) · 토킹폴 – 삼성전자 뉴스룸(2017, KIMES 2017 출품) · 아이링거 – 메디게이트뉴스(2021.11, KIMES 부산 출품) · DripAssist – Shift Labs 제품 정보(FDA 허가 2015.10), 가격은 문헌 보고치 · 비교 항목은 공개 자료 기준</p>
    <p class="pg">18</p>
  </div>
  <div class="note" hidden><p>다른 제품과 비교해 보겠습니다. 인퓨전 펌프는 정밀하지만 100만 원이 넘고 1줄에 1대입니다. 삼성 토킹폴 같은 스마트 폴대는 폴대 자체를 바꿔야 하고, 아이링거나 미국 DripAssist 같은 광센서 제품은 점적통마다 하나씩 달아 방울을 셉니다.</p><p>INFU RETRO는 쓰던 폴대에 끼워 무게로 4줄을 동시에 보고, 25만 원에 이상 유형까지 구분해 스테이션으로 알립니다.</p></div>
</section>'''

# ── 16 · price: no 300-bed example ──
secs['s-price'] = re.sub(r'\s*<div class="ncard c2">.*?</p>\s*</div>', '', secs['s-price'], count=1, flags=re.S)
secs['s-price'] = secs['s-price'].replace(' · 300병상 예시는 병상당 1대 가정', '')
set_note('s-price', '가격은 병상당 25만 원으로, 인퓨전 펌프의 4분의 1입니다. 유량 제어 없이 감시와 통지만 하기 때문에 펌프를 대체하지 않고, 펌프가 없는 병상을 채웁니다.',
         '수익은 모듈 판매, 월 관리 구독, 공공 · 데이터 사업 세 갈래입니다.')

# ── 17 · business structure: diagram only ──
s = secs['s-bmcost']
s = re.sub(r'\s*<div class="card bue">.*?(?=\s*</div>\s*<p class="src">)', '', s, count=1, flags=re.S)
s = s.replace('구독형 비즈니스 구조, <em>낮은 원가</em>로 완성합니다', '생산부터 병원 · 공공까지, <em>한 흐름의 비즈니스 구조</em>')
s = re.sub(r'data-title="[^"]*"', 'data-title="비즈니스 구조 — 생산 → INFUTECH → 유통 → 병원 · 공공"', s, count=1)
s = re.sub(r'<p class="src">.*?</p>', '<p class="src">출처: 유통 파트너 – ㈜에스케이엠엔엠 구매의향 및 사업협력 업무협약서(2026.10.11) · 구독 요금 – 내부 기준</p>', s, count=1, flags=re.S)
secs['s-bmcost'] = s
set_note('s-bmcost', '비즈니스 구조입니다. 생산 파트너가 PCB와 금형, 사출을 맡고, 저희는 모듈과 이상 감지 AI, 관제 SaaS를 공급합니다.',
         '의료기기 유통업체가 병원에 대당 25만 원에 판매 · 설치하고, 병원은 월 관리 구독을 냅니다. 공공에는 관제 인프라로 연계하고, 수액 투여 데이터는 다시 AI 고도화로 돌아옵니다.')

# ── 18 · unit economics: one bar + four cards ──
secs['s-cost'] = '''<section class="slide" id="s-cost" data-sec="7" data-title="판매가 25만 원 중 17만 원이 남습니다">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 07</span><b>시장 · 비즈니스 모델</b>단위 경제성 · 제작비 · 유통 마진</p>
    <h2 class="ttl">판매가 25만 원 중 <em>17만 원이 남습니다</em></h2>
    <div class="ue18">
      <div class="card br">
        <p class="h">판매가 1대 <b>25만 원</b></p>
        <div class="stk"><span class="a" style="flex:3.5">3.5</span><span class="b" style="flex:2">2.0</span><span class="c" style="flex:2.5">2.5</span><span class="p" style="flex:17"><b>17만 원</b>공헌이익 68%</span></div>
        <div class="ln"><span style="flex:8">대당 원가 8만 원 · 32%</span><span style="flex:17"></span></div>
      </div>
      <div class="g4">
        <div class="card c a"><p class="t"><i></i>제조 원가</p><b>3.5<small>만</small></b><ul><li><span>부품 · PCB · 사출</span><em>1.5</em></li><li><span>조립 · SMT</span><em>1.0</em></li><li><span>검수 · 보정</span><em>0.5</em></li><li><span>패키징</span><em>0.5</em></li></ul></div>
        <div class="card c b"><p class="t"><i></i>운영 비용</p><b>2.0<small>만</small></b><ul><li><span>인증 · 인허가</span><em>0.7</em></li><li><span>클라우드 · 관제</span><em>0.5</em></li><li><span>A/S 충당</span><em>0.8</em></li></ul></div>
        <div class="card c c"><p class="t"><i></i>유통 비용</p><b>2.5<small>만</small></b><ul><li><span>물류 · 배송</span><em>0.5</em></li><li><span>수수료 · 영업</span><em>2.0</em></li></ul></div>
        <div class="ncard c p"><p class="t"><i></i>INFUTECH 공헌이익</p><b>17<small>만 원</small></b><p class="r">판매가의 <em>68%</em></p><p class="f">원가 회수 뒤 월 관리 구독이<br>반복 매출로 누적</p></div>
      </div>
    </div>
    <p class="src">출처: INFUTECH 사업계획서(2026) 원가 산출 — MOQ 10,000ea 기준 BOM 설계 · 판매가 25만 원 · 공헌이익률 68% · 단위: 만 원</p>
    <p class="pg">22</p>
  </div>
</section>'''
set_note('s-cost', '판매가 25만 원은 이렇게 나뉩니다. 제조 원가 3만 5천 원, 인증과 클라우드, A/S 같은 운영 비용 2만 원, 물류와 유통 수수료 2만 5천 원입니다.',
         '대당 원가 8만 원을 빼면 17만 원, 68퍼센트가 남고, 원가를 회수한 뒤에는 월 관리 구독이 반복 매출로 쌓입니다.')

ORDER = [('s-cover', 0), ('s-nurse', 1), ('s-safety', 1), ('s-gap', 1), ('s-limits', 2), ('s-interview', 2),
         ('s-product', 3), ('s-demo', 4), ('s-pcb', 5), ('s-a4', 5), ('s-a5', 5),
         ('s-exp', 6), ('s-paper', 6), ('s-proof', 6), ('s-proof2', 6), ('s-proof3', 6),
         ('s-market', 7), ('s-comp', 7), ('s-a2', 7), ('s-price', 7), ('s-bmcost', 7), ('s-cost', 7),
         ('s-deal', 8), ('s-road', 9), ('s-impact', 10), ('s-team', 11), ('s-end', 12),
         ('s-bm', 13), ('s-why', 13), ('s-a3', 13)]
TIMES = {'s-cover': 10, 's-nurse': 20, 's-safety': 20, 's-gap': 32, 's-limits': 24, 's-interview': 20, 's-product': 16, 's-demo': 22,
         's-pcb': 20, 's-a4': 32, 's-a5': 24, 's-exp': 32, 's-paper': 28, 's-proof': 16, 's-proof2': 16, 's-proof3': 16,
         's-market': 26, 's-comp': 32, 's-a2': 22, 's-price': 22, 's-bmcost': 24, 's-cost': 24,
         's-deal': 24, 's-road': 20, 's-impact': 22, 's-team': 28, 's-end': 8}
assert sum(TIMES.values()) == 600, sum(TIMES.values())
assert all(sid in secs for sid, _ in ORDER)

STARTUP_CSS += """
/* ===== round 6 ===== */
/* 10 · algorithm video */
.al10 { position: absolute; left: 96px; right: 96px; top: 214px; bottom: 76px; display: grid; grid-template-columns: 1374px 1fr; gap: 26px; align-items: center; }
.al10 .vd { margin: 0; height: 773px; border-radius: 24px; overflow: hidden; border: 1.5px solid #DCE4F2; box-shadow: 0 22px 50px rgba(15, 35, 90, .12); background: #F6F9FD; }
.al10 .vd video { width: 100%; height: 100%; object-fit: cover; display: block; }
.al10 .kp { height: 773px; display: grid; grid-template-rows: 1.25fr 1fr 1fr 1fr; gap: 18px; }
.al10 .kp > div { display: flex; flex-direction: column; justify-content: center; gap: 6px; padding: 18px 24px; }
.al10 .kp span { font-size: 19px; font-weight: 700; color: var(--mute); }
.al10 .kp b { font-size: 50px; font-weight: 800; letter-spacing: -.03em; color: #1E3A8A; line-height: 1.05; }
.al10 .kp b small { font-size: .44em; margin-left: 4px; letter-spacing: 0; }
.al10 .kp b.s { font-size: 36px; }
.al10 .kp i { font-style: normal; font-size: 16px; font-weight: 600; color: var(--mute); }
.al10 .kp .ncard span { color: #BFCBEA; } .al10 .kp .ncard b { color: #7FE6F5; font-size: 64px; }

/* 11 · anomaly types */
.ty11 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 760px 1fr; gap: 34px; }
.ty11 .lt { display: flex; flex-direction: column; gap: 20px; }
.ty11 ul { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-auto-rows: 1fr; gap: 18px; }
.ty11 li { display: grid; grid-template-columns: 84px 1fr; grid-template-rows: auto auto; column-gap: 20px; align-content: center; padding: 18px 24px; border-radius: 20px; background: #FFFFFF; border: 1.5px solid #DCE4F2; box-shadow: 0 12px 30px rgba(15, 35, 90, .06); }
.ty11 li i { grid-row: 1 / 3; display: grid; place-items: center; width: 84px; height: 84px; border-radius: 20px; background: #1E3A8A; }
.ty11 li i svg { width: 46px; height: 46px; fill: none; stroke: #7FE6F5; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; }
.ty11 li b { align-self: end; font-size: 30px; font-weight: 800; color: var(--ink); letter-spacing: -.03em; }
.ty11 li span { align-self: start; margin-top: 4px; font-size: 19px; font-weight: 600; color: var(--mute); }
.ty11 .st { display: grid; grid-template-columns: repeat(3, 1fr); height: 132px; border-radius: 22px; background: linear-gradient(90deg, #13307E, #1E3A8A 55%, #1D4ED8); box-shadow: 0 14px 30px rgba(17, 40, 110, .22); }
.ty11 .st div { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; }
.ty11 .st div + div { border-left: 1px solid rgba(255, 255, 255, .18); }
.ty11 .st b { font-size: 52px; font-weight: 800; color: #7FE6F5; letter-spacing: -.03em; line-height: 1; }
.ty11 .st b small { font-size: .45em; color: #FFFFFF; margin-left: 2px; }
.ty11 .st span { font-size: 19px; font-weight: 700; color: #DCE4F7; }
.ty11 .rt { display: flex; flex-direction: column; gap: 20px; min-width: 0; }
.ty11 .fl { display: flex; align-items: center; gap: 12px; }
.ty11 .fl span { padding: 14px 22px; border-radius: 99px; background: #EEF2FB; color: #1E3A8A; font-size: 22px; font-weight: 800; white-space: nowrap; }
.ty11 .fl span.on { flex: 1; text-align: center; background: #1E3A8A; color: #FFFFFF; }
.ty11 .fl i { font-style: normal; font-size: 26px; font-weight: 900; color: #6E82B8; }
.ty11 .ds { flex: 1; min-height: 0; margin: 0; padding: 18px; display: flex; flex-direction: column; gap: 12px; }
.ty11 .ds img { flex: 1; min-height: 0; width: 100%; object-fit: contain; }
.ty11 .ds figcaption { text-align: center; font-size: 21px; font-weight: 800; color: #1E3A8A; }

/* 12 · experiment data */
.ex12 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: flex; flex-direction: column; gap: 26px; }
.ex12 .pp { display: grid; grid-template-columns: repeat(4, 1fr); gap: 44px; height: 380px; }
.ex12 .pp li { position: relative; display: flex; flex-direction: column; align-items: flex-start; justify-content: center; gap: 8px; padding: 28px 30px; border-radius: 22px; background: #FFFFFF; border: 1.5px solid #DCE4F2; box-shadow: 0 16px 40px rgba(15, 35, 90, .07); }
.ex12 .pp li + li::before { content: "→"; position: absolute; left: -36px; top: 50%; transform: translateY(-50%); font-size: 30px; font-weight: 900; color: #6E82B8; }
.ex12 .pp i { display: grid; place-items: center; width: 92px; height: 92px; margin-bottom: 10px; border-radius: 24px; background: #EEF2FB; }
.ex12 .pp i svg { width: 54px; height: 54px; fill: none; stroke: #1D4ED8; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; }
.ex12 .pp .n { font-size: 18px; font-weight: 800; letter-spacing: .04em; color: #0EA5C6; }
.ex12 .pp b { font-size: 31px; font-weight: 800; letter-spacing: -.03em; color: var(--ink); line-height: 1.25; }
.ex12 .pp span { font-size: 19px; font-weight: 600; color: var(--mute); line-height: 1.4; }
.ex12 .kpi { flex: 1; display: grid; grid-template-columns: 1fr 1fr 2fr; gap: 26px; }
.ex12 .kpi > .card { display: flex; flex-direction: column; justify-content: center; align-items: center; gap: 10px; }
.ex12 .kpi > .card b { font-size: 96px; font-weight: 800; letter-spacing: -.04em; color: #1E3A8A; line-height: 1; }
.ex12 .kpi > .card b small { font-size: .36em; margin-left: 6px; letter-spacing: 0; }
.ex12 .kpi > .card span { font-size: 23px; font-weight: 700; color: var(--ink2); }
.ex12 .kpi .hl { display: grid; grid-template-columns: 1fr 300px; overflow: hidden; }
.ex12 .kpi .hl > div { display: flex; flex-direction: column; justify-content: center; gap: 12px; padding: 30px 40px; }
.ex12 .kpi .hl .k { align-self: flex-start; padding: 6px 16px; border-radius: 99px; background: #0EA5C6; color: #0B2466; font-size: 19px; font-weight: 900; }
.ex12 .kpi .hl .t { font-size: 40px; font-weight: 800; line-height: 1.3; letter-spacing: -.03em; color: #FFFFFF; }
.ex12 .kpi .hl .t em { font-style: normal; color: #7FE6F5; }
.ex12 .kpi .hl .s { font-size: 21px; font-weight: 600; color: #C9D3EE; }
.ex12 .kpi .hl img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%; }

/* 14–16 · awards, one visual each */
.pa14 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 196px; display: grid; grid-template-columns: 1fr 1fr; gap: 30px; }
.pa14 figure { margin: 0; position: relative; overflow: hidden; }
.pa14 img { width: 100%; height: 100%; object-fit: cover; display: block; }
.pa14 figcaption, .pb15 .tv figcaption { position: absolute; left: 22px; bottom: 22px; padding: 10px 22px; border-radius: 99px; background: #1E3A8A; color: #FFFFFF; font-size: 22px; font-weight: 700; }
.pa14-q { position: absolute; left: 96px; right: 96px; bottom: 96px; }
.pb15 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 640px 1fr; gap: 30px; }
.pb15 .lg { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 44px; padding: 40px; }
.pb15 .lg img { max-width: 92%; height: 150px; object-fit: contain; }
.pb15 .lg .tg { display: flex; gap: 14px; }
.pb15 .lg .tg span { padding: 12px 24px; border-radius: 99px; background: #1E3A8A; color: #FFFFFF; font-size: 24px; font-weight: 800; }
.pb15 .lg .tg span + span { background: #0EA5C6; color: #0B2466; }
.pb15 .tv { margin: 0; position: relative; overflow: hidden; }
.pb15 .tv img { width: 100%; height: 100%; object-fit: cover; object-position: 40% 40%; display: block; }
.pc16 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; }
.pc16 .vd { margin: 0; justify-self: end; height: 782px; aspect-ratio: 1080 / 1212; border-radius: 24px; overflow: hidden; background: #000; box-shadow: 0 22px 50px rgba(15, 35, 90, .18); }
.pc16 .vd video { width: 100%; height: 100%; object-fit: cover; display: block; }
.pc16 .q { align-self: center; display: flex; flex-direction: column; gap: 18px; padding: 54px 50px; }
.pc16 .q .k { align-self: flex-start; padding: 8px 18px; border-radius: 99px; background: rgba(255, 255, 255, .14); color: #FFFFFF; font-size: 20px; font-weight: 800; }
.pc16 .q .t { font-size: 58px; font-weight: 800; letter-spacing: -.03em; color: #7FE6F5; }
.pc16 .q .s { font-size: 28px; font-weight: 700; color: #FFFFFF; }

/* 18 · comparison table */
.cp17 { position: absolute; left: 96px; right: 96px; top: 214px; height: 730px; display: grid; grid-template-columns: 210px repeat(4, 1fr) 1.12fr; grid-template-rows: 150px repeat(6, 1fr); column-gap: 12px; }
.cp17 > div { display: flex; align-items: center; justify-content: center; text-align: center; padding: 0 12px; font-size: 21px; font-weight: 600; color: var(--ink2); border-bottom: 1.5px solid #E3E9F4; }
.cp17 .c0 { justify-content: flex-start; text-align: left; font-size: 22px; font-weight: 800; color: var(--ink); }
.cp17 .hd { flex-direction: column; gap: 6px; border-bottom: 3px solid #1E3A8A; }
.cp17 .hd i { display: grid; place-items: center; width: 62px; height: 62px; border-radius: 16px; background: #EEF2FB; }
.cp17 .hd i svg { width: 40px; height: 40px; fill: none; stroke: #4A5568; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
.cp17 .hd b { font-size: 24px; font-weight: 800; color: var(--ink); }
.cp17 .hd span { font-size: 15px; font-weight: 600; color: var(--mute); }
.cp17 .me { background: #1E3A8A; color: #FFFFFF; border-bottom-color: rgba(255, 255, 255, .16); }
.cp17 .hd.me { border-radius: 22px 22px 0 0; border-bottom: 3px solid #0EA5C6; }
.cp17 .hd.me img { width: 88%; filter: brightness(0) invert(1); }
.cp17 .hd.me span { color: #9FE9F5; }
.cp17 .cl.me:last-child { border-radius: 0 0 22px 22px; border-bottom: 0; }
.cp17 .cl.me b { color: #FFFFFF; font-weight: 800; font-size: 22px; } .cp17 .cl.me b.big { font-size: 30px; color: #7FE6F5; }
.cp17 .cl i, .lgd i { font-style: normal; margin-right: 8px; font-size: 18px; }
.cp17 i.y, .lgd i.y { color: #1D4ED8; } .cp17 .me i.y { color: #7FE6F5; }
.cp17 i.p, .lgd i.p { color: #F59E0B; } .cp17 i.x, .lgd i.x { color: #E11D48; } .cp17 i.u, .lgd i.u { color: #A3AEC4; font-weight: 800; margin: 0; }
.lgd { position: absolute; right: 96px; bottom: 58px; display: flex; gap: 18px; font-size: 17px; font-weight: 700; color: var(--mute); }
.lgd i.u { margin-right: 6px; }
#s-comp .src { right: 760px; }

/* 20 · price without the 300-bed example */
#s-price .pr8 { grid-template-columns: 1.25fr 1fr; }

/* 21 · business diagram only */
#s-bmcost .bc { justify-content: center; }
#s-bmcost .bcd { flex: 1; display: flex; align-items: center; padding: 40px 40px 30px; }

/* 22 · unit economics regrouped */
.ue18 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: flex; flex-direction: column; gap: 26px; }
.ue18 .br { padding: 28px 36px 24px; }
.ue18 .br .h { font-size: 26px; font-weight: 800; color: var(--ink); } .ue18 .br .h b { color: #1D4ED8; }
.ue18 .stk { margin-top: 18px; display: flex; height: 96px; border-radius: 16px; overflow: hidden; }
.ue18 .stk span { display: flex; align-items: center; justify-content: center; font-size: 26px; font-weight: 800; color: #FFFFFF; }
.ue18 .stk .p { justify-content: flex-start; gap: 18px; padding-left: 30px; background: #1E3A8A; font-size: 24px; font-weight: 700; color: #BFCBEA; }
.ue18 .stk .p b { font-size: 40px; color: #7FE6F5; }
.ue18 .a { background: #3B5BA9; } .ue18 .b { background: #7E95CC; } .ue18 .c { background: #0EA5C6; }
.ue18 .ln { display: flex; margin-top: 10px; }
.ue18 .ln span:first-child { border-top: 3px solid #3B5BA9; padding-top: 8px; font-size: 19px; font-weight: 800; color: #3B5BA9; white-space: nowrap; }
.ue18 .g4 { flex: 1; display: grid; grid-template-columns: 1fr 1fr 1fr 1.25fr; gap: 24px; }
.ue18 .g4 .c { display: flex; flex-direction: column; padding: 26px 30px; border-top: 8px solid; }
.ue18 .g4 .c.a { border-top-color: #3B5BA9; background: #FFFFFF; } .ue18 .g4 .c.b { border-top-color: #7E95CC; background: #FFFFFF; } .ue18 .g4 .c.c { border-top-color: #0EA5C6; background: #FFFFFF; }
.ue18 .g4 .c.p { border-top-color: #7FE6F5; }
.ue18 .g4 .t { display: flex; align-items: center; gap: 10px; font-size: 22px; font-weight: 800; color: var(--ink2); }
.ue18 .g4 .p .t { color: #BFCBEA; }
.ue18 .g4 > div > b { margin-top: 6px; font-size: 64px; font-weight: 800; letter-spacing: -.04em; color: var(--ink); line-height: 1.1; }
.ue18 .g4 > div > b small { font-size: .42em; margin-left: 4px; letter-spacing: 0; color: var(--ink2); }
.ue18 .g4 .p > b { color: #7FE6F5; font-size: 84px; } .ue18 .g4 .p > b small { color: #FFFFFF; }
.ue18 .g4 ul { margin-top: auto; display: grid; gap: 12px; }
.ue18 .g4 li { display: flex; justify-content: space-between; font-size: 21px; font-weight: 600; color: var(--ink2); padding-top: 12px; border-top: 1px solid #E3E9F4; }
.ue18 .g4 li em { font-style: normal; font-weight: 800; color: var(--ink); }
.ue18 .g4 .r { margin-top: 6px; font-size: 28px; font-weight: 700; color: #FFFFFF; } .ue18 .g4 .r em { font-style: normal; color: #7FE6F5; font-weight: 900; }
.ue18 .g4 .f { margin-top: auto; padding-top: 16px; border-top: 1px solid rgba(255, 255, 255, .16); font-size: 20px; font-weight: 600; color: #C9D3EE; line-height: 1.45; }
"""
STARTUP_CSS += """
.ue18 .g4 .c.p { background: linear-gradient(160deg, #1E3A8A, #13307E); border: 0; border-top: 8px solid #7FE6F5; }
.ue18 .br { padding: 30px 36px 26px; }
.ue18 .stk { height: 120px; }
.ue18 .g4 > div > b { font-size: 84px; }
.ue18 .g4 .p > b { font-size: 104px; }
.ue18 .g4 li { font-size: 23px; }
.ue18 .g4 .t { font-size: 24px; }
"""
STARTUP_CSS += """
.ue18 .g4 > :nth-child(1) { --k: #3B5BA9; } .ue18 .g4 > :nth-child(2) { --k: #7E95CC; } .ue18 .g4 > :nth-child(3) { --k: #0EA5C6; } .ue18 .g4 > :nth-child(4) { --k: #7FE6F5; }
.ue18 .g4 .c { border-top: 1.5px solid #DCE4F2 !important; background: #FFFFFF; box-shadow: inset 0 10px 0 var(--k), 0 16px 40px rgba(15, 35, 90, .07); padding-top: 34px; }
.ue18 .g4 .c.p { border: 0 !important; background: linear-gradient(160deg, #1E3A8A, #13307E); box-shadow: inset 0 10px 0 var(--k), 0 16px 40px rgba(15, 35, 90, .16); }
.ue18 .g4 .t i { display: inline-block; width: 18px; height: 18px; border-radius: 5px; background: var(--k); }
"""

# ── 12 · real photo with the nursing students on the experiment slide ──
secs['s-exp'] = secs['s-exp'].replace('<div class="kpi">', '<div class="kpi"><figure class="card ph"><img src="media/team-lab.webp" alt="원광대학교 간호학과 학생들과 함께한 실험 — 테이블 위 INFU RETRO 모듈"><figcaption>원광대 간호학과 학생들과 함께한 실험</figcaption></figure>', 1)
secs['s-exp'] = re.sub(r'<img src="media/mod-mounted.webp"[^>]*>', '', secs['s-exp'], count=1)
STARTUP_CSS += """
.ex12 .kpi { grid-template-columns: 1.55fr 1fr 1fr 1.45fr; }
.ex12 .kpi .ph { margin: 0; position: relative; overflow: hidden; }
.ex12 .kpi .ph img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 45%; display: block; }
.ex12 .kpi .ph figcaption { position: absolute; left: 16px; bottom: 16px; padding: 8px 18px; border-radius: 99px; background: #1E3A8A; color: #FFFFFF; font-size: 19px; font-weight: 700; }
.ex12 .kpi > .card:not(.ph) b { font-size: 80px; }
.ex12 .kpi .hl { grid-template-columns: 1fr; }
.ex12 .kpi .hl .t { font-size: 36px; }
"""

# ───────── round 7: algorithm = video + concept diagram · experiment slide trimmed · awards ②③ merged ─────────
_g = lambda pat: ''.join(f'<i class="{ {1: "o", -1: "b", 0: "z"}[v] }"></i>' for v in pat)
secs['s-a4'] = '''<section class="slide" id="s-a4" data-sec="5" data-title="핵심 알고리즘 — 무게 신호를 4×4 그림으로, 경량 CNN이 판별">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 05</span><b>기술 소개</b>핵심 알고리즘 · 4×4 상태 패턴 + 경량 CNN</p>
    <h2 class="ttl">무게 신호를 <em>4×4 그림</em>으로 바꿔 경량 CNN이 판별합니다</h2>
    <div class="al10b">
      <figure class="vd"><video src="media/algo-4x4.mp4" poster="media/algo-4x4-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="알고리즘 과정 영상 — 1초마다 잰 무게를 칼만 필터로 거른 뒤 느림 −1 · 정상 0 · 빠름 +1로 바꾸고, 최근 16초를 4×4 그림으로 쌓아 경량 2D CNN이 정상 · 급속 · 폐색을 판별"></video><figcaption>판별 과정 영상</figcaption></figure>
      <div class="card cpt">
        <p class="h">한눈에 보는 판별 원리</p>
        <ol>
          <li><em>1</em><div><b>무게 측정 · 필터</b><span>1초마다 무게, 흔들림 제거</span></div><svg class="sp" viewBox="0 0 120 56"><polyline points="6,10 30,15 54,20 70,24 90,38 114,50"/><circle cx="30" cy="9" r="3"/><circle cx="54" cy="26" r="3"/><circle cx="90" cy="34" r="3"/></svg></li>
          <li><em>2</em><div><b>상태 부호화</b><span>평소 대비 느림 · 정상 · 빠름</span></div><span class="ch"><i class="b">−1</i><i class="z">0</i><i class="o">+1</i></span></li>
          <li><em>3</em><div><b>4×4 패턴 이미지</b><span>최근 16초를 한 장의 그림으로</span></div><span class="g4x">''' + _g([0,0,0,0,0,1,0,0,0,0,1,1,1,1,1,1]) + '''</span></li>
          <li><em>4</em><div><b>경량 CNN 판별</b><span>그림 모양으로 이상을 구분</span></div><span class="out"><i>정상</i><i class="on">급속</i><i>폐색</i></span></li>
        </ol>
        <p class="lg"><span><i class="n"></i>고립된 한 칸 = 순간 노이즈</span><span><i class="a"></i>뭉친 덩어리 = 지속 이상</span></p>
      </div>
      <div class="kpb"><div><span>모의 데이터 검증 정확도</span><b>97.3%</b></div><div><span>판별 시간</span><b>5초 이내</b></div><div><span>모델 크기</span><b>659개 · 10KB</b></div><div><span>실행 위치</span><b>ESP32 칩 안</b></div></div>
    </div>
    <p class="pg">10</p>
  </div>
  <div class="note" hidden><p>핵심 알고리즘입니다. 오른쪽 개념도 순서대로 보시면, 로드셀이 1초마다 무게를 재고 칼만 필터로 흔들림을 걸러 낸 뒤, 무게가 줄어드는 속도를 평소와 비교해 느림은 −1, 정상은 0, 빠름은 +1로 바꿉니다.</p><p>최근 16초를 4×4 그림으로 쌓으면 순간 노이즈는 고립된 한 칸, 지속 이상은 뭉친 덩어리로 보입니다. 영상처럼 파라미터 659개짜리 경량 CNN이 이 모양을 보고 정상, 급속, 폐색을 5초 안에 판별하고, 칩 안에서 바로 알림을 보냅니다.</p></div>
</section>'''

# 12 · keep the four steps + the real photo, larger
s = secs['s-exp']
s = re.sub(r'\s*<div class="card"><b>2,000.*?</div>\s*<div class="card"><b>250.*?</div>\s*<div class="ncard hl">.*?</div></div>', '', s, count=1, flags=re.S)
secs['s-exp'] = s

# 15 · awards ② + ③ in one slide
secs['s-proof2'] = '''<section class="slide" id="s-proof2" data-sec="6" data-title="성과 ② — 모두의창업 2R · U300 선발 · 방송 · 홍보 영상">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 06</span><b>검증 · 성과</b>창업 프로그램 선발 · 지역 방송 · 홍보 영상</p>
    <h2 class="ttl">모두의창업 2R 진출 · <em>U300 최종 선발</em>, 방송과 홍보 영상까지</h2>
    <div class="pm15">
      <div class="card lg"><div class="im"><img src="media/modu-logo.webp" alt="모두의창업"><img src="media/yumang300.png" alt="학생 창업유망팀 300+"></div><div class="tg"><span>1기 · 2R 진출</span><span>U300 최종 선발</span></div></div>
      <figure class="card tv"><img src="media/tv-kwon.webp" alt="지역 방송 인터뷰 — 권용현, 링거 폴대 위에 끼우는 모듈형 제품 설명"><figcaption>지역 방송 인터뷰 · 대표 권용현</figcaption></figure>
      <figure class="vd"><video src="media/modu-tv.mp4" poster="media/modu-tv-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="모두의창업 전북 홍보 영상 — AI 수액 모니터링 인퓨테크 권용현 청년예비창업자"></video><figcaption>모두의창업 전북 홍보 영상 · “AI 수액 모니터링”</figcaption></figure>
    </div>
    <p class="src">출처: 모두의창업 · 학생 창업유망팀 300+ 선정 · 지역 방송 인터뷰 화면 · 모두의창업 전북 홍보 영상</p>
    <p class="pg">15</p>
  </div>
  <div class="note" hidden><p>모두의창업 1기 2라운드에 진출했고, 학생 창업유망팀 U300에 최종 선발됐습니다.</p><p>지역 방송 인터뷰와 모두의창업 전북 홍보 영상에서도 AI 수액 모니터링 대표 사례로 소개됐습니다.</p></div>
</section>'''
ORDER = [o for o in ORDER if o[0] != 's-proof3']
del TIMES['s-proof3']
TIMES.update({'s-proof2': 26, 's-a4': 34, 's-exp': 28, 's-comp': 34, 's-impact': 24, 's-team': 30, 's-a5': 26})
assert sum(TIMES.values()) == 600, sum(TIMES.values())

STARTUP_CSS += """
/* 10 · video + concept diagram */
.al10b { position: absolute; left: 96px; right: 96px; top: 214px; bottom: 76px; display: grid; grid-template-columns: 1150px 1fr; grid-template-rows: 647px 1fr; gap: 20px 24px; }
.al10b .vd { margin: 0; position: relative; border-radius: 22px; overflow: hidden; border: 1.5px solid #DCE4F2; box-shadow: 0 22px 50px rgba(15, 35, 90, .12); background: #F6F9FD; }
.al10b .vd video { width: 100%; height: 100%; object-fit: cover; display: block; }
.al10b .vd figcaption { position: absolute; right: 16px; bottom: 14px; padding: 6px 16px; border-radius: 99px; background: rgba(30, 58, 138, .9); color: #FFFFFF; font-size: 17px; font-weight: 700; }
.al10b .cpt { padding: 24px 26px 20px; display: flex; flex-direction: column; }
.al10b .cpt .h { font-size: 24px; font-weight: 800; color: var(--ink); }
.al10b .cpt ol { flex: 1; margin-top: 10px; display: flex; flex-direction: column; justify-content: space-between; }
.al10b .cpt li { position: relative; display: grid; grid-template-columns: 46px 1fr 128px; align-items: center; gap: 14px; padding: 14px 0; }
.al10b .cpt li + li::before { content: ""; position: absolute; left: 22px; top: -16px; height: 22px; border-left: 2.5px dashed #9AAAD0; }
.al10b .cpt li > em { display: grid; place-items: center; width: 46px; height: 46px; border-radius: 50%; background: #1E3A8A; color: #FFFFFF; font-style: normal; font-size: 22px; font-weight: 800; }
.al10b .cpt li b { display: block; font-size: 23px; font-weight: 800; color: var(--ink); letter-spacing: -.02em; }
.al10b .cpt li div span { display: block; margin-top: 2px; font-size: 17px; font-weight: 600; color: var(--mute); }
.al10b .sp { width: 128px; height: 60px; }
.al10b .sp polyline { fill: none; stroke: #1E3A8A; stroke-width: 4; stroke-linejoin: round; stroke-linecap: round; }
.al10b .sp circle { fill: #AAB4C8; }
.al10b .ch { display: flex; gap: 6px; justify-content: flex-end; }
.al10b .ch i { display: grid; place-items: center; width: 38px; height: 38px; border-radius: 9px; font-style: normal; font-size: 16px; font-weight: 800; }
.al10b i.z { background: #E3EAF6; color: #1E3A8A; } .al10b i.o { background: #F97316; color: #FFFFFF; } .al10b i.b { background: #2563EB; color: #FFFFFF; }
.al10b .g4x { justify-self: end; display: grid; grid-template-columns: repeat(4, 20px); gap: 4px; }
.al10b .g4x i { width: 20px; height: 20px; border-radius: 4px; }
.al10b .out { display: flex; flex-direction: column; gap: 5px; align-items: flex-end; }
.al10b .out i { padding: 3px 12px; border-radius: 99px; background: #EEF2FB; color: #6E7B96; font-style: normal; font-size: 15px; font-weight: 800; }
.al10b .out i.on { background: #F97316; color: #FFFFFF; }
.al10b .lg { display: flex; gap: 16px; padding-top: 12px; border-top: 1px solid #E3E9F4; font-size: 16px; font-weight: 700; color: var(--ink2); }
.al10b .lg i { display: inline-block; width: 14px; height: 14px; margin-right: 6px; border-radius: 4px; vertical-align: -1px; }
.al10b .lg i.n { border: 3px solid #0EA5C6; } .al10b .lg i.a { background: #F97316; }
.al10b .kpb { grid-column: 1 / 3; display: grid; grid-template-columns: repeat(4, 1fr); border-radius: 22px; background: linear-gradient(90deg, #13307E, #1E3A8A 55%, #1D4ED8); box-shadow: 0 14px 30px rgba(17, 40, 110, .22); }
.al10b .kpb div { display: flex; align-items: center; justify-content: center; gap: 16px; }
.al10b .kpb div + div { border-left: 1px solid rgba(255, 255, 255, .18); }
.al10b .kpb span { font-size: 19px; font-weight: 700; color: #C9D3EE; }
.al10b .kpb b { font-size: 34px; font-weight: 800; color: #7FE6F5; letter-spacing: -.02em; }

/* 12 · steps 2×2 + large real photo */
.ex12 { display: grid; grid-template-columns: 1fr 820px; grid-template-rows: 1fr; gap: 26px; }
.ex12 .pp { grid-column: 2; grid-row: 1; height: auto; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 26px; }
.ex12 .pp li + li::before { display: none; }
.ex12 .pp li { justify-content: center; }
.ex12 .pp b { font-size: 33px; }
.ex12 .pp span { font-size: 20px; }
.ex12 .kpi { grid-column: 1; grid-row: 1; display: block; }
.ex12 .kpi .ph { height: 100%; }
.ex12 .kpi .ph img { object-position: 40% 50%; }
.ex12 .kpi .ph figcaption { left: 22px; bottom: 22px; padding: 10px 22px; font-size: 22px; }

/* 15 · awards ② + ③ */
.pm15 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1fr 697px; grid-template-rows: 250px 1fr; gap: 24px 26px; }
.pm15 .lg { grid-column: 1; grid-row: 1; display: flex; align-items: center; justify-content: space-between; gap: 24px; padding: 26px 34px; }
.pm15 .lg .im { display: flex; flex-direction: column; gap: 14px; align-items: flex-start; }
.pm15 .lg .im img { height: 84px; width: auto; max-width: 520px; object-fit: contain; }
.pm15 .lg .tg { display: flex; flex-direction: column; gap: 12px; }
.pm15 .lg .tg span { padding: 12px 24px; border-radius: 99px; background: #1E3A8A; color: #FFFFFF; font-size: 24px; font-weight: 800; text-align: center; }
.pm15 .lg .tg span + span { background: #0EA5C6; color: #0B2466; }
.pm15 .tv { grid-column: 1; grid-row: 2; margin: 0; position: relative; overflow: hidden; }
.pm15 .tv img { width: 100%; height: 100%; object-fit: cover; object-position: 40% 45%; display: block; }
.pm15 .vd { grid-column: 2; grid-row: 1 / 3; margin: 0; position: relative; border-radius: 22px; overflow: hidden; background: #000; box-shadow: 0 22px 50px rgba(15, 35, 90, .18); }
.pm15 .vd video { width: 100%; height: 100%; object-fit: cover; display: block; }
.pm15 figcaption { position: absolute; left: 18px; bottom: 18px; padding: 9px 20px; border-radius: 99px; background: #1E3A8A; color: #FFFFFF; font-size: 20px; font-weight: 700; }
"""
STARTUP_CSS += ".pm15 figcaption { top: 18px; bottom: auto; }\n"

# ── round 8 · slide 10: portrait video + the original concept diagram (pipeline · CNN structure · params)
_A4P = open(os.path.join(HERE, 'a4-pipeline.html'), encoding='utf-8').read().strip().replace('class="a4p"', 'class="a4p a4q"').replace('편차 → 느림 −1 · 정상 0 · 빠름 +1', '느림 −1 · 정상 0 · 빠름 +1')
_A4D = open(os.path.join(HERE, 'a4-cnn.svg'), encoding='utf-8').read().strip().replace('viewBox="0 -34 1700 504"', 'viewBox="10 -34 1330 504"', 1)
secs['s-a4'] = '''<section class="slide" id="s-a4" data-sec="5" data-title="핵심 알고리즘 — 무게 신호를 4×4 그림으로, 경량 CNN이 판별">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 05</span><b>기술 소개</b>핵심 알고리즘 · 4×4 상태 패턴 + 경량 CNN</p>
    <h2 class="ttl">무게 신호를 <em>4×4 그림</em>으로 바꿔 경량 CNN이 판별합니다</h2>
    <div class="al10c">
      <figure class="vd"><video src="media/algo-4x4-v.mp4" poster="media/algo-4x4-v-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="알고리즘 과정 영상 — 1초마다 잰 무게를 칼만 필터로 거른 뒤 느림 −1 · 정상 0 · 빠름 +1로 바꾸고, 최근 16초를 4×4 그림으로 쌓아 경량 2D CNN이 정상 · 급속 · 폐색을 판별"></video><figcaption>판별 과정 영상</figcaption></figure>
      <div class="rt">
        ''' + _A4P + '''
        <div class="card dg">''' + _A4D + '''</div>
        <div class="bt">
          <div class="pr"><p>층별 파라미터</p><ul><li><span>Conv2D</span><b>80</b></li><li><span>Max-Pooling</span><b>0</b></li><li><span>Dense 16</span><b>528</b></li><li><span>Dense 3</span><b>51</b></li><li class="sum"><span>합계</span><b>659개</b></li></ul></div>
          <div class="card k"><span>판별 정확도</span><b>97.3%</b></div>
          <div class="card k"><span>판별 시간</span><b>5초 이내</b></div>
        </div>
      </div>
    </div>
    <p class="pg">10</p>
  </div>
  <div class="note" hidden><p>핵심 알고리즘입니다. 위쪽 흐름처럼 로드셀이 무게를 재고 칼만 필터로 흔들림을 걸러 낸 뒤, 줄어드는 속도를 평소와 비교해 느림 −1, 정상 0, 빠름 +1로 바꿉니다.</p><p>최근 16개 상태를 4×4 그림으로 쌓으면, 왼쪽 영상처럼 순간 노이즈는 고립된 한 칸, 지속 이상은 뭉친 덩어리로 보입니다. 가운데 구조도의 경량 2D CNN, 파라미터 659개짜리 모델이 이 모양을 읽어 정상 · 급속 · 폐색을 5초 안에 판별합니다. 정확도는 97.3%입니다.</p></div>
</section>'''

STARTUP_CSS += r'''
.al10c { position: absolute; left: 96px; right: 96px; top: 214px; bottom: 70px; display: grid; grid-template-columns: 632px 1fr; gap: 26px; }
.al10c .vd { margin: 0; position: relative; height: 790px; border-radius: 24px; overflow: hidden; border: 1.5px solid #DCE4F2; box-shadow: 0 22px 50px rgba(15, 35, 90, .12); background: #F6F9FD; }
.al10c .vd video { width: 100%; height: 100%; object-fit: cover; display: block; }
.al10c .vd figcaption { position: absolute; left: 50%; bottom: 96px; transform: translateX(-50%); display: none; }
.al10c .rt { height: 790px; display: grid; grid-template-rows: auto minmax(0, 1fr) auto; gap: 18px; min-width: 0; }
.al10c .a4q { margin: 0 !important; padding: 0 !important; width: 100% !important; display: grid !important; grid-template-columns: repeat(5, 1fr); gap: 30px; }
.al10c .a4q li { display: flex !important; flex-direction: column !important; align-items: center !important; justify-content: flex-start; text-align: center; grid-template-columns: none !important; }
.al10c .a4q li > * { grid-column: auto !important; grid-row: auto !important; }
.al10c .a4q li { padding: 14px 8px 12px; gap: 4px; }
.al10c .a4q li + li::before { left: -26px; font-size: 22px; }
.al10c .a4q i { width: 58px; height: 58px; border-radius: 15px; }
.al10c .a4q i svg { width: 36px; height: 36px; }
.al10c .a4q b { font-size: 20px; letter-spacing: -.02em; }
.al10c .a4q span { font-size: 14.5px; }
.al10c .dg { padding: 14px 18px 8px; display: flex; align-items: center; justify-content: center; min-height: 0; }
.al10c .dg { overflow: hidden; }
.al10c .dg .cnnsvg { width: 100%; height: 100%; }
.al10c .bt { display: grid; grid-template-columns: 1fr 200px 200px; gap: 16px; }
.al10c .pr { padding: 16px 24px; border-radius: 20px; background: linear-gradient(90deg, #13307E, #1E3A8A 55%, #1D4ED8); color: #FFFFFF; display: flex; align-items: center; gap: 22px; }
.al10c .pr p { font-size: 18px; font-weight: 800; color: #C9D4F0; white-space: nowrap; }
.al10c .pr ul { flex: 1; display: flex; justify-content: space-between; gap: 10px; }
.al10c .pr li { display: flex; flex-direction: column; align-items: center; gap: 2px; }
.al10c .pr li span { font-size: 15px; font-weight: 700; color: #DCE4F8; white-space: nowrap; }
.al10c .pr li b { font-size: 28px; font-weight: 800; color: #7FE6F5; line-height: 1.1; }
.al10c .pr li.sum { padding-left: 18px; border-left: 1.5px solid rgba(255, 255, 255, .28); }
.al10c .pr li.sum b { color: #FFFFFF; }
.al10c .k { padding: 14px 20px; display: flex; flex-direction: column; justify-content: center; gap: 2px; }
.al10c .k span { font-size: 16px; font-weight: 700; color: var(--mute); }
.al10c .k b { font-size: 38px; font-weight: 800; letter-spacing: -.03em; color: #1E3A8A; line-height: 1.1; }
'''

# ── round 9 · slide 18: real product photos in the comparison header
_hd2 = [('인퓨전 펌프', '판매 중 · 중환자실 중심', 'cmp-pump.webp', '인퓨전 펌프 예시 — B. Braun Space'),
        ('스마트 링거폴대', '삼성전자 C랩 토킹폴 · 2017', 'cmp-talkingpole.webp', '삼성전자 C랩 토킹폴 — 폴대에 부착된 화면 단말'),
        ('아이링거', '신성티케이 · KIMES 2021', 'cmp-iringer.webp', '신성티케이 아이링거 — 점적통에 끼우는 수액 모니터'),
        ('DripAssist', 'Shift Labs · 美 FDA 2015', 'cmp-dripassist.webp', 'Shift Labs DripAssist — 점적통 클립형 유속 모니터')]
_head = '<div class="c0"></div>' + ''.join(f'<div class="hd"><figure class="ph"><img src="media/{im}" alt="{alt}"></figure><b>{n}</b><span>{d}</span></div>' for n, d, im, alt in _hd2) \
      + '<div class="hd me"><figure class="ph"><img src="media/cmp-infuretro.webp" alt="INFU RETRO — 링거폴대 상단에 끼운 모듈"></figure><img class="mk" src="media/mark-infuretro.png" alt="INFU RETRO"><span>INFUTECH · 2026 MVP</span></div>'
secs['s-comp'] = re.sub(r'<div class="cp17">.*?</div>\s*(?=<p class="lgd">)', lambda m: f'<div class="cp17">{_head}{_body}</div>\n    ', secs['s-comp'], count=1, flags=re.S)
secs['s-comp'] = re.sub(r'<p class="src">.*?</p>', '<p class="src">출처: 펌프 판매가 – 국산 범용 인퓨전 펌프 약 99만~121만 원(2026.11 검색) · 토킹폴 – 삼성전자 뉴스룸(2017) · 아이링거 – 메디게이트뉴스(2021.11) · DripAssist – Shift Labs(FDA 2015.10), 가격은 문헌 보고치 · 사진: 각 출처 보도 · 제품 사진, 펌프 예시 B. Braun Space © TorbenM / Wikimedia Commons(CC BY-SA 3.0)</p>', secs['s-comp'], count=1, flags=re.S)
STARTUP_CSS += r'''
#s-comp .cp17 { grid-template-rows: 282px repeat(6, 1fr); }
#s-comp .cp17 .hd { justify-content: flex-start; padding: 0 6px 14px; gap: 4px; }
#s-comp .cp17 .hd .ph { margin: 0 0 8px; width: 100%; height: 178px; border-radius: 16px; overflow: hidden; background: #F3F6FB; border: 1.5px solid #DCE4F2; box-shadow: 0 10px 22px rgba(15, 35, 90, .08); }
#s-comp .cp17 .hd .ph img { width: 100%; height: 100%; object-fit: cover; display: block; filter: none; }
#s-comp .cp17 .hd.me { padding-top: 12px; }
#s-comp .cp17 .hd.me .ph { height: 166px; background: radial-gradient(circle at 50% 40%, #FFFFFF, #E4ECF8); border: 0; box-shadow: 0 0 0 3px #7FE6F5; }
#s-comp .cp17 .hd.me .ph img { object-fit: cover; object-position: 50% 12%; }
#s-comp .cp17 .hd.me img.mk { width: 70%; margin-top: 4px; filter: brightness(0) invert(1); }
#s-comp .cp17 > div:not(.hd) { font-size: 20px; }
#s-comp .src { line-height: 1.45; }
'''

STARTUP_CSS += r"""
#s-comp .cp17 { grid-template-rows: 300px repeat(6, 1fr); }
#s-comp .cp17 .hd .ph, #s-comp .cp17 .hd.me .ph { height: 184px !important; flex: 0 0 184px; aspect-ratio: auto; background: #FFFFFF; }
#s-comp .cp17 .hd .ph img, #s-comp .cp17 .hd.me .ph img { width: 100% !important; height: 100% !important; object-fit: contain !important; object-position: 50% 50% !important; padding: 0; filter: none !important; }
#s-comp .cp17 .hd.me { padding-top: 10px; }
"""
