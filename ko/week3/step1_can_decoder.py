"""디지털농업기계개론 3주차 실습: CAN / J1939 / ISO 11783 데이터 디코더 [샘플 로그].

- 기능 1: 29비트 CAN ID 파싱 (Priority, EDP/DP, PF, PS, PGN[PDU1/PDU2], SA)
- 기능 2: 기준 3종 로그(기존 과제 호환) + 11시점 시계열 [샘플 로그](55프레임) 디코딩
- 기능 3: 순수 흰색(#FFFFFF) 배경 2×2 시각화 차트 저장 (step1_can_result.png)
- 작성자: 유동수 · 전북대학교 생물산업기계공학과 (ryudongsoo@jbnu.ac.kr)
"""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

# 한글 폰트 설정 (Windows 기준 Malgun Gothic 우선)
plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

SA_NAMES = {
    0x00: "Engine #1",
    0x26: "VT (UT)",
    0xF0: "TECU",
    0xF7: "Task Controller",
    0xF8: "File Server",
}

PGN_LABELS = {
    61444: "EEC1 (엔진 속도)",
    65262: "ET1 (냉각수 온도)",
    65265: "CCVS (차속)",
    65091: "RPTO (후방 PTO)",
    65128: "VF (유압유 온도)",
}


def parse_can_id(hex_id: str) -> tuple[int, int, int]:
    """29비트 J1939 / ISO 11783 CAN ID에서 Priority, PGN, SA를 추출함.

    구조: Priority(3) | EDP(1) | DP(1) | PF(8) | PS(8) | SA(8)
    - PDU1 (PF < 240): PS는 목적지 주소(DA)이므로 PGN 산출 시 하위 8비트 0 처리
    - PDU2 (PF >= 240): PS는 그룹 확장(GE)이므로 PGN에 포함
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
    """주요 J1939 / ISO 11783 PGN 페이로드를 물리값으로 변환함."""
    data_bytes = bytes.fromhex(hex_data.replace(" ", ""))

    if pgn == 61444:  # EEC1 - SPN 190 Engine Speed (Bytes 4-5, LE, 0.125 rpm/bit)
        raw_val = int.from_bytes(data_bytes[3:5], byteorder="little")
        if raw_val >= 0xFE00:
            return "engine_rpm", None, "엔진 속도: 데이터 불가"
        rpm = raw_val * 0.125
        return "engine_rpm", rpm, f"엔진 속도(SPN 190): {rpm:.2f} RPM"

    if pgn == 65262:  # ET1 - SPN 110 Coolant Temp (Byte 1, 1 degC/bit, -40 offset)
        raw_val = data_bytes[0]
        if raw_val >= 0xFE:
            return "coolant_c", None, "냉각수 온도: 데이터 불가"
        temp = float(raw_val - 40)
        return "coolant_c", temp, f"냉각수 온도(SPN 110): {temp:.0f} °C"

    if pgn == 65265:  # CCVS - SPN 84 Wheel-Based Vehicle Speed (Bytes 2-3, LE, 1/256 km/h/bit)
        raw_val = int.from_bytes(data_bytes[1:3], byteorder="little")
        if raw_val >= 0xFE00:
            return "speed_kmh", None, "차속: 데이터 불가"
        speed = raw_val / 256.0
        return "speed_kmh", speed, f"차속(SPN 84): {speed:.2f} km/h"

    if pgn == 65091:  # RPTO (ISO 11783-7) - SPN 1883 Rear PTO Speed (Bytes 1-2, LE, 0.125 rpm/bit)
        raw_val = int.from_bytes(data_bytes[0:2], byteorder="little")
        if raw_val >= 0xFE00:
            return "pto_rpm", None, "후방 PTO 속도: 데이터 불가"
        pto = raw_val * 0.125
        return "pto_rpm", pto, f"후방 PTO(SPN 1883): {pto:.2f} RPM"

    if pgn == 65128:  # VF (SAE J1939-71) - SPN 1638 Hydraulic Temp (Byte 1, 1 degC/bit, -40 offset)
        raw_val = data_bytes[0]
        if raw_val >= 0xFE:
            return "hyd_c", None, "유압유 온도: 데이터 불가"
        hyd_temp = float(raw_val - 40)
        return "hyd_c", hyd_temp, f"유압유 온도(SPN 1638): {hyd_temp:.0f} °C"

    return "unknown", None, "미등록 PGN / 미구현 데이터"


def decode_j1939_data(pgn: int, hex_data: str) -> str:
    """기존 인터페이스 호환용 문자열 반환 함수."""
    _, _, label = decode_j1939_signal(pgn, hex_data)
    return label


def build_sample_timeseries_logs() -> list[tuple[int, str, str]]:
    """교육용 11시점(0~100 s) 트랙터 경운·PTO 작업 [샘플 로그] 55프레임 생성."""
    # (시각 s, 엔진 RPM, 후방 PTO RPM, 차속 km/h, 냉각수 °C, 유압유 °C)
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
        # EEC1 (PGN 61444, SA 0x00 Engine #1)
        rpm_raw = int(round(rpm / 0.125))
        eec1_bytes = bytearray([0xF1, 0xFF, 0xA9, 0x00, 0x00, 0xFF, 0xFF, 0xFF])
        eec1_bytes[3:5] = rpm_raw.to_bytes(2, byteorder="little")
        frames.append((t, "0CF00400", eec1_bytes.hex(" ").upper()))

        # RPTO (PGN 65091, SA 0xF0 TECU)
        pto_raw = int(round(pto / 0.125))
        rpto_bytes = bytearray([0x00, 0x00, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF])
        rpto_bytes[0:2] = pto_raw.to_bytes(2, byteorder="little")
        frames.append((t, "0CFE43F0", rpto_bytes.hex(" ").upper()))

        # CCVS (PGN 65265, SA 0x00 Engine #1)
        spd_raw = int(round(speed * 256.0))
        ccvs_bytes = bytearray([0x7D, 0x00, 0x00, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF])
        ccvs_bytes[1:3] = spd_raw.to_bytes(2, byteorder="little")
        frames.append((t, "18FEF100", ccvs_bytes.hex(" ").upper()))

        # ET1 (PGN 65262, SA 0x00 Engine #1)
        cool_raw = int(coolant + 40)
        et1_bytes = bytes([cool_raw, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF])
        frames.append((t, "18FEEE00", et1_bytes.hex(" ").upper()))

        # VF (PGN 65128, SA 0xF0 TECU)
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
    """순수 흰색(#FFFFFF) 배경 2×2 시계열 디코딩 결과 차트 저장."""
    fig, axes = plt.subplots(2, 2, figsize=(12.0, 7.6), facecolor="#FFFFFF")
    fig.subplots_adjust(left=0.08, right=0.96, top=0.84, bottom=0.10, hspace=0.38, wspace=0.25)

    blue = "#0052A5"
    teal = "#00897B"
    amber = "#D97706"
    crimson = "#C62828"
    slate = "#334155"
    grid_color = "#CBD5E1"

    fig.suptitle(
        "CAN / ISO 11783 [샘플 로그] 시계열 디코딩 결과 (기준 3 + 시계열 55 = 58프레임)",
        fontsize=13.5,
        fontweight="bold",
        color="#1E293B",
        y=0.94,
    )
    fig.text(
        0.5,
        0.895,
        "디지털농업기계개론 3주차 실습  |  교육용 합성 J1939/ISOBUS 로그 (현장 실측 데이터 아님)",
        ha="center",
        fontsize=9.5,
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

    # Panel 1: 엔진 속도 & 후방 PTO 속도
    ax1 = axes[0, 0]
    ax1.plot(times, series["engine_rpm"], marker="o", color=blue, linewidth=2.2, label="엔진 속도 (SPN 190)")
    ax1.plot(times, series["pto_rpm"], marker="s", color=teal, linewidth=2.0, label="후방 PTO (SPN 1883)")
    ax1.axhline(540, color=teal, linestyle=":", linewidth=1.3, label="표준 PTO 540 RPM")
    ax1.set_title("(a) 엔진 및 후방 PTO 회전속도", fontsize=11, fontweight="bold", color="#1E293B", pad=8)
    ax1.set_xlabel("시간 (s)", fontsize=9.5, color=slate)
    ax1.set_ylabel("회전속도 (RPM)", fontsize=9.5, color=slate)
    ax1.set_ylim(-80, 2600)
    ax1.legend(loc="upper center", ncol=3, fontsize=7.6, frameon=True, facecolor="#FFFFFF", edgecolor="#CBD5E1")

    # Panel 2: 차속 (CCVS SPN 84)
    ax2 = axes[0, 1]
    ax2.plot(times, series["speed_kmh"], marker="^", color=blue, linewidth=2.2, label="차속 (SPN 84)")
    ax2.fill_between(times, series["speed_kmh"], color=blue, alpha=0.10)
    ax2.set_title("(b) 바퀴 기반 주행 속도 (CCVS)", fontsize=11, fontweight="bold", color="#1E293B", pad=8)
    ax2.set_xlabel("시간 (s)", fontsize=9.5, color=slate)
    ax2.set_ylabel("차속 (km/h)", fontsize=9.5, color=slate)
    ax2.set_ylim(0, 10.5)
    peak_idx = int(np.argmax(series["speed_kmh"]))
    ax2.annotate(
        f"최대 {series['speed_kmh'][peak_idx]:.2f} km/h",
        xy=(times[peak_idx], series["speed_kmh"][peak_idx]),
        xytext=(times[peak_idx] - 18, series["speed_kmh"][peak_idx] + 0.9),
        fontsize=8.5,
        color=blue,
        fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.0},
    )
    ax2.legend(loc="upper left", fontsize=8, frameon=True, facecolor="#FFFFFF", edgecolor="#CBD5E1")

    # Panel 3: 냉각수 및 유압유 온도
    ax3 = axes[1, 0]
    ax3.plot(times, series["coolant_c"], marker="o", color=crimson, linewidth=2.1, label="냉각수 (SPN 110)")
    ax3.plot(times, series["hyd_c"], marker="D", color=amber, linewidth=2.1, label="유압유 (SPN 1638)")
    ax3.axhline(95, color=crimson, linestyle="--", linewidth=1.1, label="냉각수 예시 경보 (95 °C)")
    ax3.axhline(85, color=amber, linestyle="--", linewidth=1.1, label="유압유 예시 경보 (85 °C)")
    ax3.set_title("(c) 냉각수 및 유압유 온도 추이", fontsize=11, fontweight="bold", color="#1E293B", pad=8)
    ax3.set_xlabel("시간 (s)", fontsize=9.5, color=slate)
    ax3.set_ylabel("온도 (°C)", fontsize=9.5, color=slate)
    ax3.set_ylim(30, 108)
    ax3.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="#FFFFFF", edgecolor="#CBD5E1")

    # Panel 4: PGN별 디코딩 프레임 수 (기준 3건 + 시계열 55건 = 총 58건)
    ax4 = axes[1, 1]
    pgn_order = [61444, 65091, 65265, 65262, 65128]
    labels = [f"{p}\n{PGN_LABELS[p].split(' ')[0]}" for p in pgn_order]
    counts = [pgn_counts.get(p, 0) for p in pgn_order]
    colors = [blue, teal, "#2563EB", crimson, amber]
    bars = ax4.bar(labels, counts, color=colors, width=0.62, edgecolor="#1E293B", linewidth=0.5)
    ax4.set_title("(d) PGN별 디코딩 프레임 수 (총 58건)", fontsize=11, fontweight="bold", color="#1E293B", pad=8)
    ax4.set_ylabel("프레임 수 (건)", fontsize=9.5, color=slate)
    ax4.set_ylim(0, max(counts) + 3)
    for bar, cnt in zip(bars, counts):
        ax4.text(bar.get_x() + bar.get_width() / 2, cnt + 0.35, f"{cnt}", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#1E293B")

    fig.savefig(out_path, dpi=220, facecolor="#FFFFFF")
    plt.close(fig)


def main() -> None:
    print("=" * 72)
    print("[기준 3종 검증 로그 — 기존 과제 호환]")
    print(f"{'CAN ID':<10} | {'PRIO':<4} | {'PGN':<6} | {'SA (노드)':<14} | 디코딩 결과")
    print("-" * 72)

    baseline_logs = [
        ("0CF00400", "F1 FF A9 C6 26 FF FF FF"),  # PGN 61444 (EEC1)
        ("18FEEE00", "D0 FF FF FF FF FF FF FF"),  # PGN 65262 (ET1, 과열 경고 예시)
        ("18FEF100", "7D 5B 1A FF FF FF FF FF"),  # PGN 65265 (CCVS)
    ]

    pgn_counts: dict[int, int] = {}
    for hex_id, hex_data in baseline_logs:
        prio, pgn, sa = parse_can_id(hex_id)
        pgn_counts[pgn] = pgn_counts.get(pgn, 0) + 1
        _, _, text = decode_j1939_signal(pgn, hex_data)
        sa_label = f"0x{sa:02X} ({SA_NAMES.get(sa, 'ECU')})"
        print(f"{hex_id:<10} | {prio:<4} | {pgn:<6} | {sa_label:<14} | {text}")

    print("\n" + "=" * 72)
    print("[시계열 샘플 로그 (t = 0~100 s, 10 s 간격, 총 55프레임)]")
    print(f"{'t(s)':>4} | {'엔진(RPM)':>9} | {'PTO(RPM)':>8} | {'차속(km/h)':>10} | {'냉각수(°C)':>9} | {'유압유(°C)':>9}")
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
            flag += " [냉각수주의]"
        if row["hyd_c"] >= 85:
            flag += " [유압유주의]"
        print(
            f"{t:>4} | {row['engine_rpm']:>9.2f} | {row['pto_rpm']:>8.2f} | "
            f"{row['speed_kmh']:>10.2f} | {row['coolant_c']:>9.0f} | {row['hyd_c']:>9.0f}{flag}"
        )

    print("-" * 72)
    print(
        f"요약 통계 | 엔진: {min(series['engine_rpm']):.2f}~{max(series['engine_rpm']):.2f} RPM "
        f"| PTO 최대: {max(series['pto_rpm']):.2f} RPM "
        f"| 차속 최대: {max(series['speed_kmh']):.2f} km/h "
        f"| 냉각수 최대: {max(series['coolant_c']):.0f} °C "
        f"| 유압유 최대: {max(series['hyd_c']):.0f} °C"
    )
    print(f"PDU1 테스트 | 18EA26F7 (목적지 0x26, PF=0xEA) -> PGN = {parse_can_id('18EA26F7')[1]} (기대값 59904)")

    out_path = Path(__file__).resolve().parent / "step1_can_result.png"
    save_chart(times, series, pgn_counts, out_path)
    print(f"차트 저장 완료: {out_path}")


if __name__ == "__main__":
    main()
