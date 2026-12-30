# Madhavpur Geographic Acquisition Package

This folder contains the acquisition specification and reproducible extraction tooling for the first Rainford City playable region.

**Important:** this commit contains tooling and sector layout only. It does not pretend that raw OSM, DEM or land-cover source data has already been downloaded.

## Locked scope
- Blueprint centre: 17.4485835 N, 78.3908035 E
- Core bbox (W,S,E,N): 78.360, 17.430, 78.420, 17.470
- Surrounding buffer: 500 m
- Approximate buffered bbox (W,S,E,N): 78.3552, 17.4255, 78.4248, 17.4745
- Working CRS: EPSG:32644 (WGS 84 / UTM zone 44N)
- Sector size: 500 x 500 m
- Full coverage sector grid: 121 clipped sectors
- Initial playable area: 20 central sectors, also within the full sector dataset

## Package contents
- `acquisition_spec.json`: source list, coverage, CRS, outputs and QA rules.
- `queries/*.ql`: thematic Overpass QL queries.
- `scripts/download_osm_overpass.py`: endpoint-fallback downloader.
- `scripts/validate_osm.py`: initial JSON integrity checks.
- `sectors/madhavpur_500m_sectors.geojson`: projected-grid sector polygons in WGS84.
- `sectors/sector_summary.json`: sector count and grid metadata.
- `attribution_and_licenses.md`: licensing/attribution register.

## Acquire OSM data locally
Requires Python 3.10+ and `requests`:
```bash
python -m pip install requests
python map/madhavpur-acquisition/scripts/download_osm_overpass.py
python map/madhavpur-acquisition/scripts/validate_osm.py
```
Raw downloads are written under `map/madhavpur-acquisition/raw/osm/`. The downloader checks three public Overpass endpoints with retries.

## DEM and land cover acquisition
Acquire Copernicus DEM GLO-30 for the buffered AOI from Copernicus Data Space and ESA WorldCover 2021 v200 tiles intersecting the AOI. Preserve original source files and metadata. GLO-30 is a DSM, not a bare-earth DTM. Keep normalized/reprojected copies separate.

## Validation gate before map generation
1. Check source coverage and timestamps.
2. Validate geometries, duplicate element identifiers and missing way geometry.
3. Build and validate a routable road graph, including one-way and turn restrictions.
4. Validate building polygons; keep missing heights as null rather than inventing them.
5. Check water, park and land-use polygon topology.
6. Validate DEM CRS, nodata, resolution and vertical metadata.
7. Validate land-cover raster class codes and alignment.
8. Generate a source/checksum/license manifest.

Raw geographic layers and fictional Rainford gameplay overlays must remain separate.
