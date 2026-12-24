# 1주차 실습: 작업능률 계산 및 생성형 AI 교차검증

> **교과목**: 디지털농업기계개론 (2027-1) · 전북대학교 생물산업기계공학과  
> **작성**: 유동수 (`ryudongsoo@jbnu.ac.kr`)  
> **저장소**: `https://github.com/ryu-dongsoo/digital-agr-machinery`

## 1. 파일 구성

| 파일명 | 설명 | 출력물 |
| :--- | :--- | :--- |
| `lab01_field_capacity.py` | 트랙터 로터리·이앙기·콤바인 `C_t`·`C_e`·`E_f` 및 민감도 분석 | `lab01_field_capacity.png` |
| `lab02_ai_factcheck.py` | 생성형 AI 흔한 단위·수식 오류 5건 교차검증 자동 점검 | `lab02_ai_factcheck.png` |

## 2. 실행 방법

```bash
python lab01_field_capacity.py
python lab02_ai_factcheck.py
```

- 필수 패키지: `numpy`, `matplotlib` (Python 3.10 이상 권장)
- 한글 폰트: Windows 기본 `Malgun Gothic` 자동 사용

## 3. 제출 기준 (GitHub Classroom)

- 실행 콘솔 수치와 손계산 결과 대조표 첨부
- 생성된 PNG 그래프 2장 포함
- 생성형 AI 사용 시 도구명·질의 요약·교재 대조 결과 필수 기재
