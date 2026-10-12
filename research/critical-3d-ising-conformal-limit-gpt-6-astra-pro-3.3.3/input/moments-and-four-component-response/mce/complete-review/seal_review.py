"""Self-authored immutable MCE review sealing; metadata only, no received imports."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "review-freeze.json"
assert not OUTPUT.exists(), "Review freeze already exists; do not overwrite"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def identity(path):
    data = path.read_bytes()
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def verify(path, expected):
    actual = identity(path)
    assert all(actual[key] == expected[key] for key in KEYS if key in expected), str(path)
    return actual


receipt = json.loads((HERE / "intake-receipt.json").read_text())
manifest = receipt["candidate_manifest"]
verify(Path(manifest["original_path"]), manifest)
verify(HERE / manifest["local_path"], manifest)
for row in receipt["candidate_bound_files"]:
    verify(Path(row["original_path"]), row)
    verify(HERE / row["local_path"], row)
prep_row = receipt["old_preparation"]
prep_path = Path(prep_row["path"])
verify(prep_path, prep_row)
prep = json.loads(prep_path.read_text())
for row in prep["bound_files"]:
    verify(prep_path.parent / row["path"], row)
reconciliation = json.loads((HERE / "source-identity-reconciliation.json").read_text())
for row in reconciliation["candidate_sources"]:
    verify(Path(row["original_source_path"]), row)
    verify(HERE / row["received_path"], row)
for packet in reconciliation["external_post_preparation_note_packets"]:
    for row in packet["bound_objects"]:
        verify(Path(row["original_path"]), row)
        verify(HERE / row["local_path"], row)
reuse = json.loads((HERE / "old-source-reuse.json").read_text())
for row in reuse["objects"]:
    verify(Path(row["original_path"]), row)
    verify(HERE / row["local_path"], row)

coverage = json.loads((HERE / "formula-and-request-coverage.json").read_text())
assert coverage["formula_count"] == 27 and coverage["request_group_count"] == 10
assert coverage["actual_main_LF"] == 307 and coverage["all_main_lines_covered"]
assert [row["formula"] for row in coverage["formulas"]] == [f"MCE{n}" for n in range(1, 28)]
assert all(row["all_unnumbered_and_numbered_text_covered"] for row in coverage["whole_manuscript_partition"])
report = HERE / "complete-independent-review.md"
assert "PASS within the exact stated scope" in report.read_text()
assert (HERE / "final-readback.md").exists()
assert identity(report)["LF"] == 231

paths = sorted(path for path in HERE.rglob("*") if path.is_file() and path != OUTPUT)
assert not any(path.suffix in {".pyc", ".pdf", ".png", ".jpg"} for path in paths)
bound = [{"path": str(path.relative_to(HERE)), **identity(path)} for path in paths]
result = {
    "kind": "Complete exact-object MCE-v1 independent nonauthor review freeze",
    "reviewer": "/root/source_response_route",
    "current_MCE_sole_new_proof_author": "/root",
    "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "final_verdict": "PASS within the exact stated scope",
    "mandatory_corrections": 0, "unresolved_review_blockers": 0,
    "candidate_repairs": 0, "candidate_modifications": 0,
    "current_MCE_independent_full_reviews_in_this_packet": 1,
    "additional_ancestor_review_votes": 0,
    "analytic_judgment_not_generated_by_metadata": True,
    "main_under_review": receipt["candidate_bound_files"][2],
    "author_freeze": manifest,
    "complete_review": {"path": report.name, **identity(report)},
    "full_main_LF_reviewed": 307, "all_formula_tags_reviewed": 27,
    "all_request_groups_reviewed": 10, "all_unnumbered_text_reviewed": True,
    "own_old_preparation": {**prep_row, "independently_rechecked_now": True},
    "candidate_bound_rechecked_now": 30,
    "candidate_source_original_paths_rechecked_now": 21,
    "old_preparation_bound_rechecked_now": 147,
    "additional_note_bindings_rechecked_now": 4,
    "old_support_objects_rechecked_now": 14,
    "all_preseal_differences": [],
    "final_coverage_counts": {"current_author_objects_full": 9,
                              "own_prior_full_source_objects_reused": 17,
                              "post_preparation_new_source_objects_full": 4,
                              "candidate_freeze_full": 1,
                              "additional_post_preparation_metadata_full": 2},
    "reading_and_contact_scope": "source-reading-and-scope.md",
    "execution_record": "execution-and-contact.md",
    "actual_complete_readback": "final-readback.md",
    "self_written_metadata_execution": {
        "receive_candidate.py": 1, "check_source_identities.py": 1,
        "copy_old_support.py": 1, "build_coverage.py": 2,
        "check_final_integrity.py": 1,
        "seal_review.py": "this actual invocation; immediate post-write binding recheck follows",
        "all_Python_via_uv_run_no_project": True,
        "run_failures_before_seal": 0},
    "received_helpers_executed_or_imported": 0,
    "mathematical_programs": 0, "new_primary_GETs": 0, "primary_fulltext_assets": 0,
    "FCC_main_or_subsequent_pool_main_adopted": False,
    "old_objects_changed": False, "repository_or_other_unit_edits": 0,
    "remote_writes": 0, "publisher": "root only",
    "original_problem": "OPEN",
    "nested_manifest_scope": "Historical external manifests preserve their original packet paths and stage fields. The present bound_files list alone describes this new review packet.",
    "bound_count": len(bound), "bound_files": bound,
}
with OUTPUT.open("x", encoding="utf-8", newline="\n") as stream:
    json.dump(result, stream, indent=2, ensure_ascii=False)
    stream.write("\n")
reloaded = json.loads(OUTPUT.read_text())
for row in reloaded["bound_files"]:
    verify(HERE / row["path"], row)
assert len(reloaded["bound_files"]) == len(bound)
print(json.dumps({"freeze": {"path": str(OUTPUT), **identity(OUTPUT)},
                  "complete_review": {"path": str(report), **identity(report)},
                  "bound_count": len(bound), "post_seal_mismatches": 0,
                  "original_candidate_mismatches": 0, "old_preparation_mismatches": 0,
                  "verdict": result["final_verdict"], "mandatory": 0, "blockers": 0,
                  "candidate_repairs": 0, "mathematical_program": False}, ensure_ascii=False))
