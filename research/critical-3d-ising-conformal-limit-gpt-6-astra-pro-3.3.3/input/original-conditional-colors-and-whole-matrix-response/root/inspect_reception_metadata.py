"""Root-authored bounded JSON display of reception headers and every check outcome."""
from pathlib import Path
import argparse
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
parser = argparse.ArgumentParser()
parser.add_argument("paths", nargs="+")
args = parser.parse_args()
for name in args.paths:
    path = (BASE / name).resolve()
    assert path.is_relative_to(BASE) and path.is_file()
    doc = json.loads(path.read_bytes())
    checks = doc["checks"]
    assert isinstance(checks, list)
    brief = []
    for index, row in enumerate(checks):
        brief.append({"index": index,
                      "label": row.get("label", row.get("kind", row.get("check"))),
                      "path": row.get("path"),
                      "differences": row.get("differences"),
                      "other_outcome": {k: row[k] for k in ("passed", "ok", "match") if k in row}})
    header = {k: value for k, value in doc.items() if k != "checks"}
    print(json.dumps({"file": name, "headers": header, "all_check_outcomes": brief,
                      "reading_scope": "All displayed headers and check outcomes; repeated expected/actual identity bodies are not displayed."},
                     ensure_ascii=False))
