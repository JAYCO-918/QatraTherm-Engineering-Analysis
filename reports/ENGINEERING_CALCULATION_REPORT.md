# QatraTherm — Engineering Calculation Report

**Report ID:** QT-ENG-001  
**Revision:** 0.1 (baseline definition)  
**Status:** In progress — no validated performance result yet  
**Prepared:** 2026-12-04

---

## 1. Purpose

Quantify whether active thermal management of a photovoltaic module in a PV/T configuration increases **net electrical energy** relative to an equivalent conventional PV installation.

The primary performance metric is net electrical energy gain after subtracting pump and other auxiliary electricity. Thermal recovery, water treatment, and salt recovery are secondary system functions and must not be conflated with the primary electrical-performance claim.

## 2. Comparison boundary

The comparison must use the same module technology and rating, equivalent irradiance, ambient conditions, tilt, azimuth, shading, electrical operating point, and time interval.

- **Reference case:** conventional PV module.
- **QatraTherm case:** equivalent PV module with the proposed cooling/thermal-recovery arrangement.
- **Net PV/T electricity:** PV/T electrical output minus pump, controls, and other electrical auxiliaries inside the declared system boundary.

[
E_{net,PV/T}=E_{PV/T,gross}-E_{pump}-E_{aux}
]

[
Gain_{net}(%)=100\frac{E_{net,PV/T}-E_{PV}}{E_{PV}}
]

The energy integration interval and system boundary must be stated with every reported result.

## 3. Site and geometry — pending verification

Previously discussed location: Tendla, El M'Ghair, Algeria. Exact installation coordinates have **not** been independently confirmed in this report.

| Input | Current status |
|---|---|
| Site coordinates | Pending confirmation |
| Module tilt | Pending confirmation |
| Module azimuth convention/value | Pending confirmation |
| Mounting configuration | Pending |
| Horizon/shading | Pending assessment |
| Time zone for reporting | To be documented; source timestamps retained |

No site-specific annual result is approved until these inputs and the PVGIS request are verified.

## 4. Reference PV module — provisional

A JinkoSolar Tiger Pro 550 Wp module, model JKM550M-72HL4-V, was proposed as a calculation reference. The exact manufacturer datasheet revision and all electrical parameters must be archived in the repository before the module is treated as locked.

Previously transcribed candidate parameters (not yet source-verified in this repository):

- Rated maximum power: 550 Wp
- Pmax temperature coefficient: -0.35 %/°C
- NOCT: 45 ± 2 °C
- Vmp: 40.90 V
- Imp: 13.45 A

These are provisional transcription values, not validated project inputs.

## 5. Weather and solar-resource data

Planned source: European Commission Joint Research Centre PVGIS.

Target analysis window: 2023–2025, subject to confirmation that the selected PVGIS 6 endpoint and radiation database provide the required hourly fields for the entire period.

Required fields:
- Plane-of-array irradiance, with component definitions documented.
- Ambient air temperature.
- Wind speed, where available from the selected endpoint.
- Timestamp and timezone.
- Data source/database, API version, request URL, retrieval date, and any missing-data flags.

Raw downloads must be preserved unchanged under `data/raw/`. Processed data must be reproducibly generated and stored separately.

**Important:** a PVGIS-derived series is modelled/reanalysis or satellite-derived source data, not an on-site measurement. It must not be labelled as measured QatraTherm operating data.

## 6. Conventional PV baseline

A first-order temperature-corrected power equation may be used for an initial baseline:

[
P_{DC}=P_{STC}\frac{G_{POA}}{1000}
[1+\gamma_P(T_{cell}-25)]
]

where:
- (P_{STC}) is module rated power at standard test conditions.
- (G_{POA}) is plane-of-array irradiance in W/m².
- (gamma_P) is the datasheet maximum-power temperature coefficient in 1/°C.
- (T_{cell}) is estimated cell temperature in °C.

A NOCT-based cell-temperature estimate can be used only as a documented preliminary model. For the final baseline, select and document a model that accounts for mounting and wind (for example, a validated Faiman/PVsyst-type model) and verify its applicability and inputs.

This simplified power equation does not by itself model inverter conversion, wiring, mismatch, soiling, shading, degradation, clipping, or low-irradiance behaviour. These losses must either be modelled explicitly or excluded from the declared DC-side comparison boundary.

## 7. PV/T thermal and hydraulic model — not yet parameterized

Do not impose a fixed cooling temperature reduction.

The measured coolant heat gain is:

[
\dot Q_{fluid}=\dot m c_p(T_{out}-T_{in})
]

Pump electrical power is:

[
P_{pump}=\frac{\Delta p\,\dot V}{\eta_{pump}}
]

The thermal model requires collector construction and geometry, thermal contact/resistance, flow-channel dimensions, mass/volumetric flow, inlet temperature, pressure drop, pump efficiency, and boundary conditions. Until these are known, PV/T output remains uncomputed.

## 8. Validation plan

1. Verify source data coverage, units, timestamps, missing values, and irradiance consistency.
2. Unit-test the PV model and check limiting/physical behaviour.
3. Compare baseline model outputs with an independent calculation or trusted reference.
4. Conduct sensitivity analysis for uncertain thermal, hydraulic, and module parameters.
5. If experimental hardware is available, compare matched modules simultaneously with calibrated irradiance, temperature, electrical power, flow, and pump-energy measurements.
6. Report uncertainty and distinguish simulated from measured outcomes.

## 9. Results

No validated PVGIS extraction, annual PV baseline, PV/T simulation, or net gain is reported in revision 0.1. Results will be added only after the input data and calculation pipeline have been executed and checked.

## 10. Change log

- **0.1 — 2026-12-04:** Created the independent report structure, comparison boundary, evidence policy, and calculation plan. No performance claims established.
