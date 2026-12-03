# Stage 3 (exec'd after startup.py): patent as the document itself · cost / margin breakdown ·
# papers with certificates · achievements (ministerial award, 모두의창업, Jeonbuk promo video).

secs['s-patent'] = '''<section class="slide" id="s-patent" data-sec="6" data-title="특허 출원 — 특허 문서로 보는 핵심 권리">
  <div class="frame">
    <p class="crumb"><b>특허 · 실증</b>특허출원서 원문 · 시제품 실험 결과</p>
    <h2 class="ttl">특허 출원 완료 — <em>특허 문서</em>로 확인하는 핵심 권리</h2>
    <div class="pd7">
      <div class="docs">
        <figure><img src="media/pat-p05.webp" alt="특허출원서 발명의 설명 — 발명의 명칭, 기술분야, 배경기술"><figcaption>발명의 설명</figcaption></figure>
        <figure><img src="media/pat-p51.webp" alt="특허출원서 청구범위 — 청구항 1, 2"><figcaption>청구범위 · 청구항 1</figcaption></figure>
        <figure><img src="media/pat-p59.webp" alt="특허출원서 도면 — 도 3 장치 구성, 도 4 이중 트랙 처리 흐름(대표도)"><figcaption>도면 · 대표도 도 4</figcaption></figure>
      </div>
      <div class="ncard pr">
        <p class="tg">특허출원서 · 2026.11.24</p>
        <h3>이중 트랙 신호처리 기반<br>탈부착형 수액 모니터링 장치 및 그 방법</h3>
        <dl><dt>출원인</dt><dd>원광대학교 산학협력단</dd><dt>청구항</dt><dd>10항 · 심사청구</dd><dt>발명자</dt><dd>INFUTECH 팀</dd></dl>
        <ol class="cl"><li><b>청구항 1</b>예측 · 감지 두 트랙을 동시에 처리</li><li><b>청구항 2</b>적응형 임계값 θ = max(θmin, k·v̂)</li><li><b>청구항 5 · 6</b>유량 변경 시 윈도우 재설정 · 흔들림 마스킹</li></ol>
        <div class="kv4"><div><b>94.7<small>%</small></b><span>예측 정확도</span></div><div><b>2.3<small>초</small></b><span>이상 감지</span></div><div><b>2.9<small>%</small></b><span>오경보</span></div><div><b>1.3<small>%</small></b><span>놓친 이상</span></div></div>
        <p class="ft">명세서 실시예 · 500 mL 생리식염수 · 20~80 gtt/min · 각 10회</p>
      </div>
    </div>
    <p class="src">출처: 특허출원서(2026.11.24, 출원인 원광대학교 산학협력단) 발명의 설명 · 청구범위 · 도면 원문 · 실험값은 동 명세서 실시예(실험실 결과, 임상 검증은 후속)</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>특허는 출원을 마쳤습니다. 화면이 실제 특허출원서입니다. 원광대학교 산학협력단 명의로, 이중 트랙 신호처리 기반 탈부착형 수액 모니터링 장치에 대해 청구항 10개를 심사청구했고, 대표도면이 방금 보신 두 트랙 구조입니다.</p><p>명세서 실시예에서 예측 정확도 94.7퍼센트, 이상 감지 2.3초, 오경보 2.9퍼센트, 놓친 이상 1.3퍼센트를 확인했습니다.</p></div>
</section>'''

secs['s-paper'] = '''<section class="slide" id="s-paper" data-sec="6" data-title="논문 — 국내외 학회에서 알고리즘을 검증받았습니다">
  <div class="frame">
    <p class="crumb"><b>특허 · 실증</b>국내외 학술 발표 · 우수논문상</p>
    <h2 class="ttl">국내외 학회에서 <em>알고리즘을 먼저 검증</em>받았습니다</h2>
    <div class="pp8">
      <div class="pages"><figure><img src="media/paper-1.webp" alt="논문 1쪽 — 상태 패턴 분석 기반 수액 이상 감지 알고리즘: 초록, 서론, 연구 내용"><figcaption>논문 1 / 2</figcaption></figure><figure><img src="media/paper-2.webp" alt="논문 2쪽 — 4×4 부호화 패턴과 CNN 분류, 선행 연구 비교, 참고문헌"><figcaption>논문 2 / 2</figcaption></figure></div>
      <div class="aws">
        <div class="aw"><img src="media/award-best.webp" alt="AIT 2026 Best Paper Award 상장"><div><span class="k">국제 · AIT 2026 · 베트남 다낭</span><h4>Best Paper Award</h4><p>Design of a Dual-Track Algorithm for Real-Time IV Monitoring Based on Load Cell</p><p class="pt">이중 트랙 · 감지 2.3초 · 오경보 2.9%</p></div></div>
        <div class="aw"><img src="media/award-kr.webp" alt="우수논문상 상장"><div><span class="k">국내 · 한국혁신산업학회 · 2026.07.06</span><h4>우수논문상</h4><p>CNN 상태 패턴 분석 기반 정맥 수액 이상 감지 알고리즘</p><p class="pt">3상태 부호화 → 4×4 패턴 → 경량 CNN · 파라미터 약 660개 · 메모리 약 10KB · ESP32 탑재</p></div></div>
      </div>
    </div>
    <p class="src">논문: 한우진 · 정익상 · 권용현 · 최이지 · 이완범, 「상태 패턴 분석 기반 수액 이상 감지 알고리즘」 · AIT 2026 국제학술대회 Best Paper</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>알고리즘은 학회에서 먼저 검증받았습니다. 이중 트랙 알고리즘은 국제 학회 AIT 2026에서 Best Paper를, 무게 변화를 4×4 그림으로 바꿔 경량 CNN으로 판별하는 논문은 국내 학회에서 우수논문상을 받았습니다. 모델은 약 10킬로바이트라 ESP32에서 바로 돌아갑니다.</p></div>
</section>'''

secs['s-proof'] = '''<section class="slide" id="s-proof" data-sec="6" data-title="성과 — 수상 · 선발 · 지역 방송">
  <div class="frame">
    <p class="crumb"><b>성과</b>정부 포상 · 창업 프로그램 선발 · 지역 방송 홍보</p>
    <h2 class="ttl">상으로, 선발로, 방송으로 — <em>이미 시장의 검증</em>을 받고 있습니다</h2>
    <div class="pf9">
      <div class="card c1">
        <p class="tg">정부 포상 · 2026.11.19</p>
        <div class="im2"><img src="media/award-newturn.webp" alt="청년 뉴턴 2026 창의적종합설계경진대회 산업통상부장관상 최우수상 시상식"><img src="media/booth-newturn.webp" alt="청년 뉴턴 2026 인퓨테크 전시 부스 — 지능형 수액 모니터링 링거 폴대"></div>
        <h3>산업통상부장관상 · 최우수상</h3><p>청년 뉴턴 2026 창의적종합설계경진대회<br>전국 73개 대학 149팀 · 공동 2위</p>
      </div>
      <div class="card c2">
        <p class="tg">창업 프로그램 선발</p>
        <div class="lg"><img src="media/modu-logo.webp" alt="모두의창업"><img src="media/yumang300.png" alt="학생 창업유망팀 300+"></div>
        <h3>모두의창업 1기 · 2R 진출</h3><p>학생 창업유망팀 U300 최종 선발</p>
        <div class="tv"><img src="media/tv-kwon.webp" alt="지역 방송 인터뷰 — 권용현, 링거 폴대 위에 끼우는 모듈형 제품 설명"><span>지역 방송 인터뷰 · 팀장 권용현</span></div>
      </div>
      <div class="ncard c3">
        <p class="tg">모두의창업 전북 · 홍보 영상</p>
        <div class="vd"><video src="media/modu-tv.mp4" poster="media/modu-tv-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="모두의창업 전북 홍보 영상 — AI 수액 모니터링 인퓨테크 권용현 청년예비창업자"></video></div>
        <p>“AI 수액 모니터링” — 전북 대표 청년예비창업자로 소개</p>
      </div>
    </div>
    <p class="src">출처: 산업통상부 「청년 뉴턴(NEW:TURN) 2026」(2026.11.19) · 모두의창업 전북 홍보 영상 · 지역 방송 인터뷰 화면</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>성과입니다. 전국 73개 대학 149팀이 겨룬 창의적종합설계경진대회에서 산업통상부장관상 최우수상을 받았고, 모두의창업 1기 2라운드 진출과 학생 창업유망팀 U300 최종 선발로 창업 역량도 인정받았습니다.</p><p>모두의창업 전북 홍보 영상과 지역 방송에도 AI 수액 모니터링 대표 사례로 소개됐습니다.</p></div>
</section>'''

secs['s-cost'] = '''<section class="slide" id="s-cost" data-sec="7" data-title="대당 원가 8만 원 — 제작비 · 운영비 · 유통 마진까지">
  <div class="frame">
    <p class="crumb"><b>비즈니스 모델</b>단위 경제성 · 제작비 · 유통 마진</p>
    <h2 class="ttl">판매가 25만 원 중 <em>17만 원이 남습니다</em> — 제작비 · 운영비 · 유통 마진까지</h2>
    <div class="ct9">
      <div class="card wf">
        <p class="h">판매가 25만 원의 구성</p>
        <div class="stk"><span class="a" style="flex:3.5"><b>3.5만</b>제조</span><span class="b" style="flex:2"><b>2.0만</b>운영</span><span class="c" style="flex:2.5"><b>2.5만</b>유통</span><span class="p" style="flex:17"><b>17만 원</b>공헌이익 68%</span></div>
        <div class="tbl">
          <div class="g a"><p class="gh"><b>제조 원가</b><em>3.5만</em></p><p><span>하드웨어 BOM · PCB · 로드셀 · 배터리 · 사출</span><em>1.5만</em></p><p><span>조립 · SMT 외주</span><em>1.0만</em></p><p><span>테스트 · 검수 · 캘리브레이션</span><em>0.5만</em></p><p><span>패키징</span><em>0.5만</em></p></div>
          <div class="g b"><p class="gh"><b>운영 비용</b><em>2.0만</em></p><p><span>인증비 배분 · KC · 인허가</span><em>0.7만</em></p><p><span>클라우드 IoT · 관제 SaaS 인프라</span><em>0.5만</em></p><p><span>A/S · 불량 대응 충당금</span><em>0.8만</em></p></div>
          <div class="g c"><p class="gh"><b>유통 비용</b><em>2.5만</em></p><p><span>물류 · 배송</span><em>0.5만</em></p><p><span>유통 수수료 · 영업 마케팅</span><em>2.0만</em></p></div>
        </div>
        <div class="kp"><div><span>대당 총원가</span><b>8만 원</b><i>판매가의 32%</i></div><div><span>유통 마진</span><b>2.5만 원</b><i>판매가의 10%</i></div><div class="hi"><span>공헌이익</span><b>17만 원</b><i>판매가의 68%</i></div></div>
      </div>
      <div class="rt">
        <div class="ncard ch">
          <p class="h">1대가 팔릴 때 — 가치 사슬별 몫</p>
          <div class="rw"><span>생산 파트너 · 제조</span><b>3.5만</b></div>
          <div class="rw"><span>유통사 · 수수료 · 물류</span><b>2.5만</b></div>
          <div class="rw"><span>운영 · 인증 · A/S 충당</span><b>2.0만</b></div>
          <div class="rw me"><span>INFUTECH 공헌이익</span><b>17만 · 68%</b></div>
        </div>
        <div class="card be">
          <p class="h">원가 회수 뒤에는</p>
          <p class="t">병상마다 <b>월 관리 구독</b>이 반복 매출로 누적</p>
          <p class="s">관제 SaaS · A/S · 교체 포함 · 기관 규모별 차등 요금</p>
        </div>
      </div>
    </div>
    <p class="src">출처: INFUTECH 사업계획서(2026) 원가 산출 — MOQ 10,000ea 기준 BOM 설계 · 판매가 25만 원 · 공헌이익률 68% · 유통 수수료는 유통 비용 항목에 포함</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>원가를 자세히 보겠습니다. 만 대 생산 기준으로 하드웨어와 조립, 검수, 포장까지 제조 원가가 3만 5천 원, 인증비 배분과 클라우드, A/S 충당금이 2만 원, 물류와 유통 수수료가 2만 5천 원입니다.</p><p>모두 더해 대당 8만 원이고, 판매가 25만 원 중 17만 원, 68퍼센트가 남습니다. 유통사는 수수료로 판로를 열고, 저희는 원가 회수 뒤 병상마다 구독 매출을 쌓습니다.</p></div>
</section>'''

ORDER = [('s-cover', 0), ('s-nurse', 1), ('s-gap', 1), ('s-need', 1), ('s-limits', 2), ('s-interview', 2),
         ('s-product', 3), ('s-demo', 4), ('s-pcb', 5), ('s-algo', 5), ('s-patent', 6), ('s-paper', 6), ('s-proof', 6),
         ('s-market', 7), ('s-bmcost', 7), ('s-price', 7), ('s-cost', 7), ('s-deal', 8), ('s-road', 9), ('s-impact', 10), ('s-team', 11), ('s-end', 12),
         ('s-a1', 13), ('s-a2', 13), ('s-a3', 13), ('s-a4', 13), ('s-a5', 13), ('s-ai', 13), ('s-test', 13), ('s-safety', 13), ('s-survey', 13), ('s-bm', 13)]
TIMES = {'s-cover': 12, 's-nurse': 26, 's-gap': 42, 's-need': 8, 's-limits': 34, 's-interview': 24, 's-product': 18, 's-demo': 22,
         's-pcb': 26, 's-algo': 44, 's-patent': 30, 's-paper': 24, 's-proof': 34, 's-market': 30, 's-bmcost': 36, 's-price': 32,
         's-cost': 36, 's-deal': 30, 's-road': 24, 's-impact': 22, 's-team': 34, 's-end': 12}

STARTUP_CSS += '''
/* ---------- patent document · papers · achievements · cost ---------- */
.pd7 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1.55fr 1fr; gap: 30px; }
.pd7 .docs { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.pd7 .docs figure { display: flex; flex-direction: column; background: var(--bg2); border-radius: 18px; padding: 14px 14px 0; border: 1.5px solid var(--line); }
.pd7 .docs img { flex: 1; min-height: 0; width: 100%; object-fit: contain; object-position: top; background: #FFFFFF; box-shadow: 0 10px 26px rgba(14, 30, 80, .14); }
.pd7 .docs figcaption { padding: 12px 4px; text-align: center; font-size: 20px; font-weight: 750; color: var(--nv); }
.pd7 .pr { padding: 30px 34px; display: flex; flex-direction: column; }
.pd7 .pr .tg { align-self: flex-start; padding: 6px 16px; border-radius: 10px; font-size: 20px; font-weight: 800; background: rgba(255, 255, 255, .14); color: #FFFFFF; }
.pd7 .pr h3 { margin-top: 14px; font-size: 30px; font-weight: 800; line-height: 1.3; color: #FFFFFF; letter-spacing: -.03em; }
.pd7 .pr dl { margin-top: 14px; display: grid; grid-template-columns: auto 1fr; gap: 8px 18px; font-size: 21px; }
.pd7 .pr dt { color: #AFC0E6; font-weight: 700; } .pd7 .pr dd { margin: 0; color: #FFFFFF; font-weight: 700; }
.pd7 .pr .kv4 { margin-top: auto; padding-top: 16px; display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.pd7 .pr .kv4 div { padding: 10px 18px; border-radius: 16px; background: rgba(255, 255, 255, .08); border: 1px solid rgba(255, 255, 255, .16); }
.pd7 .pr .kv4 b { display: block; font-size: 46px; font-weight: 800; color: var(--cy); line-height: 1.05; letter-spacing: -.03em; }
.pd7 .pr .kv4 b small { font-size: .45em; color: #FFFFFF; margin-left: 3px; }
.pd7 .pr .kv4 span { font-size: 20px; font-weight: 650; color: #DCE4F7; }
.pd7 .pr .ft { margin-top: 14px; font-size: 17px; color: #AFC0E6; }
.pp8 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1fr 1fr; gap: 34px; }
.pp8 .pages { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.pp8 .pages figure { display: flex; flex-direction: column; background: var(--bg2); border-radius: 18px; padding: 14px 14px 0; border: 1.5px solid var(--line); }
.pp8 .pages img { flex: 1; min-height: 0; width: 100%; object-fit: contain; object-position: top; background: #FFFFFF; box-shadow: 0 10px 26px rgba(14, 30, 80, .14); }
.pp8 .pages figcaption { padding: 12px 4px; text-align: center; font-size: 20px; font-weight: 750; color: var(--nv); }
.pp8 .aws { display: grid; grid-template-rows: 1fr 1fr; gap: 24px; }
.pp8 .aw { display: grid; grid-template-columns: 250px 1fr; gap: 26px; align-items: center; padding: 22px 26px; border-radius: 22px; background: #FFFFFF; border: 1.5px solid var(--line); box-shadow: 0 14px 36px rgba(14, 30, 80, .07); }
.pp8 .aw img { width: 250px; height: 100%; max-height: 290px; object-fit: contain; box-shadow: 0 10px 24px rgba(14, 30, 80, .14); }
.pp8 .aw .k { font-size: 19px; font-weight: 800; color: var(--cyd); }
.pp8 .aw h4 { margin: 6px 0 8px; font-size: 36px; font-weight: 800; color: var(--nv); letter-spacing: -.02em; }
.pp8 .aw p { font-size: 21px; font-weight: 600; color: var(--ink); line-height: 1.4; }
.pp8 .aw .pt { margin-top: 12px; padding: 10px 14px; border-radius: 12px; background: var(--bg2); font-size: 19px; color: var(--ink2); font-weight: 600; }
.pf9 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1.35fr 1fr .78fr; gap: 26px; }
.pf9 > div { padding: 24px 26px; display: flex; flex-direction: column; min-height: 0; }
.pf9 .tg { align-self: flex-start; padding: 6px 14px; border-radius: 10px; font-size: 19px; font-weight: 800; background: #EEF2FB; color: var(--nv); }
.pf9 h3 { margin-top: 16px; font-size: 32px; font-weight: 800; color: var(--ink); letter-spacing: -.03em; }
.pf9 p { margin-top: 6px; font-size: 20px; font-weight: 600; color: var(--ink2); line-height: 1.45; }
.pf9 .c1 .im2 { margin-top: 16px; flex: 1; min-height: 0; display: grid; grid-template-rows: minmax(0, 1fr) minmax(0, 1fr); gap: 12px; }
.pf9 .c1 .im2 img { min-height: 0; width: 100%; height: 100%; object-fit: cover; border-radius: 14px; }
.pf9 .c2 .lg { margin-top: 18px; display: flex; gap: 14px; align-items: center; justify-content: center; padding: 18px; border-radius: 16px; background: var(--bg2); }
.pf9 .c2 .lg { flex-direction: column; gap: 10px; } .pf9 .c2 .lg img { height: 54px; width: auto; max-width: 100%; object-fit: contain; }
.pf9 .c2 .tv { margin-top: 18px; flex: 1; min-height: 0; position: relative; border-radius: 14px; overflow: hidden; }
.pf9 .c2 .tv img { width: 100%; height: 100%; object-fit: cover; object-position: 35% 30%; }
.pf9 .c2 .tv span { position: absolute; left: 12px; top: 12px; padding: 6px 14px; border-radius: 99px; background: var(--nv); color: #FFFFFF; font-size: 17px; font-weight: 700; }
.pf9 .c3 .tg { background: rgba(255, 255, 255, .14); color: #FFFFFF; }
.pf9 .c3 .vd { margin-top: 16px; flex: 1; min-height: 0; border-radius: 14px; overflow: hidden; background: #000000; }
.pf9 .c3 video { width: 100%; height: 100%; object-fit: cover; display: block; }
.pf9 .c3 p { color: #DCE4F7; margin-top: 14px; }
.ct9 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: grid; grid-template-columns: 1.55fr 1fr; gap: 28px; }
.ct9 .h { font-size: 24px; font-weight: 800; color: var(--nv); }
.ct9 .wf { padding: 26px 30px; display: flex; flex-direction: column; }
.ct9 .stk { margin-top: 16px; display: flex; height: 92px; border-radius: 14px; overflow: hidden; }
.ct9 .stk span { display: flex; flex-direction: column; justify-content: center; padding: 0 12px; font-size: 16px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
.ct9 .stk span b { font-size: 24px; }
.ct9 .stk .a { background: #4A5E91; } .ct9 .stk .b { background: #7C8DB5; } .ct9 .stk .c { background: #0891B2; } .ct9 .stk .p { background: var(--nv); }
.ct9 .stk .p b { font-size: 32px; color: var(--cy); }
.ct9 .tbl { margin-top: 20px; flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px; }
.ct9 .tbl .g { padding: 18px 20px; border-radius: 16px; background: var(--bg2); display: flex; flex-direction: column; gap: 24px; }
.ct9 .tbl .gh { display: flex; justify-content: space-between; align-items: baseline; padding-bottom: 10px; border-bottom: 2px solid var(--line); }
.ct9 .tbl .gh b { font-size: 24px; color: var(--ink); } .ct9 .tbl .gh em { font-style: normal; font-size: 28px; font-weight: 800; color: var(--nv); }
.ct9 .tbl .g.a .gh { border-color: #4A5E91; } .ct9 .tbl .g.b .gh { border-color: #7C8DB5; } .ct9 .tbl .g.c .gh { border-color: #0891B2; }
.ct9 .tbl p:not(.gh) { display: flex; justify-content: space-between; gap: 10px; font-size: 21px; font-weight: 600; color: var(--ink2); line-height: 1.35; }
.ct9 .tbl p:not(.gh) em { font-style: normal; font-weight: 800; color: var(--ink); white-space: nowrap; }
.ct9 .rt { display: grid; grid-template-rows: 1.4fr 1fr; gap: 22px; }
.ct9 .ch { padding: 26px 30px; display: flex; flex-direction: column; justify-content: space-between; }
.ct9 .ch .h { color: var(--cy); }
.ct9 .ch .rw { display: flex; justify-content: space-between; align-items: baseline; padding: 12px 0; border-bottom: 1px solid rgba(255, 255, 255, .16); }
.ct9 .ch .rw span { font-size: 21px; font-weight: 650; color: #DCE4F7; } .ct9 .ch .rw b { font-size: 28px; color: #FFFFFF; }
.ct9 .ch .rw.me { border-bottom: 0; } .ct9 .ch .rw.me span { color: #FFFFFF; font-weight: 800; } .ct9 .ch .rw.me b { color: var(--cy); font-size: 40px; }
.ct9 .be { padding: 26px 30px; display: flex; flex-direction: column; justify-content: center; }
.ct9 .be .t { margin-top: 12px; font-size: 28px; font-weight: 700; color: var(--ink); line-height: 1.35; } .ct9 .be .t b { color: var(--nv2); }
.ct9 .be .s { margin-top: 10px; font-size: 19px; color: var(--mute); font-weight: 600; }

.ct9 .kp { margin-top: 18px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.ct9 .kp div { padding: 14px 20px; border-radius: 16px; border: 1.5px solid var(--line); display: grid; grid-template-columns: 1fr auto; align-items: baseline; }
.ct9 .kp span { font-size: 20px; font-weight: 700; color: var(--ink2); } .ct9 .kp b { font-size: 32px; font-weight: 800; color: var(--ink); text-align: right; }
.ct9 .kp i { grid-column: 1 / -1; font-style: normal; font-size: 18px; color: var(--mute); font-weight: 600; }
.ct9 .kp .hi { background: var(--nv); border-color: var(--nv); } .ct9 .kp .hi span, .ct9 .kp .hi i { color: #C9D4EE; } .ct9 .kp .hi b { color: var(--cy); }
.pd7 .pr .cl { margin-top: 18px; list-style: none; display: flex; flex-direction: column; gap: 10px; }
.pd7 .pr .cl li { padding: 10px 16px; border-radius: 12px; background: rgba(255, 255, 255, .06); font-size: 20px; font-weight: 600; color: #DCE4F7; }
.pd7 .pr .cl b { display: inline-block; min-width: 128px; color: var(--cy); font-weight: 800; }
'''

# the earlier academic summary slide moves to the appendix
s = secs['s-academic']
if 'class="slide ax' not in s: s = s.replace('<section class="slide"', '<section class="slide ax"', 1)
s = re.sub(r'<p class="crumb">.*?</p>', '<p class="crumb"><b>부록 A11</b>학술 발표 요약</p>', s, count=1, flags=re.S)
s = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda m: f'<p class="pg"{m.group(1)}>A11</p>', s, count=1)
secs['s-academic'] = s
ORDER.append(('s-academic', 13))
