from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

# Author-written byte/JSON bookkeeping only. No mathematical computation.
base = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-comparison")
source = Path("/workspace/scratch/028fc82c1e64/oct11-root-continuation/fresh-full-baseline")
dest = base / "current-author-ffb"
manifest_bytes = (source / "candidate-freeze.json").read_bytes()
assert hashlib.sha256(manifest_bytes).hexdigest() == "555dd8643458c01cf8d030c91035a7ea63fe7e80a8a938516c0a8a9d9a2c4520"
manifest = json.loads(manifest_bytes)

def identity(data):
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

payloads = []
for row in manifest["files"]:
    data = (source / row["path"]).read_bytes()
    actual = identity(data)
    for key in actual:
        assert actual[key] == row[key], (row["path"], key, actual[key], row[key])
    payloads.append((row["path"], data, actual))
assert len(payloads) == 12
assert not dest.exists(), f"Destination exists; refusing overwrite: {dest}"
dest.mkdir()
for rel, data, actual in payloads:
    target = dest / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as stream:
        stream.write(data)
    assert identity(target.read_bytes()) == actual
with (dest / "candidate-freeze.json").open("xb") as stream:
    stream.write(manifest_bytes)

record = {
    "intake_at_utc": datetime.now(timezone.utc).isoformat(),
    "source_author": "/root",
    "recipient_role": "/root/selected_spin_route, coauthor of combined TPG; not an independent reviewer",
    "source_directory": str(source),
    "source_manifest": identity(manifest_bytes),
    "bound_files": [{"path": "current-author-ffb/" + rel, **actual} for rel, data, actual in payloads],
    "copies_checked": 12,
    "mismatches": 0,
    "actual_full_reading": {
        "main_LF": 163,
        "request_LF": 25,
        "source_reading_and_contributions_LF": 31,
        "manifest_LF": 106,
        "source_manifest_and_self_check": "complete JSON values read",
    },
    "other_bound_bodies": "old NPF and SSG bodies reuse this recipient's separately recorded actual readings; received helper is copied as bytes and never executed",
    "mathematical_programs": 0,
    "received_helpers_executed": 0,
    "TPG_review_verdicts": [],
}
with (base / "ffb-intake.json").open("x") as stream:
    json.dump(record, stream, indent=2)
    stream.write("\n")
print(json.dumps({"copied_bound_files": 12, "manifest_copied": True, "mismatches": 0, "source_main": next(actual for rel, data, actual in payloads if rel == "full-gaussian-baseline-of-the-fresh-terminal-reference.md")}))

