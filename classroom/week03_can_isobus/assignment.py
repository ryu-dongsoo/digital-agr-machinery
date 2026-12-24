# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 03 — J1939 / ISO 11783 CAN 패킷 디코딩 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요 (Little-Endian 바이트 순서 주의).
- 완료 후 `pytest tests/test_week03.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""


def decode_engine_rpm(byte_low: int, byte_high: int) -> float:
    """SPN 190 엔진 회전수(RPM): raw = byte_low + (byte_high << 8), 분해능 0.125 RPM/bit."""
    # TODO: 0~255 바이트 범위 검증 및 RPM 계산 구현
    raise NotImplementedError("TODO: implement decode_engine_rpm")


def decode_coolant_temp_c(raw_byte: int) -> float:
    """SPN 110 냉각수 온도(°C): 분해능 1 °C/bit, 오프셋 -40 °C."""
    # TODO: 0~255 바이트 범위 검증 및 °C 계산 구현
    raise NotImplementedError("TODO: implement decode_coolant_temp_c")


def decode_wheel_speed_kmh(byte_low: int, byte_high: int) -> float:
    """SPN 84 차속(km/h): raw = byte_low + (byte_high << 8), 분해능 1/256 km/h/bit."""
    # TODO: 0~255 바이트 범위 검증 및 km/h 계산 구현
    raise NotImplementedError("TODO: implement decode_wheel_speed_kmh")
