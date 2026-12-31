#!/usr/bin/env python3
"""Basic OSM JSON integrity checks. Full topology QA is a separate pipeline stage."""
from pathlib import Path
import json, collections
ROOT = Path(__file__).resolve().parents[1]
files = sorted((ROOT / "raw" / "osm").glob("*.json"))
report = {"files": [], "warnings": []}
if not files:
    report["warnings"].append("No OSM files found. Run download_osm_overpass.py first.")
for path in files:
    payload = json.loads(path.read_text(encoding="utf-8"))
    elements = payload.get("elements", [])
    ids = collections.Counter((e.get("type"), e.get("id")) for e in elements)
    duplicate_count = sum(count > 1 for count in ids.values())
    missing_geometry = sum(1 for e in elements
        if e.get("type") in ("way", "relation") and not (e.get("geometry") or e.get("members")))
    tag_counts = collections.Counter(key for e in elements for key in e.get("tags", {}))
    report["files"].append({
        "file": path.name,
        "element_count": len(elements),
        "element_types": dict(collections.Counter(e.get("type") for e in elements)),
        "duplicate_type_id_count": duplicate_count,
        "ways_or_relations_without_geometry_or_members": missing_geometry,
        "top_tags": tag_counts.most_common(30)
    })
    if duplicate_count:
        report["warnings"].append(f"{path.name}: duplicate type/id pairs={duplicate_count}")
    if missing_geometry:
        report["warnings"].append(f"{path.name}: ways/relations missing geometry/members={missing_geometry}")
(ROOT / "quality_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
