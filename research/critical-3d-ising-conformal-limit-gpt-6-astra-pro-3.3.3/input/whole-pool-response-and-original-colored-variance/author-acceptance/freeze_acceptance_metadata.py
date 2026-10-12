"""Self-written metadata-only exclusive freeze of WPV coauthor acceptance."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path(__file__).resolve().parent
AUTHOR = BASE.parent
REVIEW = AUTHOR.parent / "oct11-main-frontier-audit/wpv-review"
CANDIDATE = AUTHOR / "next-whole-pool-colored-variance"
OUT = BASE / "acceptance-freeze.json"
assert not OUT.exists()

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"), "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(), "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

review_names = ["review-freeze.json", "complete-independent-review.md", "source-reading-and-scope.md", "contact-and-execution.md", "final-readback.md", "opening-contact.json", "status-only-bfv-freeze-reception.json", "formula-and-request-coverage.json", "source-object-coverage.json", "external-source-bindings.json", "prefreeze-verification.json", "candidate-intake.json", "post-intake-bfv-review/source-uptake.md", "post-intake-bfv-review/reception.json"]
author_names = ["whole-pool-response-and-colored-fk-variance.md", "wpv-freeze.json", "source-reading-and-contributions.md", "complete-independent-review-request.md", "execution-record.md", "author-readback.md", "opening-contact.json"]
contextual = [(AUTHOR / "bfv-review-author-acceptance/acceptance-freeze.json", "fb9e7ed902f3cecdeb3701df2ce40eae1b9a9bb7b353c846e8b69c40e3b8c8d9"), (AUTHOR / "next-original-colored-variance-comparison/candidate-freeze.json", "f33d1f2eeb51eb16b17a3a7cd1c5163f435d358d745c5c885c317440b4eb51b6")]
assert identity(REVIEW / "review-freeze.json")["sha256"] == "8208b91d158c6b4dfcda71a30256821c061101a550699de257f1f3962c44cc3d"
assert identity(CANDIDATE / "wpv-freeze.json")["sha256"] == "73d71693d0357960fa03fa0b7e22fd2bf360300ecd9330459413fb2a8d8752d0"
for path, sha in contextual:
    assert identity(path)["sha256"] == sha
verification = json.loads((BASE / "identity-verification.json").read_text())
assert verification["direct_bound_occurrences"] == 132 and verification["all_differences"] == 0
assert verification["source_original_copy_and_explicit_binding_checks"] == 36
assert verification["retained_pairs"] == 12 and verification["old_freeze_header_identities"] == 7
failures = json.loads((BASE / "failure-and-recovery.json").read_text())
assert len(failures["failures"]) == 1 and failures["display_truncations"] == 1

resident = sorted(path for path in BASE.rglob("*") if path.is_file())
rows = [{"path": str(path.relative_to(BASE)), "scope": "New coauthor acceptance or actual metadata/reading/recovery evidence", **identity(path)} for path in resident]
for name in review_names:
    path = REVIEW / name
    rows.append({"path": str(path), "scope": "Immutable delivered complete WPV independent review; actual reading scope in companion ledger", **identity(path)})
for name in author_names:
    path = CANDIDATE / name
    rows.append({"path": str(path), "scope": "Immutable WPV author object; retained complete author reading and fresh identity checks", **identity(path)})
for path, sha in contextual:
    rows.append({"path": str(path), "scope": "Immutable separate BFV acceptance or EIV formation chronology identity; no review vote transfer", **identity(path)})
assert len({r["path"] for r in rows}) == len(rows)

obj = {
    "kind": "WPV-v1 proof-coauthor complete independent review acceptance freeze",
    "accepting_coauthor": "/root/selected_spin_route",
    "proof_coauthors": ["/root", "/root/selected_spin_route"],
    "complete_nonauthor_reviewer": "/root/main_frontier_audit",
    "frozen_utc": datetime.now(timezone.utc).isoformat(),
    "status": "Coauthor accepts existing PASS within stated scope, no objections or candidate repair",
    "existing_complete_WPV_nonauthor_votes": 1,
    "new_nonauthor_votes": 0,
    "mandatory_corrections": 0,
    "blockers": 0,
    "unresolved_author_objections": 0,
    "candidate_repairs": 0,
    "old_objects_modified": False,
    "original_problem": "OPEN",
    "fresh_direct_binding_occurrences": 132,
    "fresh_source_pairs_and_original_bindings": 36,
    "fresh_retained_pairs": 12,
    "fresh_old_freeze_identities": 7,
    "fresh_late_BFV_members_freeze_copies_relations": [9, 1, 8, 2],
    "identity_differences": 0,
    "metadata_command_failures_fully_recovered": 1,
    "metadata_display_clippings_fully_recovered": 1,
    "received_helpers_execution_import_source": 0,
    "mathematical_programs": 0,
    "remote_or_peer_writes": 0,
    "bound_count": len(rows),
    "resident_bound_count": len(resident),
    "external_bound_count": len(rows) - len(resident),
    "resident_files_including_freeze": len(resident) + 1,
    "bound_objects": rows,
}
with OUT.open("x", encoding="utf-8") as handle:
    handle.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"freeze_path": str(OUT), **identity(OUT), "frozen_utc": obj["frozen_utc"], "bound_count": obj["bound_count"], "resident_bound_count": obj["resident_bound_count"], "external_bound_count": obj["external_bound_count"], "resident_files": obj["resident_files_including_freeze"], "acceptance": identity(BASE / "selected-author-acceptance.md"), "ledger": identity(BASE / "author-reading-and-execution.md"), "readback": identity(BASE / "author-readback.md")}, ensure_ascii=False, indent=2))
