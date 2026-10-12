"""Receive the formally delivered old MPC review; hashes and copies only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

base = Path(__file__).resolve().parent
source = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/mpc-review")
destination = base / "received-mpc-review"
assert not destination.exists(), "Refuse to overwrite an existing review intake."

def identity(body):
    return {
        "bytes": len(body),
        "LF": body.count(b"\n"),
        "CR": body.count(b"\r"),
        "final_LF": body.endswith(b"\n"),
        "sha256": hashlib.sha256(body).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest(),
    }

def check(body, expected, label):
    actual = identity(body)
    for key in actual:
        if key in expected:
            assert actual[key] == expected[key], (label, key, actual[key], expected[key])
    return actual

manifest_bytes = (source / "review-freeze.json").read_bytes()
manifest_identity = check(manifest_bytes, {
    "bytes": 23979, "LF": 694,
    "sha256": "bea7b2c8b4c64db420866855a0e7090a790c581fb583ee89dc51fa47d4374c0b",
}, "MPC review freeze")
manifest = json.loads(manifest_bytes)
assert manifest["file_count_excluding_this_freeze"] == len(manifest["files"]) == 67
assert manifest["reviewer"] == "/root/main_frontier_audit"
assert manifest["candidate_author"] == "/root/selected_spin_route"
assert manifest["candidate_main"]["sha256"] == "9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7"

old_receipt = json.loads((base / "mpc-receipt.json").read_text())
author_freeze = (base / "received-mpc/candidate/mpc-freeze.json").read_bytes()
author_manifest = json.loads(author_freeze)
assert author_freeze == Path(manifest["candidate_author_freeze"]["original_absolute_path"]).read_bytes()
check(author_freeze, manifest["candidate_author_freeze"], "actual author freeze")
assert len(author_manifest["bound_objects"]) == len(old_receipt["MPC_bound_files"]) == 52
old_by_path = {row["original_path"]: row for row in old_receipt["MPC_bound_files"]}
actual_author = []
for row in author_manifest["bound_objects"]:
    body = Path(row["path"]).read_bytes()
    old = old_by_path[row["path"]]
    check(body, row, row["path"])
    assert body == (base / old["local_path"]).read_bytes(), row["path"]
    actual_author.append(body)

pending = []
bound_rows = []
mapped_author = []
for row in manifest["files"]:
    relative = Path(row["path"])
    assert not relative.is_absolute() and ".." not in relative.parts
    current = (source / relative).resolve()
    assert current.is_relative_to(source.resolve())
    body = current.read_bytes()
    actual = check(body, row, str(relative))
    if relative.parts[0] == "received-bound":
        number = int(relative.name.split("-", 1)[0])
        assert 1 <= number <= 52
        assert body == actual_author[number - 1], str(relative)
        mapped_author.append(number)
    pending.append((relative, body))
    bound_rows.append({
        "original_path": str(current),
        "local_path": str(Path("received-mpc-review") / relative),
        **actual,
    })
assert sorted(mapped_author) == list(range(1, 53))
main_record = next(row for row in bound_rows if row["local_path"].endswith("/complete-independent-review.md") and "/received-bound/" not in row["local_path"])
assert main_record["sha256"] == "7c27b837a2d6c5c2307b305e326850ce061c8ace2cf6f1141e8f2707a19961d9"
assert main_record["bytes"] == 31209 and main_record["LF"] == 298

destination.mkdir()
for relative, body in pending:
    target = destination / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body)
    assert target.read_bytes() == body
(destination / "review-freeze.json").write_bytes(manifest_bytes)
assert (destination / "review-freeze.json").read_bytes() == manifest_bytes

receipt = {
    "kind": "Actual receipt of the formally delivered completed MPC old-source review before any MCE manuscript",
    "received_at_utc": datetime.now(timezone.utc).isoformat(),
    "reader": "/root/source_response_route",
    "reviewer_of_received_object": manifest["reviewer"],
    "MPC_author": manifest["candidate_author"],
    "reported_MPC_verdict": manifest["verdict"],
    "reported_MPC_vote_count": manifest["complete_MPC_independent_votes"],
    "this_reader_new_MPC_votes": 0,
    "reported_verdict_is_not_this_readers_verdict": True,
    "receipt_semantic_stage": "Whole 694-LF review freeze read; main report and coverage not yet read at receipt.",
    "review_manifest": {
        "original_path": str(source / "review-freeze.json"),
        "local_path": "received-mpc-review/review-freeze.json",
        **manifest_identity,
    },
    "review_bound_files": bound_rows,
    "original_author_bound_paths_reverified": 52,
    "review_received_author_copies_crossmatched": 52,
    "review_bound_count": 67,
    "mismatches": [],
    "preparation_frozen": False,
    "MCE_body_or_formulas_received": False,
    "CCB_or_FCC_body_or_formulas_received": False,
    "received_helpers_executed": 0,
    "mathematical_programs": 0,
    "script_scope": "Self-written byte/hash/JSON/copy operations only.",
}
(base / "mpc-final-review-receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "review_bound": 67, "review_manifest": manifest_identity,
    "actual_author_bound_rechecked": 52,
    "review_author_copies_crossmatched": 52,
    "mismatches": 0, "review_full_read_pending_at_receipt": True,
    "MCE_contact": False,
}, ensure_ascii=False))
