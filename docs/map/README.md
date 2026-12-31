# Rainford City Map Generation Documentation

This directory is the maintained technical record for geographic acquisition, procedural world generation, source-repository research, validation, and export decisions.

## Start here

1. [Map Generation Guide](./MAP_GENERATION_GUIDE.md) — target architecture, data model, generation order, algorithms, streaming, validation and staged implementation.
2. [Reference Repository Research](./REFERENCE_REPOSITORY_RESEARCH.md) — findings from the studied procedural-city, terrain, road, traffic and streaming repositories, including reuse/licence cautions.
3. [Map Generation Changelog](./MAP_GENERATION_CHANGELOG.md) — dated record of decisions, source additions, validation status and future updates.
4. [Madhavpur acquisition package](../../map/madhavpur-acquisition/README.md) — AOI, data sources, extraction queries and initial OSM tooling.

## Current project target

- Game world: **Rainford City**.
- First geographic study/playable region: **Madhavpur**, inspired by the Madhapur–Kondapur area of Hyderabad.
- Target: medium-scale browser-first open-world racing map, TypeScript + Three.js + Rapier, modular and suitable for later Android packaging.
- Acquisition: 500 m buffer around the blueprint study area; 500 m sectors; both full geographic coverage and an initial playable subset.
- Data status: acquisition specification and OSM scripts are committed in the acquisition branch. Actual OSM, DEM and WorldCover source datasets have not yet been acquired and validated.

## Documentation maintenance rules

Update these documents whenever a meaningful map-generation decision, repository study, source dataset, algorithm, validation result, or export format changes.

- Add repository findings to `REFERENCE_REPOSITORY_RESEARCH.md`, with repository URL, inspected scope/commit where known, useful systems, limitations, licence and review status.
- Add architecture and algorithm decisions to `MAP_GENERATION_GUIDE.md`. Distinguish implemented code from proposed design.
- Append a dated entry to `MAP_GENERATION_CHANGELOG.md`; never silently rewrite historical validation status.
- Record data provider, retrieval date, version, extent, CRS, checksum, licence and attribution in the acquisition manifest when datasets arrive.
- Never claim a dataset was downloaded, a test passed, or a performance benchmark was run unless there is an actual recorded result.
- Keep raw geographic data, normalized GIS data, generated game-world data and fictional gameplay overlays separate.
- Preserve existing working functionality. Add new modules incrementally and validate before replacing any legacy path.

## Status vocabulary

Use **proposed**, **in progress**, **acquired**, **validated**, **implemented**, and **verified** precisely. A design document is not proof of implementation; a downloaded file is not proof of data quality.
