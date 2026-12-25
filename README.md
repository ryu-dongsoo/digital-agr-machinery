# 🚜 디지털농업기계개론 | Introduction to Digital Agricultural Machinery (2027-1)

> **Author / Rights Holder:** 전북대학교 생물산업기계공학과 유동수 ([ryudongsoo@jbnu.ac.kr](mailto:ryudongsoo@jbnu.ac.kr))

**하이브리드 이중 언어 저장소 (Hybrid Bilingual Repository)**
- **공개 배포 (`main`)**: 1~14주차 국·영문 Python/Arduino 실습 코드, 시뮬레이션 데이터, 환경 설정 가이드, Q&A 게시판 (`Issues`)
- **개별 채점 제출 (GitHub Classroom)**: LMS 공지의 초대 링크를 통해 개인 비공개 저장소에서 `pytest` 자동 검증 및 보고서(`SUBMISSION_REPORT.md`) 제출

---

## 🇰🇷 한국어 (Korean) — [`ko/README.md`](ko/README.md)

| 주차 | 주제 | 폴더 |
| :---: | :--- | :--- |
| **Week 01** | 디지털 농업기계 개요 · 작업능률(`C_t`/`C_e`/`E_f`) · AI 검증 | [`ko/week1/`](ko/week1/) |
| **Week 02** | 차세대 농업 동력 시스템 & 트랙터 TCO 분석 | [`ko/week2/`](ko/week2/) |
| **Week 03** | 농기계 통신 네트워크 (CAN-FD & ISO 11783) | [`ko/week3/`](ko/week3/) |
| **Week 04** | GNSS 정밀 측위 (RTK) & A-B Line 경로 계획 | [`ko/week4/`](ko/week4/) |
| **Week 05** | 광학 · 다중분광 & NDVI 식생분석 | [`ko/week5/`](ko/week5/) |
| **Week 06** | 3D 공간 인식 — LiDAR & 과수 표현형 계측 | [`ko/week6/`](ko/week6/) |
| **Week 07** | 스마트팜 · 콜드체인 IoT & PID 제어 | [`ko/week7/`](ko/week7/) |
| **Week 09** | VRT 처방 지도 작성 | [`ko/week9/`](ko/week9/) |
| **Week 10** | 농업용 드론(UAV) 방제 경로 모의실험 | [`ko/week10/`](ko/week10/) |
| **Week 11** | 자율주행 구조 및 경로 추종 모의실험 | [`ko/week11/`](ko/week11/) |
| **Week 12** | 필드 로봇 기구학 및 엔드 이펙터 설계 | [`ko/week12/`](ko/week12/) |
| **Week 13** | 농업 인공지능 · 엣지 추론 & 콜드체인 품질예측(`RSL`·`FEFO`) `AIX-PBL` | [`ko/week13/`](ko/week13/) |
| **Week 14** | `AIX-PBL` 팀 과제 최종 설계 검증 & 데이터 거버넌스 토론 | [`ko/week14/`](ko/week14/) |

- [실습 환경 설정 가이드](ko/실습_환경_설정_가이드.md) · [퀴즈 모음 (`QUIZ_BANK`)](ko/QUIZ_BANK.md) · [실습 보고서 양식](templates/lab_report_template_ko.md) · [팀 과제 설계 요약서](templates/capstone_system_sheet_ko.md) · [교수자 Classroom 가이드](classroom/README.md)

---

## 🇺🇸 English — [`en/README.md`](en/README.md)

| Week | Topic | Folder |
| :---: | :--- | :--- |
| **Week 01** | Overview, Field Capacity (`C_t`/`C_e`/`E_f`) & AI Fact-Check | [`en/week1/`](en/week1/) |
| **Week 02** | Next-Gen Agricultural Powertrains & Tractor TCO | [`en/week2/`](en/week2/) |
| **Week 03** | Communication Networks (CAN-FD & ISO 11783) | [`en/week3/`](en/week3/) |
| **Week 04** | GNSS Precision Positioning (RTK) & A-B Line Path Planning | [`en/week4/`](en/week4/) |
| **Week 05** | Optical, Multispectral & NDVI Analysis | [`en/week5/`](en/week5/) |
| **Week 06** | 3D Spatial Perception — LiDAR & Canopy Phenotyping | [`en/week6/`](en/week6/) |
| **Week 07** | Smart-Farm / Cold-Chain IoT & PID Control | [`en/week7/`](en/week7/) |
| **Week 09** | VRT Prescription Chart | [`en/week9/`](en/week9/) |
| **Week 10** | Drone Waypoint Generation & Simulation | [`en/week10/`](en/week10/) |
| **Week 11** | Autonomous Driving & Path Tracking Simulation | [`en/week11/`](en/week11/) |
| **Week 12** | Field Robots & End-Effector Design | [`en/week12/`](en/week12/) |
| **Week 13** | Agricultural AI, Edge Inference & Cold-Chain (`RSL`/`FEFO`) `AIX-PBL` | [`en/week13/`](en/week13/) |
| **Week 14** | `AIX-PBL` Team Capstone Validation & Data Governance Debate | [`en/week14/`](en/week14/) |

- [Lab Environment Setup Guide](en/Lab_Environment_Setup_Guide.md) · [Quiz Bank](en/QUIZ_BANK.md) · [Lab Report Template](templates/lab_report_template_en.md) · [Team Capstone Design Sheet](templates/capstone_system_sheet_en.md) · [Instructor Classroom Guide](classroom/README.md)

---

## 📝 변경 이력 (Changelog)
- **2026-12-26** [[유동수](mailto:ryudongsoo@jbnu.ac.kr)] feat(aix-pbl): 13~14주차 콜드체인 시계열 품질예측(`RSL`·`FEFO`) 및 엣지 추론 `AIX-PBL` 모듈·벤치마크 데이터셋(`sample_coldchain_lots.csv`)·`GitHub Classroom` 자동채점 키트(`week13_coldchain_rsl_pbl`) 한·영 1:1 반영
- **2026-12-24** [[ryu-dongsoo](mailto:ryudongsoo@jbnu.ac.kr)] feat: 1~7주차 GitHub Classroom `pytest` 스타터 키트 표준화 및 3~7주차 5종 추가(`week01_field_capacity`~`week07_iot_pid`), 전 주차(`1~7주`) 제출 방식 통일 및 CI 확장
- **2026-12-24** [[ryu-dongsoo](mailto:ryudongsoo@jbnu.ac.kr)] init(2027): 『디지털농업기계개론』 2027 하이브리드 저장소 클린 재구축 (1~14주차 한·영 실습, `week1`·`PID` 시뮬레이터·`Classroom`·`templates`·`CI` 추가, AI 금기어·미출원 키워드 정화)
