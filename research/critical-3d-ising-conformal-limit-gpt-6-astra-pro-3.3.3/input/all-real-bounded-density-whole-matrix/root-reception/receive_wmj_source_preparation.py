"""Root-authored finite identity reception; no received code or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
DIR = BASE / "oct12-all-real-matrix-wmj-source-preparation"
FREEZE = DIR / "preparation-freeze.json"
OUT = BASE / "oct12-all-real-matrix-root-intake/wmj-source-preparation-reception.json"
PIN = "48ae9f296dd7e837848caeb5030a146fa10cf39f77555c752f7baf445b6992c1"
FIELDS = ("bytes", "lf", "cr", "final_lf", "sha256", "git_blob")

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(zip(FIELDS, (len(b), b.count(b"\n"), b.count(b"\r"), b.endswith(b"\n"),
        hashlib.sha256(b).hexdigest(),
        hashlib.sha1(b"blob " + str(len(b)).encode("ascii") + b"\0" + b).hexdigest())))

got = identity(FREEZE)
assert got["sha256"] == PIN
doc = json.loads(FREEZE.read_bytes())
assert doc["actor"] == "/root/blc_adoption_recovery"
assert doc["new_application_votes"] == doc["new_WMJ_votes"] == doc["additional_ancestor_votes"] == 0
assert doc["new_mathematics"] == 0 and doc["new_application_accessed"] is False
checks = [{"kind": "freeze pin", "path": str(FREEZE), "expected_sha256": PIN,
           "actual": got, "differences": {}}]
residents = {"preparation-freeze.json"}
for row in doc["bound_objects"]:
    p = Path(row["path"]).resolve()
    assert p.is_relative_to(BASE) and p.is_file() and not p.is_symlink()
    assert set(row["identity"]) == set(FIELDS)
    actual = identity(p)
    differences = {k: {"expected": row["identity"][k], "actual": actual[k]}
                   for k in FIELDS if row["identity"][k] != actual[k]}
    residency = "resident" if p.is_relative_to(DIR) else "external_source"
    assert row["residency"] == residency
    if residency == "resident":
        residents.add(str(p.relative_to(DIR)))
    checks.append({"kind": "direct binding", "path": str(p), "expected": row["identity"],
                   "actual": actual, "differences": differences})
actual_files = {str(p.relative_to(DIR)) for p in DIR.rglob("*") if p.is_file()}
assert not any(p.is_symlink() for p in DIR.rglob("*"))
assert actual_files == residents
assert len(actual_files) == doc["resident_files_including_freeze"] == 9
assert len(doc["bound_objects"]) == doc["bound_object_count"] == 36
assert doc["direct_external_sources_rechecked"] == 28
checks.append({"kind": "exact file set", "actual": sorted(actual_files), "differences": {}})
assert all(not row["differences"] for row in checks)
result = {"actor": "/root", "unit": "Ising 3.3.3",
          "created_utc": datetime.now(timezone.utc).isoformat(),
          "role": "Receiving own future application's completed WMJ source preparation; not an independent vote",
          "source_actor": doc["actor"], "source_role": doc["role"],
          "checks_count": len(checks), "difference_count": 0, "checks": checks,
          "root_independent_votes": 0, "source_new_votes": 0,
          "received_helpers_executed_imported_sourced_adapted": 0,
          "mathematical_programs": 0, "original_problem": "OPEN"}
assert not OUT.exists()
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUT), "identity": identity(OUT),
                  "checks": len(checks), "differences": 0}))
