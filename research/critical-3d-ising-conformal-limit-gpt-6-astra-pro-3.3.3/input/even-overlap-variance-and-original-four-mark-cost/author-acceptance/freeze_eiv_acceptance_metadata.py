"""Self-written author acceptance freeze metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path("/workspace/scratch/028fc82c1e64")
HERE = ROOT / "oct11-selected-spin-route/eiv-review-author-acceptance"
REVIEW = ROOT / "oct11-source-response-route/eiv-review"
AUTHOR = ROOT / "oct11-selected-spin-route/next-original-colored-variance-comparison"
FREEZE = HERE / "acceptance-freeze.json"

def identity(p):
    b = p.read_bytes()
    b.decode("utf-8")
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def checked(p, expected):
    actual = identity(p)
    for k, v in actual.items():
        assert expected[k] == v, (str(p), k)
    return actual

def create():
    assert not FREEZE.exists(), "Never overwrite an existing acceptance freeze"
    assert (HERE / "author-readback.md").exists()
    result = json.loads((HERE / "identity-verification.json").read_text())
    expected = {}
    for packet in result["packets"]:
        expected[packet["freeze_path"]] = packet["freeze_identity"]
        for row in packet["all_binding_identities"]:
            expected[row["path"]] = row
    for key in ("preparation_freeze", "GCV_before_first_review_reading"):
        expected[result[key]["path"]] = result[key]
    review_names = [
        "review-freeze.json", "complete-independent-review.md",
        "source-reading-and-role-boundaries.md", "execution-and-contact.md",
        "final-readback.md", "opening-contact.json", "post-verification-display-recovery.md",
        "formula-and-request-coverage.json", "source-object-coverage.json",
        "direct-source-relations.json", "candidate-intake.json",
        "final-verification.json", "coverage-integrity.json",
    ]
    author_names = [
        "candidate-freeze.json", "even-overlap-variance-and-the-original-four-mark-cost.md",
        "source-reading-and-contribution-ledger.md", "complete-independent-review-request.md",
        "execution-and-contact.md", "author-readback.md", "opening-contact.json",
    ]
    external = [REVIEW / name for name in review_names] + [AUTHOR / name for name in author_names]
    external.extend(Path(result[key]["path"]) for key in ("preparation_freeze", "GCV_before_first_review_reading"))
    assert len(external) == len(set(external))
    residents = sorted(p for p in HERE.rglob("*") if p.is_file())
    bound = [{"path": str(p.relative_to(HERE)), "scope": "resident", **identity(p)} for p in residents]
    for p in sorted(external):
        bound.append({"path": str(p), "scope": "external", **checked(p, expected[str(p)])})
    obj = {
        "kind": "EIV-v1 separate actual proof-author acceptance freeze",
        "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "actor": "/root/selected_spin_route",
        "role": "Proof author accepting an independently completed review; no additional independent vote",
        "accepted_review": "PASS within stated scope",
        "accepted_mandatory_changes": 0, "accepted_blockers": 0,
        "accepted_unresolved_mathematical_objections": 0, "reviewer_proof_repairs": 0,
        "author_objections_or_requested_revisions": [],
        "existing_EIV_independent_vote_owner": "/root/source_response_route",
        "existing_EIV_complete_independent_votes": 1,
        "new_independent_votes_from_this_acceptance": 0,
        "GCV_frozen_before_first_EIV_review_body_read": True,
        "older_pending_histories_preserved": True,
        "current_direct_binding_occurrences_verified": 208,
        "current_review_author_file_sets_verified": [73, 44],
        "root_or_reviewer_execution_inherited": False,
        "bound_count": len(bound), "resident_bound_count": len(residents),
        "external_bound_count": len(external),
        "resident_files_including_freeze": sorted([str(p.relative_to(HERE)) for p in residents] + [FREEZE.name]),
        "bound_objects": bound,
        "mathematical_programs": 0, "received_helpers_executed_imported_sourced": 0,
        "remote_or_peer_writes": 0, "old_frozen_objects_changed": False,
        "original_problem": "OPEN",
    }
    FREEZE.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"action": "freeze created", "utc": obj["frozen_utc"],
                      "bound": len(bound), "resident_files": len(residents) + 1,
                      "freeze_identity": identity(FREEZE)}))

def verify():
    obj = json.loads(FREEZE.read_text())
    for row in obj["bound_objects"]:
        p = Path(row["path"])
        if not p.is_absolute():
            p = HERE / p
        checked(p, row)
    found = sorted(str(p.relative_to(HERE)) for p in HERE.rglob("*") if p.is_file())
    assert found == obj["resident_files_including_freeze"]
    print(json.dumps({"action": "post-freeze read-only verification",
                      "utc": datetime.now(timezone.utc).isoformat(),
                      "bound": len(obj["bound_objects"]), "resident_files": len(found),
                      "differences": 0, "freeze_identity": identity(FREEZE)}))

if __name__ == "__main__":
    {"create": create, "verify": verify}[sys.argv[1]]()
