"""
디지털농업기계개론 (2027-1) - 2주차 실습
100마력급 디젤 vs 전기 트랙터 10년 총소유비용(TCO)·보조금·탄소배출 분석
작성자: 유동수 · 전북대학교 생물산업기계공학과 (ryudongsoo@jbnu.ac.kr)
"""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

# 한글 폰트 및 순백 배경 표준 설정
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"
plt.rcParams["savefig.facecolor"] = "#FFFFFF"

# 표준 색상 체계 (JBNU Blue 강조 + 고대비 공학 팔레트)
JBNU_BLUE = "#0052A5"
DIESEL_RED = "#C0392B"
SUBSIDY_TEAL = "#0E8A7D"
HEAVY_AMBER = "#D97706"
DARK_TEXT = "#222222"
GRID_GRAY = "#D9E1E8"


def calculate_tco(years, price, energy_per_h, energy_cost, maintenance_yr, work_h_yr):
    """연도별 누적 총소유비용(TCO, 원) 배열 반환"""
    cumulative = price
    totals = []
    for _ in range(1, years + 1):
        annual_energy = energy_per_h * energy_cost * work_h_yr
        cumulative += annual_energy + maintenance_yr
        totals.append(cumulative)
    return np.array(totals, dtype=float)


def calculate_co2(years, consumption_per_h, emission_factor, work_h_yr):
    """연도별 누적 운행 CO2 배출량(ton CO2) 배열 반환"""
    annual_ton = consumption_per_h * work_h_yr * emission_factor / 1000.0
    return np.array([annual_ton * y for y in range(1, years + 1)], dtype=float)


def find_continuous_breakeven(d_price, d_annual, e_price, e_annual):
    """연속 손익분기 연차(년) 계산 (역전 불가 시 None)"""
    diff_annual = d_annual - e_annual
    if diff_annual <= 0:
        return None
    val = (e_price - d_price) / diff_annual
    return max(0.0, val)


def run_simulation():
    years = 10
    timeline = np.arange(1, years + 1)
    timeline_ext = np.arange(0, years + 1)

    # 실습 기준 가정값 (100마력급 / 약 75 kW 트랙터 기준)
    work_h_base = 1000  # 연간 작업 시간 (h/yr)

    # 1. 디젤 트랙터 기준 가정 (예: LS MT7 100마력급 참고)
    d_price = 80_000_000       # 초기 구매가: 8,000만 원
    d_fuel_per_h = 15.0        # 연료 소모율: 15 L/h (중부하 작업 기준 가정)
    d_fuel_cost = 1_800        # 경유 단가: 1,800 원/L (면세유·시중가 비교용 기준)
    d_maint_yr = 2_000_000     # 연간 정비비: 200만 원 (오일·필터·요소수 등)
    d_ef = 2.58                # 경유 연소 배출계수: 2.58 kg CO2/L (IPCC/GIR 참고)

    # 2. 전기 트랙터 기준 가정 (예: Monarch MK-V급 동급 가정)
    e_price = 120_000_000      # 초기 구매가: 1억 2,000만 원
    e_elec_per_h = 20.0        # 기본 전력 소모율: 20 kWh/h (경·중부하 기준)
    e_elec_heavy = 40.0        # 등가 고부하 비교: 40 kWh/h (중부하 보정)
    e_elec_cost = 200          # 전력 단가: 200 원/kWh (농사용·일반 혼합 기준)
    e_maint_yr = 500_000       # 연간 정비비: 50만 원 (구동계 단순화)
    e_ef = 0.459               # 국내 전력 배출계수: 0.459 kg CO2/kWh (GIR 참고)

    subsidy_rate = 0.30
    e_price_sub30 = e_price * (1.0 - subsidy_rate)  # 8,400만 원

    # 누적 TCO 계산 (단위: 원)
    d_tco = calculate_tco(years, d_price, d_fuel_per_h, d_fuel_cost, d_maint_yr, work_h_base)
    e_tco = calculate_tco(years, e_price, e_elec_per_h, e_elec_cost, e_maint_yr, work_h_base)
    e_sub30_tco = calculate_tco(years, e_price_sub30, e_elec_per_h, e_elec_cost, e_maint_yr, work_h_base)
    e_heavy_tco = calculate_tco(years, e_price, e_elec_heavy, e_elec_cost, e_maint_yr, work_h_base)

    # 연간 운영비 계산
    d_annual = d_fuel_per_h * d_fuel_cost * work_h_base + d_maint_yr
    e_annual = e_elec_per_h * e_elec_cost * work_h_base + e_maint_yr
    e_heavy_annual = e_elec_heavy * e_elec_cost * work_h_base + e_maint_yr

    # 연속 손익분기 연차
    be_base = find_continuous_breakeven(d_price, d_annual, e_price, e_annual)
    be_sub30 = find_continuous_breakeven(d_price, d_annual, e_price_sub30, e_annual)
    be_heavy = find_continuous_breakeven(d_price, d_annual, e_price, e_heavy_annual)

    # 500 h/yr 및 경유 2,500원/L 민감도
    d_annual_500 = d_fuel_per_h * d_fuel_cost * 500 + d_maint_yr
    e_annual_500 = e_elec_per_h * e_elec_cost * 500 + e_maint_yr
    be_500 = find_continuous_breakeven(d_price, d_annual_500, e_price, e_annual_500)

    d_annual_2500 = d_fuel_per_h * 2_500 * work_h_base + d_maint_yr
    be_2500 = find_continuous_breakeven(d_price, d_annual_2500, e_price, e_annual)

    # CO2 누적 배출량 계산 (단위: ton CO2)
    d_co2 = calculate_co2(years, d_fuel_per_h, d_ef, work_h_base)
    e_co2 = calculate_co2(years, e_elec_per_h, e_ef, work_h_base)
    e_heavy_co2 = calculate_co2(years, e_elec_heavy, e_ef, work_h_base)

    # 콘솔 요약 리포트 출력
    print("=== [디지털농업기계개론 2주차] 10년 TCO·보조금·탄소배출 분석 ===")
    print(f"연간 가동 시간(기준): {work_h_base:,} h/yr")
    print(f"디젤 10년 TCO: {d_tco[-1]:,.0f} 원 (초기 {d_price:,.0f} + 에너지 {d_fuel_per_h*d_fuel_cost*work_h_base*years:,.0f} + 정비 {d_maint_yr*years:,.0f})")
    print(f"전기(무보조, 20 kWh/h) 10년 TCO: {e_tco[-1]:,.0f} 원 (절감액 {d_tco[-1]-e_tco[-1]:,.0f} 원, 손익분기 {be_base:.2f}년)")
    print(f"전기(30% 보조, 8,400만 원) 10년 TCO: {e_sub30_tco[-1]:,.0f} 원 (절감액 {d_tco[-1]-e_sub30_tco[-1]:,.0f} 원, 손익분기 {be_sub30:.2f}년)")
    print(f"전기(고부하 40 kWh/h) 10년 TCO: {e_heavy_tco[-1]:,.0f} 원 (절감액 {d_tco[-1]-e_heavy_tco[-1]:,.0f} 원, 손익분기 {be_heavy:.2f}년)")
    print(f"민감도 - 500 h/yr: 디젤 10년 {d_price+d_annual_500*years:,.0f} 원 vs 전기 {e_price+e_annual_500*years:,.0f} 원 (손익분기 {be_500:.2f}년)")
    print(f"민감도 - 경유 2,500원/L (1,000 h/yr): 디젤 10년 {d_price+d_annual_2500*years:,.0f} 원 (손익분기 {be_2500:.2f}년)")
    print(f"10년 운행 CO2 - 디젤: {d_co2[-1]:.1f} t, 전기(20 kWh/h): {e_co2[-1]:.1f} t ({(1-e_co2[-1]/d_co2[-1])*100:.1f}% 감축)")
    print(f"10년 운행 CO2 - 전기(40 kWh/h): {e_heavy_co2[-1]:.1f} t ({(1-e_heavy_co2[-1]/d_co2[-1])*100:.1f}% 감축)")

    # 2x2 고해상도 순백 시각화 생성
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2), dpi=180)
    fig.patch.set_facecolor("#FFFFFF")
    fig.suptitle(
        "100마력급 디젤 vs 전기 트랙터 10년 TCO · 보조금 손익분기 · 운행 CO₂ 비교",
        fontsize=15,
        fontweight="bold",
        color=DARK_TEXT,
        y=0.97,
    )
    fig.text(
        0.5,
        0.935,
        "기준 가정: 1,000 h/yr · 경유 1,800원/L (15 L/h) · 전력 200원/kWh (20/40 kWh/h) · 배출계수 2.58 kg/L, 0.459 kg/kWh",
        ha="center",
        fontsize=9.5,
        color="#555555",
    )

    def style_ax(ax, title, xlabel, ylabel):
        ax.set_facecolor("#FFFFFF")
        ax.set_title(title, fontsize=11.5, fontweight="bold", color=DARK_TEXT, pad=10)
        ax.set_xlabel(xlabel, fontsize=9.8, color=DARK_TEXT)
        ax.set_ylabel(ylabel, fontsize=9.8, color=DARK_TEXT)
        ax.grid(True, linestyle="--", linewidth=0.7, color=GRID_GRAY, alpha=0.9)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#AAAAAA")
        ax.spines["bottom"].set_color("#AAAAAA")
        ax.tick_params(colors=DARK_TEXT, labelsize=9)

    # (a) 10년 누적 TCO 곡선
    ax = axes[0, 0]
    style_ax(ax, "(a) 10년 누적 TCO 비교 (1,000 h/yr)", "운용 연차 (년)", "누적 비용 (백만 원)")
    ax.plot(timeline_ext, np.insert(d_tco, 0, d_price) / 1e6, color=DIESEL_RED, marker="o", linewidth=2.2, label="디젤 (15 L/h)")
    ax.plot(timeline_ext, np.insert(e_tco, 0, e_price) / 1e6, color=JBNU_BLUE, marker="s", linewidth=2.2, label="전기 무보조 (20 kWh/h)")
    ax.plot(timeline_ext, np.insert(e_sub30_tco, 0, e_price_sub30) / 1e6, color=SUBSIDY_TEAL, marker="^", linewidth=2.0, linestyle="--", label="전기 30% 보조 (20 kWh/h)")
    ax.plot(timeline_ext, np.insert(e_heavy_tco, 0, e_price) / 1e6, color=HEAVY_AMBER, marker="d", linewidth=1.8, linestyle=":", label="전기 고부하 (40 kWh/h)")
    be_y = (d_price + d_annual * be_base) / 1e6
    ax.scatter([be_base], [be_y], color=DARK_TEXT, zorder=6, s=55)
    ax.annotate(
        f"손익분기\n{be_base:.2f}년 ({be_y:.0f}M)",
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
    ax.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="#FFFFFF", edgecolor="#DDDDDD")

    # (b) 구매 보조금 비율별 손익분기 연차
    ax = axes[0, 1]
    style_ax(ax, "(b) 구매 보조금 비율별 손익분기 연차", "초기 구매가 보조율 (%)", "손익분기 도달 연차 (년)")
    sub_rates = np.linspace(0, 40, 41)
    be_curve_1000 = [find_continuous_breakeven(d_price, d_annual, e_price * (1 - r / 100), e_annual) for r in sub_rates]
    be_curve_500 = [find_continuous_breakeven(d_price, d_annual_500, e_price * (1 - r / 100), e_annual_500) for r in sub_rates]
    be_curve_heavy = [find_continuous_breakeven(d_price, d_annual, e_price * (1 - r / 100), e_heavy_annual) for r in sub_rates]
    ax.plot(sub_rates, be_curve_500, color=DIESEL_RED, linewidth=2.2, label="500 h/yr (20 kWh/h)")
    ax.plot(sub_rates, be_curve_heavy, color=HEAVY_AMBER, linewidth=2.0, linestyle="--", label="1,000 h/yr (고부하 40 kWh/h)")
    ax.plot(sub_rates, be_curve_1000, color=JBNU_BLUE, linewidth=2.2, label="1,000 h/yr (20 kWh/h)")
    ax.axhline(1.0, color="#888888", linestyle=":", linewidth=1.0)
    ax.text(1.0, 1.12, "1년 기준선", fontsize=8, color="#666666")
    ax.axvline(30.0, color=SUBSIDY_TEAL, linestyle=":", linewidth=1.2)
    ax.text(29.3, 1.95, "30% 보조", fontsize=8.2, color=SUBSIDY_TEAL, ha="right", bbox=dict(boxstyle="round,pad=0.15", facecolor="#FFFFFF", edgecolor="none", alpha=0.85))
    ax.set_xlim(0, 40)
    ax.set_ylim(0, 3.6)
    ax.legend(loc="upper right", fontsize=8.3, frameon=True, facecolor="#FFFFFF", edgecolor="#DDDDDD")

    # (c) 10년 누적 비용 구성 비교 (누적 막대)
    ax = axes[1, 0]
    style_ax(ax, "(c) 10년 총비용 항목별 구성 (1,000 h/yr)", "비교 시나리오", "비용 (백만 원)")
    labels = ["디젤\n(15 L/h)", "전기 무보조\n(20 kWh/h)", "전기 30% 보조\n(20 kWh/h)", "전기 고부하\n(40 kWh/h)"]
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
    ax.bar(x, init_vals, w, color="#4A5568", label="초기 구매가")
    ax.bar(x, energy_vals, w, bottom=init_vals, color=JBNU_BLUE, label="10년 에너지비")
    ax.bar(x, maint_vals, w, bottom=init_vals + energy_vals, color=SUBSIDY_TEAL, label="10년 정비비")
    totals = init_vals + energy_vals + maint_vals
    for xi, tot in zip(x, totals):
        ax.text(xi, tot + 8, f"{tot:.0f}M", ha="center", va="bottom", fontsize=9, fontweight="bold", color=DARK_TEXT)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.8)
    ax.set_ylim(0, 430)
    ax.legend(loc="upper right", fontsize=8.3, frameon=True, facecolor="#FFFFFF", edgecolor="#DDDDDD")

    # (d) 10년 누적 운행 CO2 배출량
    ax = axes[1, 1]
    style_ax(ax, "(d) 10년 누적 운행 CO₂ 배출량 (1,000 h/yr)", "운용 연차 (년)", "누적 배출량 (t CO₂)")
    ax.plot(timeline_ext, np.insert(d_co2, 0, 0), color=DIESEL_RED, marker="o", linewidth=2.2, label="디젤 (2.58 kg/L)")
    ax.plot(timeline_ext, np.insert(e_heavy_co2, 0, 0), color=HEAVY_AMBER, marker="d", linewidth=2.0, linestyle="--", label="전기 고부하 40 kWh/h")
    ax.plot(timeline_ext, np.insert(e_co2, 0, 0), color=JBNU_BLUE, marker="s", linewidth=2.2, label="전기 기준 20 kWh/h")
    ax.fill_between(timeline_ext, np.insert(e_co2, 0, 0), np.insert(d_co2, 0, 0), color=JBNU_BLUE, alpha=0.08)
    ax.text(10.22, d_co2[-1], f"{d_co2[-1]:.1f} t", va="center", fontsize=8.5, fontweight="bold", color=DIESEL_RED)
    ax.text(10.22, e_heavy_co2[-1], f"{e_heavy_co2[-1]:.1f} t", va="center", fontsize=8.5, fontweight="bold", color=HEAVY_AMBER)
    ax.text(10.22, e_co2[-1], f"{e_co2[-1]:.1f} t", va="center", fontsize=8.5, fontweight="bold", color=JBNU_BLUE)
    ax.text(
        7.0,
        195,
        f"기준 10년 감축\n-{(d_co2[-1] - e_co2[-1]):.1f} t (-{(1 - e_co2[-1] / d_co2[-1]) * 100:.1f}%)",
        fontsize=8.5,
        color=JBNU_BLUE,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#FFFFFF", edgecolor=JBNU_BLUE, alpha=0.95),
    )
    ax.set_xlim(0, 11.7)
    ax.set_ylim(0, 440)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(100))
    ax.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="#FFFFFF", edgecolor="#DDDDDD")

    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.92])
    out_path = Path(__file__).resolve().parent / "step1_tco_result.png"
    fig.savefig(out_path, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"[저장 완료] {out_path}")


if __name__ == "__main__":
    run_simulation()
