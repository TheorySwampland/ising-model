"""Metadata-only CMS source-preparation seal; never run received helpers."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

prep_dir = Path(__file__).resolve().parent
agent_dir = prep_dir.parent
freeze_path = prep_dir / "preparation-freeze.json"
checks_path = prep_dir / "prior-freezes-verified.json"
if freeze_path.exists() or checks_path.exists():
    raise RuntimeError("Preparation already sealed or verification exists; refuse replacement.")

def ident(path):
    raw = path.read_bytes()
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    }

def check(path, expected):
    got = ident(path)
    for key, value in got.items():
        if key in expected:
            assert expected[key] == value, (str(path), key, expected[key], value)
    return got

specs = [
    ("original_source_preparation", agent_dir / "preparation-freeze.json",
     "9a500ec0c3605f82747002ab804fbe3b9da241c80d605922bfed131dd14412fc",
     agent_dir, "files", 32),
    ("MSB_author_candidate", agent_dir / "candidate/candidate-freeze.json",
     "ba0d522c7389bee910c657de8f697c1a00e92eb82f25f4cf03bf91f620858238",
     agent_dir, "files", 8),
    ("SSG_nonauthor_preparation", agent_dir / "ssg-review-preparation/preparation-freeze.json",
     "32e648002bc31e9b394ca5d24044cd7f9bce3bb5c9d6cfef5eef5d4c6ece4bb6",
     agent_dir / "ssg-review-preparation", "files", 27),
    ("SSG_complete_nonauthor_review", agent_dir / "ssg-review/review-freeze.json",
     "e9e36b1006aa6a6c017a3aeda3151522b8505587386b7cb0169e34ad831cd76d",
     agent_dir / "ssg-review", "bound_files", 45),
    ("SSG_author_candidate", Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/candidate-freeze.json"),
     "4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa",
     Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route"), "bound_files", 14),
]
frozen_records = []
for label, path, sha, base, key, expected_count in specs:
    assert ident(path)["sha256"] == sha, str(path)
    obj = json.loads(path.read_text())
    assert len(obj[key]) == expected_count
    for record in obj[key]:
        check(base / record["path"], record)
    frozen_records.append({
        "label": label, "path": str(path), **ident(path),
        "unchanged_bound_files": expected_count
    })

reuse = json.loads((prep_dir / "source-reuse.json").read_text())
assert reuse["fixed_ref"] == "10ca00b79a25321da9d5e850f9a72963e11e7dde"
assert len(reuse["records"]) == 16
assert sum(record["LF"] for record in reuse["records"]) == 3176
for record in reuse["records"] + reuse["control_sources"]:
    check(Path(record["existing_local_path"]), record)
for path in prep_dir.iterdir():
    if path.is_file():
        assert ident(path)["CR"] == 0, str(path)

now = datetime.now(timezone.utc).isoformat()
checks = {
    "kind": "Exact prior-frozen-package and reused-source verification; metadata only",
    "checked_at_utc": now,
    "reviewer": "/root/source_response_route",
    "reused_complete_source_objects": 16,
    "reused_complete_source_LF": 3176,
    "control_objects": 3,
    "new_source_GETs": 0,
    "newly_introduced_full_source_bodies": 0,
    "old_source_bytes_unchanged": True,
    "packages": frozen_records,
    "CMS_candidate_content_received": False,
    "CMS_candidate_path_received": False,
    "CMS_topic_known": True,
    "mathematical_programs": 0,
    "received_helpers_executed": 0,
    "python_invocation": "uv run --no-project freeze_preparation.py"
}
checks_path.write_text(json.dumps(checks, indent=2) + "\n")
files = [
    {"path": path.name, **ident(path)}
    for path in sorted(prep_dir.iterdir())
    if path.is_file() and path != freeze_path
]
assert len(files) == 5, len(files)
frozen = {
    "kind": "CMS-v1 independent nonauthor old-source preparation before candidate delivery",
    "reviewer": "/root/source_response_route",
    "disclosed_CMS_authors": ["/root", "/root/selected_spin_route"],
    "frozen_at_utc": now,
    "repository": "TheorySwampland/ising-model",
    "old_source_commit": "10ca00b79a25321da9d5e850f9a72963e11e7dde",
    "known_topic": "current-component square / ordinary-completion bubble",
    "zero_topic_blindness_claimed": False,
    "prior_current_roles": ["MSB-v1 author", "SSG-v1 complete nonauthor reviewer"],
    "CMS_candidate_body_or_formula_contact": False,
    "CMS_candidate_path_contact": False,
    "CMS_mathematical_contribution": False,
    "CMS_review_verdict": "NONE; CANDIDATE NOT YET RECEIVED",
    "reused_full_old_source_bodies": 16,
    "reused_full_old_source_LF": 3176,
    "new_GETs": 0,
    "mathematical_programs": 0,
    "received_helpers_executed": 0,
    "old_freezes_unchanged": [record["unchanged_bound_files"] for record in frozen_records],
    "original_problem_status": "OPEN",
    "files": files
}
freeze_path.write_text(json.dumps(frozen, indent=2) + "\n")
for record in files:
    check(prep_dir / record["path"], record)
print(json.dumps({
    "preparation_freeze": ident(freeze_path),
    "preparation": ident(prep_dir / "preparation.md"),
    "contact_history": ident(prep_dir / "contact-history.md"),
    "bound_files": len(files),
    "reused_full_sources": 16,
    "reused_LF": 3176,
    "unchanged_prior_counts": frozen["old_freezes_unchanged"],
    "CMS_candidate_contact": False,
    "CMS_verdict": frozen["CMS_review_verdict"]
}, indent=2))
