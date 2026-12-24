# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 01 — 이론/포장작업능률(C_t, C_e, E_f) 계산 과제

지시사항:
- 아래 2개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week01.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""


def theoretical_capacity(width_m: float, speed_kmh: float) -> float:
    """이론작업능률 C_t = 0.1 * W * v 반환 (ha/h).
    width_m <= 0 또는 speed_kmh < 0 인 경우 ValueError 발생.
    """
    # TODO: 예외 검증 및 이론작업능률 계산 구현
    raise NotImplementedError("TODO: implement theoretical_capacity")


def effective_capacity(width_m: float, speed_kmh: float, field_efficiency: float) -> float:
    """포장작업능률 C_e = C_t * E_f 반환 (ha/h).
    field_efficiency 가 0 < E_f <= 1 범위를 벗어나면 ValueError 발생.
    """
    # TODO: 예외 검증 및 포장작업능률 계산 구현
    raise NotImplementedError("TODO: implement effective_capacity")
