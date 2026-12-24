# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import compute_vpd_kpa, pid_step, saturation_vapor_pressure_kpa  # noqa: E402


def test_saturation_vapor_pressure_kpa():
    # At 25 °C, e_s ≈ 3.169 kPa
    assert saturation_vapor_pressure_kpa(25.0) == pytest.approx(3.169, rel=1e-2)


def test_compute_vpd_kpa():
    # At 25 °C, 60% RH -> VPD ≈ 1.2676 kPa
    assert compute_vpd_kpa(25.0, 60.0) == pytest.approx(1.2676, rel=1e-2)
    with pytest.raises(ValueError):
        compute_vpd_kpa(25.0, 110.0)


def test_pid_step_normal_and_anti_windup():
    u, integ = pid_step(error=10.0, prev_error=8.0, integral=5.0, dt=1.0, kp=2.0, ki=0.5, kd=1.0)
    # cand_int = 15, u_raw = 20 + 7.5 + 2 = 29.5 (inside [0, 100])
    assert u == pytest.approx(29.5)
    assert integ == pytest.approx(15.0)

    u_sat, integ_sat = pid_step(error=50.0, prev_error=50.0, integral=10.0, dt=1.0, kp=3.0, ki=0.5, kd=0.0)
    assert u_sat == pytest.approx(100.0)
    assert integ_sat == pytest.approx(10.0)
