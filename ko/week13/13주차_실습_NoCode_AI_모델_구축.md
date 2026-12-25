# 13주차 실습: 농업 AI · 엣지 추론 & 콜드체인 품질예측(RSL·FEFO) AIX-PBL

## 📺 참고 영상 (Reference Video)
- **추천 시청 자료**: [Google Teachable Machine 사용법 가이드](https://youtu.be/T2qQGqZxkD0)

---

## 🎯 실습 개요
- **목표**:
  1. 다중 로트 과실 저온유통 환경·충격 시계열 데이터(`sample_coldchain_lots.csv`)를 Python으로 분석하여 물리 법칙(`Q₁₀`·`VPD`)과 충격 가속도 기반 **잔여유통기한(`RSL`)**을 예측하고, 기존 선입선출(`FIFO`) 대비 **잔여수명 우선출하(`FEFO`)** 의사결정의 손실 저감 효과를 검증함 (**AIX-PBL 핵심 실습**)
  2. 비전 객체 분류·탐지(`Teachable Machine` · `YOLOv8`) 및 배치 추론 지연시간(`ms`)을 측정하여 개인 PC와 공동활용 GPU 워크스테이션·임베디드 엣지 장치(`NVIDIA Jetson`) 간 연산 특성을 비교함
- **제출 방식**: LMS 공지의 **GitHub Classroom (`week13_coldchain_rsl_pbl`)** 개인 비공개 저장소(`pytest` 자동 검증 + `SUBMISSION_REPORT.md`)

---

## 💻 [Part A · 필수 AIX-PBL] 저온유통 시계열 RSL 예측 및 FEFO 출하 의사결정 (`step2_coldchain_rsl_fefo_pbl.py`)

### 1. 데이터셋 구조 확인 (`sample_coldchain_lots.csv`)
교육용 비식별 벤치마크 데이터셋으로 4개 사과 입고 로트(`LOT-A`~`LOT-D`, 초기 잔여수명 `28.0일`)의 120시간(`6시간` 간격) 유통 이력이 수록되어 있습니다.
- `LOT-A` (입고 #1): 표준 저온 유지(`0.8 °C`, `90% RH`, 최대 가속도 `0.9 g`)
- `LOT-B` (입고 #2): 일반 저온 보관(`2.4 °C`, `86% RH`, 하역 충격 `3.4 g` 1회)
- `LOT-C` (입고 #3): 예냉 지연 구간(`12.5 °C`, `70% RH`, 36시간) 및 운송 충격(`4.2 g`, `4.8 g` 2회)
- `LOT-D` (입고 #4): 단기 환적 온도 상승(`6.5 °C`, `78% RH`) 및 충격(`3.6 g` 1회)

### 2. 시뮬레이션 실행 및 출하 역전 확인
```bash
python step2_coldchain_rsl_fefo_pbl.py
```
1. 콘솔에 출력되는 로트별 120시간 후 잔여유통기한(`RSL`), `FIFO` 대비 `FEFO` 출하 순서 역전 결과, 1,000개 로트 배치 추론 지연시간(`ms`)을 확인합니다.
2. 생성된 2분할 그래프(`step2_rsl_fefo_result.png`)에서 **입고 3순위였던 `LOT-C`가 왜 최우선 출하(`FEFO #1`) 대상이 되어야 하는지** 장거리 유통 하한선(`18일`) 기준으로 분석합니다.
3. 공동활용 GPU 워크스테이션 또는 `NVIDIA Jetson` 실습 환경에서 동일 스크립트를 실행해 연산 지연시간 차이를 기록합니다.

### 3. GitHub Classroom 자동채점 과제 완성 (`week13_coldchain_rsl_pbl`)
1. `assignment.py`의 3개 함수(`q10_rate_multiplier`, `predict_remaining_shelf_life_days`, `rank_fefo_dispatch`)를 구현합니다.
2. 로컬 터미널에서 아래 명령으로 전체 테스트 통과를 확인한 뒤 푸시합니다.
   ```bash
   pytest tests/test_week13.py -q
   ```

---

## 📸 [Part B · 비전 & 엣지 추론] 작물/잡초 이미지 분류 및 YOLOv8 실시간 추론

### [Step 1] Teachable Machine 데이터 수집 및 학습
1. 크롬 브라우저에서 [Teachable Machine](https://teachablemachine.withgoogle.com/train/image) (`Image Project` → `Standard image model`)에 접속합니다.
2. **Class 1(정상 작물)**, **Class 2(잡초 대용)**, **Class 3(빈 배경)** 3개 클래스를 정의하고 다양한 각도·조도에서 이미지를 수집한 뒤 `Train Model`을 실행합니다.
3. 손 가림(차폐)이나 조명 변화 시 확률 분포 변화를 관찰하고, 필요 시 `Export Model`(`Keras .h5`) 후 `step1_tm_model_load.py`로 파이썬 추론을 검증합니다.

### [Step 2] YOLOv8 실시간 객체 탐지 (`step0_yolo_vision_test.py`)
```bash
pip install ultralytics opencv-python
python step0_yolo_vision_test.py
```
- 프레임당 추론 시간(`ms`)을 확인하고 고속 주행 농기계(`2 m/s`) 탑재 시 요구되는 실시간 추론 주기를 고찰합니다.

---

## 📝 결과 분석 및 보고서 제출 체크리스트
- [ ] `pytest tests/test_week13.py -q` 전 문항 통과 확인
- [ ] `step2_rsl_fefo_result.png` 생성 및 `FIFO` vs `FEFO` 출하 역전 정량 해석 작성
- [ ] 비전 분류/탐지 데이터 편향성 및 엣지 추론(`Jetson` 등) 지연시간·전력 제약 고찰
- [ ] `SUBMISSION_REPORT.md` 말미에 **AI 도구명 · 활용 범위 · 교재 및 `Q₁₀` 물리 수식 교차검증 결과** 기재
