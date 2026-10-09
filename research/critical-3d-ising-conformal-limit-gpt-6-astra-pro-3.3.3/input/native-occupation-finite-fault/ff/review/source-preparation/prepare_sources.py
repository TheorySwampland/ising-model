"""Independent old-source identity preparation only; no mathematical program."""
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def ident(b):
    return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),
            "sha256":hashlib.sha256(b).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}

def save(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():
        assert p.read_bytes()==b, str(p)
    else:
        p.write_bytes(b)

def jb(x):
    return (json.dumps(x,indent=2,ensure_ascii=False)+"\n").encode()

specs=[
 ("DG","finite-deletion-geometry-followup/linear-finite-deletion-and-core-kl.md","finite-deletion-geometry-followup/freeze.json",201,"e85e53cc36c14af397580f2f9ea161e209e6402939eaec2e690ff39e416eab36"),
 ("DG-review","finite-deletion-geometry-review/review-linear-finite-deletion-and-core-kl.md","finite-deletion-geometry-review/freeze.json",139,"b5ab4b31697494cc4b446bb95ef96f1f86c2f1f45b128105aac900e2513ca5d7"),
 ("UG","unguarded-core-kl-followup/ambient-core-restoration-and-discounted-kl.md","unguarded-core-kl-followup/freeze.json",242,"524e7ac09264c07b1b512c079d6acd658ad20ebb3d91cdb08c3c849bc43ff05b"),
 ("UG-review","unguarded-core-kl-review/review-ambient-core-restoration-and-discounted-kl.md","unguarded-core-kl-review/freeze.json",145,"edae6776fa7e5f4a1314eb55163f09665183c72d6a8aa9a4f4532bcac396bd63"),
 ("CK","core-kl-payment-followup/guarded-target-secants-and-core-kl-payment.md","core-kl-payment-followup/freeze.json",230,"5761852a50e18796e4b06471c0a93ce3e93259c4202a56f57aad7e492a26a398"),
 ("CK-review","core-kl-payment-review/review-guarded-target-secants-and-core-kl-payment.md","core-kl-payment-review/freeze.json",150,"616f0c0cc763ca597abe6575e4bfe5c7965d1d644a9d1970a3e8f2a735a3b2a3"),
 ("CO","core-reference-occupation-followup/certified-core-reference-occupation.md","core-reference-occupation-followup/freeze.json",236,"7cb8bc60cc0d5ff85e3a85fe4d7981c3861b600dfc71350a03fa02c86b8e040e"),
 ("CO-review","core-reference-occupation-review/review-certified-core-reference-occupation.md","core-reference-occupation-review/freeze.json",138,"97c3bd738436a0318b8b9c2cb3b185743483650c099f8d33b256717223cca7f3"),
 ("WS","finite-deletion-geometry-followup/sources/WS.md","finite-deletion-geometry-followup/freeze.json",210,"0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939"),
 ("WS-review","finite-deletion-geometry-followup/sources/WS-review.md","finite-deletion-geometry-followup/freeze.json",104,"9f716f2aa443b06befd520da0cdf11da5aa355d69c7453b791b64223445186e8"),
]

sources=[]
for name,path,freeze_path,lf,sha in specs:
    raw=(ROOT/path).read_bytes(); rec=ident(raw)
    assert rec["LF"]==lf and rec["sha256"]==sha,(name,rec)
    fraw=(ROOT/freeze_path).read_bytes(); f=json.loads(fraw)
    # Match the actual selected object by exact hash in its ancestor freeze.
    rows=f.get("objects",f.get("files",[]))
    if isinstance(rows,dict): rows=list(rows.values())
    matched=[r for r in rows if r.get("sha256")==sha]
    assert matched,(name,"not bound by stated freeze")
    dst=f"sources/{name}.md"; pdst=f"provenance/{name}-freeze.json"
    save(HERE/dst,raw); save(HERE/pdst,fraw)
    sources.append({"label":name,"path":dst,"original_path":str(ROOT/path),**rec,
                    "source_freeze":pdst,"source_freeze_identity":ident(fraw),
                    "source_freeze_matched_paths":[r.get("path",r.get("file")) for r in matched],
                    "fresh_read_inclusive":[1,lf],"scope":"complete existing source; zero new ancestor review votes"})
evidence={"reviewer":"foundation_audit","phase":"BEFORE_CANDIDATE_ACCESS",
          "sources":sources,"fresh_complete_source_LF":sum(r[3] for r in specs),
          "candidate_read":False,"candidate_proof_contributions":0,
          "new_independent_review_votes":0,"mathematical_program_runs":0,
          "received_helpers_executed":0,"remote_operations":0,
          "note":"Only listed selected source objects and their freeze membership checked; not a recursive whole-ancestor packet verification. SD has locator-only status and is not included."}
save(HERE/"identity-and-reading-evidence.json",jb(evidence))
objects=[{"path":str(p.relative_to(HERE)),**ident(p.read_bytes())}
         for p in sorted(HERE.rglob("*")) if p.is_file() and p.name!="freeze.json"]
freeze={"unit":"Ising 3.3.3","phase":"SOURCE_PREPARATION_FROZEN_BEFORE_CANDIDATE_ACCESS",
        "reviewer":"foundation_audit","fresh_complete_source_LF":1795,
        "main":"preparation-scope.md","mathematical_program_runs":0,"review_votes":0,
        "objects":objects,"bound_files":len(objects),"total_files":len(objects)+1}
save(HERE/"freeze.json",jb(freeze))
print(json.dumps({"main":ident((HERE/"preparation-scope.md").read_bytes()),
                  "freeze":ident((HERE/"freeze.json").read_bytes()),
                  "total_files":len(objects)+1,"bound_files":len(objects)},indent=2))
