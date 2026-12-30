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


## 3. Avinashukla960/3d-Car-game

**Status: Inspected**

- **Repository:** https://github.com/Avinashukla960/3d-Car-game
- **Inspected branch:** main
- **Inspected tree commit:** 24bb680531601e00ddae3d2a79d54df19778d298
- **Research date:** 2026-12-31
- **Tree inventory:** exactly 2 tracked files: README.md and index.html (recursive tree complete, truncated=false). GitHub reported repository size 61 KB.
- **Role in HYDERA:** Small Three.js prototype reference for a minimal browser 3D driving scene, simple follow camera, primitive car construction, procedural obstacle placement and basic NPC state machines.
- **Project described by README:** A browser-based 3D driving game with a 500×500 grass map, pedestrians, trees and a giant chaser NPC.

### Source files inspected

- README.md — project description, controls, feature claims, run instructions, project structure and MIT licence declaration.
- index.html — complete game source, inline styling, Three.js CDN import and inline ES module containing initialization, scene construction, car mesh, obstacles/NPCs, keyboard controls, movement, collisions, camera and animation loop.

### Verified implementation findings

1. **Single-file architecture:** all game logic, rendering, mesh creation, collision logic, NPC behaviour and the animation loop live in one index.html. There are no source directories, build scripts, package manifest, tests or asset folders in the inspected tree.
2. **Rendering dependency:** index.html loads Three.js r128 from cdnjs as a global script, then reads window.THREE from an inline type=module script. Despite the README saying no dependencies/build tools, runtime rendering depends on network access to that CDN unless Three.js is separately supplied.
3. **Scene setup:** creates a Three.js Scene with sky-blue background and fog, PerspectiveCamera (75-degree FOV), WebGLRenderer with antialiasing, PCF soft shadows, ambient and directional lighting. Directional shadow map is configured at 2048×2048 and the light target follows the player car.
4. **World geometry:** creates a 500×500 PlaneGeometry grass surface. Places up to 150 procedurally generated trees and 50 pedestrian groups randomly across a roughly 480×480 coordinate spread, with a start-area exclusion radius. Adds one chaser NPC at a fixed starting position. This is a flat bounded test arena, not an open-world road/city map.
5. **Vehicle mesh:** builds a car from primitive BoxGeometry and CylinderGeometry meshes, with cabin, wheels, grille, mirrors and emissive head/brake/reverse light materials. The car is not a scanned or detailed vehicle model; it is a group of primitive meshes.
6. **Driving model:** vehicle motion uses scalar forward velocity and turnRate. Arrow keys apply fixed per-frame acceleration and steering rates, velocity is multiplied by a friction factor when coasting, reverse is capped separately, and steering turn rate self-centres using damping. Steering sensitivity is reduced with speed. This is an arcade prototype model, not a tyre/contact/rigid-body vehicle simulation.
7. **Frame-rate coupling:** acceleration, friction, steering damping, NPC movement probabilities, turn increments, fall animation and chase movement are applied per animation frame, not scaled by elapsed time. Consequently behaviour and effective speed can vary with refresh rate or frame rate. There is no fixed-step accumulator or delta-time integration in the inspected loop.
8. **Collision model:** collision is approximated by distance between object positions against the sum of collisionRadius values. Trees cause a bounce-back velocity response; pedestrians switch to fallen state and slow the car; first contact with the chaser switches it from wandering to chasing. This is a basic circular proximity test, not mesh/OBB collision or physics-engine contact.
9. **Pedestrian AI:** each pedestrian has a simple wander behaviour, a per-frame random turn chance, forward movement, boundary reversal and a fallen state animated by rotating the group.
10. **Chaser AI:** the oversized humanoid NPC begins wandering, changes to chasing on first contact with the car, turns toward the car using angle interpolation, then advances at a fixed chase speed. It is a simple reactive state machine without pathfinding, obstacle avoidance, perception cones or tactical pursuit.
11. **Camera:** the chase camera transforms a fixed offset by the car world matrix, linearly interpolates camera position, then looks at the car. It is a simple smoothing technique; the source does not implement collision avoidance, spring-damper dynamics or camera modes.
12. **Lighting behaviour:** headlight emissive intensity is toggled while accelerating, brake lights while braking/coasting, and reverse lights when reversing. The README describes these as animated lights; the source toggles material emission rather than showing a full dynamic headlight beam system.
13. **Input and UI:** keyboard arrows only. README explicitly lists mobile touch/joystick controls, sound, score, roads/buildings, multiple chasers and minimap as possible improvements, so these should be considered absent in this version.
14. **Demo and deployment:** README provides a GitHub Pages live link and says the HTML can be opened directly. Since Three.js is fetched from a CDN, offline use without a cached dependency is not established.
15. **Licence:** README declares MIT. The inspected tree has no separate LICENSE file, so this is a README-level licence declaration rather than a verified canonical licence file. Confirm the owner's intended licence before reuse and preserve attribution/notices if relying on that declaration.

### HYDERA relevance

| Reference | Useful lesson | HYDERA application |
|---|---|---|
| Three.js scene setup in index.html | Minimal scene/camera/renderer initialization and fog/lighting baseline | M02 Rendering & Runtime |
| createCar() | Grouping body, cabin, wheels, lights and small details into a vehicle scene graph | Vehicle visual prototype/asset pipeline |
| updateGame() | Basic velocity, friction, reverse and speed-sensitive steering concept; use only as a prototype baseline | M05 Vehicle Physics, M08 Driving Mechanics |
| createTree() and world placement loops | Procedural primitive obstacle generation and deterministic placement opportunity | M12 Terrain & Building Generator, M13 World Streaming |
| createPerson(), createChaserNPC() | Explicit small NPC state machines and contact-triggered state transitions | General AI prototyping; not a police AI solution |
| collisionRadius proximity checks | Cheap broad-phase/proximity prototype idea | M03 Physics Integration (replace with Rapier/robust collision) |
| camera offset transformed by car matrix | Simple chase-camera coordinate technique | M06 Camera System |

### Limitations for HYDERA

- The map is a single flat 500×500 grass plane, with no road network, buildings, terrain elevation, water, district layout or geographic data.
- No OSM ingestion, map sectorization, spatial streaming, route graph or road mesh generation exists.
- Vehicle dynamics are per-frame scalar velocity/turn-rate logic, not a four-wheel, tyre, suspension or rigid-body simulation.
- No delta-time handling or fixed-step physics; frame-rate independence is not implemented.
- No mobile controls, touch UI, gamepad, audio, save system, career, races, traffic system, police, multiplayer or minimap is implemented in the inspected source.
- Pedestrian and chaser AI are very simple local state machines; there is no navmesh/road graph pathfinding or obstacle-aware movement.
- Collision is position-distance/radius based and has no physical contact solver.
- Procedural tree/person placements use Math.random with no recorded seed, so the world is not reproducible from a fixed seed.
- The CDN dependency means direct local launch is not fully self-contained/offline.

### Licensing and reuse precautions

- README declares MIT, but the tree contains no separate LICENSE file. Treat the licence as README-stated and confirm the author's intent before incorporating code.
- Three.js r128 is loaded externally from cdnjs; its licence and hosting terms are separate from the repository's own code licence.
- No bundled 3D art or external asset catalogue was found; scene geometry is constructed from Three.js primitives in code.
- Record the repository URL, file path, licence declaration and any modifications if code is later adapted.

### Verification limits

- **Inspected:** yes — complete two-file repository tree and the full README and index.html.
- **Build checked:** not applicable / not run; no build system or package manifest is present.
- **Tests checked:** no test suite exists in the inspected tree.
- **Runtime checked:** no — source inspection only; the GitHub Pages demo was not launched in a browser here.
- **License checked:** README declares MIT; no root LICENSE file was present.
- **Adopted in HYDERA:** no. Research reference only.

### Follow-up research

1. Use this only as a minimal Three.js scene and NPC-state-machine reference, not as the HYDERA world or driving foundation.
2. For HYDERA, replace the per-frame movement with the planned unified requestAnimationFrame loop plus fixed-step Rapier updates and input sampling.
3. Use the existing geographic pipeline and sector graph for Rainford City rather than generating a random flat grass plane.
4. If considering code reuse, first confirm the README MIT declaration with the author and vendor Three.js locally or retain a deliberate, documented CDN dependency policy.

---


## 4. Ebinezer-cloud/TorqueVerse-3D

**Status: Inspected**

- **Repository:** https://github.com/Ebinezer-cloud/TorqueVerse-3D
- **Inspected branch:** main
- **Inspected tree commit:** 04885c5218c975550800fbef0aa8c9c0d10775e2
- **Research date:** 2026-12-31
- **Tree inventory:** 12 tracked files across root, assets/ and tests/; recursive tree complete (truncated=false). GitHub repository size reported 198 KB.
- **Role in HYDERA:** Reference for a plain-JavaScript Three.js browser driving game with several modes, a procedurally composed cartoon city, batched/instanced city geometry, light city traffic and pedestrians, responsive touch UI, persistent records and browser integration testing.
- **Project README describes:** Forest & River Playground, Dusk Circuit Race and Toon City, with arcade driving, AI rivals, traffic, pedestrians, collectibles, stunts, garage paint, audio, multiple cameras, lighting modes, graphics tiers, minimap and PWA support.

### Files inspected

- `README.md`, `LICENSE`, `progress.md`, `claude-review.md`
- `index.html` (full 264,583-character source fetched; large source was examined in focused line ranges and key function regions)
- `assets/toon-city-world.js`
- `assets/toon-city-life.js`
- `tests/toon-city-check.mjs`
- `sw.js`, `manifest.json`, `capacitor.config.json`

### Verified technical findings

1. **Single-page core with two city subsystems:** most menus, scene setup, vehicle, modes, physics, camera, audio, UI, save handling and shared game loop are in one large `index.html`. Toon City construction is separated into `assets/toon-city-world.js`; animated traffic and pedestrians are separated into `assets/toon-city-life.js`. This is still a global-script architecture rather than a modular TypeScript/build-based app.
2. **Runtime stack:** Three.js r128 is loaded from cdnjs as a global script. The application uses plain JavaScript/HTML/CSS and WebGLRenderer. The README's no-traditional-engine approach is accurate; the CDN remains an external runtime dependency. No package.json/build configuration was present in the complete tree.
3. **Three distinct modes:** menu and URL routing expose forest (`forest` / legacy `city` alias), circuit race (`race`) and Toon City (`tooncity` / `town`). A `highway` mode parameter is present but its route branch is empty in the inspected entry logic; separate highway-related code exists in the large page, so availability should not be assumed without runtime checks.
4. **Vehicle presentation:** `createBrunoBuggy()` builds a detailed stylized off-road buggy from Three.js primitives and grouped meshes: chassis, body, bullbar, lights, cabin/glass, roll cage, wheels and nitro exhaust effects. It is a procedural visual model, not a licensed external vehicle asset.
5. **Simulation timing:** the current `stepGame(dt)` runs a 1/60-second fixed step through an accumulator, clamps frame catch-up, and pauses simulation when paused. `window.advanceTime(ms)` switches to manually advanced fixed steps for deterministic testing. This is more robust than per-render-frame movement; not all auxiliary systems have been proven deterministic.
6. **Player movement:** `updatePlayer(dt)` normalizes many movement increments against a 60 Hz baseline using a clamped factor `k`. This is a fixed-step arcade controller, not a wheel-by-wheel tyre model or a full rigid-body vehicle simulation. Vehicle movement includes acceleration/braking/reverse, steering, drift/handbrake, nitro, airborne motion, surface/obstacle interactions, skid/smoke effects and impact responses.
7. **Camera:** four views are implemented in the camera update path: chase, isometric, top-down and bumper. Chase view interpolates heading and position, speed influences field of view, manual yaw/pitch and zoom modify framing, and screen shake is supported.
8. **City geometry generation:** `createToonCityWorld(THREE, scene)` creates a hand-authored 820-ish-unit toy city from primitive geometry. Seven road coordinates create a rectilinear road grid; 6×6 blocks contain parks/plaza or buildings. Named areas include Central Square, Harbor Walk, Sunbeam Park, Pastel Village and Pool Club. Building facades, shopfronts, awnings, roof treatments, park props, a clock tower, waterfront promenade, boats, hills and road markings are programmatically assembled.
9. **Deterministic city layout:** city placement uses a deterministic sine/hash-style `random(n)` function for repeatable geometry variation. The city is hand-composed from authored layout rules, not generated from GIS/OSM, terrain data or a seeded procedural road network.
10. **Geometry batching/visibility:** the city groups primitive instances by geometry type and spatial chunk, uses `THREE.InstancedMesh` with per-instance colors, builds a shared 1024×1024 canvas texture atlas for shop/landmark signs, and batches sign geometry by chunk. Chunk groups are culled by player distance and camera frustum; broad ground/water chunks remain visible. Shadow proxies use instanced boxes rather than rendering all facade details into the shadow map.
11. **Resource lifecycle:** world and life modules expose `dispose()`; world disposal releases instanced meshes where supported, owned geometries/materials/textures and chunk groups. Life module owns its geometry/material batches and removes its root. The integration test attempts to detect GPU geometry/texture growth across repeated city entries. Source inspection alone does not prove the lifecycle test passes.
12. **City population:** `createToonCityLife` initializes 42 traffic vehicles and 96 pedestrian agents. The module uses deterministic LCG-style random state for population and shared GPU batches (the source header describes 11 GPU batches). Traffic and pedestrian updates are separate from static city construction. Player/traffic collision resolution sweeps movement against nearby traffic boxes; pedestrians react to horn/player proximity. This is local movement logic, not full road-graph navigation or pedestrian pathfinding.
13. **Graphics/performance controls:** mobile detection adjusts antialiasing, pixel ratio and shadow type/resolution. User-facing quality tiers adjust city visibility/shadow proxy behaviour and rendering settings. The city is optimized with instance batching and chunk culling, but no independently measured FPS/device profile was produced in this inspection.
14. **Persistence:** a `PersistenceManager` stores gameplay records and selected paint in browser storage, including best lap/score, collected stars and other record fields. Settings/records are updated through manager methods and reflected in menu UI. Storage schema/migration and cross-device sync are not provided.
15. **Audio:** `SoundEngine` uses Web Audio API synthesis for effects/engine feedback; `ArcadeBGMSequencer` synthesizes bass/lead patterns with oscillators and filters. Speed and nitro modulate tempo/filter behaviour. README calls this procedural radio; this is synthesised browser audio, not a licensed recorded music catalogue.
16. **Browser test strategy:** `tests/toon-city-check.mjs` uses Node's assert and Playwright, supports a supplied Playwright package path, launches Chromium with WebGL/SwiftShader flags, and drives a test mode using `advanceTime`. It contains checks for mode menu, city load/render, driving/steering/nitro, pause/resume, reset, camera cycling, world disposal/resource growth, regression to other modes, graphics tiers, traffic/walker movement, horn reactions, collisions, all 16 city stars, landmarks, mobile touch controls, portrait layout and browser errors. These are test definitions only; this study did not execute them.
17. **PWA/mobile packaging:** `manifest.json` defines standalone landscape display; `sw.js` uses network-first for game documents with cache fallback and cache-first for other resources, with a pinned Three.js CDN URL. `capacitor.config.json` exists with `webDir: "."`, but no Android project or package manifest exists in the inspected tree; presence of config does not prove a buildable APK workflow.
18. **Review history:** `claude-review.md` records an earlier playability audit and claims subsequent fixes to frame-rate handling, collision response, ramp gating, AI collisions/rubber-banding, lap sectors, nitro regeneration, camera FOV/audio/pause, bridge surfaces, collider registration and service-worker update strategy. That review's status and historical claims are corroborating project documentation, not independent test evidence. It also reports earlier mobile foliage draw-call concerns; current Toon City uses instancing, while older forest foliage may have different performance characteristics.
19. **Project progress note:** `progress.md` records a 2026-09-09 Toon City brief and the intent to validate desktop/mobile screenshots, controls, collisions, mode switches, render counters and errors. It says browser verification was pending at that note's timestamp.

### HYDERA relevance

| TorqueVerse reference | Useful study | HYDERA relevance |
|---|---|---|
| `assets/toon-city-world.js` | Chunked instancing, simple atlas text/sign geometry, primitive building composition, distance/frustum visibility, world disposal | M02 Rendering & Runtime, M12 Terrain & Building Generator, M13 World Streaming |
| `assets/toon-city-life.js` | Separate dynamic actor layer, instanced pedestrian/vehicle rendering, seeded population, swept player-vs-traffic collision | M14 Traffic System, M15 Pedestrian/World AI, M29 Performance |
| `index.html` fixed-step loop and `advanceTime` | Deterministic step hook and browser integration-test interface | M02, M03 Physics Integration, M30 Browser Compatibility & Release |
| `createBrunoBuggy()` | Procedural low-poly vehicle scene-graph construction | Vehicle visuals/asset pipeline |
| `updatePlayer(dt)` | Arcade driving feel, drift/nitro/airborne feedback; compare against HYDERA's Rapier controller rather than replacing it | M05 Vehicle Physics, M08 Driving Mechanics |
| camera update | Four camera modes, speed FOV, smooth follow and manual orbit | M06 Camera System |
| `PersistenceManager` | Browser-local record/settings persistence and menu update pattern | M24 Save/Profile |
| Web Audio synthesizers | Procedural engine/effects/music patterns | M16 Environment & Audio |
| Playwright check script | State hooks, deterministic simulated time, mobile viewport/touch, resource-leak regression | M30 Browser Compatibility & Release |

### What TorqueVerse does not provide for HYDERA

- No OSM/Overpass ingestion, Copernicus DEM, EPSG:32644 projection, GIS preprocessing, sector-grid exports or geographically accurate Madhavpur/Rainford City.
- Its road layout is a hand-authored regular grid, not a topologically connected urban road graph derived from source data.
- No Rapier vehicle/rigid-body simulation was identified; the player movement is a custom arcade controller.
- No city-wide routing/network graph, lane-level traffic routing, complex intersections, traffic lights with route-aware agents or pedestrian navmesh/pathfinding was established.
- It does not implement HYDERA's heat-per-car ownership/decay, police search/disptach/pursuit system, roadblock strategy, career economy or story continuity.
- No multiplayer implementation was found in the inspected files, despite multiplayer appearing as a possible future improvement in README.
- No production asset pipeline, externally-authored 3D vehicle catalogue, large-world streaming or real geographic terrain system is included.

### Licensing and reuse precautions

- Root `LICENSE` contains the MIT License, copyright 2026 Ebinezer. Code reuse is permitted under its conditions, including retaining copyright and permission notices.
- No separate asset provenance catalogue was found. The city and buggy are generated from code primitives; the repository README refers to banner/demo/screenshot/trailer media that are not present in the inspected recursive tree (the tree contains a PNG named `creators victory.png`). Check provenance and rights for each media item before reuse.
- Three.js r128 is a third-party CDN dependency with its own license and version lifecycle; that is separate from the repository's MIT notice.
- Preserve the source MIT notice in any substantial adapted code, document source paths and changes, and do not assume third-party fonts/images/media inherit the repository license.

### Verification limits

- **Inspected:** yes — complete repository tree; complete README, license, progress note, review note, PWA/config files, city modules and test source; full `index.html` fetched and reviewed in focused source sections.
- **Build checked:** no — no package manifest/build setup in the complete tree; no local install/build performed.
- **Tests checked:** no — Playwright test script was read but not executed.
- **Runtime checked:** no — game was not launched in a browser during this study.
- **License checked:** root MIT file read; external CDN and media rights remain separate.
- **Adopted in HYDERA:** no. Reference only; no code/assets copied.

### Follow-up study before adopting ideas

1. Inspect complete `toon-city-life.js` and all remaining relevant `index.html` systems against HYDERA requirements before designing an integration.
2. Compare the city chunk/camera frustum culling with HYDERA's larger sector streaming and profile both.
3. Compare the city life module's fixed-route vehicle loops and pedestrian movement with a real road graph and intersection/lane ownership.
4. Reproduce the test script on a local copy and run Playwright on desktop Chromium plus actual Android browsers; record performance, rendering counts, crashes and device heat.
5. Treat its fixed-step arcade movement as a feel reference only; retain the planned Rapier-based HYDERA physics boundary.
6. Check all media files and third-party libraries' rights separately before any reuse.



## 5. prashant371/velocity-rush

**Status: Inspected**

- **Repository:** https://github.com/prashant371/velocity-rush
- **Inspected branch:** main
- **Inspected tree commit:** 4a760c91c6b51e21e1bde2262367a6e2583b61f0
- **Research date:** 2026-12-31
- **Tree inventory:** 16 tracked files; recursive tree complete (truncated=false). Root includes README.md, index.html and css/style.css; js/ contains 13 JavaScript modules. GitHub repository size reported 59 KB.
- **Role in HYDERA:** Reference for a modular, vanilla-JavaScript Three.js circuit racer with a custom arcade car controller, spline circuit generation, spline-following race AI, local garage/progression, procedural audio, weather and mobile/gamepad input.
- **README describes:** 20 unlockable cars, nine tracks/environments, AI rivals, upgrades, five weather modes, eight power-ups, procedural Web Audio, effects and keyboard/touch/gamepad controls. These feature claims are recorded separately from what source inspection proves.

### Files inspected

- Complete recursive tree; README.md; index.html; css/style.css.
- All 13 JavaScript module files: `js/config.js`, `main.js`, `game.js`, `car.js`, `physics.js`, `track.js`, `ai.js`, `input.js`, `garage.js`, `save.js`, `audio.js`, `particles.js`, `weather.js`, `ui.js`, `menu.js`.
- Note: the tree contains 14 JS files (including menu.js); total repository tree is 16 files when README, index and CSS are counted.
- No package.json, tests directory, assets directory or root LICENSE file was found in the complete tree. README links to MIT License/(`LICENSE`), but the target file is absent (404); code licence is therefore **declared by README but not confirmed by a root licence file**.

### Verified technical findings

1. **Modular classic-script architecture:** game responsibilities are split into separate files and loaded in explicit order from index.html after the Three.js r128 CDN script. Modules use global classes/constants and IIFEs (for example `CONFIG`, `RaceSession`, `Car`, `Track`, `AIController`, `PhysicsEngine`, `AudioEngine`, `HUD`, `GarageUI`, `MenuSystem`, `SaveSystem`). This is separation by file, but not ES modules/import-export or a TypeScript package architecture.
2. **Bootstrap and UI:** index.html contains loading/menu/race-select/garage/leaderboard/settings/HUD/pause/result screens, canvas, race options and mobile controls. `main.js` performs a timed loading-screen sequence, loads saves/settings, initializes menu and installs resize/fullscreen/touch handlers. Loading progress is a staged UI sequence, not evidence of incremental asset loading.
3. **Configuration-driven content:** `config.js` centralizes physics/gameplay/render/audio constants, difficulty multipliers, track definitions, vehicle definitions, upgrades, power-ups, body colours, AI names and weather parameters. It defines nine named track environments and 20 vehicle entries. Track layouts and car stats are configuration data, not externally-loaded track or vehicle assets.
4. **Track representation:** `Track` builds a closed `THREE.CatmullRomCurve3` from hand-authored 3D control points, then samples it (240 segments for road ribbon) to create a road mesh, centre markings, curbs, barriers, start line and eight checkpoints. It places 40 coins and eight power-ups along the loop. There are nine hard-coded environment layouts. This is a closed racing circuit, not procedural open-world topology or a geographic road network.
5. **Track mesh construction:** road ribbon vertices are generated from curve points and horizontal perpendicular normals; lane dashes and curb strips are separate buffer geometries. The circuit track width defaults to 14 world units. Barrier walls are built as many individual box meshes (180 segments per side), rather than an instanced barrier batch. Track environment scenery is generated with simple primitive buildings/trees and random placements around the spline.
6. **Track spatial queries:** the physics module calls `track.getProgress(position)`, `getPositionAt(t)` and `getTangentAt(t)` to estimate nearest location and lateral offset from the spline. Track source includes sampled points / lookup facilities for route progress. The spline query is useful for circuit confinement and lap progression; it does not solve nearest-edge queries on a branching road graph.
7. **Vehicle model:** `Car` generates a stylized car scene graph from box/cylinder primitives: body, skirts, front/rear bumpers, grille, cabin, windows, pillars, spoiler, four wheel groups, headlight lenses/spotlights, tail/brake lights, neon underglow and exhaust points. Different body dimensions are data-driven; no external GLTF/GLB vehicle assets are included.
8. **Vehicle dynamics:** `Car.update(input, dt, weatherGrip, particles)` uses scalar speed plus a velocity vector and heading. It computes throttle/braking, drag, steering angle, drift angle, nitro, heading, position, visual pitch/roll, wheel spin, gear/RPM and power-up timing. Weather grip scales acceleration. This is a custom arcade kinematic/force-inspired controller, not a four-wheel suspension/tyre contact solver or a Rapier rigid-body vehicle.
9. **Time-step details:** `RaceSession.start()` uses requestAnimationFrame and calculates normalized `dt = min(2.5, rawMs / 16.667)`, then passes it to systems. `Car.update` multiplies some values by dt, but the position update has an additional `dt * 0.016` factor and wheel rotation uses a fixed per-update increment. Other modules use inconsistent time units/scales (for example power-up timer `dt * 16` and weather/particles with per-update increments). This is **delta-scaled but not a fixed-step accumulator**; refresh-rate independence is not established, and timing consistency should be tested before reuse.
10. **Custom physics/collisions:** `physics.js` provides car-car circle/sphere separation, a spline corridor clamp based on lateral offset, a ground-height floor check and emergency teleport back to the curve if too far off-track. It damages vehicles and generates sparks/audio on impacts. The track's visual barrier meshes are not used as individual rigid collision objects; the physics response confines a car relative to the spline. It is not a general rigid-body physics engine.
11. **Lap/race progression:** `RaceSession` manages countdown/racing/paused/finished states, lap timing, checkpoint sets, position ranking, collection, rewards and result presentation. The player and AI each hold progress and checkpoint state. The lap-completion logic checks a progress wrap and a checkpoint-coverage threshold (70% of checkpoints).
12. **AI behaviour:** `AIController` follows the circuit Catmull-Rom line using look-ahead points, adjusts speed around curve angles, applies difficulty tuning/error and includes behaviours described in source for overtaking/avoidance/nitro. Its planning domain is the current closed spline race line, not a road graph with branching route decisions, traffic lights or city navigation.
13. **Garage and progression:** `garage.js` renders car selection, performance upgrade and customization panels. `config.js` defines 20 cars across classes and six upgrade definitions. `save.js` stores local player progression including currency/XP/level, car unlock/ownership, selected car, upgrades, per-car customization, settings, best laps, stats and leaderboard entries. Persistence is LocalStorage, not IndexedDB or a server-backed account.
14. **Economy and rewards:** race results award coins/XP based on collected coins, lap count and final position, update career stats and best laps, and append leaderboard records stored locally. The repository does not provide a server-side verified/global leaderboard; README lists global leaderboard integration as a future enhancement.
15. **Power-ups:** configuration defines eight types (nitro boost, coin magnet, repair, shield, double coins, slow motion, turbo and instant repair). Track spawns collectible power-up objects; car effects are implemented in the car/session systems. The existence of each config entry does not independently demonstrate all eight effects are balanced or bug-free.
16. **Weather/environment:** `weather.js` manages sky colour, fog, ambient/directional/hemisphere lighting, tone-mapping exposure, night stars and rain/snow particles. `getGripMultiplier()` feeds weather-dependent grip into player movement. The environment tracks themselves remain simplified single-loop scenes with stylized primitive scenery.
17. **Audio:** `audio.js` creates Web Audio nodes for a multi-oscillator engine sound tied to RPM, filtered noise for tyre screech/collisions, event tones, and a procedurally synthesized 32-second beat/bass/pad music buffer. It does not require a bundled audio catalogue. AudioContext startup is tied to browser interaction/resume handling.
18. **Particles/effects:** `particles.js` creates smoke, nitro fire, sparks and skidmark meshes, and updates their motion/lifetime. Some effects allocate individual geometry/material/mesh objects per particle; skidmark cleanup disposes the geometry/material when capped, while expired skidmark update removes meshes. This is a visual-effects reference, but object allocation and lifecycle should be profiled before use at scale.
19. **Input:** `input.js` handles keyboard state, touch press state and Gamepad API polling, exposing throttle/steering helpers and action states. index.html binds mobile buttons using touch events. Browser compatibility, simultaneous-touch edge cases and device-specific behaviour were not executed during this study.
20. **HUD:** `ui.js` renders speedometer, RPM arc and minimap on 2D canvases, updates gear/nitro/health/lap/time/coins/power-up state, race order and FPS. The minimap is derived from sampled spline points and shows player/AI positions.
21. **Rendering and performance:** Three.js r128 WebGLRenderer is created for the menu and race. Renderer pixel ratio is capped at 2; antialiasing is conditional on devicePixelRatio; shadows may be toggled from settings; PCFSoftShadowMap and ACES tone mapping are configured. No measured FPS or mobile device performance evidence was produced by this inspection. Barrier segments, scenery primitives, individual particles and duplicated menu/race renderers should be considered in a draw-call/resource audit.
22. **Cleanup/lifecycle:** RaceSession and Car expose disposal paths; particle/weather objects also have cleanup routines. Menu background has its own renderer and animation lifecycle. Repeated race/menu transitions and GPU resource counts were not tested, so cleanup correctness is unverified.
23. **Mode caveat:** menu offers Quick Race, Career, Time Trial and Endless Highway. `RaceSession` receives a mode string, but the README's future-enhancements list and code require closer runtime verification to establish each mode's distinct mechanics. Do not assume all menu mode labels represent separately complete game modes solely from the labels.
24. **Source review caveats:** source inspection found a precedence issue in the menu's auto-track-selection condition (`!save.level >= selectedTrack.unlockLevel`), and input/time paths worth targeted validation. Record these as inspection flags, not confirmed runtime failures; no browser run was performed to demonstrate their impact.

### HYDERA relevance

| Velocity Rush reference | Useful study | HYDERA relevance |
|---|---|---|
| `js/config.js` | Central configuration for tunables, tracks, cars, upgrades and power-ups | M00 Architecture, M23 Garage, M24 Upgrades, M25 Events |
| `js/track.js` | Catmull-Rom circuit sampling, ribbon mesh, normals, checkpoint placement and route progress | M10 Road Graph (math only), M11 Road Generator, M25 Racing Events |
| `js/car.js` | Procedural car scene graph and arcade steering/drift/nitro feedback | M05 Vehicle Physics, M08 Driving Mechanics; visuals only as prototype reference |
| `js/physics.js` | Spline corridor queries and simple car-car collision response | M03 Physics Integration as comparison only; HYDERA keeps Rapier |
| `js/ai.js` | Look-ahead curve following, corner speed planning and opponent behaviour | M15 Traffic Navigation AI (racing-AI ideas only), M25 |
| `js/input.js` | Unified keyboard/touch/gamepad state | M04 Input Framework, M07 HUD & Mobile Controls |
| `js/garage.js`, `js/save.js` | Data-driven garage, progression, upgrades and local-save design | M23, M24, M26, M28 |
| `js/weather.js`, `js/particles.js` | Weather grip modifiers and effect lifecycle | M16 Environment & Audio, M29 Performance |
| `js/audio.js` | Procedural engine, tyre/collision SFX and synthesized background music | M16 Environment & Audio |
| `js/ui.js` | Canvas speedometer/RPM/minimap and race-position HUD | M07 HUD & Mobile Controls |

### Important limitations — do not mistake this for HYDERA's foundation

- It is a **closed-circuit racing game**, not an open-world city racer.
- The nine environments are hand-authored visual themes around closed Catmull-Rom loops; they are not nine geographically distinct open worlds or GIS-derived maps.
- It has no OSM/Overpass importer, EPSG:32644 processing, sector grid, terrain pipeline or city road graph.
- Its AI follows a racing spline; this is not street traffic routing or police pursuit AI.
- Its custom car movement and corridor confinement are not the planned Rapier 3D physics integration.
- LocalStorage progression does not replace HYDERA's IndexedDB save/recovery/versioning design.
- No online multiplayer, network backend or server-authoritative leaderboards were identified; these are future README items.
- No asset directory or external vehicle model pack was present in the complete tree. Most visual content is generated from Three.js primitives.
- No build system, package manifest or automated test suite was present in the complete tree.

### Licensing and reuse precautions

- README states the repository is MIT licensed and links to `LICENSE`, but a root LICENSE file is absent (fetch returned 404). Treat MIT as **README-declared, not independently confirmed from a licence file**. Confirm with the owner before copying or adapting code.
- Three.js r128 is loaded from cdnjs; its licence and CDN availability are separate from the repository's own declared licence.
- Google Fonts Orbitron and Rajdhani are loaded remotely from Google Fonts; their licences/availability are separate.
- No asset provenance register was found. Verify any externally sourced media, if added later, independently.
- If permission/licensing is confirmed, preserve applicable copyright/licence terms and document source paths and modifications. Do not copy protected vehicle branding/trademarks.

### Verification limits

- **Inspected:** yes — complete recursive tree; README, HTML, CSS and all JavaScript modules were fetched and reviewed.
- **Build checked:** no — no package.json/build system present; no local build performed.
- **Tests checked:** no — no tests directory or test runner present in the complete tree.
- **Runtime checked:** no — GitHub Pages demo not launched in a browser here.
- **License checked:** README MIT claim inspected; no root LICENSE file available for confirmation.
- **Adopted in HYDERA:** no. Research reference only; no code/assets copied.

### Follow-up study before adopting ideas

1. Run the published game on desktop and real Android browsers; measure FPS, draw calls, memory, heat and control behaviour.
2. Audit frame-time consistency across all update paths; verify car motion, particle decay, wheel spin, weather and power-up timers at multiple refresh rates.
3. Inspect spline lookup/projection complexity and the AI target-selection logic before designing analogous HYDERA helpers.
4. Validate all menu modes, progression, upgrade effects and save/reset/migration behaviour in runtime.
5. Keep circuit spline utilities separate from HYDERA's branching road graph. Retain the documented Rapier vehicle physics and IndexedDB persistence.



## 6. wayneeffect/Gemini-3D-Car-Racing-Game

**Status: Inspected**

- Repository: https://github.com/wayneeffect/Gemini-3D-Car-Racing-Game
- Branch: main; inspected tree commit: ef71ac502e4d51fa2be6b383f1cdc490f0bc5661
- Research date: 2026-12-31.
- Complete tree: 3 files — LICENSE, README.md, index.html. No separate JS/CSS modules, assets, package manifest, build scripts or tests.
- Full README, root MIT LICENSE and full 10,480-byte index.html inspected.

### Verified implementation

1. The application is a single HTML file with inline CSS and JavaScript. It loads Three.js r128 from cdnjs. There is no bundler, TypeScript or module graph.
2. Scene setup uses a Three.js Scene, 60-degree PerspectiveCamera (near 0.1, far 1000), antialiased WebGLRenderer, shadow mapping, ambient and directional lighting.
3. Ground is a 2000 × 2000 PlaneGeometry, rotated horizontal, green and shadow-receiving.
4. One closed Catmull-Rom curve is authored from nine THREE.Vector3 control points. The visual circuit is a TubeGeometry sampled at 200 segments, radius 12 and 12 radial segments, flattened vertically with scale.y=0.05 and placed at y=0.05. This is a tube approximation, not a road ribbon built from centreline offsets/normals and not a collision road.
5. Scenery attempts 100 tree meshes using shared ConeGeometry and MeshStandardMaterial. Each uses random polar angle and radius 50–250; trees within 30 units of origin are skipped. Math.random means the layout is not deterministic.
6. The vehicle is a THREE.Group of primitive meshes: red 2.5×1×5 chassis, 2×0.8×2.5 cabin and four cylinder wheels of radius 0.5 and width 0.6. Wheel geometry/material are shared. Front wheels receive fixed visual steering rotations.
7. The car starts at (0,0,20), heading angle zero. There are no AI opponents, traffic, checkpoints, lap/race progression, garage, upgrades, damage, police, minimap or saving.
8. Input uses global keydown/keyup listeners and four booleans; WASD and arrow keys drive. No touch, pointer, Gamepad API, input-focus filtering or explicit browser-default prevention is present.
9. Driving uses scalar speed and heading. Constants: max forward 60, reverse limit 30, acceleration 0.5/update, braking 0.8/update, passive friction 0.15/update, steering increment 0.04 radians/update. Steering only occurs above absolute speed 0.1 and reverses direction in reverse motion. Translation uses sin/cos(heading) × speed × delta.
10. THREE.Clock.getDelta() is read, but acceleration, braking, friction and heading increments are not delta-scaled. Translation and wheel spin are. There is no fixed-step accumulator or delta clamp, so handling depends on update frequency.
11. Wheels spin using speed × delta divided by radius 0.5. Front wheel visual steering is fixed at ±0.4 radians based on input, not calculated from a tyre/steering model. No wheel contact, suspension, tyre slip or physical wheel solver exists.
12. Chase camera targets 12 units behind the heading and 5 units above the car; it looks 4 units ahead and 1 unit above. Camera positions interpolate with a fixed 0.1 factor per rendered frame, so smoothing is frame-rate dependent.
13. HUD contains only rounded absolute scalar speed, labelled km/h. No conversion from world units to km/h is defined, so the unit is nominal, not calibrated.
14. Resize updates camera aspect/projection and renderer size. No device-pixel-ratio cap, adaptive quality, context-loss handling or explicit renderer disposal is present.
15. Three.js meshes share tree geometry/material, but each tree is an individual Mesh. Shadows are enabled with a 1024² directional shadow map. No FPS, draw-call, memory or Android performance measurements were made.
16. Root LICENSE was read and contains MIT License, copyright 2026 Elden Wayne Whalen III. Preserve its copyright and permission notice for covered code. Three.js is a separate third-party dependency.

### HYDERA relevance

| Source | Study value | HYDERA modules |
|---|---|---|
| Minimal Three.js bootstrap | Scene/camera/light/renderer arrangement | M01/M02 prototype reference |
| Catmull-Rom control points | Closed circuit authoring | M25 only; not branching M10 urban topology |
| Flattened TubeGeometry | Fast visual loop prototype | M11 comparison only; replace with road ribbon/junction/collision pipeline |
| Primitive car group | Simple procedural visual assembly | M05/M08 visual prototyping only |
| Scalar driving | Baseline arcade feel | M08 only; not Rapier physics |
| Chase-camera interpolation | Basic heading-relative follow camera | M06; improve with delta-aware smoothing and obstruction handling |
| Shared tree geometry/material | Basic resource reuse | M12/M29; evaluate instancing/chunking |

### Limitations and source flags

- Tiny single-loop prototype, not a complete racer or open-world game.
- No GIS, road graph, intersections, lanes, world streaming or terrain source pipeline.
- Flattened tube is not production road/collision geometry.
- Movement and camera smoothing are frame-rate dependent.
- Speed display is not physically calibrated.
- Keyboard only; no tests, build tooling, asset pipeline or measured performance.

These are source-inspection findings, not claims of runtime-observed failures.

### Verification

- Inspected: complete tree, README, LICENSE and full HTML source.
- Build checked: no; no build system/package manifest.
- Tests checked: no; no test suite.
- Runtime checked: no; hosted demo not launched.
- License checked: root MIT License read.
- Adopted: no code/assets copied.

### Follow-up before adoption

1. Run on desktop and Android browsers; inspect steering, camera and rendering stability.
2. If using the circuit idea, build sampled centreline road ribbons, normals, shoulders, boundaries and collision geometry rather than a flattened tube.
3. Convert controls and camera smoothing to fixed-step or consistently delta-aware updates.
4. Calibrate speed against a documented world scale.
5. Keep circuit splines separate from Rainford's branching OSM-derived road graph.


## 7. iniGlowee/threejs-game-optimization

**Status: Inspected**

- Repository: https://github.com/iniGlowee/threejs-game-optimization
- Branch: main; inspected tree commit: 23bdbe77eb232a5380cc13a7242372b3d0f6bee2
- Commit date: 2026-09-17; research date: 2026-12-31.
- Complete tree: 7 files — .gitattributes, .gitignore, LICENSE, README.md, and three snippets. No game assets are included.
- Full README (319 lines), LICENSE and all three snippets were inspected.
- Purpose: practical optimization white paper from the AE1 ("Angel's Egg") browser Three.js engine, not a playable game or complete engine.

### Reported measurements (source-scene-specific)

The README reports these before/after values for its content-heavy dev-room scene:
- p99 frame time: 21.5 ms → 13.7 ms.
- Texture VRAM: approximately 800 MB → 120 MB overall, with a separate texture-focused figure of approximately 550 MB → 20 MB.
- One-scene build size: 667 MB → 362 MB.
- Boot JS heap: approximately 1.5 GB → 0.87 GB.
- A town scene with about 140 building/prop materials reports distinct shader programs 11 → 6 after removing unnecessary KHR_materials_specular.
- The diet cache example reports a warm rebuild around 7.6 seconds after a cold encode taking minutes.

These are claims measured by the repository author on their own scenes, not HYDERA benchmarks or guarantees.

### Six techniques and implementation details

1. **Measure before optimizing — renderer.info.** Track render calls, triangles, live textures, geometries and compiled program count. Pair with rolling frame-time sampling using performance.now() and p50/p99 windows. The README gives rough targets (low hundreds draw calls, single/low-double digit programs, texture memory below a few hundred MB) as heuristics, not hard platform limits.
2. **Cap pixel ratio.** Set renderer pixel ratio to min(devicePixelRatio, 1.5) to reduce fragment workload on high-density screens. HYDERA should make the cap adaptive/quality-configurable and profile on actual target Android devices rather than treating 1.5 as universal.
3. **Reduce shader programs/material cost.** Remove glTF KHR_materials_specular only from materials that do not need specular strength/color or other physical-only features, allowing GLTFLoader to use MeshStandardMaterial rather than MeshPhysicalMaterial. Keep the extension when visually required. Validate renderer.info.programs before/after.
4. **Freeze static object matrices.** After final placement, update each static child matrix once and set matrixAutoUpdate=false. Do not freeze roots whose transforms are moved, or trees containing bones/skinned meshes/animated transforms. Re-enable matrix updates for moving children (e.g. doors). This can reduce CPU transform bookkeeping but does not reduce draw calls or vertex count.
5. **Accelerate raycasts with BVH and candidate pruning.** Use three-mesh-bvh to build a bounds tree on repeatedly raycast static geometry and install acceleratedRaycast. Separately maintain a cached flat list of visible non-skinned meshes; invalidate it with a dirty flag after add/remove/show/hide/geometry changes. Excluding SkinnedMesh avoids expensive CPU skinning during raycast in the cited Three.js versions. BVH building has memory/build cost; apply only to queried geometry and measure.
6. **Near-plane Bayer dither fade.** Inject a screen-space 4×4 Bayer threshold test into lit materials via onBeforeCompile, using vViewPosition and fragment discard to fade nearby occluders without alpha blending, transparency sorting or disabling depth writes. Source helper explicitly guards supported lit material types because MeshBasicMaterial lacks vViewPosition; fadingTwin clones and caches a material variant in a WeakMap. This is a camera-occlusion effect, not a general scene optimization; shader chunk/version changes require compatibility testing.

### Snippets inspected

- snippets/near-fade.js: exports FADE_GONE=1.2, FADE_FULL=3.2, injectNearFade(shader), and fadingTwin(material). Inserts shader code after clipping_planes_fragment; guards MeshStandard/Physical/Phong/Toon/Lambert. The material clone is cached per base material.
- snippets/static-perf.js: imports Three.js and three-mesh-bvh; installBVH() patches BufferGeometry/ Mesh prototypes; freezeStatic(root,{bvh=true}) aborts on any Bone or SkinnedMesh, freezes child matrices and attempts BVH construction; StaticRaycaster caches visible non-skinned Mesh candidates, invalidated explicitly with markDirty(), and performs non-recursive raycasts.
- snippets/strip-specular.mjs: dependency-free Node script edits glTF JSON or GLB JSON chunk to remove KHR_materials_specular from material extensions and extensionsUsed/Required, preserving the remaining GLB chunk bytes. Supports input and optional output paths.

### Source-level caveats to validate before adoption

- static-perf's StaticRaycaster filters each candidate by its own visible flag but does not explicitly reject descendants of invisible parents; raycast candidate invalidation is manual, so missed markDirty() calls can leave stale candidates.
- freezeStatic skips an entire root if any Bone or SkinnedMesh occurs anywhere below it; this is conservative and can leave unrelated static children unfrozen.
- installBVH patches global Three.js prototypes; this must be coordinated with the project's Three.js version and any other raycast implementations. Dispose bounds trees when geometries are disposed/replaced.
- near-fade depends on specific shader chunks and vViewPosition, so onBeforeCompile behaviour and program-cache identity need testing against HYDERA's selected Three.js release.
- strip-specular deliberately changes material semantics; only apply to vetted exports. Its GLB writer assumes the JSON chunk is first and preserves subsequent chunk bytes; test unusual/multi-chunk GLB inputs before using it as a batch pipeline.
- KTX2 compression requires matching KTX2Loader/transcoder assets and a build pipeline. Alpha-cutout textures need special treatment (the README advises keeping hard cutouts as PNG/downscaled and bleeding opaque colour into transparent texels before mipmapping).
- The README says work was developed against Three.js r0.18x; examples should be checked against HYDERA's pinned release.

### HYDERA relevance

| Technique/source | HYDERA module |
|---|---|
| renderer.info + p50/p99 sampler | M02, M29, M30 |
| pixel-ratio cap and adaptive quality | M02, M29, M30 |
| glTF material audit / selective physical-to-standard simplification | M12, M29 |
| freeze static transforms for non-animated building/prop subtrees | M12, M13, M29 |
| BVH raycast + cached candidates | M03, M06, M11, M12, M29 |
| near-camera dither fade | M06, M12 |
| KTX2/Basis + content-hash build cache | M01, M12, M29, M30 |
| strip-specular tool | M01 tooling / asset pipeline; only after material audit |

### License and verification

- Root LICENSE was read: MIT, copyright 2026 threejs-game-optimization contributors. Retain copyright/permission notice for reuse.
- No game assets are present.
- Inspected: complete tree, README, LICENSE, all three snippets and latest commit metadata.
- Build checked: no — repository has no package manifest or app build.
- Tests checked: no test suite was present.
- Runtime checked: no playable runtime was present.
- Adopted in HYDERA: no code/tools copied; techniques documented for evaluation only.

### Recommended HYDERA adoption order

1. Establish renderer.info counters and p50/p95/p99 frame-time baseline before other optimizations.
2. Set a sensible default pixel-ratio cap and expose quality levels; benchmark on target phones.
3. Audit static scene graphs and safely freeze only truly static transforms.
4. Add raycast candidate ownership/caching and BVHs only to geometry with repeated ray queries.
5. Add texture compression and content-hash caching when real glTF assets enter the pipeline.
6. Consider material simplification and near-camera dither only after visual comparison and shader compatibility tests.

Do not treat the paper's numbers as HYDERA acceptance thresholds. HYDERA must establish its own device-specific budgets and compare each optimization against a reproducible baseline.

## 8. Future repository entries

Add new references below using the same structure. Keep one distinct entry per repository; do not merge findings from similarly named repositories.

| Repository | Main subject | Status | Entry |
|---|---|---|---|
| `marginsystems/racing-game-starter` | Browser drift racer; vehicle simulation and rendering | Inspected | This document, Section 1 |
| `ArnayG/redline` | Dependency-free multi-mode browser racer; vehicle dynamics, track math, AI, rendering, career and WebRTC | Inspected | This document, Section 2 |
| `Avinashukla960/3d-Car-game` | Single-file Three.js driving prototype; procedural obstacles and NPC state machines | Inspected | This document, Section 3 |
| `Ebinezer-cloud/TorqueVerse-3D` | Multi-mode Three.js racer; instanced cartoon city, traffic/pedestrians and Playwright checks | Inspected | This document, Section 4 |
| `prashant371/velocity-rush` | Modular Three.js circuit racer; custom arcade vehicle, Catmull-Rom tracks, racing AI, garage, weather and audio | Inspected | This document, Section 5 |
| `wayneeffect/Gemini-3D-Car-Racing-Game` | Single-file Three.js racer; TubeGeometry circuit, primitive car, scalar arcade motion and chase camera | Inspected | This document, Section 6 |
| `iniGlowee/threejs-game-optimization` | Browser Three.js optimization white paper; renderer metrics, pixel ratio, shaders, static transforms, BVH raycasts, dither fade and KTX2 pipeline | Inspected | This document, Section 7 |
