"""
디지털농업기계개론 (2027-1) 1주차 실습 01: 포장작업능률 계산 및 민감도 분석
작성: 유동수 · 전북대학교 생물산업기계공학과 (ryudongsoo@jbnu.ac.kr)
저장소: https://github.com/ryu-dongsoo/digital-agr-machinery
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# 한글 폰트 및 순백 배경 설정
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"


def theoretical_field_capacity(width_m: float, speed_kmh: float) -> float:
    """이론작업능률 C_t = 0.1 * W * v [ha/h]."""
    return 0.1 * width_m * speed_kmh


def effective_field_capacity(c_t: float, efficiency: float) -> float:
    """포장작업능률 C_e = C_t * E_f [ha/h]."""
    return c_t * efficiency


def run_analysis() -> list[dict]:
    machines = [
        {"name": "트랙터 로터리", "W": 2.4, "v": 4.5, "E_f": 0.75, "color": "#0052A5"},
        {"name": "이앙기", "W": 1.8, "v": 3.6, "E_f": 0.70, "color": "#1E88E5"},
        {"name": "콤바인", "W": 2.0, "v": 4.0, "E_f": 0.65, "color": "#00897B"},
    ]

    results = []
    print("=" * 78)
    print("1주차 실습 01: 주요 농기계 작업능률 계산 결과 (정창주 외 『농업기계학』)")
    print("=" * 78)
    print(
        f"{'기종':<12} {'W(m)':>6} {'v(km/h)':>8} {'E_f':>6} "
        f"{'C_t(ha/h)':>10} {'C_e(ha/h)':>10} {'소요(h/ha)':>11} {'8h면적(ha)':>10}"
    )
    print("-" * 78)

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
            f"{m['name']:<12} {m['W']:>6.2f} {m['v']:>8.2f} {m['E_f']:>6.2f} "
            f"{c_t:>10.4f} {c_e:>10.4f} {hours_per_ha:>11.3f} {area_8h:>10.2f}"
        )

    print("-" * 78)
    print("단위 검산: 1 ha = 10,000 m^2, 1 km = 1,000 m -> (m * 1,000 m/h) / 10,000 = 0.1")
    return results


def plot_results(results: list[dict], output_path: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.4), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    # 좌측 패널: 기종별 C_t vs C_e 비교
    names = [r["name"] for r in results]
    x = np.arange(len(names))
    bar_w = 0.34
    ct_vals = [r["C_t"] for r in results]
    ce_vals = [r["C_e"] for r in results]

    bars_ct = ax1.bar(x - bar_w / 2, ct_vals, width=bar_w, color="#90B4D9", edgecolor="#0052A5", linewidth=0.9, label="이론작업능률 C_t")
    bars_ce = ax1.bar(x + bar_w / 2, ce_vals, width=bar_w, color="#0052A5", edgecolor="#003974", linewidth=0.9, label="포장작업능률 C_e")

    for b in bars_ct:
        h = b.get_height()
        ax1.text(b.get_x() + b.get_width() / 2, h + 0.025, f"{h:.3f}", ha="center", va="bottom", fontsize=9.2, color="#263238", fontweight="bold")
    for b, r in zip(bars_ce, results):
        h = b.get_height()
        ax1.text(b.get_x() + b.get_width() / 2, h + 0.025, f"{h:.3f}", ha="center", va="bottom", fontsize=9.2, color="#003974", fontweight="bold")
        ax1.text(b.get_x() + b.get_width() / 2, h * 0.45, f"E_f\n{r['E_f']:.2f}", ha="center", va="center", fontsize=8.5, color="#FFFFFF", fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontsize=10.5, fontweight="bold", color="#263238")
    ax1.set_ylabel("작업능률 (ha/h)", fontsize=10.5, fontweight="bold", color="#263238")
    ax1.set_ylim(0, 1.32)
    ax1.set_title("기종별 이론(C_t)·포장작업능률(C_e) 비교", fontsize=11.5, fontweight="bold", color="#0052A5", pad=12)
    ax1.grid(axis="y", linestyle="--", alpha=0.45, color="#B0BEC5")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor="#CFD8DC", fontsize=9.2)

    # 우측 패널: 작업속도·작업폭 민감도 (C_e vs v)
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

    ax2.set_xlabel("작업속도 v (km/h)", fontsize=10.5, fontweight="bold", color="#263238")
    ax2.set_ylabel("포장작업능률 C_e (ha/h)", fontsize=10.5, fontweight="bold", color="#263238")
    ax2.set_xlim(2.0, 8.0)
    ax2.set_ylim(0.15, 1.58)
    ax2.set_title("작업폭(W)·작업속도(v)에 따른 C_e 민감도", fontsize=11.5, fontweight="bold", color="#0052A5", pad=12)
    ax2.grid(True, linestyle="--", alpha=0.45, color="#B0BEC5")
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper left", frameon=True, facecolor="#FFFFFF", edgecolor="#CFD8DC", fontsize=8.8)

    fig.suptitle("디지털농업기계개론 1주차 실습 01 · 포장작업능률 산출 및 민감도 분석", fontsize=13.2, fontweight="bold", color="#1A237E", y=0.98)
    fig.tight_layout(rect=[0, 0.02, 1, 0.93])
    fig.savefig(output_path, dpi=300, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"[저장 완료] {output_path}")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "lab01_field_capacity.png"
    rows = run_analysis()
    plot_results(rows, out)
