"""Reviewer-owned immutable-byte acquisition; never execute supplied helpers."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

review_dir = Path(__file__).resolve().parent
candidate_dir = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route")
agent_dir = review_dir.parent
received_dir = review_dir / "received"
if received_dir.exists():
    raise RuntimeError("Received directory already exists; refuse replacement.")
def ident(path):
    raw = path.read_bytes()
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    }
def check(path, record):
    actual = ident(path)
    for key, value in actual.items():
        if key in record:
            assert record[key] == value, (str(path), key, value, record[key])
    return actual
fpath = candidate_dir / "candidate-freeze.json"
assert ident(fpath)["sha256"] == "4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa"
frozen = json.loads(fpath.read_text())
assert len(frozen["bound_files"]) == 14
own_prep_path = agent_dir / "ssg-review-preparation/preparation-freeze.json"
assert ident(own_prep_path)["sha256"] == "32e648002bc31e9b394ca5d24044cd7f9bce3bb5c9d6cfef5eef5d4c6ece4bb6"
own_prep = json.loads(own_prep_path.read_text())
for rec in own_prep["files"]:
    check(own_prep_path.parent / rec["path"], rec)

records = []
todo = [("candidate-freeze.json", ident(fpath))]
for rec in frozen["bound_files"]:
    todo.append((rec["path"], rec))
author_prep = json.loads((candidate_dir / "preparation-freeze.json").read_text())
assert len(author_prep["sources"]) == 22
for rec in author_prep["sources"]:
    todo.append(("sources/" + rec["path"], rec))
seen = set()
for rel, expected in todo:
    assert rel not in seen, rel
    seen.add(rel)
    source = candidate_dir / rel
    got = check(source, expected)
    target = received_dir / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())
    assert ident(target) == got
    records.append({"path": rel, **got, "exact_copy": True})
out = {
    "kind": "SSG-v1 exact author-package acquisition; no verdict",
    "reviewer": "/root/source_response_route",
    "acquired_at_utc": datetime.now(timezone.utc).isoformat(),
    "candidate_freeze": ident(fpath),
    "candidate_bound_files_verified": 14,
    "author_preparation_source_objects_verified": 22,
    "reviewer_old_preparation": ident(own_prep_path),
    "reviewer_preparation_bound_files_unchanged": len(own_prep["files"]),
    "candidate_source": str(candidate_dir),
    "supplied_helpers": "copied as text only; none executed",
    "records": records,
}
(review_dir / "intake-identities.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({
    "copied_files": len(records), "bound_candidate_files": 14,
    "author_source_objects": 22,
    "own_preparation_unchanged": len(own_prep["files"]),
    "main": ident(received_dir / frozen["main"]["path"]),
    "candidate_freeze": ident(received_dir / "candidate-freeze.json"),
}, indent=2))
