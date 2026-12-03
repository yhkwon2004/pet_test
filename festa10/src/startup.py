# Startup-competition revision (exec'd by build.py after ORDER/TIMES are defined; may override them).
# Team WON SHOT · 팀장 권용현 · no professor · no festival logo · filed patent · latest PCB ·
# dual-track algorithm diagram · BM structure + pricing · team history.

for k in list(secs):
    secs[k] = re.sub(r'\s*<img class="logo"[^>]*>', '', secs[k])

# ── cover ──
secs['s-cover'] = '''<section class="slide cov" id="s-cover" data-sec="0" data-title="지능형 수액 모니터링 링거 폴대">
  <div class="frame">
    <div class="bgnet"></div><div class="band"></div>
    <p class="yr">INFUTECH · TEAM WON SHOT</p>
    <p class="sub">링거폴대 교체 없이 활용가능한 스마트 수액 모니터링 솔루션</p>
    <h1>지능형 수액 모니터링<br>링거 폴대</h1>
    <ul class="cvb"><li><b>산업통상부장관상</b>창의적종합설계경진대회</li><li><b>특허 출원</b>이중 트랙 신호처리</li><li><b>1억 100만 원</b>유통사 약정 · 협약</li></ul>
    <img class="prod" src="media/product.png" alt="링거폴대 상단에 결합한 INFU RETRO 모듈과 수액백">
    <div class="bandtxt">
      <p class="org">TEAM WON SHOT / 원광대학교</p>
      <dl class="mem"><dt>팀장</dt><dd>권용현</dd><dt>팀원</dt><dd>정익상, 한우진, 최이지, 한예린, 김은강, 한별</dd></dl>
    </div>
  </div>
  <div class="note" hidden><p>안녕하십니까, 팀 WON SHOT의 팀장 권용현입니다.</p><p>저희는 링거폴대를 바꾸지 않고 끼우기만 하면 수액 이상을 먼저 알려 주는, 지능형 수액 모니터링 링거 폴대를 만듭니다.</p></div>
</section>'''

# ── latest PCB ──
secs['s-pcb'] = '''<section class="slide" id="s-pcb" data-sec="5" data-title="로드셀 4채널을 한 보드로 — 최신 자체 설계 PCB">
  <div class="frame">
    <p class="crumb"><b>기술 소개</b>최신 자체 설계 PCB · ADS1232 ×2 + ESP32-S3</p>
    <h2 class="ttl">로드셀 4채널을 한 보드로 — <em>최신 자체 설계 PCB</em></h2>
    <div class="pc6">
      <figure class="card big"><div><img src="media/pcb-v4-real.webp" alt="최신 실물 PCB 앞면(ADS1232 2개, USB-C)과 뒷면(ESP32-S3-WROOM-2)"></div><figcaption>실물 제작 · 앞면 / 뒷면</figcaption></figure>
      <div class="rr">
        <figure class="card"><div class="dk"><img src="media/pcb-v4-top.webp" alt="PCB 앞면 3D 설계 — 로드셀 단자 H1~H4, ADS1232 U1·U2, USB-C, 배터리, 부저"></div><figcaption>설계 · 앞면</figcaption></figure>
        <figure class="card"><div class="dk"><img src="media/pcb-v4-bottom.webp" alt="PCB 뒷면 3D 설계 — ESP32-S3 무선 모듈"></div><figcaption>설계 · 뒷면</figcaption></figure>
      </div>
      <div class="chips">
        <div><span>ADS1232 × 2</span><b>24-bit 로드셀 4채널</b><i>H1–H4 · 수액백 4개 동시</i></div>
        <div class="hi"><span>ESP32-S3-WROOM-2</span><b>Wi-Fi · BLE · 온디바이스 판정</b><i>이중 트랙 알고리즘 탑재</i></div>
        <div><span>USB-C · 배터리</span><b>충전식 무선 운용</b><i>콘센트 없는 병상 · 이동 대응</i></div>
        <div><span>부저 내장</span><b>병상 현장 경보</b><i>+ 스테이션 · 앱 알림</i></div>
      </div>
    </div>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>최신 회로입니다. 24비트 로드셀 전용 ADC인 ADS1232 두 개로 로드셀 네 채널을 읽어, 수액백 네 개를 한 보드에서 동시에 잽니다.</p><p>뒷면의 ESP32-S3가 와이파이와 블루투스로 통신하면서 알고리즘을 기기 안에서 바로 돌리고, USB-C 충전 배터리와 부저를 넣어 콘센트 없는 병상에서도 현장 경보를 울립니다.</p></div>
</section>'''

# ── dual-track algorithm (patent claims 1–10) ──
secs['s-algo'] = '''<section class="slide" id="s-algo" data-sec="5" data-title="하나의 무게 신호, 두 개의 트랙">
  <div class="frame">
    <p class="crumb"><b>기술 소개</b>핵심 알고리즘 · 이중 트랙 신호처리</p>
    <h2 class="ttl">하나의 무게 신호, 두 개의 트랙 — <em>예측은 안정적으로, 감지는 빠르게</em></h2>
    <p class="al-sub">임상 경보의 <b>72~99%가 오경보</b>라는 보고 — 알람 피로를 줄이려면 <b>환자마다 기준이 바뀌는 감지</b>가 필요합니다</p>
    <svg class="al" viewBox="0 0 1728 600" role="img" aria-label="이중 트랙 신호처리: 무게 신호를 전처리한 뒤 예측 트랙과 감지 트랙이 병렬로 처리하고, 예측한 유속으로 감지 임계값을 갱신하며, 유속 변경이 확정되면 예측 윈도우를 초기화합니다. 결과는 스테이션, 앱, 부저로 알립니다.">
      <defs>
        <marker id="aa" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1C3A8A"/></marker>
        <marker id="ac" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#0891B2"/></marker>
        <filter id="as" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#0B2466" flood-opacity=".12"/></filter>
      </defs>
      <g font-family="Pretendard, sans-serif">
        <rect x="0" y="210" width="230" height="180" rx="22" fill="#FFFFFF" stroke="#DCE2EE" stroke-width="2" filter="url(#as)"/>
        <text x="115" y="262" text-anchor="middle" font-size="19" font-weight="800" fill="#0891B2">INPUT</text>
        <text x="115" y="300" text-anchor="middle" font-size="27" font-weight="850" fill="#0F1A38">무게 신호</text>
        <text x="115" y="334" text-anchor="middle" font-size="20" font-weight="600" fill="#3F4A66">로드셀 → 24-bit ADC</text>
        <text x="115" y="362" text-anchor="middle" font-size="20" font-weight="600" fill="#3F4A66">측정 주기마다 W(t)</text>
        <rect x="280" y="170" width="270" height="260" rx="22" fill="#F3F6FB" stroke="#DCE2EE" stroke-width="2"/>
        <text x="415" y="212" text-anchor="middle" font-size="19" font-weight="800" fill="#0891B2">전처리 · 외란 보정</text>
        <g font-size="21" font-weight="700" fill="#0F1A38">
          <rect x="300" y="232" width="230" height="52" rx="12" fill="#FFFFFF"/><text x="415" y="265" text-anchor="middle">햄펠 필터 · 튀는 값 제거</text>
          <rect x="300" y="294" width="230" height="52" rx="12" fill="#FFFFFF"/><text x="415" y="327" text-anchor="middle">IMU 움직임 구간 마스킹</text>
          <rect x="300" y="356" width="230" height="52" rx="12" fill="#FFFFFF"/><text x="415" y="389" text-anchor="middle">흔들림 클 때 기준 상향</text>
        </g>
        <path d="M232 300 H274" stroke="#1C3A8A" stroke-width="4" fill="none" marker-end="url(#aa)"/>
        <path d="M552 300 C 600 300, 600 120, 650 120" stroke="#1C3A8A" stroke-width="4" fill="none" marker-end="url(#aa)"/>
        <path d="M552 300 C 600 300, 600 480, 650 480" stroke="#1C3A8A" stroke-width="4" fill="none" marker-end="url(#aa)"/>
        <rect x="656" y="30" width="640" height="180" rx="24" fill="#FFFFFF" stroke="#1C3A8A" stroke-width="2.5" filter="url(#as)"/>
        <rect x="680" y="52" width="138" height="38" rx="19" fill="#E8EEFB"/><text x="749" y="78" text-anchor="middle" font-size="20" font-weight="850" fill="#1C3A8A">예측 트랙</text>
        <text x="836" y="80" font-size="22" font-weight="650" fill="#3F4A66">길이가 다른 여러 시간창의 구간 유속 → 평균</text>
        <text x="680" y="138" font-size="36" font-weight="850" fill="#0F1A38">추정 유속 v̂ · 잔량 · 종료 예상 시각</text>
        <text x="680" y="182" font-size="21" font-weight="600" fill="#6B7590">평활화로 안정적인 예측 · 간호사의 다음 교체 시각 안내</text>
        <rect x="656" y="390" width="640" height="180" rx="24" fill="#0B2466" filter="url(#as)"/>
        <rect x="680" y="412" width="138" height="38" rx="19" fill="#1CE8F2"/><text x="749" y="438" text-anchor="middle" font-size="20" font-weight="850" fill="#0B2466">감지 트랙</text>
        <text x="836" y="440" font-size="22" font-weight="650" fill="#D7DFF3">주기마다 무게 차분 ΔW 를 임계값과 비교</text>
        <text x="680" y="498" font-size="32" font-weight="850" fill="#FFFFFF">투여 중단 · 역류/외력 · 급속 주입 · 잔량 부족</text>
        <text x="680" y="542" font-size="21" font-weight="600" fill="#AFC0E6">차분의 방향 · 크기 · 지속 시간으로 이상 유형 분류</text>
        <path d="M1170 214 V384" stroke="#0891B2" stroke-width="4" fill="none" marker-end="url(#ac)"/>
        <rect x="990" y="262" width="300" height="74" rx="16" fill="#E6FBFD" stroke="#0891B2" stroke-width="2"/>
        <text x="1140" y="292" text-anchor="middle" font-size="20" font-weight="850" fill="#0E7490">환자별 적응 임계값</text>
        <text x="1140" y="322" text-anchor="middle" font-size="22" font-weight="800" fill="#0F1A38">θ = max( θ_min , k · v̂ )</text>
        <path d="M720 386 V216" stroke="#E5484D" stroke-width="3.5" stroke-dasharray="9 7" fill="none" marker-end="url(#aa)"/>
        <text x="736" y="288" font-size="19" font-weight="800" fill="#E5484D">유속 변경 확정</text>
        <text x="736" y="314" font-size="19" font-weight="700" fill="#E5484D">→ 시간창 초기화 · 즉시 재추정</text>
        <path d="M1298 120 C 1340 120, 1340 300, 1382 300" stroke="#1C3A8A" stroke-width="4" fill="none" marker-end="url(#aa)"/>
        <path d="M1298 480 C 1340 480, 1340 300, 1382 300" stroke="#1C3A8A" stroke-width="4" fill="none" marker-end="url(#aa)"/>
        <rect x="1388" y="150" width="340" height="300" rx="24" fill="#FFFFFF" stroke="#DCE2EE" stroke-width="2" filter="url(#as)"/>
        <text x="1558" y="196" text-anchor="middle" font-size="19" font-weight="800" fill="#0891B2">OUTPUT · 알림</text>
        <g font-size="23" font-weight="750" fill="#0F1A38">
          <text x="1416" y="246">● 스테이션 대시보드</text>
          <text x="1416" y="290">● 보호자 · 간호사 앱</text>
          <text x="1416" y="334">● 병상 부저</text>
        </g>
        <line x1="1412" y1="360" x2="1704" y2="360" stroke="#DCE2EE" stroke-width="2"/>
        <text x="1416" y="396" font-size="19" font-weight="650" fill="#3F4A66">통신 끊김 → 링버퍼 보존</text>
        <text x="1416" y="424" font-size="19" font-weight="650" fill="#3F4A66">재연결 시 일괄 전송 · 기록 유실 0</text>
      </g>
    </svg>
    <p class="pill-n al-q">두 트랙이 <em>같은 신호를 병렬로</em> — 저사양 MCU 하나로 안정적 예측과 수 초 이내 감지를 동시에</p>
    <p class="src">출처: 특허출원 「이중 트랙 신호처리 기반 탈부착형 수액 모니터링 장치 및 그 방법」 청구항 1–10 · 오경보 비율 – 동 명세서 배경기술 인용</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>핵심 알고리즘입니다. 병원 경보의 대부분이 오경보라 간호사들이 알람에 무뎌진다는 보고가 있습니다. 그래서 저희는 하나의 무게 신호를 두 트랙으로 나눴습니다.</p><p>예측 트랙은 길이가 다른 여러 시간창의 유속을 평균해 잔량과 종료 시각을 안정적으로 예측하고, 감지 트랙은 매 주기의 무게 변화를 보고 투여 중단, 역류, 급속 주입, 잔량 부족을 수 초 안에 잡아냅니다.</p><p>핵심은 감지 기준이 예측한 유속에 맞춰 환자마다 자동으로 바뀐다는 점입니다. 간호사가 유속을 바꾸면 이를 확정하고 예측을 즉시 다시 계산합니다.</p></div>
</section>'''

# ── patent (filed) + data ──
secs['s-patent'] = '''<section class="slide" id="s-patent" data-sec="6" data-title="특허 출원 · 실증 데이터">
  <div class="frame">
    <p class="crumb"><b>특허 · 실증</b>특허 출원 · 시제품 실험 결과</p>
    <h2 class="ttl">특허로 <em>핵심 알고리즘을 지키고</em>, 데이터로 <em>증명합니다</em></h2>
    <div class="body">
      <div class="pt7">
        <div class="card pl">
          <p class="tg">특허 출원 완료 · 2026.11 · 출원인 원광대학교 산학협력단</p>
          <h3>이중 트랙 신호처리 기반<br>탈부착형 수액 모니터링 장치 및 그 방법</h3>
          <p class="mt">청구항 10항 · 심사청구 · 발명자 INFUTECH 팀</p>
          <ul>
            <li><i>1</i><div><b>이중 트랙 병렬 처리</b><span>예측 · 감지 트랙이 같은 신호를 독립 처리 · 청구항 1, 9</span></div></li>
            <li><i>2</i><div><b>환자별 적응 임계값</b><span>θ = max(θ_min, k·v̂) · 청구항 2</span></div></li>
            <li><i>3</i><div><b>이상 유형 분류 · 유속 변경 재추정</b><span>중단 · 역류/외력 · 급속 · 잔량 부족 · 청구항 4, 5, 10</span></div></li>
            <li><i>4</i><div><b>다층 외란 보정 · 기록 보존</b><span>IMU 마스킹 · 햄펠 필터 · 링버퍼 · 청구항 6–8</span></div></li>
          </ul>
        </div>
        <div class="ncard pr">
          <p class="tg">시제품 실험 · 실증 데이터</p>
          <div class="kv"><b>94.7<small>%</small></b><span>잔량 · 종료 시각 예측 정확도</span></div>
          <div class="kv"><b>2.3<small>초</small></b><span>평균 이상 감지 시간</span></div>
          <div class="kv"><b>2.9<small>%</small></b><span>위양성 — 오경보</span></div>
          <div class="kv"><b>1.3<small>%</small></b><span>위음성 — 놓친 이상</span></div>
          <p class="ft">500 mL 생리식염수 · 20 / 40 / 60 / 80 gtt/min · 각 10회</p>
        </div>
      </div>
    </div>
    <p class="src">출처: 특허출원서(2026.11, 원광대학교 산학협력단) 명세서 실시예 · AIT 2026 국제학술대회 논문(공지예외 주장) · 실험실 결과이며 임상 검증은 후속 진행</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>이 알고리즘은 원광대학교 산학협력단 명의로 특허를 출원했습니다. 청구항 10개로, 이중 트랙 병렬 처리와 환자별 적응 임계값, 이상 유형 분류, 외란 보정까지 권리로 묶었습니다.</p><p>시제품 실험에서 잔량과 종료 시각 예측 정확도는 94.7퍼센트, 이상 감지는 평균 2.3초, 오경보는 2.9퍼센트, 놓친 이상은 1.3퍼센트였습니다.</p></div>
</section>'''

# ── pricing / customer ROI ──
secs['s-price'] = '''<section class="slide" id="s-price" data-sec="7" data-title="병상당 25만 원 — 인퓨전 펌프의 1/4로 전 병상에">
  <div class="frame">
    <p class="crumb"><b>비즈니스 모델</b>가격 · 고객 도입 효과 · 수익 구조</p>
    <h2 class="ttl">병상당 25만 원 — <em>인퓨전 펌프의 1/4로 전 병상에</em></h2>
    <div class="body">
      <div class="pr8">
        <div class="card c1">
          <p class="h">가격 비교 · 1대</p>
          <div class="bar"><span>인퓨전 펌프</span><i style="--w:100%"><b>100만 원+</b></i><em>정밀 투여 · 중환자실 중심</em></div>
          <div class="bar me"><span>INFU RETRO</span><i style="--w:25%"><b>25만 원</b></i><em>감시 · 알림 · 일반 병상 전체</em></div>
          <p class="x">유량 제어 없이 <b>감시 · 통지만</b> — 펌프를 대체하지 않고 <b>펌프가 없는 병상을 채움</b></p>
        </div>
        <div class="ncard c2">
          <p class="h">300병상 병원 도입 예시</p>
          <div class="cmp"><div><span>전 병상 펌프</span><b>3억 원+</b></div><div class="me"><span>전 병상 INFU RETRO</span><b>7,500만 원</b></div></div>
          <p class="sv">초기 도입비 <b>약 75% 절감</b></p>
          <p class="ft">기존 폴대 · 수액세트 그대로 → 교체 · 교육 비용 0</p>
        </div>
        <div class="card c3">
          <p class="h">수익 구조</p>
          <ol>
            <li><i>1</i><div><b>모듈 판매 · 25만 원</b><span>유통사 통해 판매 · 설치</span></div></li>
            <li><i>2</i><div><b>월 관리 구독</b><span>관제 SaaS · A/S · 교체 · 기관 규모별 차등</span></div></li>
            <li><i>3</i><div><b>B2G · 데이터</b><span>공공 스마트 의료 사업 · 투여 데이터</span></div></li>
          </ol>
          <div class="ue"><div><span>대당 원가</span><b>8만 원</b></div><div><span>공헌이익</span><b>17만 원 · 68%</b></div></div>
        </div>
      </div>
      <p class="pill-n pr8-q">한 번 팔고 끝이 아니라 — 원가 회수 뒤 <em>병상마다 반복 매출(MRR)</em>이 쌓입니다</p>
    </div>
    <p class="src">출처: 판매가 · 원가 · 공헌이익률 – INFUTECH 사업계획서(2026) · 펌프 가격 – 국산 범용 인퓨전 펌프 국내 판매가 약 99만~121만 원(2026.11 검색) · 300병상 예시는 병상당 1대 가정 · 구독 요금은 기관 규모별 책정 중</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>가격입니다. 인퓨전 펌프는 대당 100만 원이 넘지만, 저희 모듈은 병상당 25만 원입니다. 300병상 병원이 모든 병상에 펌프를 놓으면 3억 원이 넘지만, INFU RETRO는 7,500만 원으로 약 75퍼센트를 줄입니다. 기존 폴대와 수액세트를 그대로 쓰니 교체와 교육 비용도 들지 않습니다.</p><p>수익은 세 겹입니다. 모듈 판매, 관제와 유지보수를 묶은 월 관리 구독, 그리고 공공 사업과 데이터입니다. 대당 원가는 8만 원이라 판매만으로 68퍼센트가 남고, 그 뒤로는 병상마다 구독 매출이 쌓입니다.</p></div>
</section>'''

# BM structure diagram (from the festival deck) as a main slide
crumb('s-bmcost', '비즈니스 모델', '비즈니스 구조도 · 생산 → INFUTECH → 유통 → 병원 · 공공')
secs['s-bmcost'] = re.sub(r'data-sec="\d+"', 'data-sec="7"', secs['s-bmcost'], count=1).replace('class="slide ax"', 'class="slide"', 1)
note('s-bmcost', '비즈니스 구조입니다. 생산은 PCB와 금형, 사출을 외주로 맡겨 고정비를 줄이고, 저희는 모듈과 이상 감지 AI, 관제 SaaS에 집중합니다.', '모듈은 의료기기 유통사를 통해 병원에 판매 · 설치되고, 설치 뒤에는 저희가 병원에 관제와 유지보수를 직접 제공해 월 구독료를 받습니다. 모이는 투여 데이터로 AI를 고도화하고, 공공에는 관제 인프라를 제공해 보조금 사업과 연계합니다.')

# ── team ──
secs['s-team'] = '''<section class="slide" id="s-team" data-sec="11" data-title="팀 WON SHOT — 만들고, 검증하고, 수상으로 증명한 팀">
  <div class="frame">
    <p class="crumb"><b>팀 소개</b>TEAM WON SHOT · 대표자 및 팀원</p>
    <h2 class="ttl">팀 WON SHOT — <em>만들고, 검증하고, 수상으로 증명했습니다</em></h2>
    <div class="tm9">
      <div class="ncard ld">
        <div class="ph"><img src="media/m-kwon.webp" alt="팀장 권용현"></div>
        <p class="k">팀장 · 대표</p><h3>권용현</h3><p class="af">한양대학교 대학원 인공지능학과</p>
        <ul><li><b>2026</b>산업통상부장관상</li><li><b>2025</b>과학기술정보통신부 장관 표창</li><li><b>2024</b>하나 소셜벤처 유니버시티 최우수팀 선발</li><li><b>2026</b>모두의창업 1기 2R 진출 · U300 최종 선발</li></ul>
      </div>
      <div class="card hx">
        <p class="h">팀 이력</p>
        <ul><li><b>2025</b><span>전북 DRIVE UP 경진대회 — 대상</span><em>전북특별자치도지사상</em></li>
            <li><b>2025</b><span>전북 지역문제 해결 경진대회 — 대상</span><em>전북특별자치도지사상</em></li>
            <li><b>2025</b><span>강릉 지역문제 해결 경진대회 — 대상</span><em>강릉시장상</em></li>
            <li><b>2025</b><span>전주 청년 창업경진대회</span><em>전북중소벤처기업청장상</em></li>
            <li><b>2026</b><span>GIST 창업경진대회</span><em>GIST 총장상</em></li></ul>
        <p class="more">외 <b>52</b>건 수상</p>
      </div>
      <div class="mb">
        <div><img src="media/m-jeong.webp" alt="정익상"><b>정익상</b><span>알고리즘 · 펌웨어</span></div>
        <div><img src="media/m-han-wj.webp" alt="한우진"><b>한우진</b><span>3D 설계 · 논문 제1저자</span></div>
        <div><img src="media/m-choi.webp" alt="최이지"><b>최이지</b><span>서버 · 대시보드</span></div>
        <div><img src="media/team-han-yerin.webp" alt="한예린"><b>한예린</b><span>헬스케어 SW · 검증</span></div>
        <div><img src="media/team-kim-eungang.webp" alt="김은강"><b>김은강</b><span>임상병리 · 실증 설계</span></div>
        <div><img src="media/m-han-b.webp" alt="한별"><b>한별</b><span>간호 · 현장 실증</span></div>
      </div>
    </div>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>팀 WON SHOT입니다. 저는 한양대학교 대학원 인공지능학과에서 연구하며 올해 산업통상부장관상, 작년 과학기술정보통신부 장관 표창을 받았습니다.</p><p>팀은 전북 DRIVE UP과 전북, 강릉 지역문제 해결 경진대회 대상을 비롯해 57건을 수상했습니다. 알고리즘, 3D 설계, 서버, 헬스케어 SW, 임상병리와 간호까지, 만들고 검증할 사람이 모두 모였습니다.</p></div>
</section>'''

# closing: team name instead of the festival
secs['s-end'] = secs['s-end'].replace('<p class="yr">2026 공학페스티벌</p>', '<p class="yr">INFUTECH · TEAM WON SHOT</p>')
secs['s-end'] = secs['s-end'].replace('<p class="org">감사합니다 · INFUTECH</p>', '<p class="org">감사합니다 · TEAM WON SHOT</p>')
secs['s-end'] = re.sub(r'<div class="note" hidden>.*?</div>', '<div class="note" hidden><p>폴대는 그대로, 수액은 놓치지 않게. 팀 WON SHOT이 사회적 약자도 안심할 수 있는 병상을 만들겠습니다. 감사합니다.</p></div>', secs['s-end'], count=1, flags=re.S)

# patent is filed now
for k in list(secs):
    secs[k] = secs[k].replace('특허 출원 진행 중', '특허 출원 완료').replace('변리사 통해 출원 진행 중', '2026.11 출원 · 원광대 산학협력단').replace('변리사 통해 출원 · HW 결합 구조 · 알고리즘', '2026.11 출원 · 청구항 10항')

secs['s-a3'] = secs['s-a3'].replace('PL · AI 엔지니어', '알고리즘 · 펌웨어').replace('F/W · PCB 개발 총괄', '팀장 · H/W · AI')
note('s-a3', '개발은 팀장 권용현이 하드웨어와 AI를, 정익상이 알고리즘과 펌웨어를, 한우진이 3D 설계와 논문을, 최이지가 서버와 대시보드를, 한예린이 헬스케어 소프트웨어 검증을 맡습니다. 김은강은 임상병리 관점에서 실증을 설계하고, 한별과 원광대 간호학과가 현장 실증을 함께합니다. 유통은 의료기기 유통 지원 업체가 판로를 맡습니다.')
# market slide note tightened for the new pacing
note('s-market', '시장입니다. 글로벌 인퓨전 펌프 시장은 약 25조 원, 연 7.6퍼센트씩 성장합니다. 국내 일반 병상 38만 개에 모듈을 붙이면 약 950억 원이고, 초기 3년은 전북 2차 병원에서 25억에서 38억 원을 목표로 합니다.')

# moved to the appendix: algorithm details (CNN), mock-ward tests, safety statistics
APPX_EXTRA = [('s-ai', 'A6', '알고리즘 상세 · 칼만 필터 · 4×4 패턴 · 경량 CNN'), ('s-test', 'A7', '모의 임상 환경 테스트'), ('s-safety', 'A8', '환자안전사고 통계'), ('s-survey', 'A9', '간호사 설문 · 현장 니즈'), ('s-bm', 'A10', '구독 요금 구조')]
for sid, k, t in APPX_EXTRA:
    s = secs[sid]
    if 'class="slide ax' not in s: s = s.replace('<section class="slide"', '<section class="slide ax"', 1)
    s = re.sub(r'<p class="crumb">.*?</p>', f'<p class="crumb"><b>부록 {k}</b>{t}</p>', s, count=1, flags=re.S)
    s = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda m: f'<p class="pg"{m.group(1)}>{k}</p>', s, count=1)
    secs[sid] = s

ORDER = [('s-cover', 0), ('s-nurse', 1), ('s-gap', 1), ('s-need', 1), ('s-limits', 2), ('s-interview', 2),
         ('s-product', 3), ('s-demo', 4), ('s-pcb', 5), ('s-algo', 5), ('s-patent', 6), ('s-academic', 6),
         ('s-market', 7), ('s-bmcost', 7), ('s-price', 7), ('s-deal', 8), ('s-road', 9), ('s-impact', 10), ('s-team', 11), ('s-end', 12),
         ('s-a1', 13), ('s-a2', 13), ('s-a3', 13), ('s-a4', 13), ('s-a5', 13), ('s-ai', 13), ('s-test', 13), ('s-safety', 13), ('s-survey', 13), ('s-bm', 13)]
TIMES = {'s-cover': 14, 's-nurse': 30, 's-gap': 45, 's-need': 10, 's-limits': 36, 's-interview': 30, 's-product': 20, 's-demo': 25,
         's-pcb': 30, 's-algo': 45, 's-patent': 36, 's-academic': 20, 's-market': 34, 's-bmcost': 40, 's-price': 38, 's-deal': 32,
         's-road': 32, 's-impact': 30, 's-team': 38, 's-end': 15}

STARTUP_CSS = '''
/* ---------- startup-competition revision ---------- */
.cov .cvb { position: absolute; left: 96px; top: 572px; display: flex; gap: 14px; z-index: 3; }
.cov .cvb li { padding: 12px 22px; border-radius: 14px; background: #FFFFFF; border: 1.5px solid var(--line); box-shadow: 0 10px 24px rgba(14, 30, 80, .08); font-size: 20px; font-weight: 600; color: var(--ink2); }
.cov .cvb li b { display: block; font-size: 26px; font-weight: 800; color: var(--nv); margin-bottom: 2px; }
.cov .cvb li:first-child { background: var(--nv); border-color: var(--nv); color: #DCE4F7; } .cov .cvb li:first-child b { color: var(--cy); }
.pc6 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1.25fr 1fr; grid-template-rows: 1fr auto; gap: 24px 28px; }
.pc6 figure { position: relative; overflow: hidden; display: flex; flex-direction: column; }
.pc6 figure > div { flex: 1; min-height: 0; background: #EEF1F6; display: grid; place-items: center; }
.pc6 figure > div.dk { background: #0A0A0A; }
.pc6 figure img { width: 100%; height: 100%; object-fit: contain; }
.pc6 figcaption { padding: 10px 18px; font-size: 20px; font-weight: 750; color: var(--nv); border-top: 1.5px solid var(--line); }
.pc6 .rr { display: grid; grid-template-rows: 1fr 1fr; gap: 20px; min-height: 0; }
.pc6 .chips { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.pc6 .chips div { padding: 16px 20px; border-radius: 16px; background: var(--bg2); border: 1.5px solid var(--line); }
.pc6 .chips span { font-size: 18px; font-weight: 800; color: var(--cyd); }
.pc6 .chips b { display: block; margin-top: 2px; font-size: 25px; color: var(--ink); letter-spacing: -.02em; }
.pc6 .chips i { font-style: normal; font-size: 18px; color: var(--ink2); font-weight: 500; }
.pc6 .chips .hi { background: var(--nv); border-color: var(--nv); } .pc6 .chips .hi span { color: var(--cy); } .pc6 .chips .hi b { color: #FFFFFF; } .pc6 .chips .hi i { color: #C9D4EE; }
.al-sub { position: absolute; left: 96px; right: 96px; top: 190px; font-size: 25px; font-weight: 500; color: var(--ink2); }
.al-sub b { color: var(--rd); font-weight: 800; } .al-sub b + b { color: var(--nv2); }
.al { position: absolute; left: 96px; top: 252px; width: 1728px; height: 600px; overflow: visible; }
.al-q { position: absolute; left: 96px; right: 96px; bottom: 74px; }
.pt7 .pl .mt { margin-top: 10px; font-size: 21px; font-weight: 600; color: var(--mute); }
.pt7 .pr .kv b { font-size: 78px; min-width: 250px; }
.pt7 .pr .kv span { font-size: 23px; }
.pr8 { display: grid; grid-template-columns: 1.15fr 1fr 1.1fr; gap: 28px; height: 650px; }
.pr8 .h { font-size: 24px; font-weight: 800; color: var(--nv); }
.pr8 .c1, .pr8 .c3 { padding: 30px 32px; display: flex; flex-direction: column; }
.pr8 .bar { margin-top: 40px; }
.pr8 .c1 .bar + .bar { margin-top: 34px; }
.pr8 .bar span { font-size: 26px; font-weight: 800; color: var(--ink); }
.pr8 .bar i { display: flex; align-items: center; margin-top: 12px; height: 84px; width: var(--w); border-radius: 12px; background: #C3CADB; padding: 0 18px; font-style: normal; }
.pr8 .bar.me i { background: var(--nv); min-width: 190px; }
.pr8 .bar i b { font-size: 34px; color: #FFFFFF; white-space: nowrap; }
.pr8 .bar em { display: block; margin-top: 8px; font-style: normal; font-size: 19px; color: var(--mute); font-weight: 600; }
.pr8 .c1 .x { margin-top: auto; padding: 20px 22px; border-radius: 14px; background: var(--bg2); font-size: 22px; line-height: 1.5; color: var(--ink2); font-weight: 500; }
.pr8 .c1 .x b { color: var(--nv); }
.pr8 .c2 { padding: 30px 32px; display: flex; flex-direction: column; }
.pr8 .c2 .h { color: var(--cy); }
.pr8 .c2 .cmp { margin-top: 26px; display: grid; gap: 16px; }
.pr8 .c2 .cmp div { padding: 18px 22px; border-radius: 16px; background: rgba(255, 255, 255, .08); border: 1px solid rgba(255, 255, 255, .16); }
.pr8 .c2 .cmp span { font-size: 20px; color: #C9D4EE; font-weight: 600; }
.pr8 .c2 .cmp b { display: block; font-size: 52px; color: #FFFFFF; letter-spacing: -.03em; line-height: 1.15; }
.pr8 .c2 .cmp div:first-child b { color: #9AA8C9; text-decoration: line-through; text-decoration-thickness: 3px; }
.pr8 .c2 .cmp .me { background: rgba(28, 232, 242, .14); border-color: rgba(28, 232, 242, .5); } .pr8 .c2 .cmp .me b { color: var(--cy); }
.pr8 .c2 .sv { margin-top: 22px; font-size: 30px; font-weight: 700; color: #FFFFFF; } .pr8 .c2 .sv b { color: var(--cy); font-size: 1.25em; }
.pr8 .c2 .ft { margin-top: auto; font-size: 19px; color: #AFC0E6; font-weight: 500; }
.pr8 .c3 ol { margin-top: 30px; display: grid; gap: 30px; }
.pr8 .c3 li { display: flex; gap: 16px; align-items: center; }
.pr8 .c3 li i { flex: none; width: 46px; height: 46px; border-radius: 50%; background: var(--nv); color: #FFFFFF; font-style: normal; font-size: 22px; font-weight: 800; display: grid; place-items: center; }
.pr8 .c3 li b { display: block; font-size: 28px; color: var(--ink); }
.pr8 .c3 li span { font-size: 20px; color: var(--ink2); font-weight: 500; }
.pr8 .c3 .ue { margin-top: auto; display: grid; grid-template-columns: 1fr 1.3fr; gap: 12px; }
.pr8 .c3 .ue div { padding: 14px 18px; border-radius: 14px; background: var(--bg2); }
.pr8 .c3 .ue span { font-size: 18px; color: var(--mute); font-weight: 700; }
.pr8 .c3 .ue b { display: block; font-size: 34px; color: var(--nv); }
.pr8-q { margin-top: 26px; }
.pr8 .c3 ol { flex: 1; align-content: space-evenly; margin-top: 10px; }
.pr8 .c2 .cmp { flex: 1; align-content: center; gap: 26px; margin-top: 10px; }
.pr8 .c2 .cmp b { font-size: 62px; }
.pr8 .c2 .sv { margin-top: 10px; margin-bottom: 24px; }
.tm9 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1fr 1.25fr; grid-template-rows: 1fr auto; gap: 24px 28px; }
.tm9 .ld { padding: 30px 34px; display: grid; grid-template-columns: 170px 1fr; grid-template-rows: auto auto auto 1fr; column-gap: 28px; }
.tm9 .ld .ph { grid-row: 1 / 4; width: 170px; height: 170px; border-radius: 50%; overflow: hidden; border: 5px solid var(--cy); }
.tm9 .ld .ph img { width: 100%; height: 100%; object-fit: cover; }
.tm9 .ld .k { align-self: end; font-size: 20px; font-weight: 800; color: var(--cy); }
.tm9 .ld h3 { font-size: 52px; font-weight: 800; color: #FFFFFF; letter-spacing: -.03em; line-height: 1.15; }
.tm9 .ld .af { font-size: 21px; font-weight: 600; color: #C9D4EE; }
.tm9 .ld ul { grid-column: 1 / -1; margin-top: 24px; display: grid; gap: 12px; align-content: start; }
.tm9 .ld li { display: flex; gap: 14px; align-items: baseline; font-size: 23px; font-weight: 650; color: #FFFFFF; padding: 10px 0; border-bottom: 1px solid rgba(255, 255, 255, .14); }
.tm9 .ld li b { color: var(--cy); font-size: 20px; min-width: 52px; }
.tm9 .hx { padding: 28px 32px; display: flex; flex-direction: column; }
.tm9 .hx .h { font-size: 24px; font-weight: 800; color: var(--nv); }
.tm9 .hx ul { margin-top: 14px; display: grid; gap: 6px; }
.tm9 .hx li { display: grid; grid-template-columns: 62px 1fr auto; align-items: baseline; gap: 12px; padding: 11px 0; border-bottom: 1.5px solid var(--line); }
.tm9 .hx li b { font-size: 20px; color: var(--cyd); }
.tm9 .hx li span { font-size: 23px; font-weight: 700; color: var(--ink); }
.tm9 .hx li em { font-style: normal; font-size: 19px; font-weight: 650; color: var(--nv2); }
.tm9 .hx .more { margin-top: auto; align-self: flex-end; padding: 8px 22px; border-radius: 99px; background: var(--nv); color: #FFFFFF; font-size: 24px; font-weight: 700; }
.tm9 .hx .more b { color: var(--cy); font-size: 1.3em; }
.tm9 .mb { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(6, 1fr); gap: 16px; }
.tm9 .mb div { display: grid; grid-template-columns: 64px 1fr; grid-template-rows: auto auto; column-gap: 12px; align-items: center; padding: 12px 14px; border-radius: 16px; background: var(--bg2); border: 1.5px solid var(--line); }
.tm9 .mb img { grid-row: 1 / 3; width: 64px; height: 64px; border-radius: 50%; object-fit: cover; }
.tm9 .mb b { font-size: 22px; color: var(--ink); align-self: end; }
.tm9 .mb span { font-size: 16px; font-weight: 600; color: var(--ink2); align-self: start; }
'''
