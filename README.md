# HYDERA — Rainford City Racing Game

Browser-first open-world racing game inspired by classic street-racing games.

## Project identity
- Project codename: HYDERA
- Fictional city: Rainford City
- Starting district: Madhavpur (inspired by the Madhapur–Kondapur area)
- Target: Android and desktop browsers
- Stack: TypeScript, Vite, Three.js and Rapier 3D

## Repository layout
- `src/`: modular game source code
- `public/assets/`: runtime assets
- `map/`: user-uploaded source maps and generated geographic data
- `docs/`: architecture, module specifications and decisions
- `tools/`: offline import, validation and asset-preparation tools
- `tests/`: automated tests

## Map upload instructions
Upload original map files into `map/source/`. Keep source files unchanged. Put cleaned/intermediate data in `map/processed/` and game-ready sector exports in `map/exports/`. Add a short note describing the source, date, coverage and license in `map/README.md`.

Do not commit secrets, private API keys, or large generated build folders. Check the applicable data license before redistribution.

## Development status
Repository structure initialized. Game implementation has not started yet.
