# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 04 — GNSS/RTK 정밀 측위 및 A-B Line 작업 경로 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week04.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""

import math


def effective_width_m(implement_width_m: float, overlap_m: float) -> float:
    """유효 작업 폭 = implement_width_m - overlap_m 반환 (결과 <= 0 이면 ValueError)."""
    # TODO: 예외 검증 및 유효 작업 폭 계산 구현
    raise NotImplementedError("TODO: implement effective_width_m")


def pass_count(field_width_m: float, eff_width_m: float) -> int:
    """필지 폭을 채우는 최소 작업 패스 수 ceil(field_width_m / eff_width_m) 반환."""
    # TODO: 예외 검증(field_width_m <= 0, eff_width_m <= 0) 및 패스 수 반환 구현
    raise NotImplementedError("TODO: implement pass_count")


def crop_damage_rate_pct(lateral_errors_m: list[float], half_corridor_m: float) -> float:
    """|오차| > half_corridor_m 인 표본 비율(%) 반환 (빈 목록 시 ValueError)."""
    # TODO: 작물 피해율(%) 계산 구현
    raise NotImplementedError("TODO: implement crop_damage_rate_pct")
