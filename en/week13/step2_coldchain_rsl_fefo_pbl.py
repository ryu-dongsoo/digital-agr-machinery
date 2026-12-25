# -*- coding: utf-8 -*-
"""
[Week 13 AIX-PBL Lab] Multi-Lot Cold-Chain Remaining Shelf-Life (RSL) Prediction & FEFO Dispatch
- Dataset: sample_coldchain_lots.csv (de-identified educational benchmark dataset, 4 lots x 120 hours)
- Model: Q10 thermal degradation + VPD moisture-loss factor + shock acceleration (>=3.0 g) penalty
- Benchmark: 1,000-lot vectorized batch inference latency (ms) for laptop CPU vs. shared GPU / Jetson comparison
"""

from __future__ import annotations

import csv
import math
import time
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def compute_vpd_kpa(temp_c: float, rh_pct: float) -> float:
    """Compute Vapor Pressure Deficit (VPD, kPa) via Tetens equation."""
    es = 0.61078 * math.exp((17.27 * temp_c) / (temp_c + 237.3))
    return es * (1.0 - rh_pct / 100.0)


def simulate_lot_rsl(
    records: list[dict],
    dt_hours: float = 6.0,
    ref_temp_c: float = 0.0,
    q10: float = 2.2,
    vpd_ref_kpa: float = 0.08,
    vpd_weight: float = 0.35,
    shock_threshold_g: float = 3.0,
    shock_penalty_days: float = 1.8,
) -> tuple[list[float], list[float], list[tuple[float, float]]]:
    """Return hourly RSL trajectory and shock event coordinates for one fruit lot."""
    hours: list[float] = []
    rsl_trace: list[float] = []
    shock_markers: list[tuple[float, float]] = []

    rsl = float(records[0]["initial_rsl_days"])
    for idx, rec in enumerate(records):
        h = float(rec["elapsed_h"])
        t = float(rec["temp_c"])
        rh = float(rec["rh_pct"])
        g = float(rec["peak_accel_g"])

        if idx > 0:
            q10_mult = q10 ** ((t - ref_temp_c) / 10.0)
            vpd = compute_vpd_kpa(t, rh)
            vpd_factor = 1.0 + vpd_weight * max(0.0, (vpd - vpd_ref_kpa))
            thermal_loss = (dt_hours / 24.0) * q10_mult * vpd_factor
            shock_loss = shock_penalty_days if g >= shock_threshold_g else 0.0
            rsl = max(0.0, rsl - thermal_loss - shock_loss)
            if shock_loss > 0.0:
                shock_markers.append((h, rsl))

        hours.append(h)
        rsl_trace.append(rsl)

    return hours, rsl_trace, shock_markers


def benchmark_batch_inference(num_lots: int = 1000, num_steps: int = 21) -> float:
    """Measure vectorized 1,000-lot batch inference latency (ms)."""
    rng = np.random.default_rng(2027)
    temps = rng.uniform(0.5, 12.0, size=(num_lots, num_steps))
    shocks = rng.choice([0.5, 0.8, 3.5, 4.5], size=(num_lots, num_steps), p=[0.70, 0.22, 0.05, 0.03])

    t0 = time.perf_counter()
    q10_mult = np.power(2.2, temps / 10.0)
    thermal_loss = (6.0 / 24.0) * np.sum(q10_mult[:, 1:], axis=1)
    shock_loss = 1.8 * np.sum(shocks[:, 1:] >= 3.0, axis=1)
    _rsl_final = np.maximum(0.0, 28.0 - thermal_loss - shock_loss)
    _order = np.argsort(_rsl_final)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    return elapsed_ms


def main() -> None:
    here = Path(__file__).resolve().parent
    csv_path = here / "sample_coldchain_lots.csv"

    grouped: dict[str, list[dict]] = defaultdict(list)
    intake_map: dict[str, int] = {}
    with csv_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            lid = row["lot_id"]
            grouped[lid].append(row)
            intake_map[lid] = int(row["intake_order"])

    final_rsl: dict[str, float] = {}
    traces: dict[str, tuple[list[float], list[float], list[tuple[float, float]]]] = {}

    for lid in sorted(grouped.keys()):
        recs = sorted(grouped[lid], key=lambda r: float(r["elapsed_h"]))
        hrs, trace, shocks = simulate_lot_rsl(recs)
        traces[lid] = (hrs, trace, shocks)
        final_rsl[lid] = trace[-1]

    fifo_order = sorted(final_rsl.keys(), key=lambda k: intake_map[k])
    fefo_order = sorted(final_rsl.keys(), key=lambda k: (final_rsl[k], k))
    latency_ms = benchmark_batch_inference()

    print("=" * 74)
    print("[Week 13 AIX-PBL] Multi-Lot Cold-Chain RSL & FIFO vs. FEFO Dispatch Summary")
    print("=" * 74)
    for lid in fifo_order:
        print(f"  {lid} (Intake #{intake_map[lid]}): Remaining Shelf-Life after 120 h = {final_rsl[lid]:5.2f} days")
    print("-" * 74)
    print(f"  Conventional FIFO Dispatch Order : {' -> '.join(fifo_order)}")
    print(f"  Physics-Based FEFO Dispatch Order: {' -> '.join(fefo_order)}")
    print(f"  1,000-Lot Batch Inference Latency: {latency_ms:.3f} ms")
    print("=" * 74)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.2), dpi=160, facecolor="#FFFFFF")
    fig.patch.set_facecolor("#FFFFFF")

    palette = {"LOT-A": "#0052A5", "LOT-B": "#0284C7", "LOT-C": "#DC2626", "LOT-D": "#D97706"}
    for lid in fifo_order:
        hrs, trace, shocks = traces[lid]
        ax1.plot(hrs, trace, marker="o", markersize=3.5, linewidth=2.2, color=palette[lid], label=f"{lid} (Intake #{intake_map[lid]})")
        if shocks:
            sx, sy = zip(*shocks)
            ax1.scatter(sx, sy, marker="^", s=75, color="#991B1B", zorder=5)

    ax1.axhline(18.0, color="#64748B", linestyle="--", linewidth=1.2, label="Long-Distance Threshold (18 d)")
    ax1.set_facecolor("#FFFFFF")
    ax1.set_title("120-h Cold-Chain RSL Degradation Trajectory", fontsize=11.5, fontweight="bold", pad=10)
    ax1.set_xlabel("Elapsed Time (hours)", fontsize=10)
    ax1.set_ylabel("Remaining Shelf-Life RSL (days)", fontsize=10)
    ax1.set_ylim(10, 30)
    ax1.grid(True, linestyle=":", alpha=0.55)
    ax1.legend(loc="lower left", fontsize=8.8, frameon=True, facecolor="#FFFFFF")

    bars = ax2.bar(
        fefo_order,
        [final_rsl[k] for k in fefo_order],
        color=[palette[k] for k in fefo_order],
        width=0.52,
        edgecolor="#1E293B",
        linewidth=0.8,
    )
    ax2.axhline(18.0, color="#64748B", linestyle="--", linewidth=1.2, label="Long-Distance Cutoff (18 d)")
    for idx, (bar, lid) in enumerate(zip(bars, fefo_order), start=1):
        val = final_rsl[lid]
        ax2.text(
            bar.get_x() + bar.get_width() / 2.0,
            val + 0.45,
            f"FEFO #{idx}\n({val:.1f}d / In#{intake_map[lid]})",
            ha="center",
            va="bottom",
            fontsize=8.6,
            fontweight="bold",
        )

    ax2.set_facecolor("#FFFFFF")
    ax2.set_title("FEFO Dispatch Priority (Intake Reversal Check)", fontsize=11.5, fontweight="bold", pad=10)
    ax2.set_xlabel("FEFO Priority Sorted Lots", fontsize=10)
    ax2.set_ylabel("RSL at t = 120 h (days)", fontsize=10)
    ax2.set_ylim(0, 30)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", fontsize=8.8, frameon=True, facecolor="#FFFFFF")

    plt.tight_layout()
    out_png = here / "step2_rsl_fefo_result.png"
    fig.savefig(out_png, dpi=160, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"Saved plot: {out_png}")


if __name__ == "__main__":
    main()
