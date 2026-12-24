# [Week 2 Lab] Tractor Power Systems & 10-Year TCO Analysis

- **Course**: *Introduction to Digital Agricultural Machinery* (`디지털농업기계개론`, 2027-1)
- **Author**: Dongsoo Ryu · Department of Biosystems Machinery Engineering, Jeonbuk National University (`ryudongsoo@jbnu.ac.kr`)
- **Official Repository**: `https://github.com/ryu-dongsoo/digital-agr-machinery`

---

## 1. Lab Overview

- Quantitative 10-year Total Cost of Ownership (`TCO`) comparison: 100 HP-class (~75 kW) **diesel** vs **electric** tractor
- Cumulative cost curves and break-even year calculation across purchase, energy, and maintenance costs
- Sensitivity analysis for purchase subsidy (0–40%), annual operating hours, diesel price, and heavy-load adjustment
- Cumulative operational `CO₂` emissions check and equal-duty engineering note

---

## 2. Core Equations (Unicode Notation)

- `TCO(n) = P₀ + ∑ [t=1..n] (C_energy,t + C_maint,t)`
  - `P₀`: Initial purchase price (`P₀ × (1 − r)` with subsidy rate `r`)
  - `C_energy,t`: Annual energy cost (`hourly rate × unit price × annual hours`)
  - `C_maint,t`: Annual consumables and maintenance cost (oil, filters, DEF, etc)
- Continuous break-even year: `t_BE = (P_E − P_D) ÷ (C_D,yr − C_E,yr)`
- Operational `CO₂`: `E_CO₂ = hourly consumption × annual hours × EF ÷ 1,000` (unit: `t CO₂/yr`)

---

## 3. Lab Reference Assumptions (100 HP Class)

| Parameter | Diesel (LS MT7 class ref) | Electric (Monarch MK-V class ref) | Note |
| :--- | :---: | :---: | :--- |
| Initial price (`P₀`) | 80M KRW | 120M KRW | 84M KRW with 30% subsidy |
| Energy consumption | 15 L/h | 20 kWh/h (heavy: 40 kWh/h) | Heavy-load check included |
| Energy unit price | 1,800 KRW/L | 200 KRW/kWh | Sensitivity: 2,500 KRW/L |
| Annual maintenance | 2.0M KRW/yr | 0.5M KRW/yr | Fewer drivetrain parts |
| Emission factor (`EF`) | 2.58 kg CO₂/L | 0.459 kg CO₂/kWh | IPCC/GIR reference |

---

## 4. Execution Instructions

```bash
# Install required libraries
pip install matplotlib numpy

# Run simulation (auto-saves pure white 2x2 PNG)
python step1_tco_analysis.py
```

- Output figure: `step1_tco_result.png` (2×2 comparison chart, `#FFFFFF` background)

![100 HP Diesel vs Electric Tractor 10-Year TCO, Subsidy & CO2](step1_tco_result.png)

---

## 5. Summary of Computed Results (1,000 h/yr Base Case)

| Scenario | 10-yr TCO | Net Savings vs Diesel | Break-even Year | 10-yr Operational CO₂ |
| :--- | :---: | :---: | :---: | :---: |
| Diesel (15 L/h, 1,800 KRW/L) | 370M KRW | Baseline | Baseline | 387.0 t |
| Electric, no subsidy (20 kWh/h) | 165M KRW | 205M KRW | 1.63 yr | 91.8 t (−76.3%) |
| Electric, 30% subsidy (20 kWh/h) | 129M KRW | 241M KRW | 0.16 yr | 91.8 t (−76.3%) |
| Electric, heavy load (40 kWh/h) | 205M KRW | 165M KRW | 1.95 yr | 183.6 t (−52.6%) |

- **Sensitivity 1 (500 h/yr)**: Diesel 235M KRW vs Electric 145M KRW, break-even **3.08 yr**
- **Sensitivity 2 (Diesel 2,500 KRW/L, 1,000 h/yr)**: Diesel 475M KRW, break-even **1.14 yr**
- **Instant price parity subsidy**: `(120 − 80) ÷ 120 = 33.3%` (40M KRW subsidy)
- **Engineering caveat**: Reference lab assumptions only; field decisions also require tax-free fuel price, battery replacement, charger capex, and manufacturing emissions

---

## 6. Self-Task Extensions

1. Test `500 h/yr` and `1,500 h/yr` and record break-even shifts
2. Add a mid-life battery pack replacement (e.g., 25M KRW at Year 8) and recompute 10-yr `TCO`
3. Apply tax-free agricultural diesel (e.g., 1,100 KRW/L) and inspect break-even delay
4. Evaluate equal mechanical work (15 L/h diesel ≈ 58 kWh/h electric) for field realism

---

- **Acronyms**: `TCO` (Total Cost of Ownership), `DEF` (Diesel Exhaust Fluid), `EF` (Emission Factor)
- **[Return to Discussion & Quiz Bank](../../en/QUIZ_BANK.md)**
