"""Root-authored native finite packet reception, with no received code execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
DIR = BASE / "oct12-whole-matrix-complete-review"
OUT = BASE / "oct12-whole-matrix-root-intake/complete-review-direct-reception.json"
FREEZE = DIR / "review-freeze.json"
PIN = "11bfe716f2be03ba87b018c32d06b0bd5f56daad31412acd4eec2d3d107cc239"
FIELDS = ("bytes", "lf", "cr", "final_lf", "sha256", "git_blob")

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(zip(FIELDS, (len(b), b.count(b"\n"), b.count(b"\r"), b.endswith(b"\n"),
        hashlib.sha256(b).hexdigest(),
        hashlib.sha1(b"blob " + str(len(b)).encode("ascii") + b"\0" + b).hexdigest())))

freeze_id = identity(FREEZE)
assert freeze_id["sha256"] == PIN
doc = json.loads(FREEZE.read_bytes())
assert doc["reviewer"] == "/root/p70_source_recovery"
assert doc["independent_whole_WMJ_votes"] == 1
checks = [{"kind": "actual review freeze pin", "path": str(FREEZE),
           "expected_sha256": PIN, "actual": freeze_id, "differences": {}}]

def compare(kind, path, row):
    p = path.resolve()
    assert p.is_relative_to(BASE) and p.is_file() and not p.is_symlink()
    assert all(k in row for k in FIELDS)
    expected = {k: row[k] for k in FIELDS}
    actual = identity(p)
    delta = {k: {"expected": expected[k], "actual": actual[k]}
             for k in FIELDS if expected[k] != actual[k]}
    checks.append({"kind": kind, "path": str(p), "expected": expected,
                   "actual": actual, "differences": delta})
    assert not delta

resident = {"review-freeze.json"}
for row in doc["members"]:
    compare("review member", DIR / row["path"], row)
    resident.add(row["path"])
support = json.loads((DIR / "support-bindings.json").read_bytes())
intake = json.loads((DIR / "intake-identities.json").read_bytes())
assert len(support["external_bindings"]) == support["external_binding_count"] == 43
for row in support["external_bindings"]:
    compare("review support external", BASE / row["path"], row)
assert len(intake["source_register"]) == intake["bound_source_rows"] == 18
for row in intake["source_register"]:
    compare("review intake source", BASE / row["path"], row)
assert len(intake["snapshot_register"]) == intake["distinct_snapshot_count"] == 31
for row in intake["snapshot_register"]:
    compare("review snapshot original", BASE / row["original"], row)
    compare("review snapshot retained", BASE / row["snapshot"], row)
actual_files = {str(p.relative_to(DIR)) for p in DIR.rglob("*") if p.is_file()}
assert not any(p.is_symlink() for p in DIR.rglob("*"))
assert resident == actual_files
assert len(doc["members"]) == doc["member_count_excluding_freeze"] == 41
assert len(actual_files) == doc["resident_files_including_freeze"] == 42
checks.append({"kind": "exact whole review file set", "actual": sorted(actual_files),
               "differences": {}})
result = {"actor": "/root", "unit": "Ising 3.3.3",
          "created_utc": datetime.now(timezone.utc).isoformat(),
          "role": "Root reception, zero independent votes",
          "source_reviewer": doc["reviewer"], "source_whole_votes": 1,
          "source_verdict": doc["verdict"], "checks_count": len(checks),
          "difference_count": 0, "checks": checks,
          "binding_scope": "41 native review members, 43 support external rows, 18 intake source rows, 31 original/snapshot pairs; no recursive ancestor audit.",
          "received_helpers_executed_imported_sourced_adapted": 0,
          "mathematical_programs": 0, "original_problem": "OPEN"}
assert not OUT.exists()
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUT), "identity": identity(OUT),
                  "checks": len(checks), "differences": 0}))
