"""Root-owned BLC continuation reception; finite metadata only, received code inert."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct12-blc-root-reception-recovery"
A = W / "oct12-blc-continuation-acceptance"
OLD = W / "oct11-root-continuation/blc-root-intake"
F = A / "continuation-freeze.json"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
EXPECTED = "a0a1e2f4f6aeac4c737b360b397027cac8946ae0e21bf595b83a9ca0165ba7b4"

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())

def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as out:
        json.dump(value, out, ensure_ascii=False, indent=2)
        out.write("\n")

mode = sys.argv[1]
assert mode in ("verify", "seal", "check")
assert identity(F)["sha256"] == EXPECTED
f = json.loads(F.read_bytes())
checks = []
def check(label, condition):
    checks.append(dict(label=label, equal=bool(condition)))

for row in f["bound_objects"]:
    p = Path(row["path"]).resolve()
    assert p.is_relative_to(W) and p.is_file() and not p.is_symlink()
    check("continuation binding: "+str(p), identity(p) == row["identity"])
actual = sorted(str(p.relative_to(A)) for p in A.rglob("*") if p.is_file())
check("complete continuation resident set", actual == f["resident_files_including_freeze"])
check("continuation shape", len(f["bound_objects"]) == 67 and len(actual) == 17)
check("attributed single review", f["existing_independent_review_votes"] == 1
      and f["additional_independent_review_votes"] == 0)
check("original-author response absent in disposition",
      f["original_author_final_response_delivered"] is False)
check("no repair and original problem open",
      f["new_actor_proof_repairs"] == 0 and f["original_problem"] == "OPEN")
v = json.loads((A / "direct-verification-v2.json").read_bytes())
check("reported successful current metadata",
      v["check_count"] == len(v["checks"]) == 61 and v["differences"] == []
      and all(row["equal"] for row in v["checks"]))
check("reported original failure preserved",
      json.loads((A / "direct-verification.json").read_bytes())["difference_count"] == 1)
snapshots = []
if mode == "verify":
    assert not (D / "reception-verification.json").exists()
    old = sorted(p for p in OLD.rglob("*") if p.is_file())
    check("old root snapshot inventory", len(old) == 8)
    for p in old:
        q = D / "snapshots/old-root" / p.relative_to(OLD)
        q.parent.mkdir(parents=True, exist_ok=True)
        data = p.read_bytes()
        with q.open("xb") as out:
            out.write(data)
        check("immediate old-root snapshot: "+p.name, identity(p) == identity(q))
        snapshots.append(dict(original_path=str(p), snapshot=str(q), identity=identity(q)))
    report = dict(actor="/root", unit="Ising 3.3.3",
        checked_utc=datetime.now(timezone.utc).isoformat(),
        kind="BLC new continuation reception, not original-author response",
        received_freeze_identity=identity(F), received_bound_count=67,
        actual_resident_files=actual, checks=checks, check_count=len(checks),
        differences=[r for r in checks if not r["equal"]], snapshots=snapshots,
        read_scope="Root whole acceptance72/scope56/execution41/opening15/freeze846; verification header and schemas, remaining identity arrays programmatic. Prior BLC whole manuscript/review reading remains root history.",
        incidents="One failed cat of three guessed names; corrected from actual inventory. One combined outer display clip recovered by full intact freeze replay. No failed UV before this call.",
        original_problem="OPEN", additional_votes=0, candidate_repairs=0)
    write(D / "reception-verification.json", report)
    print(json.dumps(dict(path=str(D / "reception-verification.json"),
        identity=identity(D / "reception-verification.json"),
        checks=len(checks), differences=len(report["differences"]),
        checked_utc=report["checked_utc"])))
    assert not report["differences"]
elif mode == "seal":
    assert all(r["equal"] for r in checks)
    report = json.loads((D / "reception-verification.json").read_bytes())
    assert not report["differences"]
    objects = [dict(path=str(p), identity=identity(p)) for p in sorted(D.rglob("*"))
               if p.is_file()]
    objects.append(dict(path=str(F), identity=identity(F)))
    target = D / "root-reception-freeze.json"
    assert not target.exists()
    freeze = dict(actor="/root", unit="Ising 3.3.3",
        frozen_utc=datetime.now(timezone.utc).isoformat(), bound_objects=objects,
        bound_count=len(objects), resident_bound_count=len(objects)-1,
        external_bound_count=1, resident_files_including_freeze=len(objects),
        scope="Current continuation acceptance and exact historical root snapshots; zero new proof or independent vote. Original-author final response remains undelivered.",
        freeze_excludes_itself=True, original_problem="OPEN")
    write(target, freeze)
    print(json.dumps(dict(path=str(target), identity=identity(target),
        bound_count=len(objects), resident_files=len(objects), frozen_utc=freeze["frozen_utc"])))
else:
    target = D / "root-reception-freeze.json"
    freeze = json.loads(target.read_bytes())
    for row in freeze["bound_objects"]:
        check("root binding: "+row["path"], identity(Path(row["path"])) == row["identity"])
    expected_files = {Path(r["path"]) for r in freeze["bound_objects"]
                      if Path(r["path"]).is_relative_to(D)} | {target}
    actual_files = {p for p in D.rglob("*") if p.is_file()}
    check("root resident set", actual_files == expected_files)
    print(json.dumps(dict(checked_utc=datetime.now(timezone.utc).isoformat(),
        checks=len(checks), differences=[r for r in checks if not r["equal"]],
        root_freeze_identity=identity(target), resident_files=len(actual_files))))
    assert all(r["equal"] for r in checks)
