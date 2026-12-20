# Results summary

All figures below come from the notebooks in this repository. The simulation studies were run on
lattices matching the observed design.

## Study design

| Quantity | Value |
|---|---|
| Hexagon lattice | 12 km2 cells across the basin |
| Analysis units | 1,520 at 50 km, retained when at least 50% of area is inside the basin and at least 200 km2 is land |
| Years | 26, covering 2001 to 2026 |
| Unit-years | 39,520 |
| Spillover events | 11 across 8 years: 4 with coordinates, 7 areal |
| Total event mass | exactly 11.00, conserved by construction |
| Events resolving to a single unit at 50 km | 10 of 11 |
| Event concentration | Republic of the Congo holds 64% of event mass within 6.9% of units |

## Covariate screening

| Item | Outcome |
|---|---|
| Collinearity threshold | 0.70 |
| Local forest heterogeneity against forest cover fraction | r = 0.802, so the baseline cover term was dropped |
| Parameter cap | one estimated coefficient per ten events |
| Detection control retained | travel friction |

## Primary estimates

| Specification | Coefficient per SD | 95% profile interval | Permutation p |
|---|---|---|---|
| Global standardisation | 1.98 | | |
| Active layer-years only | 1.88 | | |
| **Within-year standardisation (primary)** | **1.09** | **0.33 to 1.83** | **0.013** |
| Quadratic term added | -1.44 | -3.47 to -0.06 | 0.037 (likelihood ratio) |

Fitted peak at 0.85 SD above the basin mean; leave-one-outbreak-out range 0.68 to 0.98, and no
single outbreak is responsible for the peak. Leave-one-out leaves the coefficient positive in
every refit.

Observed rates by heterogeneity quintile, per 1,000 unit-years: 0.000, 0.010, 0.401, 0.791, 0.267.

## Randomisation inference

Four stratifications were run: unrestricted within the basin, within country, within year, and
within country and year jointly. The strictest gives p = 0.013. A toroidal rigid-body shift null,
which preserves the spatial arrangement of events while breaking its alignment with the covariate
field, gave no evidence that the result arises from spatial autocorrelation alone.

The Republic of the Congo sits 0.18 SD **below** the basin mean on local forest heterogeneity, so
its 64% share of event mass works against the hypothesis rather than producing it.

## Simulation calibration of the inference procedure

| Property examined | Result |
|---|---|
| Interval coverage at 11 events | cluster-robust 29% failure, model-based 2%, profile-likelihood 2% |
| Interval coverage at 40 events | cluster-robust unchanged, model-based 6%, profile-likelihood 5% |
| Permutation validity, spatial confounding | concentration-only null: unstratified p = 0.035, within-country p = 0.933; genuine effect: both p = 0.003 |
| Permutation validity, temporal confounding | covariate trend with early events: country-only p = 0.0017, joint country and year p = 0.0799 |
| Bias from degraded layers under a true null | 1, 2, 4, 6, 8 inactive years inflate the coefficient to 0.21, 0.28, 0.40, 0.51, 0.61 |
| Within-year standardisation | planted trend artefact: global 0.98 significant against within-year 0.34 null; genuine effect: both recovered |
| Curvature test sensitivity | 2% under a true straight line, 67% under a planted unimodal response at 11 events, 97% at 25 |
| Power at 11 events | 21% at RR 1.49, 32% at 1.73, 87% at 2.72 |
| Power at 21 events | 41% at RR 1.49, 64% at 1.73, 100% at 2.72 |
| Model-based false positives under unmodelled clustering | 6.5% with none, rising to 27.6% under very strong clustering; across 899 null fits the 95th percentile of absolute coefficient was 0.83 and the maximum 1.38 |

The last row is why randomisation inference, not the model-based p value, is the primary test: the
observed 1.09 lies inside the range strong unmodelled clustering can produce under a model-based
test, but the stratified permutation holds those clustering axes fixed by construction.

## Covariate provenance audit

Local forest heterogeneity declines from a basin mean of 0.310 in 2008 to 0.000 in 2025, with
92.7% of units declining and an early-to-late rank correlation of -0.156. Tracing the layer
through four processing stages localises the decline to the input export rather than to the
aggregation chain or to the basin. Within-year standardisation and the active-year restriction
were adopted in response.

## Estimator validation

`scripts/congo_glm.py` was validated against an independent implementation: coefficients agree to
5e-10, model-based standard errors to 1e-11, on both integer and non-integer responses. Profile
interval endpoints reproduce a deviance rise of 1.9207.

## Post-2014 extension

Part 17 compiles 11 outbreaks reported after 2014 with their spillover type. Genomic sequencing
links several to transmission from survivors rather than to new introductions from wildlife, so
the usable gain to the zoonotic event count is roughly six, not a doubling.
