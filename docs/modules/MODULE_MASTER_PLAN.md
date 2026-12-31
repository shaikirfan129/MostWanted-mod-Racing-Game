# HYDERA — Full Modular Development Plan

**Project:** HYDERA  
**Game world:** Rainford City  
**First playable district:** Madhavpur  
**Target:** Android and desktop browsers from one browser-first TypeScript codebase  
**Status:** Planning baseline; no game runtime has been implemented.

This document expands M00–M30 into a buildable sequence with module boundaries, dependencies, deliverables and acceptance gates. It incorporates the repository research register, including browser racers, city-generation references and Three.js optimization research. External repositories are study references only; no external code or assets are assumed to be adopted.

## 1. Product and technical contract

### 1.1 Product target

Build a single-player, open-world street-racing game with a fictional Hyderabad-inspired city, arcade-accessible but physically coherent driving, traffic, police pursuits, vehicle ownership/customization, events, progression and story.

Initial release target is a browser game that works in Android Chrome-class browsers and desktop browsers. Do not make an APK, WebGPU, native-only plugin, or PC-only development workflow a prerequisite.

### 1.2 Core stack

- TypeScript + Vite.
- Three.js with WebGL as the baseline renderer.
- Rapier 3D through `@dimforge/rapier3d-compat`.
- HTML/CSS/TypeScript interface and input layer.
- IndexedDB for durable game saves and local data.
- Web Audio API for runtime audio.
- OSM-derived geographic source data; Copernicus DEM GLO-30 and suitable land-cover data where coverage/licensing permit.
- Offline Node-based tools for map processing, validation and asset preparation.

Pin compatible versions in M01. Do not copy snippets that assume a different Three.js release without testing against the pinned version.

### 1.3 World and coordinates

- Fictional city: Rainford City.
- First district: Madhavpur, inspired by Madhapur–Kondapur.
- Planned working geographic CRS: EPSG:32644.
- Runtime world scale: 1 unit = 1 metre.
- Runtime axis convention: X east, Y up, negative Z north, with a documented local origin.
- Geographic coordinates are transformed during preprocessing, not repeatedly in runtime.
- Keep original OSM facts, normalized geographic facts and fictional/gameplay additions in separate fields/layers.

### 1.4 Non-negotiable engineering rules

1. One module at a time, except documented interface-dependent coordinated changes.
2. Each module owns its data and public API; other modules do not reach into its private state.
3. Use typed contracts and dependency injection at system boundaries.
4. Preserve working behaviour. Do not delete or move legacy code until its replacement passes acceptance and regression checks.
5. No placeholder implementations reported as complete.
6. No fabricated geography, measurements, performance claims or test results.
7. Every source dataset and third-party asset must have provenance, attribution and license notes.
8. No secrets or personal credentials in Git.
9. Profile before optimizing; retain before/after evidence.
10. Keep a low-end Android performance path and graceful WebGL failure handling.
11. Simulation and rendering remain separate, coordinated by one runtime loop.
12. Every asynchronous operation must have cancellation, failure and lifecycle handling where appropriate.

## 2. Development phases and gates

| Phase | Modules | Outcome | Exit gate |
|---|---|---|---|
| A. Foundation | M00–M04 | Architecture, runnable app shell, runtime, physics owner and input | App boots, type-checks, renders, accepts input and shuts down cleanly |
| B. Driving core | M05–M08 | Controllable vehicle and camera/HUD | Repeatable desktop and Android driving acceptance scene |
| C. World foundation | M09–M13 | Validated geographic data, road graph, geometry and streamed sectors | Madhavpur test sectors load with connected roads and matching collision |
| D. Living world | M14–M16 | Traffic, navigation and environment/audio | Traffic follows valid road routes and scales simulation by distance |
| E. Pursuit gameplay | M17–M22 | Vehicle heat, police, search, bust and recovery | Full pursuit scenario passes deterministic state-transition tests |
| F. Player progression | M23–M28 | Garage, upgrades, events, economy/story and saves | Player progression persists and recovers across reloads |
| G. Quality and release | M29–M30 | Measured optimization, compatibility and deployment | Performance and compatibility gates pass on target browsers |

Modules are sequential by default. Shared interface work can be prepared earlier, but do not begin dependent feature implementation before its required contracts are stable.

## 3. Module specifications

### M00 — Architecture & Project Rules

**Goal:** establish the technical constitution before implementation.

**Owns:** architecture diagrams, coding conventions, module ownership, public API rules, decision records, error/result conventions and module completion template.

**Deliverables:**
- System context and runtime architecture diagrams.
- Module dependency map and ownership table.
- Naming, folder, import and error-handling conventions.
- World coordinate and unit contract.
- ADR process and definition of done.
- Test strategy and evidence format.

**Depends on:** none.

**Acceptance:** all planned modules have a single responsibility and owner; no circular dependency is designed; coordinate, time, lifecycle and persistence conventions are explicit; project rules are committed.

### M01 — Project Bootstrap & Toolchain

**Goal:** create a minimal reproducible browser application.

**Owns:** package manifest/lockfile, Vite config, TypeScript config, entry HTML, scripts, test/lint configuration, asset URL conventions and CI baseline.

**Deliverables:** Vite + TypeScript app shell; dev/build/preview/typecheck/test scripts; environment configuration without secrets; browser capability report; CI workflow.

**Depends on:** M00.

**Acceptance:** clean install succeeds; development server starts; production build succeeds; typecheck and a sample test pass; output runs in desktop and Android browser; no game systems are embedded in bootstrap.

### M02 — Runtime, Renderer & Frame Scheduler

**Goal:** own the browser lifecycle and the single coordinated frame loop.

**Owns:** renderer, scene, root camera registration, resize, visibility handling, frame scheduling, time source, render lifecycle and diagnostics interface.

**Deliverables:** WebGL renderer setup; pixel-ratio/quality configuration; resize and context-loss handling; fixed-step accumulator interface; delta clamp; pause/resume; ordered update phases; renderer disposal; renderer.info sampling hooks.

**Depends on:** M01.

**Acceptance:** scene renders; resizing and orientation changes work; background tab pauses safely; returning tab does not produce a physics time jump; renderer disposes without repeated resource growth; frame phases execute in documented order.

### M03 — Physics Runtime & Collision Foundations

**Goal:** own Rapier initialization and simulation world lifecycle.

**Owns:** Rapier init, PhysicsWorld, timestep/substeps, collision groups, collider registry, query pipeline, physics debug drawing and disposal.

**Deliverables:** one-time async Rapier initialization; fixed-step world stepping; world scale/gravity contract; collision layers; static collider creation API; ray/shape query API; deterministic test harness where supported.

**Depends on:** M00, M01, M02.

**Acceptance:** Rapier initializes once; stepping is stable under variable render frame rate; collision filters behave as specified; physics world is disposed/recreated without leaks; test bodies and static colliders behave predictably.

### M04 — Input Framework

**Goal:** provide device-independent input actions.

**Owns:** keyboard, pointer, touch, gamepad adapter where supported, action mapping, input state, dead zones, focus and pointer-lock handling.

**Deliverables:** action map (throttle, brake/reverse, steer, handbrake, nitro, interact, pause); analog/digital normalization; touch gesture adapter; remapping-ready settings model; input lost/focus recovery.

**Depends on:** M01, M02.

**Acceptance:** keyboard and touch produce the same action contract; simultaneous controls work; focus loss clears stuck keys; portrait/landscape touch input is usable; unsupported gamepad does not break startup.

### M05 — Vehicle Entity & Physics Controller

**Goal:** implement the player vehicle as a Rapier-backed entity with custom arcade handling.

**Owns:** vehicle entity lifecycle, chassis rigid body, wheel/contact probes, suspension forces, drivetrain force model, tyre grip, steering geometry and vehicle tuning data.

**Deliverables:** vehicle definition schema; chassis/collider; wheel contact and suspension; engine/brake/handbrake force; traction and lateral grip; speed/gear/RPM state; reset/recovery; debug telemetry.

**Depends on:** M03, M04.

**Acceptance:** vehicle accelerates, brakes, reverses and steers; remains controllable on slopes/bumps; wheels maintain plausible contact; no uncontrolled tunnelling at agreed test speeds; physics remains stable at the fixed simulation rate; tune values are data-driven.

### M06 — Camera System

**Goal:** provide stable driving and gameplay cameras.

**Owns:** chase camera, camera modes, follow target, collision/occlusion queries, smoothing, FOV effects and camera transition.

**Deliverables:** third-person chase camera; speed-sensitive FOV; look-ahead; camera collision; near-occluder fade interface; optional hood/bumper view; reset and transition handling.

**Depends on:** M02, M03, M05.

**Acceptance:** camera follows at multiple speeds; does not clip through nearby walls in test scenes; smoothing is frame-rate independent; camera changes do not alter vehicle physics; fade effect is optional and version-tested.

### M07 — HUD & Mobile Driving Controls

**Goal:** expose driving state and controls in a responsive interface.

**Owns:** speed/RPM/gear HUD, minimap placeholder contract, touch steering controls, pause/settings overlays and accessibility sizing.

**Deliverables:** responsive HUD; touch throttle/brake/steering/handbrake; pause overlay; input feedback; safe-area support; UI scaling.

**Depends on:** M02, M04, M05.

**Acceptance:** portrait and landscape layouts remain usable; controls do not block critical HUD; touch input latency is acceptable; pause stops gameplay safely; HUD reads vehicle state without mutating physics.

### M08 — Driving Mechanics & Feedback

**Goal:** add player-facing driving behaviour on top of M05.

**Owns:** drift state, grip transitions, nitro, airtime/landing feedback, damage hooks (if approved), camera/audio/UI event outputs and assist settings.

**Deliverables:** drift detection and tuning; nitro resource/activation interface; airborne/landing events; driving assists; vehicle feedback events.

**Depends on:** M05, M06, M07, M16 interface contract (audio implementation can follow).

**Acceptance:** mechanics have explicit state transitions and tuning; they do not bypass physics ownership; feedback is synchronized with actual vehicle state; all mechanics can be tested independently.

### M09 — Geographic Data Importer & Provenance

**Goal:** create reproducible geographic source ingestion.

**Owns:** source manifests, downloads/imports, CRS validation, normalization, geometry repair, attribution and data versioning.

**Deliverables:** OSM acquisition/import; DEM/land-cover importer where available; source checksum/metadata manifest; EPSG:32644 reprojection; geometry validity reports; immutable source archive rules.

**Depends on:** M00, M01 (tooling may run separately from browser app).

**Acceptance:** same source + config produces reproducible output; source IDs/tags and licenses survive; invalid geometries are reported; no missing attributes are fabricated; map extents and CRS are validated.

### M10 — Road Graph & Navigation Data

**Goal:** convert road features into a topologically valid graph.

**Owns:** road nodes/edges, directed connectivity, lanes, tags, access restrictions, turn restrictions, intersections, graph validation and serialization.

**Deliverables:** normalized graph schema; node/edge generation; one-way/access rules; turn restrictions; connectivity and dead-end diagnostics; route-query API; graph export.

**Depends on:** M09.

**Acceptance:** junctions connect correctly; one-way and access restrictions are preserved; graph route queries return valid paths; disconnected components and invalid edges are reported; source IDs remain traceable.

### M11 — Road, Junction & Collision Generator

**Goal:** generate drivable road visuals and physics from the road graph.

**Owns:** centreline sampling, road cross-section, lane surfaces, junction meshes, curbs/sidewalks, road markings, barriers and road collision geometry.

**Deliverables:** road ribbon mesh generator; junction templates/mesh stitching; lane and shoulder geometry; collision generation; material assignment; mesh validation.

**Depends on:** M03, M09, M10.

**Acceptance:** road surfaces are continuous through supported junction types; render and collision geometry align; no gaps/overlaps beyond documented tolerance; lane directions match graph data; sector boundaries stitch.

### M12 — Terrain, Buildings & Static Environment

**Goal:** create the static city environment from validated source layers.

**Owns:** terrain mesh, building footprints/heights, extrusion, parks/water/land-use, static props, material assignment, building metadata and static object grouping.

**Deliverables:** DEM terrain sampling; building footprint validation and extrusion; height provenance/fallback policy; environment layer generation; static scene grouping; material/texture pipeline.

**Depends on:** M09, M11.

**Acceptance:** terrain/building data aligns with road coordinates; unknown heights use documented fallback categories and are not misrepresented as source facts; geometry is valid; static subtrees can be safely frozen; attribution remains accessible.

### M13 — World Streaming & District Management

**Goal:** load and unload city sectors without exhausting browser memory.

**Owns:** sector manifests, sector lifecycle, visibility, spatial index, loading priority, memory budgets, boundary stitching and static resource disposal.

**Deliverables:** sector manifest format; async load/unload; distance/visibility policy; priority queue; resource ownership/disposal; loading failure/retry; district transition.

**Depends on:** M02, M11, M12.

**Acceptance:** sectors load around the player and unload outside range; no duplicate sectors; shared resources are reference-counted/owned safely; memory returns toward baseline after unload; boundary seams are not visible or collidable.

### M14 — Traffic Entities & Lifecycle

**Goal:** spawn and manage ambient traffic actors.

**Owns:** traffic vehicle entities, spawn/despawn rules, vehicle archetypes, lane occupancy and traffic actor lifecycle.

**Deliverables:** traffic definitions; spawn points; pooled actor lifecycle where useful; lane occupancy state; near/medium/far simulation tiers; despawn safety.

**Depends on:** M05, M10, M13.

**Acceptance:** traffic spawns only on valid road segments; no repeated overlapping spawns; actor counts respect budget; actors transition simulation tiers without teleporting or corrupting route state.

### M15 — Traffic Navigation & Behaviour

**Goal:** move traffic along the road graph safely.

**Owns:** route planning, lane following, speed policy, intersection decisions, following distance, yielding and local avoidance.

**Deliverables:** graph route planner; lane trajectory; intersection state machine; car-following; obstacle response; stuck recovery; deterministic scenario tests.

**Depends on:** M10, M14.

**Acceptance:** vehicles follow valid directed routes; obey one-way/access restrictions; handle junctions; avoid obvious rear-end collisions in test cases; recover from blocked/stuck states; distant traffic uses simplified simulation.

### M16 — Environment, Weather, Time & Audio

**Goal:** coordinate atmosphere and audio without coupling them to core physics.

**Owns:** time-of-day state, weather state, ambient effects, audio mixer, sound event routing, procedural/recorded sound playback and audio lifecycle.

**Deliverables:** environment state model; lighting/fog/weather profiles; rain/wetness hooks; Web Audio manager; engine/tire/impact/ambience events; mute/volume settings; suspend/resume.

**Depends on:** M02, M05, M08 (audio feedback contracts).

**Acceptance:** weather/time transitions are stable; audio starts only after browser user-gesture policy permits; audio resources are disposed; no hidden tab runaway; visual weather does not silently change physics without an explicit grip contract.

### M17 — Vehicle Heat & Pursuit History

**Goal:** implement independent heat per owned vehicle and persistent pursuit history.

**Owns:** heat values, heat events, last-used timestamps, elapsed-time decay, pursuit records and vehicle-specific heat state.

**Deliverables:** heat model 0–6; per-vehicle records; timestamp-based offline decay; heat event API; persistence interface; balancing configuration (values require approval).

**Depends on:** M23 data contract, M28 persistence interface; can be prototyped with fixtures before those modules finish.

**Acceptance:** heat is independent per vehicle; selecting another car does not transfer heat; elapsed time including offline time is applied exactly once; switching cars does not cancel an active pursuit; no arbitrary decay values are invented.

### M18 — Police Detection & Pursuit State

**Goal:** detect player activity and manage pursuit state transitions.

**Owns:** police perception, line-of-sight/visibility checks, detection scoring, pursuit state machine, target tracking and evidence accumulation.

**Deliverables:** patrol/detected/alert/pursuit/search handoff states; visibility and proximity inputs; detection timers; pursuit target record; state-transition events.

**Depends on:** M03, M10, M13, M17.

**Acceptance:** detection depends on explicit inputs; state transitions are deterministic under test; occlusion queries are bounded; pursuit tracks the correct vehicle/player target; no pursuit starts from unloaded invalid entities.

### M19 — Police Roles, Patrol & Dispatch

**Goal:** coordinate police units and response levels.

**Owns:** patrol routes, unit roles, dispatch queue, response budget, spawn rules and unit coordination.

**Deliverables:** patrol unit archetypes; dispatch policy; unit role assignment; spawn/despawn safety; response escalation interface; pursuit participant registry.

**Depends on:** M14, M15, M18.

**Acceptance:** dispatch respects configured limits; units spawn on reachable roads; roles are distinct; units do not duplicate or remain orphaned after pursuit end; response changes are testable.

### M20 — Tactical Pursuit AI

**Goal:** implement police driving and tactical coordination.

**Owns:** police vehicle control adapter, pursuit path planning, interception, blocking, roadblocks, spike-strip placement and helicopter support interface.

**Deliverables:** pursuit route planner; intercept/contain state; coordinated roadblock logic; tactical deployment rules; player safety/telegraphing feedback.

**Depends on:** M05, M10, M18, M19.

**Acceptance:** tactics are triggered by explicit conditions; roadblocks are placed on valid reachable roads; police do not use impossible graph paths; tactical state can be replayed in test scenarios; performance respects simulation tiers.

### M21 — Search, Escape & Cooldown

**Goal:** resolve lost-contact searches and successful escapes.

**Owns:** last-known-position, search zones, search expansion/decay, hideout checks, pursuit-breaker events and cooldown.

**Deliverables:** search region model; unit search assignment; visibility re-acquisition; escape conditions; cooldown rules; safehouse/hideout interface.

**Depends on:** M13, M18, M19, M20.

**Acceptance:** losing line of sight does not instantly end pursuit; search uses last-known evidence; re-detection resumes pursuit; escape only occurs after configured conditions; cooldown cannot be exploited by switching vehicles.

### M22 — Bust, Arrest & Impound

**Goal:** implement capture and vehicle recovery outcomes.

**Owns:** immobilization/capture meter, bust conditions, escape chance, arrest state, impound state, fines/penalties interface and recovery.

**Deliverables:** capture state machine; player feedback; arrest outcome; vehicle impound record; recovery flow; anti-softlock handling.

**Depends on:** M17, M18, M21, M23, M28.

**Acceptance:** bust triggers only under defined conditions; player vehicle is never permanently deleted; impound/recovery persists correctly; reload during outcome cannot duplicate or erase penalties; state transitions have tests.

### M23 — Garage & Vehicle Ownership

**Goal:** manage player vehicle collection and selection.

**Owns:** vehicle catalog, ownership records, active vehicle selection, garage UI and vehicle configuration loading.

**Deliverables:** vehicle catalog schema; owned vehicle records; selection service; garage interface; active vehicle swap flow; per-car state including heat/history references.

**Depends on:** M05, M07, M28.

**Acceptance:** owned vehicles load from catalog; selection swaps the active vehicle safely; vehicle-specific configuration and heat remain independent; failed asset load has fallback; no active pursuit is cancelled by vehicle switching.

### M24 — Upgrades & Customization

**Goal:** manage performance and visual modifications.

**Owns:** upgrade definitions, compatibility, performance modifiers, visual customization, pricing and installed configuration.

**Deliverables:** upgrade catalog; compatibility rules; vehicle stat calculation; paint/wheels/visual options; preview/commit/cancel; save integration.

**Depends on:** M23, M26, M28.

**Acceptance:** upgrades change only documented stats; invalid combinations are rejected; preview does not permanently mutate saved data; purchased changes persist and restore correctly; vehicle tuning remains within safe physics ranges.

### M25 — Racing Events & Results

**Goal:** provide structured race activities in the open world.

**Owns:** event definitions, start/finish triggers, route/checkpoints, countdown, opponents, timing, results and rewards handoff.

**Deliverables:** event schema; route/checkpoint validation; event state machine; start grid/countdown; lap/sprint/speed-trap event types as approved; result record.

**Depends on:** M05, M10, M13, M15, M26, M28.

**Acceptance:** event starts/ends once; checkpoint order and route validation work; invalid routes are rejected; results are reproducible; player cannot exploit event restart to duplicate rewards.

### M26 — Rivals, Rewards & Economy

**Goal:** provide balanced progression and reward transactions.

**Owns:** currency ledger, reward calculation, unlocks, rival profiles, progression gates, transaction validation and economy configuration.

**Deliverables:** currency ledger; reward transaction API; progression/unlock schema; rival roster and event links; economy balance config; audit log.

**Depends on:** M23, M25, M28.

**Acceptance:** transactions are atomic and idempotent; rewards cannot duplicate on retry/reload; unlock conditions are explicit; economy values are data-driven and require approval; save migration preserves balances.

### M27 — Story, Missions & Presentation

**Goal:** implement narrative progression and mission presentation.

**Owns:** story state, mission conditions, dialogue, cutscene orchestration, character references and mission triggers.

**Deliverables:** story/mission schema; dialogue presentation; mission state machine; trigger interface; skip/pause/accessibility; story save integration.

**Depends on:** M13, M25, M26, M28.

**Acceptance:** missions can be entered, completed, failed and resumed; dialogue state persists where required; skipping does not corrupt progression; story scripts do not directly mutate physics or economy internals.

### M28 — Save, Versioning & Recovery

**Goal:** provide reliable local persistence.

**Owns:** IndexedDB schema, repositories, migrations, transaction boundaries, autosave, backup/export/import and recovery.

**Deliverables:** database schema; versioned migrations; typed repositories; atomic save transactions; corruption detection; backup/export and restore; autosave policy.

**Depends on:** M01, M02; publish stable persistence interfaces early for dependent modules.

**Acceptance:** reload restores state; migration from previous schema passes fixtures; interrupted writes do not corrupt the save; import/export round-trip works; storage quota/failure is handled; test reset is explicit.

### M29 — Performance, Memory & Quality Optimization

**Goal:** establish and maintain measured performance on target devices.

**Owns:** performance budgets, telemetry, render optimization, simulation LOD, memory budgets, asset compression, profiling reports and regression thresholds.

**Deliverables:**
- `renderer.info` telemetry: draw calls, triangles, textures, geometries and shader programs.
- Rolling frame-time p50/p95/p99 sampler and reproducible benchmark scenes.
- Pixel-ratio and graphics-quality tiers.
- Static matrix freezing for eligible subtrees.
- BVH and cached raycast candidate policy where raycasts are frequent.
- KTX2/Basis pipeline and content-hash build cache when asset volume justifies it.
- Material/shader audit and selective simplification.
- Sector/entity simulation LOD and memory/disposal tests.
- Android and desktop performance reports.

**Depends on:** M02, M03, M11–M16 and representative gameplay modules.

**Acceptance:** every optimization has before/after measurements on named devices/scenes; no visual/functional regression; memory returns toward baseline after sector unload; quality tiers degrade gracefully; no unsupported external benchmark is presented as HYDERA evidence.

### M30 — Browser Compatibility, Deployment & Release

**Goal:** ship a reliable browser build.

**Owns:** browser support matrix, deployment, release packaging, smoke/regression automation, error reporting, versioning and release notes.

**Deliverables:** supported browser/device matrix; production hosting config; offline/error fallback policy; Playwright smoke tests where supported; release checklist; rollback procedure; user-facing controls/help.

**Depends on:** M01–M29.

**Acceptance:** production build deploys; desktop and Android smoke tests pass; WebGL failure is handled gracefully; touch/keyboard controls work; save/reload passes; critical gameplay flows pass; release artifacts and notes are reproducible.

## 4. Cross-module architecture contracts

### 4.1 Runtime ownership

- M02 owns the frame scheduler and update ordering.
- M03 owns Rapier world creation and stepping.
- Gameplay systems submit commands and read snapshots; they do not create independent animation loops or step Rapier themselves.
- UI observes state and emits actions; it does not mutate physics internals.
- Systems register/unregister with explicit lifecycle methods.

### 4.2 Time and determinism

- Render loop is requestAnimationFrame-driven.
- Simulation uses a fixed timestep accumulator with bounded catch-up.
- Large elapsed gaps are clamped or treated as pause/resume, not simulated as a huge burst.
- Physics, gameplay timers and visual interpolation use clearly distinguished time domains.
- Seed procedural world generation and test scenarios; never rely on Math.random for reproducible map layout.

### 4.3 World and sector contracts

- Sector size begins at 500 m × 500 m for testing; benchmark before locking.
- Every sector export includes schema version, CRS, local origin, source manifest references, bounds, feature counts and checksums.
- Road graph, render geometry, collision geometry and navigation data share stable feature IDs.
- Static and dynamic content are stored separately.
- Sector load/unload must have explicit ownership and disposal of geometries, materials, textures, BVHs and physics colliders.

### 4.4 Vehicle and AI contracts

- Vehicle controller accepts normalized control input and emits telemetry/events.
- AI uses the same vehicle control interface as the player where practical; it must not teleport cars to simulate driving except documented far-distance abstraction.
- Traffic and police route over the road graph; closed Catmull-Rom splines are suitable only for bounded circuit/event routes.
- Heat belongs to a vehicle record; active pursuit belongs to the pursuit session and target identity.

### 4.5 Persistence contracts

- Save data is schema-versioned.
- Modules persist through repositories/services owned by M28, not direct IndexedDB calls scattered through gameplay.
- Economy writes are transactional and idempotent.
- Vehicle heat stores last-updated timestamps and applies offline decay exactly once.
- Save migrations have fixtures for old versions and rollback/recovery handling.

## 5. Performance and quality strategy

Do not optimize from intuition alone. Start measuring in M02 and formalize budgets in M29.

### 5.1 First measurements

- Frame time p50/p95/p99.
- Renderer calls, triangles, texture count, geometry count and shader program count.
- CPU update time by subsystem.
- Physics step time and active collider/body count.
- Loaded sector count, entity count and approximate asset memory.
- Long tasks, garbage collection symptoms and input-to-response latency.

### 5.2 Optimization candidates

- Cap device pixel ratio; make quality configurable.
- Use instancing/batching for repeated static props where it reduces draw calls.
- Freeze matrices only for truly static, non-skinned subtrees.
- Use spatial sectoring and frustum/distance culling.
- Use BVH only for repeatedly queried static geometry; cache candidates and invalidate explicitly.
- Use KTX2/Basis texture compression with a versioned content-hash cache; preserve hard alpha-cutout quality.
- Remove unnecessary physical material features only after visual comparison.
- Use near-plane dither only for actual camera-occlusion cases and validate shader compatibility.
- Use full/medium/abstracted simulation tiers for traffic and police.
- Dispose sector resources and test memory recovery.

### 5.3 Benchmark honesty

External research measurements are hypotheses and prioritization clues. HYDERA's own results must record device model/class, browser/version, scene/sector, quality settings, warm-up, sample duration and build commit.

## 6. Map and asset data governance

### 6.1 Geographic pipeline

1. Preserve immutable original downloads in `map/source/`.
2. Normalize/reproject and validate in `map/processed/`.
3. Build graph and feature layers with source lineage.
4. Generate sectors and game-ready exports in `map/exports/`.
5. Publish only versioned runtime data into `public/world-data/`.

Keep original OSM IDs/tags. Do not treat missing road widths, speed limits, building heights or surface types as known. Any gameplay approximation must be separately labelled with its method and confidence.

### 6.2 Licenses and provenance

Maintain per-source records: owner/provider, URL, acquisition date, version/checksum, coverage, CRS, license, attribution text, modifications and redistribution conditions. OSM attribution and ODbL obligations must be reviewed for distributed database/derivative outputs. Asset licenses must be checked individually; repository MIT licenses do not automatically cover third-party media.

### 6.3 Asset pipeline

- Prefer original or clearly licensed assets.
- Keep source assets separate from optimized runtime derivatives.
- Generate KTX2 and mesh compression as build artifacts, not destructive edits to originals.
- Keep hard alpha-cutout textures on a quality-preserving path.
- Store source hash, tool version and settings hash for deterministic cache invalidation.

## 7. Repository layout proposal

```text
src/
  app/                 # bootstrap and composition root
  core/                # runtime contracts, events, time, lifecycle
  rendering/           # renderer, scene, materials, diagnostics
  physics/             # Rapier world, colliders, queries
  input/               # device adapters and action mapping
  vehicles/            # vehicle entity/controller/tuning
  camera/
  ui/
  world/               # sector runtime and environment
  traffic/
  police/
  racing/
  career/              # garage, economy, story, progression
  audio/
  save/
tools/
  geographic-importer/
  road-validator/
  asset-optimizer/
map/
  source/
  processed/
  reference/
  exports/
  metadata/
public/
  assets/
  world-data/
docs/
  architecture/
  decisions/
  development/
  map/
  modules/
  research/
tests/
  unit/
  integration/
  browser/
```

This is a responsibility map, not a requirement to create every folder empty at bootstrap. Add folders when the corresponding module begins.

## 8. Module completion template

Every module handoff must include:

1. Goal and scope delivered.
2. Files added/changed and ownership.
3. Public interfaces and data contracts.
4. Dependencies and integration notes.
5. Tests added and exact commands/results.
6. Build/typecheck results.
7. Manual desktop and Android checks where relevant.
8. Known limitations and unverified claims.
9. Performance/memory impact where relevant.
10. Documentation updated and next module readiness.

**Definition of done:** all module acceptance criteria pass, regression checks pass, docs are current, and no unresolved critical issue is hidden behind a "complete" label.

## 9. Current implementation status

All modules M00–M30 remain planned. The repository is scaffolded, but the game runtime, package toolchain, module implementations and automated tests have not yet been established.

**Recommended immediate sequence:** finalize M00 contracts and ADRs → implement M01 bootstrap → implement M02 runtime/renderer → implement M03 physics foundation → implement M04 input → build the first M05–M08 driving test scene. Geographic acquisition can progress as a parallel data-preparation track, but integration waits for stable world/coordinate contracts.
