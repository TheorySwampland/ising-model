"""Root's own finite identity receiver; no proof computation and no received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
DIRECTORY = BASE / "oct12-conditional-color-complete-review"
FREEZE = DIRECTORY / "review-freeze.json"
OUT = BASE / "oct12-conditional-color-root-intake/complete-review-direct-reception.json"
EXPECTED = "749e21b2fdbf30d8678a35e0d3594d1daadc35a461c6329c57fc23e57520f27f"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def ident(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return dict(zip(FIELDS, (len(data), data.count(b"\n"), data.count(b"\r"),
        data.endswith(b"\n"), hashlib.sha256(data).hexdigest(),
        hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest())))

freeze_identity = ident(FREEZE)
if freeze_identity["sha256"] != EXPECTED:
    raise ValueError("Review freeze pin mismatch")
doc = json.loads(FREEZE.read_bytes().decode("utf-8"))
checks = [{"kind": "freeze external pin", "path": str(FREEZE),
           "expected_sha256": EXPECTED, "actual": freeze_identity, "differences": {}}]
resident = set()
for entry in doc["bound_objects"]:
    path = Path(entry["path"]).resolve()
    if not path.is_relative_to(BASE) or not path.is_file():
        raise ValueError("Invalid local binding")
    if set(entry["identity"]) != set(FIELDS):
        raise ValueError("Unexpected declared identity shape")
    actual = ident(path)
    delta = {k: {"expected": entry["identity"][k], "actual": actual[k]}
             for k in FIELDS if actual[k] != entry["identity"][k]}
    expected_residency = "resident" if path.is_relative_to(DIRECTORY) else "external"
    if entry["residency"] != expected_residency:
        delta["residency"] = expected_residency
    if expected_residency == "resident":
        resident.add(str(path.relative_to(DIRECTORY)))
    checks.append({"kind": "direct bound object", "path": str(path),
                   "expected": entry["identity"], "actual": actual, "differences": delta})
resident.add("review-freeze.json")
actual_files = {str(p.relative_to(DIRECTORY)) for p in DIRECTORY.rglob("*") if p.is_file()}
declared_files = set(doc["resident_files"])
files_ok = actual_files == resident == declared_files and len(actual_files) == doc["resident_files_including_freeze"]
checks.append({"kind": "exact whole review file set", "actual": sorted(actual_files),
               "bound_plus_freeze": sorted(resident), "declared": sorted(declared_files),
               "differences": {} if files_ok else {"file_set": True}})
if len(doc["bound_objects"]) != doc["bound_object_count"]:
    raise ValueError("Binding count mismatch")
failures = [x for x in checks if x["differences"]]
if failures:
    raise ValueError(json.dumps(failures, ensure_ascii=False))
result = {"actor": "/root", "unit": "Ising 3.3.3", "created_utc": datetime.now(timezone.utc).isoformat(),
          "role": "Root direct reception, zero independent votes",
          "source_actor": doc["actor"], "source_verdict": doc["verdict"],
          "source_whole_review_votes": doc["whole_review_votes"],
          "checks_count": len(checks), "difference_count": 0, "checks": checks,
          "received_helpers_executed_imported_sourced_adapted": 0, "mathematical_programs": 0}
if OUT.exists():
    raise FileExistsError(str(OUT))
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUT), "identity": ident(OUT), "checks": len(checks), "differences": 0}))
