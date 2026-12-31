"""Reviewer-owned metadata seal. No mathematics and no received-helper execution."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

review_dir = Path(__file__).resolve().parent
agent_dir = review_dir.parent
author_dir = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route")
received_dir = review_dir / "received"
freeze_path = review_dir / "review-freeze.json"
integrity_path = review_dir / "final-integrity.json"
if freeze_path.exists() or integrity_path.exists():
    raise RuntimeError("Refuse to replace an existing final review seal or integrity record.")

def ident(path):
    raw = path.read_bytes()
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    }

def check(path, expected):
    actual = ident(path)
    for key, value in actual.items():
        if key in expected:
            assert expected[key] == value, (str(path), key, expected[key], value)
    return actual

def fixed_manifest(path, sha):
    assert ident(path)["sha256"] == sha, str(path)
    return json.loads(path.read_text())

candidate_path = author_dir / "candidate-freeze.json"
candidate = fixed_manifest(candidate_path, "4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa")
assert len(candidate["bound_files"]) == 14
for record in candidate["bound_files"]:
    check(author_dir / record["path"], record)

author_prep_path = author_dir / "preparation-freeze.json"
author_prep = fixed_manifest(author_prep_path, "4369377fa6293ba972b034b3dae326ffaf5252701d244d558bbb4827ac52c988")
assert len(author_prep["sources"]) == 22
for record in author_prep["sources"]:
    check(author_dir / "sources" / record["path"], record)

intake = json.loads((review_dir / "intake-identities.json").read_text())
assert len(intake["records"]) == 37
for record in intake["records"]:
    check(received_dir / record["path"], record)
    check(author_dir / record["path"], record)
    assert (received_dir / record["path"]).read_bytes() == (author_dir / record["path"]).read_bytes()

old_specs = [
    ("reviewer_SSG_preparation", agent_dir / "ssg-review-preparation/preparation-freeze.json",
     "32e648002bc31e9b394ca5d24044cd7f9bce3bb5c9d6cfef5eef5d4c6ece4bb6",
     agent_dir / "ssg-review-preparation", 27),
    ("reviewer_original_preparation", agent_dir / "preparation-freeze.json",
     "9a500ec0c3605f82747002ab804fbe3b9da241c80d605922bfed131dd14412fc",
     agent_dir, 32),
    ("reviewer_MSB_author_candidate", agent_dir / "candidate/candidate-freeze.json",
     "ba0d522c7389bee910c657de8f697c1a00e92eb82f25f4cf03bf91f620858238",
     agent_dir, 8),
]
old_results = []
for label, path, sha, base, count in old_specs:
    package = fixed_manifest(path, sha)
    assert len(package["files"]) == count
    for record in package["files"]:
        check(base / record["path"], record)
    old_results.append({
        "kind": label, "path": str(path), **ident(path),
        "unchanged_bound_files": count
    })

crosscheck = json.loads((review_dir / "source-object-crosscheck.json").read_text())
assert crosscheck["count"] == 24 and crosscheck["all_match"]
assert len(crosscheck["records"]) == 24
for record in crosscheck["records"]:
    assert record["independent_fixed_tree_leaf_match"]
    check(received_dir / record["received_path"], record)

coverage = json.loads((review_dir / "coverage.json").read_text())
assert coverage["bound_package_count"] == 14
assert coverage["bound_package_LF"] == 2134
assert coverage["reused_prior_full_body_LF"] == 569
assert coverage["full_main_read_ranges"] == [[1, 155], [156, 300], [301, 421]]
assert len(coverage["formal_request_groups"]) == 10
assert all(record["complete"] for record in coverage["formal_request_groups"])
assert coverage["all_numbered_formulas"] == ["SSG" + str(n) for n in range(1, 34)]
assert coverage["verdict"] == "PASS within stated scope"
assert coverage["mandatory_corrections"] == 0 and coverage["blockers"] == 0
for record in coverage["bound_package_objects"]:
    check(received_dir / record["path"], record)

review_path = review_dir / "complete-independent-review.md"
review_text = review_path.read_text()
assert "PASS within the manuscript's stated scope" in review_text
assert "zero mandatory corrections and zero unresolved review blockers" in review_text
for number in range(1, 11):
    assert "Review question " + str(number) + ":" in review_text
for path in review_dir.rglob("*"):
    if path.is_file() and path.suffix in {".md", ".json", ".py"}:
        assert ident(path)["CR"] == 0, str(path)

now = datetime.now(timezone.utc).isoformat()
integrity = {
    "kind": "Final metadata checks after completed analytic SSG review; not a proof program",
    "reviewer": "/root/source_response_route",
    "checked_at_utc": now,
    "candidate_freeze": {"path": str(candidate_path), **ident(candidate_path)},
    "main": {"path": candidate["main"]["path"], **ident(author_dir / candidate["main"]["path"])},
    "candidate_bound_files_unchanged": 14,
    "author_old_source_objects_unchanged": 22,
    "received_objects_exact_and_unchanged": 37,
    "fixed_source_tree_leaf_matches": 24,
    "prior_frozen_packages_unchanged": old_results,
    "review_report": {"path": review_path.name, **ident(review_path)},
    "coverage": {"path": "coverage.json", **ident(review_dir / "coverage.json")},
    "execution": {
        "python_invocation": "uv run --no-project freeze_review.py",
        "self_written_metadata_only": True,
        "mathematical_programs": 0,
        "received_helpers_executed": 0,
        "remote_mutations": 0,
        "external_messages": 0
    }
}
integrity_path.write_text(json.dumps(integrity, indent=2) + "\n")

bound_files = []
for path in sorted(review_dir.rglob("*")):
    if path.is_file() and path != freeze_path:
        bound_files.append({"path": str(path.relative_to(review_dir)), **ident(path)})
assert len(bound_files) == 45, len(bound_files)
frozen = {
    "kind": "Complete independent nonauthor SSG-v1 review freeze",
    "reviewer": "/root/source_response_route",
    "manuscript_author": "/root/selected_spin_route",
    "frozen_at_utc": now,
    "repository": "TheorySwampland/ising-model",
    "old_source_commit": "10ca00b79a25321da9d5e850f9a72963e11e7dde",
    "reviewer_preparation": old_results[0],
    "reviewed_candidate_freeze": ident(candidate_path),
    "reviewed_main": {"path": candidate["main"]["path"], **ident(author_dir / candidate["main"]["path"])},
    "main_review": {"path": review_path.name, **ident(review_path)},
    "verdict": "PASS within stated scope",
    "mandatory_corrections": 0,
    "review_blockers": 0,
    "complete_main_LF_read": 421,
    "complete_formula_tags_checked": 33,
    "complete_review_request_groups": 10,
    "all_unnumbered_proofs_and_limits_checked": True,
    "candidate_author_bytes_unchanged": True,
    "reviewer_preparation_before_candidate_contact": True,
    "mathematical_programs": 0,
    "received_helpers_executed": 0,
    "original_problem_status": "OPEN",
    "bound_files": bound_files
}
freeze_path.write_text(json.dumps(frozen, indent=2) + "\n")
for record in bound_files:
    check(review_dir / record["path"], record)
print(json.dumps({
    "review_freeze": ident(freeze_path),
    "main_review": ident(review_path),
    "coverage": ident(review_dir / "coverage.json"),
    "execution_and_contact": ident(review_dir / "execution-and-contact.md"),
    "bound_files": len(bound_files),
    "verdict": frozen["verdict"],
    "mandatory_corrections": 0,
    "review_blockers": 0,
    "unchanged_counts": [14, 22, 37, 27, 32, 8]
}, indent=2))
