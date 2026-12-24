# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import canopy_height_and_spread, estimate_ground_z, voxel_volume_m3  # noqa: E402


def test_estimate_ground_z():
    zs = [float(i) for i in range(101)]
    assert estimate_ground_z(zs, 5.0) == pytest.approx(5.0)
    with pytest.raises(ValueError):
        estimate_ground_z([])


def test_canopy_height_and_spread():
    pts = [(0.0, 0.0, 1.0), (2.0, 1.0, 4.0), (1.0, 3.0, 2.5)]
    h, s = canopy_height_and_spread(pts, ground_z=0.5)
    assert h == pytest.approx(3.5)
    assert s == pytest.approx(3.0)


def test_voxel_volume_m3():
    pts = [(0.05, 0.05, 0.05), (0.10, 0.10, 0.10), (0.60, 0.05, 0.05)]
    # 2 occupied voxels of size 0.5 m -> 2 * 0.125 = 0.25 m^3
    assert voxel_volume_m3(pts, 0.5) == pytest.approx(0.25)
    with pytest.raises(ValueError):
        voxel_volume_m3(pts, 0.0)
