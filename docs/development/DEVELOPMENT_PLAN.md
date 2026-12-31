# HYDERA Development Plan

**Project:** HYDERA  
**World:** Rainford City  
**Starting district:** Madhavpur  
**Status:** Planning and repository scaffolding; gameplay implementation has not started.

This is the working development contract. It defines the order of work, module boundaries, verification gates and current baseline. Update it when a decision is explicitly approved or a module passes its acceptance checks.

**Full module-by-module roadmap:** [`docs/modules/MODULE_MASTER_PLAN.md`](../modules/MODULE_MASTER_PLAN.md). That document expands M00–M30 with goals, ownership, dependencies, deliverables, acceptance criteria, cross-module contracts, performance strategy and completion rules. This file remains the concise development status/contract index.

## 1. Product target

Build a browser-first open-world street-racing game playable in desktop and Android browsers from one TypeScript codebase.

- Rendering: Three.js, WebGL baseline.
- Physics: Rapier 3D ( @dimforge/rapier3d-compat ) with a custom arcade vehicle controller.
- Build tooling: TypeScript and Vite.
- Interface: HTML, CSS and TypeScript.
- Persistence: IndexedDB.
- Geographic source data: OpenStreetMap, with elevation and land-cover sources added where appropriate.
- Do not make WebGPU, a native Android build, or a desktop-only toolchain a requirement.

Rainford City is a fictional setting inspired by Hyderabad. Madhavpur is the first planned playable district. Geographic source data and fictional gameplay additions must remain separate.

## 2. Engineering principles

1. **Modular delivery:** implement one module at a time against documented interfaces.
2. **Preserve working behaviour:** do not replace or remove a working implementation until its replacement is implemented, tested and integrated.
3. **Small, reviewable changes:** avoid unrelated edits and large unverified rewrites.
4. **One source of truth:** avoid duplicate active implementations of the same responsibility.
5. **Browser compatibility:** design for touch and keyboard/pointer input, mobile memory limits and WebGL availability.
6. **Measured performance:** profile before adding complexity; use distance-based simulation detail and streamed world sectors.
7. **Data provenance:** preserve source IDs, tags, CRS, timestamps where available, attribution and license information.
8. **No fabricated geography:** unknown building heights, road attributes and elevation values remain unknown until a documented rule or source supplies them.
9. **No secrets in Git:** never commit private keys, credentials or local environment files.
10. **Honest status:** distinguish planned, in progress, implemented, verified and blocked work.

## 3. Module delivery lifecycle

Every module follows this sequence:

1. **Prepare** — read its specification and dependencies; confirm scope and file ownership.
2. **Design** — document public interfaces, data models, error handling and decisions.
3. **Implement** — make the smallest complete change inside the module's ownership.
4. **Verify** — run relevant type checks, tests, build checks and manual browser checks.
5. **Integrate** — connect only through documented interfaces and check dependent modules.
6. **Document** — record usage, limitations, test evidence and follow-up work.
7. **Lock** — mark the module verified only after acceptance criteria pass.

A module is not complete merely because files exist or code has been written. If a check cannot be run, record it as unverified and explain why.

## 4. Planned module sequence

The sequence below is the current planning baseline. Dependencies may be refined in a module specification, but changing the order or scope must be documented.

| ID | Module | Main responsibility |
|---|---|---|
| M00 | Architecture & Project Rules | Architecture boundaries, conventions, contracts and decision process |
| M01 | Project Bootstrap | Vite, TypeScript, scripts, lint/type-check/test baseline and browser entry |
| M02 | Rendering & Runtime | WebGL renderer, scene, resize, lifecycle and unified frame loop |
| M03 | Physics Integration | Rapier initialization, world ownership, stepping and collision foundations |
| M04 | Input Framework | Keyboard, pointer and touch input abstraction |
| M05 | Vehicle Physics | Vehicle body, wheel contact, suspension and arcade handling |
| M06 | Camera System | Follow camera, smoothing, collision handling and camera modes |
| M07 | HUD & Mobile Controls | Responsive HUD and touch driving controls |
| M08 | Driving Mechanics | Acceleration, braking, steering, drift and driving feedback |
| M09 | Geographic Data Importer | Reproducible geographic source import and normalization |
| M10 | Madhavpur Road Graph | Road topology, nodes, edges, direction and restrictions |
| M11 | Road & Intersection Generator | Road meshes, junctions and road collision geometry |
| M12 | Terrain & Building Generator | Terrain, building footprints and environment geometry |
| M13 | World Streaming & District Management | Sector loading, unloading and district boundaries |
| M14 | Traffic System | Traffic vehicles, spawning and lifecycle |
| M15 | Traffic Navigation AI | Road-graph routing and traffic movement |
| M16 | Environment & Audio | Weather/time ambience, environmental effects and audio |
| M17 | Vehicle Heat System | Per-vehicle heat, history and elapsed-time decay |
| M18 | Police Detection & Pursuit | Detection, pursuit states and target tracking |
| M19 | Police Roles & Dispatch | Patrol roles, dispatch and backup coordination |
| M20 | Tactical Pursuit AI | Tactical driving, roadblocks and pursuit manoeuvres |
| M21 | Escape & Search System | Search areas, hiding, pursuit breakers and cooldown |
| M22 | Bust, Arrest & Impound | Capture, escape attempt, arrest and vehicle impound flow |
| M23 | Garage & Vehicle Management | Owned vehicles, selection and garage interaction |
| M24 | Upgrades & Customization | Vehicle performance and visual customization |
| M25 | Racing Events | Event definitions, starts, checkpoints, results and rewards |
| M26 | Rivals & Economy | Rival progression, rewards, purchases and economy |
| M27 | Story & Cutscenes | Story progression, dialogue and browser-friendly presentation |
| M28 | Save & Recovery | IndexedDB persistence, versioning and recovery |
| M29 | Performance Optimization | Profiling, budgets, streaming and simulation LOD |
| M30 | Browser Compatibility & Release | Cross-browser QA, deployment and release checks |

## 5. Runtime and simulation rules

- Use one requestAnimationFrame-driven game loop to coordinate input sampling, simulation updates, physics substeps, camera/world updates, gameplay/UI updates and rendering.
- Clamp unusually large frame deltas and pause or safely suspend simulation when the page becomes inactive.
- Initialize Rapier once and give a dedicated physics-world module ownership of the physics instance.
- Use a documented world scale of one world unit per metre and gravity of approximately -9.81 m/s².
- Keep rendering and physics responsibilities separate even though they are coordinated by one loop.
- Use a custom arcade vehicle controller; do not assume a full vehicle simulation is supplied by the physics engine.
- Use full simulation near the player, simplified simulation at medium distance and abstracted state for distant entities.

## 6. Geographic data and map pipeline

Keep these stages distinct:

1. Immutable source downloads.
2. Normalized and cleaned geographic layers.
3. Validated road graph and feature layers.
4. Sectorized world data.
5. Game-ready render meshes, collision data and navigation data.

Working geographic CRS currently planned: **EPSG:32644** (WGS 84 / UTM zone 44N). Convert geographic coordinates during preprocessing, not repeatedly in the runtime. Document the local render origin and axis mapping with the export format.

The first district plan uses 500 m × 500 m sectors as a starting point; benchmark and adjust if required. Road topology, one-way rules and turn restrictions must be retained for navigation. Do not generate roads by independently extruding lines where that would leave junctions disconnected.

Keep OSM source attributes separate from game-specific attributes. Include required OpenStreetMap attribution and comply with ODbL terms. Treat Copernicus DEM GLO-30 as a DSM, not a bare-earth DTM. Record source versions, checksums, CRS and licenses in a manifest.

### Current map acquisition note

The map/madhavpur-acquisition-kit branch contains an acquisition specification, Overpass queries, download/validation scripts and sector metadata. It is tooling, not proof that source data has been downloaded. At the time this plan was written, the sector GeoJSON mentioned in its README and the raw OSM, DEM and land-cover downloads were not present in that branch tree. Verify actual files before starting map rendering or claiming geographic coverage.

## 7. Vehicle heat and pursuit rules

- Heat is stored independently for each vehicle; changing cars does not transfer heat.
- Track each vehicle's last-used timestamp so elapsed-time decay can be applied when it is selected again, including time spent offline.
- Switching vehicles during a pursuit must not instantly cancel the pursuit or provide an exploit.
- Keep pursuit history and vehicle outcomes in persistent vehicle records.
- A bust must not permanently delete a player's vehicle. Arrest and impound are gameplay states with a recovery path.

Exact heat decay rates, pursuit thresholds and economy values require a separate balancing decision; do not invent them during implementation.

## 8. Repository and change management

- Keep module implementation under its matching src/ subsystem.
- Keep architecture, module specifications, decisions and development records under docs/.
- Keep original map inputs under map/source/, intermediate data under map/processed/, exports under map/exports/, and runtime-ready world data under public/world-data/.
- Keep offline import/validation utilities under tools/.
- Do not commit generated build output, dependency folders, temporary downloads or secrets.
- Use descriptive commits that state the change and module, for example: feat(M01): bootstrap browser project.
- Avoid combining multiple module implementations in one change unless a documented interface requires a coordinated change.

## 9. Verification checklist

For each module, record the relevant evidence:

- [ ] Scope and dependencies reviewed.
- [ ] Public interfaces and file ownership documented.
- [ ] TypeScript checks pass.
- [ ] Relevant automated tests pass.
- [ ] Production build passes.
- [ ] Manual browser check completed on desktop.
- [ ] Touch/mobile browser check completed where relevant.
- [ ] No unrelated regression or duplicate active implementation introduced.
- [ ] Documentation and known limitations updated.

The exact commands will be defined in M01 when the project toolchain exists. Do not document commands as runnable before they have been added and verified.

## 9A. External implementation reference: TorqueVerse 3D

Research record: [Ebinezer-cloud/TorqueVerse-3D](https://github.com/Ebinezer-cloud/TorqueVerse-3D), documented in `docs/research/REPOSITORY_REFERENCE_LIBRARY.md`, Section 4.

Use this repository as a **study reference**, not as a replacement foundation. Relevant ideas to evaluate when their HYDERA modules are implemented:

- M02/M13: spatial chunk groups, instanced primitive batches, frustum/distance visibility and explicit disposal.
- M12: primitive building composition and atlas-based signage as a low-cost visual prototyping method; keep HYDERA's GIS-derived footprints and source attributes.
- M14/M15: separate dynamic actor rendering from static city geometry; compare its local traffic/walker simulation with graph/lane-based navigation.
- M05/M08: arcade driving feedback, drift/nitro/airborne effects as feel references only; HYDERA retains the documented Rapier physics boundary.
- M06: camera mode and speed-FOV patterns.
- M16: procedural Web Audio sound/music synthesis.
- M28: browser-local persistence patterns, subject to HYDERA's IndexedDB/versioning contract.
- M30: deterministic simulation hooks and Playwright checks for controls, mode transitions, mobile layout, collisions and resource lifecycle.

Do not copy the reference's hand-authored regular city grid as a substitute for OSM-derived Madhavpur roads, or its custom arcade movement as a replacement for Rapier integration. Its code is MIT-licensed, but assets/media and the Three.js CDN dependency require separate provenance/license review. No TorqueVerse code/assets have been adopted.

## 9B. External implementation reference: Velocity Rush

Research record: [prashant371/velocity-rush](https://github.com/prashant371/velocity-rush), documented in `docs/research/REPOSITORY_REFERENCE_LIBRARY.md`, Section 5.

Evaluate this reference only for its circuit-racing subsystems and supporting browser UX:

- M05/M08: procedural car scene-graph construction and arcade driving feedback; not a replacement for Rapier vehicle contact/physics.
- M10/M11/M25: Catmull-Rom closed-circuit sampling, ribbon mesh generation, route progress and checkpoint ideas; do not use its closed spline as Rainford's branching urban road graph.
- M15: look-ahead and corner-speed planning for racing opponents; do not mistake it for graph-routed traffic or police pursuit.
- M04/M07: keyboard/touch/gamepad input state patterns.
- M16: Web Audio procedural engine/SFX/music and weather-related grip/audio effects.
- M23/M24/M26/M28: configuration-driven cars, upgrades, rewards and LocalStorage progression as a design reference only; HYDERA keeps IndexedDB and versioned recovery.
- M30: no reusable automated test suite was present; runtime-test its timing, input and progression behaviour before relying on its claims.

Important source caveats: the update loop is delta-scaled but not a fixed-step accumulator; some update paths use inconsistent time units. The physics uses spline-corridor confinement and simplified car-car collision, not a general rigid-body solver. Nine environments are authored circuit themes, not real city maps. README declares MIT, but the root LICENSE file was absent, so code reuse requires licence confirmation. No code or assets have been adopted.


## 9C. External implementation reference: Gemini 3D Car Racing Game

Research record: [wayneeffect/Gemini-3D-Car-Racing-Game](https://github.com/wayneeffect/Gemini-3D-Car-Racing-Game), documented in `docs/research/REPOSITORY_REFERENCE_LIBRARY.md`, Section 6.

Treat this as a minimal single-file Three.js prototype, useful for studying basic scene composition and chase-camera setup—not as a reusable game foundation.

- M01/M02: minimal HTML + Three.js r128 scene, camera, lights, renderer and resize handling.
- M06: heading-relative chase camera with position interpolation; improve smoothing with delta-aware behaviour and obstruction handling.
- M08: scalar acceleration/braking/steering is only an arcade-feel baseline; its controls are frame-rate dependent and must not replace the planned Rapier-backed vehicle controller.
- M11/M25: Catmull-Rom control points can describe a closed race loop. Its flattened TubeGeometry is a visual shortcut; HYDERA needs road ribbons, boundaries, junctions and collision geometry derived from the road graph.
- M12/M29: shared primitive geometry/material is a basic resource-reuse pattern; evaluate instancing and spatial chunking for city scale.

Do not use its tube track as an urban road-network representation, its scalar motion as vehicle physics, or its random scenery as reproducible world generation. The repository has a root MIT License; Three.js remains a separately licensed CDN dependency. No code/assets have been adopted.


## 9D. External optimization reference: threejs-game-optimization

Research record: [iniGlowee/threejs-game-optimization](https://github.com/iniGlowee/threejs-game-optimization), documented in `docs/research/REPOSITORY_REFERENCE_LIBRARY.md`, Section 7.

Use this as an optimization playbook, not as a complete engine. Its before/after numbers are reported from the author's own content-heavy scenes and are not HYDERA benchmarks.

- M02/M29/M30: add `renderer.info` counters (calls, triangles, textures, geometries, programs) and rolling p50/p95/p99 frame-time measurements before optimization; record reproducible device/scene conditions.
- M02/M29: cap device pixel ratio and expose quality tiers; benchmark the default on real Android devices.
- M12/M29: audit GLTF materials and only strip `KHR_materials_specular` where the material does not need physical-only features.
- M12/M13/M29: freeze transforms for truly static subtrees after placement; exclude skinned/animated objects and preserve root movement.
- M03/M06/M11/M12/M29: use `three-mesh-bvh` for repeatedly raycast static geometry and cache a narrow visible/non-skinned candidate list with explicit invalidation.
- M06/M12: consider Bayer dither near-occluder fade for third-person camera obstruction; verify shader chunks against HYDERA's pinned Three.js version.
- M01/M12/M29/M30: evaluate KTX2/Basis texture compression and content-hash build caching when the asset pipeline exists; handle alpha cutouts separately.

Before adopting the helpers, validate their caveats: static raycast cache invalidation is manual; parent visibility is not explicitly checked by the sample candidate filter; prototype patching for BVH is global; freezing a subtree containing any bone/skinned mesh skips the whole subtree; shader injection is Three.js-version sensitive; and glTF specular removal changes material semantics. Build and runtime tests are still required.

No code or assets have been copied. Adopt optimizations incrementally, one at a time, and preserve a before/after measurement for each change.

## 10. Current project status

| Area | Status |
|---|---|
| Repository scaffold | Present on main |
| Development plan | This document |
| Module specifications | Not yet written individually |
| Package/toolchain | Not yet bootstrapped |
| Runtime/game code | Not yet implemented |
| Automated tests | Not yet established |
| Map acquisition tooling | Present on map/madhavpur-acquisition-kit |
| Downloaded geographic source data | Not yet verified/present in that branch |
| Browser map viewer | Not implemented |

**Next planned step:** complete M00 (Architecture & Project Rules), then implement M01 (Project Bootstrap). Do not skip directly to gameplay systems.
