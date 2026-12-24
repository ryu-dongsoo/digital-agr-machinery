# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 05 — NDVI 식생지수 및 Beer-Lambert 흡광도 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week05.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""

import math


def compute_ndvi(nir: float, red: float) -> float:
    """NDVI = (nir - red) / (nir + red) 반환 (분모 == 0 시 0.0 반환)."""
    # TODO: 0 나눗셈 방지 및 NDVI 계산 구현
    raise NotImplementedError("TODO: implement compute_ndvi")


def classify_vigor(ndvi: float) -> str:
    """NDVI 기반 생육 등급 분류:
    - ndvi < 0.2: "bare_or_water"
    - 0.2 <= ndvi < 0.5: "sparse"
    - ndvi >= 0.5: "healthy"
    """
    # TODO: 구간별 생육 등급 문자열 반환 구현
    raise NotImplementedError("TODO: implement classify_vigor")


def beer_lambert_absorbance(transmittance: float) -> float:
    """흡광도 A = -log10(T) 반환 (0 < T <= 1 범위를 벗어나면 ValueError)."""
    # TODO: 예외 검증 및 흡광도 계산 구현
    raise NotImplementedError("TODO: implement beer_lambert_absorbance")
