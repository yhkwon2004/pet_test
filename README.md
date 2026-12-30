# INFU RETRO · INFUTECH 발표 자료 모음

INFUTECH(INFU RETRO — 쓰던 링거폴대에 끼우는 수액 이상 감지 모듈)의 **대회별 발표 자료를 한 저장소에서** 관리합니다.
이전 버전도 모두 이 저장소 링크 하나로 볼 수 있습니다. 폴더마다 `index.html`(브라우저로 여는 웹 발표, ←/→ 이동)과 `export/`(PowerPoint 등)가 있습니다.

## 대회별 자료

| 대회 · 용도 | 폴더 | 분량 | 내려받기 |
|---|---|---|---|
| **AI-AX 전문가 과정 해커톤 및 성과공유회** · 4팀 INFUTECH | [`hackathon/`](https://github.com/yhkwon2004/pet_test/tree/main/hackathon) | 4분 · 본편 17장 + 부록 A1–A15 | [이미지형 PPTX](<hackathon/export/4팀_INFUTECH_해커톤발표_이미지형.pptx>) |
| **2026 호남 · 제주권 대학생 창업경진대회** · 7분 발표 | [`festa7/`](https://github.com/yhkwon2004/pet_test/tree/main/festa7) | 7분 · 본편 18장 + 부록 | [이미지형](<festa7/export/WONSHOT_7분발표_이미지형.pptx>) · [편집형](<festa7/export/WONSHOT_7분발표_편집형.pptx>) · [대본](<festa7/export/WONSHOT_7분발표_대본.md>) |
| 10분 발표판 (TEAM WON SHOT) | [`festa10/`](https://github.com/yhkwon2004/pet_test/tree/main/festa10) | 10분 · 본편 26장 + 부록 | [이미지형](<festa10/export/WONSHOT_10분발표_이미지형.pptx>) · [편집형](<festa10/export/WONSHOT_10분발표_편집형.pptx>) · [대본](<festa10/export/WONSHOT_10분발표_대본.md>) · [4분 피칭 대본](<festa10/export/WONSHOT_4분피칭_대본.md>) · 시연 · 알고리즘 영상 |
| 2026 공학페스티벌 (E² FESTA) | [`festa/`](https://github.com/yhkwon2004/pet_test/tree/main/festa) | — | [이미지형](<festa/export/INFUTECH_공학페스티벌.pptx>) · [편집형](<festa/export/INFUTECH_공학페스티벌_편집형.pptx>) |
| 2026 캡스톤 디자인 | [`capstone/`](https://github.com/yhkwon2004/pet_test/tree/main/capstone) | — | [이미지형](<capstone/export/INFUTECH_2026캡스톤디자인.pptx>) · [편집형](<capstone/export/INFUTECH_2026캡스톤디자인_편집형.pptx>) |
| IR 덱 · 반려동물(동물병원) 버전 (WON SHOT) | 저장소 루트 [`index.html`](index.html) | 10분 · 본편 23장 + 부록 | [이미지형](<export/INFU-RETRO_IR_WON-SHOT.pptx>) · [편집형](<export/INFU-RETRO_IR_WON-SHOT_editable.pptx>) · 자세한 구성은 아래 |
| 제품 소개 영상 | [`promo/`](https://github.com/yhkwon2004/pet_test/tree/main/promo) | — | `promo/export/` |
| 2026 NEXT WAVE-UP 피치덱 | 별도 저장소 [`ppt_infu_wave_up`](https://github.com/yhkwon2004/ppt_infu_wave_up) | — | 웹: https://ppt-infu-wave-up.vercel.app |

- `festa10` · `festa7` · `hackathon`은 같은 원본(`festa10/src/build.py`)에서 만듭니다: `python3 build.py`(10분) · `DECK=7 python3 build.py`(7분) · `DECK=H python3 build.py`(해커톤). 사진 · 영상은 `festa10/media/`를 함께 씁니다.
- PPTX 다시 만들기: `node scripts/build-pptx-image.cjs <폴더> <out.pptx>`(이미지형) · `node scripts/build-pptx-editable.cjs <폴더> <out.pptx>`(편집형). 필요 패키지: `npm i playwright pptxgenjs sharp jszip`.
- 공개 저장소라 팀원 개인 연락처 · 학번이 든 신청서는 올리지 않았고, 해커톤판의 김경원 사진은 실루엣으로 바꿔 두었습니다(발표용 원본은 따로 보관).

---

## 루트 IR 덱 — INFU RETRO IR · 레퍼런스 스타일 (WON SHOT)

반려동물 수액 이상감지 모듈 **INFU RETRO**의 IR 웹 덱입니다. `index.html` 한 파일로 열리고, 대본 기준 10분입니다.

- 디자인: 인디고 → 화이트 그라데이션 · 흰 카드 · 핵심 숫자 원형 강조 · 장당 핵심 메시지 하나
- 근거: 각 장 하단 출처 · 계약서 · 기사 캡처 · 시험 사진 · 논문 원문 이미지
- 발표 노트: 각 장 `<div class="note">` (화면의 노트 버튼)

### 구성 (본편 23장 + 부록 A1–A12)

| # | 장 | 핵심 |
|---|---|---|
| 1 | 표지 | 반려동물 약물투약 사고를 방지하기 위한 이상감지 솔루션 · 학생창업유망팀 300+ · 모두의창업 1기 · 우수논문 2편 |
| 2 | 후킹 | 전국 동물병원 5,312곳 — 카테터 몇 개 중 하나꼴로 사고? |
| 3 | 사업 추진 배경 | 정답 4개 중 1개(26.7%) · 순회와 순회 사이 · 야간 알림 없음 · 수의사 1명 병원 71.8% |
| 4 | 법령 · 수요 | 처치 기록 법정 의무 · 분쟁 시 사본 발급 입법 중 · 기록 있을 때 분쟁 해결률 30% vs 19.5% |
| 5 | 기존 장비의 한계 | 펌프(기록 없음 · EMR 연동 비용) · 스마트 폴대(전체 교체) · 방울 감지 · CCTV · 병동 · 전남대 수의대 현장 인터뷰 |
| 6 | 현장 검증 · 가설 | 방문 사진(연구실 · 전북 병원 · 전남대 동물병원)을 숫자 타일 배경에 은은하게 · 전북 지역 병원 10곳 · 호남권 반려동물병원 16곳(26곳) · MVP 시연 → 피드백 → 개선 → 재방문 · 비용 부담 · 기존 자산 그대로 · AX 전환 → 가설: 센서 비용은 줄이고 쓰던 폴대를 활용 |
| 7 | 제품 소개 | 가설의 답, INFU RETRO — 폴대 위 결합 · 갈고리 4개 · 5초 알림 · 자동 기록 · 가설 → MVP 26곳 → 약정 · 협약 1억 100만 원으로 검증 |
| 8 | 핵심 솔루션 | 조립 렌더 · 시연 영상 · 1인 병원 야간 기록 예시 |
| 9 | 핵심 기술 · 구현 | 한 장 구조도 — 학습 단계: 같은 흔들림을 프로세서 A(로드셀 + 자이로) · B(로드셀 단일)로 동시 기록 → 편차 Δw = 학습 정답 → 단일 신호 입력 지도학습(은닉층 · 드롭아웃 · 역전파) → 가상 자이로 모델(약 660 파라미터 · 10KB) / 제품 단계: 로드셀 하나 → 가상 자이로 추론 → LoRA + 유전 알고리즘 PID → 4×4 패턴 경량 CNN → 판정 · 알림 · 기록(ESP32) |
| 10 | 논문 · IP | 우수논문 2편 · 상태 패턴 분석 기반 수액 이상 감지 알고리즘 · 특허 출원 3건 |
| 11 | 센서 구성 비교 | 정확도는 4센서에 근접, 센서비 90만 원+ → 2.5만 원 |
| 12 | 성과 | 모의 병실 1,000회 + 반려동물 실증(모의 환경과 오차 차이 없음 · 실제 데이터 추가 확보 · 움직여도 알림 즉시 전달) |
| 13 | 내부 시험 성적서 | 모의 병실 1,000회 내부 성적서 발급 — 평균 오차 1.1% · 최대 2.9% · 감지 2.8초 · 오경보 2/300 · 정식 KCL 성적서 2027 상 |
| 14 | 비즈니스 모델 | B2B · B2G — 유통 파트너가 판로 구축 · WON SHOT이 민간 동물병원 · 국립대 · 공공 기관에 서비스 직접 제공 · 35만 원 판매 + 구독 월 7만 원 · 병원 의료 데이터 수집 → AI 고도화 · 생산 위탁 · 측정 산업 확장 |
| 15 | 목표 시장 | TAM 세계 동물 의료시장 69조 원(USD 495억 · IMARC 2025) · SAM 세계 동물용 인퓨전펌프 4,400억 · SOM 국내 316억 · 1차 호남 300곳 18억 |
| 16 | 시장 진입 경로 | MVP 제작 → 병원 인터뷰 → MVP 개선 → LOI · MOU → 파일럿 테스트(지금) → 프로토타입 개발 → 현장 도입 · 5/7 단계 |
| 17 | 시장 진입 | 약정 · 협약 10,100만 원으로 가설 검증 · 1등급 신고 경로 |
| 18 | 목표 매출 | KPI 10,100만 원 규모 달성 · 다음 목표 4.5억 원(추가 판로 · 사업 확대) |
| 19 | 자금 조달 | 지원금 · 상금 3,600만 원으로 MVP · 특허 · 초기 생산 장비 · 시드 1억 원 용도 |
| 20 | 투자 유치 계획 | 확보 3,600만(사업화 지원금 · 경진대회 상금) → 시드 1억(2027 상, KC · 초도 300대) → 후속 라운드(TIPS R&D · 농식품 모태펀드, 후보 · 미확보) |
| 21 | 확장 | 동물병원 → 사람 병원 47곳 → 측정 산업 |
| 22 | 팀 | 개발팀 5명(H/W · 펌웨어 · 가상 AI 자이로 · 서버 · 헬스케어 SW) / 임상 실증팀 2명(임상병리 · 간호)으로 나눠 표시 · 수상 · 협력사 4곳 |
| 23 | 클로징 | 슬로건 한 줄 — 폴대는 그대로, 수액은 놓치지 않게 |
| A1 | 부록 · 정량 지표 | 26곳 · 1,000회 · 오차 2.9% · 250/250 · 센서비 1/36 · 1억 100만 원 |
| A2 | 부록 · 시장 배경 | 양육가구 29.2% · 병원 이용률 95.1% · 월 병원비 3.7만 · 1인 병원 71.8% · 24시간 상주 서울 7.95% · 경기 6.53% · 피해구제 9 → 27 → 45건 |
| A3 | 부록 · 단위 경제성 | 대당 원가 약 8만(제조 3.5 · 운영 2.0 · 유통 2.5) · 직판 35만 공헌이익 77% · 유통 17만 53% · 구독 월 7만 |
| A4 | 부록 · 개발 목표 | 시제품 → 양산형 7개 지표(잔량 오차 · 종료 예측 · 알림 · 판별 정확도 · 배터리 · 트래픽 · 인증) |
| A5 | 부록 · SWOT | 강점 · 약점 · 기회 · 위협 |
| A6 | 부록 · 리스크 대응 | 기구 · 장착 / 알고리즘 / 인증 · 규제 / 영업 · 판로 |
| A7–A8 | 부록 · 현장 원본 | 전북 병원 인터뷰 · 전남대 수의대 인터뷰 · 실증 협의(LOI) · 전남대 동물병원 방문 |
| A9 | 부록 · 약정 · 협약서 | ㈜씨엔 약정서 첫 면 · 서명면 · ㈜에스케이엠엔엠 구매의향 협약서 원문 |
| A10 | 부록 · 논문 원문 | 우수논문 첫 페이지 · 본문 |
| A11–A12 | 부록 · 하드웨어 | 하중센서 모듈 · PCB(60×35mm · ADS1232 · ESP32) · 모듈 구성도 · 시제품과 팀 |

### 보기

`index.html`을 브라우저로 열면 됩니다(←/→ 이동). 정적 파일이라 서버가 필요 없습니다.

### 스크립트

- `scripts/script-time.py` — 대본 음절 수 · 장별 시간
- `scripts/subset-font.py` — 사용 글자만 담은 Pretendard 서체를 `index.html`에 내장
- `scripts/charts.py` — 차트 SVG 생성(일부 장에서 사용)

### PowerPoint

`export/INFU-RETRO_IR_WON-SHOT.pptx` — 웹 덱 27장을 그대로 담은 16:9 파일(시연 영상 2개 자동 재생 · 발표 노트에 대본). 다시 만들려면:

```
npm i playwright pptxgenjs sharp jszip
node scripts/build-pptx.cjs . export/INFU-RETRO_IR_WON-SHOT.pptx
```

`export/INFU-RETRO_IR_WON-SHOT_editable.pptx` — **편집형**. 글자(약 470개)는 PowerPoint 텍스트 상자, 사진은 그림 개체, 도표·아이콘(SVG)은 투명 PNG, 시연 영상은 동영상 개체로 올라가고, 카드 · 그라데이션 · 막대 같은 배경만 슬라이드 배경 그림으로 깔립니다. 서체는 Pretendard(설치 권장 — 없으면 비슷한 서체로 대체되어 줄 길이가 조금 달라질 수 있음).

```
node scripts/build-pptx-editable.cjs . export/INFU-RETRO_IR_WON-SHOT_editable.pptx
```
