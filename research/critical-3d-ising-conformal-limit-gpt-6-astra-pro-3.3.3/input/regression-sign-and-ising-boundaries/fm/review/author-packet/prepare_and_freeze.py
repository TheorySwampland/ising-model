"""Root-owned FM author metadata only. Run with uv; no mathematical computation."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path("/workspace/scratch/028fc82c1e64")
OUT = ROOT / "five-spin-mtp2-boundary-followup"
assert not (OUT / "freeze.json").exists(), "Frozen package is immutable"

def identity(data):
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

specs = [
    ("IM.md", "zero-field-inverse-covariance-followup/small-marginal-inverse-m-boundary.md",
     "b647f89416f051328fe07663c0eb7ed2b9ff3a8bb726ea59c6ce9e9db24e74ff", 116, "credited Schur and at-most-four proof; full"),
    ("IM-native-freeze.json", "zero-field-inverse-covariance-followup/freeze.json",
     "668ddfbb8e8d9494035170cd096f8452352578e8507ff6726f29faa0c45a8b1c", None, "native identity evidence; not all native members embedded"),
    ("IM-source-preparation.md", "zero-field-inverse-covariance-followup/source-preparation/source-preparation.md",
     "4a5ab8e854ce6b8827e92789c9475edee79c63e3639fca810afbfca99e92980c", 27, "source scope; full"),
    ("IM-source-native-freeze.json", "zero-field-inverse-covariance-followup/source-preparation/freeze.json",
     "c17edc814d8ae8f9b5d421bd062e6650b089a26342c2fe253321613b58165606", None, "native preparation identity evidence"),
    ("RS.md", "regression-sign-and-relative-mgf-followup/regression-sign-and-relative-mgf-checkpoint.md",
     "47b544367eec2027d9d4d747f214834852b6f8429385c3379e08ca01a6e363ff", 113, "live conditional route context; full, zero root review vote"),
    ("RS-native-freeze.json", "regression-sign-and-relative-mgf-followup/freeze.json",
     "4d86f4f94cdccb71c06429b7aafa39d8267a18c7ac1622af379525474c8d2bf0", None, "native identity evidence"),
    ("RS-review.md", "regression-sign-continuation-review/review-regression-sign-and-relative-mgf.md",
     "d3127b9eb398dd134ffaa643cf8ffaf5f21f7a1c06c84897889b2e5fecf77bea", 95, "complete reception of foundation independent review; zero root vote"),
    ("RS-review-native-freeze.json", "regression-sign-continuation-review/freeze.json",
     "7e1f2097faea98dce8817d01da051b7cc18305a6305ece6e467df6b775a9363f", None, "native review identity evidence"),
]
source_rows = []
pending = []
for name, origin, sha, expected_lf, role in specs:
    data = (ROOT / origin).read_bytes()
    info = identity(data)
    assert info["sha256"] == sha, (origin, info)
    if expected_lf is not None:
        assert info["LF"] == expected_lf and info["CR"] == 0, (origin, info)
    target = OUT / "sources" / name
    assert not target.exists(), target
    pending.append((target, data))
    source_rows.append({"path": "sources/" + name, "origin": origin, "role": role, **info})
main = (OUT / "five-spin-mtp2-and-ising-boundary.md").read_bytes()
assert not re.search(rb"[\x00-\x08\x0b-\x1f]", main), "main control-character defect"
assert main.count(b"\\(") == main.count(b"\\)"), "inline delimiter imbalance"
assert main.count(b"\\[") == main.count(b"\\]"), "display delimiter imbalance"
assert set(re.findall(rb"\\tag\{FM(\d+)\}", main)) == {str(i).encode() for i in range(1, 16)}
assert b"J_0" not in main and b"J_\\star" in main
for target, data in pending:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    assert target.read_bytes() == data

def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

save(OUT / "source-identities.json", {
    "unit": "Ising 3.3.3", "candidate": "FM-v1", "author": "/root",
    "objects": source_rows,
    "selected_native_copies_only": True,
    "no_received_helpers_executed": True,
    "mathematical_programs": 0,
    "root_distinct_source_prose_LF": 351,
    "root_selected_primary_parse_lines": 117,
    "root_new_review_votes": 0,
})
objects = []
for path in sorted(OUT.rglob("*")):
    if path.is_file():
        data = path.read_bytes()
        objects.append({"path": path.relative_to(OUT).as_posix(), **identity(data)})
save(OUT / "freeze.json", {
    "unit": "Ising 3.3.3", "candidate": "FM-v1", "author": "/root",
    "status": "author freeze; full independent review pending",
    "self_excluded": True, "objects": objects,
    "main": "five-spin-mtp2-and-ising-boundary.md",
    "mathematical_programs": 0, "new_author_metadata_invocations": 1,
    "new_root_review_votes": 0,
})
print(json.dumps({
    "files": len(objects) + 1, "bound": len(objects),
    "main": identity(main), "freeze": identity((OUT / "freeze.json").read_bytes()),
    "source_copies": len(source_rows), "mathematical_programs": 0,
    "metadata_scope": "exact byte identities, display markers and immutable copies only",
}, ensure_ascii=False))
