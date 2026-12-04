#!/usr/bin/env python3
"""Download raw hourly PVGIS SARAH3 data for the Tendla PV-plant reference point.

No API key is required. The point is approximate and the requested plane is
horizontal (tilt=0) until the actual module mounting geometry is verified.
"""
from __future__ import annotations

import csv
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LAT = 33.7022
LON = 5.8055
YEAR = 2023
BASE = "https://re.jrc.ec.europa.eu/api/v5_3/seriescalc"
OUT = Path(__file__).resolve().parents[1] / "data" / "raw"
PARAMS = {
    "lat": LAT,
    "lon": LON,
    "startyear": YEAR,
    "endyear": YEAR,
    "raddatabase": "PVGIS-SARAH3",
    "usehorizon": 1,
    "pvcalculation": 0,
    "angle": 0,
    "aspect": 0,
    "components": 1,
    "outputformat": "json",
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    url = BASE + "?" + urlencode(PARAMS)
    request = Request(url, headers={"User-Agent": "QatraTherm-Engineering-Analysis/0.1"})
    with urlopen(request, timeout=90) as response:
        payload = response.read()
    data = json.loads(payload)
    hourly = data.get("outputs", {}).get("hourly", [])
    if not hourly:
        raise RuntimeError("PVGIS returned no hourly rows; inspect the response before proceeding.")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    raw_path = OUT / f"pvgis_tendla_sarah3_{YEAR}_{stamp}.json"
    csv_path = OUT / f"pvgis_tendla_sarah3_{YEAR}_{stamp}.csv"
    raw_path.write_bytes(payload)
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(hourly[0].keys()))
        writer.writeheader()
        writer.writerows(hourly)

    metadata = {
        "retrieved_at_utc": stamp,
        "source": "European Commission Joint Research Centre PVGIS API v5.3",
        "database": "PVGIS-SARAH3",
        "latitude": LAT,
        "longitude": LON,
        "coordinate_status": "approximate third-party point for Tendla 200 MW solar farm; not surveyed plant centroid",
        "year": YEAR,
        "plane": "horizontal (angle=0); not module-plane irradiance",
        "rows": len(hourly),
        "request_url": url,
        "raw_json": raw_path.name,
        "hourly_csv": csv_path.name,
        "classification": "PVGIS modelled/satellite-derived resource data; not on-site measurement",
    }
    meta_path = OUT / f"pvgis_tendla_sarah3_{YEAR}_{stamp}.metadata.json"
    meta_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
