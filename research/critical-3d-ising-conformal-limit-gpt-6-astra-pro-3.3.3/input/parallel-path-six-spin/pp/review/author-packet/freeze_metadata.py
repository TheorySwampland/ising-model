"""Self-written copy/identity bookkeeping only; never executes old helpers."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent


def identity(path):
    b = path.read_bytes()
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}


def emit(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    assert not path.exists(), str(path)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


assert not (ROOT / "freeze.json").exists()
packets = [
    "pairwise-five-spin-inverse-followup",
    "pairwise-five-spin-inverse-review",
    "zero-field-inverse-covariance-followup",
    "regression-sign-and-relative-mgf-followup",
    "regression-sign-continuation-review",
]
verified = []
for dirname in packets:
    directory = BASE / dirname
    freeze = json.loads((directory / "freeze.json").read_text())
    rows = freeze["objects"]
    for row in rows:
        got = identity(directory / row["path"])
        for key in ("bytes", "LF", "CR", "sha256", "git_blob"):
            if key in row:
                assert got[key] == row[key], (dirname, row["path"], key)
    verified.append({"directory": dirname, "bound_verified": len(rows),
                     "all_unchanged": True, "freeze": identity(directory / "freeze.json")})

copies = [
    ("pairwise-five-spin-inverse-followup/five-vertex-pairwise-ising-inverse-m.md", "sources/P5.md"),
    ("pairwise-five-spin-inverse-review/review-five-vertex-pairwise-ising-inverse-m.md", "sources/P5-review.md"),
    ("pairwise-five-spin-inverse-followup/freeze.json", "bindings/P5-freeze.json"),
    ("pairwise-five-spin-inverse-review/freeze.json", "bindings/P5-review-freeze.json"),
    ("zero-field-inverse-covariance-followup/small-marginal-inverse-m-boundary.md", "sources/IM.md"),
    ("zero-field-inverse-covariance-followup/sources-and-reading-scope.json", "sources/IM-primary-scope.json"),
    ("zero-field-inverse-covariance-followup/freeze.json", "bindings/IM-freeze.json"),
    ("regression-sign-and-relative-mgf-followup/regression-sign-and-relative-mgf-checkpoint.md", "sources/RS.md"),
    ("regression-sign-continuation-review/review-regression-sign-and-relative-mgf.md", "sources/RS-review.md"),
    ("regression-sign-and-relative-mgf-followup/freeze.json", "bindings/RS-freeze.json"),
    ("regression-sign-continuation-review/freeze.json", "bindings/RS-review-freeze.json"),
]
copy_rows = []
for source, target in copies:
    src, dst = BASE / source, ROOT / target
    dst.parent.mkdir(parents=True, exist_ok=True)
    assert not dst.exists()
    dst.write_bytes(src.read_bytes())
    assert src.read_bytes() == dst.read_bytes()
    copy_rows.append({"original": str(src), "copy": target, **identity(dst)})
emit(ROOT / "source-identities.json", {"objects": copy_rows, "new_remote_GET_claim": False})
emit(ROOT / "metadata-evidence.json", {
    "metadata_invocations": 1, "status": "success", "old_packets": verified,
    "copied_source_count": len(copies), "source_copies_equal_originals": True,
    "received_helpers_executed": 0, "mathematical_checker_reruns_in_this_script": 0,
    "mathematical_program_invocations_total": 1,
    "scope": "Identity checks only; no additional covariance or Ising calculation."})

main = ROOT / "parallel-path-ising-and-six-spin-sign-boundary.md"
assert identity(main)["CR"] == 0
objects = [{"path": str(p.relative_to(ROOT)), **identity(p)}
           for p in sorted(ROOT.rglob("*")) if p.is_file()]
freeze = {
    "schema": "parallel-path-ising-six-spin-author-v1",
    "status": "Frozen author checkpoint awaiting complete independent review",
    "author": "foundation_audit", "new_review_votes": 0,
    "mathematical_program_invocations": 1, "exact_models": 10,
    "metadata_invocations": 1, "received_helpers_executed": 0,
    "main": main.name, "objects": objects,
    "bound_count": len(objects), "packet_count": len(objects) + 1}
emit(ROOT / "freeze.json", freeze)
print(json.dumps({"main": identity(main), "freeze": identity(ROOT / "freeze.json"),
                  "packet_count": len(objects) + 1, "bound_count": len(objects),
                  "all_old_packets_unchanged": True}, indent=2))
