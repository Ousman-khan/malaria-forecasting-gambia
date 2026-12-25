# Input data for district-level malaria forecasting in The Gambia

## Data availability

The study used aggregated monthly malaria surveillance records from the Health Management Information System (HMIS), Directorate of Planning, Ministry of Health, The Gambia, together with meteorological observations from the Department of Water Resources and district population estimates. The surveillance records contain no individual patient information.

The HMIS authorisation covers access and use for the stated research purpose. It does not establish permission for public redistribution. The repository therefore provides the input specification without the study records, processed datasets or district-level predictions.

Researchers seeking surveillance data should direct enquiries to the HMIS Unit, Directorate of Planning, Ministry of Health, The Gambia. Enquiries about meteorological observations should be directed to the Department of Water Resources. Access is subject to the relevant data providers' requirements.

## Monthly input file

The analysis starts from a combined, analysis-ready CSV file, not separate surveillance and station extracts. The recommended local path is `Data/Raw/DatasetR.csv` relative to the project root. With one copy under the project root, Notebooks 01, 02 and 08 locate the file automatically. If multiple copies exist, set `source_relative` in Notebooks 01 and 02 and `SOURCE` in Notebook 08 to the same project-relative path.

Each row represents one HMIS health district in one calendar month. The study panel covers 41 districts and 108 consecutive months from January 2013 to December 2021, giving 4,428 unique district-months. The notebooks check this calendar explicitly.

### Required columns

The header below lists the nine required fields. Column names are case-sensitive.

```csv
District,Year,Month,Total_cases,Min_tem,Max_temp,Total_rainfall,Rel_humidity,Pop_Size
```

| Column | Format | Definition |
|---|---|---|
| `District` | Non-empty text | Consistent HMIS district name or identifier across months |
| `Year` | Integer | Calendar year, 2013–2021 |
| `Month` | Text | Three-letter English month abbreviation, Jan–Dec |
| `Total_cases` | Non-negative integer | Reported malaria cases in the district during the month |
| `Min_tem` | Numeric | Minimum temperature (°C) |
| `Max_temp` | Numeric | Maximum temperature (°C) |
| `Total_rainfall` | Numeric | Monthly rainfall (mm) |
| `Rel_humidity` | Numeric | Relative humidity (%) |
| `Pop_Size` | Positive numeric | District population estimate (people) |

The source spelling `Min_tem` is intentional. The additional `Deaths` field in the study extract is neither required nor used as a predictor.

## Preparation and forecasting

All required values must be present, and numeric values must be finite. A missing case count is not equivalent to a reported zero. The notebooks do not perform upstream station-to-district matching or weather imputation. The completed input file alone cannot establish how earlier gaps were filled or when reports became available.

Notebook 01 constructs histories separately within each district. January–March 2013 supply the first three months of history. The resulting modelling panel covers April 2013 to December 2021 (4,305 district-months). Notebook 01 writes two local files:

- `Data/Processed/malaria_modelling_dataset.csv`: the target month, reported case count and 24 candidate predictors.
- `Data/Processed/malaria_feature_sets.json`: the predictor lists for F1, F2 and F3.

Notebook 04 uses prior observations for one-month-ahead forecasts and assumes the target year's population estimate is available. Notebooks 06 and 07 use population at the forecast origin and a common target calendar beginning in July 2013 for forecasts one to three months ahead.

## Geographic inputs

Notebook 03 runs independently of the monthly CSV. It uses the GADM 4.1 boundary file `gadm41_GMB.gpkg`, the nine station coordinates listed in the notebook and two Natural Earth layers. The boundary file must be supplied separately. The notebook caches the Natural Earth archives under `Data/Geography/`. No separate station CSV is required. The seven mapped administrative areas are distinct from the 41 HMIS reporting districts.
