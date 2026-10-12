"""Freeze this agent's completed source preparation; bytes and metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

base = Path(__file__).resolve().parent
agent = base.parent
freeze_path = base / "preparation-freeze.json"
assert not freeze_path.exists()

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

scope = json.loads((base / "final-source-scope.json").read_text())
reading = json.loads((base / "mpc-final-review-reading.json").read_text())
integrity = json.loads((base / "final-integrity.json").read_text())
assert scope["MPC_final_independent_review_personally_fully_read"]
assert not scope["MCE_manuscript_or_formula_contact"]
assert not scope["CCB_or_FCC_manuscript_or_formula_contact"]
assert reading["this_reader_additional_MPC_votes"] == 0
assert not reading["new_MCE_proof_or_review_vote"]
assert (base / "final-readback.md").is_file()
checked(base / "source-scope.json", scope["historical_pending_scope"])

for receipt_name, rows_key, manifest_key in [
    ("mpc-receipt.json", "MPC_bound_files", "MPC_manifest"),
    ("mpc-final-review-receipt.json", "review_bound_files", "review_manifest"),
]:
    receipt = json.loads((base / receipt_name).read_text())
    for row in receipt[rows_key]:
        original, _ = checked(Path(row["original_path"]), row)
        copy, _ = checked(base / row["local_path"], row)
        assert original == copy
    row = receipt[manifest_key]
    original, _ = checked(Path(row["original_path"]), row)
    copy, _ = checked(base / row["local_path"], row)
    assert original == copy

for row in integrity["preserved_prior_packages"]:
    path = Path(row["path"])
    body, _ = checked(path, row)
    manifest = json.loads(body)
    records = manifest.get("bound_files", manifest.get("files", manifest.get("bound_objects")))
    assert len(records) == row["bound_files"]
    origin = agent if row["label"] == "MSB_author_candidate" else path.parent
    for record in records:
        relative = Path(record["path"])
        checked(relative if relative.is_absolute() else origin / relative, record)

paths = sorted(p for p in base.rglob("*") if p.is_file())
assert all(not p.is_symlink() for p in paths)
assert all(p.suffix in {".md", ".json", ".py"} for p in paths)
rows = [{"path": str(p.relative_to(base)), **identity(p.read_bytes())} for p in paths]
frozen_at = datetime.now(timezone.utc).isoformat()
freeze = {
    "kind": "Completed independent old-source preparation for a prospective MCE nonauthor review",
    "reviewer": "/root/source_response_route",
    "frozen_at_utc": frozen_at,
    "status": "Source preparation complete and frozen before any MCE manuscript or formula",
    "MCE_candidate_contact": False,
    "CCB_or_FCC_candidate_contact": False,
    "topic_blindness_claimed": False,
    "actual_old_roles": scope["present_prior_roles"],
    "MPC_author": "/root/selected_spin_route",
    "MPC_final_reviewer": "/root/main_frontier_audit",
    "MPC_reported_verdict": "PASS within stated scope",
    "MPC_reported_independent_votes": 1,
    "additional_MPC_votes_from_this_intake": 0,
    "MCE_verdict": None,
    "MCE_proof_or_repair_contributions": 0,
    "preparation_main": {"path": "preparation.md", **identity((base / "preparation.md").read_bytes())},
    "own_execution": {"path": "execution-and-contact.md", **identity((base / "execution-and-contact.md").read_bytes())},
    "received_MPC_main_full_LF": 390,
    "received_MPC_review_full_LF": 298,
    "received_MPC_review_full_requested_coverage": {
        "source_scope": 100, "execution": 60,
        "formula_and_request": 364, "source_object": 908,
    },
    "received_author_bindings_verified_again": 52,
    "received_review_bindings_verified_again": 67,
    "old_prior_packages_verified_again": 16,
    "old_prior_bound_files_verified_again": 394,
    "core_personal_full_read_old_sources": 16,
    "actual_fixed_tree_leaf_matches": 8,
    "body_scope_not_inherited": True,
    "historical_pending_records_retained": True,
    "MPC_N1": "Resolved old-source location; no new proof or repair.",
    "directly_unread_unadopted_MPC_source_bodies": 10,
    "mathematical_programs_executed": 0,
    "received_helpers_executed": 0,
    "new_primary_assets_saved": 0,
    "repository_or_other_object_mutations": 0,
    "external_messages_or_remote_writes": 0,
    "publisher": "root only",
    "original_problem": "OPEN",
    "bound_count": len(rows),
    "bound_files": rows,
    "self_hash_policy": "This freeze excludes its own hash; actual subsequent output gives the manifest identity and verifies all bound bytes.",
}
body = (json.dumps(freeze, ensure_ascii=False, indent=2) + "\n").encode()
with freeze_path.open("xb") as output:
    output.write(body)
for row in rows:
    checked(base / row["path"], row)
assert freeze_path.read_bytes() == body
print(json.dumps({
    "frozen_at_utc": frozen_at,
    "bound_count": len(rows),
    "freeze": identity(body),
    "preparation_main": freeze["preparation_main"],
    "execution": freeze["own_execution"],
    "post_freeze_bound_mismatches": 0,
    "MCE_candidate_contact": False,
    "additional_MPC_votes": 0,
    "original_problem": "OPEN",
}, ensure_ascii=False))
