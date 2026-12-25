# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import (  # noqa: E402
    predict_remaining_shelf_life_days,
    q10_rate_multiplier,
    rank_fefo_dispatch,
)


def test_q10_rate_multiplier():
    assert q10_rate_multiplier(0.0, ref_temp_c=0.0, q10=2.2) == pytest.approx(1.0)
    assert q10_rate_multiplier(10.0, ref_temp_c=0.0, q10=2.2) == pytest.approx(2.2)
    with pytest.raises(ValueError):
        q10_rate_multiplier(10.0, q10=0.9)


def test_predict_remaining_shelf_life_days():
    # 4 steps * 6h = 24h (1 day) at 10 °C with Q10=2.2 -> 2.2 days thermal loss + 1 shock >= 3.0g (1.2 days) = 3.4 days loss
    temps = [10.0, 10.0, 10.0, 10.0]
    shocks = [0.5, 3.5, 0.8, 1.0]
    rsl = predict_remaining_shelf_life_days(
        initial_rsl_days=28.0,
        temp_series_c=temps,
        shock_series_g=shocks,
        dt_hours=6.0,
        ref_temp_c=0.0,
        q10=2.2,
        shock_threshold_g=3.0,
        shock_penalty_days=1.2,
    )
    assert rsl == pytest.approx(24.6, rel=1e-3)

    with pytest.raises(ValueError):
        predict_remaining_shelf_life_days(28.0, [5.0, 5.0], [0.5], dt_hours=6.0)


def test_rank_fefo_dispatch_priority_reversal():
    lots = {
        "LOT-A": 22.8,
        "LOT-B": 20.1,
        "LOT-C": 14.5,
        "LOT-D": 18.4,
    }
    assert rank_fefo_dispatch(lots) == ["LOT-C", "LOT-D", "LOT-B", "LOT-A"]

    tied = {"LOT-B": 15.0, "LOT-A": 15.0}
    assert rank_fefo_dispatch(tied) == ["LOT-A", "LOT-B"]

    with pytest.raises(ValueError):
        rank_fefo_dispatch({})
