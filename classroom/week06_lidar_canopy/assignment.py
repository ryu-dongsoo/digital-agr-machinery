# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 06 — 3D LiDAR 점군 기반 과수 표현형 계측 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week06.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""

import numpy as np


def estimate_ground_z(z_values: list[float], percentile: float = 5.0) -> float:
    """Z축 하위 백분위수(기본 5%)를 지면 고도(m)로 추정 (빈 목록 시 ValueError)."""
    # TODO: 빈 목록 검증 및 np.percentile 활용 구현
    raise NotImplementedError("TODO: implement estimate_ground_z")


def canopy_height_and_spread(points_xyz: list[tuple[float, float, float]], ground_z: float) -> tuple[float, float]:
    """점군 목록 [(x, y, z), ...] 에서 (수고, 최대 수평 수관 폭) 반환 (빈 목록 시 ValueError).
    - height = max(z) - ground_z
    - spread = max(max(x) - min(x), max(y) - min(y))
    """
    # TODO: 수고 및 수관 폭 계산 구현
    raise NotImplementedError("TODO: implement canopy_height_and_spread")


def voxel_volume_m3(points_xyz: list[tuple[float, float, float]], voxel_size_m: float = 0.25) -> float:
    """복셀 격자(voxel_size_m)로 점유 복셀 수를 센 뒤 총 체적(m^3) 반환 (voxel_size_m <= 0 시 ValueError)."""
    # TODO: floor(coord / voxel_size_m) 정수 튜플 중복 제거 후 개수 * v^3 반환
    raise NotImplementedError("TODO: implement voxel_volume_m3")
