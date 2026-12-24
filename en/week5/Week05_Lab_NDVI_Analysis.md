# Week 05 Lab: NDVI Computation & Vegetation Health Analysis

## Lab Overview
- **Objective**: Compute `NDVI` (Normalized Difference Vegetation Index) from multispectral bands (`RED`, `NIR`), visualize reflectance contrast, and segment stress-suspected management zones
- **Environment**: Python 3.x (required packages: `rasterio`, `numpy`, `matplotlib`)
- **Dataset**: `sample_rgb.jpg`, `sample_red.tif`, `sample_nir.tif` (`256 × 256 px`, `Float32`, simulated educational bands · `EPSG:4326` nominal origin `126.852°E, 35.786°N`)
- **Format**: Step-by-step Python automation of QGIS raster workflows with auto-saved plots

---

## Step-by-Step Guide

### [Step 1] `step1_ndvi_calculation.py` (NDVI Numerical Calculation)
- **Purpose**: Read single-band GeoTIFF files (`sample_red.tif`, `sample_nir.tif`), apply `NDVI` formula, and write `output_ndvi.tif`
- **Key Syntax**:
  - GeoTIFF raster I/O via `rasterio.open()`
  - NumPy array calculation: `NDVI = (NIR - RED) / (NIR + RED)`
  - Zero-denominator guard using `np.where(bottom == 0, 0, ...)`
- **Output**: `output_ndvi.tif` (`Float32`, theoretical range `-1.0 ~ 1.0`) and `step1_result.png` (`RGB` vs `NDVI`)

### [Step 2] `step2_colormap_visualization.py` (3-Panel Comparison)
- **Purpose**: Compare `RED` band, `NIR` band, and color-coded `NDVI` chart side by side
- **Key Concept**: Healthy vegetation absorbs `RED` (dark) and reflects `NIR` (bright) → strong `NDVI` contrast
- **Color Scale**: `RdYlGn` (red–yellow–green) with `vmin=-0.2`, `vmax=0.9`
- **Output**: `step2_result.png`

### [Step 3] `step3_polygon_extraction.py` (Fixed-Threshold Zone Segmentation)
- **Purpose**: Convert `NDVI` values into a binary treatment mask (`0` or `1`)
- **Key Logic**: Exclude bare soil (`NDVI ≤ 0.20`), flag stressed vegetation via `(NDVI > 0.2) & (NDVI < threshold)`
- **Measured Result (`threshold=0.45`)**: Flagged `12,395 px` (`18.91%` of total `65,536 px`, `32.22%` of vegetation)
- **Output**: `step3_result.png`

### [Step 4] `step4_interactive_ndvi_slider.py` (Interactive Threshold Slider)
- **Purpose**: Adjust `NDVI` threshold (`0.20 ~ 0.80`) interactively to examine decision-boundary sensitivity
- **Key Syntax**: `matplotlib.widgets.Slider`, `on_changed` callback, `im2.set_data(new_mask)`, `fig.canvas.draw_idle()`
- **Output**: Initial state (`0.45`) saved as `step4_result.png`

---

## Sample Dataset Measured Statistics (`256 × 256 = 65,536 px`)

| Metric | Min | Max | Mean | Median | Std Dev |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `RED` Band | `0.0100` | `1.0000` | `0.3404` | - | `0.2546` |
| `NIR` Band | `0.0471` | `1.0000` | `0.5771` | - | `0.1570` |
| `NDVI` Output | `0.0000` | `0.9612` | `0.3800` | `0.3537` | `0.3612` |

- **Non-vegetation excluded (`NDVI ≤ 0.20`)**: `27,067 px` (`41.30%`)
- **Stress-suspected zone (`0.20 < NDVI < 0.45`)**: `12,395 px` (`18.91%`)
- **Healthy vegetation (`NDVI ≥ 0.45`)**: `26,074 px` (`39.79%`)

---

## Notes
- **Package Setup**: Install dependencies with `pip install rasterio numpy matplotlib`
- **File Placement**: Keep `sample_red.tif`, `sample_nir.tif`, and `sample_rgb.jpg` alongside the scripts
- **Interpretation Caution**: Simulated conversion (`NIR ≥ RED`) yields no negative `NDVI` · bottom-right dark shadow (`RED=0.01` clipped) causes overestimated `NDVI`
