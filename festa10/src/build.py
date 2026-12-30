# 10-minute presenter deck (human hospitals), rebuilt from the 공학페스티벌 deck (../festa/index.html):
# same colours, chrome, type scale and density; new order per the 14-part outline; speaker script in every note.
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'festa', 'index.html')
DECK7 = os.environ.get('DECK') == '7'   # DECK=7 python3 build.py → ../../festa7/index.html (7분판)
DECKH = os.environ.get('DECK') == 'H'   # DECK=H python3 build.py → ../../hackathon/index.html (해커톤 4분판)
DST = os.path.join(HERE, '..', '..', 'festa7', 'index.html') if DECK7 else os.path.join(HERE, '..', '..', 'hackathon', 'index.html') if DECKH else os.path.join(HERE, '..', 'index.html')
h = open(SRC, encoding='utf-8').read()

head = h[:h.index('<section ')]
tail = h[h.rindex('</section>') + len('</section>'):]
secs = {re.search(r'id="([^"]+)"', m.group(1)).group(1): m.group(0) for m in re.finditer(r'<section ([^>]*)>.*?</section>', h, re.S)}

def sub(sid, a, b, n=1):
    assert secs[sid].count(a) >= 1, (sid, a[:60])
    secs[sid] = secs[sid].replace(a, b, n)
def crumb(sid, b, rest):
    secs[sid] = re.sub(r'<p class="crumb">.*?</p>', f'<p class="crumb"><b>{b}</b>{rest}</p>', secs[sid], count=1, flags=re.S)
def note(sid, *paras):
    secs[sid] = re.sub(r'<div class="note" hidden>.*?</div>\n</section>', '<div class="note" hidden>' + ''.join(f'<p>{p}</p>' for p in paras) + '</div>\n</section>', secs[sid], count=1, flags=re.S)
def LOGO(): return '<img class="logo" src="media/logo.png" alt="E² FESTA 2026 공학페스티벌">'

# ── 1 cover: Korean-only title (team memo) ──────────────────────────────────────────
note('s-cover', '안녕하십니까, 원광대학교 INFUTECH 팀입니다.', '저희 작품은 링거폴대를 바꾸지 않고 끼우기만 하면 수액 이상을 먼저 알려 주는, 지능형 수액 모니터링 링거 폴대입니다.')

# ── 2 problem background ────────────────────────────────────────────────────────────
crumb('s-nurse', '문제 배경', '간호사의 과도한 업무량과 담당 인원')
note('s-nurse', '먼저 문제 배경입니다. 우리나라 병원급 의료기관에서 간호사 1명이 맡는 환자는 평균 43.6명입니다.', '미국은 5.7명이니, 약 8배를 혼자 감당하는 셈입니다. 이렇게 많은 환자를 보면서 수액까지 일일이 지켜보기는 어렵습니다.')
crumb('s-safety', '문제 배경', '과중한 업무가 만드는 안전사고와 소통 공백')
note('s-safety', '과중한 업무는 사고로 이어집니다. 국내 환자안전사고는 한 해 2만 2천 건이 넘고, 그중 약물 사고가 1만 1천 건으로 가장 많습니다.', '사고 원인의 67퍼센트는 관리 감독 미흡이었습니다. 결국 이 공백을 메우는 방법은 간호사의 병실 순회뿐입니다.')
crumb('s-gap', '문제 배경', '순회 사이에 발견하지 못하는 수액 사고')
sub('s-gap', '<div class="card"><p class="no">01 · 언제</p><div class="ph"><img src="media/night-nurse.webp" alt="야간 병동을 순회하는 간호사"></div><h3>확인 직후 · 야간</h3><p class="d">간호사가 확인하고 간 직후, 발견하기 어려운 밤에도 문제는 발생할 수 있습니다</p></div>',
    '<div class="card"><p class="no">01 · 현장 인터뷰</p><div class="ph"><img src="media/interview.webp" alt="병원 접수대 앞에서 간호사를 인터뷰하는 팀원들"></div><h3>확인 직후 · 야간</h3><p class="d">“확인하고 간 직후, 특히 밤에는 이상을 알기 어렵다” — 현장 간호사 인터뷰</p></div>')
sub('s-gap', '<h3>고령 환자</h3><p class="d">의식이 없거나 의사소통이 어려운 환자는 스스로 문제를 알리기 어렵습니다</p>',
    '<h3>노약자 · 어린이</h3><p class="d">의식이 없거나 의사소통이 어려운 노약자와 어린이는 스스로 문제를 알리기 어렵습니다</p>')
note('s-gap', '문제는 순회와 순회 사이입니다. 간호사는 10분에서 30분 간격으로 병실을 돌지만, 확인하고 나간 직후나 밤에 생긴 이상은 다음 순회까지 아무도 모릅니다.', '현장 인터뷰에서도 같은 이야기를 들었습니다. 공기색전, 혈액 역류, 줄 꺾임과 막힘 같은 문제가 생겨도, 의사소통이 어려운 노약자와 어린이는 스스로 알릴 수 없습니다.', '이런 사고는 치명적일 수 있고, 실제 의료 분쟁으로 이어진 사례도 있습니다.')
crumb('s-need', '문제 배경', '')
note('s-need', '그래서 보호자가 없거나 의료 공백이 생기는 순간에도, 수액 사고를 먼저 알려 주는 제품이 필요합니다.')

# ── 3 limits of existing equipment ──────────────────────────────────────────────────
crumb('s-limits', '기존 장비의 한계', '인퓨전 펌프 · 스마트 링거폴대')
sub('s-limits', '<figcaption>병상 옆 인퓨전 펌프<br>수액 1줄마다 장비 1대</figcaption>', '<figcaption>중환자실 중심 · 정밀 투여용<br>수액 1줄마다 장비 1대</figcaption>')
note('s-limits', '해결책이 없는 것은 아닙니다. 인퓨전 펌프는 정밀하지만 대당 100만 원이 넘어 중환자실 위주로만 쓰이고, 일반 병상은 결국 간호사가 직접 확인합니다.', '삼성전자 C랩의 토킹폴처럼 스마트 링거폴대도 개발됐지만, 고가 센서와 폴대 일체형 구조 때문에 충전과 수리 부담이 커서 병원에 자리 잡지 못했습니다.')
crumb('s-interview', '기존 장비의 한계', '현장 인터뷰 — 기존 폴대 자산을 살리고 싶다')
sub('s-interview', '<h2 class="ttl">병원 현장에서 확인한 <em>제품 개발의 필요성</em></h2>', '<h2 class="ttl">현장의 답 — <em>폴대는 그대로, 감시만 더해 달라</em></h2>')
sub('s-interview', '<p class="s6sub">링거폴대 교체 없이 활용가능한 <b>스마트 수액 모니터링 솔루션</b>이 필요한 이유</p>', '<p class="s6sub">원광대학교 병원 등 임상 현장 방문 · 간호사 인터뷰에서 확인한 <b>세 가지</b></p>')
secs['s-interview'] = re.sub(r'<div class="fl">.*?</div>\n    </div>', '''<div class="fl">
        <p class="q">‘순회 간격 사이의 의료 사고는 파악하기 어렵다’</p>
        <p class="dn">↓</p>
        <p class="q">‘투여 속도를 감시만 해도 충분히 실용적이다’</p>
        <p class="dn">↓</p>
        <p class="q hl">‘지금 쓰는 링거폴대는 그대로 쓰고 싶다’</p>
        <p class="t m">폴대를 통째로 바꾸면 비용 · 보관 공간 · 교육 부담이 커짐<br>→ 기존 폴대 자산을 살리는 <b>탈부착형</b>이 필요</p>
      </div>
    </div>''', secs['s-interview'], count=1, flags=re.S)
secs['s-interview'] = secs['s-interview'].replace('<p class="pg">', '<p class="src">※ 현장 간호사 인터뷰 요지 · 원광대학교 병원 등 임상 현장 방문</p>\n    <p class="pg">', 1)
note('s-interview', '현장에 직접 물었습니다. 순회 사이 사고는 파악하기 어렵고, 투여 속도를 감시만 해 줘도 충분히 실용적이라는 답이었습니다.', '그리고 지금 쓰는 링거폴대는 그대로 쓰고 싶다는 이야기가 많았습니다. 폴대를 바꾸면 비용과 보관 공간, 교육 부담이 커지기 때문입니다. 그래서 저희는 기존 폴대에 끼우는 탈부착형을 택했습니다.')

# ── 4 solution: product image + assembly video only ─────────────────────────────────
secs['s-product'] = f'''<section class="slide" id="s-product" data-sec="3" data-title="기존 폴대에 끼우기만 하는 INFU RETRO">
  <div class="frame">
    <p class="crumb"><b>솔루션 소개</b>레트로핏 방식의 AIoT 모듈</p>
    {LOGO()}
    <h2 class="ttl">기존 폴대에 <em>끼우기만 하는 ‘INFU RETRO’</em></h2>
    <div class="sp4">
      <figure class="pa"><img src="media/product.png" alt="링거폴대 상단에 결합한 INFU RETRO 모듈과 수액백"><figcaption>실제 제품 · 기존 링거폴대에 결합</figcaption></figure>
      <figure class="pb"><video src="media/assembly.mp4" poster="media/assembly-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="INFU RETRO 하우징이 결합되는 3D 영상"></video><figcaption>하우징 결합 과정 · 3D</figcaption></figure>
    </div>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>그래서 만든 것이 INFU RETRO입니다. 쓰던 링거폴대 위에 끼우기만 하면 됩니다.</p><p>오른쪽 영상처럼 모듈이 폴대 상단에 결합되고, 갈고리에 수액백을 걸면 바로 측정을 시작합니다.</p></div>
</section>'''

# ── 5 live demo video ───────────────────────────────────────────────────────────────
secs['s-demo'] = f'''<section class="slide" id="s-demo" data-sec="4" data-title="실제 시연 — 결합 · 투여 · 알림">
  <div class="frame">
    <p class="crumb"><b>제품 시연</b>결합 → 수액 투여 → 앱 · 대시보드 알림</p>
    {LOGO()}
    <h2 class="ttl">실제 시연 — <em>끼우고, 걸고, 이상이 생기면 바로 알림</em></h2>
    <div class="s9"><video src="media/demo-cut.mp4" poster="media/demo-cut-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="INFU RETRO 시연 영상 — 결합, 수액 투여, 유속 이상 시 앱과 대시보드 알림"></video></div>
    <p class="src">※ 실제 임상 대신 수액 조절기로 유속 이상을 재현 · 영상 16초 · 현장 재생이 안 될 때를 대비해 MP4 원본을 따로 준비</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>실제 시연입니다. 폴대에 끼우고 수액백을 걸면 무게를 실시간으로 잽니다.</p><p>임상 대신 조절기로 유속을 바꿔 보면, 빠를 때, 느릴 때, 멈췄을 때 모두 휴대폰 앱과 간호사 스테이션 대시보드로 바로 알림이 갑니다.</p></div>
</section>'''

# ── 6 technology ────────────────────────────────────────────────────────────────────
crumb('s-pcb', '기술 소개', '자체 설계 하드웨어 · ADS1232 & ESP32 프로세서 일체 PCB')
note('s-pcb', '기술입니다. 센서는 로드셀 하나입니다. 24비트 로드셀 전용 ADC인 ADS1232와 ESP32 프로세서를 한 보드에 담은 PCB를 직접 설계했고, 전원 분리와 RC 필터로 미세한 무게 변화를 읽습니다.', '고가의 자이로나 적외선 센서가 필요 없어서 원가를 크게 낮췄습니다.')
crumb('s-ai', '기술 소개', '핵심 알고리즘 — 칼만 필터 · 4×4 패턴 · 경량 CNN')
note('s-ai', '알고리즘은 두 단계입니다. 먼저 칼만 필터로 흔들림 같은 센서 잡음을 걷어 내고, 처음 1분의 무게 감소로 투여 속도를 추정합니다.', '그다음 유속 편차를 4×4 그림으로 바꿔 경량 CNN이 정상과 이상을 판별합니다. 모델은 약 10킬로바이트라 ESP32에서 바로 돌아갑니다.')

# ── 7 patent + validation data ──────────────────────────────────────────────────────
secs['s-patent'] = f'''<section class="slide" id="s-patent" data-sec="6" data-title="특허 출원 진행 · 실증 데이터">
  <div class="frame">
    <p class="crumb"><b>특허 · 실증</b>지식재산권 · 시제품 실험 결과</p>
    {LOGO()}
    <h2 class="ttl">특허 출원으로 <em>기술을 지키고</em>, 실험 데이터로 <em>증명합니다</em></h2>
    <div class="body">
      <div class="pt7">
        <div class="card pl">
          <p class="tg">특허 · 변리사 통해 출원 진행 중</p>
          <h3>이중 트랙 신호처리 기반<br>탈부착형 수액 모니터링 장치 및 그 방법</h3>
          <ul>
            <li><i>1</i><div><b>이중 트랙 신호처리</b><span>무게 신호 하나를 예측 · 감지 두 갈래로 병렬 처리</span></div></li>
            <li><i>2</i><div><b>환자별 적응형 임계값</b><span>유속에 맞춰 이상 판단 기준이 자동으로 변함</span></div></li>
            <li><i>3</i><div><b>이상 유형 분류</b><span>중단 · 급속 감소 · 역류 · 잔량 부족을 구분</span></div></li>
            <li><i>4</i><div><b>탈부착 결합 구조</b><span>스크류 · 마그네틱 결합으로 기존 폴대에 조립</span></div></li>
          </ul>
          <p class="ft">확인한 선행특허 5건에 없는 구성 · 최종 판단은 선행기술조사</p>
        </div>
        <div class="ncard pr">
          <p class="tg">시제품 실험 · 실증 데이터</p>
          <div class="kv"><b>2.3<small>초</small></b><span>평균 이상 감지 시간</span></div>
          <div class="kv"><b>2.9<small>%</small></b><span>위양성 — 정상을 이상으로 오판</span></div>
          <div class="kv"><b>1.3<small>%</small></b><span>위음성 — 이상을 놓침</span></div>
          <p class="ft">500 mL 생리식염수 · 20~80 gtt/min · 조건별 10회<br>AIT 2026 국제학술대회 논문 Table 1</p>
        </div>
      </div>
    </div>
    <p class="src">출처: INFUTECH 발명신고서 「이중 트랙 신호처리 기반 탈부착형 수액 모니터링 장치 및 그 방법」(2026) · 실험 결과 – AIT 2026 논문, 실험실 결과이며 임상 검증은 후속 진행</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>이 기술은 특허로 지키고 있습니다. 이중 트랙 신호처리 기반 탈부착형 수액 모니터링 장치로, 현재 변리사를 통해 출원을 진행하고 있습니다. 무게 신호 하나를 예측과 감지 두 갈래로 처리하고, 환자마다 임계값이 자동으로 바뀌며, 이상을 유형별로 구분하는 것이 핵심입니다.</p><p>시제품 실험에서 이상 감지는 평균 2.3초, 위양성은 2.9퍼센트, 위음성은 1.3퍼센트였습니다.</p></div>
</section>'''
crumb('s-test', '특허 · 실증', '모의 임상 환경 테스트 · 알고리즘 고도화')
note('s-test', '실험실에만 머물지 않았습니다. 실제 병동처럼 폴대를 옮기고, 흔들고, 넘어지는 상황까지 반복해 시험했습니다.', '그 결과 투여 완료 시점은 5분 이내 오차로 예측했고, 이상 상황은 5초 안에 감지했으며, 10종 이상의 수액을 점도별로 자동 보정합니다.')
crumb('s-academic', '특허 · 실증', '현장 협업 개발 · 국내외 학술 성과')
note('s-academic', '간호학과와 함께 현장 피드백을 받아 개선했고, 알고리즘은 국제 학회 AIT 2026에서 Best Paper, 국내 학회에서 우수논문상을 받으며 검증받았습니다.')

# ── 8 market ────────────────────────────────────────────────────────────────────────
note('s-market', '시장입니다. 글로벌 인퓨전 펌프 시장은 약 25조 원이고, 연 7.6퍼센트씩 성장합니다.', '국내 일반 병상은 약 38만 개로, 병상마다 25만 원 모듈을 붙이면 약 950억 원 시장입니다. 초기 3년은 전북 2차 병원을 중심으로 25억에서 38억 원을 목표로 합니다.')

# ── 9 MOU · agreement · LOI ─────────────────────────────────────────────────────────
secs['s-deal'] = f'''<section class="slide" id="s-deal" data-sec="8" data-title="유통사 MOU · 공급 약정 · 실증 LOI">
  <div class="frame">
    <p class="crumb"><b>MOU · LOI</b>유통 협약 · 공급 약정 · 실증 협력</p>
    {LOGO()}
    <h2 class="ttl">시장의 필요가 <em>실제 협약 1억 100만 원</em>으로 이어졌습니다</h2>
    <div class="body">
      <div class="dl9">
        <div class="col"><div class="docs"><img src="media/mou-1.webp" alt="㈜에스케이엠엔엠 업무협약서 1쪽"><img src="media/mou-2.webp" alt="㈜에스케이엠엔엠 업무협약서 2쪽 — 양사 서명 날인"></div>
          <div class="lab"><p class="k">MOU · 의료기기 유통업체</p><b>㈜에스케이엠엔엠</b><p class="amt">5,000<small>만 원</small></p><p class="d">구매의향 · 사업협력 · 판로 개척 지원 · 2026.10.11</p></div></div>
        <div class="col"><div class="docs"><img src="media/doc-cn-1.webp" alt="㈜씨엔 물품공급 및 판매 약정서 1쪽"><img src="media/doc-cn-2.webp" alt="㈜씨엔 약정서 2쪽 — 양사 서명 날인"></div>
          <div class="lab"><p class="k">물품공급 약정 · 유통업체</p><b>㈜씨엔</b><p class="amt">5,100<small>만 원</small></p><p class="d">KC 인증 후 공급 · INFU RETRO 물품공급 및 판매</p></div></div>
        <div class="col loi"><div class="docs one"><img src="media/visit-lab.webp" alt="전남대학교 실증 협의 방문 — 시제품 모듈을 든 팀원들"></div>
          <div class="lab"><p class="k">LOI · 실증 협력</p><b>전남대학교</b><p class="amt sm">실증 거점</p><p class="d">LOI 체결 · 시제품 실증 협력</p></div></div>
      </div>
      <p class="pill-n dl9-q">유통사 2곳과 <em>약정 · 협약 1억 100만 원</em> — 생산 · 인허가 후 본계약으로</p>
    </div>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>시장의 필요는 실제 협약으로 이어졌습니다. 의료기기 유통업체 에스케이엠엔엠과 5,000만 원 규모 구매의향 MOU를, 씨엔과는 KC 인증 후 공급하는 5,100만 원 규모 물품공급 약정을 맺었습니다. 합계 1억 100만 원입니다.</p><p>전남대학교와는 LOI를 체결해 실증 거점을 확보했고, 생산과 인허가를 마치면 본계약으로 이어 갑니다.</p></div>
</section>'''

# ── 10 roadmap ──────────────────────────────────────────────────────────────────────
secs['s-road'] = f'''<section class="slide" id="s-road" data-sec="9" data-title="진입 계획 — 전북에서 전국, 해외로">
  <div class="frame">
    <p class="crumb"><b>진입 계획</b>단계별 로드맵</p>
    {LOGO()}
    <h2 class="ttl">전북 2차 병원에서 시작해 <em>전국, 그리고 해외</em>로</h2>
    <div class="body">
      <div class="rd10">
        <div class="ln"></div>
        <div class="st on"><i>1</i><p class="when">2026 · 지금</p><h3>MVP · 검증</h3><ul><li>MVP 완성 · 모의 임상 검증</li><li>원광대 간호학과 협력</li><li>유통 MOU · 공급 약정</li></ul></div>
        <div class="st"><i>2</i><p class="when">2027</p><h3>인증 · 생산</h3><ul><li>KC 인증 · 의료기기 인허가</li><li>특허 등록 추진</li><li>PCB · 금형 · 사출 외주 양산</li></ul></div>
        <div class="st"><i>3</i><p class="when">2027 ~ 2029 · 초기 3년</p><h3>전북 → 호남권</h3><ul><li>전북 2차 병원 첫 진입</li><li>1만 ~ 1.5만 유닛 보급</li><li>매출 목표 25 ~ 38억 원</li></ul></div>
        <div class="st"><i>4</i><p class="when">2030 ~</p><h3>전국 → 해외</h3><ul><li>전국 일반병상 38만 · 관제 구독</li><li>유통사 전국 판로</li><li>해외 인퓨전 펌프 보완 시장</li></ul></div>
      </div>
      <p class="pill-o rd10-q">설치 + 월간 관리 구독 · 유통사 판로 · 수액 데이터로 AI 고도화</p>
    </div>
    <p class="src">※ 일정 · 유닛 수는 INFUTECH 사업계획 목표 · 초기 3년 목표는 시장 규모 장표와 동일 기준(대당 25만 원)</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>진입 계획입니다. 지금은 MVP와 모의 임상 검증을 마치고 유통 협약을 맺은 단계이고, 2027년에 KC 인증과 인허가를 받아 양산합니다.</p><p>초기 3년은 전북 2차 병원에서 시작해 호남권으로 넓히며 1만에서 1만 5천 유닛을 보급하고, 2030년부터 전국 일반 병상과 해외로 확장합니다.</p></div>
</section>'''

# ── 11 impact: sustainability (SDGs) + national AX ─────────────────────────────────
crumb('s-impact', '기대효과', '지속가능발전 · 국가 AX 산업과의 연계')
sub('s-impact', '<h2 class="ttl">순회 사이의 공백이 사라지면, <em>달라지는 세 가지</em></h2>', '<h2 class="ttl">순회 사이의 공백이 사라지면, <em>병원과 사회가 달라집니다</em></h2>')
sub('s-impact', '<h3>국가적 기여<br>병원 AX 전환</h3><p>대한민국 정부의 디지털 뉴딜 스마트 의료 인프라 구축 목표에 부합하며 K-Bio 헬스케어의 글로벌 경쟁력 강화</p>',
    '<h3>국가 AX 산업<br>병원 AI 전환</h3><p>기존 병상에 AI 모니터링을 더하는 가장 쉬운 병원 AX — 수액 데이터로 의료 AI 산업 경쟁력 강화</p>')
secs['s-impact'] = secs['s-impact'].replace('    <p class="pg">', '''    <div class="sdg">
      <p class="h">지속가능발전목표 SDGs</p>
      <span class="g g3"><b>3</b>건강과 웰빙</span><span class="g g8"><b>8</b>양질의 일자리 · 간호 업무 부담 경감</span><span class="g g9"><b>9</b>산업 · 혁신 · 인프라</span><span class="g g12"><b>12</b>지속가능한 소비 · 기존 폴대 재사용</span>
    </div>
    <p class="pg">''', 1)
note('s-impact', '기대효과입니다. 간호사는 단순 반복 확인에서 벗어나 위급 환자에게 집중하고, 환자와 보호자는 실시간 알림으로 안심할 수 있습니다.', '사회적으로는 기존 병상에 AI 모니터링을 더하는 가장 쉬운 병원 AX이고, 기존 폴대를 버리지 않고 재사용해 지속가능발전목표의 건강, 양질의 일자리, 혁신, 지속가능한 소비에 기여합니다.')

# ── 12 team / 13 slogan ────────────────────────────────────────────────────────────
note('s-team', '팀을 소개합니다. 팀장 정익상이 AI 모델을, 권용현이 펌웨어와 PCB를, 한우진이 3D 설계와 CNN 논문을, 최이지가 서버와 데이터베이스를 맡았고, 한별 어드바이저와 원광대 간호학과가 현장 실증을 함께합니다.')
secs['s-end'] = '''<section class="slide cov end" id="s-end" data-sec="12" data-title="폴대는 그대로, 수액은 놓치지 않게">
  <div class="frame">
    <div class="bgnet"></div><div class="band"></div>
    <p class="yr">2026 공학페스티벌</p>
    <img class="logo" src="media/logo.png" alt="E² FESTA 2026 공학페스티벌">
    <p class="sub">사회적 약자도 안심할 수 있는 병상,<br><em>INFUTECH</em>가 기술로 사회에 기여하겠습니다.</p>
    <h1 class="slg">폴대는 그대로,<br>수액은 놓치지 않게</h1>
    <img class="prod" src="media/product.png" alt="링거폴대 상단에 결합한 INFU RETRO 모듈과 수액백">
    <div class="bandtxt"><p class="org">감사합니다 · INFUTECH</p><p>지능형 수액 모니터링 링거 폴대</p></div>
  </div>
  <div class="note" hidden><p>폴대는 그대로, 수액은 놓치지 않게. 사회적 약자도 안심할 수 있는 병상을 INFUTECH가 만들겠습니다. 감사합니다.</p></div>
</section>'''

# ── 14 appendix: A1–A5 + survey, BM, unit economics ────────────────────────────────
for sid, k in (('s-survey', 'A6'), ('s-bm', 'A7'), ('s-bmcost', 'A8')):
    secs[sid] = secs[sid].replace('<section class="slide"', '<section class="slide ax"', 1)
    secs[sid] = re.sub(r'<p class="crumb"><b>(.*?)</b>', lambda m: f'<p class="crumb"><b>부록 {k}</b>', secs[sid], count=1)
    secs[sid] = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda m: f'<p class="pg"{m.group(1)}>{k}</p>', secs[sid], count=1)
crumb_txt = {'s-survey': '간호사 설문 · 현장 니즈', 's-bm': '비즈니스 모델 · 구독', 's-bmcost': '비즈니스 구조 · 단위 경제성'}
for sid, t in crumb_txt.items():
    secs[sid] = re.sub(r'(<p class="crumb"><b>부록 A\d</b>).*?</p>', r'\1' + t + '</p>', secs[sid], count=1)

ORDER = [('s-cover', 0), ('s-nurse', 1), ('s-safety', 1), ('s-gap', 1), ('s-need', 1), ('s-limits', 2), ('s-interview', 2),
         ('s-product', 3), ('s-demo', 4), ('s-pcb', 5), ('s-ai', 5), ('s-patent', 6), ('s-test', 6), ('s-academic', 6),
         ('s-market', 7), ('s-deal', 8), ('s-road', 9), ('s-impact', 10), ('s-team', 11), ('s-end', 12),
         ('s-a1', 13), ('s-a2', 13), ('s-a3', 13), ('s-a4', 13), ('s-a5', 13), ('s-survey', 13), ('s-bm', 13), ('s-bmcost', 13)]
TIMES = {'s-cover': 15, 's-nurse': 30, 's-safety': 30, 's-gap': 45, 's-need': 12, 's-limits': 38, 's-interview': 36,
         's-product': 22, 's-demo': 28, 's-pcb': 32, 's-ai': 34, 's-patent': 40, 's-test': 32, 's-academic': 22,
         's-market': 34, 's-deal': 36, 's-road': 36, 's-impact': 38, 's-team': 28, 's-end': 12}
exec(open(os.path.join(HERE, 'startup.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'startup2.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'startup3.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'startup4.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'startup5.py'), encoding='utf-8').read())
if DECK7:
    exec(open(os.path.join(HERE, 'startup7.py'), encoding='utf-8').read())
if DECKH:
    exec(open(os.path.join(HERE, 'startup_hack.py'), encoding='utf-8').read())
out, n = [], 0
for sid, sec in ORDER:
    s = re.sub(r'data-sec="\d+"', f'data-sec="{sec}"', secs[sid], count=1)
    if sid in TIMES:
        s = s.replace('<section ', f'<section data-time="{TIMES[sid]}" ', 1)
        n += 1
        if sid not in ('s-cover', 's-end'):
            s = re.sub(r'<p class="pg"( style="[^"]*")?>[^<]*</p>', lambda m: f'<p class="pg"{m.group(1) or ""}>{n}</p>', s, count=1)
    out.append(s)

CSS = '''
/* ---------- 10-minute deck additions ---------- */
.sp4 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }
.sp4 figure { position: relative; border-radius: 26px; overflow: hidden; box-shadow: 0 22px 50px rgba(14, 30, 80, .16); }
.sp4 .pa { background: radial-gradient(circle at 50% 45%, #FFFFFF, #E9EEF8 75%); }
.sp4 .pa img { position: absolute; inset: 24px; width: calc(100% - 48px); height: calc(100% - 48px); object-fit: contain; }
.sp4 .pb { background: #7F7F7F; }
.sp4 .pb video { width: 100%; height: 100%; object-fit: cover; display: block; }
.sp4 figcaption { position: absolute; left: 22px; bottom: 22px; padding: 10px 20px; border-radius: 99px; background: var(--nv); color: #FFFFFF; font-size: 22px; font-weight: 700; }
.s6 .fl .q.hl { background: var(--cy); color: var(--nv); }
.s6 .fl .m b { color: var(--nv2); }
.pt7 { display: grid; grid-template-columns: 1.25fr 1fr; gap: 36px; height: 100%; }
.pt7 .tg { display: inline-block; padding: 6px 16px; border-radius: 10px; font-size: 21px; font-weight: 800; background: #EEF2FB; color: var(--nv); }
.pt7 .pl { padding: 34px 40px; display: flex; flex-direction: column; }
.pt7 .pl h3 { margin-top: 18px; font-size: 34px; font-weight: 800; line-height: 1.3; letter-spacing: -.03em; color: var(--ink); }
.pt7 .pl ul { margin-top: 26px; display: grid; gap: 16px; }
.pt7 .pl li { display: flex; gap: 18px; align-items: center; }
.pt7 .pl li i { flex: none; width: 46px; height: 46px; border-radius: 50%; background: var(--nv); color: #FFFFFF; font-style: normal; font-size: 22px; font-weight: 800; display: grid; place-items: center; }
.pt7 .pl li b { display: block; font-size: 26px; color: var(--ink); }
.pt7 .pl li span { font-size: 21px; color: var(--ink2); font-weight: 500; }
.pt7 .ft { margin-top: auto; font-size: 18px; color: var(--mute); font-weight: 500; line-height: 1.5; }
.pt7 .pr { padding: 34px 40px; display: flex; flex-direction: column; gap: 18px; }
.pt7 .pr .tg { align-self: flex-start; background: rgba(255, 255, 255, .14); color: #FFFFFF; }
.pt7 .pr .kv { display: flex; align-items: baseline; gap: 22px; padding: 14px 0; border-bottom: 1px solid rgba(255, 255, 255, .16); }
.pt7 .pr .kv b { font-size: 84px; font-weight: 800; letter-spacing: -.04em; color: var(--cy); line-height: 1; min-width: 230px; }
.pt7 .pr .kv b small { font-size: .42em; color: #FFFFFF; margin-left: 4px; }
.pt7 .pr .kv span { font-size: 24px; font-weight: 600; color: #DCE4F7; }
.pt7 .pr .ft { margin-top: auto; color: #AFC0E6; }
.dl9 { display: grid; grid-template-columns: 1fr 1fr .72fr; gap: 30px; height: 640px; }
.dl9 .col { display: flex; flex-direction: column; border: 1.5px solid var(--line); border-radius: 22px; background: #FFFFFF; box-shadow: 0 14px 36px rgba(14, 30, 80, .07); overflow: hidden; }
.dl9 .docs { flex: 1; min-height: 0; display: flex; gap: 12px; justify-content: center; padding: 20px 20px 0; background: var(--bg2); }
.dl9 .docs img { height: 100%; width: auto; max-width: 49%; object-fit: contain; object-position: top; box-shadow: 0 10px 24px rgba(14, 30, 80, .14); background: #FFFFFF; }
.dl9 .docs.one { padding: 0; }
.dl9 .docs.one img { max-width: none; width: 100%; height: 100%; object-fit: cover; box-shadow: none; }
.dl9 .lab { padding: 20px 26px 22px; }
.dl9 .lab .k { font-size: 19px; font-weight: 700; color: var(--cyd); }
.dl9 .lab b { display: block; margin-top: 4px; font-size: 30px; color: var(--ink); }
.dl9 .lab .amt { margin-top: 2px; font-size: 54px; font-weight: 800; color: var(--nv); letter-spacing: -.03em; line-height: 1.1; }
.dl9 .lab .amt small { font-size: .46em; margin-left: 4px; }
.dl9 .lab .amt.sm { font-size: 40px; }
.dl9 .lab .d { margin-top: 4px; font-size: 19px; font-weight: 500; color: var(--ink2); }
.dl9-q { margin-top: 30px; }
.rd10 { position: relative; display: grid; grid-template-columns: repeat(4, 1fr); gap: 26px; height: 600px; }
.rd10 .ln { position: absolute; left: 40px; right: 40px; top: 39px; height: 6px; border-radius: 3px; background: linear-gradient(90deg, var(--nv) 0%, var(--nv2) 40%, var(--nvl) 100%); }
.rd10 .st { position: relative; padding-top: 100px; }
.rd10 .st i { position: absolute; left: 0; top: 10px; width: 64px; height: 64px; border-radius: 50%; background: #FFFFFF; border: 5px solid var(--nv); color: var(--nv); font-style: normal; font-size: 28px; font-weight: 800; display: grid; place-items: center; }
.rd10 .st.on i { background: var(--nv); color: #FFFFFF; box-shadow: 0 0 0 8px rgba(28, 232, 242, .35); }
.rd10 .st .when { font-size: 22px; font-weight: 800; color: var(--cyd); }
.rd10 .st h3 { margin-top: 8px; font-size: 40px; font-weight: 800; letter-spacing: -.03em; color: var(--ink); }
.rd10 .st ul { margin-top: 20px; padding: 24px 26px; border-radius: 20px; background: #FFFFFF; border: 1.5px solid var(--line); box-shadow: 0 14px 36px rgba(14, 30, 80, .07); display: grid; gap: 14px; }
.rd10 .st.on ul { background: var(--nv); border-color: var(--nv); }
.rd10 .st li { position: relative; padding-left: 20px; font-size: 23px; font-weight: 600; color: var(--ink2); line-height: 1.4; }
.rd10 .st li::before { content: ""; position: absolute; left: 0; top: 13px; width: 8px; height: 8px; border-radius: 50%; background: var(--nv2); }
.rd10 .st.on li { color: #FFFFFF; } .rd10 .st.on li::before { background: var(--cy); }
.rd10-q { margin-top: 10px; }
#s-impact .s17 { height: 610px; }
#s-impact .s17 .c .ph { height: 250px; }
#s-impact .s17 .c .no { top: 220px; }
#s-impact .s17 .c .tx { padding-top: 44px; gap: 8px; }
#s-impact .s17 .c h3 { font-size: 34px; }
#s-impact .s17 .c p { font-size: 21px; line-height: 1.5; }
#s-impact .sdg { position: absolute; left: 96px; right: 96px; bottom: 74px; display: flex; align-items: center; gap: 14px; }
#s-impact .sdg .h { font-size: 22px; font-weight: 800; color: var(--nv); margin-right: 6px; white-space: nowrap; }
#s-impact .sdg .g { display: flex; align-items: center; gap: 10px; padding: 8px 18px 8px 8px; border-radius: 12px; font-size: 20px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
#s-impact .sdg .g b { display: grid; place-items: center; width: 40px; height: 40px; border-radius: 8px; background: rgba(255, 255, 255, .22); font-size: 22px; }
#s-impact .sdg .g3 { background: #4C9F38; } #s-impact .sdg .g8 { background: #A21942; } #s-impact .sdg .g9 { background: #FD6925; } #s-impact .sdg .g12 { background: #BF8B2E; }
.end h1.slg { top: 300px; font-size: 104px; line-height: 1.22; }
.end .sub { top: 150px; }

/* fill: patent + roadmap */
.pt7 .pl h3 { font-size: 38px; }
.pt7 .pl ul { flex: 1; margin-top: 30px; display: flex; flex-direction: column; justify-content: space-around; gap: 0; }
.pt7 .pl li { gap: 22px; }
.pt7 .pl li i { width: 56px; height: 56px; font-size: 26px; }
.pt7 .pl li b { font-size: 30px; }
.pt7 .pl li span { font-size: 23px; }
.pt7 .ft { margin-top: 18px; }
.pt7 .pr { justify-content: space-between; }
.pt7 .pr .kv b { font-size: 96px; }
.pt7 .pr .kv span { font-size: 26px; }
.rd10 { height: 610px; }
.rd10-q { margin-top: 26px; }
.pt7 .pr .kv { flex: 1; align-items: center; }
.rd10 .st { display: flex; flex-direction: column; }
.rd10 .st h3 { font-size: 46px; }
.rd10 .st .when { font-size: 24px; }
.rd10 .st ul { flex: 1; align-content: space-evenly; padding: 30px 28px; }
.rd10 .st li { font-size: 26px; padding-left: 22px; }
.rd10 .st li::before { top: 15px; }
'''
head = head.replace('</style>', CSS + STARTUP_CSS + '</style>', 1)
head = head.replace('<title>INFUTECH — 지능형 수액 모니터링 링거 폴대 · 2026 공학페스티벌</title>', '<title>4팀 INFUTECH — INFU RETRO · AI-AX 전문가 과정 해커톤 및 성과공유회</title>' if DECKH else '<title>TEAM WON SHOT — 지능형 수액 모니터링 링거 폴대 · 10분 발표</title>')
tail = re.sub(r"const SECTIONS = \[.*?\];", ("const SECTIONS = ['표지', '문제 배경', '현장 인터뷰 · 데이터', '서비스 시연', '기능 설명', '알고리즘 검증', '차별점 · 기대효과', '팀 소개', '마무리', '부록'];" if DECKH else "const SECTIONS = ['표지', '문제 배경', '기존 장비의 한계', '솔루션 소개', '제품 시연', '기술 소개', '검증 · 성과', '시장 · 비즈니스 모델', 'MOU · LOI', '진입 계획', '기대효과', '팀 소개', '마무리', '부록'];"), tail, count=1, flags=re.S)
tail = re.sub(r"const APPX = \d+;", "const APPX = 9;" if DECKH else "const APPX = 13;", tail, count=1)
if 'STEP_JS' in globals():
    tail = tail.replace('fit(); show(fromHash());', STEP_JS + '  fit(); show(fromHash());', 1)
    tail = tail.replace("e.preventDefault(); show(cur + 1);", "e.preventDefault(); next();", 1).replace("e.preventDefault(); show(cur - 1);", "e.preventDefault(); prev();", 1)
    tail = tail.replace("show(cur + (e.clientX > innerWidth / 3 ? 1 : -1));", "e.clientX > innerWidth / 3 ? next() : prev();", 1)
if DECK7:
    head = head.replace('10분 발표', '7분 발표')
open(DST, 'w', encoding='utf-8').write(head + '\n'.join(out) + tail)
print('slides', len(out), 'main', n, 'time', sum(TIMES.values()))
