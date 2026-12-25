# Synthetic district-month data

`synthetic_malaria.csv` contains 4,428 fictional records for 41 artificial districts (`SYN_01` to `SYN_41`) from January 2013 to December 2021. It follows the nine-column [input specification](../../docs/input_data_schema.md). The calendar and dimensions match the software checks. District codes have no correspondence to HMIS districts.

The [generator](../../scripts/generate_synthetic_data.py) uses a fixed random seed (2026), arbitrary seasonal functions, simulated population growth and random variation. Counts depend on a simulated seasonal signal, the preceding synthetic count and noise. No study records, fitted parameters or observed weather measurements are used. The simulated values are not estimates of transmission, disease burden or forecast skill in The Gambia.

## Run the software test

From the repository root, open [Notebook 00](../../notebooks/00_synthetic_smoke_test.ipynb) in Jupyter and run all cells in order. The bundled CSV is ready to use. The test requires no study files, network access or map boundaries.

The four checks cover:

1. Agreement between the bundled CSV and the generator.
2. District histories, the modelling panel and predictor sets in Notebook 01.
3. Temporal validation, preprocessing, model fitting and forecasts in Notebook 04 using CHECK mode.
4. The seasonal naïve benchmark and annual RMSE, MAE and R².

Notebook 00 runs the code from Notebooks 01 and 04 in temporary directories. The original notebooks and study outputs remain unchanged. The test does not execute the full tuning grid, mapping, uncertainty analysis, sensitivity analyses or publication exports. Passing confirms that the tested code runs on synthetic data; it does not reproduce or validate the manuscript results.

## Optional regeneration

The generator uses the Python standard library. To regenerate the CSV, move the existing synthetic CSV outside the repository and run the following command from the repository root:

```bash
python scripts/generate_synthetic_data.py
```

The generator refuses to overwrite an existing file.
