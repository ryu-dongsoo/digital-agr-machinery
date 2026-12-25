# [Digital Agricultural Machinery] Week 13 AIX-PBL Lab Report

## 1. Student Information
- **Student ID**: 
- **Name**: 
- **Submission Date**: 

---

## 2. Lab Overview: Cold-Chain RSL/FEFO Prediction & Edge Vision Inference
- **Objective**: Quantitatively validate Remaining Shelf-Life (`RSL`) and `FEFO` dispatch priority from multi-lot cold-chain temperature/humidity/shock telemetry, and evaluate vision model generalization and edge inference latency.

---

## 3. [Part A] Cold-Chain RSL & FEFO Dispatch Analysis (`step2_coldchain_rsl_fefo_pbl.py`)

### 3.1 Multi-Lot 120-h Remaining Shelf-Life (`RSL`) Summary
| Lot ID | Intake Order (`FIFO`) | `RSL` at 120 h (days) | `FEFO` Dispatch Rank | Recommended Channel (Local Immediate vs. Long-Distance) |
| :---: | :---: | :---: | :---: | :--- |
| **LOT-A** | 1 | | | |
| **LOT-B** | 2 | | | |
| **LOT-C** | 3 | | | |
| **LOT-D** | 4 | | | |

### 3.2 Plot Attachment & Priority Reversal Discussion
- Required figure: `step2_rsl_fefo_result.png`
- Quantitative spoilage-risk reduction under `FEFO` vs. `FIFO` and batch inference latency (`ms`, Laptop CPU vs. shared GPU / `Jetson`):

---

## 4. [Part B] Vision Classification/Detection Generalization Test

| Test Condition | Normal Crop Rec. Rate (%) | Weed Rec. Rate (%) | Remarks (Occlusion / Lighting) |
| :---: | :---: | :---: | :--- |
| **Same as Training** | | | |
| **Changed Background** | | | |
| **Changed Lighting** | | | |

- Mitigation measures for dataset bias and field edge deployment (`Jetson` / lighting enclosure):

---

## 5. AI Usage & Physical Formula Verification (Mandatory)
| AI Tool | Scope of Assistance | Textbook & `Q₁₀`/`VPD` Formula Cross-Check Result |
| :--- | :--- | :--- |
| | | |
