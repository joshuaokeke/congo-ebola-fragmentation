# Notebook index

Run in the order listed. Each notebook sets `PROJECT_ROOT` at the top; change it once per
notebook to point at your own project folder.

## 01_acquisition

| Notebook | Purpose |
|---|---|
| `Congo_River_Basin_Python_Downloads.ipynb` | Downloads the inputs that are not available through Earth Engine: biodiversity occurrence records, protected areas, health facility locations and reanalysis fields. Credentials come from environment variables, `~/.netrc` and `~/.cdsapirc`, never from the notebook. |
| `Congo_Terrain_Only_GEE.ipynb` | Standalone terrain export, written after the combined terrain and water export exceeded the Earth Engine reprojection limit. |
| `Congo_Terrain_DEM_Export_And_Derive.ipynb` | Exports the digital elevation model and derives slope, local relief and related terrain indices. |
| `Congo_GEE_Part6_Fix_Terrain_Water.ipynb` | Re-runs the terrain and surface water section of the main Earth Engine export at a resolution that completes. |

**Missing from this repository:** the main Earth Engine export notebook
(`Congo_River_Basin_GEE.ipynb`), which produced the forest, climate, land cover, accessibility,
night-lights and embedding exports. Add it from your project folder before publishing, or the
acquisition stage is not reproducible from here.

## 02_processing_and_analysis

| Part | Notebook | What it does | Main output |
|---|---|---|---|
| 1 | Hexagon Foundation | Loads the 12 km2 hexagon lattice and basin boundary, builds the hexagon index and land-area field | hexagon index |
| 2 | Raster Harmonization | Brings every raster to a common grid, CRS and nodata convention | harmonised rasters |
| 3 | Zonal Aggregation | Coverage-weighted zonal statistics from raster to hexagon, using a sparse coverage-weight matrix | per-year hexagon tables |
| 4 | Fragmentation Vectors | Focal operations producing local forest heterogeneity at 3 km and the companion metrics at 10 km and 25 km | fragmentation layers |
| 5 | Harmonized Cube | Merges every per-year hexagon table into one cube per year, dropping constant columns | `processed/model/hex_model_<year>.parquet` |
| 6 | Response Variable | Matches spillover records to the hexagon lattice, distributes areal records as event mass over the boundaries their source names, and writes the response back into the cube. Idempotent: response columns are dropped before each merge | response columns in the cube |
| 7 | Analysis Unit | Builds 50 km analysis units from hexagon centroids in an equal-area projection, applies the basin-fraction and land-area filters, screens collinearity and fixes the covariate shortlist | unit-year table, data dictionary |
| 8 | Fitting | Writes `scripts/congo_glm.py`, self-tests the estimator, fits the primary model, runs the fragmentation multiverse, leave-one-outbreak-out and power | coefficient tables |
| 9 | Diagnostics | Scale conversion, specification sensitivity across adjustment sets, spatial shift null, country check | diagnostic tables |
| 10 | Confounding | Country concentration, the time dimension, country and year adjusted fits, and the four-stratum permutation | permutation results |
| 11 | Dead Layers | Audits every covariate by year against the activity criteria and refits on active years | `processed/unit/unit_year_live.parquet` |
| 12 | Trend Free | Within-year standardisation, three specifications compared, quintile rates, permutations | trend-free estimates |
| 13 | Shape | Linear against quadratic by likelihood ratio, peak location with leave-one-out range, decile rates | shape results |
| 14 | Forest Trace | Reads the forest layer at four pipeline stages and reports which stage first declines | provenance trace |
| 15 | Cover | Tests the closed form, lists cover at each event, reruns the shape test on cover | cover results |
| 16 | Figures | Draws all 25 figures as 300 dpi PNG and vector PDF, plus a combined PDF, captions and a figure index | `figures/` |
| 17 | Response Extension | Compiles the post-2014 outbreaks with spillover type and writes a worksheet for index-case verification | worksheet CSV |

## Activity criteria used in Part 11

A covariate layer is declared inactive for a year when more than 95% of its values are zero or
its spatial standard deviation falls below 1% of its maximum.
