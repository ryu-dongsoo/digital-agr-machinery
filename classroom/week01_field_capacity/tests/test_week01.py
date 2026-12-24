# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import effective_capacity, theoretical_capacity  # noqa: E402


def test_theoretical_rotary():
    assert theoretical_capacity(2.4, 4.5) == pytest.approx(1.08, abs=1e-6)


def test_effective_rotary():
    assert effective_capacity(2.4, 4.5, 0.75) == pytest.approx(0.81, abs=1e-6)


def test_invalid_inputs():
    with pytest.raises(ValueError):
        theoretical_capacity(0.0, 4.5)
    with pytest.raises(ValueError):
        effective_capacity(2.4, 4.5, 1.2)
