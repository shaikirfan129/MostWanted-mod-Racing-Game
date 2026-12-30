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

<badge>Inspected</badge>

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

---

## 2. Future repository entries

Add new references below using the same structure. Keep one distinct entry per repository; do not merge findings from similarly named repositories.

| Repository | Main subject | Status | Entry |
|---|---|---|---|
| `marginsystems/racing-game-starter` | Browser drift racer; vehicle simulation and rendering | Inspected | This document, Section 1 |
