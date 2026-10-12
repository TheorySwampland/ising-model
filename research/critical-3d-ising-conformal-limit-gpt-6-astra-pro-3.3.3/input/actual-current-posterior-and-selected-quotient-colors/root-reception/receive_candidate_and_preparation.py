from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path("/workspace/scratch/028fc82c1e64")
OUT = ROOT / "oct12-actual-posterior-root-intake"
rows = []
sets = []

def identity(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def check(path, expected, label):
    actual = identity(path)
    aliases = {"LF": "lf", "CR": "cr", "final_LF": "final_lf"}
    normalized = {k: expected[k] if k in expected else expected[aliases[k]]
                  for k in actual if k in expected or k in aliases and aliases[k] in expected}
    if set(normalized) != set(actual):
        raise ValueError("incomplete six-field identity: " + label)
    differences = {k: [normalized[k], actual[k]] for k in actual if normalized[k] != actual[k]}
    rows.append({"label": label, "path": str(path), "expected": normalized,
                 "actual": actual, "differences": differences})
    if differences:
        raise ValueError("identity mismatch: " + label)

candidate_dir = ROOT / "oct12-post-wmj-original-response-floor"
candidate_path = candidate_dir / "candidate-freeze.json"
check(candidate_path, {"bytes": 19190, "LF": 498, "CR": 0, "final_LF": True,
      "sha256": "5e7126ae43a33fd69f821c2e804b7a0827823e92087ef9848c881e48b9d2e076",
      "git_blob": "e2d80461e692cbe14bae645829aee6be62832469"}, "APQ supplied freeze")
candidate = json.loads(candidate_path.read_text(encoding="utf-8"))
for record in candidate["members"] + candidate["external_bindings"]:
    check(Path(record["path"]), record, "APQ " + record.get("id", Path(record["path"]).name))
expected = sorted([str(Path(x["path"]).relative_to(candidate_dir)) for x in candidate["members"]] + ["candidate-freeze.json"])
actual = sorted(str(p.relative_to(candidate_dir)) for p in candidate_dir.rglob("*") if p.is_file())
sets.append({"packet": str(candidate_dir), "expected": expected, "actual": actual, "equal": expected == actual})
old_dir = ROOT / "oct12-posterior-old-source-preparation"
old_path = old_dir / "preparation-freeze.json"
check(old_path, {"bytes": 9986, "LF": 355, "CR": 0, "final_LF": True,
      "sha256": "430e8d92a58c3c9e9f0fd251afa2006a68d858907468ff5e4e132e37f75041a2",
      "git_blob": "330c9ab2a1e415b2569f36550309c0519c153dc3"}, "Old preparation supplied freeze")
old = json.loads(old_path.read_text(encoding="utf-8"))
for record in old["files"]:
    check(old_dir / record["path"], record, "Old preparation " + record["path"])
expected = sorted([x["path"] for x in old["files"]] + ["preparation-freeze.json"])
actual = sorted(str(p.relative_to(old_dir)) for p in old_dir.rglob("*") if p.is_file())
sets.append({"packet": str(old_dir), "expected": expected, "actual": actual, "equal": expected == actual})
if not all(x["equal"] for x in sets):
    raise ValueError("frozen packet file set differs")
receipt = {"actor": "/root", "created_utc": datetime.now(timezone.utc).isoformat(),
           "metadata_only": True, "mathematical_programs": 0, "received_helpers_executed": 0,
           "new_review_votes": 0, "checks": rows, "file_sets": sets,
           "identity_checks": len(rows), "file_set_checks": len(sets), "differences": 0}
dest = OUT / "direct-candidate-and-old-preparation-reception.json"
if dest.exists():
    raise FileExistsError(dest)
dest.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"receipt": str(dest), "identity": identity(dest),
                  "identity_checks": len(rows), "file_set_checks": len(sets),
                  "differences": 0, "created_utc": receipt["created_utc"]}, ensure_ascii=False))
