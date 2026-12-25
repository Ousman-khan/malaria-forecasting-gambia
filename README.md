# District-level malaria forecasting in The Gambia

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25635361.svg)](https://doi.org/10.5281/zenodo.25635361)

This repository contains the Python notebooks for a study of monthly reported malaria cases across 41 HMIS health districts in The Gambia from January 2013 to December 2021. The analysis compares linear regression, support vector regression, random forest and gradient boosting with a seasonal naïve benchmark.

**To test the code without study data**, run [Notebook 00](notebooks/00_synthetic_smoke_test.ipynb) using the included synthetic dataset. **To reproduce the study analyses**, follow the [full workflow](#full-analysis) with authorised access to the study inputs.

## Software environment

The study used Python 3.9.7. [requirements.txt](requirements.txt) records the package versions used for analysis, mapping and notebook execution. From the repository root, install the packages in a dedicated environment and start Jupyter:

```bash
python -m pip install -r requirements.txt
python -m notebook
```

## Synthetic reproducibility test

Open [Notebook 00](notebooks/00_synthetic_smoke_test.ipynb) and run all cells in order. The notebook uses the [synthetic CSV](Data/Synthetic/synthetic_malaria.csv) bundled with the repository. No study records, geographic boundary files or separate data generation step are required.

The test runs the data preparation and model development code from Notebooks 01 and 04 in a temporary directory. Four **PASS** messages confirm that:

1. The 4,428 fictional district-months agree with the [generator](scripts/generate_synthetic_data.py).
2. The modelling panel contains 4,305 rows and the three expected predictor sets.
3. The reduced model search completes the temporal validation splits and produces 13,284 forecasts, including the benchmark.
4. The seasonal naïve forecasts and annual performance scores agree with independent calculations.

The [synthetic data documentation](Data/Synthetic/README.md) describes the simulation and its scope. The test verifies software execution, not the numerical results or forecast accuracy reported in the study.

## Full analysis

The workflow begins with an analysis-ready monthly panel. It does not construct the panel from separate surveillance and meteorological station files. The [input data specification](docs/input_data_schema.md) describes the required fields, units and calendar.

Place the authorised input at `Data/Raw/DatasetR.csv` in a local working copy. Run the following notebooks in numerical order, using the same Python environment throughout. Notebook 00 is independent of this sequence.

| Notebook | Purpose |
|:---|:---|
| [01 · Data preparation](notebooks/01_malaria_data_preparation_and_feature_engineering.ipynb) | Check monthly coverage, construct district-specific histories and define candidate predictor sets. |
| [02 · Descriptive analysis](notebooks/02_malaria_descriptive_analysis.ipynb) | Summarise the surveillance panel and produce Table 1 and Figures 2–3. |
| [03 · Study area](notebooks/03_malaria_study_area_mapping.ipynb) | Map administrative areas and nine meteorological stations for Figure 1. |
| [04 · Model development](notebooks/04_malaria_model_development_and_validation.ipynb) | Select predictors and hyperparameters within temporal training windows and generate held-out forecasts. |
| [05 · Performance and uncertainty](notebooks/05_malaria_performance_and_uncertainty.ipynb) | Evaluate annual performance and estimate paired differences using a circular block bootstrap. |
| [06 · Forecast horizons](notebooks/06_malaria_forecast_horizons_and_predictor_contribution.ipynb) | Compare one-, two- and three-month forecasts and quantify changes in error after predictor removal. |
| [07 · Forecast robustness](notebooks/07_malaria_target_transformation_and_forecast_robustness.ipynb) | Compare target transformations and assess the sensitivity of support vector regression to the tuning grid. |
| [08 · Figures and tables](notebooks/08_malaria_publication_figures_and_tables.ipynb) | Produce Figures 4–7, Supplementary Figures S1–S2, Tables 2–3 and Supplementary Tables S1–S7. |

**Mapping.** Notebook 03 runs independently of the forecasting analysis. It requires the GADM 4.1 file `gadm41_GMB.gpkg`, supplied separately. It downloads two Natural Earth archives unless they are already available in `Data/Geography/`. Station coordinates are included in the notebook.

**Run modes.** Notebooks 04, 06 and 07 use `FULL` for the study analyses. The smaller `CHECK` runs test software execution only. Completed checkpoints can be reused with matching settings. Notebook 07 requires a matching Notebook 06 run. Notebooks 05 and 08 use completed `FULL` results.

**Outputs.** Notebook 01 writes the modelling panel and predictor definitions to `Data/Processed/`. Subsequent notebooks write local outputs under `Results/`. Notebook 08 creates a timestamped folder under `Results/Publication/` containing figures, captions, CSV tables, LaTeX fragments and source run identifiers.

## Forecast design

The primary analysis evaluates rolling one-month-ahead forecasts for 2019, 2020 and 2021. All districts for a given month remain together. For each test year, the three preceding calendar years serve as inner validation periods for predictor-set and hyperparameter selection.

Fitted models remain fixed within each test year. Observed histories update monthly, so the twelve forecasts do not share a single forecast date. The seasonal naïve benchmark uses the reported count for the same district and month one year earlier. The lead-time analysis fits separate models for each horizon.

## Data availability

The study used aggregated surveillance records from the Health Management Information System (HMIS), Directorate of Planning, Ministry of Health, The Gambia, together with meteorological observations from the Department of Water Resources and district population estimates.

The authorisation for research use does not establish permission for public redistribution. The study inputs, processed records and district-level predictions are not distributed with the code. Enquiries about access should be directed to the relevant data providers listed in the [data availability and input specification](docs/input_data_schema.md#data-availability).
