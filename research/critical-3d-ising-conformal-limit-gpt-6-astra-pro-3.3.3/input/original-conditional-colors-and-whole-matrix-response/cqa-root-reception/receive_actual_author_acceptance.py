"""Root's own finite reception of actual CQA author acceptance; no received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
DIR = BASE / "oct12-conditional-color-author-acceptance"
FREEZE = DIR / "acceptance-freeze.json"
OUT = BASE / "oct12-conditional-color-root-intake/actual-author-acceptance-direct-reception.json"
PIN = "8d1102f0d393252d096e47468f7e59badf7414be90372f477987254d0eb7f66b"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(zip(FIELDS, (len(b), b.count(b"\n"), b.count(b"\r"), b.endswith(b"\n"),
        hashlib.sha256(b).hexdigest(),
        hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest())))

got = identity(FREEZE)
assert got["sha256"] == PIN
doc = json.loads(FREEZE.read_bytes())
assert doc["actor"] == "/root/p70_source_recovery"
assert doc["new_independent_votes_by_this_author"] == 0
checks = [{"kind": "actual acceptance freeze pin", "path": str(FREEZE),
           "expected_sha256": PIN, "actual": got, "differences": {}}]

def compare(kind, path, expected):
    p = path.resolve()
    assert p.is_relative_to(BASE) and p.is_file() and not p.is_symlink()
    assert set(expected) == set(FIELDS)
    actual = identity(p)
    delta = {k: {"expected": expected[k], "actual": actual[k]}
             for k in FIELDS if actual[k] != expected[k]}
    checks.append({"kind": kind, "path": str(p), "expected": expected,
                   "actual": actual, "differences": delta})
    assert not delta

members = {"acceptance-freeze.json"}
for row in doc["members"]:
    compare("actual acceptance member", DIR / row["path"], row["identity"])
    members.add(row["path"])
intake = json.loads((DIR / "intake-identities.json").read_bytes())
assert len(intake["original_bindings"]) == 61 and len(intake["snapshot_register"]) == 11
for row in intake["original_bindings"]:
    compare("acceptance original binding", BASE / row["path"], row["identity"])
for row in intake["snapshot_register"]:
    compare("acceptance snapshot original", BASE / row["original"], row["identity"])
    compare("acceptance exact snapshot", BASE / row["snapshot"], row["identity"])

def file_set(folder, expected, count, label):
    entries = list(folder.rglob("*"))
    assert not any(p.is_symlink() for p in entries)
    actual = {str(p.relative_to(folder)) for p in entries if p.is_file()}
    assert actual == set(expected) and len(actual) == count
    checks.append({"kind": label, "actual": sorted(actual), "differences": {}})

assert len(doc["members"]) == doc["member_count_excluding_freeze"] == 17
assert doc["resident_files_including_freeze"] == 18
file_set(DIR, members, 18, "exact actual acceptance file set")
file_set(BASE / "oct12-conditional-color-complete-review", intake["review_file_set"], 11, "unchanged reviewed packet file set")
file_set(BASE / "oct12-original-surplus-variance-route", intake["candidate_file_set"], 35, "unchanged author packet file set")
result = {"actor": "/root", "unit": "Ising 3.3.3",
          "created_utc": datetime.now(timezone.utc).isoformat(),
          "role": "Actual-author-acceptance reception; zero independent votes",
          "actual_author": doc["actor"], "acceptance_body": str(DIR / doc["author_response"]),
          "checks_count": len(checks), "difference_count": 0, "checks": checks,
          "scope": "17 native members, 61 original bindings, 11 original/snapshot pairs and three actual file sets.",
          "received_helpers_executed_imported_sourced_adapted": 0,
          "mathematical_programs": 0, "original_problem": "OPEN"}
assert not OUT.exists()
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUT), "identity": identity(OUT),
                  "checks": len(checks), "differences": 0}))
