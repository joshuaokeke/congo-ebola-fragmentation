# data/

Not tracked in git. Rasters, parquet cubes and vector layers are too large and are reproducible
from the acquisition notebooks.

Expected layout under your project root:

```
Input_data/     Congo_River_Boundary.shp, Congo_River_Hexagon12sqkm.shp
raw/            Earth Engine exports and Python downloads, one folder per dataset
processed/hex/  per-year hexagon tables
processed/model/ hex_model_<year>.parquet, the harmonised cube
processed/unit/  unit_year.parquet and unit_year_live.parquet
```

To regenerate: run `notebooks/01_acquisition`, then `notebooks/02_processing_and_analysis`
Parts 1 to 5.
