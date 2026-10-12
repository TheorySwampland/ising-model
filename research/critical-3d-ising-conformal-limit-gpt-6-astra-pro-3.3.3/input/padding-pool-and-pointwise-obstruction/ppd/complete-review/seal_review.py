"""Own final identity/manifest metadata. Never imports or executes received files."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/ppd-review")
PREP = HERE.parent / "ppd-review-preparation"
BASE = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-four-component-pool")


def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def check(path, expected):
    actual = identity(path)
    assert all(actual[key] == expected[key] for key in actual), str(path)
    return actual


freeze_path = HERE / "review-freeze.json"
assert not freeze_path.exists()
receipt = json.loads((HERE/"intake-receipt.json").read_text())
coverage = json.loads((HERE/"source-object-coverage.json").read_text())
formulas = json.loads((HERE/"formula-and-request-coverage.json").read_text())
assert len(coverage["all_received_objects"]) == 49
assert len(formulas["formulas"]) == 27
assert len(formulas["complete_request_groups"]) == 10
assert formulas["verdict"] == "PASS within stated scope"
assert formulas["mandatory_revisions"] == []
assert len(formulas["findings"]) == 1
for row in receipt["bound_objects"] + [receipt["manifest"]] + receipt["old_retained_evidence"]:
    check(HERE/row["local_path"], row)
for row in coverage["all_received_objects"] + coverage["retained_prior_evidence"]:
    check(HERE/row["path"], row)
check(BASE/"ppd-freeze.json", receipt["manifest"])
author_freeze = json.loads((BASE/"ppd-freeze.json").read_text())
assert len(author_freeze["bound_objects"]) == 48
for row in author_freeze["bound_objects"]:
    check(Path(row["path"]), row)
prep_path = PREP/"preparation-freeze.json"
assert identity(prep_path)["sha256"] == "68f1609cf1d1964e1a7b4e7977ba817bd6481db60bf7e4aa22c6bfd03a363bd0"
prep_freeze = json.loads(prep_path.read_text())
assert len(prep_freeze["bound_files"]) == 159
for row in prep_freeze["bound_files"]:
    check(PREP/row["path"], row)

files = []
for path in sorted(HERE.rglob("*")):
    if not path.is_file():
        continue
    assert not path.is_symlink()
    data = path.read_bytes()
    data.decode("utf-8")
    if path.parent == HERE and path.suffix == ".md":
        assert not [v for v in data if v < 32 and v not in (9,10,13)], path
    files.append({"path": str(path.relative_to(HERE)), **identity(path)})
for row in files:
    check(HERE/row["path"], row)

out = {
    "review": "PPD-v1 complete independent nonauthor review",
    "reviewer": "/root/source_response_route",
    "candidate_author": "/root/selected_spin_route",
    "frozen_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "verdict": formulas["verdict"], "mandatory_corrections": 0, "blocking_issues": 0,
    "candidate_repairs": 0, "nonblocking_findings": formulas["findings"],
    "independent_PPD_votes": 1, "new_ancestor_votes": 0,
    "main_report": {"path": "complete-independent-review.md", **identity(HERE/"complete-independent-review.md")},
    "candidate_main": {"path": "received/genuine-padding-pool-mass-and-response-certificate-decay.md", **identity(HERE/"received/genuine-padding-pool-mass-and-response-certificate-decay.md")},
    "candidate_manifest": {"path": "received/ppd-freeze.json", **identity(HERE/"received/ppd-freeze.json")},
    "received_author_bound": 48, "received_manifest": 1,
    "all_received_objects_checked": 49, "old_evidence_objects_checked": 12,
    "original_author_bound_rechecked_before_seal": 48,
    "original_own_preparation_bound_rechecked_before_seal": 159,
    "identity_differences_before_seal": 0,
    "actual_final_readback": {"path": "final-readback.md", **identity(HERE/"final-readback.md")},
    "current_reading_categories": coverage["current_reading_category_counts"],
    "source_count": 40, "new_postprep_full_semantic_sources": 4,
    "new_postprep_full_semantic_LF": 941,
    "own_uv_invocations_through_this_seal": 4,
    "own_programs": [
        "receive_candidate.py", "posthandoff_metadata.py", "build_coverage.py", "seal_review.py"
    ],
    "program_scope": "Own text/UTF-8/line/hash/copy/coverage/freeze metadata only; no mathematics and no received-code execution.",
    "received_helpers_executed_or_imported": False, "mathematical_programs": False,
    "new_remote_GETs": 0, "new_primary_lookups": 0, "remote_writes": 0,
    "resolved_navigation_errors": 1, "unresolved_errors": [],
    "root_mass_gate_LPO_IRM_J_contact": False,
    "old_objects_unchanged": True, "root_only_publisher": True,
    "original_problem": "OPEN",
    "bound_count": len(files), "bound_files": files,
}
with freeze_path.open("x") as handle:
    handle.write(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
closed = json.loads(freeze_path.read_text())
assert len(closed["bound_files"]) == len(files)
for row in closed["bound_files"]:
    check(HERE/row["path"], row)
print(json.dumps({
    "frozen_utc": out["frozen_utc"], "postfreeze_rehash_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "bound_count": len(files), "postfreeze_differences": 0, "review_freeze": identity(freeze_path),
    "main_report": identity(HERE/"complete-independent-review.md"),
    "source_scope": identity(HERE/"source-reading-and-scope.md"),
    "execution": identity(HERE/"contact-and-execution.md"),
    "formula_coverage": identity(HERE/"formula-and-request-coverage.json"),
    "object_coverage": identity(HERE/"source-object-coverage.json"),
    "final_readback": identity(HERE/"final-readback.md"),
    "verdict": out["verdict"], "mandatory": 0, "nonblocking": 1,
    "original_author_bound_unchanged": 48, "original_prep_bound_unchanged": 159,
    "own_uv_invocations": 4, "received_helpers": 0, "mathematical_programs": 0,
}, ensure_ascii=False))
