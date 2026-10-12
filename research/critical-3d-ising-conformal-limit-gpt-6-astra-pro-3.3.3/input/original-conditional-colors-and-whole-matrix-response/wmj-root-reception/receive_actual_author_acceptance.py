"""Root-authored WMJ actual-author reception: finite text identities and sets only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
DIR = BASE / "oct12-whole-matrix-author-acceptance"
FREEZE = DIR / "author-acceptance-freeze.json"
OUT = BASE / "oct12-whole-matrix-root-intake/actual-author-acceptance-direct-reception.json"
PIN = "576f551c69ee951e98091c246259c40790c30cac9df29069dc1623e9262bd671"
FIELDS = ("bytes", "lf", "cr", "final_lf", "sha256", "git_blob")

def identity(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return dict(zip(FIELDS, (len(raw), raw.count(b"\n"), raw.count(b"\r"), raw.endswith(b"\n"),
        hashlib.sha256(raw).hexdigest(),
        hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest())))

got = identity(FREEZE)
assert got["sha256"] == PIN
doc = json.loads(FREEZE.read_bytes())
assert doc["author"] == "/root/positive_response_recovery" and doc["new_independent_votes"] == 0
checks = [{"kind": "actual acceptance freeze pin", "path": str(FREEZE),
           "expected_sha256": PIN, "actual": got, "differences": {}}]

def compare(kind, path, row):
    p = path.resolve()
    assert p.is_relative_to(BASE) and p.is_file() and not p.is_symlink()
    expected = {k: row[k] for k in FIELDS}
    actual = identity(p)
    delta = {k: {"expected": expected[k], "actual": actual[k]} for k in FIELDS if expected[k] != actual[k]}
    checks.append({"kind": kind, "path": str(p), "expected": expected,
                   "actual": actual, "differences": delta})
    assert not delta

members = {"author-acceptance-freeze.json"}
assert len(doc["members"]) == doc["member_count"] == 6
assert doc["resident_files_including_freeze"] == 7
for row in doc["members"]:
    compare("actual author acceptance member", DIR / row["path"], row)
    members.add(row["path"])
intake = json.loads((DIR / "reception-identities.json").read_bytes())
assert len(intake["bindings"]) == intake["distinct_binding_count"] == 98
for row in intake["bindings"]:
    compare("actual author reception binding", BASE / row["path"], row)

def file_set(folder, expected, label, relative_to):
    entries = list(folder.rglob("*"))
    assert not any(p.is_symlink() for p in entries)
    actual = {str(p.relative_to(relative_to)) for p in entries if p.is_file()}
    assert actual == set(expected)
    checks.append({"kind": label, "actual": sorted(actual), "differences": {}})

file_set(DIR, members, "exact actual author acceptance file set", DIR)
assert len(intake["file_sets"]) == 2
for row in intake["file_sets"]:
    folder = (BASE / row["folder"]).resolve()
    assert folder.is_relative_to(BASE) and folder.is_dir()
    file_set(folder, row["files"], "unchanged original or review file set", BASE)
result = {"actor": "/root", "unit": "Ising 3.3.3",
          "created_utc": datetime.now(timezone.utc).isoformat(),
          "role": "Actual-author-acceptance reception; zero independent votes",
          "actual_author": doc["author"], "acceptance_body": str(DIR / "actual-author-response.md"),
          "checks_count": len(checks), "difference_count": 0, "checks": checks,
          "scope": "Six native members, 98 original binding rows, freeze pin and three complete protected file sets.",
          "received_helpers_executed_imported_sourced_adapted": 0,
          "mathematical_programs": 0, "original_problem": "OPEN"}
assert not OUT.exists()
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUT), "identity": identity(OUT), "checks": len(checks), "differences": 0}))
