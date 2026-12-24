# [Week 3] Agricultural Machinery Network (CAN-FD & ISO 11783) Data Decoding Lab

> **Course**: ***Introduction to Digital Agricultural Machinery*** (`디지털농업기계개론`) · Jeonbuk National University  
> **Author**: Dongsoo Ryu · Department of Biosystems Machinery Engineering, Jeonbuk National University (`ryudongsoo@jbnu.ac.kr`)  
> **Repository**: `https://github.com/ryu-dongsoo/digital-agr-machinery`

---

## 1. Lab Overview

- **Objective**: Decode raw **CAN (ISO 11898)** and **J1939 / ISO 11783 (ISOBUS)** frames into engineering units in Python
- **Scope**: 29-bit CAN ID bitwise parsing (`Priority`, `PGN`, `SA`), Little-Endian assembly, scale/offset conversion, time-series plotting
- **Data Notice**: Every frame in this lab is a classroom synthetic **`[Sample Log]`** rather than live field telemetry

---

## 2. Core Concepts and Supported PGN Table

- **29-bit CAN ID Layout**: `Priority (3 bits)` | `EDP (1 bit)` | `DP (1 bit)` | `PF (8 bits)` | `PS (8 bits)` | `SA (8 bits)`
  - `PDU1 (PF < 240)`: `PS` carries Destination Address (`DA`); mask lower 8 bits to `0x00` when computing `PGN`
  - `PDU2 (PF ≥ 240)`: `PS` carries Group Extension (`GE`); keep inside `PGN`
- **Preferred Source Addresses (`SA`)**: Engine #1 `0x00`, VT(`UT`) `0x26`, TECU `0xF0`, TC `0xF7`, FS `0xF8`

| PGN (dec) | Acronym | SPN and Signal | Byte Position (Order) | Scale / Offset | Unit |
| :---: | :---: | :--- | :---: | :---: | :---: |
| `61444` | `EEC1` | `SPN 190` Engine Speed | Bytes 4–5 (LE) | `0.125` / `0` | `RPM` |
| `65091` | `RPTO` | `SPN 1883` Rear PTO Speed | Bytes 1–2 (LE) | `0.125` / `0` | `RPM` |
| `65265` | `CCVS` | `SPN 84` Wheel-Based Vehicle Speed | Bytes 2–3 (LE) | `1/256` / `0` | `km/h` |
| `65262` | `ET1` | `SPN 110` Engine Coolant Temp | Byte 1 (1 Byte) | `1` / `-40` | `°C` |
| `65128` | `VF` | `SPN 1638` Hydraulic Oil Temp | Byte 1 (1 Byte) | `1` / `-40` | `°C` |

---

## 3. Execution Procedure

### [Step 1] Run Python Decoder and Generate Chart

```bash
cd en/week3
python step1_can_decoder.py
```

- **Outputs**: 3 baseline verification frames + 55-frame time-series `[Sample Log]` (`t = 0–100 s`) + `step1_can_result.png` (pure white `#FFFFFF`, 58 total frames)

### [Step 2] Verified Output Summary (`[Sample Log]`)

| Category | Signal / ID | Decoded Output | Note |
| :--- | :--- | :--- | :--- |
| Baseline 1 | `0CF00400` (`PGN 61444`, `SA 0x00`) | `1240.75 RPM` | `Priority 3` · Engine speed |
| Baseline 2 | `18FEEE00` (`PGN 65262`, `SA 0x00`) | `168 °C` | `0xD0(208) - 40` · Overheat example |
| Baseline 3 | `18FEF100` (`PGN 65265`, `SA 0x00`) | `26.36 km/h` | `0x1A5B(6747) / 256` |
| Time-Series (55) | Peak Engine / Rear PTO | `1900.00 RPM` / `550.00 RPM` | Peak load at `t = 70 s` |
| Time-Series (55) | Peak Speed / Coolant / Hyd Oil | `8.50 km/h` / `96 °C` / `87 °C` | Alerts at `t = 70 s` (coolant), `80 s` (hyd) |
| PDU1 Check | `18EA26F7` (`PF=0xEA`, `DA=0x26`) | `PGN = 59904` | `0xEA00` (`DA` masked out) |

![CAN / ISO 11783 Sample Log Decoded Results](step1_can_result.png)

---

## 4. Analysis and Extension Tasks

1. Prove manually via bit shifts (`>> 26`, `>> 8`) and masks (`& 0x07`, `& 0x3FFFF`, `& 0xFF`) that `0CF00400` yields `Priority = 3`, `PGN = 61444`, `SA = 0x00`
2. Explain why raw byte `0xD0` in `18FEEE00` decodes to `168 °C` using the `-40 °C` offset and valid range (`-40–210 °C`)
3. Discuss why `0xFF` (or `0xFFFF`) requires `N/A` exception handling for `0CFE43F0` (Rear PTO) and `18FE68F0` (Hydraulic Oil Temp)
4. Verify by bitwise logic that `PDU1` frame `18EA26F7` produces `PGN = 59904`, contrasting it with `PDU2` broadcasts

---

## 5. Submission and Interpretation Guide

- **Submission Path**: Personal GitHub Classroom repo (`en/week3/` updated script, `step1_can_result.png`, short lab report)
- **Scalability**: Extend the `PGN` lookup table with steering angle, fuel rate, or hitch position for unified implement monitoring
- **AI Disclosure**: State AI tool name, scope, and cross-checks against `ISO 11783` / `SAE J1939` at the end of your report

---

📌 **[Return to Discussion & Quiz Bank](../../en/QUIZ_BANK.md)**
