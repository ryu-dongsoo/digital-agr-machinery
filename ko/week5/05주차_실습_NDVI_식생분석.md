# 05주차 실습: 다중분광 데이터 기반 NDVI 산출 및 관리구역 분할

## 실습 개요
- **목표**: 다중분광 영상(`RED`, `NIR` 밴드) 기반 `NDVI`(정규화 식생 지수) 산출, 시각화, 관리구역 분할 구현
- **개발 환경**: Python 3.x (필수 라이브러리: `rasterio`, `numpy`, `matplotlib`)
- **실습 데이터**: `sample_rgb.jpg`, `sample_red.tif`, `sample_nir.tif` (`256 × 256 px`, `Float32`, 교육용 모의 분광 밴드 · `EPSG:4326` 가상 원점 `126.852°E, 35.786°N`)
- **실습 형태**: QGIS 수동 조작을 Python 코드로 자동화하는 단계별 실습

---

## 실습 단계별 안내

### [Step 1] `step1_ndvi_calculation.py` (NDVI 수치 연산)
- **목적**: 단일 밴드 GeoTIFF 파일(`sample_red.tif`, `sample_nir.tif`)을 읽어 `NDVI` 수식 적용 후 `output_ndvi.tif` 저장
- **주요 문법**:
  - `rasterio.open()` 기반 공간 래스터 데이터 입출력
  - NumPy 배열 연산: `NDVI = (NIR - RED) / (NIR + RED)`
  - 분모 0 방지 안전 처리(`np.where(bottom == 0, 0, ...)`)
- **출력물**: `output_ndvi.tif` (`Float32`, 범위 `-1.0 ~ 1.0`) 및 `step1_result.png` (`RGB` vs `NDVI` 비교)

### [Step 2] `step2_colormap_visualization.py` (3분할 비교 시각화)
- **목적**: 원본 `RED`, `NIR` 밴드 흑백 영상과 산출 `NDVI` 컬러 영상을 동시 대조하여 분광 반사 원리 확인
- **주요 문법**:
  - `matplotlib.pyplot.subplots(1, 3)` 3단 배치 구성
  - `RED` 밴드(식생 흡수 → 어두움)와 `NIR` 밴드(식생 반사 → 밝음) 대조
  - `RdYlGn`(적-황-녹) 컬러맵 적용(`vmin=-0.2`, `vmax=0.9`)
- **출력물**: `step2_result.png`

### [Step 3] `step3_polygon_extraction.py` (고정 임계값 관리구역 분할)
- **목적**: `NDVI` 래스터를 방제·관수 의심 구역 이진 마스크(`0` 또는 `1`)로 변환
- **주요 문법**:
  - 복합 조건문 `(NDVI > 0.2) & (NDVI < threshold)` 적용(나지·비식생 `NDVI ≤ 0.20` 제외)
  - 논리 배열의 정수형 변환(`.astype(np.uint8)`) 및 면적 비율 산출
- **실측 결과(`threshold=0.45`)**: 대상 구역 `12,395 px` (전체 `65,536 px` 대비 `18.91%`, 식생 내 `32.22%`)
- **출력물**: `step3_result.png`

### [Step 4] `step4_interactive_ndvi_slider.py` (동적 임계값 슬라이더 실습)
- **목적**: 슬라이더 조작으로 `NDVI` 임계값(`0.20 ~ 0.80`)에 따른 관리구역 변동 특성 실시간 확인
- **주요 문법**:
  - `matplotlib.widgets.Slider` 위젯 배치 및 이벤트 콜백(`on_changed`) 연결
  - `im2.set_data(new_mask)` 및 `fig.canvas.draw_idle()` 기반 화면 갱신
- **출력물**: 초기 상태(`0.45`) `step4_result.png`

---

## 샘플 데이터 실측 통계 (`256 × 256 = 65,536 px`)

| 구분 | 최소 | 최대 | 평균 | 중앙값 | 표준편차 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `RED` 밴드 | `0.0100` | `1.0000` | `0.3404` | - | `0.2546` |
| `NIR` 밴드 | `0.0471` | `1.0000` | `0.5771` | - | `0.1570` |
| `NDVI` 산출값 | `0.0000` | `0.9612` | `0.3800` | `0.3537` | `0.3612` |

- **비식생 제외(`NDVI ≤ 0.20`)**: `27,067 px` (`41.30%`)
- **의심 구역(`0.20 < NDVI < 0.45`)**: `12,395 px` (`18.91%`)
- **정상 생육(`NDVI ≥ 0.45`)**: `26,074 px` (`39.79%`)

---

## 주의 사항
- **라이브러리 사전 설치**: `pip install rasterio numpy matplotlib` 완료 필수
- **경로 확인**: 스크립트와 동일 폴더에 `sample_red.tif`, `sample_nir.tif`, `sample_rgb.jpg` 배치 권장
- **데이터 해석 유의**: `step1`의 모의 변환식(`NIR ≥ RED`)으로 인해 음수 `NDVI` 미발생 · 하단 암부(`RED=0.01` 클리핑) 과대 추정 현상 주의
