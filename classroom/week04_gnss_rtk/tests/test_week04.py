# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import crop_damage_rate_pct, effective_width_m, pass_count  # noqa: E402


def test_effective_width_m():
    assert effective_width_m(2.50, 0.02) == pytest.approx(2.48)
    with pytest.raises(ValueError):
        effective_width_m(2.0, 2.0)


def test_pass_count():
    assert pass_count(90.0, 2.48) == 37
    assert pass_count(90.0, 2.00) == 45


def test_crop_damage_rate_pct():
    assert crop_damage_rate_pct([0.1, 0.3, -0.5, 0.0], 0.25) == pytest.approx(50.0)
    with pytest.raises(ValueError):
        crop_damage_rate_pct([], 0.25)
