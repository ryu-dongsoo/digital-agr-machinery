# -*- coding: utf-8 -*-
"""
Introduction to Digital Agricultural Machinery - Week 07 Lab Step 4 (EN)
On/Off, P, PI, and PID Temperature Control Simulation for Greenhouse & Cold Room
* Virtual environment numerical simulation using a 2nd-order thermal lag model
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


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
    Integrate thermal capacitance + first-order actuator lag model (Euler, dt = 3 s).
    heating=True: heating (+Q_max when u=1); heating=False: cooling (-Q_max when u=1).
    Returns: (temperature [degC], actuator duty [%], relay switch count)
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
    alpha_d = dt_s / (15.0 + dt_s)  # Derivative low-pass filter (tau = 15 s)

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
            # Conditional integral band (|e| <= i_band) + clamping anti-windup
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
            raise ValueError(f"Unsupported control mode: {mode}")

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
    """Compute transient and steady-state performance metrics."""
    step_span = abs(t_sp - t_init)
    if heating:
        peak_val = float(np.max(temp))
        overshoot_deg = max(0.0, peak_val - t_sp)
    else:
        peak_val = float(np.min(temp))
        overshoot_deg = max(0.0, t_sp - peak_val)
    overshoot_pct = (overshoot_deg / step_span) * 100.0

    pre_mask = t_min <= steady_window[1] if steady_window[1] <= 120.0 else t_min <= 180.0
    t_eval = t_min[pre_mask]
    y_eval = temp[pre_mask]
    outside = np.where(np.abs(y_eval - t_sp) > settle_band)[0]
    if len(outside) == 0:
        settling_min = 0.0
    elif outside[-1] == len(t_eval) - 1:
        settling_min = float("nan")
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
    plt.rcParams["font.family"] = "DejaVu Sans"
    plt.rcParams["axes.unicode_minus"] = False

    # Time axis: 0 to 180 min (step 0.05 min = 3 s)
    t_min = np.arange(0.0, 180.0 + 1e-9, 0.05)

    # Scenario 1: Small smart greenhouse night heating
    gh_params = dict(
        t_init=8.0,
        t_sp=20.0,
        t_amb=5.0,
        c_th=3.0e5,       # 300 kJ/degC
        ua=250.0,         # 250 W/degC (thermal tau = 20 min)
        q_max=8000.0,     # Max heating output 8.0 kW
        tau_act=180.0,    # Heater lag 3.0 min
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

    # Scenario 2: Cold-storage room cooling + door-opening heat load (105-113 min, +3.0 kW)
    cs_dist = np.where((t_min >= 105.0) & (t_min <= 113.0), 3000.0, 0.0)
    cs_params = dict(
        t_init=14.0,
        t_sp=2.0,
        t_amb=22.0,
        c_th=2.4e5,       # 240 kJ/degC
        ua=200.0,         # 200 W/degC (thermal tau = 20 min)
        q_max=9000.0,     # Max cooling capacity 9.0 kW
        tau_act=150.0,    # Evaporator lag 2.5 min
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

    print("=== [Simulation] Scenario 1: Greenhouse Heating (8°C -> 20°C, Tamb=5°C) ===")
    print(f"{'Mode':<8} {'OS(°C)':>8} {'OS(%)':>8} {'Ts(min)':>10} {'SSE(°C)':>10} {'IAE':>9} {'Switches':>9}")
    for m in modes:
        kp, ki, kd = gh_gains[m]
        temp, u_cmd, sw = simulate_thermal_control(m, t_min, **gh_params, kp=kp, ki_per_s=ki, kd_s=kd)
        met = compute_metrics(t_min, temp, 8.0, 20.0, True, settle_band=0.5, steady_window=(150.0, 180.0))
        gh_results[m] = (temp, u_cmd, sw, met)
        ts_str = f"{met['settling_min']:.1f}" if not np.isnan(met["settling_min"]) else "Unsettled"
        print(f"{m:<8} {met['overshoot_deg']:>8.2f} {met['overshoot_pct']:>7.1f}% {ts_str:>10} {met['ss_error']:>10.2f} {met['iae']:>9.1f} {sw:>9d}")

    print("\n=== [Simulation] Scenario 2: Cold-Room Cooling (14°C -> 2°C, Tamb=22°C, Door 105-113 min) ===")
    print(f"{'Mode':<8} {'OS(°C)':>8} {'OS(%)':>8} {'Ts*(min)':>10} {'SSE**(°C)':>10} {'IAE':>9} {'Switches':>9}")
    for m in modes:
        kp, ki, kd = cs_gains[m]
        temp, u_cmd, sw = simulate_thermal_control(m, t_min, **cs_params, kp=kp, ki_per_s=ki, kd_s=kd)
        met = compute_metrics(t_min, temp, 14.0, 2.0, False, settle_band=0.5, steady_window=(85.0, 104.0))
        cs_results[m] = (temp, u_cmd, sw, met)
        ts_str = f"{met['settling_min']:.1f}" if not np.isnan(met["settling_min"]) else "Unsettled"
        print(f"{m:<8} {met['overshoot_deg']:>8.2f} {met['overshoot_pct']:>7.1f}% {ts_str:>10} {met['ss_error']:>10.2f} {met['iae']:>9.1f} {sw:>9d}")
    print("* Ts: before disturbance (0-104 min, ±0.5°C band) / ** SSE: pre-disturbance mean |e| (85-104 min)")

    # Pure white (#FFFFFF) 2x2 comparison figure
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

    # Top-left: Greenhouse temperature
    ax = axes[0, 0]
    ax.axhspan(19.5, 20.5, color="#DBEAFE", alpha=0.45, label="Target band (±0.5°C)")
    ax.axhline(20.0, color="#1E293B", linestyle="-", linewidth=0.9, alpha=0.6)
    for m in modes:
        ax.plot(t_min, gh_results[m][0], label=m, **styles[m])
    ax.set_title("(a) Smart Greenhouse Heating (8°C → 20°C)", fontsize=11.5, fontweight="bold", color="#0F172A", pad=8)
    ax.set_ylabel("Indoor Temp (°C)", fontsize=10, color="#1E293B")
    ax.set_xlim(0, 180)
    ax.set_ylim(7, 23.5)

    # Bottom-left: Greenhouse actuator duty
    ax = axes[1, 0]
    for m in modes:
        ax.plot(t_min, gh_results[m][1], label=m, **styles[m])
    ax.set_title("(c) Heater Control Duty (Max 8.0 kW)", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    ax.set_xlabel("Time (min)", fontsize=10, color="#1E293B")
    ax.set_ylabel("Output Duty (%)", fontsize=10, color="#1E293B")
    ax.set_xlim(0, 180)
    ax.set_ylim(-5, 108)

    # Top-right: Cold-room temperature
    ax = axes[0, 1]
    ax.axhspan(1.5, 2.5, color="#DBEAFE", alpha=0.45)
    ax.axvspan(105, 113, color="#FEE2E2", alpha=0.55, label="Door-open load (+3.0 kW)")
    ax.axhline(2.0, color="#1E293B", linestyle="-", linewidth=0.9, alpha=0.6)
    for m in modes:
        ax.plot(t_min, cs_results[m][0], label=m, **styles[m])
    ax.set_title("(b) Cold-Room Cooling + Disturbance (14°C → 2°C)", fontsize=11.5, fontweight="bold", color="#0F172A", pad=8)
    ax.set_ylabel("Room Temp (°C)", fontsize=10, color="#1E293B")
    ax.set_xlim(0, 180)
    ax.set_ylim(-0.5, 15.0)
    ax.text(109, 12.6, "Door\nopen", ha="center", va="top", fontsize=8.5, color="#B91C1C", fontweight="bold")

    # Bottom-right: Cold-room actuator duty
    ax = axes[1, 1]
    ax.axvspan(105, 113, color="#FEE2E2", alpha=0.55)
    for m in modes:
        ax.plot(t_min, cs_results[m][1], label=m, **styles[m])
    ax.set_title("(d) Chiller Control Duty (Max 9.0 kW)", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    ax.set_xlabel("Time (min)", fontsize=10, color="#1E293B")
    ax.set_ylabel("Output Duty (%)", fontsize=10, color="#1E293B")
    ax.set_xlim(0, 180)
    ax.set_ylim(-5, 108)

    handles, labels = axes[0, 0].get_legend_handles_labels()
    handles_d, labels_d = axes[0, 1].get_legend_handles_labels()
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
        "On/Off, P, PI & PID Temperature Control Comparison [Simulation]",
        fontsize=14.5,
        fontweight="bold",
        color="#0052A5",
        y=0.968,
    )
    fig.text(
        0.5,
        0.02,
        "Introduction to Digital Agricultural Machinery — Week 07 Lab | Dongsoo Ryu, Dept. of Biosystems Machinery Eng., JBNU | Numerical model (Euler dt=3 s)",
        ha="center",
        fontsize=8.5,
        color="#64748B",
    )

    out_path = Path(__file__).resolve().parent / "step4_pid_result.png"
    fig.savefig(out_path, dpi=200, facecolor="#FFFFFF", edgecolor="none")
    plt.close(fig)
    print(f"\nSaved plot: {out_path}")


if __name__ == "__main__":
    main()
