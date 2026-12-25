# Week 14 Lab: AIX-PBL Team Capstone Validation & Data Governance Debate

## 🎯 Lab Overview
- **Objective**: Synthesize the 6-layer digital agricultural machinery architecture (power, sensing, communication, edge AI/control, actuation, monitoring) into an **AIX-PBL problem-solving system design**, validate quantitative feasibility, and debate data governance and right-to-repair ethics.
- **Format**: `AIX-PBL` Team Capstone Presentations (Periods 1–2) & Data Governance Debate (Period 3).
- **Design Sheet**: [`templates/capstone_system_sheet_en.md`](../../templates/capstone_system_sheet_en.md)

---

## 🛠 [Step 1] Commercial Technology Benchmark Analysis
1. **Benchmark Candidates**:
   - **Track A (Smart Field Machinery & Robotics)**: Daedong/TYM autonomous tractors, John Deere 8R & See & Spray, Monarch electric tractor, Fendt Xaver swarm robots.
   - **Track B (Post-Harvest Cold-Chain & Smart APC)**: Agricultural Processing Center (`APC`) cold-room telemetry, temperature/humidity (`VPD`)/shock-based Remaining Shelf-Life (`RSL`) prediction, and `FEFO` dispatch management.
2. **Comparison Criteria**:
   - Target field problem (labor shortage, chemical reduction, post-harvest spoilage reduction).
   - Sensor suite, network protocol (`ISOBUS`/`MQTT`/`LoRaWAN`), and edge inference hardware (`Jetson`/`MCU`).

---

## 🏗️ [Step 2] AIX-PBL 6-Layer System Integration Design
Each team selects Track A or Track B and completes quantitative system specifications:

1. **Problem Definition**: Target crop, operating environment, and quantitative engineering target (field efficiency gain, spray saving, or spoilage-loss reduction).
2. **Perception & Network**: Multimodal sensor selection, sampling rate, and communication bandwidth budget.
3. **Decision & Edge Compute**: Path tracking / variable-rate control or physics-informed `Q₁₀` + ML `RSL`/`FEFO` dispatch logic, including latency (`ms`) and power verification.
4. **Actuation & Economics**: Actuator/dispatch specifications, initial cost, and `TCO` break-even period.

---

## 🛡️ [Step 3] Reliability & Fail-Safe Design
1. **Fault Scenarios**: Sensor occlusion, `GNSS` dropout, wireless disconnection, or cold-room cooling fault.
2. **Countermeasures**: Emergency stop, sensor redundancy, local offline buffering with batch recovery, and operator alerts.

---

## 📝 [Step 4] Data Governance Reflection & Report Submission
Complete [`Week14_Lab_Report_Template.md`](Week14_Lab_Report_Template.md) addressing:
- **Data Ownership**: Ownership and benefit-sharing rules for farm and `APC` operational datasets.
- **Right to Repair**: Engineering trade-offs between manufacturer `DRM`/safety locks and farmer repairability.
- **AI Verification Disclosure**: AI tools used, scope, and textbook/physical unit verification records.
