"""Root-owned exact QRC review reception; file metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct12-qrc-complete-review"
O = W / "oct12-qrc-root-intake"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def ident(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())

freeze = D / "review-freeze.json"
frozen_id = ident(freeze)
assert frozen_id["sha256"] == "ba85d911591cc2ca3697d63dfff42b4560fb42c5e7a5fd06655cf35fe775318e"
assert frozen_id["git_blob"] == "a123a32d3902bb6a96d7aaccc6d80596056d09ba"
received = json.loads(freeze.read_bytes())
assert received["bound_object_count"] == len(received["bound_objects"]) == 53
assert received["independent_review_votes_added"] == 1
assert received["ancestor_votes_added"] == 0
residents = {freeze.resolve()}
checks = []
for row in received["bound_objects"]:
    path = Path(row["path"])
    assert path.is_absolute() and not path.is_symlink()
    path = path.resolve()
    assert path.is_relative_to(W) and path.is_file()
    got = ident(path)
    assert got == {k: row["identity"][k] for k in KEYS}, str(path)
    resident = path.is_relative_to(D)
    assert row["residency"] == ("resident" if resident else "external")
    if resident:
        residents.add(path)
    checks.append(dict(path=str(path), identity=got, residency=row["residency"], differences=0))
assert len(residents) == received["resident_files_including_freeze"] == 10
assert {p.name for p in residents} == set(received["resident_files"])
assert {p.resolve() for p in D.rglob("*") if p.is_file()} == residents
assert not any(p.is_symlink() for p in D.rglob("*"))
out = dict(actor="/root", unit="Ising 3.3.3",
           checked_at_utc=datetime.now(timezone.utc).isoformat(),
           review_freeze_identity=frozen_id, checked_bound_objects=checks,
           original_bindings=53, exact_resident_files=10,
           check_count=55, all_differences=0,
           check_count_definition="One declared freeze identity, 53 full direct object identities/residencies, one complete resident fileset.",
           reception_role="Source/identity reception after actual complete review reading; zero additional independent votes.",
           author_reception="Pending actual later original-author response; not credited by this check.",
           received_programs_executed=0, mathematical_programs=0, original_problem="OPEN")
target = O / "complete-review-direct-reception.json"
with target.open("x", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps(dict(path=str(target), identity=ident(target),
                      checks=55, bindings=53, resident_files=10, differences=0)))
