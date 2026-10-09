"""Independent final FF review freeze; metadata only, no received helpers."""
from pathlib import Path
import hashlib
import json

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent

def ident(b):
    return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),
            "sha256":hashlib.sha256(b).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}

for original,copy,sha in [
    (ROOT/"finite-fault-correlation-followup",BASE/"author-packet","45d3eba882bacf3e23f2e4442234cfb03a50e55e04d35b3205c3254e75370ed7"),
    (ROOT/"finite-fault-correlation-review/source-preparation",BASE/"source-preparation","81f13039c3655966d4c73ae9b44d1ae0cae555f5775f22cdfc313045271f567b")]:
    frozen=(original/"freeze.json").read_bytes()
    assert ident(frozen)["sha256"]==sha
    rows=json.loads(frozen)["objects"]
    paths={row["path"] for row in rows}|{"freeze.json"}
    assert {str(p.relative_to(original)) for p in original.rglob("*") if p.is_file()}==paths
    assert {str(p.relative_to(copy)) for p in copy.rglob("*") if p.is_file()}==paths
    for relative in paths:
        assert (original/relative).read_bytes()==(copy/relative).read_bytes()
    for row in rows:
        assert all(ident((original/row["path"]).read_bytes())[k]==row[k]
                   for k in ("bytes","LF","CR","sha256","git_blob"))

out=BASE/"freeze.json"
assert not out.exists(),"Do not rewrite a frozen review"
objects=[{"path":str(p.relative_to(BASE)),**ident(p.read_bytes())}
         for p in sorted(BASE.rglob("*")) if p.is_file()]
main="review-relative-finite-fault-correlations-and-core-kl.md"
assert ident((BASE/main).read_bytes())["CR"]==0
freeze={"unit":"Ising 3.3.3","reviewer":"foundation_audit",
        "status":"PASS","mandatory_corrections":0,"reviewed_version":"FF-v1",
        "main":main,"complete_nonauthor_review_votes":1,"new_ancestor_votes":0,
        "mathematical_program_runs":0,"received_helpers_executed":0,
        "author_files_preserved":21,"source_preparation_files_preserved":24,
        "fresh_complete_source_LF":2098,"objects":objects,
        "bound_files":len(objects),"total_files_including_freeze":len(objects)+1}
out.write_text(json.dumps(freeze,indent=2,ensure_ascii=False)+"\n")
print(json.dumps({"review":ident((BASE/main).read_bytes()),"freeze":ident(out.read_bytes()),
                  "bound_files":len(objects),"total_files":len(objects)+1,
                  "verdict":"PASS","mandatory_corrections":0},indent=2))
