# -*- coding: utf-8 -*-
"""
디지털농업기계개론 - 7주차 실습 Step 4 (국문)
온실 난방 및 저온저장고 냉각의 On/Off · P · PI · PID 온도 제어 모의실험
* 본 스크립트는 2차 열전달 근사 모델 기반 가상 환경 모의실험([모의실험])임
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm


def configure_korean_font() -> None:
    """Windows/Linux 환경 한글 폰트 자동 설정"""
    available = {f.name for f in fm.fontManager.ttflist}
    for candidate in ("Malgun Gothic", "NanumGothic", "AppleGothic", "DejaVu Sans"):
        if candidate in available:
            plt.rcParams["font.family"] = candidate
            break
    plt.rcParams["axes.unicode_minus"] = False


def simulate_thermal_control(
    mode: str,
    t_min: np.ndarray,
    t_init: float,
    t_sp: float,
    t_amb: float,
    c_th: float,
    ua: float,
    q_max: float,
    tau_act: float,
    heating: bool,
    kp: float,
    ki_per_s: float,
    kd_s: float,
    hysteresis: float = 0.5,
    i_band: float = 2.5,
    disturbance_w: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray, int]:
    """
    1차 열용량 + 1차 구동기 지연 결합 열시스템 시간 응답 적분 (Euler, dt = 3 s)
    heating=True: 난방 (u=1이면 +Q_max 공급), heating=False: 냉각 (u=1이면 -Q_max 제거)
    반환: (온도 배열 [°C], 제어 출력 배열 [%], On/Off 전환 횟수)
    """
    n = len(t_min)
    dt_s = (t_min[1] - t_min[0]) * 60.0
    temp = np.zeros(n)
    u_cmd = np.zeros(n)
    temp[0] = t_init

    u_eff = 0.0
    integral = 0.0
    prev_error = (t_sp - t_init) if heating else (t_init - t_sp)
    d_filt = 0.0
    alpha_d = dt_s / (15.0 + dt_s)  # 미분항 저역통과 필터 (시정수 15 s)

    relay_state = 1.0 if prev_error > 0 else 0.0
    switches = 0

    for i in range(n):
        error = (t_sp - temp[i]) if heating else (temp[i] - t_sp)

        if mode == "On/Off":
            prev_relay = relay_state
            if error > hysteresis:
                relay_state = 1.0
            elif error < -hysteresis:
                relay_state = 0.0
            if relay_state != prev_relay:
                switches += 1
            u = relay_state

        elif mode == "P":
            u = float(np.clip(kp * error, 0.0, 1.0))

        elif mode == "PI":
            u_raw = kp * error + ki_per_s * integral
            u = float(np.clip(u_raw, 0.0, 1.0))
            # 조건부 적분 밴드(|e| <= i_band) + 클램핑 와인드업 방지 (Anti-windup)
            saturated_high = (u_raw > 1.0) and (error > 0.0)
            saturated_low = (u_raw < 0.0) and (error < 0.0)
            if (abs(error) <= i_band) and not (saturated_high or saturated_low):
                integral += error * dt_s

        elif mode == "PID":
            raw_deriv = (error - prev_error) / dt_s if i > 0 else 0.0
            d_filt = (1.0 - alpha_d) * d_filt + alpha_d * raw_deriv
            u_raw = kp * error + ki_per_s * integral + kd_s * d_filt
            u = float(np.clip(u_raw, 0.0, 1.0))
            saturated_high = (u_raw > 1.0) and (error > 0.0)
            saturated_low = (u_raw < 0.0) and (error < 0.0)
            if (abs(error) <= i_band) and not (saturated_high or saturated_low):
                integral += error * dt_s
        else:
            raise ValueError(f"지원하지 않는 제어 모드: {mode}")

        u_cmd[i] = u * 100.0
        prev_error = error

        if i < n - 1:
            u_eff += (u - u_eff) * (dt_s / tau_act)
            q_ctrl = (q_max * u_eff) if heating else (-q_max * u_eff)
            q_loss = ua * (temp[i] - t_amb)
            q_dist = disturbance_w[i] if disturbance_w is not None else 0.0
            dtemp_dt = (q_ctrl - q_loss + q_dist) / c_th
            temp[i + 1] = temp[i] + dtemp_dt * dt_s

    return temp, u_cmd, switches


def compute_metrics(
    t_min: np.ndarray,
    temp: np.ndarray,
    t_init: float,
    t_sp: float,
    heating: bool,
    settle_band: float = 0.5,
    steady_window: tuple[float, float] = (150.0, 180.0),
) -> dict[str, float]:
    """과도 응답 및 정상상태 성능 지표 계산"""
    step_span = abs(t_sp - t_init)
    if heating:
        peak_val = float(np.max(temp))
        overshoot_deg = max(0.0, peak_val - t_sp)
    else:
        peak_val = float(np.min(temp))
        overshoot_deg = max(0.0, t_sp - peak_val)
    overshoot_pct = (overshoot_deg / step_span) * 100.0

    # 외란 전 정착시간 계산 (온실 0~180 min, 저온저장고 0~105 min 기준)
    pre_mask = t_min <= steady_window[1] if steady_window[1] <= 120.0 else t_min <= 180.0
    t_eval = t_min[pre_mask]
    y_eval = temp[pre_mask]
    outside = np.where(np.abs(y_eval - t_sp) > settle_band)[0]
    if len(outside) == 0:
        settling_min = 0.0
    elif outside[-1] == len(t_eval) - 1:
        settling_min = float("nan")  # 미정착
    else:
        settling_min = float(t_eval[outside[-1] + 1])

    ss_mask = (t_min >= steady_window[0]) & (t_min <= steady_window[1])
    ss_error = float(np.mean(np.abs(t_sp - temp[ss_mask])))
    iae = float(np.trapezoid(np.abs(t_sp - temp[pre_mask]), t_eval))

    return {
        "overshoot_deg": overshoot_deg,
        "overshoot_pct": overshoot_pct,
        "settling_min": settling_min,
        "ss_error": ss_error,
        "iae": iae,
    }


def main() -> None:
    configure_korean_font()

    # 시간축: 0 ~ 180 min (간격 0.05 min = 3 s)
    t_min = np.arange(0.0, 180.0 + 1e-9, 0.05)

    # 시나리오 1: 소형 스마트 온실 야간 난방 (공기·경량 구조체 등가 모델)
    gh_params = dict(
        t_init=8.0,
        t_sp=20.0,
        t_amb=5.0,
        c_th=3.0e5,       # 300 kJ/°C
        ua=250.0,         # 250 W/°C (열시정수 20 min)
        q_max=8000.0,     # 최대 난방 출력 8.0 kW
        tau_act=180.0,    # 히터·배관 열지연 3.0 min
        heating=True,
        hysteresis=0.5,
        i_band=2.5,
    )
    gh_gains = {
        "On/Off": (0.0, 0.0, 0.0),
        "P":      (0.45, 0.0, 0.0),
        "PI":     (0.45, 0.0018, 0.0),
        "PID":    (0.45, 0.0018, 25.0),
    }

    # 시나리오 2: 소형 저온저장고 냉각 + 출입문 개방 외란 (t = 105~113 min, +3.0 kW)
    cs_dist = np.where((t_min >= 105.0) & (t_min <= 113.0), 3000.0, 0.0)
    cs_params = dict(
        t_init=14.0,
        t_sp=2.0,
        t_amb=22.0,
        c_th=2.4e5,       # 240 kJ/°C
        ua=200.0,         # 200 W/°C (열시정수 20 min)
        q_max=9000.0,     # 최대 냉동 능력 9.0 kW
        tau_act=150.0,    # 증발기 코일 지연 2.5 min
        heating=False,
        hysteresis=0.5,
        i_band=2.5,
        disturbance_w=cs_dist,
    )
    cs_gains = {
        "On/Off": (0.0, 0.0, 0.0),
        "P":      (0.45, 0.0, 0.0),
        "PI":     (0.45, 0.0018, 0.0),
        "PID":    (0.45, 0.0018, 25.0),
    }

    modes = ["On/Off", "P", "PI", "PID"]
    styles = {
        "On/Off": dict(color="#7A869A", linestyle=":", linewidth=1.6, alpha=0.95),
        "P":      dict(color="#1E8E6E", linestyle="--", linewidth=1.9, alpha=0.95),
        "PI":     dict(color="#D97706", linestyle="-.", linewidth=2.0, alpha=0.95),
        "PID":    dict(color="#0052A5", linestyle="-", linewidth=2.4, alpha=1.0),
    }

    gh_results = {}
    cs_results = {}

    print("=== [모의실험] 시나리오 1: 스마트 온실 야간 난방 (8°C -> 20°C, 외기 5°C) ===")
    print(f"{'제어기':<8} {'오버슈트(°C)':>12} {'오버슈트(%)':>12} {'정착시간(min)':>14} {'정상오차(°C)':>12} {'IAE':>10} {'전환횟수':>8}")
    for m in modes:
        kp, ki, kd = gh_gains[m]
        temp, u_cmd, sw = simulate_thermal_control(m, t_min, **gh_params, kp=kp, ki_per_s=ki, kd_s=kd)
        met = compute_metrics(t_min, temp, 8.0, 20.0, True, settle_band=0.5, steady_window=(150.0, 180.0))
        gh_results[m] = (temp, u_cmd, sw, met)
        ts_str = f"{met['settling_min']:.1f}" if not np.isnan(met["settling_min"]) else "미정착"
        print(f"{m:<8} {met['overshoot_deg']:>12.2f} {met['overshoot_pct']:>11.1f}% {ts_str:>14} {met['ss_error']:>12.2f} {met['iae']:>10.1f} {sw:>8d}")

    print("\n=== [모의실험] 시나리오 2: 저온저장고 냉각 (14°C -> 2°C, 외기 22°C, 105~113분 문개방) ===")
    print(f"{'제어기':<8} {'오버슈트(°C)':>12} {'오버슈트(%)':>12} {'정착시간*(min)':>14} {'정상오차**(°C)':>14} {'IAE':>10} {'전환횟수':>8}")
    for m in modes:
        kp, ki, kd = cs_gains[m]
        temp, u_cmd, sw = simulate_thermal_control(m, t_min, **cs_params, kp=kp, ki_per_s=ki, kd_s=kd)
        met = compute_metrics(t_min, temp, 14.0, 2.0, False, settle_band=0.5, steady_window=(85.0, 104.0))
        post_mask = (t_min >= 160.0) & (t_min <= 180.0)
        post_err = float(np.mean(np.abs(2.0 - temp[post_mask])))
        met["post_ss_error"] = post_err
        cs_results[m] = (temp, u_cmd, sw, met)
        ts_str = f"{met['settling_min']:.1f}" if not np.isnan(met["settling_min"]) else "미정착"
        print(f"{m:<8} {met['overshoot_deg']:>12.2f} {met['overshoot_pct']:>11.1f}% {ts_str:>14} {met['ss_error']:>14.2f} {met['iae']:>10.1f} {sw:>8d}")
    print("* 정착시간: 외란 이전(0~104 min, ±0.5°C 밴드) / ** 정상오차: 외란 이전(85~104 min) 평균 절대오차")

    # 순백 배경(#FFFFFF) 2x2 비교 그래프 생성
    fig, axes = plt.subplots(2, 2, figsize=(13.2, 7.6), facecolor="#FFFFFF")
    fig.subplots_adjust(left=0.07, right=0.97, top=0.84, bottom=0.10, hspace=0.32, wspace=0.20)

    for ax in axes.flat:
        ax.set_facecolor("#FFFFFF")
        ax.grid(True, color="#E2E8F0", linewidth=0.8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#475569")
        ax.spines["bottom"].set_color("#475569")
        ax.tick_params(colors="#1E293B", labelsize=9.5)

    # 좌상: 온실 온도 응답
    ax = axes[0, 0]
    ax.axhspan(19.5, 20.5, color="#DBEAFE", alpha=0.45, label="목표 허용 밴드 (±0.5°C)")
    ax.axhline(20.0, color="#1E293B", linestyle="-", linewidth=0.9, alpha=0.6)
    for m in modes:
        ax.plot(t_min, gh_results[m][0], label=m, **styles[m])
    ax.set_title("(a) 스마트 온실 난방 온도 응답 (8°C → 20°C)", fontsize=11.5, fontweight="bold", color="#0F172A", pad=8)
    ax.set_ylabel("실내 온도 (°C)", fontsize=10, color="#1E293B")
    ax.set_xlim(0, 180)
    ax.set_ylim(7, 23.5)

    # 좌하: 온실 히터 출력
    ax = axes[1, 0]
    for m in modes:
        ax.plot(t_min, gh_results[m][1], label=m, **styles[m])
    ax.set_title("(c) 온실 히터 제어 출력 (최대 8.0 kW 기준)", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    ax.set_xlabel("시간 (min)", fontsize=10, color="#1E293B")
    ax.set_ylabel("출력 듀티 (%)", fontsize=10, color="#1E293B")
    ax.set_xlim(0, 180)
    ax.set_ylim(-5, 108)

    # 우상: 저온저장고 온도 응답
    ax = axes[0, 1]
    ax.axhspan(1.5, 2.5, color="#DBEAFE", alpha=0.45)
    ax.axvspan(105, 113, color="#FEE2E2", alpha=0.55, label="출입문 개방 (+3.0 kW)")
    ax.axhline(2.0, color="#1E293B", linestyle="-", linewidth=0.9, alpha=0.6)
    for m in modes:
        ax.plot(t_min, cs_results[m][0], label=m, **styles[m])
    ax.set_title("(b) 저온저장고 냉각 응답 + 외란 (14°C → 2°C)", fontsize=11.5, fontweight="bold", color="#0F172A", pad=8)
    ax.set_ylabel("저장고 온도 (°C)", fontsize=10, color="#1E293B")
    ax.set_xlim(0, 180)
    ax.set_ylim(-0.5, 15.0)
    ax.text(109, 12.6, "문 개방\n외란", ha="center", va="top", fontsize=8.5, color="#B91C1C", fontweight="bold")

    # 우하: 저온저장고 냉동기 출력
    ax = axes[1, 1]
    ax.axvspan(105, 113, color="#FEE2E2", alpha=0.55)
    for m in modes:
        ax.plot(t_min, cs_results[m][1], label=m, **styles[m])
    ax.set_title("(d) 저온저장고 냉동기 출력 (최대 9.0 kW 기준)", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    ax.set_xlabel("시간 (min)", fontsize=10, color="#1E293B")
    ax.set_ylabel("출력 듀티 (%)", fontsize=10, color="#1E293B")
    ax.set_xlim(0, 180)
    ax.set_ylim(-5, 108)

    # 공통 범례 (상단 중앙)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    handles_d, labels_d = axes[0, 1].get_legend_handles_labels()
    # 문 개방 외란 패치 추가
    handles.append(handles_d[0])
    labels.append(labels_d[0])
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.915),
        ncol=6,
        frameon=False,
        fontsize=9.5,
    )

    fig.suptitle(
        "On/Off · P · PI · PID 온도 제어 응답 비교 [모의실험]",
        fontsize=14.5,
        fontweight="bold",
        color="#0052A5",
        y=0.968,
    )
    fig.text(
        0.5,
        0.02,
        "디지털농업기계개론 7주차 실습 | 유동수 · 전북대학교 생물산업기계공학과 | 2차 열지연 근사 모델 수치 모의실험 (Euler dt=3 s)",
        ha="center",
        fontsize=8.5,
        color="#64748B",
    )

    out_path = Path(__file__).resolve().parent / "step4_pid_result.png"
    fig.savefig(out_path, dpi=200, facecolor="#FFFFFF", edgecolor="none")
    plt.close(fig)
    print(f"\n그래프 저장 완료: {out_path}")


if __name__ == "__main__":
    main()
