"""Root's own final finite ARB text/source seal; no received code or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
DIR = BASE / "oct12-all-real-bounded-matrix-route"
SPEC = DIR / "finalization-specification.json"
OUT = DIR / "candidate-freeze.json"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def identity(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return dict(zip(FIELDS, (len(raw), raw.count(b"\n"), raw.count(b"\r"), raw.endswith(b"\n"),
        hashlib.sha256(raw).hexdigest(),
        hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest())))

def checked_path(value):
    path = (BASE / value).resolve()
    assert path.is_relative_to(BASE) and path.is_file() and not path.is_symlink()
    return path

assert not OUT.exists()
spec = json.loads(SPEC.read_bytes())
assert spec["WMJ_complete_review_and_actual_author_acceptance_received"] is True
initial_path = DIR / "initial-direct-source-identities.json"
assert identity(initial_path)["sha256"] == "aaa9627c9cec999e8dbd4c95c3ebacb0e11030f6cbf9084f0f57a165350f6866"
initial = json.loads(initial_path.read_bytes())
assert len(initial["objects"]) == spec["original_initial_source_count"] == 13
sources = []
for row in initial["objects"]:
    path = checked_path(row["path"])
    got = identity(path)
    assert got == row["identity"]
    sources.append({"path": str(path), "identity": got,
                    "scope": "Original initial direct object, unchanged",
                    "original_label": row["source_declaration"]["label"]})
assert len(spec["additional_direct_sources"]) == 10
for row in spec["additional_direct_sources"]:
    path = checked_path(row["path"])
    got = identity(path)
    assert got["sha256"] == row["expected_sha256"]
    sources.append({"path": str(path), "identity": got, "scope": row["label"]})
entries = list(DIR.rglob("*"))
assert not any(p.is_symlink() for p in entries)
files = sorted(p for p in entries if p.is_file())
assert {str(p.relative_to(DIR)) for p in files} == set(spec["resident_members"])
assert len(files) == 12
doc = {"unit": "Ising 3.3.3", "actor": "/root",
       "role": "Sole ARB application author; independent review pending",
       "frozen_utc": datetime.now(timezone.utc).isoformat(),
       "main": "all-real-bounded-density-whole-matrix.md",
       "source_closure": "WMJ complete review and actual original-author acceptance received; initial chronology retained",
       "independent_application_votes": 0, "ancestor_votes_added": 0,
       "members": [{"relative_path": str(p.relative_to(DIR)), "identity": identity(p)} for p in files],
       "source_bindings": sources, "source_binding_count": len(sources),
       "resident_files_including_freeze": len(files) + 1,
       "actual_metadata_checks": {"initial_receipt_pin": 1, "original_source_identities": 13,
                                  "additional_direct_source_pins": 10, "exact_resident_set": 1,
                                  "differences": 0},
       "received_helpers_executed_imported_sourced_adapted": 0,
       "mathematical_programs": 0, "original_problem": "OPEN"}
with OUT.open("x", encoding="utf-8") as stream:
    stream.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"freeze": str(OUT), "identity": identity(OUT),
                  "main_identity": identity(DIR / doc["main"]),
                  "sources": len(sources), "resident_files": len(files) + 1, "differences": 0}))
