"""Freeze root reception residents after actual reading; no ancestor or proof execution."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json

ROOT = Path("/workspace/scratch/028fc82c1e64/oct11-root-continuation")
SPECS = {
    "fep": ("fep-root-intake", "acceptance-verification.json",
            "f21b8450d118ec9730004f21a4a3cb7d947130804ae647525a2483e5151e69fd", 282, "difference_count"),
    "cmu": ("cmu-root-intake", "acceptance-verification.json",
            "ee64793f205421a833fd53943b57815b64fc0bccd212b0d4ab73e1b9211cfd65", 32, "difference_count"),
    "b27": ("peer338-b26-b27-source-intake", "intake-verification-v2.json",
            "781942b79791d4411da190e638c7bc1cc681692149ffdb1d6a902045984eb3a6", 426, "mismatch_count"),
}
def identity(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return dict(bytes=len(data), LF=data.count(b"\n"), CR=data.count(b"\r"),
                final_LF=data.endswith(b"\n"), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest())

parser = argparse.ArgumentParser()
parser.add_argument("packet", choices=tuple(SPECS))
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
directory, report, sha, count, mismatch_key = SPECS[args.packet]
folder = ROOT / directory
target = folder / "reception-freeze.json"
if args.check:
    obj = json.loads(target.read_bytes())
    for row in obj["bound_objects"]:
        assert identity(folder / row["path"]) == row["identity"]
    expected = sorted([row["path"] for row in obj["bound_objects"]] + [target.name])
    actual = sorted(str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_file())
    assert actual == expected
    print(json.dumps(dict(checked_utc=datetime.now(timezone.utc).isoformat(),
                          freeze=identity(target), bindings=len(obj["bound_objects"]),
                          resident_files=len(actual), differences=0, writes=0)))
else:
    assert not target.exists()
    result = json.loads((folder / report).read_bytes())
    assert identity(folder / report)["sha256"] == sha
    assert result["check_count"] == count and result[mismatch_key] == 0
    rows = [dict(path=str(p.relative_to(folder)), kind="resident", identity=identity(p))
            for p in sorted(folder.rglob("*")) if p.is_file()]
    obj = dict(actor="/root", unit="Ising 3.3.3", packet=args.packet,
               frozen_utc=datetime.now(timezone.utc).isoformat(),
               kind="Immutable root reception resident records; no new proof or independent vote",
               bound_count=len(rows), resident_bound_count=len(rows),
               external_bound_count=0, resident_files_including_freeze=len(rows)+1,
               bound_objects=rows, operative_verification=report,
               reading_scope="Actual prose and source scopes are in the reception notes; bytes do not imply body reading.",
               companion_metadata_directory="../author-acceptance-tools",
               companion_scope="Publication mapping separately binds the root-owned acceptance/freezing helpers and actual execution observation.",
               no_ancestor_execution=True, mathematical_programs=0, new_independent_votes=0,
               original_problem="OPEN", freeze_excludes_itself=True)
    with target.open("x", encoding="utf-8") as stream:
        json.dump(obj, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(json.dumps(dict(path=str(target), freeze=identity(target),
                          bindings=len(rows), resident_files=len(rows)+1,
                          frozen_utc=obj["frozen_utc"])))

