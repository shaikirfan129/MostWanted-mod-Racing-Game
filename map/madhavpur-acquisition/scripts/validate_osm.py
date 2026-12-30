#!/usr/bin/env python3
"""Validate downloaded OSM JSON structure and thematic geometry coverage."""
from pathlib import Path
import collections, json

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw" / "osm"
REPORT = {"status": "passed", "files": [], "warnings": [], "errors": []}
files = sorted(RAW.glob("*.json"))
if not files:
    REPORT["status"] = "blocked"
    REPORT["warnings"].append("No OSM extracts found. Run the acquisition workflow first.")

for path in files:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        REPORT["errors"].append(f"{path.name}: invalid JSON: {exc}")
        continue
    elements = payload.get("elements")
    if not isinstance(elements, list):
        REPORT["errors"].append(f"{path.name}: missing elements array")
        continue
    ids = collections.Counter((e.get("type"), e.get("id")) for e in elements)
    duplicates = sum(n - 1 for n in ids.values() if n > 1)
    type_counts = collections.Counter(e.get("type") for e in elements)
    missing_geometry = sum(1 for e in elements if e.get("type") in ("way", "relation") and not (e.get("geometry") or e.get("members")))
    invalid_nodes = sum(1 for e in elements if e.get("type") == "node" and not all(isinstance(e.get(k), (int, float)) for k in ("lat", "lon")))
    tagged = collections.Counter(k for e in elements for k in (e.get("tags") or {}))
    item = {"file": path.name, "element_count": len(elements), "element_types": dict(type_counts),
      "duplicate_type_id_count": duplicates, "ways_or_relations_without_geometry_or_members": missing_geometry,
      "nodes_without_numeric_coordinates": invalid_nodes, "top_tags": tagged.most_common(30),
      "osm3s_timestamp": (payload.get("osm3s") or {}).get("timestamp_osm_base")}
    REPORT["files"].append(item)
    if duplicates: REPORT["warnings"].append(f"{path.name}: {duplicates} duplicate type/id entries")
    if missing_geometry: REPORT["warnings"].append(f"{path.name}: {missing_geometry} ways/relations lack geometry or members")
    if invalid_nodes: REPORT["errors"].append(f"{path.name}: {invalid_nodes} nodes lack numeric coordinates")
    if not elements: REPORT["warnings"].append(f"{path.name}: extract is empty")

if REPORT["errors"]: REPORT["status"] = "failed"
elif REPORT["warnings"] and REPORT["status"] != "blocked": REPORT["status"] = "passed_with_warnings"
(ROOT / "quality_report.json").write_text(json.dumps(REPORT, indent=2) + "\n", encoding="utf-8")
print(json.dumps(REPORT, indent=2))
if REPORT["errors"]: raise SystemExit(1)
