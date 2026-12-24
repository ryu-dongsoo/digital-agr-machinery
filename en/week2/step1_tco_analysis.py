"""
Introduction to Digital Agricultural Machinery (2027-1) - Week 2 Lab
100 HP-class Diesel vs Electric Tractor: 10-Year TCO, Subsidy Break-even & CO2 Analysis
Author: Dongsoo Ryu · Department of Biosystems Machinery Engineering, Jeonbuk National University (ryudongsoo@jbnu.ac.kr)
"""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

# Pure white background & engineering palette
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"
plt.rcParams["savefig.facecolor"] = "#FFFFFF"

JBNU_BLUE = "#0052A5"
DIESEL_RED = "#C0392B"
SUBSIDY_TEAL = "#0E8A7D"
HEAVY_AMBER = "#D97706"
DARK_TEXT = "#222222"
GRID_GRAY = "#D9E1E8"


def calculate_tco(years, price, energy_per_h, energy_cost, maintenance_yr, work_h_yr):
    """Return cumulative Total Cost of Ownership (KRW) array by year."""
    cumulative = price
    totals = []
    for _ in range(1, years + 1):
        annual_energy = energy_per_h * energy_cost * work_h_yr
        cumulative += annual_energy + maintenance_yr
        totals.append(cumulative)
    return np.array(totals, dtype=float)


def calculate_co2(years, consumption_per_h, emission_factor, work_h_yr):
    """Return cumulative operational CO2 emissions (ton CO2) array by year."""
    annual_ton = consumption_per_h * work_h_yr * emission_factor / 1000.0
    return np.array([annual_ton * y for y in range(1, years + 1)], dtype=float)


def find_continuous_breakeven(d_price, d_annual, e_price, e_annual):
    """Compute continuous break-even year (None if never achieved)."""
    diff_annual = d_annual - e_annual
    if diff_annual <= 0:
        return None
    val = (e_price - d_price) / diff_annual
    return max(0.0, val)


def run_simulation():
    years = 10
    timeline_ext = np.arange(0, years + 1)

    # Lab reference assumptions (100 HP / ~75 kW class tractor)
    work_h_base = 1000  # Annual working hours (h/yr)

    # 1. Diesel tractor reference (e.g., LS MT7 class)
    d_price = 80_000_000       # Initial purchase price: 80M KRW
    d_fuel_per_h = 15.0        # Fuel rate: 15 L/h (heavy field load assumption)
    d_fuel_cost = 1_800        # Diesel price: 1,800 KRW/L (reference)
    d_maint_yr = 2_000_000     # Annual maintenance: 2M KRW/yr (oil, filters, DEF)
    d_ef = 2.58                # Diesel factor: 2.58 kg CO2/L (IPCC/GIR ref.)

    # 2. Electric tractor reference (e.g., Monarch MK-V class assumption)
    e_price = 120_000_000      # Initial purchase price: 120M KRW
    e_elec_per_h = 20.0        # Base electricity rate: 20 kWh/h (light/medium)
    e_elec_heavy = 40.0        # Heavy-load check: 40 kWh/h (equal-duty approx.)
    e_elec_cost = 200          # Electricity tariff: 200 KRW/kWh
    e_maint_yr = 500_000       # Annual maintenance: 0.5M KRW/yr
    e_ef = 0.459               # Korea grid factor: 0.459 kg CO2/kWh (GIR ref.)

    subsidy_rate = 0.30
    e_price_sub30 = e_price * (1.0 - subsidy_rate)  # 84M KRW

    # Cumulative TCO (KRW)
    d_tco = calculate_tco(years, d_price, d_fuel_per_h, d_fuel_cost, d_maint_yr, work_h_base)
    e_tco = calculate_tco(years, e_price, e_elec_per_h, e_elec_cost, e_maint_yr, work_h_base)
    e_sub30_tco = calculate_tco(years, e_price_sub30, e_elec_per_h, e_elec_cost, e_maint_yr, work_h_base)
    e_heavy_tco = calculate_tco(years, e_price, e_elec_heavy, e_elec_cost, e_maint_yr, work_h_base)

    # Annual operating cost
    d_annual = d_fuel_per_h * d_fuel_cost * work_h_base + d_maint_yr
    e_annual = e_elec_per_h * e_elec_cost * work_h_base + e_maint_yr
    e_heavy_annual = e_elec_heavy * e_elec_cost * work_h_base + e_maint_yr

    # Continuous break-even years
    be_base = find_continuous_breakeven(d_price, d_annual, e_price, e_annual)
    be_sub30 = find_continuous_breakeven(d_price, d_annual, e_price_sub30, e_annual)
    be_heavy = find_continuous_breakeven(d_price, d_annual, e_price, e_heavy_annual)

    # Sensitivity: 500 h/yr and 2,500 KRW/L diesel
    d_annual_500 = d_fuel_per_h * d_fuel_cost * 500 + d_maint_yr
    e_annual_500 = e_elec_per_h * e_elec_cost * 500 + e_maint_yr
    be_500 = find_continuous_breakeven(d_price, d_annual_500, e_price, e_annual_500)

    d_annual_2500 = d_fuel_per_h * 2_500 * work_h_base + d_maint_yr
    be_2500 = find_continuous_breakeven(d_price, d_annual_2500, e_price, e_annual)

    # Cumulative CO2 (ton CO2)
    d_co2 = calculate_co2(years, d_fuel_per_h, d_ef, work_h_base)
    e_co2 = calculate_co2(years, e_elec_per_h, e_ef, work_h_base)
    e_heavy_co2 = calculate_co2(years, e_elec_heavy, e_ef, work_h_base)

    # Console report
    print("=== [Digital Agricultural Machinery Week 2] 10-Year TCO, Subsidy & CO2 ===")
    print(f"Base operating hours: {work_h_base:,} h/yr")
    print(f"Diesel 10-yr TCO: {d_tco[-1]:,.0f} KRW (Init {d_price:,.0f} + Energy {d_fuel_per_h*d_fuel_cost*work_h_base*years:,.0f} + Maint {d_maint_yr*years:,.0f})")
    print(f"Electric (No subsidy, 20 kWh/h) 10-yr TCO: {e_tco[-1]:,.0f} KRW (Savings {d_tco[-1]-e_tco[-1]:,.0f} KRW, BE {be_base:.2f} yr)")
    print(f"Electric (30% subsidy, 84M KRW) 10-yr TCO: {e_sub30_tco[-1]:,.0f} KRW (Savings {d_tco[-1]-e_sub30_tco[-1]:,.0f} KRW, BE {be_sub30:.2f} yr)")
    print(f"Electric (Heavy 40 kWh/h) 10-yr TCO: {e_heavy_tco[-1]:,.0f} KRW (Savings {d_tco[-1]-e_heavy_tco[-1]:,.0f} KRW, BE {be_heavy:.2f} yr)")
    print(f"Sensitivity - 500 h/yr: Diesel {d_price+d_annual_500*years:,.0f} vs Electric {e_price+e_annual_500*years:,.0f} KRW (BE {be_500:.2f} yr)")
    print(f"Sensitivity - Diesel 2,500 KRW/L (1,000 h/yr): Diesel {d_price+d_annual_2500*years:,.0f} KRW (BE {be_2500:.2f} yr)")
    print(f"10-yr CO2 - Diesel: {d_co2[-1]:.1f} t, Electric (20 kWh/h): {e_co2[-1]:.1f} t ({(1-e_co2[-1]/d_co2[-1])*100:.1f}% reduction)")
    print(f"10-yr CO2 - Electric (40 kWh/h): {e_heavy_co2[-1]:.1f} t ({(1-e_heavy_co2[-1]/d_co2[-1])*100:.1f}% reduction)")

    # 2x2 180-dpi pure-white figure
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2), dpi=180)
    fig.patch.set_facecolor("#FFFFFF")
    fig.suptitle(
        "100 HP Diesel vs Electric Tractor: 10-Year TCO, Subsidy Break-even & CO₂",
        fontsize=14.8,
        fontweight="bold",
        color=DARK_TEXT,
        y=0.97,
    )
    fig.text(
        0.5,
        0.935,
        "Ref. assumptions: 1,000 h/yr · Diesel 1,800 KRW/L (15 L/h) · Power 200 KRW/kWh (20/40 kWh/h) · EF: 2.58 kg/L, 0.459 kg/kWh",
        ha="center",
        fontsize=9.3,
        color="#555555",
    )

    def style_ax(ax, title, xlabel, ylabel):
        ax.set_facecolor("#FFFFFF")
        ax.set_title(title, fontsize=11.2, fontweight="bold", color=DARK_TEXT, pad=10)
        ax.set_xlabel(xlabel, fontsize=9.8, color=DARK_TEXT)
        ax.set_ylabel(ylabel, fontsize=9.8, color=DARK_TEXT)
        ax.grid(True, linestyle="--", linewidth=0.7, color=GRID_GRAY, alpha=0.9)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#AAAAAA")
        ax.spines["bottom"].set_color("#AAAAAA")
        ax.tick_params(colors=DARK_TEXT, labelsize=9)

    # (a) Cumulative TCO
    ax = axes[0, 0]
    style_ax(ax, "(a) 10-Year Cumulative TCO (1,000 h/yr)", "Years of Operation", "Cumulative Cost (M KRW)")
    ax.plot(timeline_ext, np.insert(d_tco, 0, d_price) / 1e6, color=DIESEL_RED, marker="o", linewidth=2.2, label="Diesel (15 L/h)")
    ax.plot(timeline_ext, np.insert(e_tco, 0, e_price) / 1e6, color=JBNU_BLUE, marker="s", linewidth=2.2, label="Electric, no subsidy (20 kWh/h)")
    ax.plot(timeline_ext, np.insert(e_sub30_tco, 0, e_price_sub30) / 1e6, color=SUBSIDY_TEAL, marker="^", linewidth=2.0, linestyle="--", label="Electric, 30% subsidy (20 kWh/h)")
    ax.plot(timeline_ext, np.insert(e_heavy_tco, 0, e_price) / 1e6, color=HEAVY_AMBER, marker="d", linewidth=1.8, linestyle=":", label="Electric, heavy load (40 kWh/h)")
    be_y = (d_price + d_annual * be_base) / 1e6
    ax.scatter([be_base], [be_y], color=DARK_TEXT, zorder=6, s=55)
    ax.annotate(
        f"Break-even\n{be_base:.2f} yr ({be_y:.0f}M)",
        xy=(be_base, be_y),
        xytext=(be_base + 1.15, be_y + 125),
        fontsize=8.3,
        color=DARK_TEXT,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFFFFF", edgecolor="#BBBBBB", alpha=0.95),
        arrowprops=dict(arrowstyle="->", color="#444444", lw=1.0),
    )
    ax.set_xlim(0, 10.3)
    ax.set_ylim(50, 410)
    ax.legend(loc="upper left", fontsize=8.1, frameon=True, facecolor="#FFFFFF", edgecolor="#DDDDDD")

    # (b) Subsidy sensitivity
    ax = axes[0, 1]
    style_ax(ax, "(b) Break-even Year vs Purchase Subsidy", "Purchase Subsidy Rate (%)", "Break-even Year (yr)")
    sub_rates = np.linspace(0, 40, 41)
    be_curve_1000 = [find_continuous_breakeven(d_price, d_annual, e_price * (1 - r / 100), e_annual) for r in sub_rates]
    be_curve_500 = [find_continuous_breakeven(d_price, d_annual_500, e_price * (1 - r / 100), e_annual_500) for r in sub_rates]
    be_curve_heavy = [find_continuous_breakeven(d_price, d_annual, e_price * (1 - r / 100), e_heavy_annual) for r in sub_rates]
    ax.plot(sub_rates, be_curve_500, color=DIESEL_RED, linewidth=2.2, label="500 h/yr (20 kWh/h)")
    ax.plot(sub_rates, be_curve_heavy, color=HEAVY_AMBER, linewidth=2.0, linestyle="--", label="1,000 h/yr (heavy 40 kWh/h)")
    ax.plot(sub_rates, be_curve_1000, color=JBNU_BLUE, linewidth=2.2, label="1,000 h/yr (20 kWh/h)")
    ax.axhline(1.0, color="#888888", linestyle=":", linewidth=1.0)
    ax.text(1.0, 1.12, "1-yr ref.", fontsize=8, color="#666666")
    ax.axvline(30.0, color=SUBSIDY_TEAL, linestyle=":", linewidth=1.2)
    ax.text(29.3, 1.95, "30% subsidy", fontsize=8.2, color=SUBSIDY_TEAL, ha="right", bbox=dict(boxstyle="round,pad=0.15", facecolor="#FFFFFF", edgecolor="none", alpha=0.85))
    ax.set_xlim(0, 40)
    ax.set_ylim(0, 3.6)
    ax.legend(loc="upper right", fontsize=8.1, frameon=True, facecolor="#FFFFFF", edgecolor="#DDDDDD")

    # (c) Cost breakdown
    ax = axes[1, 0]
    style_ax(ax, "(c) 10-Year Cost Breakdown (1,000 h/yr)", "Scenario", "Cost (M KRW)")
    labels = ["Diesel\n(15 L/h)", "Electric\n(20 kWh/h)", "Elec. +30% Sub.\n(20 kWh/h)", "Electric Heavy\n(40 kWh/h)"]
    x = np.arange(len(labels))
    init_vals = np.array([d_price, e_price, e_price_sub30, e_price]) / 1e6
    energy_vals = np.array([
        d_fuel_per_h * d_fuel_cost * work_h_base * years,
        e_elec_per_h * e_elec_cost * work_h_base * years,
        e_elec_per_h * e_elec_cost * work_h_base * years,
        e_elec_heavy * e_elec_cost * work_h_base * years,
    ]) / 1e6
    maint_vals = np.array([d_maint_yr * years, e_maint_yr * years, e_maint_yr * years, e_maint_yr * years]) / 1e6

    w = 0.56
    ax.bar(x, init_vals, w, color="#4A5568", label="Initial Purchase")
    ax.bar(x, energy_vals, w, bottom=init_vals, color=JBNU_BLUE, label="10-yr Energy")
    ax.bar(x, maint_vals, w, bottom=init_vals + energy_vals, color=SUBSIDY_TEAL, label="10-yr Maintenance")
    totals = init_vals + energy_vals + maint_vals
    for xi, tot in zip(x, totals):
        ax.text(xi, tot + 8, f"{tot:.0f}M", ha="center", va="bottom", fontsize=9, fontweight="bold", color=DARK_TEXT)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylim(0, 430)
    ax.legend(loc="upper right", fontsize=8.1, frameon=True, facecolor="#FFFFFF", edgecolor="#DDDDDD")

    # (d) Cumulative CO2
    ax = axes[1, 1]
    style_ax(ax, "(d) 10-Year Cumulative Operational CO₂ (1,000 h/yr)", "Years of Operation", "Cumulative Emissions (t CO₂)")
    ax.plot(timeline_ext, np.insert(d_co2, 0, 0), color=DIESEL_RED, marker="o", linewidth=2.2, label="Diesel (2.58 kg/L)")
    ax.plot(timeline_ext, np.insert(e_heavy_co2, 0, 0), color=HEAVY_AMBER, marker="d", linewidth=2.0, linestyle="--", label="Electric heavy 40 kWh/h")
    ax.plot(timeline_ext, np.insert(e_co2, 0, 0), color=JBNU_BLUE, marker="s", linewidth=2.2, label="Electric base 20 kWh/h")
    ax.fill_between(timeline_ext, np.insert(e_co2, 0, 0), np.insert(d_co2, 0, 0), color=JBNU_BLUE, alpha=0.08)
    ax.text(10.22, d_co2[-1], f"{d_co2[-1]:.1f} t", va="center", fontsize=8.5, fontweight="bold", color=DIESEL_RED)
    ax.text(10.22, e_heavy_co2[-1], f"{e_heavy_co2[-1]:.1f} t", va="center", fontsize=8.5, fontweight="bold", color=HEAVY_AMBER)
    ax.text(10.22, e_co2[-1], f"{e_co2[-1]:.1f} t", va="center", fontsize=8.5, fontweight="bold", color=JBNU_BLUE)
    ax.text(
        7.0,
        195,
        f"Base 10-yr cut\n-{(d_co2[-1] - e_co2[-1]):.1f} t (-{(1 - e_co2[-1] / d_co2[-1]) * 100:.1f}%)",
        fontsize=8.5,
        color=JBNU_BLUE,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#FFFFFF", edgecolor=JBNU_BLUE, alpha=0.95),
    )
    ax.set_xlim(0, 11.7)
    ax.set_ylim(0, 440)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(100))
    ax.legend(loc="upper left", fontsize=8.1, frameon=True, facecolor="#FFFFFF", edgecolor="#DDDDDD")

    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.92])
    out_path = Path(__file__).resolve().parent / "step1_tco_result.png"
    fig.savefig(out_path, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"[Saved] {out_path}")


if __name__ == "__main__":
    run_simulation()
