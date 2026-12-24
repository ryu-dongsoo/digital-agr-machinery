"""Week 01 Classroom starter: Field capacity calculations (ha/h)."""


def theoretical_capacity(width_m: float, speed_kmh: float) -> float:
    """C_t = 0.1 * W * v (ha/h)."""
    return 0.1 * width_m * speed_kmh


def effective_capacity(width_m: float, speed_kmh: float, field_efficiency: float) -> float:
    """C_e = C_t * E_f (ha/h)."""
    return theoretical_capacity(width_m, speed_kmh) * field_efficiency
