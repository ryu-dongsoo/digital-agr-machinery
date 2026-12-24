import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import total_tco


def test_diesel_tco():
    assert total_tco(80_000_000, 9_000_000, 2_500_000, years=10) == 195_000_000


def test_electric_subsidy_tco():
    assert total_tco(140_000_000, 2_500_000, 1_000_000, years=10, subsidy_ratio=0.30) == 133_000_000
