# Repository Reference Library

This document records external repositories studied for HYDERA / Rainford City. Its purpose is to preserve **which repository taught us what**, where the evidence lives, what may be adapted, and what still needs verification.

This is a research register, not an instruction to copy external code. Before importing any implementation or asset, inspect its current license, dependencies, compatibility, provenance and runtime behaviour.

## How to maintain this register

Whenever a repository is studied:

1. Add one entry with the exact repository URL, owner/repository name, branch or commit inspected, and research date.
2. Record the repository's actual purpose and the important directories/files inspected.
3. Separate verified implementation facts from the author's claims and from our own interpretation.
4. Record useful ideas for HYDERA, the HYDERA modules they relate to, and what is explicitly **not** provided by the reference.
5. Record code and asset licenses separately. Never assume the repository's code license covers its assets or dependencies.
6. Record what was not tested. Do not describe a repository as fully validated unless its build, tests and relevant runtime paths were actually executed.
7. When new evidence changes a conclusion, update the entry and add the date/commit. Do not silently overwrite important historical findings.
8. Add the entry to this index and link it from the relevant module specification when implementation begins.

### Research status vocabulary

- **Inspected** — repository tree and selected source/docs were read.
- **Build checked** — install/build commands were executed successfully.
- **Tests checked** — test suite was executed and result recorded.
- **Runtime checked** — relevant behaviour was run and observed.
- **Adopted** — HYDERA has intentionally implemented the idea, with its own design and tests.
- **Rejected** — considered and deliberately not used, with reason.

A status must never be promoted merely because source code exists.

---

## 1. marginsystems/racing-game-starter

**Status: Inspected**

- **Repository:** [marginsystems/racing-game-starter](https://github.com/marginsystems/racing-game-starter)
- **Inspected ref:** `main` (repository tree and files as inspected on 2026-12-31; no immutable commit SHA was recorded)
- **Research date:** 2026-12-31
- **Role in HYDERA:** Reference for browser arcade-racing architecture, vehicle handling, track sampling, rendering quality, effects, audio, controls and testing.
- **Project described by repository:** Rainline, a single-player browser drift racer with two handcrafted circuits (Midnight Loop and Mirage Coast).

### What was inspected

- Repository root documentation and configuration: `README.md`, `AGENTS.md`, `ASSETS.md`, `LICENSE`, `package.json`, `tsconfig.json`, `vite.config.ts`, `index.html`, `game-settings.mjs`.
- Simulation: `sim/car.ts`, `sim/chassis.ts`, `sim/suspension.ts`, `sim/track.ts`, `sim/race.ts`, `sim/drift-score.ts`, and `sim/coastline/` including `drive.ts`.
- Application and presentation: `src/main.ts`, `src/race-scene.ts`, `src/input.ts`, `src/game.ts`, `src/render/stage.ts`, `src/render/quality.ts`, `src/world/city-venue.ts`, `src/world/venue.ts`, `src/world/mirage/assets.ts`, `src/world/mirage/pack.ts`, and audio/HUD/camera/world directories.
- Recursive tree inventory: 644 tracked files, including 141 test files, 38 files under `sim/`, 298 under `src/`, and 268 under `public/` at the time inspected.

### Verified technical findings

1. **Simulation/presentation separation:** `sim/` contains the vehicle and race simulation, while `src/` owns Three.js presentation, input, camera, HUD, effects and audio. This boundary is a useful architecture pattern.
2. **Custom arcade driving:** `sim/coastline/drive.ts` contains handling logic for longitudinal/lateral velocity, grip, slip angle, drift state, yaw response, steering, handbrake, braking, drag and boost. This is not merely a generic rigid-body car with steering added.
3. **Track representation:** `sim/track.ts` builds a sampled route from straight and curved circuit sections, computes tangents, normals and curvature, and provides route-location/progress helpers. It is useful as a route-mathematics reference, but it models a closed circuit, not an urban road graph.
4. **Vehicle structure:** `sim/chassis.ts` models collision damage, wheel alignment/pressure and detached debris. `sim/suspension.ts` provides spring-based suspension response and body pitch/roll.
5. **Fixed-step simulation:** `src/main.ts` defines a 1/120-second simulation step and a maximum number of catch-up steps per rendered frame. This supports stable simulation timing independently of variable display refresh.
6. **Input abstraction:** `src/input.ts` combines keyboard, gamepad and touch-driven virtual controls behind a common input interface.
7. **Rendering quality:** `src/render/stage.ts` uses a Three.js post-processing pipeline; `src/render/quality.ts` manages quality tiers and performance adaptation. This is a reference for scalable visual settings, not a guarantee that the same effects will perform well on phones.
8. **Procedural presentation:** the two venues use generated circuit geometry and scenery. Mirage includes authored relief and special features such as a tunnel, ramp, bridge and jump.
9. **Testing discipline:** the repository contains extensive simulation-focused tests and recorded-drive/handling checks. This is a good model for regression tests around vehicle tuning.
10. **Asset pipeline:** Mirage uses custom packed binary data and asynchronous asset preparation. The code demonstrates a compact runtime-loading approach, though HYDERA must choose formats and budgets based on its own assets and devices.

### Relevance to HYDERA

| Reference | HYDERA use | Relevant HYDERA area |
|---|---|---|
| `sim/coastline/drive.ts` | Study arcade handling, drift and grip response; implement and tune our own controller | M05 Vehicle Physics, M08 Driving Mechanics |
| `sim/car.ts` | Study explicit vehicle state and track-following state updates | M05, M08 |
| `sim/chassis.ts` | Study damage and detachable-part state | Future vehicle damage work |
| `sim/suspension.ts` | Study spring response, pitch, roll and wheel travel | M05 |
| `sim/track.ts` | Study sampled route geometry, curvature, projection and progress | M10 Road Graph, M25 Racing Events |
| `sim/race.ts`, `sim/drift-score.ts` | Study lap/race progression and drift scoring | M25 Racing Events |
| `src/input.ts`, `src/hud/touch-controls.ts` | Study unified input and mobile touch-control patterns | M04 Input Framework, M07 HUD & Mobile Controls |
| `src/render/stage.ts`, `src/render/quality.ts` | Study renderer setup and adaptive quality | M02 Rendering & Runtime, M29 Performance Optimization |
| `src/camera/` | Study chase/cockpit camera behaviour | M06 Camera System |
| `src/audio/` | Study engine-loop mixing and event-driven sound | M16 Environment & Audio |
| `src/world/` | Study procedural scenery, lighting, material and asset-loading patterns | M11–M13, M16 |

### Important limits — do not mistake this for HYDERA's foundation

- It is a **closed-circuit drift racer**, not an open-world game.
- Its city course is handcrafted circuit scenery, not an accurate Hyderabad/Madhavpur geographic reconstruction.
- It does not provide HYDERA's OSM ingestion, EPSG:32644 preprocessing, geographic sector system or city-wide road graph.
- It does not provide open-world traffic navigation, police detection/pursuit, career progression, garage economy or HYDERA's story systems.
- Its track-location helpers assume a sampled circuit and cannot simply replace a city road graph with intersections and branching roads.
- The package includes Rapier, but the inspected car handling is a custom simulation. Do not assume that the driving model is a Rapier vehicle implementation or that installing Rapier reproduces it.
- Its visual quality and asset footprint must not be copied as a phone performance target without profiling.

### Licensing and reuse precautions

- The repository's `LICENSE` is MIT for code.
- `ASSETS.md` separately identifies the provenance and licenses of non-code assets. Some assets require attribution, including CC BY 4.0 music.
- The asset register says the project is a trimmed copy of Rainline and that its circuit light-probe packing adapts Rain Department while its car physics adapt Coastline; those upstream projects are also identified as MIT in the repository documentation.
- **Do not copy the entire `public/` directory under the assumption that MIT covers it.** Review the exact asset row and preserve required credits and license terms.
- For any code adaptation, retain applicable MIT notices and record the source path, upstream URL, changes made and license in HYDERA's own provenance records.
- Do not reuse branded car identities, logos, protected game branding or other assets without appropriate rights.

### Verification limits

- **Inspected:** yes — repository tree, project guidance, configuration, major simulation modules, rendering/world modules and asset-license documentation.
- **Build checked:** no.
- **Tests checked:** no.
- **Runtime checked:** no.
- **Adopted in HYDERA:** no. This is currently a research reference only.

### Follow-up research

- Inspect the full `sim/coastline/drive.ts` implementation alongside its tests and upstream Coastline source before designing HYDERA's vehicle controller.
- Inspect `src/render/quality.ts` and the renderer passes with device profiling before choosing HYDERA quality tiers.
- Compare its custom track sampling with HYDERA's branching road graph and define a separate graph-to-rendered-road interface.
- Record an immutable commit SHA on the next review so future changes can be compared against this baseline.


## 2. ArnayG/redline

**Status: Inspected**

- **Repository:** https://github.com/ArnayG/redline
- **Inspected branch:** main
- **Inspected tree commit:** e97235e7bc3dd52e43700863a504b6156925ed37
- **Research date:** 2026-12-31
- **Tree inventory:** 393 blobs (159 js, 176 tests, 19 docs, 14 tools, 3 api, 6 vendor). GitHub reported 17,000 KB repository size.
- **Role in HYDERA:** Reference for a broad, dependency-free browser racing game: vehicle configurator, multi-mode driving, physics, AI, WebGL/Canvas rendering, mobile input, career and browser multiplayer.
- **Project described by README:** Redline combines a garage/car builder with circuit racing, drift, arcade stunt racing, demolition derby, drag, Formula 1, career and up-to-eight-player multiplayer.

### Files and areas inspected

- Entry/configuration: README.md, index.html, manifest.webmanifest, css/styles.css, vercel.json, .htaccess, .vercelignore, .github/workflows/test.yml.
- Core app/state: js/app.js, js/router.js, js/data.js, js/state.js, js/physics.js, js/render.js, js/platform/device.js.
- Simulation: js/race/tracks.js, js/race/vehicle.js, js/race/ai.js, js/race/engine.js, js/race/drift/session.js.
- Career: js/game/career.js and docs/GAME-SPEC.md.
- Network/backend: api/signal.js, api/turn-config.example.php and docs/NET-SPEC.md.
- Contracts: docs/SPEC.md, docs/RACE-SPEC.md, docs/RACE3D-SPEC.md, docs/LOWPOLY-SPEC.md, docs/UNIFY-SPEC.md and mode specs for Arcade, Derby, Drag, Drift and F1.
- CI: .github/workflows/test.yml.
- Recursive tree was complete (truncated=false). Fetching a root LICENSE returned 404; no top-level code license was verified.

### Verified technical findings

1. The README and index.html describe classic scripts loaded in a deliberate order, with no npm packages or build step required for the browser game. CI uses Node 20 for syntax checks, tests and packaging.
2. Modules attach to globalThis.CB / window.CB namespaces (CB.state, CB.physics, CB.race.vehicle, CB.race.engine, CB.game.career, CB.net.*). Script load order is an explicit integration contract.
3. js/state.js documents a central build object with normalized updates, subscriptions, undo/redo, URL share encoding, local save/load, import/export and real-dimension matching. Garage and race systems consume the same build data.
4. js/physics.js describes a pure deterministic calculator: ICE BMEP/volumetric-efficiency torque curves, forced induction, hybrid/EV curves, component mass and CG, aero, load-sensitive tyres, launch/traction, braking, lateral grip and quasi-steady lap estimates.
5. js/race/vehicle.js describes a planar four-wheel body-axis model, per-wheel rotational state, Pacejka-style combined-slip tyres and friction ellipse, load transfer, suspension lag, aero, drivetrain/differentials, TC/ABS, speed-sensitive steering and low-speed kinematic blending. It declares a maximum 1/240-second internal substep; the session contract uses a 1/120-second step.
6. js/race/tracks.js authors closed circuits from straight and constant-radius arc turtle segments, solves selected straight lengths to close loops, samples centripetal Catmull-Rom geometry, and exposes projection, speed profiles, point-at-distance and validation helpers. Target sample spacing is about 2 m. This is circuit geometry, not a city road graph.
7. js/race/ai.js is pure logic and documents lookahead line following, speed planning, collision avoidance, overtaking/defending corridors, recovery and seeded randomness.
8. js/race/drift/session.js wraps the common race engine. Free/trial/tandem use a practice session; race mode uses the normal race session. Drift assist/tune/scoring hooks have optional fallbacks.
9. js/game/career.js exposes pure career state, eligibility, rounds, standings, rival dialogue, deterministic AI-only simulations, race configuration and result recording. GAME-SPEC also describes economy, wear/fuel/damage/pits, replays/photo mode and achievements.
10. README describes a hand-written WebGL renderer and 2D Canvas fallback. RACE3D-SPEC specifies a compatible parallel renderer with its GL canvas below a transparent 2D HUD; it documents cameras, LOD, culling, shadows, effects, mirrors and adaptive quality. Those are documented targets, not runtime proof.
11. LOWPOLY-SPEC specifies station-based half-ring body geometry, material strips, optional cabin, polygon/prism/box details, wheels, LOD and generated fallback. Its targets are 600–2,500 triangles for detailed cars and 300–500 for distant LOD; these counts were not independently measured.
12. index.html includes viewport, safe-area and mobile metadata plus a manifest. README claims touch/tilt controls and automatic graphics quality. Input source headers describe camera-based hand/marker steering and gesture pedals; these are optional reference ideas, not HYDERA requirements.
13. NET-SPEC specifies host-authoritative star topology up to eight players, WebRTC reliable control and unreliable fast-state channels, interpolation/prediction and relay fallback. api/signal.js implements signalling/relay operations, tokens, TTLs, rate limits, optional Redis REST storage and optional TURN credential minting. This is host-authoritative, not dedicated-server authority.
14. The tree has 176 test files. CI runs syntax checks, node tests/run.js with a 6 GB heap allowance, and builds a cPanel ZIP. Tests were not run during this inspection.
15. README documents static hosting, a zero-dependency Node dev server, Vercel signalling with Upstash and PHP/cPanel alternatives. Online multiplayer requires configured backend storage and suitable ICE/TURN connectivity; local single-player does not depend on that service.

### HYDERA relevance

| Redline reference | Study/use | HYDERA areas |
|---|---|---|
| js/race/vehicle.js; js/physics.js | Vehicle state, combined-slip tyres, drivetrain coupling, consistent launch/traction | M03, M05, M08 |
| js/race/tracks.js | Sampling, curvature, projection, spatial lookup, width offsets and validation | M10, M11, M25 |
| js/race/ai.js | Lookahead steering, speed profiles, collision avoidance and seeded AI | M15, M20 |
| js/race/engine.js; race specs | Fixed-step session boundary, snapshots/events and deterministic results | M02, M05, M25 |
| js/race/gl; RACE3D-SPEC.md | Renderer interface, 2D fallback, layered HUD, cameras and quality tiers | M02, M06, M29 |
| LOWPOLY-SPEC.md; js/shapes | Parametric car mesh authoring and LOD | Future vehicle asset pipeline |
| js/state.js; js/game/career.js; GAME-SPEC.md | Normalized state, undo, profile, progression and replay patterns | Future M23–M28 |
| js/net; api/signal.js; NET-SPEC.md | WebRTC topology, transport abstraction and relay fallback | Future multiplayer |
| js/input; js/platform/device.js | Touch/gamepad/device detection and adaptive quality | M04, M07, M29 |
| tests; tools; CI | Pure simulation tests, deterministic seeds, reports and packaging | All modules; M30 |

### Limitations for HYDERA

- No OSM ingestion, EPSG:32644 preprocessing, 500 m sector grid or Hyderabad/Madhavpur source data was identified.
- Its track representation is closed-circuit geometry, not a branching directed urban graph.
- Racing opponent AI is not city traffic routing or police dispatch/pursuit orchestration.
- Its host-authoritative multiplayer is distinct from dedicated-server authority and outside HYDERA's initial single-player scope.
- Real manufacturer/model names and specification references do not grant rights to protected 3D assets, trademarks, logos, sounds or branding.
- Low-poly documentation is a mesh-authoring method, not a reusable HYDERA asset pack.

### Licensing and provenance cautions

- No root LICENSE file was found (direct fetch returned 404). **Redline code license is unverified; do not copy or adapt code until licensing is clarified.**
- MediaPipe under vendor/mediapipe/tasks-vision-0.10.35 has its own LICENSE and NOTICE.txt; that does not establish the license for Redline itself.
- Image/audio/game asset provenance was not exhaustively audited. README notes vehicle names/model designations are trademarks of their owners and states Redline is not manufacturer-affiliated.
- Treat Redline code and assets as study-only until their individual rights are confirmed. Do not import vendor/ or game assets based solely on repository presence.

### Verification limits

- **Inspected:** yes — complete tree and selected application, simulation, career, networking, documentation and CI files.
- **Build checked:** no.
- **Tests checked:** no (workflow inspected only).
- **Runtime checked:** no.
- **License checked:** incomplete; root license missing, MediaPipe has separate license/notice.
- **Adopted in HYDERA:** no; research reference only.

### Follow-up research

1. Revisit if a root license is added or the owner confirms reuse terms.
2. Read complete vehicle, race engine, WebGL renderer and associated tests in focused passes before implementing analogous HYDERA systems.
3. Inspect full js/net client transport before considering multiplayer.
4. Profile HYDERA target phones before adopting comparable visual/simulation complexity.
5. Use Redline track math only as reference for local road-segment geometry; retain HYDERA's geographic road graph and sector pipeline.

---

## 3. Future repository entries

Add new references below using the same structure. Keep one distinct entry per repository; do not merge findings from similarly named repositories.

| Repository | Main subject | Status | Entry |
|---|---|---|---|
| `marginsystems/racing-game-starter` | Browser drift racer; vehicle simulation and rendering | Inspected | This document, Section 1 |
| `ArnayG/redline` | Dependency-free multi-mode browser racer; vehicle dynamics, track math, AI, rendering, career and WebRTC | Inspected | This document, Section 2 |
