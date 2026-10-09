"""Metadata-only author packaging. No mathematical calculation or received helper."""
from pathlib import Path
import hashlib
import json

ROOT = Path("/workspace/scratch/028fc82c1e64")
DEST = ROOT / "pairwise-five-spin-inverse-followup"
assert not (DEST / "freeze.json").exists()

def ident(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

old_packets = [
    ROOT / "zero-field-inverse-covariance-followup",
    ROOT / "regression-sign-and-relative-mgf-followup",
    ROOT / "regression-sign-continuation-review",
]

def verify_old():
    checks = []
    for packet in old_packets:
        freeze = json.loads((packet / "freeze.json").read_text())
        for obj in freeze["objects"]:
            actual = ident(packet / obj["path"])
            for key in ("bytes", "LF", "CR", "sha256", "git_blob"):
                if key in obj:
                    assert actual[key] == obj[key], (packet, obj["path"], key)
        checks.append({"packet": str(packet), "bound_objects": len(freeze["objects"]),
                       "freeze": ident(packet / "freeze.json")})
    return checks

before = verify_old()
copies = [
    ("zero-field-inverse-covariance-followup/small-marginal-inverse-m-boundary.md", "sources/IM.md"),
    ("zero-field-inverse-covariance-followup/sources-and-reading-scope.json", "sources/IM-primary-scope.json"),
    ("zero-field-inverse-covariance-followup/freeze.json", "bindings/IM-freeze.json"),
    ("regression-sign-and-relative-mgf-followup/regression-sign-and-relative-mgf-checkpoint.md", "sources/RS.md"),
    ("regression-sign-and-relative-mgf-followup/freeze.json", "bindings/RS-freeze.json"),
    ("regression-sign-continuation-review/review-regression-sign-and-relative-mgf.md", "sources/RS-review.md"),
    ("regression-sign-continuation-review/freeze.json", "bindings/RS-review-freeze.json"),
]
records = []
for source, target in copies:
    src, dst = ROOT / source, DEST / target
    assert not dst.exists(), dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(src.read_bytes())
    assert dst.read_bytes() == src.read_bytes()
    records.append({"original": str(src), "copy": target, **ident(dst)})
(DEST / "source-identities.json").write_text(
    json.dumps({"binding": "Exact local frozen source bytes; no new remote GET claim",
                "copies": records}, indent=2, ensure_ascii=False) + "\n")

after = verify_old()
assert before == after
evidence = {
    "metadata_only": True,
    "mathematical_programs": 0,
    "received_helper_executions": 0,
    "old_packets_verified_before_and_after_unchanged": before,
    "source_copies_equal": len(copies),
    "main_readback": "All 201 LF read back before freeze; analytic self-check only",
    "independent_review": "Not yet performed; NI old-source preparation already frozen",
}
(DEST / "metadata-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
objects = []
for path in sorted(DEST.rglob("*")):
    if path.is_file():
        assert path.name != "freeze.json"
        if path.suffix == ".md":
            assert ident(path)["CR"] == 0, path
        objects.append({"path": str(path.relative_to(DEST)), **ident(path)})
freeze = {
    "schema": "author-finite-ising-five-vertex-freeze-v1",
    "status": "Author candidate awaiting complete independent review; general RS3 OPEN",
    "author": "foundation_audit",
    "new_review_votes": 0,
    "objects": objects,
    "bound_objects": len(objects),
    "total_files_including_freeze": len(objects) + 1,
}
(DEST / "freeze.json").write_text(json.dumps(freeze, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({
    "main": ident(DEST / "five-vertex-pairwise-ising-inverse-m.md"),
    "freeze": ident(DEST / "freeze.json"),
    "bound_objects": len(objects), "total_files": len(objects) + 1,
    "source_copies": len(copies), "old_unchanged": after,
    "mathematical_programs": 0,
}, indent=2))
