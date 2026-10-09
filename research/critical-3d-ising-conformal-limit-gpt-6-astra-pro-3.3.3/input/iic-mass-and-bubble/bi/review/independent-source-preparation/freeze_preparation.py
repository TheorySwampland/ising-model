"""New reviewer-written metadata-only preparation assembly."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parents[1]
UNIT = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/"


def ident(p):
    b = p.read_bytes()
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}


def emit(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    assert not p.exists()
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


assert not (ROOT / "freeze.json").exists()
verified = []
for name in ("iic-root-mass-followup", "iic-root-mass-continuation-review"):
    directory = BASE / name
    freeze = json.loads((directory / "freeze.json").read_text())
    for row in freeze["objects"]:
        got = ident(directory / row["path"])
        for key in ("bytes", "LF", "CR", "sha256", "git_blob"):
            if key in row:
                assert got[key] == row[key], (name, row["path"], key)
    verified.append({"directory": name, "bound_verified": len(freeze["objects"]),
                     "all_unchanged": True, "freeze": ident(directory / "freeze.json")})

snapshot = BASE / "iic-regression-preparation-parent.json"
snap = json.loads(snapshot.read_text())
assert snap["head"] == "632d3f605c360a20b414d7b67dc3151c57e766d4"
assert snap["tree"]["sha"] == "360e87d085e0b42a38bc40d5496a8d487b38c7d8"
assert snap["tree"]["truncated"] is False
tree = {x["path"]: x for x in snap["tree"]["tree"]}
leaves = []
for name in ("critical-bubble-hardy-growth.md", "review-critical-bubble-hardy-growth.md"):
    rel = UNIT + "work/" + name
    row = tree[rel]
    got = ident(BASE / "ising-model" / rel)
    assert row["sha"] == got["git_blob"] and row["size"] == got["bytes"]
    leaves.append(row)
emit(ROOT / "bindings/H2-snapshot-projection.json", {
    "origin": str(snapshot), "snapshot_identity": ident(snapshot), "head": snap["head"],
    "true_tree": snap["tree"]["sha"], "truncated": False,
    "scope": "only the two H2 leaves; existing snapshot reused, no fresh GET",
    "leaves": leaves})

copies = [
    ("iic-root-mass-followup/gaussian-root-mass-in-the-original-current-iic.md", "sources/GM.md"),
    ("iic-root-mass-continuation-review/review-gaussian-root-mass-in-the-original-current-iic.md", "sources/GM-review.md"),
    ("iic-root-mass-followup/freeze.json", "bindings/GM-author-freeze.json"),
    ("iic-root-mass-continuation-review/freeze.json", "bindings/GM-review-freeze.json"),
    ("ising-model/" + UNIT + "work/critical-bubble-hardy-growth.md", "sources/H2.md"),
    ("ising-model/" + UNIT + "work/review-critical-bubble-hardy-growth.md", "sources/H2-review.md"),
]
rows = []
for old, new in copies:
    src, dst = BASE / old, ROOT / new
    dst.parent.mkdir(parents=True, exist_ok=True)
    assert not dst.exists()
    dst.write_bytes(src.read_bytes())
    assert src.read_bytes() == dst.read_bytes()
    rows.append({"original": str(src), "copy": new, **ident(dst)})
emit(ROOT / "source-identities.json", {"sources": rows, "whole_file_copy_is_not_whole_reading": True})
emit(ROOT / "metadata-evidence.json", {
    "status": "success", "self_written_metadata_invocations": 1,
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "verified_old_packets": verified, "H2_remote_snapshot_leaves_match": True,
    "candidate_opened_before_freeze": False, "new_ancestor_votes": 0})

objects = [{"path": str(p.relative_to(ROOT)), **ident(p)}
           for p in sorted(ROOT.rglob("*")) if p.is_file()]
emit(ROOT / "freeze.json", {
    "schema": "independent-pre-candidate-IIC-interface-preparation-v1",
    "reviewer": "foundation_audit", "status": "Old-source preparation frozen before candidate access",
    "candidate_opened": False, "new_votes": 0, "mathematical_programs": 0,
    "metadata_invocations": 1, "received_helpers_executed": 0,
    "objects": objects, "bound_count": len(objects), "packet_count": len(objects) + 1})
print(json.dumps({"main": ident(ROOT / "source-preparation.md"),
                  "freeze": ident(ROOT / "freeze.json"),
                  "packet_count": len(objects) + 1, "bound_count": len(objects)}, indent=2))
