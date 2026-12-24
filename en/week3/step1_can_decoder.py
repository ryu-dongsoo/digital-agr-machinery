"""Introduction to Digital Agricultural Machinery - Week 03 Lab: CAN / J1939 / ISO 11783 Decoder [Sample Log].

- Feature 1: 29-bit CAN ID parsing (Priority, EDP/DP, PF, PS, PGN [PDU1/PDU2], SA)
- Feature 2: 3 baseline reference frames + 11-step time-series [Sample Log] (55 frames)
- Feature 3: Pure-white (#FFFFFF) 2x2 time-series plot saved as step1_can_result.png
- Author: Dongsoo Ryu · Department of Biosystems Machinery Engineering, Jeonbuk National University (ryudongsoo@jbnu.ac.kr)
"""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

SA_NAMES = {
    0x00: "Engine #1",
    0x26: "VT (UT)",
    0xF0: "TECU",
    0xF7: "Task Controller",
    0xF8: "File Server",
}

PGN_LABELS = {
    61444: "EEC1 (Engine)",
    65262: "ET1 (Coolant)",
    65265: "CCVS (Speed)",
    65091: "RPTO (Rear PTO)",
    65128: "VF (Hyd Temp)",
}


def parse_can_id(hex_id: str) -> tuple[int, int, int]:
    """Extract Priority, PGN, and Source Address from a 29-bit J1939 / ISO 11783 CAN ID.

    Layout: Priority(3) | EDP(1) | DP(1) | PF(8) | PS(8) | SA(8)
    - PDU1 (PF < 240): PS is Destination Address (DA), masked to 0x00 in PGN
    - PDU2 (PF >= 240): PS is Group Extension (GE), kept inside PGN
    """
    can_id = int(hex_id, 16)
    priority = (can_id >> 26) & 0x07
    pf = (can_id >> 16) & 0xFF
    dp_edp = (can_id >> 24) & 0x03

    if pf < 240:
        pgn = (dp_edp << 16) | (pf << 8)
    else:
        pgn = (can_id >> 8) & 0x3FFFF

    source_address = can_id & 0xFF
    return priority, pgn, source_address


def decode_j1939_signal(pgn: int, hex_data: str) -> tuple[str, float | None, str]:
    """Convert raw J1939 / ISO 11783 payload bytes into physical engineering units."""
    data_bytes = bytes.fromhex(hex_data.replace(" ", ""))

    if pgn == 61444:  # EEC1 - SPN 190 Engine Speed (Bytes 4-5, LE, 0.125 rpm/bit)
        raw_val = int.from_bytes(data_bytes[3:5], byteorder="little")
        if raw_val >= 0xFE00:
            return "engine_rpm", None, "Engine Speed: N/A"
        rpm = raw_val * 0.125
        return "engine_rpm", rpm, f"Engine Speed (SPN 190): {rpm:.2f} RPM"

    if pgn == 65262:  # ET1 - SPN 110 Coolant Temp (Byte 1, 1 degC/bit, -40 offset)
        raw_val = data_bytes[0]
        if raw_val >= 0xFE:
            return "coolant_c", None, "Coolant Temp: N/A"
        temp = float(raw_val - 40)
        return "coolant_c", temp, f"Coolant Temp (SPN 110): {temp:.0f} degC"

    if pgn == 65265:  # CCVS - SPN 84 Wheel-Based Vehicle Speed (Bytes 2-3, LE, 1/256 km/h/bit)
        raw_val = int.from_bytes(data_bytes[1:3], byteorder="little")
        if raw_val >= 0xFE00:
            return "speed_kmh", None, "Vehicle Speed: N/A"
        speed = raw_val / 256.0
        return "speed_kmh", speed, f"Vehicle Speed (SPN 84): {speed:.2f} km/h"

    if pgn == 65091:  # RPTO (ISO 11783-7) - SPN 1883 Rear PTO Speed (Bytes 1-2, LE, 0.125 rpm/bit)
        raw_val = int.from_bytes(data_bytes[0:2], byteorder="little")
        if raw_val >= 0xFE00:
            return "pto_rpm", None, "Rear PTO Speed: N/A"
        pto = raw_val * 0.125
        return "pto_rpm", pto, f"Rear PTO (SPN 1883): {pto:.2f} RPM"

    if pgn == 65128:  # VF (SAE J1939-71) - SPN 1638 Hydraulic Temp (Byte 1, 1 degC/bit, -40 offset)
        raw_val = data_bytes[0]
        if raw_val >= 0xFE:
            return "hyd_c", None, "Hydraulic Temp: N/A"
        hyd_temp = float(raw_val - 40)
        return "hyd_c", hyd_temp, f"Hydraulic Oil Temp (SPN 1638): {hyd_temp:.0f} degC"

    return "unknown", None, "Unknown PGN / Data not implemented"


def decode_j1939_data(pgn: int, hex_data: str) -> str:
    """Backward-compatible wrapper returning formatted text."""
    _, _, label = decode_j1939_signal(pgn, hex_data)
    return label


def build_sample_timeseries_logs() -> list[tuple[int, str, str]]:
    """Build 55 classroom synthetic CAN frames (0-100 s, 10 s step) [Sample Log]."""
    scenario = [
        (0, 850.0, 0.0, 0.00, 62, 38),
        (10, 900.0, 0.0, 1.50, 68, 42),
        (20, 1240.75, 320.0, 4.20, 76, 48),
        (30, 1650.0, 495.0, 6.80, 82, 55),
        (40, 1800.0, 540.0, 8.00, 86, 62),
        (50, 1850.0, 545.0, 8.20, 89, 68),
        (60, 1820.0, 538.0, 7.90, 91, 74),
        (70, 1900.0, 550.0, 8.50, 96, 82),
        (80, 1750.0, 520.0, 6.00, 93, 87),
        (90, 1300.0, 280.0, 3.00, 88, 81),
        (100, 880.0, 0.0, 0.00, 84, 76),
    ]

    frames: list[tuple[int, str, str]] = []
    for t, rpm, pto, speed, coolant, hyd in scenario:
        rpm_raw = int(round(rpm / 0.125))
        eec1_bytes = bytearray([0xF1, 0xFF, 0xA9, 0x00, 0x00, 0xFF, 0xFF, 0xFF])
        eec1_bytes[3:5] = rpm_raw.to_bytes(2, byteorder="little")
        frames.append((t, "0CF00400", eec1_bytes.hex(" ").upper()))

        pto_raw = int(round(pto / 0.125))
        rpto_bytes = bytearray([0x00, 0x00, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF])
        rpto_bytes[0:2] = pto_raw.to_bytes(2, byteorder="little")
        frames.append((t, "0CFE43F0", rpto_bytes.hex(" ").upper()))

        spd_raw = int(round(speed * 256.0))
        ccvs_bytes = bytearray([0x7D, 0x00, 0x00, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF])
        ccvs_bytes[1:3] = spd_raw.to_bytes(2, byteorder="little")
        frames.append((t, "18FEF100", ccvs_bytes.hex(" ").upper()))

        cool_raw = int(coolant + 40)
        et1_bytes = bytes([cool_raw, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF])
        frames.append((t, "18FEEE00", et1_bytes.hex(" ").upper()))

        hyd_raw = int(hyd + 40)
        vf_bytes = bytes([hyd_raw, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF])
        frames.append((t, "18FE68F0", vf_bytes.hex(" ").upper()))

    return frames


def save_chart(
    times: list[int],
    series: dict[str, list[float]],
    pgn_counts: dict[int, int],
    out_path: Path,
) -> None:
    """Save a pure-white (#FFFFFF) 2x2 decoded time-series summary figure."""
    fig, axes = plt.subplots(2, 2, figsize=(12.0, 7.6), facecolor="#FFFFFF")
    fig.subplots_adjust(left=0.08, right=0.96, top=0.84, bottom=0.10, hspace=0.38, wspace=0.25)

    blue = "#0052A5"
    teal = "#00897B"
    amber = "#D97706"
    crimson = "#C62828"
    slate = "#334155"
    grid_color = "#CBD5E1"

    fig.suptitle(
        "CAN / ISO 11783 [Sample Log] Decoded Results (3 Baseline + 55 Time-Series = 58 Frames)",
        fontsize=13.0,
        fontweight="bold",
        color="#1E293B",
        y=0.94,
    )
    fig.text(
        0.5,
        0.895,
        "Introduction to Digital Agricultural Machinery - Week 03 Lab  |  Synthetic J1939/ISOBUS Classroom Log (Not Live Field Data)",
        ha="center",
        fontsize=9.2,
        color="#475569",
    )

    for ax in axes.flat:
        ax.set_facecolor("#FFFFFF")
        ax.grid(True, linestyle="--", linewidth=0.6, color=grid_color, alpha=0.85)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#64748B")
        ax.spines["bottom"].set_color("#64748B")
        ax.tick_params(colors=slate, labelsize=9)

    ax1 = axes[0, 0]
    ax1.plot(times, series["engine_rpm"], marker="o", color=blue, linewidth=2.2, label="Engine Speed (SPN 190)")
    ax1.plot(times, series["pto_rpm"], marker="s", color=teal, linewidth=2.0, label="Rear PTO (SPN 1883)")
    ax1.axhline(540, color=teal, linestyle=":", linewidth=1.3, label="Standard PTO 540 RPM")
    ax1.set_title("(a) Engine and Rear PTO Speed", fontsize=11, fontweight="bold", color="#1E293B", pad=8)
    ax1.set_xlabel("Time (s)", fontsize=9.5, color=slate)
    ax1.set_ylabel("Speed (RPM)", fontsize=9.5, color=slate)
    ax1.set_ylim(-80, 2600)
    ax1.legend(loc="upper center", ncol=2, fontsize=7.8, frameon=True, facecolor="#FFFFFF", edgecolor="#CBD5E1")

    ax2 = axes[0, 1]
    ax2.plot(times, series["speed_kmh"], marker="^", color=blue, linewidth=2.2, label="Vehicle Speed (SPN 84)")
    ax2.fill_between(times, series["speed_kmh"], color=blue, alpha=0.10)
    ax2.set_title("(b) Wheel-Based Vehicle Speed (CCVS)", fontsize=11, fontweight="bold", color="#1E293B", pad=8)
    ax2.set_xlabel("Time (s)", fontsize=9.5, color=slate)
    ax2.set_ylabel("Speed (km/h)", fontsize=9.5, color=slate)
    ax2.set_ylim(0, 10.5)
    peak_idx = int(np.argmax(series["speed_kmh"]))
    ax2.annotate(
        f"Peak {series['speed_kmh'][peak_idx]:.2f} km/h",
        xy=(times[peak_idx], series["speed_kmh"][peak_idx]),
        xytext=(times[peak_idx] - 20, series["speed_kmh"][peak_idx] + 0.9),
        fontsize=8.5,
        color=blue,
        fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.0},
    )
    ax2.legend(loc="upper left", fontsize=8, frameon=True, facecolor="#FFFFFF", edgecolor="#CBD5E1")

    ax3 = axes[1, 0]
    ax3.plot(times, series["coolant_c"], marker="o", color=crimson, linewidth=2.1, label="Coolant Temp (SPN 110)")
    ax3.plot(times, series["hyd_c"], marker="D", color=amber, linewidth=2.1, label="Hydraulic Temp (SPN 1638)")
    ax3.axhline(95, color=crimson, linestyle="--", linewidth=1.1, label="Coolant Alert Ref (95 degC)")
    ax3.axhline(85, color=amber, linestyle="--", linewidth=1.1, label="Hyd Oil Alert Ref (85 degC)")
    ax3.set_title("(c) Coolant and Hydraulic Oil Temperature", fontsize=11, fontweight="bold", color="#1E293B", pad=8)
    ax3.set_xlabel("Time (s)", fontsize=9.5, color=slate)
    ax3.set_ylabel("Temperature (degC)", fontsize=9.5, color=slate)
    ax3.set_ylim(30, 108)
    ax3.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="#FFFFFF", edgecolor="#CBD5E1")

    ax4 = axes[1, 1]
    pgn_order = [61444, 65091, 65265, 65262, 65128]
    labels = [f"{p}\n{PGN_LABELS[p].split(' ')[0]}" for p in pgn_order]
    counts = [pgn_counts.get(p, 0) for p in pgn_order]
    colors = [blue, teal, "#2563EB", crimson, amber]
    bars = ax4.bar(labels, counts, color=colors, width=0.62, edgecolor="#1E293B", linewidth=0.5)
    ax4.set_title("(d) Decoded Frames by PGN (Total 58)", fontsize=11, fontweight="bold", color="#1E293B", pad=8)
    ax4.set_ylabel("Frame Count", fontsize=9.5, color=slate)
    ax4.set_ylim(0, max(counts) + 3)
    for bar, cnt in zip(bars, counts):
        ax4.text(bar.get_x() + bar.get_width() / 2, cnt + 0.35, f"{cnt}", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#1E293B")

    fig.savefig(out_path, dpi=220, facecolor="#FFFFFF")
    plt.close(fig)


def main() -> None:
    print("=" * 72)
    print("[Baseline Reference Frames - Original Assignment Compatible]")
    print(f"{'CAN ID':<10} | {'PRIO':<4} | {'PGN':<6} | {'SA (Node)':<14} | Decoded Value")
    print("-" * 72)

    baseline_logs = [
        ("0CF00400", "F1 FF A9 C6 26 FF FF FF"),
        ("18FEEE00", "D0 FF FF FF FF FF FF FF"),
        ("18FEF100", "7D 5B 1A FF FF FF FF FF"),
    ]

    pgn_counts: dict[int, int] = {}
    for hex_id, hex_data in baseline_logs:
        prio, pgn, sa = parse_can_id(hex_id)
        pgn_counts[pgn] = pgn_counts.get(pgn, 0) + 1
        _, _, text = decode_j1939_signal(pgn, hex_data)
        sa_label = f"0x{sa:02X} ({SA_NAMES.get(sa, 'ECU')})"
        print(f"{hex_id:<10} | {prio:<4} | {pgn:<6} | {sa_label:<14} | {text}")

    print("\n" + "=" * 72)
    print("[Time-Series Sample Log (t = 0-100 s, 10 s step, 55 frames)]")
    print(f"{'t(s)':>4} | {'Eng(RPM)':>9} | {'PTO(RPM)':>8} | {'Spd(km/h)':>9} | {'Cool(C)':>7} | {'Hyd(C)':>6}")
    print("-" * 72)

    frames = build_sample_timeseries_logs()
    by_time: dict[int, dict[str, float]] = {}
    for t, hex_id, hex_data in frames:
        _, pgn, _ = parse_can_id(hex_id)
        pgn_counts[pgn] = pgn_counts.get(pgn, 0) + 1
        key, val, _ = decode_j1939_signal(pgn, hex_data)
        if val is not None:
            by_time.setdefault(t, {})[key] = val

    times = sorted(by_time.keys())
    series = {k: [by_time[t][k] for t in times] for k in ["engine_rpm", "pto_rpm", "speed_kmh", "coolant_c", "hyd_c"]}
    for t in times:
        row = by_time[t]
        flag = ""
        if row["coolant_c"] >= 95:
            flag += " [COOL_ALERT]"
        if row["hyd_c"] >= 85:
            flag += " [HYD_ALERT]"
        print(
            f"{t:>4} | {row['engine_rpm']:>9.2f} | {row['pto_rpm']:>8.2f} | "
            f"{row['speed_kmh']:>9.2f} | {row['coolant_c']:>7.0f} | {row['hyd_c']:>6.0f}{flag}"
        )

    print("-" * 72)
    print(
        f"Summary | Engine: {min(series['engine_rpm']):.2f}-{max(series['engine_rpm']):.2f} RPM "
        f"| PTO max: {max(series['pto_rpm']):.2f} RPM "
        f"| Speed max: {max(series['speed_kmh']):.2f} km/h "
        f"| Coolant max: {max(series['coolant_c']):.0f} degC "
        f"| Hydraulic max: {max(series['hyd_c']):.0f} degC"
    )
    print(f"PDU1 Check | 18EA26F7 (DA 0x26, PF=0xEA) -> PGN = {parse_can_id('18EA26F7')[1]} (Expected 59904)")

    out_path = Path(__file__).resolve().parent / "step1_can_result.png"
    save_chart(times, series, pgn_counts, out_path)
    print(f"Chart saved: {out_path}")


if __name__ == "__main__":
    main()
