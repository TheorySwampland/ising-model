from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

# Newly written metadata only. It executes no received source or helper.
base = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-comparison/post-freeze-acm-acceptance")
review_dir = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/antic-review")
author_dir = review_dir / "received-acm"
tpg_dir = base.parent

def identity(path):
    b = path.read_bytes()
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def check(path, expected):
    actual = identity(path)
    for key in actual:
        if key in expected:
            assert actual[key] == expected[key], (str(path), key)
    return {"path": str(path), **actual, "unchanged": True}

review_main = check(review_dir / "acm-complete-independent-review.md", {
    "bytes": 39674, "LF": 305, "CR": 0,
    "sha256": "92f1d4cdda69e6f1d82395af9c4b96e16c9552e75ff63c736a72295fa3c3982e",
    "git_blob": "e7f772397ba1b034d3eee005071b1e7c10d39232"})
author_main = check(author_dir / "selected-moment-anti-concentration-and-gaussian-response.md", {
    "bytes": 19771, "LF": 244, "CR": 0,
    "sha256": "0d79591776326344b5ce20e6b9b15d29995c79d84b65c28f0bf1e833895cf974",
    "git_blob": "55c9dd0d7164e5353f22eaa93e4c08a0bef09ce8"})

packets = []
for label, directory, filename, digest, field, count in [
    ("ACM independent review", review_dir, "acm-review-freeze.json", "4c86c6159b78503a79c1f78834d215cd110b2c938ffb89689ac10d124a3c337b", "files", 30),
    ("ACM received author packet", author_dir, "candidate-freeze.json", "5cf7f93cba57d25cb3ec3124217460a1f0eb64a136c4ccc81a2d32eccaecb45e", "files", 22),
    ("TPG unchanged author packet", tpg_dir, "tpg-freeze.json", "63b894da36d746e8d6fee4589d86957e8a43ab823ee51ae43bdac33ff580c8d2", "bound_files", 38),
]:
    manifest = directory / filename
    mid = check(manifest, {"sha256": digest})
    rows = json.loads(manifest.read_text())[field]
    assert len(rows) == count
    objects = [check(directory / row["path"], row) for row in rows]
    packets.append({"label": label, "manifest": mid, "objects": objects, "mismatches": 0})

record = {
    "kind": "separate coauthor acceptance after TPG freeze",
    "actor": "/root/selected_spin_route",
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "review_main": review_main, "author_main": author_main,
    "actual_reading": {"review_LF": 305, "author_main_LF": 244,
                       "author_request_LF": 27, "author_roles_LF": 55,
                       "all_displays_untruncated": True,
                       "recursive_full_MSB_read_claimed": False},
    "acceptance": "accept exact stated-scope independent review; no objections",
    "new_independent_vote": False,
    "TPG_dependency_change": False,
    "original_problem": "OPEN",
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "packets_checked": packets,
}
target = base / "acceptance-freeze.json"
assert not target.exists(), "Acceptance freeze exists; refusing overwrite"
record["bound_files"] = [
    {"path": p.name, **identity(p)}
    for p in sorted(base.iterdir()) if p.is_file() and p != target
]
with target.open("x") as stream:
    json.dump(record, stream, indent=2)
    stream.write("\n")
print(json.dumps({"acceptance": identity(base / "acm-review-author-acceptance.md"),
                  "freeze": identity(target), "bound_files": len(record["bound_files"]),
                  "review_bound": 30, "author_bound": 22, "TPG_bound": 38,
                  "mismatches": 0, "new_independent_vote": False}))

