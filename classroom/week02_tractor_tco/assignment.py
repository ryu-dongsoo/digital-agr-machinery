"""Week 02 Classroom starter: 10-year tractor TCO comparison (KRW)."""


def total_tco(purchase_krw: float, annual_fuel_or_elec: float, annual_maint: float, years: int = 10, subsidy_ratio: float = 0.0) -> float:
    net_capex = purchase_krw * (1.0 - subsidy_ratio)
    return net_capex + (annual_fuel_or_elec + annual_maint) * years
