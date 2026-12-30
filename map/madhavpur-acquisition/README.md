# Madhavpur Geographic Acquisition Package

Reproducible source-data acquisition for the first Rainford City region.

## Scope
- Centre: 17.4485835 N, 78.3908035 E
- Core bbox (W,S,E,N): 78.360, 17.430, 78.420, 17.470
- Buffered bbox (W,S,E,N): 78.3552, 17.4255, 78.4248, 17.4745
- Working CRS: EPSG:32644 (WGS 84 / UTM zone 44N)
- Sector size: 500 × 500 m
- Generated coverage: 192 sectors (16 × 12), 20 initially playable
- Sector polygons are UTM-aligned squares transformed to WGS84; they cover the buffered rectangular envelope and are not clipped to an unavailable district boundary.

## Package contents
- `acquisition_spec.json`: scope, source layers, CRS and QA requirements.
- `queries/`: thematic Overpass QL requests.
- `scripts/generate_sectors.py`: deterministic sector-grid generator.
- `scripts/download_osm_overpass.py`: endpoint-fallback OSM downloader.
- `scripts/validate_osm.py`: source JSON integrity checks.
- `sectors/madhavpur_500m_sectors.geojson`: generated sector polygons.
- `sectors/sector_summary.json`: sector metadata.
- `attribution_and_licenses.md`: source licensing notes.

## Run acquisition
Requires Python 3.10+ and `requests`:
```bash
python -m pip install requests
python map/madhavpur-acquisition/scripts/generate_sectors.py
python map/madhavpur-acquisition/scripts/download_osm_overpass.py
python map/madhavpur-acquisition/scripts/validate_osm.py
```
Raw extracts are stored in `raw/osm/`; the validator writes `quality_report.json`. The GitHub Actions workflow `Acquire Madhavpur OSM layers` can run the same process and upload an artifact.

## Required GIS QA after download
The current validator checks JSON structure, duplicate type/ID pairs, missing geometry/member arrays and node coordinate integrity. It is not a substitute for full topology QA. Before using the layers for game generation, separately check:
1. Road endpoint connectivity, one-way direction, turn restrictions and disconnected components.
2. Polygon validity, self-intersections, holes and duplicate/overlapping building footprints.
3. Water and land-use topology, category coverage and boundary clipping.
4. Feature bounds and source timestamps.
5. Preserve missing building heights as unknown; do not fabricate them.
6. Keep raw source extracts immutable and separate from normalized derivatives and fictional gameplay overlays.

## Additional elevation and land cover
Acquire Copernicus DEM GLO-30 and ESA WorldCover 2021 v200 separately with their source metadata. GLO-30 is a DSM, not a bare-earth DTM. These downloads are not included in the OSM workflow.

## Browser viewer
See `tools/map-preview/`. It is a separate 2D browser viewer. Normalized thematic GeoJSON files should be exported to `public/world-data/madhavpur/` before the viewer can show the OSM layers.
