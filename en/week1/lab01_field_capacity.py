"""
Introduction to Digital Agricultural Machinery (Spring 2027)
Week 1 Lab 01: Field Capacity Calculation & Sensitivity Analysis
Author: Dongsoo Ryu · Dept. of Biosystems Machinery Engineering, JBNU (ryudongsoo@jbnu.ac.kr)
Repository: https://github.com/ryu-dongsoo/digital-agr-machinery
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Pure white background & clean font settings
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"


def theoretical_field_capacity(width_m: float, speed_kmh: float) -> float:
    """Theoretical field capacity C_t = 0.1 * W * v [ha/h]."""
    return 0.1 * width_m * speed_kmh


def effective_field_capacity(c_t: float, efficiency: float) -> float:
    """Effective field capacity C_e = C_t * E_f [ha/h]."""
    return c_t * efficiency


def run_analysis() -> list[dict]:
    machines = [
        {"name": "Tractor Rotary", "W": 2.4, "v": 4.5, "E_f": 0.75, "color": "#0052A5"},
        {"name": "Transplanter", "W": 1.8, "v": 3.6, "E_f": 0.70, "color": "#1E88E5"},
        {"name": "Combine", "W": 2.0, "v": 4.0, "E_f": 0.65, "color": "#00897B"},
    ]

    results = []
    print("=" * 80)
    print("Week 1 Lab 01: Agricultural Machinery Field Capacity Summary")
    print("=" * 80)
    print(
        f"{'Machine':<16} {'W(m)':>6} {'v(km/h)':>8} {'E_f':>6} "
        f"{'C_t(ha/h)':>10} {'C_e(ha/h)':>10} {'Time(h/ha)':>11} {'8h Area':>9}"
    )
    print("-" * 80)

    for m in machines:
        c_t = theoretical_field_capacity(m["W"], m["v"])
        c_e = effective_field_capacity(c_t, m["E_f"])
        hours_per_ha = 1.0 / c_e
        area_8h = c_e * 8.0
        row = {
            **m,
            "C_t": c_t,
            "C_e": c_e,
            "h_per_ha": hours_per_ha,
            "min_per_ha": hours_per_ha * 60.0,
            "area_8h": area_8h,
        }
        results.append(row)
        print(
            f"{m['name']:<16} {m['W']:>6.2f} {m['v']:>8.2f} {m['E_f']:>6.2f} "
            f"{c_t:>10.4f} {c_e:>10.4f} {hours_per_ha:>11.3f} {area_8h:>9.2f}"
        )

    print("-" * 80)
    print("Unit check: 1 ha = 10,000 m^2, 1 km = 1,000 m -> (m * 1,000 m/h) / 10,000 = 0.1")
    return results


def plot_results(results: list[dict], output_path: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.4), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    # Left panel: C_t vs C_e grouped bar chart
    names = [r["name"] for r in results]
    x = np.arange(len(names))
    bar_w = 0.34
    ct_vals = [r["C_t"] for r in results]
    ce_vals = [r["C_e"] for r in results]

    bars_ct = ax1.bar(x - bar_w / 2, ct_vals, width=bar_w, color="#90B4D9", edgecolor="#0052A5", linewidth=0.9, label="Theoretical C_t")
    bars_ce = ax1.bar(x + bar_w / 2, ce_vals, width=bar_w, color="#0052A5", edgecolor="#003974", linewidth=0.9, label="Effective C_e")

    for b in bars_ct:
        h = b.get_height()
        ax1.text(b.get_x() + b.get_width() / 2, h + 0.025, f"{h:.3f}", ha="center", va="bottom", fontsize=9.2, color="#263238", fontweight="bold")
    for b, r in zip(bars_ce, results):
        h = b.get_height()
        ax1.text(b.get_x() + b.get_width() / 2, h + 0.025, f"{h:.3f}", ha="center", va="bottom", fontsize=9.2, color="#003974", fontweight="bold")
        ax1.text(b.get_x() + b.get_width() / 2, h * 0.45, f"E_f\n{r['E_f']:.2f}", ha="center", va="center", fontsize=8.5, color="#FFFFFF", fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontsize=10.2, fontweight="bold", color="#263238")
    ax1.set_ylabel("Field Capacity (ha/h)", fontsize=10.5, fontweight="bold", color="#263238")
    ax1.set_ylim(0, 1.32)
    ax1.set_title("Theoretical (C_t) vs Effective Capacity (C_e)", fontsize=11.3, fontweight="bold", color="#0052A5", pad=12)
    ax1.grid(axis="y", linestyle="--", alpha=0.45, color="#B0BEC5")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor="#CFD8DC", fontsize=9.2)

    # Right panel: Sensitivity of C_e vs working speed v
    v_grid = np.linspace(2.0, 8.0, 100)
    styles = [
        {"linestyle": "-", "offset": (-6, 11), "ha": "center"},
        {"linestyle": "-.", "offset": (12, -16), "ha": "left"},
        {"linestyle": "--", "offset": (12, 8), "ha": "left"},
    ]

    for r, st in zip(results, styles):
        ce_curve = 0.1 * r["W"] * v_grid * r["E_f"]
        label = f"{r['name']} (W={r['W']:.1f}m, E_f={r['E_f']:.2f})"
        ax2.plot(v_grid, ce_curve, color=r["color"], linestyle=st["linestyle"], linewidth=2.2, label=label)
        ax2.scatter([r["v"]], [r["C_e"]], color=r["color"], s=70, zorder=5, edgecolors="#FFFFFF", linewidth=1.2)
        ax2.annotate(
            f"({r['v']:.1f}, {r['C_e']:.2f})",
            xy=(r["v"], r["C_e"]),
            xytext=st["offset"],
            textcoords="offset points",
            fontsize=8.6,
            fontweight="bold",
            color=r["color"],
            ha=st["ha"],
            bbox=dict(boxstyle="round,pad=0.2", fc="#FFFFFF", ec=r["color"], lw=0.7, alpha=0.95),
        )

    ax2.set_xlabel("Working Speed v (km/h)", fontsize=10.5, fontweight="bold", color="#263238")
    ax2.set_ylabel("Effective Capacity C_e (ha/h)", fontsize=10.5, fontweight="bold", color="#263238")
    ax2.set_xlim(2.0, 8.0)
    ax2.set_ylim(0.15, 1.58)
    ax2.set_title("Sensitivity of C_e to Width (W) and Speed (v)", fontsize=11.3, fontweight="bold", color="#0052A5", pad=12)
    ax2.grid(True, linestyle="--", alpha=0.45, color="#B0BEC5")
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper left", frameon=True, facecolor="#FFFFFF", edgecolor="#CFD8DC", fontsize=8.8)

    fig.suptitle("Introduction to Digital Agricultural Machinery · Week 1 Lab 01: Field Capacity", fontsize=13.0, fontweight="bold", color="#1A237E", y=0.98)
    fig.tight_layout(rect=[0, 0.02, 1, 0.93])
    fig.savefig(output_path, dpi=300, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"[Saved] {output_path}")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "lab01_field_capacity.png"
    rows = run_analysis()
    plot_results(rows, out)
