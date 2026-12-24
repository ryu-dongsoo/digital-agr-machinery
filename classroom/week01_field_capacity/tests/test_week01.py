import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import effective_capacity, theoretical_capacity


def test_theoretical_rotary():
    assert abs(theoretical_capacity(2.4, 4.5) - 1.08) < 1e-6


def test_effective_rotary():
    assert abs(effective_capacity(2.4, 4.5, 0.75) - 0.81) < 1e-6
