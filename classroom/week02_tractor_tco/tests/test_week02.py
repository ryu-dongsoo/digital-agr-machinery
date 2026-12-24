# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import breakeven_year, total_tco  # noqa: E402


def test_total_tco_with_subsidy():
    # 100M * 0.7 + (3M + 1M) * 10 = 110M
    assert total_tco(100_000_000, 3_000_000, 1_000_000, years=10, subsidy_ratio=0.3) == pytest.approx(110_000_000)


def test_breakeven_year():
    # (105M - 80M) / (15M - 5M) = 2.5 yrs
    assert breakeven_year(80_000_000, 15_000_000, 105_000_000, 5_000_000) == pytest.approx(2.5)


def test_invalid_inputs():
    with pytest.raises(ValueError):
        total_tco(100_000_000, 3_000_000, 1_000_000, years=10, subsidy_ratio=1.2)
    with pytest.raises(ValueError):
        breakeven_year(80_000_000, 10_000_000, 100_000_000, 12_000_000)
