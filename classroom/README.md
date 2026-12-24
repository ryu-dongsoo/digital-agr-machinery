# GitHub Classroom 교수자 연동 가이드 (`디지털농업기계개론`)

- 공개 배포 저장소: `https://github.com/ryu-dongsoo/digital-agr-machinery`
- 개인 채점 과제 제출: 학생별 비공개 GitHub Classroom 저장소에서 `pytest` 자동 검증 실행

## 주차별 자동 채점 스타터
1. `week01_field_capacity/`: 이론/포장작업능률(`C_t`, `C_e`, `E_f`) 계산 함수 검증
2. `week02_tractor_tco/`: 100마력급 디젤 vs 전기 트랙터 10년 `TCO` 및 보조금 손익분기 계산 검증

## 로컬 테스트 명령
```bash
pytest classroom/week01_field_capacity/tests -q
pytest classroom/week02_tractor_tco/tests -q
```
