"""Root-owned finite-byte acceptance reception and root packet seal."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct12-qrc-author-review-acceptance"
O = W / "oct12-qrc-root-intake"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
DIRECT = {
    "oct12-response-restoration-review-preparation/preparation-freeze.json": "3feb4f7d9bc0afa5f70aa48e1040e7ded7fca037621b3705d03539a303addf25",
    "oct12-positive-response-recovery/qrc-freeze.json": "57744ee78b74f1d7c1c36b6319a678d97426642795ac48874885fc5101c6597e",
    "oct12-qrc-complete-review/review-freeze.json": "ba85d911591cc2ca3697d63dfff42b4560fb42c5e7a5fd06655cf35fe775318e",
    "oct12-qrc-author-review-acceptance/author-acceptance-freeze.json": "ff2fb8abe77f71601951d172925a634663750d1707649bb5be71e09f472cb06a",
}

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest())

def save(path, value):
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write("\n")

mode, = sys.argv[1:]
assert mode in ("receive", "seal")
freeze = D / "author-acceptance-freeze.json"
fid = identity(freeze)
assert fid["sha256"] == DIRECT[str(freeze.relative_to(W))]
assert fid["git_blob"] == "53824d57b66ae68f798224540cf23d86333caed1"
frozen = json.loads(freeze.read_bytes())
assert frozen["new_independent_votes_by_this_actor"] == 0
assert frozen["preservation_recheck"]["differences"] == []
checks = []
residents = {freeze.resolve()}
for array in ("members", "direct_inputs"):
    for row in frozen[array]:
        path = D / row["relative_path"] if array == "members" else Path(row["path"])
        assert path.is_absolute() and not path.is_symlink()
        path = path.resolve()
        assert path.is_relative_to(W) and path.is_file()
        got = identity(path)
        assert got == {k: row["identity"][k] for k in KEYS}, str(path)
        if array == "members":
            assert path.is_relative_to(D)
            residents.add(path)
        else:
            assert not path.is_relative_to(D)
        checks.append(dict(path=str(path), identity=got, binding_array=array, differences=0))
assert len(checks) == 10 and len(residents) == 7
assert {p.resolve() for p in D.rglob("*") if p.is_file()} == residents
assert not any(p.is_symlink() for p in D.rglob("*"))

if mode == "receive":
    target = O / "author-acceptance-direct-reception.json"
    result = dict(actor="/root", unit="Ising 3.3.3",
                  checked_at_utc=datetime.now(timezone.utc).isoformat(),
                  author_acceptance_freeze_identity=fid, checked_bound_objects=checks,
                  bound_objects=10, resident_files=7, check_count=12, all_differences=0,
                  check_definition="One acceptance-freeze identity, all ten direct bindings, one complete resident fileset.",
                  actual_author_decision=frozen["decision"],
                  root_role="Root reception and integration; zero additional independent votes.",
                  received_programs_executed=0, mathematical_programs=0, original_problem="OPEN")
else:
    target = O / "root-reception-freeze.json"
    assert not target.exists()
    resident_paths = sorted(p for p in O.rglob("*") if p.is_file())
    assert len(resident_paths) == 7
    assert not any(p.is_symlink() for p in O.rglob("*"))
    bindings = [dict(path=str(p), residency="resident", identity=identity(p)) for p in resident_paths]
    for relative, expected in DIRECT.items():
        path = W / relative
        got = identity(path)
        assert got["sha256"] == expected, relative
        bindings.append(dict(path=str(path), residency="external", identity=got))
    result = dict(actor="/root", unit="Ising 3.3.3",
                  frozen_at_utc=datetime.now(timezone.utc).isoformat(),
                  bound_objects=bindings, bound_object_count=len(bindings),
                  resident_files_including_freeze=len(resident_paths) + 1,
                  resident_files=[str(p.relative_to(O)) for p in resident_paths] + [target.name],
                  final_author_preservation_checks=12, final_author_differences=0,
                  direct_frozen_input_checks=4, direct_frozen_input_differences=0,
                  independent_review_votes_added=0, source_review_votes_inherited=0,
                  received_programs_executed=0, mathematical_programs=0, original_problem="OPEN")
save(target, result)
print(json.dumps(dict(mode=mode, path=str(target), identity=identity(target),
                      acceptance_checks=12, differences=0)))
