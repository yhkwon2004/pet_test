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

# ── round 10 · Jeonbuk nurse shortage · hospital rollout talks · 2027–2030 schedule & funding
_JB = [('장수', 1.2), ('무주', 1.8), ('완주', 2.0), ('부안', 2.7), ('진안', 2.9), ('순창', 3.1), ('김제', 3.8), ('남원', 3.9), ('군산', 4.5), ('고창', 5.4),
       ('전주 완산', 7.1), ('익산', 7.6), ('전주 덕진', 9.7)]
_jbrows = ''.join(f'<div class="r{" up" if v > 5.84 else ""}"><span>{n}</span><div class="b"><i style="width:{v / 10 * 100:.1f}%"></i><b style="left:{v / 10 * 100:.1f}%">{v:.1f}</b></div></div>' for n, v in _JB)
secs['s-jb'] = '''<section class="slide" id="s-jb" data-sec="1" data-title="전북은 더 심각합니다 — 14개 시군 중 12곳이 전국 평균 미달">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 01</span><b>문제 배경</b>전북권 간호 인력 부족</p>
    <h2 class="ttl">전북은 더 심각합니다 — <em>14개 시군 중 12곳</em>이 전국 평균 미달</h2>
    <div class="body">
      <div class="jb2">
        <div class="card ch">
          <p class="h">인구 1,000명당 활동 간호사 수 <small>전북 시군 · 명</small></p>
          <div class="plot"><div class="avg"><span>전국 평균 5.84명</span></div>''' + _jbrows + '''</div>
          <p class="cf">도 평균 6.1명도 <b>대형병원이 있는 3곳</b>(덕진 · 익산 · 완산)이 끌어올린 수치입니다</p>
        </div>
        <div class="rt">
          <div class="ncard k1"><p class="k">전국 평균에 못 미치는 시군</p><p class="big">12<small>/ 14곳</small></p><p class="tag">장수 1.2명 · 덕진의 1/8</p></div>
          <div class="card k2"><p class="k">100병상 미만 병원 평균 간호사</p><p class="v">11.3<small>명</small></p><p class="d">3교대면 근무조당 <b>3~4명이 병원 전체</b>를 맡습니다</p></div>
          <div class="card k3"><p class="k">병원급 이상 평균 간호사 수</p>
            <div class="hb"><span>전북</span><div><i style="width:53.8%"></i></div><b>103명</b></div>
            <div class="hb n"><span>전국</span><div><i style="width:65.3%"></i></div><b>125명</b></div>
            <div class="hb n"><span>서울</span><div><i style="width:100%"></i></div><b>192명</b></div></div>
        </div>
      </div>
      <p class="pill-o jb2-q">사람을 더 뽑기 어려운 지역일수록, <em>순회 사이의 공백</em>은 더 커집니다 →</p>
    </div>
    <p class="src">출처: 전라일보(2026.5.6) – 건강보험심사평가원 보건의료빅데이터개방시스템, 인구 1,000명당 활동 간호사(기사에 제시된 13개 지역, 전주는 덕진 · 완산구 구분) · 전라일보(2026.5.13) – 대한간호협회, 심평원 병원급 이상 의료기관 간호사 현황 분석</p>
    <p class="pg">3</p>
  </div>
  <div class="note" hidden><p>저희가 있는 전북은 더 심각합니다. 14개 시군 중 12곳이 인구 천 명당 활동 간호사 수 전국 평균 5.84명에 못 미칩니다. 장수는 1.2명으로, 전북대병원이 있는 덕진구의 8분의 1입니다.</p><p>100병상 미만 병원은 평균 간호사가 11.3명이라, 3교대로 나누면 근무조마다 3~4명이 병원 전체를 맡습니다. 사람을 더 뽑기 어려운 지역일수록 순회 사이의 공백은 더 커집니다.</p></div>
</section>'''
secs['s-nurse'] = secs['s-nurse'].replace('한 사람이 수십 명을 돌보는 병동, 그 틈에서는 어떤 일이 벌어지고 있을까요? →', '그리고 저희가 있는 <em>전북</em>은, 이보다 더 심각합니다 →')
secs['s-nurse'] = re.sub(r'(<div class="note" hidden>.*?)(</p></div>)', lambda m: m.group(1) + ' 그리고 저희가 있는 전북은 이보다 더 심각합니다.' + m.group(2), secs['s-nurse'], count=1, flags=re.S)

# MOU slide · LOI card → 전북권 · 호남권 실증 (원광대병원 보급 협의 + 전남대 LOI)
s = secs['s-deal']
s = s.replace('<div class="lab"><p class="k">LOI · 실증 협력</p><b>전남대학교</b><p class="amt sm">실증 거점</p><p class="d">LOI 체결 · 시제품 실증 협력</p></div>',
              '<div class="lab"><p class="k">실증 · 보급 협의</p><b>전북권 · 호남권</b><p class="amt sm">실증 거점</p><p class="d">원광대병원 보급 협의 · 전남대 LOI</p></div>')
s = s.replace('<p class="pill-n dl9-q">유통사 2곳과 <em>약정 · 협약 1억 100만 원</em> — 생산 · 인허가 후 본계약으로</p>', '<p class="pill-n dl9-q">유통사 2곳 <em>약정 · 협약 1억 100만 원</em> + 원광대병원 · 전남대와 <em>전북권 · 호남권 실증</em></p>')
s = s.replace('유통 협약 · 공급 약정 · 실증 협력</p>', '유통 협약 · 공급 약정 · 전북권 · 호남권 실증</p>')
s = s.replace('data-title="유통사 MOU · 공급 약정 · 실증 LOI"', 'data-title="유통사 MOU · 공급 약정 · 전북권 · 호남권 실증"')
s = s.replace('<p>전남대학교와는 LOI를 체결해 실증 거점을 확보했고, 생산과 인허가를 마치면 본계약으로 이어 갑니다.</p>',
              '<p>실증은 전북권과 호남권 두 축입니다. 원광대학교병원을 비롯한 전북권 병원과 보급을 협의하고 있고, 전남대학교와는 LOI로 호남권 실증 거점을 확보했습니다.</p>')
assert "전북권 · 호남권</b>" in s and '두 축입니다' in s and '전남대와 <em>' in s
secs['s-deal'] = s
secs['s-road'] = secs['s-road'].replace('<li>전북 2차 병원 첫 진입</li>', '<li>원광대병원 등 전북권 병원 보급(협의 중)</li>')

# 2027 1Q – 2030 · 창진원 성장단계별 지원체계 계단식 도식 + 단계별 자금 조달
# (stage, period, package, milestone, need, [(kind, amount)])  kind: g 정부지원 · v 투자 · s 매출 · o 자부담
_ST = [('창업준비', '2027 1Q – 2Q', '예비창업패키지', 'KC · 인허가 · 금형', 3, [('g', 2.5), ('o', .5)], ('실증 거점', '원광대병원 · 전남대', '')),
       ('창업초기', '2027 3Q – 2028', '초기창업패키지', '전북권 실증 → 4,000대', 12, [('g', 6), ('v', 3), ('s', 3)], ('SOM', '25~38억 원', '전북 → 호남 · 초기 3년')),
       ('창업성장', '2029 – 2030', '창업도약패키지', '호남 8,000대 → 전국 · 해외', 42, [('g', 3), ('v', 25), ('s', 14)], ('SAM → TAM', '950억 → 25조 원', '국내 38만 병상 → 글로벌'))]
_KN = {'g': '정부지원', 'v': '투자', 's': '매출', 'o': '자부담'}
def _stc(i, st):
    stg, per, pk, ms, need, mix, (mt, mv, md) = st
    bar = ''.join(f'<i class="{k}" style="flex:{a}"></i>' for k, a in mix)
    lg = ''.join(f'<span><i class="{k}"></i>{_KN[k]} {a:g}</span>' for k, a in mix)
    return (f'<div class="sc c{i}" data-b="{i + 1}"><div class="fd"><p class="amt">{need}<small>억 원</small></p><div class="sb">{bar}</div><p class="mx">{lg}</p></div>'
            f'<div class="blk"><p class="stg">{stg}<small>{per}</small></p><b class="pk">{pk}</b><p class="ms">{ms}</p><div class="mkt"><span class="t">{mt}</span><b>{mv}</b>' + (f'<small>{md}</small>' if md else '') + '</div></div></div>')
_ARW = ('<svg class="arw" viewBox="0 0 1728 500" preserveAspectRatio="none" aria-hidden="true">'
        '<defs><linearGradient id="pl12g" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#7FE6F5" stop-opacity=".10"/><stop offset="1" stop-color="#0EA5C6" stop-opacity=".42"/></linearGradient></defs>'
        '<path d="M0 470 L1560 96 L1546 40 L1728 60 L1604 196 L1590 140 L30 500 Z" fill="url(#pl12g)"/></svg>')
_pl = ('<div class="pl12"><div class="stairs">' + _ARW + ''.join(_stc(i, s) for i, s in enumerate(_ST)) + '</div>'
       '<div class="bands"><p class="bl">사업화 지원</p>'
       '<div class="bd" data-b="1" style="grid-column:2/3">창업중심대학 · 모두의 창업</div>'
       '<div class="bd" data-b="2" style="grid-column:3/5">TIPS · 투자연계형 창업패키지 · 초격차 DIPS</div>'
       '<p class="bl">글로벌</p>'
       '<div class="bd gl" data-b="3" style="grid-column:4/5">글로벌 액셀러레이팅 · K-스타트업 센터</div></div></div>')
secs['s-plan'] = '''<section class="slide" id="s-plan" data-sec="9" data-steps="3" data-title="단계별 추진 일정 · 목표 시장(TAM · SAM · SOM) · 소요 자금 조달 계획 — 2027 1Q ~ 2030">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 09</span><b>진입 계획</b>성장 단계 × TAM · SAM · SOM · 사업화 지원 · 자금 조달</p>
    <h2 class="ttl">2027 1Q부터 2030까지, <em>성장 단계마다 시장을 넓힙니다</em></h2>
    <div class="body">''' + _pl + '''
      <p class="pill-n pl12-q" data-b="3">4년 총 소요 57억 원 = 정부지원 11.5억 + 투자 28억 + 매출 17억 + 자부담 0.5억</p>
    </div>
    <p class="src">※ 단계 구분: 창업진흥원 「성장단계별 창업기업 지원체계」 · 금액은 INFUTECH 사업계획(안) 조달 목표 · 보급 대수는 대당 25만 원 기준 목표치(2027~2029 누적 1.25만 대 · 약 31억 원) · TAM · SAM · SOM은 시장 규모 장표와 동일 기준</p>
    <p class="pg">25</p>
  </div>
  <div class="note" hidden><p>추진 일정과 자금, 목표 시장을 창업진흥원의 성장 단계에 맞췄습니다. 2027년 상반기 창업준비 단계는 예비창업패키지 3억 원으로 KC와 인허가를 마치고, 원광대병원과 전남대를 실증 거점으로 삼습니다.</p><p>2028년까지 창업초기에는 초기창업패키지와 TIPS, 시드 투자 12억 원으로 전북에서 호남으로, SOM 25억에서 38억 원을 공략합니다.</p><p>2029년부터 창업성장 단계는 창업도약패키지와 시리즈 A 42억 원으로 국내 SAM 950억 원, 글로벌 TAM 25조 원으로 넓힙니다. 총 57억 원 중 17억 원은 매출로 충당합니다.</p><p>사업화 지원은 창업중심대학과 모두의 창업에서 시작해 TIPS와 초격차 DIPS, 해외 진출 단계의 글로벌 액셀러레이팅까지 이어 갑니다.</p></div>
</section>'''

# 진입 계획 · 발표용 단계 표시 (1 → 4)
_n = iter(range(1, 5))
secs['s-road'] = re.sub(r'<div class="st( on)?">', lambda m: f'<div class="st{m.group(1) or ""}" data-b="{next(_n)}">', secs['s-road'])
secs['s-road'] = secs['s-road'].replace('id="s-road" data-sec="9"', 'id="s-road" data-sec="9" data-steps="4"', 1)
assert secs['s-road'].count('data-b=') == 4 and 'data-steps="4"' in secs['s-road']

# step navigation JS (build.py injects it into the deck script)
STEP_JS = r"""
  function setStep(s, n) {
    if (!+s.dataset.steps) return;
    if (n) s.dataset.step = n; else delete s.dataset.step;
    s.querySelectorAll('[data-b]').forEach(el => { const b = +el.dataset.b;
      el.classList.toggle('b-cur', !!n && b === n); el.classList.toggle('b-past', !!n && b < n); el.classList.toggle('b-fut', !!n && b > n); });
  }
  function go(k, dir) {
    k = Math.max(0, Math.min(slides.length - 1, k));
    const s = slides[k], N = +s.dataset.steps || 0;
    if (N && k !== cur) setStep(s, dir > 0 ? 1 : N);
    show(k);
  }
  function next() { const s = slides[cur], N = +s.dataset.steps || 0, st = +s.dataset.step || 0; if (N && st && st < N) setStep(s, st + 1); else go(cur + 1, 1); }
  function prev() { const s = slides[cur], st = +s.dataset.step || 0; if (st > 1) setStep(s, st - 1); else go(cur - 1, -1); }
"""

_o = []
for sid, sec in ORDER:
    _o.append((sid, sec))
    if sid == 's-nurse': _o.append(('s-jb', 1))
    if sid == 's-road': _o.append(('s-plan', 9))
ORDER = _o
TIMES.update({'s-jb': 22, 's-plan': 34, 's-gap': 28, 's-a4': 32, 's-comp': 30, 's-paper': 24, 's-proof2': 22, 's-team': 26, 's-a5': 24, 's-exp': 26,
              's-bmcost': 20, 's-cost': 22, 's-road': 16, 's-market': 24, 's-limits': 22, 's-impact': 20, 's-price': 20, 's-demo': 20, 's-a2': 18,
              's-pcb': 18, 's-interview': 18})
assert sum(TIMES.values()) == 600, sum(TIMES.values())

STARTUP_CSS += r'''
/* s-jb */
.jb2 { display: grid; grid-template-columns: 1fr 560px; gap: 30px; height: 640px; }
.jb2 .ch { padding: 28px 40px 22px; display: flex; flex-direction: column; }
.jb2 .ch .h { font-size: 26px; font-weight: 800; color: var(--ink); }
.jb2 .ch .h small { margin-left: 8px; font-size: 18px; font-weight: 600; color: var(--mute); }
.jb2 .plot { position: relative; flex: 1; margin: 14px 0 10px; display: flex; flex-direction: column; justify-content: space-between; }
.jb2 .r { display: grid; grid-template-columns: 112px 1fr; align-items: center; gap: 14px; height: 31px; }
.jb2 .r > span { font-size: 19px; font-weight: 700; color: var(--ink2); text-align: right; }
.jb2 .b { position: relative; height: 26px; }
.jb2 .b i { display: block; height: 100%; border-radius: 0 8px 8px 0; background: linear-gradient(90deg, #F59E0B, #F97316); }
.jb2 .r.up .b i { background: #9AAAD0; }
.jb2 .b b { position: absolute; top: 50%; transform: translateY(-50%); margin-left: 10px; font-size: 19px; font-weight: 800; color: #C2410C; }
.jb2 .r.up .b b { color: var(--nv3); }
.jb2 .avg { position: absolute; top: -6px; bottom: -6px; left: calc(126px + (100% - 126px) * .584); border-left: 3px dashed #1E3A8A; z-index: 2; }
.jb2 .avg span { position: absolute; left: 12px; top: 4px; white-space: nowrap; padding: 4px 14px; border-radius: 99px; background: #1E3A8A; color: #FFFFFF; font-size: 17px; font-weight: 800; }
.jb2 .cf { padding-top: 14px; border-top: 1.5px solid var(--line); font-size: 20px; font-weight: 600; color: var(--ink2); }
.jb2 .cf b { color: var(--nv2); }
.jb2 .rt { display: grid; grid-template-rows: 1.15fr 1fr 1fr; gap: 20px; }
.jb2 .k1 { display: flex; flex-direction: column; align-items: center; justify-content: center; }
.jb2 .k1 .k { font-size: 22px; font-weight: 700; color: #C9D3EE; }
.jb2 .k1 .big { font-size: 110px; font-weight: 800; letter-spacing: -.04em; line-height: 1; }
.jb2 .k1 .big small { margin-left: 8px; font-size: 36px; font-weight: 700; letter-spacing: 0; }
.jb2 .k1 .tag { margin-top: 10px; padding: 6px 22px; border-radius: 99px; background: var(--cy); color: var(--nv); font-size: 20px; font-weight: 800; }
.jb2 .k2, .jb2 .k3 { padding: 20px 28px; display: flex; flex-direction: column; justify-content: center; }
.jb2 .k2 .k, .jb2 .k3 .k { font-size: 19px; font-weight: 700; color: var(--mute); }
.jb2 .k2 .v { font-size: 56px; font-weight: 800; color: #C2410C; letter-spacing: -.03em; line-height: 1.1; }
.jb2 .k2 .v small { font-size: .45em; margin-left: 4px; }
.jb2 .k2 .d { font-size: 19px; font-weight: 600; color: var(--ink2); } .jb2 .k2 .d b { color: var(--nv2); }
.jb2 .hb { margin-top: 10px; display: grid; grid-template-columns: 52px 1fr 70px; align-items: center; gap: 10px; }
.jb2 .hb span { font-size: 18px; font-weight: 800; color: var(--ink2); }
.jb2 .hb div { height: 20px; border-radius: 6px; background: #EEF2FB; overflow: hidden; }
.jb2 .hb i { display: block; height: 100%; background: linear-gradient(90deg, #F59E0B, #F97316); }
.jb2 .hb.n i { background: #9AAAD0; }
.jb2 .hb b { font-size: 19px; font-weight: 800; color: var(--ink); text-align: right; }
.jb2-q { margin-top: 26px; }
/* s-plan · staircase */
.pl12 { display: flex; flex-direction: column; gap: 22px; }
.pl12 .stairs { position: relative; flex: none; display: grid; grid-template-columns: 164px repeat(3, 1fr); gap: 0 26px; height: 520px; align-items: end; }
.pl12 .c0 { grid-column: 2; } .pl12 .c1 { grid-column: 3; } .pl12 .c2 { grid-column: 4; }
.pl12 .arw { position: absolute; left: 0; top: 0; width: 100%; height: 100%; z-index: 0; }
.pl12 .sc { position: relative; z-index: 1; display: flex; flex-direction: column; gap: 14px; transform-origin: 50% 100%; }
.pl12 .fd { padding: 0 6px; }
.pl12 .fd .amt { font-size: 64px; font-weight: 800; color: var(--nv); letter-spacing: -.04em; line-height: 1; }
.pl12 .fd .amt small { margin-left: 6px; font-size: 24px; letter-spacing: 0; color: var(--ink2); }
.pl12 .sb { margin-top: 12px; display: flex; gap: 3px; height: 14px; border-radius: 7px; overflow: hidden; }
.pl12 .mx { margin-top: 10px; display: flex; flex-wrap: wrap; gap: 4px 16px; font-size: 18px; font-weight: 700; color: var(--ink2); }
.pl12 .mx span { display: inline-flex; align-items: center; gap: 6px; }
.pl12 .mx i { width: 12px; height: 12px; border-radius: 3px; }
.pl12 i.g { background: #0EA5C6; } .pl12 i.v { background: #1E3A8A; } .pl12 i.s { background: #22C55E; } .pl12 i.o { background: #A3AEC4; }
.pl12 .blk { display: flex; flex-direction: column; justify-content: flex-start; gap: 12px; padding: 26px 28px; border-radius: 22px 22px 0 0; box-shadow: 0 18px 40px rgba(14, 30, 80, .12); }
.pl12 .c0 .blk { height: 250px; background: linear-gradient(160deg, #DCE8FB, #BFD3F7); color: #13307E; }
.pl12 .c1 .blk { height: 310px; background: linear-gradient(160deg, #3B6FE0, #1D4ED8); color: #FFFFFF; }
.pl12 .c2 .blk { height: 370px; background: linear-gradient(160deg, #1E3A8A, #13307E); color: #FFFFFF; }
.pl12 .stg { display: flex; align-items: baseline; gap: 14px; font-size: 36px; font-weight: 800; letter-spacing: -.03em; }
.pl12 .stg small { font-size: 20px; font-weight: 700; letter-spacing: 0; opacity: .8; }
.pl12 .pk { align-self: flex-start; padding: 7px 20px; border-radius: 99px; background: #FFFFFF; color: #13307E; font-size: 24px; font-weight: 800; box-shadow: 0 6px 16px rgba(14, 30, 80, .12); }
.pl12 .c0 .pk { background: #13307E; color: #FFFFFF; }
.pl12 .ms { font-size: 21px; font-weight: 700; opacity: .9; }
.pl12 .c1 .ms, .pl12 .c2 .ms { color: #7FE6F5; opacity: 1; }
.pl12 .bands { flex: none; display: grid; grid-template-columns: 164px repeat(3, 1fr); gap: 12px 26px; }
.pl12 .bl { display: flex; align-items: center; font-size: 19px; font-weight: 800; color: var(--mute); }
.pl12 .bd { display: flex; align-items: center; justify-content: center; height: 50px; border-radius: 12px; background: #EAF1FF; border: 1.5px solid #B9CCF2; color: #1E3A8A; font-size: 20px; font-weight: 800; letter-spacing: -.02em; }
.pl12 .bd.gl { background: #E6FAFD; border-color: #7FDCEB; color: #0B7C95; }
.pl12-q { margin-top: 22px; }
/* step builds (진입 계획 · 단계별 추진) */
[data-b] { transition: opacity .5s ease, transform .55s cubic-bezier(.2, .8, .2, 1), box-shadow .5s ease, filter .5s ease; }
.b-fut { opacity: .13; filter: grayscale(1); }
.pl12 .sc.b-cur { transform: scale(1.05); }
.pl12 .sc.b-cur .blk { box-shadow: 0 0 0 5px #0EA5C6, 0 26px 56px rgba(14, 30, 80, .30); }
.pl12 .bd.b-cur { box-shadow: 0 0 0 3px #0EA5C6; }
#s-road[data-step] .rd10 .st.on i { background: #FFFFFF; color: var(--nv); box-shadow: none; }
#s-road[data-step] .rd10 .st.on ul { background: #FFFFFF; border-color: var(--line); }
#s-road[data-step] .rd10 .st.on li { color: var(--ink2); }
#s-road[data-step] .rd10 .st.on li::before { background: var(--nv2); }
#s-road .rd10 .st.b-cur { transform: scale(1.045); transform-origin: 50% 92%; z-index: 2; }
#s-road .rd10 .st.b-cur i { background: var(--nv) !important; color: #FFFFFF !important; box-shadow: 0 0 0 8px rgba(28, 232, 242, .35) !important; }
#s-road .rd10 .st.b-cur ul { background: var(--nv) !important; border-color: var(--nv) !important; box-shadow: 0 26px 56px rgba(14, 30, 80, .30); }
#s-road .rd10 .st.b-cur li { color: #FFFFFF !important; }
#s-road .rd10 .st.b-cur li::before { background: var(--cy) !important; }
#s-road .rd10 .st.b-cur h3 { color: var(--nv2); }
'''


STARTUP_CSS += r"""
.jb2 .k1 .big { margin-top: 14px; }
"""

STARTUP_CSS += r"""
#s-plan .arw { transition: clip-path .7s cubic-bezier(.2, .8, .2, 1); }
#s-plan[data-step="1"] .arw { clip-path: inset(0 64% 0 0); }
#s-plan[data-step="2"] .arw { clip-path: inset(0 33% 0 0); }
"""

STARTUP_CSS += r"""
.pl12 .blk { padding: 22px 26px; gap: 10px; }
.pl12 .mkt { margin-top: auto; display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 12px; padding: 12px 16px; border-radius: 14px; background: rgba(255, 255, 255, .16); border: 1.5px solid rgba(255, 255, 255, .35); }
.pl12 .c0 .mkt { background: rgba(255, 255, 255, .6); border-color: #9DB8EE; }
.pl12 .mkt .t { padding: 2px 12px; border-radius: 99px; background: #0EA5C6; color: #FFFFFF; font-size: 17px; font-weight: 800; letter-spacing: .06em; align-self: center; }
.pl12 .c0 .mkt .t { background: #13307E; letter-spacing: 0; }
.pl12 .mkt b { font-size: 28px; font-weight: 800; letter-spacing: -.03em; }
.pl12 .c0 .mkt b { font-size: 22px; }
.pl12 .mkt small { width: 100%; font-size: 17px; font-weight: 700; opacity: .85; }
"""

# 전북 장표: 기사 스크랩 중심 · 시군별 수치 그래프는 부록 A4로
_jba = secs['s-jb']
_jba = _jba.replace('<section class="slide" id="s-jb" data-sec="1" data-title="전북은 더 심각합니다 — 14개 시군 중 12곳이 전국 평균 미달">',
                    '<section class="slide ax" id="s-jba" data-sec="13" data-title="전북 시군별 인구 1,000명당 활동 간호사 · 병원급 간호사 수">', 1)
_jba = _jba.replace('<p class="crumb"><span class="kk">Chapter 01</span><b>문제 배경</b>전북권 간호 인력 부족</p>', '<p class="crumb"><span class="kk">Appendix A4</span><b>부록</b>전북권 간호 인력 · 시군별 수치</p>')
_jba = _jba.replace('<p class="pill-o jb2-q">사람을 더 뽑기 어려운 지역일수록, <em>순회 사이의 공백</em>은 더 커집니다 →</p>', '')
_jba = _jba.replace('<p class="pg">3</p>', '<p class="pg">A4</p>')
_jba = re.sub(r'<div class="note" hidden>.*?</div>', '<div class="note" hidden><p>질의응답용 자료입니다. 전북 시군별 인구 천 명당 활동 간호사 수와, 병원급 이상 의료기관의 평균 간호사 수를 전국 · 서울과 비교한 수치입니다.</p></div>', _jba, flags=re.S)
_jba = _jba.replace('<div class="jb2">', '<div class="jb2 jba">')
_jba = _jba.replace('<h2 class="ttl">전북은 더 심각합니다 — <em>14개 시군 중 12곳</em>이 전국 평균 미달</h2>', '<h2 class="ttl">시군별로 보면, <em>대형병원이 있는 3곳</em>만 전국 평균을 넘습니다</h2>')
assert '대형병원이 있는 3곳</em>만' in _jba
assert 'id="s-jba"' in _jba and 'A4' in _jba
secs['s-jba'] = _jba

secs['s-jb'] = '''<section class="slide" id="s-jb" data-sec="1" data-title="전북은 더 심각합니다 — 14개 시군 중 12곳이 전국 평균 미달">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 01</span><b>문제 배경</b>전북권 간호 인력 부족</p>
    <h2 class="ttl">전북은 더 심각합니다 — <em>14개 시군 중 12곳</em>이 전국 평균 미달</h2>
    <div class="body">
      <div class="jb3">
        <div class="clips">
          <figure class="clp c1"><span class="tp"></span><img src="media/news-jb-1.png" alt="전라일보 2026.5.6 — 전북지역 시군 14곳 중 12곳 간호사 인력난…전국 평균 못 미쳐"></figure>
          <figure class="clp c2"><span class="tp"></span><img src="media/news-jb-2.png" alt="전북지역은 14개 시군 중 12곳에서 인구 1,000명당 활동 간호사 수가 전국 평균(5.84명)에 못 미칠 정도로 인력난"></figure>
          <figure class="clp c3"><span class="tp"></span><img src="media/news-jb-3.png" alt="간호사신문 2026.8.21 — 우리 동네엔 왜 간호사가 없을까"></figure>
        </div>
        <div class="rt">
          <div class="sx jn1"><p class="k">전국 평균에 못 미치는 시군</p><p class="big"><b>12</b><small>/ 14곳</small></p><p class="d">인구 1,000명당 활동 간호사 5.84명 미만</p></div>
          <div class="sx jn2"><p class="k">100병상 미만 병원 평균 간호사</p><p class="big"><b>11.3</b><small>명</small></p><p class="d">3교대면 근무조당 <em>3~4명이 병원 전체</em>를 맡습니다</p></div>
        </div>
      </div>
      <p class="pill-o jb3-q">사람을 더 뽑기 어려운 지역일수록, <em>순회 사이의 공백</em>은 더 커집니다 →</p>
    </div>
    <p class="src">출처: 전라일보(2026.5.6 · 5.13) – 건강보험심사평가원 보건의료빅데이터개방시스템 · 대한간호협회 분석 · 간호사신문(2026.8.21) · 기사 검색 화면 갈무리 · 시군별 수치는 부록 A4</p>
    <p class="pg">3</p>
  </div>
  <div class="note" hidden><p>저희가 있는 전북은 더 심각합니다. 지역 언론도 이렇게 보도하고 있습니다. 14개 시군 중 12곳이 인구 천 명당 활동 간호사 수 전국 평균 5.84명에 못 미치고, 대형병원이 있는 일부 지역에만 인력이 쏠립니다.</p><p>100병상 미만 병원은 평균 간호사가 11.3명이라, 3교대로 나누면 근무조마다 3~4명이 병원 전체를 맡습니다. 사람을 더 뽑기 어려운 지역일수록 순회 사이의 공백은 더 커집니다.</p></div>
</section>'''

ORDER = [o for o in ORDER if o[0] != 's-road'] + [('s-jba', 13)]
TIMES.pop('s-road', None)
TIMES.update({'s-plan': 40, 's-jb': 26, 's-deal': 30})
assert sum(TIMES.values()) == 600, sum(TIMES.values())

STARTUP_CSS += r"""
/* s-jb · news clippings */
.jb3 { display: grid; grid-template-columns: 1fr 600px; gap: 40px; height: 630px; align-items: center; }
.jb3 .clips { display: flex; flex-direction: column; gap: 24px; padding: 6px 0 0 6px; }
.jb3 .clp { position: relative; margin: 0; padding: 16px 20px; background: #FFFFFF; border-radius: 6px; box-shadow: 0 2px 0 #E3E9F4, 0 18px 40px rgba(14, 30, 80, .14); }
.jb3 .clp img { display: block; width: 100%; height: auto; }
.jb3 .c1 { transform: rotate(-1.4deg); width: 840px; }
.jb3 .c2 { transform: rotate(.8deg); width: 900px; margin-left: 110px; border-left: 6px solid #F59E0B; }
.jb3 .c3 { transform: rotate(-.6deg); width: 840px; margin-left: 30px; }
.jb3 .tp { position: absolute; top: -12px; left: 50%; width: 110px; height: 26px; margin-left: -55px; background: rgba(127, 230, 245, .55); transform: rotate(-3deg); }
.jb3 .rt { display: grid; grid-template-rows: 1.2fr 1fr; gap: 24px; height: 600px; }
.jb3 .k1 { display: flex; flex-direction: column; align-items: center; justify-content: center; }
.jb3 .k1 .k { font-size: 24px; font-weight: 700; color: #C9D3EE; }
.jb3 .k1 .big { margin-top: 14px; font-size: 130px; font-weight: 800; letter-spacing: -.04em; line-height: 1; }
.jb3 .k1 .big small { margin-left: 8px; font-size: 40px; font-weight: 700; letter-spacing: 0; }
.jb3 .k1 .tag { margin-top: 16px; padding: 7px 24px; border-radius: 99px; background: var(--cy); color: var(--nv); font-size: 21px; font-weight: 800; }
.jb3 .k2 { padding: 26px 34px; display: flex; flex-direction: column; justify-content: center; }
.jb3 .k2 .k { font-size: 21px; font-weight: 700; color: var(--mute); }
.jb3 .k2 .v { font-size: 76px; font-weight: 800; color: #C2410C; letter-spacing: -.03em; line-height: 1.1; }
.jb3 .k2 .v small { font-size: .42em; margin-left: 4px; }
.jb3 .k2 .d { font-size: 22px; font-weight: 600; color: var(--ink2); } .jb3 .k2 .d b { color: var(--nv2); }
.jb3-q { margin-top: 26px; }
#s-jba .jb2 { height: 700px; }
"""

STARTUP_CSS += r"""
/* s-jb · open stats (no boxes) */
.jb3 .rt { display: flex; flex-direction: column; justify-content: center; gap: 0; height: auto; padding-left: 44px; border-left: 3px solid #DCE4F3; }
.jb3 .sx { padding: 30px 0; }
.jb3 .sx + .sx { border-top: 1.5px solid #E3E9F4; }
.jb3 .sx .k { font-size: 24px; font-weight: 700; color: var(--mute); }
.jb3 .sx .big { margin-top: 6px; display: flex; align-items: baseline; gap: 10px; line-height: 1; }
.jb3 .sx .big b { font-size: 150px; font-weight: 800; letter-spacing: -.05em; color: #1E3A8A; }
.jb3 .jn2 .big b { font-size: 120px; color: #C2410C; }
.jb3 .sx .big small { font-size: 44px; font-weight: 800; color: var(--ink2); letter-spacing: -.02em; }
.jb3 .sx .d { margin-top: 14px; font-size: 23px; font-weight: 600; color: var(--ink2); }
.jb3 .sx .d em { font-style: normal; font-weight: 800; color: #1D4ED8; }
"""

# ── 전체 다듬기 (상자 덜어내기 · 여백) ─────────────────────────────────────────────
# s-limits: 동물용 펌프 사진 → 사람용 인퓨전 펌프(B. Braun Space, CC BY-SA)
secs['s-limits'] = secs['s-limits'].replace('<img src="media/pump-full.webp" alt="병상 옆 인퓨전 펌프">', '<img src="media/pump-human.webp" alt="인퓨전 펌프 예시 — B. Braun Space">')
secs['s-limits'] = secs['s-limits'].replace('· 실사용 한계 – 현장 간호사 인터뷰 기준</p>', '· 실사용 한계 – 현장 간호사 인터뷰 기준 · 사진: 펌프 예시 B. Braun Space © TorbenM / Wikimedia Commons(CC BY-SA 3.0)</p>')
assert 'pump-human.webp' in secs['s-limits'] and 'TorbenM' in secs['s-limits']
# s-bmcost: 상자 없이 도식만 크게 + 한 줄 요약
secs['s-bmcost'] = secs['s-bmcost'].replace('</svg></div>\n    </div>', '</svg></div>\n      <p class="pill-n bc-q">제품은 유통으로, 매출은 구독으로, 데이터는 다시 AI로 — <em>한 흐름으로 돌아갑니다</em></p>\n    </div>', 1)
assert 'bc-q' in secs['s-bmcost']

STARTUP_CSS += r"""
/* open layouts: fewer boxes, more air */
#s-nurse .s2 > .card { background: none; border: 0; box-shadow: none; padding-left: 56px; border-left: 3px solid #DCE4F3; border-radius: 0; }
#s-safety .hd-n, #s-limits .hd-n { height: auto; justify-content: flex-start; padding: 0 0 12px; border-radius: 0; background: none; color: var(--nv); border-bottom: 3px solid var(--nv); font-size: 28px; }
#s-safety .s3 .card { background: none; border: 0; box-shadow: none; padding: 26px 10px 10px; }
#s-safety .s3 .col + .col .card { padding-left: 30px; }
#s-limits .s8 .it { background: none; padding: 18px 8px; border-radius: 0; }
#s-limits .s8 .it + .it { border-top: 1.5px solid #E3E9F4; }
#s-bmcost .bcd { background: none; border: 0; box-shadow: none; padding: 10px 0 0; }
#s-bmcost .bc-q { margin-top: 18px; }
"""

# s-price: 1/4 강조 · 상자 덜어내기
secs['s-price'] = secs['s-price'].replace('<em>감시 · 알림 · 일반 병상 전체</em></div>', '<em>감시 · 알림 · 일반 병상 전체</em></div>\n          <p class="q4"><b>1/4</b><span>가격으로<br>펌프 없는 병상까지</span></p>', 1)
assert 'class="q4"' in secs['s-price']
STARTUP_CSS += r"""
#s-price .pr8 > .card { background: none; border: 0; box-shadow: none; }
#s-price .pr8 > .card.c1 { position: relative; padding-left: 0; }
#s-price .pr8 > .card.c3 { border-left: 3px solid #DCE4F3; border-radius: 0; padding-left: 52px; }
#s-price .q4 { position: absolute; right: 30px; top: 300px; display: flex; align-items: center; gap: 18px; }
#s-price .q4 b { font-size: 150px; font-weight: 800; letter-spacing: -.05em; line-height: 1; color: #1D4ED8; }
#s-price .q4 span { font-size: 24px; font-weight: 700; color: var(--ink2); line-height: 1.4; }
"""

# ───────── round 15: 13 · 간호학과 협력 학습 + 전남대학교 동물병원 실증 (sketch layout) ─────────
_CK = '<svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="19"/><path d="M15 24l6 6 12-13"/></svg>'
secs['s-exp'] = '''<section class="slide" id="s-exp" data-sec="6" data-title="간호학과 협력 학습 · 전남대학교 동물병원 실증 — 250회 → 2만 회">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 06</span><b>검증 · 성과</b>간호학과 협력 학습 · 동물 임상 실증</p>
    <h2 class="ttl">간호학과와 함께 학습하고, <em>동물 임상</em>에서 먼저 검증합니다</h2>
    <div class="ex13"><div class="e3b">
      <div class="e3l">
        <p class="e3tg"><i>01</i>간호학과 협력 · 알고리즘 학습</p>
        <figure class="e3ph"><img src="media/team-lab.webp" alt="원광대학교 간호학과 학생들과 함께한 실험 — 테이블 위 INFU RETRO 모듈"><figcaption>원광대 간호학과 학생들과 함께한 실험</figcaption></figure>
        <div class="e3st">
          <div><b>30<small>종</small></b><span>약물 테스트</span></div>
          <div><b>2,000<small>시간</small></b><span>모의 마네킹 강화학습</span></div>
        </div>
      </div>
      <div class="e3r">
        <p class="e3tg"><i>02</i>동물 임상 실증 · 진행 예정</p>
        <figure class="e3ph jv"><img src="media/jnu-vet.webp" alt="전남대학교 동물병원 앞에서 든 INFU RETRO 모듈"><figcaption>전남대학교 동물병원</figcaption></figure>
        <div class="e3ct"><div><span>현재 검증</span><b class="a">250<small>회</small></b></div><svg class="ar" viewBox="0 0 90 30"><path d="M4 15h74M64 4l14 11-14 11"/></svg><div><span>실증 목표</span><b class="g">20,000<small>회</small></b></div></div>
        <div class="e3ck">
          <p class="e3cl">실증에서 확인할 것</p>
          <div><i>''' + _CK + '''</i><p><b>간호사 순회 시간 감소</b><span>실제 업무가 줄어드는지 · 효용성 체크</span></p></div>
          <div><i>''' + _CK + '''</i><p><b>미탐지 · 오류 대응</b><span>놓친 이상과 조치 과정 · 문제 체크</span></p></div>
        </div>
      </div>
    </div>
    <p class="pill-n e3q">간호학과와 학습한 알고리즘을 <em>동물 임상에서 먼저 검증</em>하고, 사람 병상으로 넓힙니다</p></div>
    <p class="pg">13</p>
  </div>
  <div class="note" hidden><p>이 알고리즘은 원광대 간호학과와 함께 학습시켰습니다. 모의 마네킹으로 2,000시간 강화학습을 하고, 약물 30종으로 테스트했습니다.</p><p>검증은 동물 임상에서 먼저 합니다. 지금까지 250회를 검증했고, 전남대학교 동물병원에서 2만 회를 목표로 실증할 예정입니다. 여기서 미탐지 같은 오류에 어떻게 대응하는지, 간호사 순회 시간이 실제로 줄어드는지를 확인합니다.</p></div>
</section>'''
STARTUP_CSS += r"""
.ex13 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: flex; flex-direction: column; gap: 28px; }
.ex13 .e3b { flex: 1; min-height: 0; display: grid; grid-template-columns: 860px 1fr; gap: 60px; }
.ex13 .e3l, .ex13 .e3r { display: flex; flex-direction: column; min-height: 0; }
.ex13 .e3r { border-left: 3px solid #DCE4F3; padding-left: 60px; }
.ex13 .e3tg { display: flex; align-items: center; gap: 14px; margin: 0 0 18px; font-size: 26px; font-weight: 800; color: var(--nv); letter-spacing: -.01em; }
.ex13 .e3tg i { font-style: normal; display: inline-flex; align-items: center; justify-content: center; width: 44px; height: 44px; border-radius: 12px; background: #1D4ED8; color: #FFFFFF; font-size: 20px; }
.ex13 .e3ph { margin: 0; position: relative; overflow: hidden; border-radius: 22px; flex: 1; min-height: 0; }
.ex13 .e3ph img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 45%; display: block; }
.ex13 .e3ph.jv { flex: 0 0 330px; }
.ex13 .e3ph.jv img { object-position: 50% 30%; }
.ex13 .e3ph figcaption { position: absolute; left: 16px; bottom: 16px; padding: 8px 18px; border-radius: 99px; background: #1E3A8A; color: #FFFFFF; font-size: 19px; font-weight: 700; }
.ex13 .e3st { display: grid; grid-template-columns: 1fr 1fr; margin-top: 24px; }
.ex13 .e3st > div { display: flex; align-items: baseline; gap: 16px; }
.ex13 .e3st > div + div { border-left: 3px solid #DCE4F3; padding-left: 36px; }
.ex13 .e3st b { font-size: 68px; font-weight: 800; letter-spacing: -.04em; color: #1D4ED8; line-height: 1; }
.ex13 .e3st b small, .ex13 .e3ct b small { font-size: .42em; font-weight: 700; margin-left: 4px; letter-spacing: 0; }
.ex13 .e3st span { font-size: 23px; font-weight: 700; color: var(--ink2); }
.ex13 .e3ct { display: flex; align-items: center; gap: 26px; margin: 22px 0 8px; }
.ex13 .e3ct span { display: block; font-size: 20px; font-weight: 700; color: var(--ink3, #6B7A99); margin-bottom: 4px; }
.ex13 .e3ct b { font-size: 64px; font-weight: 800; letter-spacing: -.04em; line-height: 1; }
.ex13 .e3ct b.a { color: #94A3C4; }
.ex13 .e3ct b.g { color: #1D4ED8; }
.ex13 .e3ct .ar { width: 90px; height: 30px; fill: none; stroke: #1D4ED8; stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; margin-top: 26px; }
.ex13 .e3ck { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; margin-top: auto; padding-top: 20px; border-top: 1.5px solid #E3E9F4; }
.ex13 .e3ck > div { display: flex; gap: 14px; align-items: flex-start; }
.ex13 .e3ck i svg { width: 40px; height: 40px; fill: none; stroke: #1D4ED8; stroke-width: 3.4; stroke-linecap: round; stroke-linejoin: round; }
.ex13 .e3ck p { margin: 0; }
.ex13 .e3ck b { display: block; font-size: 25px; font-weight: 800; color: var(--nv); letter-spacing: -.02em; }
.ex13 .e3ck span { display: block; margin-top: 6px; font-size: 19px; color: var(--ink2); line-height: 1.4; }
.ex13 .e3cl { grid-column: 1 / -1; margin: 0 0 -8px; font-size: 20px; font-weight: 800; color: #1D4ED8; letter-spacing: .02em; }
.e3q { margin: 0; flex: 0 0 76px; text-align: center; }
"""

# ───────── round 16: 13 하단 = 두 문제 → 동물병원 임상 검증 수렴 도식 · 순서 이동(논문 → 알고리즘 뒤, MOU → 실증 뒤) ─────────
_s = secs['s-exp']
_s = re.sub(r'<div class="e3ck">.*?</div>\s*</div>\s*</div>\s*</div>\s*(?=<p class="pill-n e3q">)', '''<div class="e3cv">
          <svg class="cvl" viewBox="0 0 745 250"><path d="M140 104 V164 H270"/><path d="M256 151 L272 164 L256 177"/><path d="M605 104 V164 H475"/><path d="M489 151 L473 164 L489 177"/></svg>
          <div class="cvb b1"><span>효용성 체크</span><b>간호사 순회 시간 감소</b></div>
          <div class="cvb b2"><span>문제 체크</span><b>미탐지 · 오류 대응</b></div>
          <div class="cvc"><svg viewBox="0 0 48 48"><path d="M24 5l15 6v11c0 10-6.5 17.5-15 21-8.5-3.5-15-11-15-21V11z"/><path d="M16.5 24l5.5 5.5 10-11"/></svg><b>동물병원<br>임상 검증</b></div>
        </div>
      </div>
    </div>
    ''', _s, count=1, flags=re.S)
secs['s-exp'] = _s
STARTUP_CSS += r"""
.ex13 .e3ph.jv { flex: 0 0 248px; }
.ex13 .e3ct { margin: 16px 0 0; }
.ex13 .e3ct b { font-size: 56px; }
.ex13 .e3cv { position: relative; width: 745px; height: 250px; margin-top: auto; }
.ex13 .e3cv .cvl { position: absolute; inset: 0; width: 745px; height: 250px; fill: none; stroke: #94A3C4; stroke-width: 5; stroke-linecap: round; stroke-linejoin: round; }
.ex13 .cvb { position: absolute; top: 0; width: 290px; height: 104px; border-radius: 14px; color: #FFFFFF; display: flex; flex-direction: column; justify-content: center; padding: 0 24px; box-shadow: 0 12px 26px rgba(17, 40, 110, .18); }
.ex13 .cvb.b1 { left: 0; background: #1D4ED8; }
.ex13 .cvb.b2 { right: 0; background: #EA580C; }
.ex13 .cvb span { font-size: 18px; font-weight: 700; opacity: .85; }
.ex13 .cvb b { font-size: 27px; font-weight: 800; letter-spacing: -.02em; margin-top: 4px; white-space: nowrap; }
.ex13 .cvc { position: absolute; left: 50%; bottom: 0; width: 172px; height: 172px; margin-left: -86px; border-radius: 50%; background: #1E3A8A; color: #FFFFFF; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; box-shadow: 0 14px 30px rgba(17, 40, 110, .25); }
.ex13 .cvc svg { width: 44px; height: 44px; fill: none; stroke: #7DD3FC; stroke-width: 3.2; stroke-linecap: round; stroke-linejoin: round; }
.ex13 .cvc b { font-size: 22px; font-weight: 800; text-align: center; line-height: 1.3; }
"""

# order: 논문 · 특허 → 알고리즘 다음 / MOU → 동물 임상 실증 다음
_ids = [o[0] for o in ORDER]
_sec = dict(ORDER)
_main = [i for i in _ids if _sec[i] != 13 and i not in ('s-paper', 's-deal')]
_main.insert(_main.index('s-a4') + 1, 's-paper')
_main.insert(_main.index('s-exp') + 1, 's-deal')
_sec['s-paper'] = 5; _sec['s-deal'] = 6
ORDER = [(i, _sec[i]) for i in _main] + [(i, 13) for i in _ids if _sec[i] == 13]
secs['s-paper'] = secs['s-paper'].replace('data-sec="6"', 'data-sec="5"', 1).replace('Chapter 06</span><b>검증 · 성과</b>', 'Chapter 05</span><b>기술 소개</b>', 1)
secs['s-deal'] = secs['s-deal'].replace('data-sec="8"', 'data-sec="6"', 1).replace('Chapter 08</span><b>MOU · LOI</b>', 'Chapter 06</span><b>검증 · 성과</b>', 1)
for _sid, _a, _b in [('s-plan', '09', '08'), ('s-impact', '10', '09'), ('s-team', '11', '10')]:
    secs[_sid] = secs[_sid].replace(f'Chapter {_a}</span>', f'Chapter {_b}</span>', 1)
secs['s-a5'] = secs['s-a5'].replace('<p>그래서 느리다, 빠르다가 아니라', '<p>이 알고리즘으로 느리다, 빠르다가 아니라', 1)
secs['s-deal'] = secs['s-deal'].replace('<p>시장의 필요는 실제 협약으로 이어졌습니다.', '<p>현장의 필요는 실제 협약으로도 이어졌습니다.', 1)

# ───────── round 17: 13 · 좌측 수치를 사진 아래 띠로 정돈 · 동물병원 사진은 제품을 든 손이 보이게 ─────────
_s = secs['s-exp']
_s = re.sub(r'<div class="e3st">.*?</div>\s*</div>\s*</div>', '''<div class="e3st">
          <div><span>약물 테스트</span><b>30<small>종</small></b></div>
          <div><span>모의 마네킹 강화학습</span><b>2,000<small>시간</small></b></div>
        </div>
      </div>''', _s, count=1, flags=re.S)
_s = re.sub(r'<figure class="e3ph jv">.*?</figure>\s*<div class="e3ct">.*?</div></div>', '''<div class="e3r1">
          <figure class="e3ph jv"><img src="media/jnu-vet.webp" alt="전남대학교 동물병원 앞에서 손에 든 INFU RETRO 모듈"><figcaption>전남대학교 동물병원</figcaption></figure>
          <div class="e3ct"><div><span>현재 검증</span><b class="a">250<small>회</small></b></div><svg class="ar" viewBox="0 0 30 52"><path d="M15 4v42M5 34l10 12 10-12"/></svg><div><span>실증 목표</span><b class="g">20,000<small>회</small></b></div></div>
        </div>''', _s, count=1, flags=re.S)
_s = _s.replace('<svg class="cvl" viewBox="0 0 745 250"><path d="M140 104 V164 H270"/><path d="M256 151 L272 164 L256 177"/><path d="M605 104 V164 H475"/><path d="M489 151 L473 164 L489 177"/></svg>',
                '<svg class="cvl" viewBox="0 0 745 200"><path d="M140 86 V130 H290"/><path d="M276 117 L292 130 L276 143"/><path d="M605 86 V130 H455"/><path d="M469 117 L453 130 L469 143"/></svg>', 1)
secs['s-exp'] = _s
STARTUP_CSS += r"""
.ex13 .e3l .e3ph { border-radius: 22px 22px 0 0; }
.ex13 .e3st { margin: 0; display: grid; grid-template-columns: 1fr 1fr; background: #FFFFFF; border: 1.5px solid #E3E9F4; border-top: 0; border-radius: 0 0 22px 22px; padding: 22px 0 24px; box-shadow: 0 12px 28px rgba(17, 40, 110, .06); }
.ex13 .e3st > div { display: flex; flex-direction: column; align-items: center; gap: 8px; }
.ex13 .e3st > div + div { border-left: 2px solid #E3E9F4; padding-left: 0; }
.ex13 .e3st span { font-size: 21px; font-weight: 700; color: var(--ink2); }
.ex13 .e3st b { font-size: 62px; }
.ex13 .e3r1 { display: flex; gap: 40px; flex: 0 0 384px; }
.ex13 .e3ph.jv { flex: 0 0 410px; height: 384px; }
.ex13 .e3ph.jv img { object-position: 50% 50%; }
.ex13 .e3ct { flex: 1; flex-direction: column; align-items: flex-start; justify-content: center; gap: 10px; margin: 0; }
.ex13 .e3ct .ar { width: 30px; height: 52px; margin: 0 0 0 18px; }
.ex13 .e3ct b { font-size: 60px; }
.ex13 .e3cv { height: 200px; }
.ex13 .e3cv .cvl { height: 200px; }
.ex13 .cvb { height: 86px; }
.ex13 .cvc { width: 140px; height: 140px; margin-left: -70px; gap: 4px; }
.ex13 .cvc svg { width: 34px; height: 34px; }
.ex13 .cvc b { font-size: 19px; }
"""
STARTUP_CSS += r"""
.ex13 .e3r1 { gap: 30px; }
.ex13 .e3ph.jv { flex: 0 0 470px; }
.ex13 .e3ph.jv img { object-position: 0% 100%; }
.ex13 .e3ph.jv figcaption { left: auto; right: 16px; }
"""
STARTUP_CSS += r"""
.ex13 .e3ct > div { display: flex; flex-direction: column; align-items: flex-start; gap: 6px; }
.ex13 .e3ct span { margin: 0; }
"""

# ───────── round 18: 17 · U300 멘토링 — ㈜케이에이치메디케어 고결 대표 · 의료기기 AI 인증 · 가이드라인 준비 ─────────
_s = secs['s-proof2']
_s = _s.replace('data-title="성과 ② — 모두의창업 2R · U300 선발 · 방송 · 홍보 영상"', 'data-title="성과 ② — 모두의창업 2R · U300 선발 · 의료기기 인증 멘토링 · 방송 · 홍보 영상"', 1)
_s = _s.replace('창업 프로그램 선발 · 지역 방송 · 홍보 영상</p>', '창업 프로그램 선발 · U300 멘토링 · 지역 방송 · 홍보 영상</p>', 1)
_s = re.sub(r'<h2 class="ttl">.*?</h2>', '<h2 class="ttl">모두의창업 2R · <em>U300 선발</em>, 인증 멘토링과 방송 · 홍보 영상까지</h2>', _s, count=1, flags=re.S)
_s = re.sub(r'(<div class="card lg">.*?</div></div>)', r'''<div class="pm17r">\1
        <div class="card mtr"><figure><img src="media/u300-mentor.webp" alt="U300 멘토링 화상 회의 — 디지털의료기기 품목분류 기준 검토"><figcaption>U300 멘토링</figcaption></figure><div class="tx"><b>㈜케이에이치메디케어 고결 대표</b><span>의료기기 AI 장비 <em>인증 · 가이드라인</em>에 맞춰 확인 · 준비 중</span></div></div>
      </div>''', _s, count=1, flags=re.S)
_s = _s.replace('지역 방송 인터뷰 화면 · 모두의창업 전북 홍보 영상</p>', 'U300 멘토링 화상 회의 화면 · 지역 방송 인터뷰 화면 · 모두의창업 전북 홍보 영상</p>', 1)
_s = re.sub(r'(<div class="note" hidden><p>모두의창업 1기 2라운드에 진출했고, 학생 창업유망팀 U300에 최종 선발됐습니다.)</p>',
            r'\1 U300 멘토링으로 케이에이치메디케어 고결 대표님과 함께, 의료기기 AI 장비의 인증과 가이드라인에 맞춰 확인하며 인증을 준비하고 있습니다.</p>', _s, count=1)
secs['s-proof2'] = _s
TIMES.update({'s-proof2': TIMES['s-proof2'] + 6, 's-plan': TIMES['s-plan'] - 2, 's-comp': TIMES['s-comp'] - 2, 's-proof': TIMES['s-proof'] - 2})
assert sum(TIMES.values()) == 600, sum(TIMES.values())
STARTUP_CSS += r"""
.pm15 { grid-template-rows: 320px 1fr; }
.pm15 .pm17r { grid-column: 1; grid-row: 1; display: grid; grid-template-columns: 420px 1fr; gap: 20px; min-height: 0; }
.pm15 .pm17r .lg { flex-direction: column; align-items: flex-start; justify-content: center; gap: 22px; padding: 24px 28px; }
.pm15 .pm17r .lg .im img { height: 72px; max-width: 360px; }
.pm15 .pm17r .lg .tg { flex-direction: row; gap: 10px; }
.pm15 .pm17r .lg .tg span { font-size: 20px; padding: 10px 18px; }
.pm15 .mtr { display: flex; flex-direction: column; overflow: hidden; padding: 0; }
.pm15 .mtr figure { margin: 0; position: relative; flex: 0 0 176px; overflow: hidden; }
.pm15 .mtr figure img { width: 100%; height: 100%; object-fit: cover; object-position: 30% 50%; display: block; }
.pm15 .mtr figcaption { top: 14px; left: 14px; bottom: auto; padding: 6px 16px; font-size: 17px; }
.pm15 .mtr .tx { flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 8px; padding: 0 24px; }
.pm15 .mtr .tx b { font-size: 25px; font-weight: 800; color: var(--nv); letter-spacing: -.02em; }
.pm15 .mtr .tx span { font-size: 20px; font-weight: 600; color: var(--ink2); line-height: 1.45; }
.pm15 .mtr .tx em { font-style: normal; color: #1D4ED8; font-weight: 800; }
.pm15 .tv img { object-position: 50% 88%; }
"""
STARTUP_CSS += ".pm15 .mtr figcaption { top: auto; bottom: 12px; left: auto; right: 14px; }\n"
TIMES.update({'s-proof2': TIMES['s-proof2'] - 2, 's-plan': TIMES['s-plan'] + 2})
assert sum(TIMES.values()) == 600

# 17 · 멘토링 사진 크게: 방송 인터뷰를 위로, 멘토링을 아래 큰 칸으로
_s = secs['s-proof2']
_tv = re.search(r'\s*<figure class="card tv">.*?</figure>', _s, re.S).group(0)
_mt = re.search(r'\s*<div class="card mtr">.*?</div></div>', _s, re.S).group(0)
_s = _s.replace(_tv, '', 1).replace(_mt, _tv, 1)
_s = _s.replace('</div>\n      </div>', '</div>' + _mt + '\n      </div>', 1) if False else _s
_s = re.sub(r'(<div class="pm17r">.*?' + re.escape(_tv.strip()) + r'\s*</div>)', lambda m: m.group(1) + _mt, _s, count=1, flags=re.S)
_s = _s.replace('<div class="tx"><b>㈜케이에이치메디케어 고결 대표</b>', '<div class="tx"><p class="k">U300 멘토링</p><b>㈜케이에이치메디케어<br>고결 대표</b>', 1)
secs['s-proof2'] = _s
STARTUP_CSS += r"""
.pm15 .pm17r { grid-template-columns: 420px 1fr; }
.pm15 .pm17r .tv { grid-column: auto; grid-row: auto; }
.pm15 .pm17r .tv img { object-position: 50% 50%; }
.pm15 .pm17r .tv figcaption { top: 12px; left: 12px; padding: 6px 14px; font-size: 16px; }
.pm15 .mtr { grid-column: 1; grid-row: 2; flex-direction: row; min-height: 0; }
.pm15 .mtr figure { flex: 0 0 664px; height: 100%; }
.pm15 .mtr figure img { object-position: 50% 0%; }
.pm15 .mtr figcaption { display: none; }
.pm15 .mtr .tx { padding: 0 30px; gap: 14px; }
.pm15 .mtr .tx .k { align-self: flex-start; margin: 0; padding: 7px 16px; border-radius: 99px; background: #1E3A8A; color: #FFFFFF; font-size: 18px; font-weight: 800; }
.pm15 .mtr .tx b { font-size: 28px; line-height: 1.3; }
.pm15 .mtr .tx span { font-size: 21px; }
"""

# 17 · 방송 인터뷰 제거 → 로고 카드가 윗줄 전체, 멘토링 사진 더 크게
_s = secs['s-proof2']
_s = re.sub(r'\s*<figure class="card tv">.*?</figure>', '', _s, count=1, flags=re.S)
_s = _s.replace(' · 지역 방송 인터뷰 화면', '', 1).replace('U300 멘토링 · 지역 방송 · 홍보 영상</p>', 'U300 멘토링 · 홍보 영상</p>', 1)
_s = _s.replace('인증 멘토링과 방송 · 홍보 영상까지</h2>', '인증 멘토링과 홍보 영상까지</h2>', 1)
_s = _s.replace('<p>지역 방송 인터뷰와 모두의창업 전북 홍보 영상에서도', '<p>모두의창업 전북 홍보 영상에서도', 1)
_s = _s.replace('data-title="성과 ② — 모두의창업 2R · U300 선발 · 의료기기 인증 멘토링 · 방송 · 홍보 영상"', 'data-title="성과 ② — 모두의창업 2R · U300 선발 · 의료기기 인증 멘토링 · 홍보 영상"', 1)
secs['s-proof2'] = _s
STARTUP_CSS += r"""
.pm15 { grid-template-rows: 230px 1fr; }
.pm15 .pm17r { grid-template-columns: 1fr; }
.pm15 .pm17r .lg { flex-direction: row; align-items: center; justify-content: space-between; padding: 24px 44px; }
.pm15 .pm17r .lg .im img { height: 80px; max-width: 560px; }
.pm15 .pm17r .lg .tg { flex-direction: column; gap: 12px; }
.pm15 .pm17r .lg .tg span { font-size: 24px; padding: 12px 26px; }
.pm15 .mtr figure { flex: 0 0 740px; }
.pm15 .mtr .tx { padding: 0 26px; }
.pm15 .mtr .tx b { font-size: 26px; }
.pm15 .mtr .tx span { font-size: 20px; }
"""
STARTUP_CSS += r"""
.pm15 .mtr figure { flex: 0 0 696px; }
.pm15 .mtr .tx { padding: 0 24px 0 28px; }
.pm15 .mtr .tx b { font-size: 24px; white-space: nowrap; }
"""
STARTUP_CSS += ".pm15 .mtr figure img { object-position: 0% 0%; }\n"

# ───────── round 19: 17 멘토링 = 사진 전체 + 반투명 설명(좌하단) · 팀 페이지 인원 정리 ─────────
STARTUP_CSS += r"""
.pm15 .mtr { position: relative; display: block; background: #6E6E6E; }
.pm15 .mtr figure { position: absolute; inset: 0; height: auto; }
.pm15 .mtr figure img { object-fit: cover; object-position: 0% 0%; }
.pm15 .mtr .tx { position: absolute; left: 18px; bottom: 18px; width: 470px; padding: 18px 24px 20px; gap: 6px; border-radius: 18px; background: rgba(14, 32, 86, .62); box-shadow: 0 10px 26px rgba(10, 25, 70, .25); }
.pm15 .mtr .tx .k { background: #22D3EE; color: #0B2466; font-size: 16px; padding: 5px 14px; }
.pm15 .mtr .tx b { color: #FFFFFF; font-size: 24px; }
.pm15 .mtr .tx b br { display: none; }
.pm15 .mtr .tx span { color: #E6EEFF; font-size: 19px; }
.pm15 .mtr .tx em { color: #7FE6F5; }
"""
secs['s-proof2'] = secs['s-proof2'].replace('<b>㈜케이에이치메디케어<br>고결 대표</b>', '<b>㈜케이에이치메디케어 고결 대표</b>', 1)

_s = secs['s-team']
_s = re.sub(r'\s*<li><div class="ph"><img src="media/m-han-wj.webp".*?</li>', '', _s, count=1, flags=re.S)
_s = re.sub(r'\s*<li><div class="ph"><img src="media/team-han-yerin.webp".*?</li>', '', _s, count=1, flags=re.S)
_s = re.sub(r'\s*<li><div class="ph"><img src="media/m-han-b.webp".*?</li>', '', _s, count=1, flags=re.S)
_s = _s.replace('<span>서버 · 데이터베이스</span>', '<span>서버 · 데이터베이스 · 데이터 보안</span>', 1)
_s = _s.replace('<span>AI · 펌웨어 · 3D 설계 · 서버 · SW 검증</span>', '<span>AI · 펌웨어 · 서버 · 데이터 보안</span>', 1)
_s = re.sub(r'<p>개발팀은 .*?</p>', '<p>개발팀은 정익상이 알고리즘과 펌웨어를, 최이지가 서버와 데이터베이스, 데이터 보안을 맡고, 임상팀은 김은강이 임상병리 관점의 실증 설계를, 원광대 간호학과가 현장 피드백과 모의 임상을 함께합니다.</p>', _s, count=1, flags=re.S)
assert '한우진' not in _s and '한예린' not in _s and '한별' not in _s
secs['s-team'] = _s
STARTUP_CSS += r"""
#s-team .s18g { grid-template-columns: 1fr 1fr; }
#s-team .s18g .ph { width: 190px; height: 190px; }
"""
_s = secs['s-a3']
_s = re.sub(r'\s*<div class="pp"><img src="media/m-han-b.webp".*?</div></div>', '', _s, count=1, flags=re.S)
_s = re.sub(r'\s*<div><img src="media/m-han-wj.webp".*?</span></div>', '', _s, count=1, flags=re.S)
_s = _s.replace('<span>서버 · DB<br>대시보드 연동</span>', '<span>서버 · DB · 데이터 보안<br>대시보드 연동</span>', 1)
assert '한우진' not in _s and '한별' not in _s
secs['s-a3'] = _s
STARTUP_CSS += "#s-a3 .a3m .mm { grid-template-columns: repeat(3, 1fr); }\n"
STARTUP_CSS += r"""
#s-a3 .a3m .mm > div { display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 8px; }
#s-a3 .a3m .mm img { width: 132px; height: 132px; }
#s-a3 .a3m .mm b { font-size: 34px; }
#s-a3 .a3m .mm span { font-size: 19px; line-height: 1.45; }
"""
secs['s-a3'] = secs['s-a3'].replace('<span>서버 · DB · 데이터 보안<br>대시보드 연동</span>', '<span>서버 · DB<br>데이터 보안 · 대시보드</span>', 1)

# ───────── round 20: 팀 페이지 분류 세분화(개발팀 · 임상팀 · 협력 기관 · 업체) · 부록 A3 삭제 ─────────
_BLD = '<svg viewBox="0 0 48 48"><path d="M8 42V14l14-6v34"/><path d="M22 42V18l18 6v18"/><path d="M4 42h40"/><path d="M13 18h4M13 25h4M13 32h4M28 27h6M28 34h6"/></svg>'
_s = secs['s-team']
_s = re.sub(r'\s*<li class="co">.*?</li>', '', _s, count=1, flags=re.S)
_s = _s.replace('<span>임상병리 · 간호 협력 · 실증</span>', '<span>임상병리 · 실증</span>', 1)
_s = re.sub(r'(<div class="grp cli">.*?</ul></div>)', r'''\1
      <div class="grp prt"><p class="gh"><b>협력 기관 · 업체</b><span>의료 실증 · 유통 · 공급</span></p><ul>
        <li class="co"><div class="ph"><img src="media/team-lab.webp" alt="원광대학교 간호학과 협업"></div><p class="r">의료 실증</p><b>원광대 간호학과</b><span>현장 피드백 · 모의 임상</span></li>
        <li class="biz"><div class="ph">''' + _BLD + '''<i>CN</i></div><p class="r">공급 약정</p><b>㈜씨엔</b><span>물품공급 5,100만 원</span></li>
        <li class="biz"><div class="ph">''' + _BLD + '''<i>SKMNM</i></div><p class="r">구매의향 MOU</p><b>㈜에스케이엠엔엠</b><span>유통 · 판로 5,000만 원</span></li>
      </ul></div>''', _s, count=1, flags=re.S)
_s = re.sub(r'<p>개발팀은 .*?</p>', '<p>개발팀은 정익상이 알고리즘과 펌웨어를, 최이지가 서버와 데이터베이스, 데이터 보안을 맡고, 임상팀은 김은강이 임상병리 관점의 실증 설계를 맡습니다.</p><p>협력 기관으로는 원광대 간호학과가 현장 피드백과 모의 임상을, 유통사 씨엔과 에스케이엠엔엠이 공급과 판로를 함께합니다.</p>', _s, count=1, flags=re.S)
secs['s-team'] = _s
STARTUP_CSS += r"""
#s-team .s18g { grid-template-columns: 2fr 1.3fr 3fr; gap: 28px; }
#s-team .s18g .grp { padding: 22px 26px 24px; }
#s-team .s18g .gh { font-size: 21px; gap: 12px; white-space: nowrap; }
#s-team .s18g .gh b { font-size: 24px; }
#s-team .s18g .ph { width: 172px; height: 172px; }
#s-team .s18g li b { font-size: 30px; white-space: nowrap; }
#s-team .s18g li span { white-space: nowrap; }
#s-team .s18g .grp.prt { background: #FFF6EC; border-color: #F8D9B4; }
#s-team .s18g .prt .gh b { background: #EA580C; }
#s-team .s18g .prt .r { color: #C2410C; }
#s-team .s18g .prt li b { font-size: 25px; }
#s-team .s18g .biz .ph { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; background: linear-gradient(150deg, #F97316, #C2410C); }
#s-team .s18g .biz .ph svg { width: 58px; height: 58px; fill: none; stroke: #FFFFFF; stroke-width: 2.8; stroke-linecap: round; stroke-linejoin: round; }
#s-team .s18g .biz .ph i { font-style: normal; font-size: 19px; font-weight: 900; letter-spacing: .06em; color: #FFFFFF; }
"""
# 부록 A3(팀원 역할 · 협력 관계도) 삭제 → 시군별 수치 부록은 A3
ORDER = [o for o in ORDER if o[0] != 's-a3']
secs['s-jba'] = secs['s-jba'].replace('Appendix A4', 'Appendix A3').replace('<p class="pg">A4</p>', '<p class="pg">A3</p>')
secs['s-jb'] = secs['s-jb'].replace('부록 A4', '부록 A3')

# ───────── round 21: 협력 기관 · 업체 — 계약서 이미지 · 역할 문구 · 금액 제외 ─────────
_s = secs['s-team']
_s = re.sub(r'<li class="co">(?:(?!</li>).)*</li>', '<li class="co"><div class="ph"><img src="media/team-lab.webp" alt="원광대학교 간호학과 협업"></div><p class="r">의료 실증</p><b>원광대 간호학과</b><span>대학병원 연결 · 전북권 초기 진입</span></li>', _s, count=1, flags=re.S)
_s = re.sub(r'<li class="biz">(?:(?!</li>).)*?<i>CN</i>(?:(?!</li>).)*</li>', '<li class="biz"><div class="ph"><img src="media/doc-cn-1.webp" alt="㈜씨엔 물품공급 및 판매 약정서"></div><p class="r">공급 약정</p><b>㈜씨엔</b><span>동물병원 협업 실증 지원</span></li>', _s, count=1, flags=re.S)
_s = re.sub(r'<li class="biz">(?:(?!</li>).)*?<i>SKMNM</i>(?:(?!</li>).)*</li>', '<li class="biz"><div class="ph"><img src="media/mou-1.webp" alt="㈜에스케이엠엔엠 업무협약서"></div><p class="r">업무협약 MOU</p><b>㈜에스케이엠엔엠</b><span>아산병원 · 판로 구축 지원</span></li>', _s, count=1, flags=re.S)
_s = re.sub(r'<p>협력 기관으로는 .*?</p>', '<p>협력 기관으로는 원광대 간호학과가 대학병원 연결과 전북권 초기 진입을, 씨엔이 동물병원 협업 실증을, 에스케이엠엔엠이 아산병원 연결과 판로 구축을 지원합니다.</p>', _s, count=1, flags=re.S)
assert 'doc-cn-1' in _s and 'mou-1' in _s and '만 원' not in _s
secs['s-team'] = _s
STARTUP_CSS += r"""
#s-team .s18g .biz .ph { display: block; width: 136px; height: 172px; border-radius: 14px; background: #FFFFFF; box-shadow: 0 0 0 5px #FFFFFF, 0 0 0 7px #F3C89A, 0 12px 28px rgba(14, 30, 80, .16); }
#s-team .s18g .biz .ph img { object-fit: cover; object-position: 50% 0%; }
#s-team .s18g .prt li span { font-size: 19px; }
"""
STARTUP_CSS += "#s-team .s18g .prt li span { font-size: 17.5px; }\n#s-team .s18g .grp.prt { padding-left: 18px; padding-right: 18px; }\n"

# ───────── round 22: 시연 영상 1배속(수액백 걸기 · 조절기 포함) · 알고리즘 영상 느리게 · 가격 장은 부록 A4 ─────────
_s = secs['s-demo']
_s = re.sub(r'<video class="fs"[^>]*></video>', '<video class="fs" src="media/demo-live.mp4" poster="media/demo-live-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="INFU RETRO 실제 시연 — 폴대에 끼우고, 수액백을 걸고, 조절기로 유속을 맞춘 뒤 유속 빠름(줄 빠짐 의심) · 유속 느림(혈액 역류 위험) · 유속 정지(공기 색전 위험) 알림"></video>', _s, count=1)
_s = re.sub(r'<div class="note" hidden>.*?</div>', '<div class="note" hidden><p>실제 시연입니다. 쓰던 폴대에 모듈을 끼우고, 수액백을 걸고, 조절기로 유속을 맞추면 바로 측정을 시작합니다. 따로 설정할 것이 없습니다.</p><p>조절기가 풀리거나 줄이 빠져 빨라지면 ‘유속 빠름’, 줄이 꺾이거나 막혀 느려지면 혈액 역류로 이어지기 전에 ‘유속 느림’, 수액이 떨어져 멈추면 공기가 들어가기 전에 ‘유속 정지’를 휴대폰과 스테이션에 바로 알립니다.</p><p>※ 실제 환자 대신 수액 조절기로 유속 이상을 재현했습니다. 영상 27초, 빨리 감기 없이 반복 재생 — 수액백 걸기와 조절 장면은 천천히 보여 드립니다.</p></div>', _s, count=1, flags=re.S)
assert 'demo-live.mp4' in _s and '조절기로 유속을 맞추면' in _s
secs['s-demo'] = _s
secs['s-a4'] = secs['s-a4'].replace('media/algo-4x4-v.mp4', 'media/algo-4x4-slow.mp4').replace('media/algo-4x4-v-poster.jpg', 'media/algo-4x4-slow-poster.jpg')
assert 'algo-4x4-slow.mp4' in secs['s-a4']
# 가격 장 → 부록 A4 (본편 20초는 시연 +10 · 알고리즘 +10)
kick('s-price', 'Appendix A4', '부록', '가격 · 수익 구조')
secs['s-price'] = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda m: f'<p class="pg"{m.group(1)}>A4</p>', secs['s-price'], count=1)
if 'class="slide ax"' not in secs['s-price']:
    secs['s-price'] = secs['s-price'].replace('class="slide"', 'class="slide ax"', 1)
ORDER = [o for o in ORDER if o[0] != 's-price'] + [('s-price', 13)]
del TIMES['s-price']
TIMES.update({'s-demo': TIMES['s-demo'] + 10, 's-a4': TIMES['s-a4'] + 10})
_s = secs['s-a4']
_n = re.search(r'(<div class="note" hidden>.*?)(</div>)', _s, re.S)
_s = _s[:_n.start(2)] + '<p>영상은 천천히 재생됩니다. 1초마다 한 칸씩 상태가 쌓이는데, 정상일 때는 0이 고르게 채워지고, 이상이 생기면 −1이나 +1이 한쪽으로 뭉쳐 덩어리가 되는 것을 보실 수 있습니다.</p>' + _s[_n.start(2):]
secs['s-a4'] = _s
