"""Independent MCE receipt and old-preparation preservation; metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

base = Path(__file__).resolve().parent
source = Path("/workspace/scratch/028fc82c1e64/oct11-root-continuation/current-certificate-moment-extension")
prep = base.parent / "mce-review-preparation"
destination = base / "received"
assert not destination.exists()

def identity(body):
    return {
        "bytes": len(body), "LF": body.count(b"\n"), "CR": body.count(b"\r"),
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

freeze_bytes = (source / "candidate-freeze.json").read_bytes()
freeze_identity = check(freeze_bytes, {
    "bytes": 9763, "LF": 327,
    "sha256": "b1b391a65894ba51647f2bceeda66cc4818e8a095812f3c4a04e5376814b1d88",
    "git_blob": "94d9a008777d090f293d8010a35a7050a8d38684",
}, "MCE author freeze")
freeze = json.loads(freeze_bytes)
assert freeze["author"] == "/root"
assert freeze["bound_count"] == len(freeze["bound_files"]) == 30
assert freeze["main"]["sha256"] == "04728bad8bc36dcbaed97a38f002a5a3137fdd429533d7f0724e6d2595e99daa"
assert freeze["main"]["LF"] == 307

prep_bytes = (prep / "preparation-freeze.json").read_bytes()
prep_identity = check(prep_bytes, {
    "sha256": "6ff609126103a349ddf1ddd028fa466219f5f8a86eec72d1095c36dcd43dcdf5",
    "bytes": 49137, "LF": 1394,
}, "Own frozen old preparation")
old = json.loads(prep_bytes)
assert len(old["bound_files"]) == old["bound_count"] == 147
for row in old["bound_files"]:
    path = prep / row["path"]
    assert path.is_file() and not path.is_symlink()
    check(path.read_bytes(), row, str(path))
assert not old["MCE_candidate_contact"]

pending = []
rows = []
for row in freeze["bound_files"]:
    relative = Path(row["path"])
    assert not relative.is_absolute() and ".." not in relative.parts
    path = (source / relative).resolve()
    assert path.is_relative_to(source.resolve())
    assert path.is_file() and not path.is_symlink()
    body = path.read_bytes()
    actual = check(body, row, str(relative))
    pending.append((relative, body))
    rows.append({
        "original_path": str(path), "local_path": str(Path("received") / relative),
        **actual,
    })
destination.mkdir()
for relative, body in pending:
    target = destination / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body)
    assert target.read_bytes() == body
(destination / "candidate-freeze.json").write_bytes(freeze_bytes)
assert (destination / "candidate-freeze.json").read_bytes() == freeze_bytes
receipt = {
    "kind": "Actual complete MCE-v1 packet receipt after this reviewer's independently frozen and root-accepted old-source preparation",
    "received_at_utc": datetime.now(timezone.utc).isoformat(),
    "reviewer": "/root/source_response_route",
    "MCE_sole_new_proof_author": "/root",
    "new_review_directory_checked_absent": True,
    "actual_initial_tool_clock": "2026-10-12 02:02:07 UTC",
    "formal_contact": "Root formally delivered the complete new MCE packet and a result-topic summary after the147-bound preparation froze and was accepted; exact formal-message wall clock not separately measured.",
    "semantic_stage_at_receipt": "The full327-LF author freeze read; the main307, role ledger44 and ten-group request25 are not yet read at this receipt.",
    "no_topic_blindness_claim": True,
    "old_preparation": {
        "path": str(prep / "preparation-freeze.json"), **prep_identity,
        "bound_count": 147, "all_bound_rechecked": True, "mismatches": 0,
    },
    "candidate_manifest": {
        "original_path": str(source / "candidate-freeze.json"),
        "local_path": "received/candidate-freeze.json",
        **freeze_identity,
    },
    "candidate_bound_files": rows,
    "bound_count": 30,
    "mismatches": [],
    "MCE_verdict": None,
    "received_helpers_executed": 0,
    "mathematical_programs": 0,
    "source_copying_is_not_reading": True,
    "FCC_or_CCB_manuscript_read": False,
    "repository_or_old_object_mutations": 0,
    "publisher": "root only",
    "original_problem": "OPEN",
}
with (base / "intake-receipt.json").open("x") as output:
    output.write(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "received_at_utc": receipt["received_at_utc"],
    "candidate_bound": 30,
    "candidate_freeze": freeze_identity,
    "old_preparation_bound_rechecked": 147,
    "mismatches": 0, "main_read_pending": True, "verdict": None,
}, ensure_ascii=False))
