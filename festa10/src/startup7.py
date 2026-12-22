# 7분판 (DECK=7 일 때만 exec — startup5.py 다음): 본편 26장 600초 → 18장 420초.
# 빠진 8장은 부록으로(질의응답용). 사실관계 정정: 특허는 변리사 통해 출원 진행 중, 전남대 동물병원 실증은 계획.

def rep(sid, a, b):
    assert secs[sid].count(a) == 1, (sid, a[:70])
    secs[sid] = secs[sid].replace(a, b)

def set_note(sid, *paras):
    secs[sid] = re.sub(r'<div class="note" hidden>.*?</div>', '<div class="note" hidden>' + ''.join(f'<p>{p}</p>' for p in paras) + '</div>', secs[sid], count=1, flags=re.S)

# ── 정정 ① 특허: 출원 완료 → 변리사 통해 출원 진행 중 ──
rep('s-paper', '국내외 학술 발표 · 우수논문상 · 특허 출원</p>', '국내외 학술 발표 · 우수논문상 · 특허 출원 진행 중</p>')
rep('s-paper', '특허 출원 완료 · 2026.11.24', '특허 · 변리사 통해 출원 진행 중')
rep('s-paper', '원광대학교 산학협력단 · 청구항 10항 ·', '출원 명세서 작성 · 청구항 10항 ·')
rep('s-paper', '특허: 특허출원서(2026.11.24, 출원인 원광대학교 산학협력단)', '특허: 출원 명세서(변리사 통해 출원 진행 중)')
secs['s-paper'] = secs['s-paper'].replace('alt="특허출원서 ', 'alt="특허 출원 명세서 ')
set_note('s-paper',
    '알고리즘은 학회에서 먼저 검증받았습니다. 이중 트랙 알고리즘은 국제 학회 AIT 2026에서 Best Paper를, 무게 변화를 4×4 그림으로 바꿔 경량 CNN으로 판별하는 논문은 국내 학회에서 우수논문상을 받았습니다.',
    '이 기술은 청구항 10개를 담아 현재 변리사를 통해 특허 출원을 진행하고 있습니다.')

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
set_note('s-exp',
    '이 알고리즘은 원광대 간호학과와 함께 학습시켰습니다. 모의 마네킹으로 2,000시간 강화학습을 하고, 약물 30종으로 테스트하며 모의 검증을 250회 했습니다.',
    '다음 단계로 전남대학교 동물병원에서 2만 회 규모의 실증을 계획하고 있습니다. 여기서 미탐지 같은 오류에 어떻게 대응하는지, 간호사 순회 시간이 실제로 줄어드는지를 확인하려 합니다.')
rep('s-team', '<b>㈜씨엔</b><span>동물병원 협업 실증 지원</span>', '<b>㈜씨엔</b><span>동물병원 실증 협력 예정</span>')

# ── 7분에 맞춘 대본 다듬기 ──
rep('s-nurse', '<p class="pill-o s2-q">그리고 저희가 있는 <em>전북</em>은, 이보다 더 심각합니다 →</p>', '<p class="pill-o s2-q">이렇게 많은 환자의 <em>수액까지</em> 일일이 지켜보기는 어렵습니다 →</p>')
set_note('s-nurse', '먼저 문제 배경입니다. 우리나라 병원급 의료기관에서 간호사 1명이 맡는 환자는 평균 43.6명입니다.',
    '미국은 5.7명이니, 약 8배를 혼자 감당하는 셈입니다. 이렇게 많은 환자를 보면서 수액까지 일일이 지켜보기는 어렵습니다.')
set_note('s-a4',
    '핵심 알고리즘입니다. 로드셀이 무게를 재고 칼만 필터로 흔들림을 걸러 낸 뒤, 줄어드는 속도를 평소와 비교해 느림 −1, 정상 0, 빠름 +1로 바꿉니다.',
    '최근 16개 상태를 4×4 그림으로 쌓으면, 순간 노이즈는 고립된 한 칸, 지속 이상은 뭉친 덩어리로 보입니다. 파라미터 659개짜리 경량 2D CNN이 이 모양을 읽어 정상 · 급속 · 폐색을 5초 안에 판별하고, 정확도는 97.3%입니다.',
    '영상처럼 정상이면 0이 고르게 채워지고, 이상이 생기면 −1이나 +1이 덩어리로 뭉칩니다.')
set_note('s-proof',
    '성과입니다. 전국 73개 대학 149팀이 겨룬 청년 뉴턴 창의적종합설계경진대회에서 산업통상부장관상 최우수상을 받았고, 모두의창업 2라운드 진출과 학생 창업유망팀 U300에도 선발됐습니다.')
set_note('s-plan',
    '추진 일정과 자금, 목표 시장을 창업진흥원의 성장 단계에 맞췄습니다. 2027년 상반기 창업준비 단계는 예비창업패키지 3억 원으로 KC와 인허가를 마치고, 원광대병원과 전남대를 실증 거점으로 삼습니다.',
    '2028년까지 창업초기에는 초기창업패키지와 TIPS, 시드 투자 12억 원으로 전북에서 호남으로, SOM 25억에서 38억 원을 공략합니다.',
    '2029년부터 창업성장 단계는 창업도약패키지와 시리즈 A 42억 원으로 국내 SAM 950억 원, 글로벌 TAM 25조 원으로 넓힙니다. 총 57억 원 중 17억 원은 매출로 충당합니다.')
set_note('s-impact',
    '기대효과입니다. 간호사는 단순 반복 확인에서 벗어나 위급 환자에게 집중하고, 환자와 보호자는 실시간 알림으로 안심할 수 있습니다.',
    '사회적으로는 기존 병상에 AI 모니터링을 더하는 가장 쉬운 병원 AX이고, 쓰던 폴대를 버리지 않고 재사용합니다.')
_t = re.search(r'<div class="note" hidden>(.*?)</div>', secs['s-team'], re.S).group(1)
_p = re.findall(r'<p>(.*?)</p>', _t, re.S)
assert len(_p) == 3 and _p[2].startswith('협력 기관으로는'), _p
set_note('s-team', _p[0], _p[1], '협력 기관인 원광대 간호학과, 씨엔, 에스케이엠엔엠이 실증과 판로를 함께합니다.')

# ── 본편 18장 · 420초, 나머지는 부록 A1–A12 ──
MAIN7 = [('s-cover', 10), ('s-nurse', 18), ('s-gap', 28), ('s-limits', 22), ('s-product', 18), ('s-demo', 30),
         ('s-a4', 35), ('s-paper', 24), ('s-exp', 26), ('s-deal', 30), ('s-proof', 18),
         ('s-market', 21), ('s-comp', 28), ('s-bmcost', 20), ('s-plan', 38), ('s-impact', 18), ('s-team', 28), ('s-end', 8)]
APPX7 = ['s-jb', 's-jba', 's-safety', 's-interview', 's-pcb', 's-a5', 's-proof2', 's-a2', 's-cost', 's-price', 's-bm', 's-why']
_sec = dict(ORDER)
assert all(k in _sec for k, _ in MAIN7) and all(k in _sec for k in APPX7), [k for k in APPX7 if k not in _sec]
assert set(_sec) == {k for k, _ in MAIN7} | set(APPX7), set(_sec) ^ ({k for k, _ in MAIN7} | set(APPX7))
for i, sid in enumerate(APPX7, 1):
    k = f'A{i}'
    m = re.search(r'<p class="crumb">(?:<span class="kk">[^<]*</span>)?<b>[^<]*</b>(.*?)</p>', secs[sid], re.S)
    kick(sid, f'Appendix {k}', '부록', m.group(1))
    secs[sid] = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda mm: f'<p class="pg"{mm.group(1)}>{k}</p>', secs[sid], count=1)
    if 'class="slide ax"' not in secs[sid]:
        secs[sid] = secs[sid].replace('class="slide"', 'class="slide ax"', 1)
ORDER = [(k, _sec[k]) for k, _ in MAIN7] + [(k, 13) for k in APPX7]
TIMES = dict(MAIN7)
assert sum(TIMES.values()) == 420
