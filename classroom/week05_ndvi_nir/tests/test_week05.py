# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import beer_lambert_absorbance, classify_vigor, compute_ndvi  # noqa: E402


def test_compute_ndvi():
    assert compute_ndvi(0.6, 0.2) == pytest.approx(0.5)
    assert compute_ndvi(0.0, 0.0) == 0.0


def test_classify_vigor():
    assert classify_vigor(0.1) == "bare_or_water"
    assert classify_vigor(0.35) == "sparse"
    assert classify_vigor(0.7) == "healthy"


def test_beer_lambert_absorbance():
    assert beer_lambert_absorbance(0.1) == pytest.approx(1.0)
    with pytest.raises(ValueError):
        beer_lambert_absorbance(0.0)
    with pytest.raises(ValueError):
        beer_lambert_absorbance(1.5)
