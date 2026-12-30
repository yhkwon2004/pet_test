# AI-AX 전문가 과정 해커톤 및 성과공유회 · 4팀 INFUTECH 발표(본편 17장, 4:00 + 부록 A1–A15).
# DECK=H python3 build.py → ../../hackathon/index.html (startup5 다음에 exec). 공개 저장소판은 김경원 사진 대신 실루엣.
def rep(sid, a, b):
    assert secs[sid].count(a) == 1, (sid, a[:70])
    secs[sid] = secs[sid].replace(a, b)
def set_note(sid, *paras):
    secs[sid] = re.sub(r'<div class="note" hidden>.*?</div>', '<div class="note" hidden>' + ''.join(f'<p>{p}</p>' for p in paras) + '</div>', secs[sid], count=1, flags=re.S)

# ── 표지: 대회명 · 4팀 ──
rep('s-cover', '<p class="cap">TEAM WON SHOT</p>', '<p class="ev">AI-AX 전문가 과정 해커톤 및 성과공유회</p><p class="cap">4팀 - INFUTECH</p>')

# ── 문제 배경 ──
kick('s-jb', 'Chapter 01', '문제 배경', '전북권 간호 인력 부족')
secs['s-jb'] = secs['s-jb'].replace(' · 시군별 수치는 부록 A3', '')
kick('s-gap', 'Chapter 01', '문제 배경', '순회 사이에 발견하지 못하는 수액 사고')

# ── 실제 인터뷰 · 확보한 데이터 ──
kick('s-interview', 'Chapter 02', '현장 인터뷰', '현장 간호사 인터뷰 · 의료기기 인증 업체 자문')
rep('s-interview', '<p class="s6sub">원광대학교 병원 등 임상 현장 방문 · 간호사 인터뷰에서 확인한 <b>세 가지</b></p>', '<p class="s6sub">원광대학교 병원 등 현장 간호사 인터뷰 <b>세 가지</b> + <b>의료기기 인증 업체 자문</b></p>')
rep('s-interview', '<p class="t m">폴대를 통째로 바꾸면 비용 · 보관 공간 · 교육 부담이 커짐<br>→ 기존 폴대 자산을 살리는 <b>탈부착형</b>이 필요</p>', '<p class="t m">폴대를 통째로 바꾸면 비용 · 보관 공간 · 교육 부담이 커짐<br>→ 기존 폴대 자산을 살리는 <b>탈부착형</b>이 필요</p>\n        <div class="cs"><p class="k">＋ 의료기기 인증 업체 자문</p><b>실제 제품화 가능 여부까지 확인</b></div>')
rep('s-interview', '<p class="src">※ 현장 간호사 인터뷰 요지 · 원광대학교 병원 등 임상 현장 방문</p>', '<p class="src">※ 현장 간호사 인터뷰 요지 · 원광대학교 병원 등 임상 현장 방문 · 기존 의료기기 인증 업체 자문</p>')
STARTUP_CSS += '''
#s-interview .s6 { top: 240px; bottom: 70px; }
#s-interview .s6 .fl { gap: 10px; }
#s-interview .s6 .fl .q { padding: 20px 26px; font-size: 28px; }
#s-interview .s6 .fl .dn { font-size: 26px; }
#s-interview .s6 .fl .t { font-size: 22px; line-height: 1.45; }
#s-interview .s6 .fl .m { padding: 16px 24px; }
#s-interview .s6 .cs { margin-top: 6px; padding: 18px 26px; border-radius: 18px; background: #EDF8F2; border: 2px solid #1F9D63; text-align: center; }
#s-interview .s6 .cs .k { font-size: 21px; font-weight: 800; color: #1F9D63; }
#s-interview .s6 .cs b { display: block; margin-top: 4px; font-size: 29px; font-weight: 800; color: var(--ink); letter-spacing: -.02em; }
'''

def chips(xs): return ''.join(f'<li class="mo">{x[2:]}</li>' if x.startswith('+ ') else f'<li>{x}</li>' for x in xs)
CYL = '<svg viewBox="0 0 96 112" class="cyl"><path d="M4 16v80c0 8.8 19.7 16 44 16s44-7.2 44-16V16" fill="#FFFFFF" stroke="#1C3A8A" stroke-width="3"/><ellipse cx="48" cy="16" rx="44" ry="13" fill="#E8EEFA" stroke="#1C3A8A" stroke-width="3"/><path d="M4 44c0 8.8 19.7 16 44 16s44-7.2 44-16M4 72c0 8.8 19.7 16 44 16s44-7.2 44-16" fill="none" stroke="#B9C1D6" stroke-width="2.5"/></svg>'
def card(name, file, spec, desc, cols):
    return f'''<div class="c"><div class="hd">{CYL}<div><p class="nm">{name}</p><p class="fn"><b>{file}</b>{spec}</p></div></div>
        <p class="ds">{desc}</p><ul>{chips(cols)}</ul></div>'''
secs['s-data'] = f'''<section class="slide" id="s-data" data-sec="2" data-title="확보한 데이터 — 어떤 데이터를 썼는가 (파일 · 칼럼 구성)">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 02</span><b>확보한 데이터</b>어떤 데이터를 썼는가 · 파일과 칼럼</p>
    <h2 class="ttl">AI 학습 데이터 — 수액 무게 · 흔들림 <em>2만 세션</em></h2>
    <div class="dp7">
      {card('무게 기록', 'basic_10s/', '10초 간격 · 8칼럼 · 3,219만 행', '로드셀이 잰 수액 무게와 변화량, 상태 라벨', ['세션ID', '타임스탬프(t)', '측정 무게(g)', '무게 변화량(Δw)', '누적 감소량(g)', '상태 라벨', '라벨코드', '분할'])}
      {card('센서 원파형', 'raw_10hz/', '10 Hz · 17칼럼 · 2,400만 행', '흔들림 · 충격 · 방울을 10 Hz로 담은 60초 클립', ['weight_raw_g', 'acc_x_g', 'acc_y_g', 'acc_z_g', 'gyro_dps', 'drop_detected', 'y_true_weight_g', '+ 외 10개'])}
      {card('30초 요약', 'full_30s/', '30초 창 · 77칼럼 · 1,073만 행', '무게 통계 · 기울기 · 흔들림 · 방울 · 유속 · 정답값', ['weight_mean_g', 'weight_std_g', 'weight_slope_5min', 'gyro_rms_dps', 'gtt_per_min', 'y_true_weight_g', '+ 외 71개'])}
      {card('세션 조건', 'human_4_sessions.csv', '47칼럼 · 20,000행', '수액 종류 · 용량 · 수액 세트 · 로드셀 특성', ['fluid_type', 'bag_volume_ml', 'set_type', 'catheter_gauge', 'loadcell_noise_sd_g', '+ 외 42개'])}
    </div>
    <div class="dp7k">
      <div><b>20,000<small>세션</small></b><span>사람 병원</span></div>
      <div><b>89,422<small>시간</small></b><span>기록 분량</span></div>
      <div><b>9<small>종</small></b><span>상태 라벨</span></div>
      <div><b>54<small>개</small></b><span>상태별 CSV 파일</span></div>
    </div>
    <p class="src">※ 데이터: INFUTECH 수액 무게 · 흔들림 데이터셋(물리 모델 기반 생성, 2026.12) · 행 수는 9개 묶음 합계 · 동물병원 250세션 별도</p>
    <p class="pg">6</p>
  </div>
  <div class="note" hidden></div>
</section>'''
LAB = [('정상', '71.9'), ('잔량부족', '7.8'), ('흔들림', '7.7'), ('저속', '7.1'), ('막힘', '1.9'), ('투여완료', '1.8'), ('과속', '1.1'), ('라인당김', '0.6'), ('센서오류', '0.2')]
def bar(n, v, mx):
    w = max(float(v) / mx * 100, 1.2)
    return f'<li><span class="n">{n}</span><span class="tr"><i style="width:{w:.1f}%"></i></span><span class="v">{v}%</span></li>'
secs['s-proc'] = f'''<section class="slide" id="s-proc" data-sec="2" data-title="데이터 가공 · 학습 과정 — 라벨링 · 정제 · 특징 추출 · 학습">
  <div class="frame">
    <p class="crumb"><span class="kk">Chapter 02</span><b>확보한 데이터</b>데이터 가공 · 학습 과정</p>
    <h2 class="ttl">데이터를 <em>4단계로 가공</em>해 AI를 학습시켰습니다</h2>
    <div class="dp8-tl"><i></i><b>1</b><b>2</b><b>3</b><b>4</b></div>
    <div class="dp8">
      <div class="c">
        <p class="k">STEP 1</p><h3>라벨링 · 분할</h3>
        <p class="d">규칙으로 <b>9가지 상태</b>를 붙이고<br>세션 단위로 <b>70 / 10 / 20</b> 분할</p>
        <ul class="bars">{''.join(bar(n, v, 71.9) for n, v in LAB)}</ul>
      </div>
      <div class="c">
        <p class="k">STEP 2</p><h3>정제 · 동기화</h3>
        <p class="d">측정값과 정답값을<br>같은 세션 · 시각으로 맞춤</p>
        <ol class="ps">
          <li><i>1</i><b>빈 무게 행 제외</b><span>센서 값 누락 구간</span></li>
          <li><i>2</i><b>시작 10 · 20초 제외</b><span>기록 시작 직후 구간</span></li>
          <li><i>3</i><b>정답 무게 연결</b><span>30초 정답값을 10초 기록에 맞추고 사이는 직선 보간</span></li>
        </ol>
      </div>
      <div class="c">
        <p class="k">STEP 3</p><h3>특징 추출</h3>
        <p class="d">10 Hz 300샘플을<br><b>30초 창 1개</b>로 요약</p>
        <div class="win"><span class="a">300 샘플</span><span class="ar">→</span><span class="b">77칼럼</span></div>
        <ul class="ch">{chips(['평균 · 표준편차', '1 · 5 · 15분 기울기', '흔들림 주파수', '무게 − 자이로 상관', '방울 수 · 유속'])}</ul>
      </div>
      <div class="c hl">
        <p class="k">STEP 4</p><h3>학습 · 검증</h3>
        <p class="d">test 분할로<br>성능 확인</p>
        <div class="kv"><b>0.961</b><span>상태 판별 macro-F1</span></div>
        <div class="kv"><b>97.97<small>%</small></b><span>무게 측정 정확도</span></div>
      </div>
    </div>
    <p class="pill-n dp8-q">흔들림 · 라인당김까지 담은 데이터로, <em>노이즈와 실제 이상을 구분</em>하도록 학습했습니다</p>
    <p class="src">※ 라벨 비율은 10초 기록 3,219만 행 기준 · F1은 기준 부스팅 모델의 test 분할 결과 · 무게 정확도 = 1 − 절대오차 합 ÷ 참 무게 합(3,000세션, 정상 구간 99.63% · 흔들림 94.04% · 라인당김 79.90%)</p>
    <p class="pg">7</p>
  </div>
  <div class="note" hidden></div>
</section>'''
STARTUP_CSS += """
.dp7 { position: absolute; left: 96px; right: 96px; top: 222px; height: 560px; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 26px; }
.dp7 .c { display: flex; flex-direction: column; padding: 26px 32px; border-radius: 24px; background: #FFFFFF; border: 1.5px solid var(--line); box-shadow: 0 14px 36px rgba(14, 30, 80, .07); }
.dp7 .hd { display: flex; align-items: center; gap: 22px; }
.dp7 .cyl { flex: none; width: 62px; height: 72px; }
.dp7 .nm { font-size: 32px; font-weight: 800; letter-spacing: -.03em; color: var(--ink); line-height: 1.1; }
.dp7 .fn { margin-top: 6px; font-size: 20px; font-weight: 600; color: var(--mute); }
.dp7 .fn b { font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 21px; color: var(--nv2); margin-right: 12px; }
.dp7 .ds { margin-top: 16px; font-size: 21px; font-weight: 600; color: var(--ink2); }
.dp7 ul { margin-top: auto; display: flex; flex-wrap: wrap; gap: 9px; }
.dp7 li { padding: 5px 12px; border-radius: 8px; background: var(--bg2); border: 1px solid var(--line); font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 17.5px; font-weight: 600; color: var(--ink2); }
.dp7 li.mo { background: transparent; border-color: transparent; color: var(--mute); }
.dp7k { position: absolute; left: 96px; right: 96px; top: 810px; height: 128px; display: grid; grid-template-columns: repeat(4, 1fr); border-radius: 22px; background: linear-gradient(90deg, #13307E, #1E3A8A 55%, #1D4ED8); box-shadow: 0 14px 30px rgba(17, 40, 110, .22); }
.dp7k div { display: flex; flex-direction: column; justify-content: center; padding: 0 40px; border-left: 1px solid rgba(255, 255, 255, .18); }
.dp7k div:first-child { border-left: 0; }
.dp7k b { font-size: 54px; font-weight: 800; letter-spacing: -.03em; line-height: 1; color: var(--cy); }
.dp7k b small { font-size: .42em; color: #FFFFFF; margin-left: 6px; }
.dp7k span { margin-top: 8px; font-size: 21px; font-weight: 600; color: #DCE4F7; }
.dp8-tl { position: absolute; left: 96px; right: 96px; top: 214px; height: 56px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 26px; justify-items: center; align-items: center; }
.dp8-tl i { position: absolute; left: 0; right: 0; top: 25px; height: 6px; border-radius: 3px; background: linear-gradient(90deg, #1D4ED8, #0891B2 50%, #1D4ED8); }
.dp8-tl b { position: relative; width: 56px; height: 56px; border-radius: 50%; background: #FFFFFF; border: 5px solid var(--nv2); color: var(--nv); font-size: 26px; font-weight: 800; display: grid; place-items: center; }
.dp8 { position: absolute; left: 96px; right: 96px; top: 290px; height: 576px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 26px; }
.dp8 .c { display: flex; flex-direction: column; padding: 28px 30px; border-radius: 24px; background: #FFFFFF; border: 1.5px solid var(--line); box-shadow: 0 14px 36px rgba(14, 30, 80, .07); min-width: 0; }
.dp8 .c.hl { background: var(--nv); border-color: var(--nv); }
.dp8 .k { font-size: 18px; font-weight: 800; color: var(--cyd); letter-spacing: .08em; }
.dp8 .hl .k { color: var(--cy); }
.dp8 h3 { margin-top: 4px; font-size: 38px; font-weight: 800; letter-spacing: -.03em; color: var(--ink); }
.dp8 .hl h3 { color: #FFFFFF; }
.dp8 .d { margin-top: 10px; font-size: 21px; font-weight: 500; color: var(--ink2); line-height: 1.45; }
.dp8 .d b { color: var(--nv2); font-weight: 800; }
.dp8 .hl .d { color: #DCE4F7; }
.dp8 .bars { margin-top: auto; display: grid; gap: 9px; }
.dp8 .bars li { display: grid; grid-template-columns: 88px 1fr 60px; align-items: center; gap: 10px; }
.dp8 .bars .n { font-size: 18px; font-weight: 700; color: var(--ink2); white-space: nowrap; }
.dp8 .bars .tr { height: 13px; border-radius: 3px; background: var(--bg2); }
.dp8 .bars .tr i { display: block; height: 100%; border-radius: 0 3px 3px 0; background: var(--nv2); }
.dp8 .bars .v { font-size: 17px; font-weight: 800; color: var(--ink); text-align: right; }
.dp8 .ps { margin-top: auto; margin-bottom: auto; display: grid; gap: 26px; }
.dp8 .ps li { position: relative; padding-left: 50px; }
.dp8 .ps li i { font-style: normal; position: absolute; left: 0; top: 0; width: 36px; height: 36px; border-radius: 50%; background: #EEF2FB; color: var(--nv); font-size: 19px; font-weight: 800; display: grid; place-items: center; }
.dp8 .ps b { display: block; font-size: 24px; font-weight: 800; color: var(--ink); }
.dp8 .ps span { display: block; margin-top: 4px; font-size: 18px; font-weight: 500; color: var(--ink2); line-height: 1.4; }
.dp8 .win { margin-top: auto; display: flex; align-items: center; gap: 12px; }
.dp8 .win span { padding: 10px 16px; border-radius: 14px; font-size: 25px; font-weight: 800; }
.dp8 .win .a { background: var(--bg2); color: var(--ink2); border: 1.5px dashed var(--nvl); }
.dp8 .win .ar { padding: 0; color: var(--nv2); }
.dp8 .win .b { background: var(--nv2); color: #FFFFFF; }
.dp8 .ch { margin-top: 22px; margin-bottom: auto; display: flex; flex-wrap: wrap; gap: 10px; }
.dp8 .ch li { padding: 7px 14px; border-radius: 99px; background: #EEF2FB; color: var(--nv); font-size: 18px; font-weight: 700; }
.dp8 .kv { margin-top: auto; padding-top: 18px; border-top: 1px solid rgba(255, 255, 255, .16); }
.dp8 .kv + .kv { margin-top: 26px; }
.dp8 .kv b { display: block; font-size: 72px; font-weight: 800; letter-spacing: -.04em; line-height: 1; color: var(--cy); }
.dp8 .kv b small { font-size: .42em; color: #FFFFFF; margin-left: 4px; }
.dp8 .kv span { display: block; margin-top: 8px; font-size: 20px; font-weight: 600; color: #DCE4F7; }
.dp8-q { position: absolute; left: 96px; right: 96px; top: 896px; }
.dp8-q em { font-style: normal; color: var(--cy); }
"""


# ── 정정 ② 전남대 동물병원: 실증 완료처럼 읽히던 표현 → 계획 ──
secs['s-exp'] = secs['s-exp'].replace('data-title="간호학과 협력 학습 · 전남대학교 동물병원 실증 — 250회 → 2만 회"', 'data-title="간호학과 협력 학습 · 전남대학교 동물병원 실증 계획 — 모의 검증 250회 → 목표 2만 회"', 1)
rep('s-exp', '<b>검증 · 성과</b>간호학과 협력 학습 · 동물 임상 실증</p>', '<b>검증 · 성과</b>간호학과 협력 학습 · 동물 임상 실증 계획</p>')
rep('s-exp', '<em>동물 임상</em>에서 먼저 검증합니다', '<em>동물 임상</em>에서 먼저 검증할 계획입니다')
rep('s-exp', '<i>02</i>동물 임상 실증 · 진행 예정', '<i>02</i>동물 임상 실증 · 계획')
rep('s-exp', '<figcaption>전남대학교 동물병원</figcaption>', '<figcaption>전남대학교 동물병원 · 실증 계획</figcaption>')
rep('s-exp', '<span>현재 검증</span>', '<span>모의 검증 (간호학과)</span>')
rep('s-exp', '<span>실증 목표</span>', '<span>동물병원 실증 목표</span>')
rep('s-exp', '<b>동물병원<br>임상 검증</b>', '<b>동물병원<br>실증 (계획)</b>')
rep('s-exp', '<em>동물 임상에서 먼저 검증</em>하고, 사람 병상으로 넓힙니다', '<em>동물 임상에서 먼저 검증할 계획</em>이며, 이후 사람 병상으로 넓힙니다')
# ── 정정 ① 특허: 출원 완료 → 변리사 통해 출원 진행 중 ──
rep('s-paper', '국내외 학술 발표 · 우수논문상 · 특허 출원</p>', '국내외 학술 발표 · 우수논문상 · 특허 출원 진행 중</p>')
rep('s-paper', '특허 출원 완료 · 2026.11.24', '특허 · 변리사 통해 출원 진행 중')
rep('s-paper', '원광대학교 산학협력단 · 청구항 10항 ·', '출원 명세서 작성 · 청구항 10항 ·')
rep('s-paper', '특허: 특허출원서(2026.11.24, 출원인 원광대학교 산학협력단)', '특허: 출원 명세서(변리사 통해 출원 진행 중)')
secs['s-paper'] = secs['s-paper'].replace('alt="특허출원서 ', 'alt="특허 출원 명세서 ')
kick('s-paper', 'Chapter 05', '알고리즘 검증', '국내외 학술 발표 · 우수논문상 · 특허 출원 진행 중')
kick('s-exp', 'Chapter 05', '알고리즘 검증', '간호학과 협력 학습 · 전남대학교 동물병원 검증')
# 사용자 확인(2026.12): 대회 기간 동안 전남대 동물병원에서 검증 → '계획' 표현을 '검증'으로
secs['s-exp'] = secs['s-exp'].replace('data-title="간호학과 협력 학습 · 전남대학교 동물병원 실증 계획 — 모의 검증 250회 → 목표 2만 회"', 'data-title="간호학과 협력 학습 · 전남대학교 동물병원 검증 — 정밀도 확보와 신뢰 강화"', 1)
rep('s-exp', '<h2 class="ttl">간호학과와 함께 학습하고, <em>동물 임상</em>에서 먼저 검증할 계획입니다</h2>', '<h2 class="ttl">정밀도를 높이기 위해 <em>동물병원에서 검증</em>하며 신뢰를 높였습니다</h2>')
rep('s-exp', '<i>02</i>동물 임상 실증 · 계획', '<i>02</i>동물 임상 검증 · 대회 기간')
rep('s-exp', '<figcaption>전남대학교 동물병원 · 실증 계획</figcaption>', '<figcaption>전남대학교 동물병원 · 현장 검증</figcaption>')
rep('s-exp', '<span>동물병원 실증 목표</span>', '<span>동물병원 검증 확대 목표</span>')
rep('s-exp', '<br>실증 (계획)</b>', '<br>임상 검증</b>')
rep('s-exp', '<p class="pill-n e3q">간호학과와 학습한 알고리즘을 <em>동물 임상에서 먼저 검증할 계획</em>이며, 이후 사람 병상으로 넓힙니다</p>', '<p class="pill-n e3q">간호학과와 학습한 알고리즘을 <em>대회 기간 동안 전남대 동물병원에서 검증</em>하며 신뢰를 높였습니다</p>')
secs['s-paper'] = secs['s-paper'].replace('data-title="논문 · 특허 — 알고리즘을 먼저 검증받았습니다"', 'data-title="논문 · 특허 — 알고리즘을 먼저 확보했습니다"', 1)
rep('s-paper', '<h2 class="ttl">논문과 특허로 <em>알고리즘을 먼저 검증</em>받았습니다</h2>', '<h2 class="ttl">논문과 특허로 <em>알고리즘을 먼저 확보</em>했습니다</h2>')
# ── 서비스 시연 ──

kick('s-pcb', 'Chapter 04', '기능 설명', '자체 설계 PCB · ADS1232 ×2 + ESP32-S3')
kick('s-a4', 'Chapter 04', '기능 설명', '핵심 AI · 4×4 상태 패턴 + 경량 CNN')
kick('s-limits', 'Chapter 01', '문제 배경', '기존 제품군의 한계 — 인퓨전 펌프 · 스마트 링거폴대')
# ── 기능 설명 ──
kick('s-a5', 'Chapter 04', '기능 설명', '수액 이상 탐지 · 이상 유형 구분 · 스테이션 알림')

# ── 차별점 ──
kick('s-comp', 'Chapter 06', '기존 방식과 차별점', '판매 · 개발 중인 수액 감시 제품과 비교')

# ── 기대효과: 부록 A2 → 본편 ──
secs['s-why'] = secs['s-why'].replace('class="slide ax"', 'class="slide"', 1)
kick('s-why', 'Chapter 06', '기대효과', '간호사가 써야 하는 이유 · 사용 전 vs 사용 후')
# ── 팀 소개 ──
kick('s-team', 'Chapter 07', '팀 소개', 'INFUTECH · 팀장 및 팀원')
rep('s-team', '<p class="k">대표</p>', '<p class="k">팀장</p>')
rep('s-team', '<span>AI · 펌웨어 · 서버 · 데이터 보안</span>', '<span>AI · 펌웨어 · 서버 · 데이터</span>')
rep('s-team', '<span>임상병리 · 실증</span>', '<span>간호 · 임상병리 · 실증</span>')
_SIL = "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'><rect width='200' height='200' fill='%23DCE3EF'/><circle cx='100' cy='78' r='38' fill='%2394A3C4'/><path d='M28 196c4-46 34-72 72-72s68 26 72 72z' fill='%2394A3C4'/></svg>"
_choi = '<li><div class="ph"><img src="media/m-choi.webp" alt="최이지"></div><p class="r">Developer</p><b>최이지</b><span>서버 · 데이터베이스 · 데이터 보안</span></li>'
rep('s-team', _choi, _choi + '\n        <li><div class="ph"><img src="' + _SIL + '" alt="김경원"></div><p class="r">Data Analyst</p><b>김경원</b><span>데이터 분석 · 처리</span></li>')
_kim = '<li><div class="ph"><img src="media/team-kim-eungang.webp" alt="김은강"></div><p class="r">Clinical</p><b>김은강</b><span>임상병리 · 실증 설계</span></li>'
rep('s-team', _kim, '<li><div class="ph"><img src="media/m-han-b.webp" alt="한별"></div><p class="r">Clinical</p><b>한별</b><span>간호 협력 · 실험 환경 세팅</span></li>\n        ' + _kim)
secs['s-team'] = secs['s-team'].replace('data-title="TEAM WON SHOT 팀 소개', 'data-title="INFUTECH 팀 소개', 1)

# ── 마무리 ──
secs['s-end'] = re.sub(r'\s*<p class="th">감사합니다 · TEAM WON SHOT</p>', '', secs['s-end'], count=1)
assert 'WON SHOT' not in re.sub(r'<div class="note" hidden>.*?</div>', '', secs['s-end'], flags=re.S)

set_note('s-cover', '안녕하십니까, 4팀 INFUTECH입니다. 쓰던 링거폴대에 끼우기만 하면 수액 이상을 먼저 알려 주는 INFU RETRO입니다.')
set_note('s-jb', '먼저 저희가 있는 전북의 문제입니다. 전북 14개 시군 중 12곳이 인구 천 명당 활동 간호사 수 전국 평균 5.84명에 못 미칩니다.', '100병상 미만 병원은 평균 간호사가 11.3명이라, 3교대로 나누면 근무조마다 3~4명이 병원 전체를 맡습니다.')
set_note('s-gap', '인력이 부족할수록 순회 사이의 공백은 커집니다. 간호사가 10분에서 30분마다 돌아도, 그 사이나 밤에 생긴 수액 이상은 다음 순회까지 알 수 없습니다.', '노약자와 어린이는 스스로 알리기 어렵고, 실제 의료 분쟁으로 이어진 사례도 있습니다.')
set_note('s-limits', '해결책이 없는 건 아닙니다. 인퓨전 펌프는 정밀하지만 대당 100만 원이 넘어 중환자실 위주로만 쓰이고, 일반 병상은 결국 간호사가 직접 확인합니다.', '스마트 링거폴대도 개발됐지만, 고가 센서와 폴대 일체형 구조 때문에 충전과 수리 부담이 커서 병원에 자리 잡지 못했습니다.')
set_note('s-interview', '그래서 현장에 직접 물었습니다. 투여 속도만 감시해 줘도 충분히 실용적이고, 지금 쓰는 링거폴대는 그대로 쓰고 싶다는 답이었습니다.', '그래서 저희는 기존 폴대에 끼우는 탈부착형을 택했습니다.')
set_note('s-data', '다음은 AI 학습에 쓴 데이터셋입니다. 수액 무게가 줄어드는 과정과 흔들림, 막힘, 라인 당김 같은 상황을 담아, 사람 병원 2만 세션, 약 8만 9천 시간 분량을 구축했습니다.', '10초 무게 기록 8칼럼, 30초 요약 77칼럼, 10 Hz 원파형 17칼럼으로 나누고, 정상부터 투여완료까지 9가지 상태로 라벨을 붙였습니다. 이 데이터로 학습한 모델은 상태 판별 F1 0.96, 무게 측정 정확도는 97.97%입니다.')
set_note('s-demo', '실제 시연입니다. 쓰던 폴대에 모듈을 끼우고 수액백을 걸면, 따로 설정할 것 없이 바로 측정을 시작합니다.', '조절기가 풀리거나 줄이 빠져 빨라지면 유속 빠름, 줄이 꺾이거나 막혀 느려지면 유속 느림, 수액이 떨어져 멈추면 유속 정지를 휴대폰과 스테이션에 바로 알립니다.', '※ 실제 환자 대신 수액 조절기로 유속 이상을 재현했습니다. 영상 27초, 반복 재생.')
set_note('s-pcb', '하드웨어는 자체 설계한 PCB입니다. 24비트 로드셀 전용 ADC 두 개로 4채널을 읽어 수액백 4개를 한 보드에서 동시에 잽니다.', 'ESP32-S3가 기기 안에서 바로 판정하고, 배터리와 부저를 넣어 콘센트 없는 병상에서도 현장 경보를 울립니다.')
set_note('s-a4', '핵심 AI입니다. 칼만 필터로 흔들림을 걸러 낸 뒤, 무게가 줄어드는 속도를 평소와 비교해 느림 −1, 정상 0, 빠름 +1로 바꾸고, 최근 16개를 4×4 그림으로 쌓습니다.', '그러면 순간 노이즈는 고립된 한 칸, 지속되는 이상은 뭉친 덩어리로 보입니다. 파라미터 659개의 경량 CNN이 이 모양을 읽어 5초 안에 판별하고, 정확도는 97.3%입니다.')
set_note('s-a5', '그래서 느리다, 빠르다만이 아니라, 투여 중단, 급속 감소, 역류와 외력, 잔량 부족, 폴대 전도, 기기 오프라인까지 여섯 가지 이상을 구분합니다.', '어느 병실 몇 번 병상인지 스테이션과 보호자 앱에 바로 뜨고, 평균 감지 시간은 2.3초입니다.')
set_note('s-comp', '기존 방식과 비교하면, 펌프는 100만 원이 넘고 1줄에 1대, 스마트 폴대는 폴대 자체를 바꿔야 하고, 광센서 제품은 점적통마다 하나씩 달아야 합니다.', 'INFU RETRO는 쓰던 폴대에 끼워 무게로 4줄을 동시에 보고, 25만 원에 이상 유형까지 구분해 스테이션으로 알립니다.')
set_note('s-team', '저희 팀은 팀장 권용현과, AI와 펌웨어, 서버, 데이터 분석을 맡은 정익상, 최이지, 김경원의 개발팀, 간호 협력과 임상 실증을 맡은 한별, 김은강의 임상팀으로 이루어져 있습니다.', '원광대 간호학과와 협력 업체가 실증과 판로를 함께합니다.')
set_note('s-end', '폴대는 그대로, 수액은 놓치지 않게. INFUTECH였습니다. 감사합니다.')

H4 = [('s-cover', 0, 8), ('s-jb', 1, 14), ('s-gap', 1, 14), ('s-limits', 1, 16), ('s-interview', 2, 16), ('s-data', 2, 14), ('s-proc', 2, 15),
      ('s-demo', 3, 18), ('s-pcb', 4, 14), ('s-a4', 4, 18), ('s-a5', 4, 14), ('s-paper', 5, 14), ('s-exp', 5, 16),
      ('s-comp', 6, 14), ('s-why', 6, 17), ('s-team', 7, 13), ('s-end', 8, 5)]
rep('s-demo', 'src="media/demo-live.mp4"', 'src="media/demo-live-2x.mp4"')
rep('s-a4', 'src="media/algo-4x4-slow.mp4"', 'src="media/algo-4x4-2x.mp4"')
# 대본은 넣지 않음 (발표자 노트 비움)
for _k in [k for k, _, _ in H4]:
    secs[_k] = re.sub(r'<div class="note" hidden>.*?</div>', '<div class="note" hidden></div>', secs[_k], count=1, flags=re.S)
ORDER = [(k, sec) for k, sec, _ in H4]
TIMES = {k: t for k, _, t in H4}
assert sum(TIMES.values()) == 240
STARTUP_CSS += '''
.pcv .ev { align-self: flex-start; margin-bottom: 22px; font-size: 30px; font-weight: 800; color: #1E3A8A; letter-spacing: -.02em; }
#s-team .s18g { grid-template-columns: 3.1fr 2.1fr 2.9fr !important; gap: 22px !important; }
#s-team .s18g .grp { padding-left: 14px !important; padding-right: 14px !important; }
#s-team .s18g .ph { width: 150px !important; height: 150px !important; }
#s-team .s18g li span { font-size: 18px !important; }
#s-team .s18g .dev li span, #s-team .s18g .cli li span { white-space: nowrap; }
#s-team .s18g li b { font-size: 32px !important; }
#s-team .s18g .gh { font-size: 19px !important; gap: 12px !important; }
#s-team .s18g .prt li { min-width: 0; }
#s-team .s18g .prt li b { font-size: 27px !important; white-space: nowrap; }
#s-team .s18g .prt li span { font-size: 17px !important; white-space: normal !important; display: block; max-width: 180px; word-break: keep-all; line-height: 1.35; }
.dt4 { position: absolute; left: 96px; right: 96px; top: 230px; height: 640px; display: grid; grid-template-columns: 1fr 1.08fr; gap: 36px; }
.dt4 .tg { display: inline-block; align-self: flex-start; padding: 7px 18px; border-radius: 10px; font-size: 22px; font-weight: 800; }
.dt4 .ds { display: flex; flex-direction: column; padding: 34px 40px; border-radius: 26px; background: var(--nv); color: #FFFFFF; box-shadow: 0 20px 44px rgba(11, 36, 102, .28); }
.dt4 .ds .tg { background: rgba(255, 255, 255, .14); color: #FFFFFF; }
.dt4 .kp { margin-top: 26px; display: grid; grid-template-columns: 1.25fr 1fr; gap: 24px; }
.dt4 .kp b { display: block; font-size: 76px; font-weight: 800; letter-spacing: -.04em; line-height: 1; color: var(--cy); }
.dt4 .kp b small { font-size: .38em; color: #FFFFFF; margin-left: 6px; letter-spacing: 0; }
.dt4 .kp span { display: block; margin-top: 10px; font-size: 22px; font-weight: 600; color: #DCE4F7; }
.dt4 .lh { margin-top: 30px; font-size: 21px; font-weight: 800; color: #AFC0E6; letter-spacing: .02em; }
.dt4 .lb { margin-top: 12px; display: flex; flex-wrap: wrap; gap: 10px; }
.dt4 .lb li { padding: 7px 16px; border-radius: 99px; background: rgba(255, 255, 255, .12); border: 1.5px solid rgba(255, 255, 255, .22); font-size: 21px; font-weight: 700; }
.dt4 .fm { margin-top: 12px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
.dt4 .fm li { padding: 14px 16px; border-radius: 14px; background: #FFFFFF; color: var(--ink2); font-size: 19px; font-weight: 600; line-height: 1.35; }
.dt4 .fm li b { display: block; font-size: 30px; font-weight: 800; color: var(--nv); }
.dt4 .rs { display: flex; flex-direction: column; padding: 34px 40px; border-radius: 26px; background: #FFFFFF; border: 1.5px solid var(--line); box-shadow: 0 14px 36px rgba(14, 30, 80, .07); }
.dt4 .rs .tg { background: #EEF2FB; color: var(--nv); }
.dt4 .hero { margin-top: 22px; display: flex; align-items: center; gap: 28px; padding-bottom: 24px; border-bottom: 1.5px solid var(--line); }
.dt4 .hero b { font-size: 104px; font-weight: 800; letter-spacing: -.04em; line-height: 1; color: var(--nv); }
.dt4 .hero b small { font-size: .42em; margin-left: 4px; }
.dt4 .hero span { font-size: 23px; font-weight: 600; color: var(--ink2); line-height: 1.5; }
.dt4 .bars { margin-top: 26px; display: grid; gap: 22px; }
.dt4 .br { display: grid; grid-template-columns: 170px 1fr 200px; align-items: center; gap: 18px; }
.dt4 .br .n { font-size: 24px; font-weight: 700; color: var(--ink); }
.dt4 .br .tr { height: 26px; border-radius: 6px; background: var(--bg2); }
.dt4 .br .tr i { display: block; height: 100%; border-radius: 0 6px 6px 0; background: var(--nv2); }
.dt4 .br.lo .tr i { background: var(--nv3); }
.dt4 .br .v { font-size: 30px; font-weight: 800; color: var(--ink); letter-spacing: -.02em; }
.dt4 .br .v small { display: block; font-size: 18px; font-weight: 600; color: var(--mute); letter-spacing: 0; }
.dt4 .ax { margin: 6px 200px 0 188px; display: flex; justify-content: space-between; font-size: 16px; font-weight: 600; color: var(--mute); }
.dt4 .ds { justify-content: space-between; } .dt4 .ds .lh { margin-top: 0; } .dt4 .lb, .dt4 .fm { margin-top: -14px; }
.dt4 .rs { justify-content: space-between; } .dt4 .hero { margin-top: 0; } .dt4 .bars { margin-top: 0; gap: 30px; } .dt4 .ax { margin-top: -18px; }
.dt4 .mae { padding: 16px 22px; border-radius: 14px; background: var(--bg2); font-size: 20px; font-weight: 600; color: var(--ink2); } .dt4 .mae b { color: var(--nv); font-weight: 800; }
.dt4-q { position: absolute; left: 96px; right: 96px; top: 896px; }
.dt4-q em { font-style: normal; color: var(--cy); }
'''

# ── 부록 A1–A15 (질의응답용 · 시간에 넣지 않음) ──
APPXH = ['s-market', 's-price', 's-cost', 's-bmcost', 's-bm', 's-a2', 's-plan', 's-deal', 's-proof', 's-proof2', 's-impact',
         's-product', 's-nurse', 's-safety', 's-jba']
for _i, _sid in enumerate(APPXH, 1):
    _k = f'A{_i}'
    _m = re.search(r'<p class="crumb">(?:<span class="kk">[^<]*</span>)?<b>[^<]*</b>(.*?)</p>', secs[_sid], re.S)
    kick(_sid, f'Appendix {_k}', '부록', _m.group(1))
    secs[_sid] = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda mm: f'<p class="pg"{mm.group(1)}>{_k}</p>', secs[_sid], count=1)
    if not re.search(r'class="slide[^"]*\bax\b', secs[_sid]):
        secs[_sid] = re.sub(r'class="slide(?=[ "])', 'class="slide ax', secs[_sid], count=1)
    secs[_sid] = re.sub(r'<div class="note" hidden>.*?</div>', '<div class="note" hidden></div>', secs[_sid], count=1, flags=re.S)
    assert 'WON SHOT' not in secs[_sid], _sid
ORDER = ORDER + [(k, 9) for k in APPXH]
