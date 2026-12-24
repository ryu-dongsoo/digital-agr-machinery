# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment import decode_coolant_temp_c, decode_engine_rpm, decode_wheel_speed_kmh  # noqa: E402


def test_decode_engine_rpm():
    # 0x26C6 = 9926 -> 9926 * 0.125 = 1240.75 RPM
    assert decode_engine_rpm(0xC6, 0x26) == pytest.approx(1240.75)


def test_decode_coolant_temp_c():
    # 0xD0 = 208 -> 208 - 40 = 168 °C
    assert decode_coolant_temp_c(0xD0) == pytest.approx(168.0)


def test_decode_wheel_speed_kmh():
    # 0x1A5B = 6747 -> 6747 / 256 = 26.35546875 km/h
    assert decode_wheel_speed_kmh(0x5B, 0x1A) == pytest.approx(26.35546875, rel=1e-5)


def test_invalid_byte_range():
    with pytest.raises(ValueError):
        decode_coolant_temp_c(300)
    with pytest.raises(ValueError):
        decode_engine_rpm(-1, 0x10)
