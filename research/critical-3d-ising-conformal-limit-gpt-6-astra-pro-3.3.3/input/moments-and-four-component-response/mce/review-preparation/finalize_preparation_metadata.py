"""Final own old-source intake metadata; no received code or mathematical work."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

base = Path(__file__).resolve().parent
agent = base.parent
workspace = agent.parent

def identity(body):
    return {
        "bytes": len(body), "LF": body.count(b"\n"), "CR": body.count(b"\r"),
        "final_LF": body.endswith(b"\n"),
        "sha256": hashlib.sha256(body).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest(),
    }

def checked(path, expected):
    assert path.is_file() and not path.is_symlink(), str(path)
    body = path.read_bytes()
    actual = identity(body)
    for key in actual:
        if key in expected:
            assert actual[key] == expected[key], (str(path), key)
    return body, actual

def save(name, data):
    with (base / name).open("x") as output:
        output.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")

old_scope_path = base / "source-scope.json"
old_scope_bytes = old_scope_path.read_bytes()
old_scope = json.loads(old_scope_bytes)
author_receipt = json.loads((base / "mpc-receipt.json").read_text())
review_receipt = json.loads((base / "mpc-final-review-receipt.json").read_text())

for receipt, key, manifest_key in [
    (author_receipt, "MPC_bound_files", "MPC_manifest"),
    (review_receipt, "review_bound_files", "review_manifest"),
]:
    for row in receipt[key]:
        original, _ = checked(Path(row["original_path"]), row)
        copy, _ = checked(base / row["local_path"], row)
        assert original == copy
    manifest_row = receipt[manifest_key]
    original_path = manifest_row.get("original_path", manifest_row.get("path"))
    assert original_path is not None
    original, _ = checked(Path(original_path), manifest_row)
    local_path = manifest_row.get("local_path")
    if local_path is not None:
        copy, _ = checked(base / local_path, manifest_row)
        assert copy == original
assert len(author_receipt["MPC_bound_files"]) == 52
assert len(review_receipt["review_bound_files"]) == 67

prior = json.loads((base / "prior-packages-verified.json").read_text())
preserved = []
for row in prior["packages"]:
    path = Path(row["path"])
    body, actual = checked(path, row)
    manifest = json.loads(body)
    bound = manifest.get("bound_files", manifest.get("files", manifest.get("bound_objects")))
    assert bound is not None and len(bound) == row["bound_files"]
    origin = agent if row["label"] == "MSB_author_candidate" else path.parent
    for item in bound:
        relative = Path(item["path"])
        target = relative if relative.is_absolute() else origin / relative
        assert target.resolve().is_relative_to(workspace.resolve())
        checked(target, item)
    preserved.append({"label": row["label"], "path": str(path), **actual, "bound_files": len(bound), "mismatches": 0})
assert len(preserved) == 16

for row in old_scope["own_core_old_full_source_reuse"]:
    original, _ = checked(Path(row["existing_local_path"]), row)
    current, _ = checked(base / row["current_local_path"], row)
    assert original == current
assert len(old_scope["own_core_old_full_source_reuse"]) == 16
for row in old_scope["actual_current_fixed_leaf_matches"]:
    body, actual = checked(base / row["local_path"], row)
    leaf = row["actual_fixed_tree_leaf"]
    assert actual["git_blob"] == leaf["sha"] and actual["bytes"] == leaf["size"]
assert len(old_scope["actual_current_fixed_leaf_matches"]) == 8
for row in old_scope["FRA_canonical_and_raw_stage_checks"]:
    lines = (base / row["canonical_path"]).read_bytes().splitlines(keepends=True)
    raw = b"".join(lines[:2] + lines[4:])
    raw_actual = identity(raw)
    for key, value in row["unchanged_raw_author_or_review_identity"].items():
        assert raw_actual[key] == value

review_directory = base / "received-mpc-review"
review_freeze = json.loads((review_directory / "review-freeze.json").read_text())
current_ranges = {
    "complete-independent-review.md": [[1, 100], [101, 200], [201, 298]],
    "source-reading-and-scope.md": [[1, 100]],
    "contact-and-execution.md": [[1, 60]],
    "formula-and-request-coverage.json": [[1, 190], [191, 364]],
    "source-object-coverage.json": [[1, 227], [228, 454], [455, 681], [682, 908]],
    "final-readback-record.md": [[1, 15]],
    "review-working-notes.md": [[1, 49]],
    "intake-receipt.json": [[1, 253], [254, 506], [507, 759]],
    "fixed-get-provenance.json": [[1, 196]],
    "pre-freeze-integrity.json": [[1, 71]],
    "fixed-source-bytecheck-1.json": [[1, 46]],
    "fixed-source-bytecheck-2.json": [[1, 46]],
    "fixed-source-bytecheck-3.json": [[1, 46]],
    "fixed-source-bytecheck-4.json": [[1, 46]],
}
own_review_documents = []
for row in review_freeze["files"]:
    relative = Path(row["path"])
    if relative.parts[0] == "received-bound":
        continue
    current = relative.name in current_ranges
    assert current or relative.name == "mpc-author-freeze.json"
    own_review_documents.append({
        **row, "local_path": str(Path("received-mpc-review") / relative),
        "this_reader_full_read_now": current,
        "actual_ranges_now": current_ranges.get(relative.name, []),
        "prior_personal_full_read_reused": not current,
        "scope": (
            "Complete received review document read; its reported acts and verdict belong to its named reviewer."
            if current else
            "Exact 581-LF author freeze already fully personally read; no second complete display claimed."
        ),
    })
assert len(own_review_documents) == 15
assert sum(row["this_reader_full_read_now"] for row in own_review_documents) == 14
now = datetime.now(timezone.utc).isoformat()
reading = {
    "kind": "Personal complete reading of the actual final MPC review as an old source before any MCE candidate",
    "recorded_at_utc": now,
    "reader": "/root/source_response_route",
    "reviewer_of_received_review": "/root/main_frontier_audit",
    "MPC_author": "/root/selected_spin_route",
    "reported_verdict": "PASS within stated scope",
    "reported_mandatory_corrections": 0,
    "reported_unresolved_blockers": 0,
    "reported_candidate_repairs": 0,
    "reported_complete_MPC_votes": 1,
    "this_reader_additional_MPC_votes": 0,
    "source_adoption": "Only MPC's exact written contracts after complete personal main and final-review reading; no MCE formula or wider-density extension is presumed.",
    "received_freeze_full_read_now": {
        **review_receipt["review_manifest"],
        "ranges": [[1, 230], [231, 460], [461, 694]],
    },
    "review_documents": own_review_documents,
    "reviewers_52_author_copies": {
        "actual_copy_count": 52, "all_crossmatched_to_actual_author_and_own_earlier_copies": True,
        "own_personal_semantic_scope_record": "source-scope.json",
        "source_body_scope_counts": {"full_read_this_preparation": 26, "own_prior_full_read_reused": 16, "directly_unread_unused": 10},
        "other_reviewers_source_reading_inherited": False,
        "indirect_contact": "The final review summarizes SWQ/SCPP/RM/GRC and references ACM; this does not constitute my direct full reading or adoption of their manuscripts.",
    },
    "N1": {
        "status": "Resolved nonblocking source-location clarification; no repair supplied.",
        "lower": "SSG31 explicit lower profile comparison.",
        "upper": "MPC28 explicit old convolution maximum; GM5 and complete GM review LF29 positive-spectrum reasoning.",
        "own_additional_targeted_reread": [
            {"path": "received-mpc/candidate/sources/gaussian-root-mass-in-the-original-current-iic.md", "LF": [34, 65]},
            {"path": "received-mpc/candidate/sources/review-gaussian-root-mass-in-the-original-current-iic.md", "LF": [29, 29]},
            {"path": "received-mpc/candidate/mixed-source-pool-prediction-and-current-certificate-decay.md", "LF": [263, 284]},
        ],
        "new_proof_or_CT4_whole_read_claim": False,
    },
    "output_recovery": "One combined review-metadata display clipped 123 tokens in fixed-source-bytecheck-1.json; all46 LF reread separately. Main and requested coverage were fully untruncated.",
    "new_primary_GETs_during_final_review_intake": 0,
    "received_helpers_executed": 0,
    "mathematical_programs": 0,
    "MCE_manuscript_or_formula_contact": False,
    "CCB_or_FCC_manuscript_or_formula_contact": False,
    "new_MCE_proof_or_review_vote": False,
    "preparation_frozen_at_this_metadata_write": False,
    "earlier_pending_receipts_preserved": True,
}
save("mpc-final-review-reading.json", reading)

complete_scope = json.loads(old_scope_bytes)
complete_scope.update({
    "kind": "Completed independent old-source preparation scope after actual MPC final review, before any MCE candidate",
    "recorded_at_utc": now,
    "historical_pending_scope": {"path": "source-scope.json", **identity(old_scope_bytes)},
    "preparation_frozen": False,
    "freeze_stage": "Actual preparation-freeze.json is created only after final prose/metadata readback.",
    "MPC_final_independent_review_delivered": True,
    "MPC_final_independent_review_personally_fully_read": True,
    "MPC_status": "Complete390-LF main and complete298-LF final review with all requested coverage personally read; exact old-source adoption, zero additional votes.",
    "MPC_final_review_scope_record": "mpc-final-review-reading.json",
    "MPC_final_review_manifest_identity": review_receipt["review_manifest"],
    "MPC_final_reported_verdict": "PASS within stated scope",
    "MPC_actual_other_reviewer_votes": 1,
    "this_reader_additional_MPC_votes": 0,
    "CCB_or_FCC_manuscript_or_formula_contact": False,
    "remaining_before_preparation_freeze": "Final personal readback of this completed preparation and metadata, then actual freeze; no MCE manuscript access beforehand.",
})
save("final-source-scope.json", complete_scope)
save("final-integrity.json", {
    "kind": "Actual final old-source and immutable-package preservation before MCE source-preparation freeze",
    "checked_at_utc": now,
    "author_bound_count": 52,
    "review_bound_count": 67,
    "review_author_copy_crossmatches": 52,
    "author_manifest": author_receipt["MPC_manifest"],
    "review_manifest": review_receipt["review_manifest"],
    "core_old_personal_full_source_bodies_checked": 16,
    "core_old_personal_full_source_LF": 3176,
    "actual_fixed_tree_leaf_matches_checked": 8,
    "FRA_raw_stage_checks": 2,
    "preserved_prior_packages": preserved,
    "prior_package_count": len(preserved),
    "prior_bound_file_count": sum(row["bound_files"] for row in preserved),
    "mismatches": [],
    "no_received_helper_or_mathematical_program": True,
    "no_MCE_CCB_FCC_manuscript_contact": True,
    "preparation_freeze_not_yet_created": True,
})
print(json.dumps({
    "final_metadata_written_at_utc": now,
    "received_review_documents_current_full": 14,
    "same_author_manifest_prior_full_reused": 1,
    "author_bound": 52, "review_bound": 67,
    "prior_packages": 16,
    "prior_bound": sum(row["bound_files"] for row in preserved),
    "core_old_sources": 16, "actual_leaves": 8,
    "mismatches": 0, "MCE_contact": False,
    "preparation_prose_LF": (base / "preparation.md").read_bytes().count(b"\n"),
    "execution_LF": (base / "execution-and-contact.md").read_bytes().count(b"\n"),
}, ensure_ascii=False))
