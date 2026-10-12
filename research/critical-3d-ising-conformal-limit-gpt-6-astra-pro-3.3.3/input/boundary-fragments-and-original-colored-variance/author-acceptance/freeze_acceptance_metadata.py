"""Self-written metadata-only freeze for BFV author review reception."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path(__file__).resolve().parent
AUTHOR = BASE.parent
REVIEW = AUTHOR.parent / "oct11-source-response-route/bfv-review"
CANDIDATE = AUTHOR / "next-boundary-pair-mass-budget"
OUT = BASE / "acceptance-freeze.json"
assert not OUT.exists()

def identity(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"), "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(), "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

review_names = ["complete-independent-review.md", "source-reading-and-scope.md", "contact-and-execution.md", "final-readback.md", "opening-contact.md", "failure-and-recovery.json", "formula-and-request-coverage.json", "final-source-object-coverage.json", "final-verification.json", "review-freeze.json"]
author_names = ["boundary-fragments-and-the-original-colored-fk-variance-budget.md", "bfv-freeze.json", "source-reading-and-contributions.md", "complete-independent-review-request.md", "execution-record.md", "author-readback.md"]
contextual = AUTHOR / "next-original-colored-variance-comparison/candidate-freeze.json"
assert identity(REVIEW / "review-freeze.json")["sha256"] == "9adba01d39697c21c5a9aab1c3b15d7c4c5af6970e5ec7dab5ae37ba3d51a995"
assert identity(CANDIDATE / "bfv-freeze.json")["sha256"] == "3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16"
assert identity(contextual)["sha256"] == "f33d1f2eeb51eb16b17a3a7cd1c5163f435d358d745c5c885c317440b4eb51b6"
verification = json.loads((BASE / "identity-verification.json").read_text())
assert verification["all_differences"] == 0
assert verification["direct_bound_occurrences"] == 240
assert verification["retained_original_copy_pairs"] == 110
assert verification["external_scope_locations"] == 67
assert verification["original_author_review_source_triples"] == 37
assert verification["old_freeze_identity_count"] == 8

resident = sorted(path for path in BASE.rglob("*") if path.is_file())
rows = [{"path": str(path.relative_to(BASE)), "scope": "resident new author acceptance or its exact metadata/reading evidence", **identity(path)} for path in resident]
for name in review_names:
    path = REVIEW / name
    rows.append({"path": str(path), "scope": "delivered immutable complete independent BFV review; actual reception scope in companion ledger", **identity(path)})
for name in author_names:
    path = CANDIDATE / name
    rows.append({"path": str(path), "scope": "immutable original BFV author object; retained complete author reading and freshly checked packet", **identity(path)})
rows.append({"path": str(contextual), "scope": "immutable EIV freeze, chronology identity only; no BFV vote transferred to EIV", **identity(contextual)})
assert len({row["path"] for row in rows}) == len(rows)

obj = {
    "kind": "BFV-v1 proof-author acceptance of delivered complete nonauthor review",
    "author": "/root/selected_spin_route",
    "frozen_utc": datetime.now(timezone.utc).isoformat(),
    "status": "Author accepts existing PASS within stated scope; no candidate changes or repairs",
    "existing_complete_BFV_nonauthor_votes": 1,
    "new_nonauthor_votes_from_this_acceptance": 0,
    "mandatory_corrections": 0,
    "blockers": 0,
    "unresolved_author_objections": 0,
    "candidate_repairs": 0,
    "candidate_or_old_objects_modified": False,
    "original_problem": "OPEN",
    "review_freeze_sha256": identity(REVIEW / "review-freeze.json")["sha256"],
    "author_freeze_sha256": identity(CANDIDATE / "bfv-freeze.json")["sha256"],
    "preceding_EIV_freeze_sha256": identity(contextual)["sha256"],
    "fresh_direct_bindings_verified": 240,
    "fresh_original_copy_pairs": 110,
    "fresh_external_location_checks": 67,
    "fresh_source_triples": 37,
    "fresh_old_freeze_identities": 8,
    "identity_differences": 0,
    "received_helper_execution_import_source": 0,
    "mathematical_programs": 0,
    "remote_or_peer_writes": 0,
    "resident_bound_count": len(resident),
    "external_bound_count": len(rows) - len(resident),
    "bound_count": len(rows),
    "resident_files_including_this_freeze": len(resident) + 1,
    "bound_objects": rows,
}
with OUT.open("x", encoding="utf-8") as handle:
    handle.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"freeze_path": str(OUT), **identity(OUT), "frozen_utc": obj["frozen_utc"], "bound_count": len(rows), "resident_bound_count": len(resident), "external_bound_count": len(rows) - len(resident), "resident_files_including_freeze": len(resident) + 1, "acceptance": identity(BASE / "selected-author-acceptance.md"), "ledger": identity(BASE / "author-reading-and-execution.md"), "readback": identity(BASE / "author-readback.md")}, ensure_ascii=False, indent=2))
