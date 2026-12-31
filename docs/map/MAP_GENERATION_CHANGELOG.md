# Map Generation Changelog

This file is append-only in spirit: add new dated entries and retain earlier status/history.

## 2026-12-31 — Documentation baseline created
- Added the Rainford City Map Generation Guide covering geographic acquisition, coordinate conventions, source authority, GIS normalization, road topology, terrain, parcels/buildings, streaming, LOD, traffic/racing separation, determinism, QA, export contracts and phased implementation.
- Added source-level research notes for six studied repositories: lanmower/Procedural-Cities, kostslava/open-skylines, jstrait/city-tour, IceCreamYou/THREE.Terrain, Gaurav-Gosain/city and thepearson/procedural-city.
- Captured licence cautions: open-skylines and Gaurav-Gosain/city had no licence declaration in reviewed trees; do not assume code/assets can be copied.
- Captured a historical security caution for Procedural-Cities; avoid untrusted historical revisions and inspect automation/dependencies.
- Confirmed design direction: real OSM road topology first for Madhavpur; controlled procedural completion only; separate world data from render meshes; deterministic per-layer/per-sector seeds; separate visual, simulation and racing systems.
- Status: documentation/design baseline only. Actual OSM, DEM and WorldCover acquisition and validation remain pending. Generator implementation and performance tests remain pending.

## Update template
### YYYY-MM-DD — Short title
- Added/changed:
- Evidence/source:
- Validation performed:
- Remaining risks:
- Status: proposed / in progress / acquired / validated / implemented / verified
