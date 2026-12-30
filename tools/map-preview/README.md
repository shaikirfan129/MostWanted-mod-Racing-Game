# Madhavpur Map Viewer

A separate, static browser map viewer. Open `index.html` through a local static server or GitHub Pages. It does not depend on the game runtime.

## Current capabilities
- OSM basemap with attribution
- Toggle independent GeoJSON overlays: roads, buildings, water, land use, green areas, rail and sectors
- Search OSM features by name, ID or tags
- Zoom controls, fit-to-data and feature inspection
- Graceful empty-state messaging when acquisition files are not present

## Data layout
Place normalized GeoJSON files in `public/world-data/madhavpur/`:
`roads.geojson`, `buildings.geojson`, `water.geojson`, `landuse.geojson`, `green_areas.geojson`, `rail.geojson`, and `madhavpur_500m_sectors.geojson`.

The viewer is 2D first. A Three.js 3D terrain/building view is a later milestone after geometry validation and normalized exports exist. Do not treat a basemap tile as downloadable source geometry.

## Run
Serve the repository root with any static HTTP server and open `tools/map-preview/index.html`. For GitHub Pages, configure Pages to serve the repository root; the viewer URL will be `/tools/map-preview/` if an index file is served from that folder.
