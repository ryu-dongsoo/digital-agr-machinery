"""
Introduction to Digital Agricultural Machinery (Spring 2027)
Week 1 Lab 02: Automated Cross-Check of 5 Common Generative AI Unit/Formula Errors
Author: Dongsoo Ryu · Dept. of Biosystems Machinery Engineering, JBNU (ryudongsoo@jbnu.ac.kr)
Repository: https://github.com/ryu-dongsoo/digital-agr-machinery
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"


def build_cases() -> list[dict]:
    """Define 5 common AI unit/formula mistakes in agricultural machinery."""
    w_m, v_kmh, e_f = 2.4, 4.5, 0.75
    c_t_true = 0.1 * w_m * v_kmh
    power_kw, rpm = 75.0, 1500.0
    torque_true = (60.0 * power_kw * 1000.0) / (2.0 * np.pi * rpm)

    cases = [
        {
            "id": "Case 1",
            "topic": "C_t coef (0.1 omitted)",
            "ai_val": w_m * v_kmh,
            "ref_val": c_t_true,
            "unit": "ha/h",
            "cause": "Omitted 0.1 factor (m·km/h → ha/h)",
        },
        {
            "id": "Case 2",
            "topic": "C_e efficiency (divided)",
            "ai_val": c_t_true / e_f,
            "ref_val": c_t_true * e_f,
            "unit": "ha/h",
            "cause": "Divided by E_f (0.75) instead of ×",
        },
        {
            "id": "Case 3",
            "topic": "Area conversion (1 ha)",
            "ai_val": 1000.0,
            "ref_val": 10000.0,
            "unit": "m²",
            "cause": "Confused 1 ha (10,000 m²) w/ 10 a",
        },
        {
            "id": "Case 4",
            "topic": "Speed (4.5 km/h to m/s)",
            "ai_val": 4.5 * 3.6,
            "ref_val": 4.5 / 3.6,
            "unit": "m/s",
            "cause": "Multiplied by 3.6 instead of ÷3.6",
        },
        {
            "id": "Case 5",
            "topic": "Torque (75 kW, 1500 rpm)",
            "ai_val": 716.2 * power_kw / rpm,
            "ref_val": torque_true,
            "unit": "N·m",
            "cause": "Mixed legacy PS-kgf·m const. 716.2",
        },
    ]

    for c in cases:
        ratio = c["ai_val"] / c["ref_val"]
        pct_err = (c["ai_val"] - c["ref_val"]) / c["ref_val"] * 100.0
        c["ratio"] = ratio
        c["pct_err"] = pct_err
        c["passed"] = abs(pct_err) <= 1.0  # Tolerance ±1.0%
    return cases


def print_report(cases: list[dict]) -> None:
    print("=" * 94)
    print("Week 1 Lab 02: Cross-Check Report of 5 Generative AI Unit/Formula Errors (tol. ±1.0%)")
    print("=" * 94)
    print(f"{'ID':<7} {'Item':<26} {'AI Value':>10} {'Ref Value':>10} {'Unit':<5} {'Error %':>10} {'Status':<6}")
    print("-" * 94)
    for c in cases:
        verdict = "PASS" if c["passed"] else "FAIL"
        print(
            f"{c['id']:<7} {c['topic']:<26} {c['ai_val']:>10.2f} {c['ref_val']:>10.2f} "
            f"{c['unit']:<5} {c['pct_err']:>+9.1f}% {verdict:<6}"
        )
    print("-" * 94)
    pass_cnt = sum(1 for c in cases if c["passed"])
    print(f"Summary: {pass_cnt} PASS / {len(cases) - pass_cnt} FAIL (verify all values against textbooks)")


def plot_report(cases: list[dict], output_path: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(13.5, 5.5), dpi=300, gridspec_kw={"width_ratios": [1.08, 1.12]}
    )
    fig.patch.set_facecolor("#FFFFFF")

    labels = [f"{c['id']}\n{c['topic']}" for c in cases][::-1]
    ratios = [c["ratio"] for c in cases][::-1]
    pct_errs = [c["pct_err"] for c in cases][::-1]
    y = np.arange(len(labels))

    colors = ["#C62828" if r > 1.0 else "#EF6C00" for r in ratios]
    for yi, r, pe, col in zip(y, ratios, pct_errs, colors):
        left = min(1.0, r)
        width = max(1.0, r) - left
        ax1.barh(yi, width, left=left, height=0.55, color=col, edgecolor="#263238", linewidth=0.6, alpha=0.9)
        if r >= 1.0:
            ax1.text(r * 1.13, yi, f"{r:.2f}× ({pe:+.1f}%)", va="center", ha="left", fontsize=8.3, fontweight="bold", color=col)
        else:
            ax1.text(r * 0.88, yi, f"{r:.3f}× ({pe:+.1f}%)", va="center", ha="right", fontsize=8.3, fontweight="bold", color=col)

    ax1.axvline(1.0, color="#0052A5", linestyle="--", linewidth=1.8, label="Exact Reference (1.0×)")
    ax1.set_xscale("log")
    ax1.set_xlim(0.003, 280.0)
    ax1.set_xticks([0.01, 0.1, 1.0, 10.0, 100.0])
    ax1.set_xticklabels(["0.01×", "0.1×", "1×", "10×", "100×"], fontsize=9.0, color="#263238")
    ax1.xaxis.set_minor_formatter(plt.NullFormatter())
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=8.5, fontweight="bold", color="#263238")
    ax1.set_xlabel("AI Output / Textbook Reference Ratio (log scale)", fontsize=9.8, fontweight="bold", color="#263238")
    ax1.set_title("AI Error Ratio (Red: Over / Orange: Under)", fontsize=11.0, fontweight="bold", color="#0052A5", pad=12)
    ax1.grid(axis="x", linestyle="--", alpha=0.45, color="#B0BEC5")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower right", frameon=True, facecolor="#FFFFFF", edgecolor="#CFD8DC", fontsize=8.5)

    # Right panel: Verification summary table
    ax2.axis("off")
    ax2.set_title("Cross-Check Summary Table (Tolerance ±1.0%)", fontsize=11.0, fontweight="bold", color="#0052A5", pad=12)

    col_labels = ["ID", "AI Claim", "Ref. Value", "Primary Root Cause"]
    cell_text = [
        [c["id"], f"{c['ai_val']:,.2f} {c['unit']}", f"{c['ref_val']:,.2f} {c['unit']}", c["cause"]]
        for c in cases
    ]
    tbl = ax2.table(
        cellText=cell_text,
        colLabels=col_labels,
        cellLoc="center",
        loc="center",
        colWidths=[0.11, 0.21, 0.21, 0.47],
        bbox=[0.0, 0.14, 1.0, 0.78],
    )
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(7.9)

    for (row_idx, col_idx), cell in tbl.get_celld().items():
        cell.set_edgecolor("#CFD8DC")
        if row_idx == 0:
            cell.set_facecolor("#0052A5")
            cell.set_text_props(color="#FFFFFF", fontweight="bold")
        else:
            cell.set_facecolor("#FFFFFF" if row_idx % 2 == 1 else "#F4F7FB")
            cell.set_text_props(color="#263238")
            if col_idx == 1:
                cell.set_text_props(color="#C62828", fontweight="bold")
            elif col_idx == 2:
                cell.set_text_props(color="#0052A5", fontweight="bold")
            elif col_idx == 3:
                cell.set_text_props(ha="left")

    ax2.text(
        0.5,
        0.04,
        "Result: 5 / 5 FAIL → Verify all formulas & units by hand, Python, and textbook",
        ha="center",
        va="center",
        fontsize=7.9,
        fontweight="bold",
        color="#1A237E",
        bbox=dict(boxstyle="round,pad=0.35", fc="#EEF4FB", ec="#0052A5", lw=0.9),
    )

    fig.suptitle("Introduction to Digital Agricultural Machinery · Week 1 Lab 02: AI Fact-Check", fontsize=12.8, fontweight="bold", color="#1A237E", y=0.98)
    fig.tight_layout(rect=[0, 0.02, 1, 0.93])
    fig.savefig(output_path, dpi=300, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"[Saved] {output_path}")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "lab02_ai_factcheck.png"
    items = build_cases()
    print_report(items)
    plot_report(items, out)
