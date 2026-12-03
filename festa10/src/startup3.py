# Stage 4 (exec'd after startup2.py): reorganized running order.
# - papers + patent on one slide (patent small, bottom right), pictures shown at their own proportions
# - team slide back to the original layout: lead card + 개발팀 / 임상팀, no team award history
# - safety statistics into the problem section, algorithm (A4) and anomaly detection (A5) into the main body
# - PCB pictures no longer clipped
# - new appendix: why nurses should use it (before / after, working time, cost of an incident)

def to_main(sid, sec_name, sub, keep_ax=False):
    s = secs[sid]
    if not keep_ax:
        s = s.replace('class="slide ax"', 'class="slide"', 1)
    s = re.sub(r'<p class="crumb">.*?</p>', f'<p class="crumb"><b>{sec_name}</b>{sub}</p>', s, count=1, flags=re.S)
    secs[sid] = s

def set_note(sid, *paras):
    body = ''.join(f'<p>{p}</p>' for p in paras)
    s = secs[sid]
    if '<div class="note" hidden>' in s:
        s = re.sub(r'<div class="note" hidden>.*?</div>', f'<div class="note" hidden>{body}</div>', s, count=1, flags=re.S)
    else:
        s = s.replace('</section>', f'  <div class="note" hidden>{body}</div>\n</section>', 1)
    secs[sid] = s

to_main('s-safety', '문제 배경', '과중한 업무가 만드는 안전사고와 소통 공백')
to_main('s-a4', '기술 소개', '핵심 알고리즘 · 4×4 상태 패턴 + 경량 CNN', keep_ax=True)
to_main('s-a5', '기술 소개', '수액 이상 탐지 · 이상 유형 구분 · 스테이션 알림', keep_ax=True)
set_note('s-safety', '과중한 업무는 사고로 이어집니다. 국내 환자안전사고는 한 해 2만 2천 건이 넘고, 그중 약물 사고가 1만 1천 건으로 가장 많습니다.', '사고 원인의 67퍼센트는 관리 감독 미흡이었습니다. 결국 이 공백을 메우는 방법은 간호사의 병실 순회뿐입니다.')
set_note('s-a4', '핵심 알고리즘입니다. 로드셀 무게를 1초마다 읽어 칼만 필터로 흔들림을 걸러내고, 무게 변화를 정상, 느림, 빠름 세 상태로 바꿉니다.', '최근 16초를 4×4 그림으로 만들면, 파라미터 약 660개짜리 경량 CNN이 그림 모양만 보고 정상, 급속, 폐색을 구분합니다. 메모리 약 10킬로바이트라 ESP32 칩 안에서 바로 판정합니다.')
set_note('s-a5', '그래서 “느리다, 빠르다”가 아니라 무슨 이상인지를 구분합니다. 투여 중단, 급속 감소, 역류와 외력, 잔량 부족, 폴대 전도와 충격, 기기 오프라인까지 여섯 가지입니다.', '이상이 생기면 어느 병실 몇 번 병상인지 간호사 스테이션과 보호자 앱에 바로 뜹니다. 시제품 실험에서 평균 2.3초 만에 감지했고, 오경보는 2.9퍼센트였습니다.')

# ---------- PCB: pictures fit inside their frames instead of being clipped ----------
STARTUP_CSS += '''
.pc6 figure > div { position: relative; }
.pc6 figure img { position: absolute; inset: 10px; width: calc(100% - 20px); height: calc(100% - 20px); object-fit: contain; }
#s-a4.ax .crumb b, #s-a5.ax .crumb b { background: #EEF2FB; color: var(--nv); }
'''

# ---------- papers + patent ----------
secs['s-paper'] = '''<section class="slide" id="s-paper" data-sec="6" data-title="논문 · 특허 — 알고리즘을 먼저 검증받았습니다">
  <div class="frame">
    <p class="crumb"><b>특허 · 실증</b>국내외 학술 발표 · 우수논문상 · 특허 출원</p>
    <h2 class="ttl">논문과 특허로 <em>알고리즘을 먼저 검증</em>받았습니다</h2>
    <div class="pp9">
      <div class="pages">
        <figure><img src="media/paper-1.webp" style="width:487px;height:640px" alt="논문 1쪽 — 상태 패턴 분석 기반 수액 이상 감지 알고리즘: 초록, 서론, 연구 내용"><figcaption>논문 1 / 2</figcaption></figure>
        <figure><img src="media/paper-2.webp" style="width:473px;height:640px" alt="논문 2쪽 — 4×4 부호화 패턴과 CNN 분류, 선행 연구 비교, 참고문헌"><figcaption>논문 2 / 2</figcaption></figure>
      </div>
      <div class="rc">
        <div class="aw"><img src="media/award-best.webp" style="width:222px;height:151px" alt="AIT 2026 Best Paper Award 상장"><div><span class="k">국제 · AIT 2026 · 베트남 다낭</span><h4>Best Paper Award</h4><p>Design of a Dual-Track Algorithm for Real-Time IV Monitoring Based on Load Cell</p></div></div>
        <div class="aw"><img src="media/award-kr.webp" style="width:128px;height:181px" alt="우수논문상 상장"><div><span class="k">국내 · 한국혁신산업학회 · 2026.07.06</span><h4>우수논문상</h4><p>CNN 상태 패턴 분석 기반 정맥 수액 이상 감지 알고리즘</p><p class="pt">4×4 패턴 → 경량 CNN · 파라미터 약 660개 · 약 10KB</p></div></div>
        <div class="pat"><div class="th"><img src="media/pat-p51.webp" style="width:96px;height:136px" alt="특허출원서 청구범위 — 청구항 1"><img src="media/pat-p59.webp" style="width:96px;height:136px" alt="특허출원서 도면 — 대표도 도 4"></div><div><span class="k">특허 출원 완료 · 2026.11.24</span><h5>이중 트랙 신호처리 기반 탈부착형 수액 모니터링 장치 및 그 방법</h5><p>원광대학교 산학협력단 · 청구항 10항 · 실험 예측 94.7% · 감지 2.3초</p></div></div>
      </div>
    </div>
    <p class="src">논문: 한우진 · 정익상 · 권용현 · 최이지 · 이완범, 「상태 패턴 분석 기반 수액 이상 감지 알고리즘」 · 특허: 특허출원서(2026.11.24, 출원인 원광대학교 산학협력단) · 실험값은 명세서 실시예(실험실 결과)</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>알고리즘은 학회와 특허로 먼저 검증받았습니다. 이중 트랙 알고리즘은 국제 학회 AIT 2026에서 Best Paper를, 무게 변화를 4×4 그림으로 바꿔 경량 CNN으로 판별하는 논문은 국내 학회에서 우수논문상을 받았습니다.</p><p>이 기술은 원광대학교 산학협력단 명의로 청구항 10개를 담아 특허 출원까지 마쳤습니다.</p></div>
</section>'''

STARTUP_CSS += '''
.pp9 { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 76px; display: flex; gap: 32px; align-items: center; }
.pp9 .pages { display: flex; gap: 18px; }
.pp9 .pages figure { padding: 14px 14px 0; border-radius: 18px; background: var(--bg2); border: 1.5px solid var(--line); }
.pp9 .pages img { display: block; background: #FFFFFF; box-shadow: 0 10px 26px rgba(14, 30, 80, .14); }
.pp9 .pages figcaption { padding: 12px 4px; text-align: center; font-size: 20px; font-weight: 750; color: var(--nv); }
.pp9 .rc { flex: 1; min-width: 0; align-self: stretch; display: flex; flex-direction: column; justify-content: space-between; gap: 16px; }
.pp9 .aw, .pp9 .pat { display: flex; gap: 24px; align-items: center; padding: 20px 24px; border-radius: 22px; background: #FFFFFF; border: 1.5px solid var(--line); box-shadow: 0 14px 36px rgba(14, 30, 80, .07); }
.pp9 .aw > img, .pp9 .pat img { flex: none; display: block; box-shadow: 0 8px 20px rgba(14, 30, 80, .14); }
.pp9 .k { font-size: 18px; font-weight: 800; color: var(--cyd); }
.pp9 h4 { margin: 4px 0 6px; font-size: 32px; font-weight: 800; color: var(--nv); letter-spacing: -.02em; }
.pp9 .aw p { font-size: 19px; font-weight: 600; color: var(--ink); line-height: 1.4; }
.pp9 .aw .pt { margin-top: 10px; padding: 8px 12px; border-radius: 10px; background: var(--bg2); font-size: 17px; color: var(--ink2); }
.pp9 .pat { background: var(--nv); border-color: var(--nv); padding: 16px 22px; }
.pp9 .pat .th { flex: none; display: flex; gap: 8px; }
.pp9 .pat .k { color: var(--cy); }
.pp9 .pat h5 { margin: 4px 0 6px; font-size: 21px; font-weight: 800; color: #FFFFFF; line-height: 1.35; letter-spacing: -.02em; }
.pp9 .pat p { font-size: 16px; font-weight: 600; color: #C9D4EE; line-height: 1.4; }
'''

# ---------- team: original layout (lead + 개발팀 / 임상팀), no team award history ----------
secs['s-team'] = '''<section class="slide" id="s-team" data-sec="11" data-title="TEAM WON SHOT 팀 소개 — 개발팀 · 임상팀">
  <div class="frame">
    <p class="crumb"><b>팀 소개</b>TEAM WON SHOT · 대표자 및 팀원</p>
    <div class="s18l">
      <div class="ph"><img src="media/m-kwon.webp" alt="팀장 권용현"></div>
      <div><p class="k">팀장 · 대표</p><h3>권용현</h3><p class="rl">한양대학교 대학원 인공지능학과</p></div>
      <ul><li><b>2026</b>산업통상부장관상</li><li><b>2025</b>과학기술정보통신부 장관 표창</li><li><b>2024</b>하나 소셜벤처 유니버시티 최우수팀</li><li><b>2026</b>모두의창업 1기 2R · U300 최종 선발</li></ul>
    </div>
    <div class="s18g">
      <div class="grp dev"><p class="gh"><b>개발팀</b><span>AI · 펌웨어 · 3D 설계 · 서버 · SW 검증</span></p><ul>
        <li><div class="ph"><img src="media/m-jeong.webp" alt="정익상"></div><p class="r">AI Engineer</p><b>정익상</b><span>알고리즘 · 펌웨어</span></li>
        <li><div class="ph"><img src="media/m-han-wj.webp" alt="한우진"></div><p class="r">Developer</p><b>한우진</b><span>3D 설계 · F/W</span></li>
        <li><div class="ph"><img src="media/m-choi.webp" alt="최이지"></div><p class="r">Developer</p><b>최이지</b><span>서버 · 데이터베이스</span></li>
        <li><div class="ph"><img src="media/team-han-yerin.webp" alt="한예린"></div><p class="r">Developer</p><b>한예린</b><span>헬스케어 SW · 검증</span></li>
      </ul></div>
      <div class="grp cli"><p class="gh"><b>임상팀</b><span>임상병리 · 간호 협력 · 실증</span></p><ul>
        <li><div class="ph"><img src="media/team-kim-eungang.webp" alt="김은강"></div><p class="r">Clinical</p><b>김은강</b><span>임상병리 · 실증 설계</span></li>
        <li><div class="ph"><img src="media/m-han-b.webp" alt="한별"></div><p class="r">Advisor</p><b>한별</b><span>간호 협력 · 실험 세팅</span></li>
        <li class="co"><div class="ph"><img src="media/team-lab.webp" alt="원광대학교 간호학과 협업"></div><p class="r">협력</p><b>원광대 간호학과</b><span>현장 피드백 · 모의 임상</span></li>
      </ul></div>
    </div>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>팀 WON SHOT입니다. 저는 팀장 권용현으로, 한양대학교 대학원 인공지능학과에서 연구하며 올해 산업통상부장관상, 작년 과학기술정보통신부 장관 표창을 받았습니다.</p><p>개발팀은 정익상이 알고리즘과 펌웨어를, 한우진이 3D 설계를, 최이지가 서버를, 한예린이 헬스케어 소프트웨어 검증을 맡고, 임상팀은 김은강이 임상병리 관점의 실증 설계를, 한별 어드바이저와 원광대 간호학과가 현장 실증을 함께합니다.</p></div>
</section>'''

STARTUP_CSS += '''
#s-team .s18l ul { gap: 10px; }
#s-team .s18l li { padding: 12px 22px; font-size: 22px; }
#s-team .s18l li b { margin-right: 12px; color: var(--cyd); }
#s-team .s18l .rl { font-size: 24px; letter-spacing: 0; }
#s-team .s18g { grid-template-columns: 4fr 3fr; }
#s-team .s18g .ph { width: 168px; height: 168px; }
#s-team .s18g li b { font-size: 32px; }
#s-team .s18g li.co b { font-size: 26px; }
'''

# ---------- new appendix: why nurses should use it ----------
secs['s-why'] = '''<section class="slide ax" id="s-why" data-sec="13" data-title="부록 — 간호사가 써야 하는 이유: 사용 전 · 사용 후">
  <div class="frame">
    <p class="crumb"><b>부록 A1</b>간호사가 써야 하는 이유 · 사용 전 vs 사용 후</p>
    <h2 class="ttl">간호사에게는 <em>시간</em>을, 병원에는 <em>사고 비용 절감</em>을</h2>
    <div class="nwy">
      <div class="card cmp">
        <div class="hd"><span></span><b class="bf">사용 전</b><b class="af">사용 후 · INFU RETRO</b></div>
        <div class="rw"><span>수액 확인</span><p class="bf">순회 때마다 병상을 돌며 눈으로 확인</p><p class="af">스테이션 · 앱에서 전 병상 잔량 · 종료 시각 확인</p></div>
        <div class="rw"><span>이상 발견</span><p class="bf">다음 순회까지 <b>10~30분</b> 공백</p><p class="af">평균 <b>2.3초</b> 안에 병상 위치까지 알림</p></div>
        <div class="rw"><span>교체 시점</span><p class="bf">병실에 가 봐야 남은 양을 앎</p><p class="af">종료 예상 시각을 미리 알려 동선 계획</p></div>
        <div class="rw"><span>야간 · 보호자 부재</span><p class="bf">노약자 · 어린이는 스스로 알리지 못함</p><p class="af">24시간 자동 감시 · 이상 유형까지 구분</p></div>
        <div class="rw"><span>기록</span><p class="bf">투여 상황을 손으로 기록</p><p class="af">투여 데이터 자동 저장 · 인수인계에 활용</p></div>
      </div>
      <div class="rt">
        <div class="card tm">
          <p class="h">근무 1회(8시간) 수액 확인 시간 <i>가정 기반 예시</i></p>
          <div class="br"><span>사용 전</span><div><i style="width:100%"></i></div><b>약 107분</b></div>
          <div class="br af"><span>사용 후</span><div><i style="width:12%"></i></div><b>약 13분</b></div>
          <p class="as">가정: 수액 병상 20개 × 30분 주기(근무당 16회) × 1회 20초 → 사용 후에는 교체 예정 때만 방문(병상당 근무당 2회, 이상 알림 방문은 별도)</p>
        </div>
        <div class="ncard ls">
          <p class="h">사고 한 건이 남기는 손해</p>
          <div class="st"><div><b>2.8<small>배</small></b><span>사고 환자 재원일수<br>(낙상 3.0배)</span></div><div><b>891<small>만 원</small></b><span>의료분쟁 조정 성립<br>1건당 평균 배상액</span></div><div><b>1.5<small>억 원</small></b><span>2022년 평균<br>조정 신청금액</span></div></div>
          <div class="yr"><b>22,118건</b><span>2024년 국내 환자안전사고 보고 · 그중 약물 11,257건 · 낙상 7,211건</span></div>
          <p class="eq">배상 1건 평균 891만 원 ≈ <b>INFU RETRO 약 35병상</b> 도입비</p>
        </div>
      </div>
    </div>
    <p class="src">출처: 재원일수 – 김경찬 · 이혜원, 「환자안전사고 경험이 재원일수에 미치는 영향」, 보건사회연구 43(2)(2016~2020 퇴원손상심층조사, 보정 RR 2.82 · 낙상 3.02) · 배상액 – 한국의료분쟁조정중재원 실적(2012~2016.3, 데일리팜 2016.05.10) · 신청금액 – 2022 의료분쟁 조정중재 통계연보(메디게이트뉴스 2023.09.08) · 사고 건수 – 중앙환자안전센터 「2024 환자안전 연례보고서」 · 순회 주기 – 현장 간호사 인터뷰 · 근무시간은 가정 기반 예시로 실증에서 측정 예정</p>
    <p class="pg">A1</p>
  </div>
  <div class="note" hidden><p>간호사가 왜 써야 하는지 정리했습니다. 지금은 순회 때마다 병상을 돌며 눈으로 확인하고, 순회 사이 10분에서 30분은 공백입니다. INFU RETRO를 쓰면 스테이션에서 전 병상을 보고, 이상은 2.3초 안에 알림으로 받습니다.</p><p>수액 병상 20개를 30분마다 확인한다고 가정하면 한 근무에 약 107분이 확인에 들지만, 교체와 알림 때만 가면 약 13분이면 됩니다. 사고가 나면 재원일수가 약 2.8배 늘고, 의료분쟁 배상은 1건 평균 891만 원으로 모듈 약 35병상 값입니다.</p></div>
</section>'''

STARTUP_CSS += '''
.nwy { position: absolute; left: 96px; right: 96px; top: 222px; bottom: 96px; display: grid; grid-template-columns: 1.25fr 1fr; gap: 28px; }
.nwy .cmp { padding: 22px 26px; display: flex; flex-direction: column; justify-content: space-between; }
.nwy .cmp .hd, .nwy .cmp .rw { display: grid; grid-template-columns: 150px 1fr 1fr; gap: 14px; align-items: stretch; }
.nwy .cmp .hd b { padding: 10px 16px; border-radius: 12px; font-size: 22px; font-weight: 800; text-align: center; }
.nwy .cmp .hd .bf { background: #EEF1F6; color: var(--ink2); } .nwy .cmp .hd .af { background: var(--nv); color: #FFFFFF; }
.nwy .cmp .rw > span { display: flex; align-items: center; font-size: 22px; font-weight: 800; color: var(--ink); }
.nwy .cmp .rw p { display: flex; align-items: center; min-height: 92px; padding: 14px 18px; border-radius: 12px; font-size: 21px; font-weight: 600; line-height: 1.38; }
.nwy .cmp .rw .bf { background: #F6F7FA; color: var(--mute); } .nwy .cmp .rw .af { background: #EAF6FA; color: var(--ink); }
.nwy .cmp .rw .bf b { color: var(--rd); margin: 0 4px; } .nwy .cmp .rw .af b { color: var(--nv2); margin: 0 4px; }
.nwy .rt { display: grid; grid-template-rows: auto 1fr; gap: 22px; }
.nwy .h { font-size: 23px; font-weight: 800; color: var(--nv); } .nwy .h i { margin-left: 8px; padding: 3px 10px; border-radius: 8px; background: #FFF4E5; color: #B45309; font-style: normal; font-size: 16px; }
.nwy .tm { padding: 22px 26px; }
.nwy .tm .br { margin-top: 14px; display: grid; grid-template-columns: 80px 1fr 120px; align-items: center; gap: 12px; }
.nwy .tm .br span { font-size: 19px; font-weight: 700; color: var(--ink2); }
.nwy .tm .br div { height: 30px; border-radius: 8px; background: #EEF1F6; overflow: hidden; }
.nwy .tm .br div i { display: block; height: 100%; background: #9AA6BF; border-radius: 8px; }
.nwy .tm .br.af div i { background: var(--cy); }
.nwy .tm .br b { font-size: 26px; font-weight: 800; color: var(--ink); text-align: right; } .nwy .tm .br.af b { color: var(--nv2); }
.nwy .tm .as { margin-top: 14px; font-size: 16px; color: var(--mute); font-weight: 600; line-height: 1.45; }
.nwy .ls { padding: 22px 26px; display: flex; flex-direction: column; justify-content: space-between; }
.nwy .ls .h { color: var(--cy); }
.nwy .ls .st { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
.nwy .ls .st div { padding: 14px 14px; border-radius: 14px; background: rgba(255, 255, 255, .08); border: 1px solid rgba(255, 255, 255, .16); }
.nwy .ls .st b { display: block; font-size: 42px; font-weight: 800; color: #FFFFFF; letter-spacing: -.03em; line-height: 1.1; }
.nwy .ls .st b small { font-size: .42em; color: #C9D4EE; margin-left: 3px; }
.nwy .ls .st span { display: block; margin-top: 6px; font-size: 16px; font-weight: 600; color: #C9D4EE; line-height: 1.4; }
.nwy .ls .yr { padding: 14px 18px; border-radius: 14px; background: rgba(255, 255, 255, .08); border: 1px solid rgba(255, 255, 255, .16); display: flex; align-items: baseline; gap: 16px; }
.nwy .ls .yr b { font-size: 36px; font-weight: 800; color: var(--cy); white-space: nowrap; } .nwy .ls .yr span { font-size: 17px; font-weight: 600; color: #C9D4EE; line-height: 1.4; }
.nwy .ls .eq { padding: 14px 18px; border-radius: 14px; background: #FFFFFF; color: var(--ink); font-size: 21px; font-weight: 700; }
.nwy .ls .eq b { color: var(--nv2); }
'''

# ---------- appendix relabel: A1 why · A2 적용 범위 · A3 팀 역할 · A4 구독 요금 ----------
for sid, k, t in [('s-a2', 'A2', '적용 범위'), ('s-a3', 'A3', '팀원 역할 · 협력 관계도'), ('s-bm', 'A4', '구독 요금 구조')]:
    s = secs[sid]
    s = re.sub(r'<p class="crumb">.*?</p>', f'<p class="crumb"><b>부록 {k}</b>{t}</p>', s, count=1, flags=re.S)
    s = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda m: f'<p class="pg"{m.group(1)}>{k}</p>', s, count=1)
    secs[sid] = s

ORDER = [('s-cover', 0), ('s-nurse', 1), ('s-safety', 1), ('s-gap', 1), ('s-limits', 2), ('s-interview', 2),
         ('s-product', 3), ('s-demo', 4), ('s-pcb', 5), ('s-a4', 5), ('s-a5', 5), ('s-paper', 6), ('s-proof', 6),
         ('s-market', 7), ('s-bmcost', 7), ('s-price', 7), ('s-cost', 7), ('s-deal', 8), ('s-road', 9), ('s-impact', 10), ('s-team', 11), ('s-end', 12),
         ('s-why', 13), ('s-a2', 13), ('s-a3', 13), ('s-bm', 13)]
TIMES = {'s-cover': 12, 's-nurse': 24, 's-safety': 24, 's-gap': 40, 's-limits': 30, 's-interview': 22, 's-product': 18, 's-demo': 22,
         's-pcb': 24, 's-a4': 38, 's-a5': 34, 's-paper': 38, 's-proof': 32, 's-market': 28, 's-bmcost': 36, 's-price': 30,
         's-cost': 32, 's-deal': 28, 's-road': 22, 's-impact': 20, 's-team': 34, 's-end': 12}

secs['s-a4'] = secs['s-a4'].replace('특허(A1)는 이중 트랙 신호처리 대상', '특허는 이중 트랙 신호처리 대상(2026.11 출원)')

# ---------- round 3: cover badges removed · cost slide to the appendix · even spacing on the paper slide ----------
secs['s-cover'] = re.sub(r'\s*<ul class="cvb">.*?</ul>', '', secs['s-cover'], count=1, flags=re.S)

s = secs['s-cost']
s = re.sub(r'<p class="crumb">.*?</p>', '<p class="crumb"><b>부록 A5</b>단위 경제성 · 제작비 · 유통 마진</p>', s, count=1, flags=re.S)
s = re.sub(r'<p class="pg"([^>]*)>[^<]*</p>', lambda m: f'<p class="pg"{m.group(1)}>A5</p>', s, count=1)
secs['s-cost'] = s
ORDER = [o for o in ORDER if o[0] != 's-cost'] + [('s-cost', 13)]
del TIMES['s-cost']
TIMES.update({'s-price': 36, 's-bmcost': 40, 's-market': 32, 's-proof': 36, 's-deal': 32, 's-team': 38, 's-impact': 24, 's-road': 24})

STARTUP_CSS += '''
.pp9 .rc { align-self: center; height: 698px; justify-content: flex-start; gap: 22px; }
.pp9 .rc > div { flex: 1; min-height: 0; }
'''
STARTUP_CSS += '#s-cost .crumb b { background: var(--nv); color: #FFFFFF; }\n'

# ---------- demo: re-cut with the clinical risks each alert guards against ----------
secs['s-demo'] = '''<section class="slide" id="s-demo" data-sec="4" data-title="실제 시연 — 결합 · 투여 · 위험별 알림">
  <div class="frame">
    <p class="crumb"><b>제품 시연</b>결합 → 수액 투여 → 위험 상황별 앱 · 대시보드 알림</p>
    <h2 class="ttl">실제 시연 — <em>공기색전 · 역류 · 막힘 · 급속 주입</em>, 먼저 알립니다</h2>
    <div class="s9"><video src="media/demo-risk.mp4" poster="media/demo-risk-poster.jpg" muted loop autoplay playsinline preload="auto" aria-label="INFU RETRO 시연 영상 — 결합 후 유속 빠름(급속 주입), 유속 느림(줄 꺾임·막힘, 혈액 역류), 유속 정지(공기색전) 상황에서 앱과 대시보드 알림"></video></div>
    <p class="src">※ 실제 환자 대신 수액 조절기로 유속 이상을 재현 · 위험 항목은 각 알림이 미리 막아 주는 임상 상황 · 영상 32초(반복 재생)</p>
    <p class="pg">0</p>
  </div>
  <div class="note" hidden><p>실제 시연입니다. 쓰던 폴대에 끼우고 수액을 걸면 무게를 1초마다 잽니다.</p><p>조절기가 풀려 빨라지면 급속 주입 위험을 ‘유속 과다’로, 줄이 꺾이거나 막혀 느려지면 혈액 역류로 이어지기 전에 ‘유속 느림’으로, 수액이 떨어져 멈추면 공기가 들어가기 전에 ‘유속 정지’로, 스테이션과 휴대폰에 바로 알립니다.</p></div>
</section>'''
TIMES.update({'s-demo': 32, 's-a4': 34, 's-a5': 30, 's-market': 30})
STARTUP_CSS += '#s-demo .s9 { left: calc(50% - 695px); right: auto; width: 1390px; height: 782px; bottom: auto; }\n'
# demo cut without intro / closing cards (23 s)
secs['s-demo'] = secs['s-demo'].replace('영상 32초(반복 재생)', '영상 23초(반복 재생)')
TIMES.update({'s-demo': 26, 's-a4': 36, 's-a5': 32, 's-market': 32})
