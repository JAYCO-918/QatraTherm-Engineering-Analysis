# QatraTherm — Engineering Analysis

An independent engineering calculation workspace for evaluating the net electrical benefit of photovoltaic/thermal (PV/T) cooling against a conventional PV baseline.

## Scope

1. Acquire and document hourly solar and meteorological data from PVGIS.
2. Establish a conventional PV baseline using a traceable module datasheet and an explicit temperature model.
3. Develop the PV/T thermal and hydraulic model only after the collector geometry and operating parameters are defined.
4. Account for pump and auxiliary electricity.
5. Compare gross and net electrical energy, quantify uncertainty, and validate the model.
6. Publish reproducible calculations, data provenance, and an engineering report.

## Repository structure

- `data/raw/` — source data exactly as downloaded; do not edit manually.
- `data/processed/` — cleaned and transformed datasets.
- `calculations/` — calculation code and model documentation.
- `results/` — generated tables and figures.
- `reports/` — engineering reports and revision history.

## Evidence policy

Every reported value must be labelled as one of:
- **Measured** — obtained from a documented physical measurement.
- **Source data** — retrieved from a cited external dataset or manufacturer document.
- **Calculated** — computed from disclosed equations and inputs.
- **Assumed** — provisional input, explicitly identified and subjected to sensitivity analysis.

No assumed cooling temperature drop or unverified annual energy gain may be presented as a project result.

## Current status

**Stage 0 — repository setup.** Site coordinates, mounting geometry, exact module datasheet revision, PVGIS dataset/API version, and PV/T collector design remain to be verified before final annual results are reported.

See [the engineering calculation report](reports/ENGINEERING_CALCULATION_REPORT.md).
