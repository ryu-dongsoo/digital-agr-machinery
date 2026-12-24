# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 07 — 스마트팜 VPD 및 Anti-windup PID 제어 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week07.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""

import math


def saturation_vapor_pressure_kpa(temp_c: float) -> float:
    """Tetens 공식 포화수증기압 e_s = 0.61078 * exp(17.27 * T / (T + 237.3)) 반환 (kPa)."""
    # TODO: Tetens 공식 구현
    raise NotImplementedError("TODO: implement saturation_vapor_pressure_kpa")


def compute_vpd_kpa(temp_c: float, rh_pct: float) -> float:
    """수증기압포차 VPD = e_s * (1 - RH / 100) 반환 (kPa, RH 범위 [0, 100] 벗어나면 ValueError)."""
    # TODO: RH 범위 검증 및 VPD 계산 구현
    raise NotImplementedError("TODO: implement compute_vpd_kpa")


def pid_step(
    error: float,
    prev_error: float,
    integral: float,
    dt: float,
    kp: float,
    ki: float,
    kd: float,
    u_min: float = 0.0,
    u_max: float = 100.0,
) -> tuple[float, float]:
    """포화 제한(clamping)을 포함한 1스텝 PID 출력 (u_clamped, next_integral) 반환.
    - dt <= 0 시 ValueError 발생
    - cand_integral = integral + error * dt
    - u_raw = kp * error + ki * cand_integral + kd * (error - prev_error) / dt
    - u_raw 가 [u_min, u_max] 범위를 초과하면 u 를 클램핑하고 적분항 누적 방지(기존 integral 유지)
    """
    # TODO: Anti-windup PID 1스텝 계산 구현
    raise NotImplementedError("TODO: implement pid_step")
