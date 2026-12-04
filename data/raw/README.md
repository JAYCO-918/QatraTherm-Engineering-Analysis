# PVGIS raw data

The fetcher is `scripts/fetch_pvgis.py`.

Run from the repository root:

```bash
python scripts/fetch_pvgis.py
```

It downloads hourly JSON and a CSV export from the European Commission JRC PVGIS v5.3 API using SARAH3 for calendar year 2023. It also writes a metadata sidecar containing the exact request and retrieval timestamp.

## Reference point

- Latitude: 33.7022° N
- Longitude: 5.8055° E
- Reference: approximate published coordinate for Tendla 200 MW solar farm (Global Energy Monitor); not an official surveyed panel or site centroid.
- Requested plane: horizontal (tilt 0°) until actual module tilt/azimuth are confirmed.

## Important interpretation

- PVGIS values are satellite-derived/modelled solar-resource data, not measurements from the Tendla plant or QatraTherm hardware.
- This initial request provides horizontal-plane irradiance components and meteorological context. It is not yet plane-of-array irradiance for the station's actual module orientation.
- PVGIS 6's published dataset coverage is 2014–2024. Do not claim 2025 observations from that release. The current reproducible baseline fetcher uses the v5.3 SARAH3 endpoint for 2023.
- Preserve the downloaded raw JSON unchanged. Use the CSV only as a convenient tabular export.
- Do not calculate or publish a PV/T gain until the thermal collector, coolant flow, pressure drop, pump efficiency, module mounting, and temperature model are specified.
