"""Root direct reception of QRC and precontact preparation, metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct12-qrc-root-intake"
P = W / "oct12-response-restoration-review-preparation"
A = W / "oct12-positive-response-recovery"
def identity(p):
    b = p.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def canonical(d):
    return {{"lf":"LF","cr":"CR","final_lf":"final_LF"}.get(k,k):v for k,v in d.items()}
checks = []
def check(label, condition):
    checks.append(dict(label=label, equal=bool(condition)))
pf = P / "preparation-freeze.json"
af = A / "qrc-freeze.json"
check("preparation handoff identity", identity(pf)["sha256"] == "3feb4f7d9bc0afa5f70aa48e1040e7ded7fca037621b3705d03539a303addf25")
check("candidate handoff identity", identity(af)["sha256"] == "57744ee78b74f1d7c1c36b6319a678d97426642795ac48874885fc5101c6597e")
p = json.loads(pf.read_bytes())
a = json.loads(af.read_bytes())
for row in p["bound_objects"]:
    check("preparation binding: "+row["path"], identity(Path(row["path"])) == row["identity"])
check("preparation exact resident set", sorted(str(f.relative_to(P)) for f in P.rglob("*") if f.is_file()) == p["resident_files"])
check("preparation no vote or candidate contact",
      p["review_votes_added"] == 0 and p["candidate_contact"] == "NONE before this freeze")
for row in a["members"]:
    path = Path(row["absolute_path"]).resolve()
    check("candidate member path: "+row["relative_path"], path == (A / row["relative_path"]).resolve())
    check("candidate member: "+row["relative_path"], identity(path) == canonical(row["identity"]))
for row in a["unchanged_direct_old_sources"]:
    check("candidate old source: "+row["label"], identity(Path(row["path"])) == canonical(row["identity"]))
for row in a["fixed_remote_source_checks"]:
    check("candidate fixed remote check: "+row["relative_path"],
          identity(A / row["relative_path"]) == canonical(row["identity"])
          and row["expected_git_blob"] == row["identity"]["git_blob"])
expected = sorted([row["relative_path"] for row in a["members"]] + ["qrc-freeze.json"])
check("candidate exact resident set", expected == sorted(str(f.relative_to(A)) for f in A.rglob("*") if f.is_file()))
check("precontact freeze order", p["frozen_at_utc"] < a["frozen_at_utc"])
check("candidate no review yet", a["independent_reviews_at_author_freeze"] == 0)
out = dict(actor="/root", checked_utc=datetime.now(timezone.utc).isoformat(),
           preparation_freeze_identity=identity(pf), candidate_freeze_identity=identity(af),
           preparation_bindings=len(p["bound_objects"]), candidate_members=len(a["members"]),
           candidate_old_sources=len(a["unchanged_direct_old_sources"]),
           candidate_remote_identity_checks=len(a["fixed_remote_source_checks"]),
           checks=checks, check_count=len(checks), differences=[r for r in checks if not r["equal"]],
           scope="Direct handed bytes and exact file sets only; lowercase identity keys explicitly normalized. Whole proof reading and later independent review have separate records.",
           original_problem="OPEN", mathematical_programs=0, received_helper_operations=0)
target = D / "candidate-and-preparation-reception.json"
with target.open("x", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps(dict(path=str(target), identity=identity(target),
                     checks=len(checks), differences=len(out["differences"]), checked_utc=out["checked_utc"])))
assert not out["differences"]
