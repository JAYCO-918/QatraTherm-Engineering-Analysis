# QatraTherm — Preliminary Geographic Site Screening

**Document ID:** QT-SITE-001  
**Revision:** 0.1  
**Date:** 2026-12-04  
**Status:** Desktop screening only — not a land-survey or groundwater investigation

## 1. Verified project reference

The target solar reference is the **Tendla photovoltaic plant, El M'Ghair**, rated at **200 MW**. The Algerian public broadcaster reported its commissioning on 18 May 2026 and located it in the commune of Tendla. The CDER portal reports 400 hectares and 364,000 PV modules.

Sources:
- ENTV, 18 May 2026: https://www.entv.dz/ar/news/عجال-يشرف-على-تدشين-محطة-كهروضوئية-بطاقة-200-ميغاواط
- CDER portal, 25 July 2026: https://portail.cder.dz/2026/07/25/algerie-mise-en-service-dune-centrale-solaire-photovoltaique-de-200-mw-a-el-meghaier/
- CREG authorization register (Tendla, Wilaya de M'Ghaier, 200 MWc): https://creg.gov.dz/wp-content/uploads/2025/02/Caracteristiques-des-demandes-dautorisation-dexploiter-les-installations-de-production-delectricite-2024-1.pdf

## 2. Solar-plant coordinate reference

Global Energy Monitor's Global Solar Power Tracker publishes the following **approximate WGS84 point** for Tendla solar farm:

- Latitude: **33.7022° N**
- Longitude: **5.8055° E**

Source: https://www.gem.wiki/Tendla_solar_farm

This is a published approximate project location, **not** an official surveyed plant centroid or polygon boundary. It is suitable only as a provisional map/search anchor. Do not use it as a construction, cadastral, electrical-interconnection, or final PVGIS coordinate without confirmation against an authoritative plant plan or georeferenced imagery.

## 3. Chott reference extents

### 3.1 Chott Merouane and Khrouf Oued

The Ramsar Information Sheet (updated 28 February 2001) gives a geographic extent of:
- Latitude: **33°50' to 34°00' N**
- Longitude: **6°00' to 6°20' E**

It locates the wetland about 9 km from El-Meghaïer and describes Chott Merouane as a permanent saltwater wetland of ecological importance. The sheet also records that the wetland receives drainage from surrounding palm-grove irrigation and wastewater channels. This is a strong reason not to assume that nearby water is fresh or suitable for process use.

Source: https://rsis.ramsar.org/RISapp/files/RISrep/DZ1054RISformer.pdf

### 3.2 Chott Melghir

The Ramsar descriptive sheet (May 2003) prints the coordinate labels in a transposed order: the values labelled “Longitude” are marked North, and those labelled “Latitude” are marked East. Interpreted by their hemispheres, the extent is:
- Latitude: **34°00'00" to 34°30'01" N**
- Longitude: **6°07'30" to 6°30'02" E**

The sheet describes the surrounding groundwater as variably deep and variably saline. It includes soil-profile descriptions with water-table depths around 1.5–2 m in particular soil classes, and greater than 2 m in another class. These are regional descriptions from the 2003 sheet, **not measurements at a proposed parcel**.

Source: https://rsis.ramsar.org/RISapp/files/RISrep/DZ1296RISformer_161020.pdf

## 4. Provisional distance calculation

Using the approximate Tendla point (33.7022, 5.8055) and the nearest point on each Ramsar coordinate rectangle:

| Reference | Nearest rectangle point used | Approx. straight-line distance from Tendla point |
|---|---:|---:|
| Chott Merouane Ramsar extent | 33.8333° N, 6.0000° E | **23.1 km** |
| Chott Melghir Ramsar extent | 34.0000° N, 6.1250° E | **44.4 km** |

Distances are haversine estimates on a spherical Earth. They are **not** road distances, parcel-to-boundary GIS measurements, or verified plant-boundary distances. The Ramsar coordinate rectangles are coarse site extents, not cadastral polygons. The Tendla point itself is approximate. Treat the figures as orientation only.

## 5. Preliminary screening conclusion

For the two user-defined proximity criteria—near a chott and near the Tendla 200 MW solar plant—the **El-Meghaïer / Chott Merouane side is the first corridor to investigate**. Its Ramsar coordinate extent is closer to the published approximate Tendla plant point than the Chott Melghir extent.

This is **not** a final site recommendation. A site near Chott Merouane may be exposed to saline groundwater, irrigation drainage, wastewater influence, seasonal inundation, salt-flat soils, and wetland restrictions. The Ramsar record identifies ecological significance and water inputs that require careful environmental and water-quality screening.

## 6. What remains necessary before selecting a parcel

1. Obtain the official Tendla plant layout / boundary and authoritative coordinates from Sonelgaz or the EPC contractor.
2. Obtain authoritative geospatial Ramsar/protected-area polygons and cadastral/land-use layers; do not rely on coordinate rectangles for parcel selection.
3. Obtain ANRH and local water-authority borehole inventory, static water levels, pumping-test records, and seasonal groundwater data.
4. Sample candidate groundwater and test electrical conductivity/TDS, chloride, sulfate, hardness, silica, and other process-relevant constituents.
5. Check sustainable yield, legal abstraction authorization, land title, flood exposure, soil bearing capacity, salt corrosion, road access, and utility access.
6. Only after the candidate parcel is screened should its coordinates be locked for the PVGIS resource extraction.

## 7. Status

- Tendla station capacity and commune: **source-confirmed at 200 MW / Tendla**.
- Tendla map point: **approximate third-party coordinate; not official boundary**.
- Chott Merouane and Chott Melghir extents: **Ramsar coordinate ranges**.
- Approximate distances: **calculated from those reference coordinates**.
- Parcel selection, groundwater level/quality/yield, and legal suitability: **not established**.
