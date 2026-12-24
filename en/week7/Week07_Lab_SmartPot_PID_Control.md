# Week 07 Lab: Smart Pot Irrigation & Greenhouse/Cold-Room PID Control

> **Course**: *Introduction to Digital Agricultural Machinery* (`0000126595`)
> **Instructor**: Dongsoo Ryu · Department of Biosystems Machinery Engineering, Jeonbuk National University (`ryudongsoo@jbnu.ac.kr`)
> **Repository**: `https://github.com/ryu-dongsoo/digital-agr-machinery`

---

## Lab Overview

- **Objective**: Implement soil-moisture irrigation control (`On/Off`→`P`→`PI`) and compare `PID` temperature control for greenhouse and cold-storage rooms
- **Format**: `Tinkercad Circuits` Arduino sketches (Steps 0–3) + Python thermal simulation (Step 4)
- **Prerequisites**: Tinkercad account (`https://www.tinkercad.com`) and Python 3 (`numpy`, `matplotlib`)

---

## [Step 0] Virtual Hardware Setup (`Tinkercad`)

- **Components**: `Arduino Uno R3`, `Soil Moisture Sensor`, `DC Motor`, `Relay`, green/red `LED`, `220 Ω` resistors
- **PinMap**: Sensor `A0` · Relay `D7` · Green LED `D3` · Red LED `D4` · `PWM` Pump (Steps 2–3) `D5`

---

## [Step 1] `step1_onoff_control.ino`

- **Principle**: Relay toggles `100% ON` when dry (`> 500`) and `0% OFF` when wet (`< 350`)
- **Key Concept**: Hysteresis dead band prevents rapid relay chattering near the threshold

---

## [Step 2] `step2_p_control.ino`

- **Principle**: Variable pump `PWM` output (`0–255`) proportional to moisture error
- **Equation**: `u = Kp × e` (`Kp = 0.5`, `SP = 400`)
- **Observation**: Steady-state offset persists when error becomes small near the setpoint

---

## [Step 3] `step3_pi_control.ino`

- **Principle**: Adds integral accumulation term to eliminate steady-state error
- **Equation**: `u = Kp × e + Ki × ∫e·dt` (`Kp = 0.5`, `Ki = 0.05`)
- **Anti-Windup**: Resets `integralSum = 0` whenever error is zero or negative (sufficiently moist)

---

## [Step 4] Thermal `PID` Simulation (`step4_pid_greenhouse_sim.py`)

- **Command**: `python en/week7/step4_pid_greenhouse_sim.py`
- **Output Plot**: `en/week7/step4_pid_result.png` (pure `#FFFFFF` background, 2×2 panels)
- **Model**: 1st-order thermal capacitance + 1st-order actuator lag (`Euler`, `dt = 3 s`, `0–180 min`)
- **Controller Gains**: `Kp = 0.45`, `Ki = 0.0018 s⁻¹`, `Kd = 25.0 s`, conditional integral band `|e| ≤ 2.5°C`

### Scenario 1: Greenhouse Heating (`8°C → 20°C`, `Tamb = 5°C`)

| Controller | Overshoot (`°C` / `%`) | Settling Time (`±0.5°C`) | Steady-State Error (`°C`) | `IAE` | Switches |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `On/Off` | `1.22` (`10.2%`) | Unsettled | `0.57` | `186.5` | `31` |
| `P` | `0.00` (`0.0%`) | Unsettled | `0.97` | `252.9` | `0` |
| `PI` | `0.40` (`3.3%`) | `24.1 min` | `0.00` | `102.4` | `0` |
| `PID` | `0.20` (`1.7%`) | `14.4 min` | `0.00` | `96.2` | `0` |

### Scenario 2: Cold-Room Cooling + Door-Open Load (`14°C → 2°C`, `105–113 min` `+3.0 kW`)

| Controller | Overshoot (`°C` / `%`) | Settling Time* (`±0.5°C`) | Steady-State Error** (`°C`) | `IAE` | Switches |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `On/Off` | `1.45` (`12.1%`) | Unsettled | `0.61` | `133.0` | `39` |
| `P` | `0.04` (`0.3%`) | Unsettled | `0.94` | `161.5` | `0` |
| `PI` | `1.22` (`10.2%`) | `19.1 min` | `0.00` | `83.2` | `0` |
| `PID` | `1.01` (`8.4%`) | `11.6 min` | `0.00` | `77.7` | `0` |

- Notes: Settling time (`*`) and SSE (`**`) measured before door disturbance (`0–104 min`, `85–104 min`)
- **Key Takeaway**: Relative to `PI`, `PID` cuts greenhouse overshoot by 50% and settling time by 40%, and cuts cold-room settling time by 39%
