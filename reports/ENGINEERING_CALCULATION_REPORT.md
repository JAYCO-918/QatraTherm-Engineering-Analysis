# QatraTherm — Engineering Calculation Report

**Report ID:** QT-ENG-001  
**Revision:** 0.5 (live weather-driven PV/PV-T model implemented; hosting setup pending)  
**Status:** Live API integration and reduced-order simulation implemented; automated checks passed; no field validation; deployment requires repository Pages enablement  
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

\[
E_{net,PV/T}=E_{PV/T,gross}-E_{pump}-E_{aux}
\]

\[
Gain_{net}(%)=100\frac{E_{net,PV/T}-E_{PV}}{E_{PV}}
\]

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

**Selected PVGIS reference point for the first platform baseline:**
- Latitude: **33.7022° N**
- Longitude: **5.8055° E**
- Interpretation: approximate published WGS84 location for the Tendla 200 MW solar farm, not a surveyed module coordinate or official plant polygon centroid. It is a representative resource point only.

The platform now includes a PVGIS v5.3 SARAH3 hourly-data request for calendar year 2023 at this coordinate. The initial request uses a horizontal plane (tilt 0°) because the station's actual module tilt and azimuth have not yet been verified. Therefore its irradiance is not yet module-plane irradiance.

The repository includes:
- `scripts/fetch_pvgis.py` — reproducible downloader for raw JSON, hourly CSV, and request metadata.
- `data/raw/README.md` — source, coordinate caveat, and execution instructions.
- `interface/index.html` — browser-side PVGIS fetch control and first-order PV baseline view.

**Execution status:** the fetch code and interface connector are committed, but the raw PVGIS response has not yet been retrieved and archived in this environment. Do not describe the dataset as downloaded until the JSON/CSV files exist in `data/raw/`.

The JRC states that PVGIS 6's dataset covers 2013–2024. It does not provide 2025 in that published dataset, so the initial reproducible baseline is 2023; do not invent 2025 records. PVGIS data are satellite-derived/modelled resource data, not on-site measurements.

## 6. Conventional PV baseline

A first-order temperature-corrected power equation may be used for an initial baseline:

\[
P_{DC}=P_{STC}\frac{G_{POA}}{1000}
[1+\gamma_P(T_{cell}-25)]
\]

where:
- \(P_{STC}\) is module rated power at standard test conditions.
- \(G_{POA}\) is plane-of-array irradiance in W/m².
- \(\gamma_P\) is the datasheet maximum-power temperature coefficient in 1/°C.
- \(T_{cell}\) is estimated cell temperature in °C.

A NOCT-based cell-temperature estimate can be used only as a documented preliminary model. For the final baseline, select and document a model that accounts for mounting and wind (for example, a validated Faiman/PVsyst-type model) and verify its applicability and inputs.

This simplified power equation does not by itself model inverter conversion, wiring, mismatch, soiling, shading, degradation, clipping, or low-irradiance behaviour. These losses must either be modelled explicitly or excluded from the declared DC-side comparison boundary.

## 7. PV/T thermal and hydraulic model — not yet parameterized

Do not impose a fixed cooling temperature reduction.

The measured coolant heat gain is:

\[
\dot Q_{fluid}=\dot m c_p(T_{out}-T_{in})
\]

Pump electrical power is:

\[
P_{pump}=\frac{\Delta p\,\dot V}{\eta_{pump}}
\]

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

## 10. Site Selection Rationale — preliminary screening criteria

### 10.1 Objective

Identify a technically and environmentally suitable QatraTherm pilot area in the El M'Ghair / Tendla region. The site search is governed by two user-defined proximity criteria:

1. **Chott proximity:** the candidate area should be near Chott Melghir or Chott Merouane, because shallow groundwater is being investigated as a potential raw-water source.
2. **Solar-infrastructure proximity:** the candidate area should be close to the large Tendla photovoltaic station, treated in this project as the **200 MW reference station** for preliminary infrastructure-oriented screening.

These are screening criteria, not proof that water is available, legally abstractable, or suitable for the process.

### 10.2 Groundwater qualification

Proximity to a chott does **not** establish that usable groundwater is shallow at a particular parcel. Groundwater depth, seasonal fluctuation, salinity, chemistry, sustainable yield, and abstraction permissions must be confirmed using site-specific well records, hydrogeological maps, and/or a controlled field investigation.

The following are therefore **not yet established**:
- depth from ground level to the water table at a candidate parcel;
- groundwater salinity and full ionic composition;
- sustainable pumping rate and seasonal reliability;
- whether the water is suitable for the proposed pretreatment, PV/T loop, or reverse-osmosis feed after conditioning.

No fixed groundwater depth or water-quality value is assumed in this report.

### 10.3 Environmental and land-use constraints

Chott margins and wetland environments may be subject to protected-area, Ramsar, land-use, and water-abstraction restrictions. A candidate point must be screened against official protected-area boundaries and applicable Algerian authorizations before it is treated as available for construction. Avoid placing the proposed installation inside a protected wetland or ecologically sensitive zone unless competent authorities explicitly confirm that the activity is permitted.

### 10.4 Solar-station reference and distance

The Tendla 200 MW station is the working solar-infrastructure reference for this screening stage. Its exact official name, plant boundary, operational status, access roads, electrical interconnection conditions, and authoritative coordinates still require documentary verification. Distance must be measured from a candidate parcel to the actual plant boundary or agreed access/interconnection point—not merely to a town-centre coordinate.

Being geographically close to the plant does not imply permission to connect to it, use its land, water, roads, or electrical infrastructure. Any such access requires separate technical and legal confirmation.

### 10.5 Candidate-site scoring framework

Candidate areas will be compared using the following criteria. No candidate is ranked yet because verified parcel-level data are not available.

| Criterion | Evidence required | Current status |
|---|---|---|
| Distance to Chott Melghir / Chott Merouane | Verified coordinates and GIS distance | Pending |
| Groundwater depth | Nearby well logs and/or field measurement | Pending |
| Groundwater quality | Laboratory analysis, including salinity and relevant ions | Pending |
| Sustainable water yield | Well test / hydrogeological assessment | Pending |
| Distance to Tendla PV station | Verified plant boundary and candidate coordinates | Pending |
| Land and wetland restrictions | Official cadastral, planning, and protected-area layers | Pending |
| Flooding, salt crust, and soil conditions | Field reconnaissance and geotechnical assessment | Pending |
| Road and utility access | Verified road/access and utility information | Pending |

A candidate must first pass the environmental/legal and water-feasibility checks. Proximity scores must not compensate for a disqualifying ecological restriction or an unusable water source.

### 10.6 Current site-selection decision

**Decision: retain the El M'Ghair / Tendla corridor as the preliminary search area; do not select a final parcel yet.**

No final installation coordinates, groundwater depth, plant-to-site distance, or site suitability claim is approved in revision 0.2. The previously discussed coordinate pair is not adopted as a verified project location.

### 10.7 Next evidence-gathering actions

1. Obtain an authoritative coordinate and boundary for the Tendla 200 MW PV station.
2. Obtain official GIS boundaries for Chott Melghir and Chott Merouane, including protected-area and Ramsar designations.
3. Collect ANRH / local water-authority well inventory and groundwater-level records for the surrounding area.
4. Identify several candidate zones outside restricted wetland boundaries and calculate distances to both the chott edge and PV-plant boundary.
5. For shortlisted parcels, verify groundwater depth, salinity, yield, land status, flood/salt-flat exposure, geotechnical conditions, and access.
6. Select the PVGIS point only after the candidate site is defensibly selected; retain the exact coordinates and request parameters with the raw data.

## 11. Results

No validated PVGIS extraction, annual PV baseline, PV/T simulation, or net gain is reported in revision 0.2. Results will be added only after the input data and calculation pipeline have been executed and checked.

## 12. Change log

- **0.1 — 2026-12-04:** Created the independent report structure, comparison boundary, evidence policy, and calculation plan. No performance claims established.
- **0.2 — 2026-12-04:** Added preliminary site-selection rationale for the Chott Melghir / Chott Merouane and Tendla 200 MW corridor, groundwater qualification, environmental/legal screening, candidate scoring criteria, and evidence-gathering actions. No parcel or groundwater conditions confirmed.\n- **0.3 — 2026-12-04:** Set the approximate published Tendla solar-farm point (33.7022° N, 5.8055° E) as the first PVGIS resource reference, added a reproducible SARAH3 2023 downloader, and connected the interface to a first-order PV baseline. Raw data retrieval and actual PV/T model remain pending.


## 13. Live operating-data mode — revision 0.4

The interactive platform has been changed from a historical PVGIS data viewer to a live weather-driven operating model.

### 13.1 Live data source

The browser requests current conditions and a rolling hourly forecast from the Open-Meteo Forecast API at the Tendla reference coordinate (33.7022° N, 5.8055° E), using Africa/Algiers local time. Requested variables include:
- 2 m air temperature and relative humidity;
- total cloud cover;
- 10 m wind speed;
- shortwave solar radiation (GHI proxy);
- direct normal irradiance and diffuse radiation;
- global tilted irradiance for the selected module tilt and azimuth.

The page refreshes automatically every 10 minutes and has a manual refresh control. The API response timestamp, returned grid-cell coordinates and elevation are displayed. These are numerical weather-model outputs and not measurements from an on-site QatraTherm weather station. The API documentation describes its current conditions as model-based and provides hourly solar radiation components and global tilted radiation. Source: https://open-meteo.com/en/docs

### 13.2 Reference module inputs

The platform uses the JinkoSolar Tiger Pro JKM550M-72HL4-V, 550 Wp reference. The manufacturer's datasheet family reports Pmax temperature coefficient −0.35%/°C, NOCT 45 ± 2°C, and module dimensions approximately 2278 × 1134 mm. The exact revision and model suffix must be checked against the final selected physical module before procurement or certification. Manufacturer reference: https://jinkosolarcdn.shwebspace.com/uploads/65c081a3/JKM550-570M-72HL4-%28V%29-F5-EN.pdf

### 13.3 Electrical and thermal calculations

The conventional PV cell temperature is estimated with a Faiman-form heat-loss relation:

```
Tcell,PV = Tamb + GPOA / (U0 + U1 * wind)
U0 = 25 W/(m² K), U1 = 6.84 W s/(m³ K)
```

The PV DC output uses the module Pmax temperature coefficient:

```
Pdc = Pstc * (GPOA / 1000) * [1 + gammaP * (Tcell - 25)]
```

The simplified PV/T steady-state cell-temperature balance uses effective heat-exchanger conductance UA:

```
Qabsorbed = GPOA * (alpha - eta_ref)
Tcell,PVT = [Qabsorbed + U*(Tamb) + UA*(Tin)] / (U + UA)
Qfluid = min[UA*(Tcell,PVT - Tin), Qabsorbed, mdot*cp*(Tcell,PVT - Tin)]
Tout = Tin + Qfluid/(mdot*cp)
Ppump = deltaP * (mdot/rho) / eta_pump
Pnet,PVT = Pgross,PVT - Ppump
```

This is a reduced-order steady-state model intended for live sensitivity analysis, not a validated collector simulation. UA is an effective user input, not a measured heat-exchanger coefficient. The assumed solar absorptance, convective heat-loss coefficients, pressure drop, pump efficiency, coolant inlet temperature and flow rate must be replaced by measured or manufacturer-supported values. The nominal UA slider is scaled with mass flow using an explicitly provisional power-law relation, UA_eff = UA_nominal × (m_dot / 0.05)^0.8; this is a sensitivity approximation, not a calibrated heat-transfer correlation for a selected channel geometry. Thermal storage, pipe losses, transient thermal capacitance, pump curve, controller consumption and water-side fouling are not yet modelled.

### 13.4 Display and interpretation

- The current result uses current model weather and the nearest available tilted-irradiance value; the hourly graph uses the forecast time series.
- PV and PV/T use the same irradiance, module rating and environmental conditions.
- PV/T net power subtracts pump electrical consumption and is allowed to become negative.
- The model reports module-level DC power and estimated useful thermal transfer. It does not claim AC energy, potable-water output, desalination throughput, or field-measured performance.
- The 3D scene is an illustrative Three.js concept, not a fabrication drawing or the exported Meshy model.

### 13.5 Validation boundary

The live API integration and interactive calculations are implemented in the static interface source. The live API endpoint could not be independently queried from this execution environment; successful live response, CORS behaviour, browser rendering and numerical runtime tests remain deployment/browser verification tasks. No live weather values or PV/T performance result are claimed in this report.

- **0.4 — 2026-12-04:** Replaced the historical-only workflow with live Open-Meteo weather and solar inputs, current/forecast display, user-adjustable tilt/azimuth and thermal/hydraulic assumptions, reduced-order PV/T calculation, pump parasitic subtraction, and a 24-hour comparison chart.

## 14. Hosting status and API licence

A GitHub Actions workflow is committed at `.github/workflows/deploy-pages.yml` to publish the root static site to GitHub Pages on pushes to `main`. The first deployment attempt reached the configure-pages step but GitHub returned `Resource not accessible by integration` while creating the Pages site. This indicates the current GitHub Actions integration cannot enable Pages for the repository. GitHub Pages must first be enabled by a repository administrator in **Settings → Pages → Build and deployment → Source → GitHub Actions**; then rerun the workflow from the Actions tab. A Vercel project creation/deployment attempt was also rejected with HTTP 403 (permission denied), and no Vercel project is linked to this repository. No live deployment URL is therefore claimed.

Open-Meteo's free endpoint is restricted to non-commercial use; its data carry CC BY 4.0 attribution requirements. It is suitable for non-commercial evaluation/prototyping under the provider's terms, but a commercial QatraTherm service must use an appropriately licensed commercial API plan or a separately licensed data provider. References: https://open-meteo.com/en/terms and https://open-meteo.com/en/pricing.


### 14.1 Automated smoke-test result — 2026-12-04

GitHub Actions validation run `47399011069` completed successfully:
- Inline JavaScript syntax checks: **PASS**.
- Live Open-Meteo API request for Tendla: **PASS**.
- Current API timestamp returned: `2026-12-04 19:30` Africa/Algiers.
- API-selected grid cell: 33.699368° N, 5.808466° E (near the requested reference coordinate).
- Returned current air temperature: 13.6°C.
- Returned wind speed: 0.28 m/s.
- Returned current GHI and tilted irradiance: 0 W/m² (night-time at the returned timestamp).
- Hourly forecast returned: 48 hours.

This confirms that the API endpoint and requested variables respond successfully from the GitHub Actions runner. It does not independently verify browser CORS/rendering or validate the reduced-order PV/T physics against a physical test rig.
