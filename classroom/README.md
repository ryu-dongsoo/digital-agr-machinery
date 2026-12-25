# 🎓 GitHub Classroom 교수자 5분 연동 가이드 (`디지털농업기계개론`)

> **Author / Rights Holder:** 전북대학교 생물산업기계공학과 유동수 (ryudongsoo@jbnu.ac.kr)

본 폴더(`classroom/`)는 **공개 메인 저장소(`digital-agr-machinery`)**와 함께 사용하는 **학생별 비공개(Private) 과제 제출 · `pytest` 자동채점 키트**입니다.

---

## 1. 초기 1회 설정 (약 5분)

1. **GitHub Education 교원 인증 (무료)**
   - [GitHub Education](https://education.github.com/teachers) 접속 → 전북대 이메일(`ryudongsoo@jbnu.ac.kr`)로 교원 혜택 신청
2. **Classroom 생성**
   - [classroom.github.com](https://classroom.github.com/) 접속 → `New classroom` 클릭
   - 이름 예시: **`JBNU-DAM-2027-1`**
   - 수강생 명단(`Roster`): LMS 출석부에서 추출한 **`학번_이름`** 목록 업로드
3. **주차별 템플릿 저장소 생성**
   - 각 과제 폴더(`week01_field_capacity/` ~ `week07_iot_pid/`, `week13_coldchain_rsl_pbl/`)를 **Template repository**로 지정 (`assignment.py` 스켈레톤 + `tests/` + `SUBMISSION_REPORT.md` 포함)

---

## 2. 과제(Assignment) 생성 및 자동채점(`pytest`) 설정

1. Classroom 대시보드 → `New assignment`
   - 저장소 공개 범위: **Private (필수 — 타 학생 답안 복사 방지)**
   - 마감 시각(Deadline): 다음 주차 수업 시작 전 (`23:59 KST` 등)
   - Starter code: 해당 주차 템플릿 저장소 선택
2. **Autograding test 추가 (`Run command`)**:
   - Setup command: `pip install pytest numpy`
   - Test command (`Week 01`~`Week 07`): `pytest tests/test_week0X.py -q` (각 폴더명 기준)
   - Points: `10` (보고서·AI 검증 메모는 별도 정성 평가)
3. 생성된 **초대 링크(Invite Link)**를 전북대 LMS 공지사항에 배포

---

## 3. 수거 및 성적 일괄 추출

- 학생이 링크 클릭 → 개인 Private 저장소 자동 생성 → `assignment.py` 완성 & `SUBMISSION_REPORT.md` 작성 → `git push` (또는 GitHub 웹 업로드)
- 마감 후 Classroom 대시보드 → **`Download grades (CSV)`** 클릭 → **제출 시각, 마감 준수 여부, `pytest` 통과 점수** 일괄 확보

---

## 4. 포함된 스타터 과제 목록 (1~7주차 + 13주차 AIX-PBL)

| 폴더 | 주차 | 자동채점 검증 항목 (`pytest`) |
| :--- | :---: | :--- |
| [`week01_field_capacity/`](./week01_field_capacity/) | 1주차 | `theoretical_capacity`, `effective_capacity` (`C_t`, `C_e`, `E_f`) |
| [`week02_tractor_tco/`](./week02_tractor_tco/) | 2주차 | `total_tco`, `breakeven_year` (디젤 vs 전기 10년 TCO) |
| [`week03_can_isobus/`](./week03_can_isobus/) | 3주차 | `decode_engine_rpm`, `decode_coolant_temp_c`, `decode_wheel_speed_kmh` |
| [`week04_gnss_rtk/`](./week04_gnss_rtk/) | 4주차 | `effective_width_m`, `pass_count`, `crop_damage_rate_pct` |
| [`week05_ndvi_nir/`](./week05_ndvi_nir/) | 5주차 | `compute_ndvi`, `classify_vigor`, `beer_lambert_absorbance` |
| [`week06_lidar_canopy/`](./week06_lidar_canopy/) | 6주차 | `estimate_ground_z`, `canopy_height_and_spread`, `voxel_volume_m3` |
| [`week07_iot_pid/`](./week07_iot_pid/) | 7주차 | `saturation_vapor_pressure_kpa`, `compute_vpd_kpa`, `pid_step` (Anti-windup) |
| [`week13_coldchain_rsl_pbl/`](./week13_coldchain_rsl_pbl/) | 13주차 | `q10_rate_multiplier`, `predict_remaining_shelf_life_days`, `rank_fefo_dispatch` (콜드체인 AIX-PBL) |
