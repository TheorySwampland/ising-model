"""CMS reviewer-owned exact intake; no proof program or received-helper execution."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

review_dir = Path(__file__).resolve().parent
agent_dir = review_dir.parent
author_dir = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-selected-moment")
received_dir = review_dir / "received"
if received_dir.exists():
    raise RuntimeError("Refuse to replace received CMS objects.")

def ident(path):
    raw = path.read_bytes()
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}

def check(path, expected):
    got = ident(path)
    for key, value in got.items():
        if key in expected:
            assert expected[key] == value, (str(path), key, expected[key], value)
    return got

freeze_path = author_dir / "cms-freeze.json"
assert ident(freeze_path)["sha256"] == "c3bca6df4a40f6b659123d8dea4921503a2633c237ecd11ac41de848f3500711"
frozen = json.loads(freeze_path.read_text())
assert len(frozen["bound_files"]) == 12
own_prep_path = agent_dir / "cms-review-preparation/preparation-freeze.json"
assert ident(own_prep_path)["sha256"] == "05f5265a8e9f2f1fa958bb9da9c4b5a6da79130abfa3ca9e84349ffe2a9d4349"
own_prep = json.loads(own_prep_path.read_text())
assert len(own_prep["files"]) == 5
for record in own_prep["files"]:
    check(own_prep_path.parent / record["path"], record)

records = []
for rel, expected in [("cms-freeze.json", ident(freeze_path))] + [(r["path"], r) for r in frozen["bound_files"]]:
    assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
    source = author_dir / rel
    got = check(source, expected)
    target = received_dir / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())
    assert ident(target) == got
    records.append({"path": rel, **got, "exact_copy": True})
for record in frozen["old_sources_unchanged"] + frozen["ssg_bound_objects_unchanged"]:
    check(Path(record["path"]), record)

out = {
    "kind": "Exact CMS author-package intake after reviewer preparation; no verdict",
    "reviewer": "/root/source_response_route",
    "authors": frozen["authors"],
    "acquired_at_utc": datetime.now(timezone.utc).isoformat(),
    "author_directory": str(author_dir),
    "candidate_freeze": ident(freeze_path),
    "candidate_bound_files": 12,
    "bound_package_LF": sum(r["LF"] for r in frozen["bound_files"]),
    "received_objects": 13,
    "reviewer_preparation": ident(own_prep_path),
    "reviewer_preparation_objects_unchanged": 5,
    "author_old_source_objects_checked": len(frozen["old_sources_unchanged"]),
    "author_SSG_objects_checked": len(frozen["ssg_bound_objects_unchanged"]),
    "mathematical_programs": 0,
    "received_helpers_executed": 0,
    "python_invocation": "uv run --no-project intake_bytes.py",
    "records": records
}
(review_dir / "intake-identities.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({
    "main": ident(author_dir / frozen["main"]["path"]),
    "candidate_freeze": ident(freeze_path),
    "candidate_objects": 12, "received_objects": 13,
    "bound_package_LF": out["bound_package_LF"],
    "unchanged_author_source_objects": out["author_old_source_objects_checked"],
    "unchanged_author_SSG_objects": out["author_SSG_objects_checked"],
    "unchanged_reviewer_preparation": 5
}, indent=2))
