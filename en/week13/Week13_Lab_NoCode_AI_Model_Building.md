# Week 13 Lab: Agricultural AI, Edge Inference & Cold-Chain Shelf-Life (RSL/FEFO) AIX-PBL

## 📺 Reference Video
- **Recommended**: [Google Teachable Machine Guide](https://youtu.be/T2qQGqZxkD0)

---

## 🎯 Lab Overview
- **Objectives**:
  1. Analyze multi-lot fruit cold-chain temperature, humidity (`VPD`), and shock acceleration telemetry (`sample_coldchain_lots.csv`) in Python to predict **Remaining Shelf-Life (`RSL`)** via `Q₁₀` kinetics and shock penalties, and verify spoilage-risk reduction under **First-Expired, First-Out (`FEFO`)** vs. **First-In, First-Out (`FIFO`)** dispatch (**Core AIX-PBL Lab**).
  2. Practice crop/weed vision classification & detection (`Teachable Machine` & `YOLOv8`) and compare batch inference latency (`ms`) between laptop CPUs and shared GPU workstations / embedded edge devices (`NVIDIA Jetson`).
- **Submission**: Private **GitHub Classroom (`week13_coldchain_rsl_pbl`)** repository via LMS link (automated `pytest` check + `SUBMISSION_REPORT.md`).

---

## 💻 [Part A · Core AIX-PBL] Cold-Chain RSL Prediction & FEFO Dispatch (`step2_coldchain_rsl_fefo_pbl.py`)

### 1. Inspect Benchmark Telemetry (`sample_coldchain_lots.csv`)
This de-identified educational benchmark dataset tracks 4 apple intake lots (`LOT-A`–`LOT-D`, initial `RSL = 28.0 days`) across 120 hours (`6-hour` intervals):
- `LOT-A` (Intake #1): Optimal cold storage (`0.8 °C`, `90% RH`, peak shock `0.9 g`)
- `LOT-B` (Intake #2): Standard storage (`2.4 °C`, `86% RH`, single `3.4 g` dock bump)
- `LOT-C` (Intake #3): 36-h precooling delay (`12.5 °C`, `70% RH`) + two transit shocks (`4.2 g`, `4.8 g`)
- `LOT-D` (Intake #4): Moderate transfer warm-up (`6.5 °C`, `78% RH`) + one `3.6 g` shock

### 2. Run Simulation & Verify Priority Reversal
```bash
python step2_coldchain_rsl_fefo_pbl.py
```
1. Check console outputs for 120-h remaining `RSL`, `FIFO` vs. `FEFO` dispatch priority reversal, and 1,000-lot vectorized batch inference latency (`ms`).
2. Open `step2_rsl_fefo_result.png` and explain why **`LOT-C` (3rd intake under `FIFO`) must be dispatched 1st (`FEFO #1`)** relative to the `18-day` long-distance retail cutoff.
3. Compare execution latency on your personal laptop versus the shared GPU workstation or `NVIDIA Jetson` edge computing board.

### 3. Complete GitHub Classroom Autograded Starter (`week13_coldchain_rsl_pbl`)
1. Implement `q10_rate_multiplier`, `predict_remaining_shelf_life_days`, and `rank_fefo_dispatch` in `assignment.py`.
2. Verify locally before pushing:
   ```bash
   pytest tests/test_week13.py -q
   ```

---

## 📸 [Part B · Vision & Edge Inference] Crop/Weed Classification & YOLOv8 Detection

### [Step 1] Teachable Machine Training
1. Open [Teachable Machine](https://teachablemachine.withgoogle.com/train/image) (`Image Project` → `Standard image model`).
2. Collect samples for **Class 1 (Normal Crop)**, **Class 2 (Weed Proxy)**, and **Class 3 (Background)** across varied angles and lighting, then train the classifier.
3. Test occlusion and lighting changes; optionally export `Keras (.h5)` and run `step1_tm_model_load.py`.

### [Step 2] YOLOv8 Real-Time Detection (`step0_yolo_vision_test.py`)
```bash
pip install ultralytics opencv-python
python step0_yolo_vision_test.py
```
- Measure per-frame inference latency (`ms`) and evaluate real-time constraints for a field sprayer traveling at `2 m/s`.

---

## 📝 Submission Checklist
- [ ] Pass all unit tests via `pytest tests/test_week13.py -q`
- [ ] Attach `step2_rsl_fefo_result.png` and quantitative `FIFO` vs. `FEFO` dispatch analysis
- [ ] Discuss vision dataset bias and embedded edge (`Jetson`) latency/power trade-offs
- [ ] Disclose **AI tools used, scope, and textbook/`Q₁₀` physical unit cross-checks** at the end of `SUBMISSION_REPORT.md`
