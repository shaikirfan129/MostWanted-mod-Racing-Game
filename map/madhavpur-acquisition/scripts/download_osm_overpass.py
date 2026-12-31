#!/usr/bin/env python3
"""Download thematic OSM snapshots from Overpass API with endpoint fallback."""
from pathlib import Path
import json, time, requests
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "raw" / "osm"
OUT.mkdir(parents=True, exist_ok=True)
ENDPOINTS = [
 "https://overpass-api.de/api/interpreter",
 "https://overpass.kumi.systems/api/interpreter",
 "https://overpass.private.coffee/api/interpreter",
]
for qfile in sorted((ROOT / "queries").glob("*.ql")):
    target = OUT / (qfile.stem + ".json")
    if target.exists():
        print("SKIP existing", target.name)
        continue
    query = qfile.read_text(encoding="utf-8")
    last_error = None
    for endpoint in ENDPOINTS:
        for attempt in range(3):
            try:
                response = requests.post(endpoint, data={"data": query}, timeout=240,
                    headers={"User-Agent": "RainfordCity-Madhavpur-GIS/1.0"})
                response.raise_for_status()
                payload = response.json()
                if "elements" not in payload:
                    raise ValueError("Overpass response contains no elements array")
                target.write_text(json.dumps(payload), encoding="utf-8")
                print(target.name, len(payload["elements"]), "elements", endpoint)
                last_error = None
                break
            except Exception as error:
                last_error = error
                print("Retry", endpoint, attempt + 1, str(error)[:200])
                time.sleep(4 * (attempt + 1))
        if last_error is None:
            break
    if last_error is not None:
        raise SystemExit(f"Failed {qfile.name}: {last_error}")
