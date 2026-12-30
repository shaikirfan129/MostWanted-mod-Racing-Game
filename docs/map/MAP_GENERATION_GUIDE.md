# Rainford City — Map Generation Guide

**Document status:** Architecture baseline / implementation plan  
**World:** Rainford City  
**First study region:** Madhavpur (Hyderabad-inspired)  
**Target scale:** Medium  
**Primary runtime:** Browser / PWA  
**Rendering:** Three.js  
**Physics:** Rapier (for gameplay collision/vehicle simulation; not a GIS authority)  
**Working GIS CRS:** EPSG:32644 — WGS 84 / UTM zone 44N  
**Source CRS:** normally EPSG:4326 for OSM coordinates

---

## 1. Purpose and non-goals

Build a reproducible, modular pipeline that turns real geographic reference data into a performant, stylized but geographically recognizable open-world racing environment.

The first pass should preserve the major real-world structure of Madhavpur: arterial roads, local road hierarchy, block patterns, water bodies, parks, rail/metro alignments, building footprints and important POIs. The final game world is fictionalized: gameplay routes, safehouses, police zones, garages, race events and landmarks are separate authored layers.

This guide is a design baseline. It does not claim that the complete generator or the geographic source datasets already exist.

### Goals
- Use real GIS data as a traceable geographic foundation.
- Generate both the complete buffered study-area dataset and an initial playable subset.
- Separate source data, normalized data, procedural enhancements, render meshes and simulation data.
- Support deterministic regeneration from a world seed and versioned source snapshots.
- Stream sectors and levels of detail without requiring the whole city to be resident.
- Keep high-fidelity player-road collision independent from distant visual geometry.
- Make every generated output traceable to inputs, configuration and generator version.

### Non-goals for the first map pass
- Full city-wide traffic economy simulation.
- Building interiors for every structure.
- Fully physically simulated ambient traffic in every visible sector.
- Photogrammetric reproduction of real buildings.
- Treating commercial map imagery as a freely reusable geometry source.

---

## 2. Geographic scope and coordinate conventions

The Madhavpur acquisition package defines:
- Reference centre: 17.4485835 N, 78.3908035 E.
- Core blueprint bbox (west, south, east, north): 78.360, 17.430, 78.420, 17.470.
- Approximate 500 m surrounding buffer bbox: 78.3552, 17.4255, 78.4248, 17.4745.
- Working projected CRS: EPSG:32644.
- Sector target: 500 m × 500 m.
- Both complete geographic coverage and an initial playable sector subset.

The bbox is an acquisition approximation from the planning blueprint, not a surveyed municipal boundary. Confirm the final AOI against the source blueprint and actual dataset extents before declaring map coverage complete.

### Coordinate pipeline
1. Preserve original longitude/latitude coordinates and source metadata.
2. Transform source geometry to EPSG:32644 for metric operations: distance, road width, parcel offsets, sector grid, slope and collision proxy construction.
3. Choose a documented local origin near the playable region centre.
4. Convert projected coordinates to local game coordinates (metres) before sending data to Three.js. Avoid rendering directly in large global coordinates.
5. Keep vertical datum/units explicit. Do not assume DEM vertical datum is identical to game sea level without checking metadata.

### Coordinate axis convention
Adopt one convention project-wide (for example East = +X, North = -Z, Up = +Y) and encode it in a single transform utility. Never scatter sign flips across individual renderers.

---

## 3. Source data and authority hierarchy

### Primary geographic source: OpenStreetMap
Acquire roads, buildings, land use, water, rail, pedestrian paths, bridges/tunnels, street furniture and POIs. Preserve OSM element type, ID, version, timestamp and original tags.

OSM is a community map database, not a guaranteed complete survey. Missing buildings, private roads, height attributes, lane data and access rules are expected. Keep unknown values unknown; do not silently fabricate facts in the source layer.

### Elevation: Copernicus DEM GLO-30
Use for regional relief, slope context and terrain visualization. GLO-30 is a DSM, not a bare-earth DTM; trees and buildings can affect values. Check coverage, nodata, vertical units and metadata. It is too coarse to determine exact curb/road elevation or every local road crown. Use it as terrain foundation, then apply controlled game-specific road grading.

### Land cover: ESA WorldCover
Use as supplementary broad land-cover classification and QA for vegetation/open ground. It should not override more detailed OSM water, park or land-use geometry without an explicit reconciliation rule.

### Imagery
Commercial imagery may be used only within provider terms. Treat it as visual QA unless explicit rights permit geometry extraction and redistribution. Do not commit scraped imagery or tiles.

### Authority rules
- Source facts: OSM and documented raster datasets.
- Cleaned GIS topology: normalized processing output with provenance.
- Procedural additions: generated game content, tagged as generated.
- Fictional gameplay: manually authored overlays, never mixed into raw source layers.
- Render assets: derived representations, not authoritative geographic data.

---

## 4. Data pipeline and directory contract

Keep the repository's existing `map/source`, `map/processed`, `map/exports` and `map/reference` directories.

Recommended logical pipeline:

```text
map/source/
  osm/                 immutable OSM snapshots
  elevation/           original DEM rasters and metadata
  landcover/           original WorldCover tiles
  manifests/           retrieval metadata and checksums

map/processed/
  normalized/          projected/cleaned GIS datasets
  topology/            road graph, intersections, restrictions
  terrain/             clipped/resampled terrain products
  sectors/             sector manifests and coverage indexes
  qa/                  validation reports

map/exports/
  world/               game-ready region metadata
  sectors/             per-sector JSON / binary / GLB exports
  navigation/          road/lane graph exports
  collision/           simplified physics meshes
  previews/            generated map previews

map/reference/
  planning blueprints, legally usable reference images, notes

public/world-data/
  runtime manifest and compact browser-loadable outputs only
```

Do not commit huge intermediate caches or raw datasets blindly. Evaluate Git LFS or external object storage for large rasters and GLB files. Keep a small manifest in Git that identifies the exact external/source asset version and checksum.

### Pipeline stages

**A. Acquire**
- Fetch OSM snapshots using thematic queries or a regional PBF extract.
- Acquire DEM and WorldCover tiles covering the buffered AOI.
- Record exact retrieval time, provider, URL/product ID, version, extent, CRS, licence, attribution and SHA-256.
- Preserve original downloaded bytes.

**B. Normalize**
- Reproject vector geometry to EPSG:32644.
- Repair or quarantine invalid geometries; never silently discard without a report.
- Deduplicate OSM objects by type + ID + version policy.
- Clip to the buffered AOI while retaining source identity.
- Normalize units and tag values into typed attributes, while retaining original tags.

**C. Build topology**
- Construct road nodes and edges from OSM ways.
- Split edges at real intersections and topology changes.
- Preserve one-way, access, bridge, tunnel, layer, surface, lanes, maxspeed and turn-restriction information when available.
- Detect disconnected endpoints, invalid crossings and grade-separated crossings that must not become at-grade junctions.
- Keep separate pedestrian and rail networks.

**D. Terrain preparation**
- Mosaic and clip DEM tiles.
- Check nodata holes and vertical metadata.
- Derive slope and roughness layers.
- Use OSM water geometry and terrain drainage analysis together; do not assume all visible water is represented in DEM.
- Preserve original raster and create derived heightfield products separately.

**E. Sectorization**
- Build a 500 m sector index in projected coordinates.
- Assign every feature to sectors using spatial intersection, with stable IDs.
- Store cross-sector references for roads and features crossing sector borders.
- Ensure shared road/terrain edges match exactly across neighboring sectors.
- Distinguish full coverage sectors from the initial playable subset.

**F. Generate**
- Generate/grade terrain, roads, intersections, parcels, buildings, vegetation, props, lighting and ambient entities in dependency order.
- Keep source geometry and procedural decoration as separate layers.
- Use a stable world seed and deterministic per-layer/per-sector random streams.

**G. Export**
- Produce a compact region manifest, sector metadata, render geometry, collision proxies and navigation graph.
- Export browser assets with explicit versions and bounds.
- Validate exports after serialization and reload them through the same runtime loader used by the game.

---

## 5. World-data architecture

The generator should be a set of pure or mostly pure data-processing modules. Three.js objects must not become the source of truth.

Suggested module boundaries:

```text
src/world/
  core/
    WorldConfig
    WorldSeed
    SeededRandom
    CoordinateTransform
    Bounds
    WorldManifest
  acquisition/
    OSMParser
    RasterMetadataReader
    SourceManifest
  terrain/
    Heightfield
    NoiseGenerator
    TerrainInfluences
    TerrainFilters
    TerrainAnalysis
    TerrainMaterialData
    TerrainCollisionData
  hydrology/
    WaterFeatures
    DrainageAnalysis
    RiverAndLakeData
    FloodZones
  districts/
    DistrictData
    LandUseClassifier
    DistrictPlanner
    LandmarkPlacement
  roads/
    RoadFeatureNormalizer
    RoadGraph
    RoadNode
    RoadEdge
    RoadConstraints
    IntersectionBuilder
    LaneModel
    RoadSurfaceBuilder
    GradeSeparation
    ParcelExtraction
  buildings/
    BuildingFootprint
    BuildingPlanner
    BuildingArchetypes
    FacadeData
    LandmarkBuildingData
  environment/
    VegetationPlanner
    PropPlacement
    StreetLighting
    DayNight
    Weather
  traffic/
    LaneNavigation
    AmbientVehicleAgents
    PedestrianAgents
    TrafficSignals
  racing/
    RaceRoute
    Checkpoints
    DriftAndStuntZones
    SpawnPoints
  streaming/
    SectorIndex
    SectorDependencyGraph
    SectorBuildQueue
    LODPolicy
    ResourceLifetime
  export/
    RegionManifestWriter
    SectorExporter
    NavigationExporter
    CollisionExporter
```

These are proposed boundaries, not a demand to create every file immediately. Implement incrementally and avoid empty abstraction layers without a current consumer.

### Canonical data types

**Road edge** should eventually carry:
- Stable ID and source references.
- Start/end node IDs and centreline geometry.
- Road class, surface, width, lane count and direction.
- Speed/access attributes where known.
- Elevation profile and grade.
- Bridge/tunnel/layer metadata.
- Lane connectivity and turn restrictions.
- Sector references and provenance.

**Building** should carry:
- Stable source ID or deterministic generated ID.
- Footprint polygon and centroid.
- Height and level count as nullable values with provenance.
- Building/use classification and original tags.
- Procedural archetype/visual variation stored separately from source attributes.
- Sector membership and LOD hints.

**Terrain** should be queryable at arbitrary local coordinates through a single heightfield service. Render mesh, road grading, building placement and collision should query the same defined surface contract, with explicit overrides for bridge decks and tunnels.

---

## 6. Terrain generation

### Recommended combined approach
Use the studied terrain libraries as algorithm references, not as a monolithic dependency:
- THREE.Terrain: seeded terrain algorithms, heightmap workflows, influences, filters, slope/roughness analysis and vegetation scattering.
- City Tour: Diamond-Square terrain, erosion concepts, river spline carving, neighborhood suitability and slope/water-aware road candidate ideas.
- Procedural Cities: terrain-aware organic road and block generation concepts.

### Generation sequence
1. Load the real DEM heightfield.
2. Reproject/resample to the chosen local grid resolution.
3. Fill only small nodata gaps using documented interpolation; larger gaps remain flagged.
4. Apply optional broad-scale noise or terrain shaping with low amplitude, preserving geographic relief.
5. Derive slope, roughness and drainage indicators.
6. Define water bodies from source polygons; enforce water surface and shoreline rules.
7. Grade road corridors using controlled cut/fill constraints.
8. Create separate bridge decks, tunnel portals and retaining structures where needed.
9. Build terrain chunks and matching collision proxies.

### Important limits
- Do not replace the Hyderabad-area terrain with arbitrary dramatic mountains.
- Do not let a procedural noise field overwrite known lakes, tanks, waterways or important flat urban corridors.
- Do not use a 30 m DEM as if it described exact road surface geometry.
- Terrain chunk borders require identical sampling and edge stitching.
- Erosion simulations can be useful for synthetic extensions, but do not blindly erode a real urban DEM and claim it is accurate.

---

## 7. Road and city generation

### Road hierarchy
Build from large scale to small scale:
1. Regional highways / major connectors.
2. Arterial and sub-arterial roads.
3. Collector roads.
4. Local streets and service lanes.
5. Pedestrian paths and access-only links.

For the initial Madhavpur map, preserve the source road network first. Procedural road growth should fill only explicit gaps or fictional extensions, never overwrite mapped roads silently.

### Road graph
Represent the road system as an explicit graph:
- Nodes: junctions, endpoints, ramps, portals and other topology events.
- Edges: road centreline segments with road attributes.
- Lanes: directional lane records and connections between edges.
- Turn restrictions: explicit allowed/disallowed transitions.
- Grade separation: bridge/tunnel/layer-aware connectivity.

Do not create intersections merely because two 2D lines cross. Compare layer, bridge, tunnel and elevation information.

### Geometry
Generate road surfaces from centreline curves and width/lane metadata. Separate:
- Drivable asphalt.
- Lane/edge markings.
- Sidewalks and curbs.
- Medians and islands.
- Junction patches.
- Barriers and guardrails.
- Bridge decks and tunnel surfaces.

For racing, road curves should be smooth enough for stable steering and camera motion, but retain real junction shape. Use a road-surface mesh for the near field and potentially shader/texture or simplified geometry for distant LODs.

### Procedural road growth references
- Procedural-Cities: organic road growth, connected networks, closed blocks and parcel subdivision.
- City Tour: branching neighbourhood roads, slope and water rejection, inter-neighbourhood connections and bridge concept.
- thepearson/procedural-city: grid/radial/organic growth patterns, segment snapping, road-adjacent lot placement and footprint collision checks.
- Open Skylines: road classes, one-way links, lane-turn masks, A* routing and traffic rules.

For Madhavpur, use real OSM road topology as the first authority. Use organic/grid/radial generators mainly for controlled gap filling and fictional outer extensions, with style selected by district.

---

## 8. Blocks, parcels and buildings

1. Derive blocks from closed rings of road boundaries where possible.
2. Extract parcels from source footprints/land-use and road frontage.
3. Where parcel data is absent, subdivide blocks using frontage, depth, access and slope constraints.
4. Place buildings only where the footprint is legal within the parcel and not in water, road, park or protected geometry.
5. Retain known footprints; procedural building shells can stylize them.
6. Missing heights remain unknown in the source record. A game visual height may be estimated by a clearly marked procedural rule and stored separately.

### Building variation
Use a small set of archetypes driven by district type and parcel dimensions: office/IT campus, apartment, detached home, retail strip, warehouse, institutional and landmark. Vary roofline, facade modules, balconies, windows, materials and signage deterministically.

### Rendering
Batch compatible geometry and use instancing for repeated props/buildings. Use impostors or reduced facade detail for distant buildings. Preserve unique hero landmarks as separately managed assets.

---

## 9. Streaming, LOD and performance

A 500 m sector is a geographic organization unit, not necessarily the render chunk size. A sector may contain several terrain/render chunks.

### Separate streaming concerns
- Geographic sector: stable data partition and source coverage unit.
- Render chunk: mesh/material/visibility unit.
- Simulation region: active traffic/pedestrian/AI update unit.
- Racing region: high-fidelity physics/collision around player and race activity.

### Sector lifecycle
`unloaded → queued → building → ready → active → dormant → disposed`

Requirements:
- Priority by player distance, direction of travel and race route.
- Cancel stale queued/build tasks after rapid travel.
- Build in workers where appropriate; transfer compact typed arrays rather than large object graphs.
- Dispose geometries, materials, textures and GPU resources with clear ownership.
- Maintain a memory budget and LOD hysteresis to prevent repeated load/unload flicker.
- Share boundary data between neighboring sectors and stitch terrain/road edges.
- Load collision and navigation data ahead of the player.

### LOD tiers
- Near: detailed road markings, curb/sidewalk, building facade, props and collision.
- Mid: simplified building meshes, merged road geometry, fewer props.
- Far: building massing/instancing, simplified road network and terrain.
- Very far: district silhouette or hide beyond fog/visibility budget.

The player car, nearby traffic and race route must retain high-quality collision even if visual assets are simplified.

---

## 10. Traffic and racing separation

Ambient traffic is not the player vehicle simulation.

- Ambient traffic uses lane graph navigation, simplified steering and distance-based simulation LOD.
- Pedestrians use walkable path/sidewalk networks and simplified near/far simulation.
- Player vehicle uses Rapier collision and a dedicated vehicle dynamics model.
- Police/racers use route-aware AI with a separate priority and behavior layer.
- Race checkpoints, drift zones, stunt zones, garages and safehouses are fictional gameplay overlays.

Open Skylines is the strongest studied reference for lane-aware traffic graph logic. Its city simulation should not be imported wholesale into the racing game. Keep the graph and useful routing rules, not the full population/economy simulation.

---

## 11. Determinism and reproducibility

Use independent random streams for terrain, road extensions, buildings, vegetation, street furniture, traffic spawn and ambient events.

Recommended seed derivation:
`seed = hash(worldSeed, generatorVersion, layerName, sectorX, sectorY)`

Do not use one global Math.random stream. Adding a tree should not reshuffle building layouts. Coordinate-derived chunk seeds make distant sectors reproducible regardless of generation order.

Store in every export:
- World seed.
- Generator version / source commit.
- Source dataset manifest ID.
- Configuration hash.
- Coordinate transform and bounds.
- Sector ID and neighbor IDs.
- Export schema version.

---

## 12. Validation and acceptance gates

### Source QA
- All expected data themes present or explicitly marked unavailable.
- OSM coverage covers the AOI and buffer.
- No unexplained duplicate IDs or malformed features.
- Building polygons valid or quarantined with report.
- Road graph connectivity and grade separation reviewed.
- Water and land-use topology reviewed.
- DEM metadata, nodata and vertical units verified.
- Land-cover class values and alignment verified.

### Generated map QA
- Every generated feature traces to source or procedural rule.
- No road crosses a lake/occupied building without a bridge/tunnel or explicit game override.
- Road junctions are graph-valid and lane connections are legal.
- Sector boundaries do not create visible cracks or broken roads.
- Building footprints do not overlap roads, water or prohibited zones.
- Terrain and collision surfaces agree within defined tolerances.
- Export can be loaded by the browser runtime.
- Deterministic regeneration produces equivalent data for the same inputs and version.

### Performance QA
Record actual hardware, browser, scene size, visible sectors, draw calls, triangles, memory, load time and frame-time percentiles. Never report a target as achieved without measurement.

---

## 13. Export contract

The browser runtime should load a small region manifest first, then request sector files as needed.

Proposed output families:
- `region-manifest.json`: version, seed, CRS/local transform, AOI, sector index and dataset provenance.
- `sector-*.json`: compact feature metadata and references.
- `sector-*-render.glb`: render geometry where GLB is appropriate.
- `sector-*-collision.bin`: simplified collision geometry or a Rapier-friendly representation.
- `sector-*-navigation.json`: road graph, lanes and turn restrictions.
- `terrain-*.bin`: quantized heightfield or typed-array binary.
- `poi-and-gameplay.json`: authored fictional gameplay overlays, separate from real POIs.

Prefer quantized numeric arrays and compact binary formats for large repeated geometry. Keep schema versioning and backward-compatible loader migrations.

---

## 14. Reference-driven design decisions

| Reference | Apply to Rainford | Do not adopt blindly |
|---|---|---|
| THREE.Terrain | Seeded terrain, filters, heightmaps, slope analysis, vegetation scattering | No complete streaming/city pipeline |
| City Tour | Erosion/rivers, neighbourhood suitability, slope-aware roads, bridges, route flythrough | Global unseeded RNG, simple bridge limits, slow Dijkstra scan |
| Procedural-Cities | Organic roads, blocks/parcels, detailed buildings and streetscape | Legacy historical revisions; inspect security and current tree |
| Open Skylines | Road classes, lane graph, one-way rules, A* traffic routing | Whole city simulation; license not established |
| Gaurav-Gosain/city | Chunk queue, coordinate seeds, instancing, merged geometry, weather/day-night | Fixed grid topology; no licence declared |
| thepearson/procedural-city | Road growth patterns, snapping, parcel placement, OBB/SAT, shader rendering | Global RNG, O(n²) scans, fixed terrain bounds |

See [Reference Repository Research](./REFERENCE_REPOSITORY_RESEARCH.md) for the detailed repository-level notes.

---

## 15. Incremental implementation roadmap

**Phase 0 — Data acquisition**
- Acquire OSM, DEM and WorldCover.
- Validate coverage, licensing, geometry and metadata.
- Produce source manifest and initial QA report.

**Phase 1 — GIS normalization**
- Normalize coordinate systems and source attributes.
- Build road graph, water/land-use polygons and building footprint layer.
- Generate sector index and inspect 20-sector playable subset.

**Phase 2 — Static map preview**
- Render terrain, roads, water, parks, buildings and POIs.
- Add sector boundaries and debug overlays.
- Compare against the blueprint and legally usable reference material.

**Phase 3 — Procedural completion**
- Fill missing blocks/buildings and controlled road extensions.
- Add vegetation, street furniture, district-specific architecture and landmarks.
- Preserve provenance labels.

**Phase 4 — Streaming and LOD**
- Add sector lifecycle, asynchronous generation, cancellation, disposal and budgets.
- Test cross-sector seams and forward loading.

**Phase 5 — Gameplay integration**
- Export navigation graph, collision, race routes and gameplay overlays.
- Integrate Rapier vehicle collision and ambient traffic.

**Phase 6 — Optimization and polish**
- Profile target desktop and Android-class hardware.
- Tune geometry, texture, draw calls, worker scheduling and LOD based on measurements.

---

## 16. Open decisions

Keep these unresolved until source data or tests provide evidence:
- Exact playable 20-sector arrangement and sector IDs.
- Final district boundary versus the approximate planning bbox.
- Exact local render origin and vertical datum.
- Road-width inference policy when OSM width/lanes are missing.
- DEM resampling resolution for the medium world.
- How much source road geometry can be stylized while preserving recognizable topology.
- GLB versus custom typed-array/binary export per asset family.
- Which large source datasets belong in Git LFS or external storage.

Do not invent these values merely to make the first generation appear complete.
