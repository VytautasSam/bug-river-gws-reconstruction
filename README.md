# Estimating groundwater storage with machine learning methods using GRACE total water storage and hydrogeological and meteorological predictors

Bug River Basin — manuscript reproduction.

This repository contains the notebook implementation of the manuscript's methods (Section 3), reported analytical results (Section 4), and Figures 3–10. It does not generate additional research figures, unreported exploratory tests, or internal development diagnostics.

## Run the notebook

### Google Colab

After publishing the repository as `VytautasSam/bug-river-gws-reconstruction`, open the notebook through [Google Colab](https://colab.research.google.com/github/VytautasSam/bug-river-gws-reconstruction/blob/main/GWS_Bug_River_Reproduction.ipynb). The link is prospective until the repository is accessible.

Alternatively, upload `GWS_Bug_River_Reproduction.ipynb` directly to Colab. Select a CPU runtime and run all cells. The input is automatically downloaded through the original Google Drive file ID; a local Parquet override is supported. Download the run outputs before the runtime is reset.

### Local Jupyter

Use Python 3.11 or 3.12:

```bash
git clone https://github.com/VytautasSam/bug-river-gws-reconstruction.git
cd bug-river-gws-reconstruction
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
```

Open the notebook and run all cells from a clean kernel. For headless execution:

```bash
mkdir -p outputs
jupyter nbconvert --to notebook --execute GWS_Bug_River_Reproduction.ipynb \
  --ExecutePreprocessor.timeout=-1 \
  --output executed_notebook.ipynb --output-dir outputs
```

The proposed dependency pins are not the recovered versions of the historical execution. A full workflow run with the original input has not been verified in the packaging environment. The notebook records the actual package versions and input SHA-256 for each run.

## Input and analysis

The repository uses the original coordinate-linked monthly Parquet dataset. The source remains read-only. If the Google Drive download is unavailable, supply the authorized original file at `data/1_data_for_ml.parquet`, set `LOCAL_ML_PARQUET` in the first code cell, or set `GWS_INPUT_PARQUET` to its path. See [data/README.md](data/README.md).

The workflow preserves the manuscript's historical modelling identifier, `cell01_id`, pre-2021 RF tuning and two-stage recursive selection, independent 2021–2023 temporal holdout, spatial–future validation, production RF reconstruction, monthly power-1 IDW, SHAP interpretation, harmonic analyses, and GWS–TWS indices. The matched-population, outside-block IDW and no-TWS comparisons cited by the manuscript are included.

## Figures

| Figure | Content |
|---|---|
| 3 | Monitoring network and model grid |
| 4 | Observed versus predicted GWS before and after selection |
| 5 | Rolling CV and independent holdout time series |
| 6 | Spatial reconstruction and residual correction |
| 7 | Final RF+IDW reconstruction time series |
| 8 | SHAP interpretation |
| 9 | Selected predictor maps |
| 10 | Spatial characteristics of reconstructed GWS |

All eight figures are generated from the current run. Manuscript numbering is preserved.

## Outputs

Each run creates a timestamped directory under `outputs/` (or `/content/outputs/` in Colab), containing:

- Figures 3–10, PNG at 300 dpi.
- Manuscript Tables 1–4.
- The cited supplementary comparisons and analytical result tables corresponding to Sections 4.3–4.5.
- The analysis-ready reconstruction Parquet dataset with GWS observations, raw RF predictions, interpolated residuals, corrected and filled GWS, predictors, geometry and flags.
- A run manifest with software versions, input SHA-256, parameters, predictors, monitoring locations and validation metrics.
- A verified figures/tables ZIP; the full reconstruction Parquet is saved separately.

Verified zone/aquifer labels and common P/ET units are required before the corresponding hydrogeological or dry/wet comparisons can be interpreted. Dry/wet regime calculations are not included. As in the manuscript, the conversion to mm is conditional on confirming the upstream storage units.

## Repository checks

```bash
python scripts/check_notebook.py
```

GitHub Actions runs the same structural checks. They do not establish numerical reproduction or model performance.

Before public release, confirm input sharing rights and the agreed authorship, citation and licensing.
