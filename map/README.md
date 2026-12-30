# Map Data Workspace

This directory is reserved for the Rainford City geographic map pipeline.

## Where to upload your map
- `source/`: upload original map files here. Keep originals unchanged.
- `reference/`: screenshots, reference images and notes (not authoritative geometry).
- `processed/`: cleaned and projected GIS data produced by preprocessing.
- `exports/`: game-ready map exports, such as sector JSON/GLB and navigation graph data.
- `metadata/`: source attribution, licenses, coverage bounds, CRS and processing notes.

## Recommended upload
Upload the original map dataset (for example GeoJSON, GeoPackage, Shapefile archive, or OSM extract) into `source/`. If it is a Shapefile, upload all associated files together in one ZIP or keep the .shp, .shx, .dbf and .prj files together.

Do not treat screenshots or generated concept maps as accurate road/building geometry. We will validate the actual source data before using it in the game.
