# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 02 — 100마력급 디젤 vs 전기 트랙터 10년 TCO 과제

지시사항:
- 아래 2개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week02.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""


def total_tco(
    purchase_krw: float,
    annual_fuel_or_elec: float,
    annual_maint: float,
    years: int = 10,
    subsidy_ratio: float = 0.0,
) -> float:
    """보조금 반영 누적 총소유비용(TCO, 원) 반환.
    - years < 0 또는 subsidy_ratio 가 [0, 1] 밖이면 ValueError 발생.
    - TCO = purchase_krw * (1 - subsidy_ratio) + (annual_fuel_or_elec + annual_maint) * years
    """
    # TODO: 예외 검증 및 누적 TCO 계산 구현
    raise NotImplementedError("TODO: implement total_tco")


def breakeven_year(
    diesel_net_capex: float,
    diesel_annual_opex: float,
    elec_net_capex: float,
    elec_annual_opex: float,
) -> float:
    """전기 트랙터가 디젤 대비 경제성을 역전하는 단순 손익분기 연수(년) 반환.
    - (diesel_annual_opex - elec_annual_opex) <= 0 인 경우 ValueError 발생.
    """
    # TODO: 손익분기 연수 계산 구현
    raise NotImplementedError("TODO: implement breakeven_year")
