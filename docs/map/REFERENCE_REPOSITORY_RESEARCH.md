# Studied Repository Research — Rainford City Map Generation

This document records what has been learned from source-level reviews of the repositories studied for Rainford City. It is a design reference, not a claim that their code has been integrated.

Review scope is stated honestly: some repositories were inspected deeply across primary modules, but not every file/history/dependency was audited. Builds, tests and performance benchmarks were not run unless explicitly recorded.

---

## 1. lanmower/Procedural-Cities

Repository: https://github.com/lanmower/Procedural-Cities  
Demo: https://lanmower.github.io/Procedural-Cities/  
Reviewed branch/commit: master — `7656689932fef882d99a599047985983d1bb679d`  
License: MIT.

### Systems studied
- Simplex-noise-driven organic road growth using a priority queue.
- Road collision checks and connected network generation.
- Plot/block extraction from road boundaries and polygon linking.
- Recursive longest-edge plot subdivision.
- Building shell, floor plan, rooms, stairs, doors, windows, balconies, roofs and furniture generation.
- Sidewalks, curbs, crosswalks and vegetation.

### Rainford application
Use as a major reference for organic street growth, closed block extraction, parcel subdivision and dense streetscape/building detail. Its generation stages suggest a useful dependency chain: road network → blocks → parcels → buildings → streetscape.

### Limitations and cautions
- Not a racing game, traffic simulation or complete streaming world.
- Needs terrain-aware road grading, highways/interchanges, sector streaming, LOD and dedicated collision/navigation systems.
- A previous source review identified a removed obfuscated JavaScript dropper disguised as a font and a VS Code folder-open launcher in historical repository artifacts. The current tree reviewed removed those artifacts. Avoid old revisions and do not run repository automation blindly; inspect scripts, hooks, dependencies and historical changes.
- Reported polygon/road/building metrics in earlier analysis were repository-analysis figures, not independent runtime benchmarks.

### Review status
Primary procedural generation modules and selected repository artifacts reviewed. Not every historical revision or file audited; no tests or app run.

---

## 2. kostslava/open-skylines

Repository: https://github.com/kostslava/open-skylines  
Demo: https://kostslava.github.io/open-skylines/  
Reviewed branch/commit: main — `ff5d043113aa1707718c046a990291ecb49eb0b8`  
License: no LICENSE file/declaration found in reviewed tree. Treat as reference-only until permission/licence is clarified.

### Systems studied
- Typed-array world grid and 16-tile chunk concepts.
- Seeded Simplex/FBM terrain and map presets.
- Data-driven road types, one-way/asymmetric roads, medians, lanes, sidewalks, tram and highway structures.
- Junction clusters and lane turn masks.
- A* pathfinding over tile + entry direction, respecting one-way and turn restrictions, with congestion-sensitive costs and caching.
- Traffic agents, spacing, signals, queues and stuck handling.
- Transit, pedestrian and broader city simulation.
- Custom mesh/rendering, terrain, water, lighting and quality/culling concepts.
- RLE local save representation.

### Rainford application
Strongest reference for road topology, lane-aware navigation, turn restrictions, traffic behavior and rich road-class data. Use these systems as design references for the traffic/navigation layer.

### Limitations
- Its 10 m grid and cardinal-neighbor graph are not suitable as the only representation for smooth racing road curves and complex geometry.
- The city simulation is much broader than Rainford needs.
- Not a complete high-fidelity racing vehicle physics or collision system.
- Seeded terrain does not mean every runtime random event is deterministic.

### Review status
Primary architecture and major modules reviewed. No licence was found in reviewed tree. No tests or performance benchmarks run.

---

## 3. jstrait/city-tour

Repository: https://github.com/jstrait/city-tour  
Demo: https://www.joelstrait.com/citytour/  
Reviewed branch/commit: master — `0a39ac62e2ef9a66a8ce9861e9ed0894b43621a2`  
License: MIT.

### Systems studied
- World data separated from Three.js meshes.
- Diamond-Square terrain, cone hills, hydraulic erosion and spline river carving.
- Terrain suitability for neighbourhood placement.
- Circle-growth local roads, inter-neighbourhood road connections and slope/water-aware candidate edges.
- Surface/bridge grade metadata and simple bridge geometry.
- Dijkstra pathfinding and road-based camera flythrough using Bézier corners and curve animation.
- Road blocks, lot layouts, slope-aware building placement and instanced building meshes.
- Jasmine test sources for road graph, pathfinding, terrain interpolation, erosion and shapes.

### Rainford application
Useful for terrain and hydrology concepts, road growth constrained by slope/water, bridge planning, world-data/render separation and road-following camera previews.

### Limitations
- Global Math.random makes exact terrain regeneration non-reproducible.
- Dijkstra implementation scans a Set for the lowest score and is not ideal for large road networks.
- Bridge treatment is simple and does not solve large interchanges, ramps or complex vertical separation.
- Basic box buildings and no streaming open-world system.

### Review status
README, license, package/build configuration, primary generation/render/path/camera modules and selected tests reviewed. No app/build/tests run.

---

## 4. IceCreamYou/THREE.Terrain

Repository: https://github.com/IceCreamYou/THREE.Terrain  
Demo: https://icecreamyou.github.io/THREE.Terrain/  
Reviewed branch: gh-pages; package version 3.1.1.  
License: MIT.

### Systems studied
- Diamond-Square, Perlin, Simplex, layered noise, Fault, Hill, HillIsland, Particles, Value, Cosine, Worley, Brownian, Weierstrass, Curve and MultiPass terrain generators.
- Seeded RNG and injectable random source.
- Heightmap import/export and array conversion.
- Terrain filters: clamp, edges, radial edges, smoothing, median/conservative smoothing, step and turbulence.
- Local terrain influences: hills, mesas, holes, flats, volcanoes, valleys and domes.
- Elevation/slope/roughness analysis and vegetation/grass scattering.
- Height/slope/world-coordinate blended material shader helpers.

### Rainford application
Use for terrain utilities and deterministic procedural extensions, heightfield manipulation, analysis and vegetation distribution. Keep the DEM as the primary terrain source for Madhavpur; use procedural terrain features only as controlled enhancements.

### Limitations
- Not a complete GIS acquisition or urban streaming solution.
- Sculpting demo is not a production editor with complete undo/history.
- Add chunking, LOD, collision, hydrology and road-grade constraints around it.

### Review status
Core generators, filters, analysis, materials, scattering, demos and tests source reviewed. No tests or benchmarks run.

---

## 5. Gaurav-Gosain/city

Repository: https://github.com/Gaurav-Gosain/city  
Demo: https://city.gaurav.zip  
Reviewed branch/commit: main — `f14ea6552d2c32f8d3e308079e032349d5657d6f`  
License: no licence declared in reviewed repository. Treat as reference-only until permission/licence is clarified.

### Systems studied
- Infinite-looking procedural city with coordinate-based chunks and deterministic chunk seeds.
- Distance-prioritized incremental chunk generation and stale chunk disposal.
- Merged geometry, instanced trees/streetlights/traffic and procedural building archetypes.
- Imported GLB building assets.
- Procedural window shader, sky, clouds, stars, moon, day/night, rain, snow and seasonal foliage.
- Fly/ground/FPP/TPP camera and mobile joystick concepts.
- Realistic-mode occupancy-grid extraction from imported GLB geometry for walkable areas.

### Rainford application
Use chunk lifecycle and queueing ideas, deterministic coordinate-based layout, batching/instancing, environment rendering, day/night and monsoon weather. Occupancy rasterization may help derive pedestrian zones from complex imported environments.

### Limitations
- Low-poly mode uses a regular grid road layout, not a realistic urban road graph.
- Traffic movement is axis-aligned and lacks lane routing, junction logic and meaningful avoidance.
- Infinite-looking repetition is not true geographic streaming.
- Large imported city assets require mobile optimization.
- No licence declaration: do not copy source or assets without permission.

### Review status
Primary city, chunk, road, building, environment and realistic-mode files inspected. No runtime/test/benchmark execution.

---

## 6. thepearson/procedural-city

Repository: https://github.com/thepearson/procedural-city  
Preview: https://city.craigpearson.co.nz  
Reviewed branch/commit: main — `36a51e55c9b166dfd1d86ef63242ce6160928101`  
License: MIT.

### Systems studied
- Queue-based BFS road growth inspired by Parish & Müller.
- Grid, radial and organic road growth modes, endpoint snapping and intersection checks.
- Road-adjacent lot/building placement.
- Building footprint shapes, taper, roof features and OBB/SAT collision checks.
- Instanced building renderer with procedural facade/window shader.
- GPU baking of road/building lookup information into a data texture.
- Terrain noise and streetlight/day-night shader integration.
- Building editor for procedural archetype parameters.

### Rainford application
Use the road-growth mode concepts for controlled procedural extensions; use snapping and collision checks; adapt parcel/building archetypes, facade shader and editor ideas. GPU-baked road/zone lookup may be useful for bounded districts or distant rendering after profiling.

### Limitations
- Road segment intersection/snap and building collision scans can become expensive as counts grow.
- Uses non-seeded global random in some paths.
- Fixed terrain bounds and bounded texture/data capacities.
- Shader segment loops and float render targets require device capability checks and fallback.
- No traffic simulation, road lane graph, racing physics or chunk streaming.

### Review status
README, licence, package, primary TypeScript modules, shaders, editor and terrain/noise code reviewed. No app/build/test/benchmark run.

---

## 7. Combined design synthesis

No single repository solves Rainford City. Combine ideas by responsibility:

| Responsibility | Best references | Rainford decision |
|---|---|---|
| Terrain algorithms and seeded utilities | THREE.Terrain | Use as a utility/reference layer over real DEM |
| Erosion, rivers, terrain suitability | City Tour | Adapt selectively; preserve real urban geography |
| Organic roads, blocks and parcels | Procedural-Cities | Use for missing-area generation and parcel logic |
| Road growth patterns and building placement | thepearson/procedural-city | Adapt algorithms; add spatial acceleration and seeded RNG |
| Road classes, lanes and traffic routing | Open Skylines | Use graph/lane concepts; clarify licence before copying |
| Chunk streaming and instancing | Gaurav-Gosain/city | Adapt lifecycle and batching; clarify licence before copying |

### Architectural conclusions
1. World data must be independent of Three.js render objects.
2. Use reproducible, independent random streams for each layer and sector.
3. Real source roads form the initial Madhavpur network; procedural growth only fills declared gaps/extensions.
4. Use a road hierarchy and explicit graph with lanes, restrictions, grade separation and geometry.
5. Do not use one coarse tile grid as the entire world model.
6. Separate terrain, city, simulation and racing streaming/update regions.
7. Keep ambient traffic separate from player vehicle physics.
8. Use instancing and geometry merging, but profile actual target devices.
9. Keep source data, normalized GIS, procedural content and fictional gameplay overlays distinct.
10. Preserve licences and notices. MIT projects permit reuse under their terms; repositories without a declared licence are not automatically reusable.

---

## 8. Update protocol for future repository studies

For every new repository:
1. Record exact URL, branch, commit hash, date and licence state.
2. Inspect README, package/build configuration, licence, file tree and primary implementation modules.
3. Trace data flow and module boundaries rather than relying on README claims.
4. Record algorithms, data structures, rendering, performance tactics and platform assumptions.
5. Separate verified source facts from author claims and reviewer inference.
6. Identify security, dependency, licence and asset risks.
7. State what was not inspected and whether tests/builds were actually run.
8. Add only the relevant lessons to the main generation guide and append a changelog entry.
