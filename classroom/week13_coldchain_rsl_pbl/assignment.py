# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 13 — 과실 저온유통 시계열 RSL 예측 및 FEFO 출하 의사결정 (AIX-PBL)

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week13.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 물리·교재 수식 검증 내역을 반드시 표기하세요.
"""


def q10_rate_multiplier(temp_c: float, ref_temp_c: float = 0.0, q10: float = 2.2) -> float:
    """Q10 온도계수 법칙에 따른 상대 품질열화 속도비 k(T)/k(T_ref) = q10 ** ((temp_c - ref_temp_c) / 10.0) 반환.
    - q10 <= 1.0 이면 ValueError 발생
    """
    # TODO: Q10 상대 열화 속도비 구현
    raise NotImplementedError("TODO: implement q10_rate_multiplier")


def predict_remaining_shelf_life_days(
    initial_rsl_days: float,
    temp_series_c: list[float],
    shock_series_g: list[float],
    dt_hours: float = 6.0,
    ref_temp_c: float = 0.0,
    q10: float = 2.2,
    shock_threshold_g: float = 3.0,
    shock_penalty_days: float = 1.2,
) -> float:
    """온도 시계열과 충격 가속도 시계열을 결합해 잔여유통기한(RSL, 일)을 계산하여 반환.
    - dt_hours <= 0 또는 len(temp_series_c) != len(shock_series_g) 시 ValueError 발생
    - 각 구간(dt_hours)의 열화 일수 = (dt_hours / 24.0) * q10_rate_multiplier(T, ref_temp_c, q10)
    - shock_g >= shock_threshold_g 인 이벤트마다 shock_penalty_days 추가 차감
    - 최종 반환값은 최소 0.0 이상으로 클램핑(max(0.0, rsl))
    """
    # TODO: 열누적 + 충격 차감 기반 잔여유통기한(RSL) 계산 구현
    raise NotImplementedError("TODO: implement predict_remaining_shelf_life_days")


def rank_fefo_dispatch(lot_rsl_days: dict[str, float]) -> list[str]:
    """로트별 잔여유통기한 딕셔너리 {lot_id: rsl_days}를 입력받아
    FEFO(First-Expired, First-Out: 잔여유통기한이 짧은 순서 우선) 출하 순위 리스트 반환.
    - 빈 딕셔너리면 ValueError 발생
    - 잔여유통기한이 동일할 경우 lot_id 사전순(오름차순)으로 정렬
    """
    # TODO: FEFO 우선출하 정렬 구현
    raise NotImplementedError("TODO: implement rank_fefo_dispatch")
