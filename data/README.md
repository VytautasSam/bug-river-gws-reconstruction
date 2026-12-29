# Input data

This directory intentionally contains no research dataset. Use an authorized, exact copy of the original coordinate-linked ML Parquet as `1_data_for_ml.parquet`, or set `LOCAL_ML_PARQUET` in the notebook (or `GWS_INPUT_PARQUET`).

With no local override, the notebook attempts to download the historical input using its original Google Drive file ID. Availability depends on sharing permissions and network access. The original source is read-only.

## Input contract

The notebook explicitly checks that the original spatial join is preserved:

- Monthly unique keys: `cell01_id`, `cell_01`, `date`; months must be consecutive within each model cell.
- Crosswalk/provenance: `reference_grid_id`, `gws_cell_id`, `gws_join_method`, `gws_source_lon`, `gws_source_lat`, `ref_lon`, `ref_lat`, `lon_centroid`, `lat_centroid`.
- Model target and inputs: `gws`, `y_final_runoff` (TWS), `P`, `ET`, `SM`, `R` or `Q` (runoff), `elevation`, `Sy`, `lith_percent`.
- Valid geographic cell polygon geometry for maps and spatial analysis.
- Optional upstream groundwater level: `gwl`, `gwl_imputed` or other source-supported imputation columns. GWL imputation is reporting-only.

The historical key `cell01_id` is used for model grouping. The source grid and the reference grid IDs are provenance fields; do not directly join them on raw ID equality with the TWS model grid.

The optional author-verified hydrogeological lookup can be supplied through `ZONE_LOOKUP_CSV`. Inspect the analytical classification cell for accepted columns. No fabricated classes are used if the lookup is absent.

The notebook checks input consistency and computes the actual SHA-256 digest. If available, provide the verified historical digest with `GWS_INPUT_SHA256`.

Do not commit data files or cache contents to Git before confirming permissions.
