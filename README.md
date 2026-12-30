# Forest fragmentation and ebolavirus spillover in the Congo River Basin

Reproducible pipeline for a GeoAI and spatial point-process analysis relating forest
configuration to ebolavirus spillover intensity across the Congo River Basin, 2001 to 2026.

Annual earth-observation and reanalysis covariates are compiled in Google Earth Engine on a
12 km2 hexagon lattice, aggregated by land-area weighting to 50 km analysis units, and paired
with learned satellite embeddings. Eleven documented spillover events are encoded as event mass
distributed across the units each record could refer to, conserving a total of exactly eleven.
A penalised Poisson point process with land area as offset is fitted by maximum a posteriori
estimation, with profile-likelihood intervals and randomisation inference.

## Headline results

| Quantity | Value |
|---|---|
| Analysis units / years / unit-years | 1,520 / 26 / 39,520 |
| Spillover events (4 with coordinates, 7 areal) | 11 across 8 years |
| Events resolving to a single unit at 50 km | 10 of 11 |
| Coefficient, global standardisation | 1.98 per SD |
| Coefficient, active layer-years | 1.88 per SD |
| **Coefficient, within-year standardisation (primary)** | **1.09 per SD, 95% profile interval 0.33 to 1.83** |
| Permutation p, stratified by country and year | 0.013 |
| Quadratic term | -1.44 (-3.47 to -0.06), likelihood-ratio p = 0.037 |
| Fitted peak | 0.85 SD above the basin mean (0.68 to 0.98 under leave-one-out) |
| Rates by heterogeneity quintile (per 1,000 unit-years) | 0.000, 0.010, 0.401, 0.791, 0.267 |
| Power at 11 events | 21% at RR 1.49, 32% at 1.73, 87% at 2.72 |

The relationship is unimodal: spillover intensity rises with local forest heterogeneity to a
moderate level and declines in the most finely interspersed units.

## Method summary

1. **Areal event-mass likelihood.** Each event contributes exactly 1.0 of mass, spread across the
   units its source record could refer to in proportion to land area. Records localised only to a
   health zone are neither given invented coordinates nor discarded, and the response is
   non-integer, which the Poisson point-process likelihood accepts without modification.
2. **Two-stage change of support.** Rasters are aggregated to 12 km2 hexagons by coverage-weighted
   zonal statistics, then from hexagons to 50 km units weighted by land area. Every transfer is
   mass-preserving.
3. **Fragmentation metric.** Local standard deviation of the binary forest mask in a 3 km
   neighbourhood, which for a binary mask equals sqrt(p(1-p)) and so measures interspersion of
   forest and non-forest rather than forest quantity.
4. **Simulation-calibrated inference.** Interval estimators are calibrated on the observed lattice
   before use. Cluster-robust intervals failed to cover in 29% of replicates at 11 events;
   profile-likelihood intervals failed in 2%. Cluster-robust intervals are therefore not reported.
5. **Randomisation inference.** Event mass is permuted under four stratifications, the strictest
   holding country and year jointly fixed, plus a toroidal rigid-body shift null.
6. **Covariate provenance audit.** Every layer is audited by year and a degraded layer is traced
   back through the processing chain before it is interpreted as landscape change.

## Repository layout

```
notebooks/01_acquisition/            Google Earth Engine exports and Python downloads
notebooks/02_processing_and_analysis/ Parts 1 to 17, run in order
scripts/congo_glm.py                 Penalised Poisson point-process estimator
docs/notebook_index.md               What each notebook reads, does and writes
docs/data_sources.md                 Every input product with its citation
docs/results_summary.md              Full numerical results including the calibration study
data/                                Not tracked; see data/README.md
figures/                             Not tracked; produced by Part 16
results/                             Not tracked; model output tables
```

## Reproducing

```bash
conda env create -f environment.yml
conda activate geoai
jupyter lab
```

Set `PROJECT_ROOT` at the top of each notebook to your own project folder, then run
`notebooks/01_acquisition` followed by `notebooks/02_processing_and_analysis` Parts 1 to 17 in
numerical order. Parts 1 to 5 build the hexagon cube, Part 6 attaches the response, Part 7
constructs the analysis units, Part 8 fits the model, Parts 9 to 15 are diagnostics and
sensitivity, Part 16 draws every figure, and Part 17 compiles the post-2014 outbreak extension.

Google Earth Engine (GEE) access requires an authenticated account. The Python download notebook reads
credentials from environment variables and from `~/.netrc` and `~/.cdsapirc`; no credentials are
stored in this repository.

## Estimator

`scripts/congo_glm.py` implements the penalised Poisson fit with a Gaussian prior on standardised
coefficients, a cluster-robust covariance routine (computed but not used for inference, for the
reason given above) and profile-likelihood intervals. It was validated against an independent
implementation, agreeing to 5e-10 on coefficients and 1e-11 on model-based standard errors for
both integer and non-integer responses.

## Manuscript

The manuscript was submitted to *Modeling Earth Systems and Environment* in December 2026. The LaTeX source and PDF are
deliberately **not** included here, because posting them publicly would compromise anonymity during
review. Add them after a decision.

## Data availability statement

Ready to paste into the manuscript once this repository is public:

> The processing notebooks, modelling code and derived analysis tables supporting this study are
> openly available at https://github.com/joshuaokeke/congo-ebola-fragmentation. Environmental
> covariates derive from the openly available remote-sensing and reanalysis products cited in
> Table 1 and were processed in Google Earth Engine. Spillover event locations derive from the
> openly published database of past human ebolavirus outbreaks (Mylne et al. 2014).

## Citation

See `CITATION.cff`.

## License

Code is released under the MIT License (`LICENSE`). Input datasets remain under the licences of
their original providers, listed in `docs/data_sources.md`.
