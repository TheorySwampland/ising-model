"""Root-written finite source text metadata only; no mathematics or received imports."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
DIR = BASE / "oct12-all-real-bounded-matrix-route"
SPEC = DIR / "source-specification.json"
OUT = DIR / "initial-direct-source-identities.json"

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode("ascii") + b"\0" + b).hexdigest()}

spec = json.loads(SPEC.read_bytes())
objects = []
pin_count = 0
for item in spec["objects"]:
    path = (BASE / item["path"]).resolve()
    assert path.is_relative_to(BASE) and path.is_file() and not path.is_symlink()
    got = identity(path)
    checked = {}
    for key in ("sha256", "git_blob"):
        expected = item["expected_" + key]
        if expected is not None:
            assert got[key] == expected, item["label"]
            checked[key] = expected
            pin_count += 1
    objects.append({"path": str(path), "identity": got, "source_declaration": item,
                    "actually_checked_pins": checked, "differences": 0})
result = {"actor": "/root", "unit": "Ising 3.3.3", "created_utc": datetime.now(timezone.utc).isoformat(),
          "specification_identity": identity(SPEC), "objects": objects, "object_count": len(objects),
          "specified_pin_checks": pin_count, "differences": 0,
          "mathematical_programs": 0, "received_programs_executed_imported_or_adapted": 0,
          "source_status": "WMJ whole review and actual acceptance pending at initial formation.",
          "reading_policy": "Only the specified actual root scopes, not another actor's source reading.",
          "original_problem": "OPEN"}
assert not OUT.exists()
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUT), "identity": identity(OUT), "objects": len(objects),
                  "specified_pin_checks": pin_count, "differences": 0}))
