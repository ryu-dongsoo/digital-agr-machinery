"""
디지털농업기계개론 (2027-1) 1주차 실습 02: 생성형 AI 단위·수식 오류 교차검증
작성: 유동수 · 전북대학교 생물산업기계공학과 (ryudongsoo@jbnu.ac.kr)
저장소: https://github.com/ryu-dongsoo/digital-agr-machinery
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "#FFFFFF"
plt.rcParams["axes.facecolor"] = "#FFFFFF"


def build_cases() -> list[dict]:
    """생성형 AI에서 자주 발생하는 농업기계 단위·수식 오류 5건 정의."""
    w_m, v_kmh, e_f = 2.4, 4.5, 0.75
    c_t_true = 0.1 * w_m * v_kmh
    power_kw, rpm = 75.0, 1500.0
    torque_true = (60.0 * power_kw * 1000.0) / (2.0 * np.pi * rpm)

    cases = [
        {
            "id": "사례 1",
            "topic": "C_t 단위 계수 (0.1 누락)",
            "ai_val": w_m * v_kmh,
            "ref_val": c_t_true,
            "unit": "ha/h",
            "cause": "m·km/h → ha/h 환산계수 0.1 누락",
        },
        {
            "id": "사례 2",
            "topic": "C_e 효율 연산 (나눗셈 오류)",
            "ai_val": c_t_true / e_f,
            "ref_val": c_t_true * e_f,
            "unit": "ha/h",
            "cause": "E_f(0.75) 곱셈 대신 나눗셈 적용",
        },
        {
            "id": "사례 3",
            "topic": "면적 환산 (1 ha → m²)",
            "ai_val": 1000.0,
            "ref_val": 10000.0,
            "unit": "m²",
            "cause": "1 ha(10,000 m²)와 10 a 혼동",
        },
        {
            "id": "사례 4",
            "topic": "속도 환산 (4.5 km/h → m/s)",
            "ai_val": 4.5 * 3.6,
            "ref_val": 4.5 / 3.6,
            "unit": "m/s",
            "cause": "÷3.6 대신 ×3.6 역연산 적용",
        },
        {
            "id": "사례 5",
            "topic": "토크 상수 (75 kW, 1,500 rpm)",
            "ai_val": 716.2 * power_kw / rpm,
            "ref_val": torque_true,
            "unit": "N·m",
            "cause": "구단위 PS·kgf·m 상수(716.2) 혼용",
        },
    ]

    for c in cases:
        ratio = c["ai_val"] / c["ref_val"]
        pct_err = (c["ai_val"] - c["ref_val"]) / c["ref_val"] * 100.0
        c["ratio"] = ratio
        c["pct_err"] = pct_err
        c["passed"] = abs(pct_err) <= 1.0  # 허용 오차 ±1.0%
    return cases


def print_report(cases: list[dict]) -> None:
    print("=" * 94)
    print("1주차 실습 02: 생성형 AI 단위·수식 오류 5건 교차검증 리포트 (허용 오차 ±1.0%)")
    print("=" * 94)
    print(f"{'구분':<6} {'점검 항목':<26} {'AI 출력':>10} {'정답':>10} {'단위':<5} {'오차율':>10} {'판정':<6}")
    print("-" * 94)
    for c in cases:
        verdict = "PASS" if c["passed"] else "FAIL"
        print(
            f"{c['id']:<6} {c['topic']:<26} {c['ai_val']:>10.2f} {c['ref_val']:>10.2f} "
            f"{c['unit']:<5} {c['pct_err']:>+9.1f}% {verdict:<6}"
        )
    print("-" * 94)
    pass_cnt = sum(1 for c in cases if c["passed"])
    print(f"검증 요약: 통과 {pass_cnt}건 / 불합격 {len(cases) - pass_cnt}건 (전 항목 원전·단위 대조 필수)")


def plot_report(cases: list[dict], output_path: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(13.2, 5.5), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]}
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
            ax1.text(r * 1.13, yi, f"{r:.2f}배 ({pe:+.1f}%)", va="center", ha="left", fontsize=8.4, fontweight="bold", color=col)
        else:
            ax1.text(r * 0.88, yi, f"{r:.3f}배 ({pe:+.1f}%)", va="center", ha="right", fontsize=8.4, fontweight="bold", color=col)

    ax1.axvline(1.0, color="#0052A5", linestyle="--", linewidth=1.8, label="정답 기준선 (1.0배)")
    ax1.set_xscale("log")
    ax1.set_xlim(0.0035, 220.0)
    ax1.set_xticks([0.01, 0.1, 1.0, 10.0, 100.0])
    ax1.set_xticklabels(["0.01배", "0.1배", "1배", "10배", "100배"], fontsize=9.0, color="#263238")
    ax1.xaxis.set_minor_formatter(plt.NullFormatter())
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=8.8, fontweight="bold", color="#263238")
    ax1.set_xlabel("AI 출력값 / 교재 정답값 배율 (로그 척도)", fontsize=10.0, fontweight="bold", color="#263238")
    ax1.set_title("AI 오류 배율 비교 (과대: 적색 / 과소: 주황)", fontsize=11.0, fontweight="bold", color="#0052A5", pad=12)
    ax1.grid(axis="x", linestyle="--", alpha=0.45, color="#B0BEC5")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower right", frameon=True, facecolor="#FFFFFF", edgecolor="#CFD8DC", fontsize=8.6)

    # 우측 패널: 정량 교차검증 표
    ax2.axis("off")
    ax2.set_title("교차검증 요약표 (허용 오차 ±1.0%)", fontsize=11.0, fontweight="bold", color="#0052A5", pad=12)

    col_labels = ["사례", "AI 출력", "교재 정답", "오류 원인 핵심"]
    cell_text = [
        [c["id"], f"{c['ai_val']:,.2f} {c['unit']}", f"{c['ref_val']:,.2f} {c['unit']}", c["cause"]]
        for c in cases
    ]
    tbl = ax2.table(
        cellText=cell_text,
        colLabels=col_labels,
        cellLoc="center",
        loc="center",
        colWidths=[0.12, 0.21, 0.22, 0.45],
        bbox=[0.0, 0.14, 1.0, 0.78],
    )
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.3)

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
        "판정: 5건 모두 FAIL → 공학 수식·단위는 반드시 손계산·Python·교재로 대조 검증",
        ha="center",
        va="center",
        fontsize=8.6,
        fontweight="bold",
        color="#1A237E",
        bbox=dict(boxstyle="round,pad=0.35", fc="#EEF4FB", ec="#0052A5", lw=0.9),
    )

    fig.suptitle("디지털농업기계개론 1주차 실습 02 · 생성형 AI 단위·수식 오류 교차검증", fontsize=13.0, fontweight="bold", color="#1A237E", y=0.98)
    fig.tight_layout(rect=[0, 0.02, 1, 0.93])
    fig.savefig(output_path, dpi=300, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"[저장 완료] {output_path}")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "lab02_ai_factcheck.png"
    items = build_cases()
    print_report(items)
    plot_report(items, out)
