"""New author source-preparation metadata only; no mathematical computation."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
BASE=P.parents[1]
def ident(b):
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def writej(p,o):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+"\n")
assert not (P/"freeze.json").exists()
nq=BASE/"near-complete-quadratic-followup"
nr=BASE/"near-complete-even-continuation-review"
paths=[
 ("NQ",nq/"supported-source-quadratics-in-near-complete-records.md",[[1,241]],[],nq/"freeze.json","supported-source-quadratics-in-near-complete-records.md"),
 ("NQ-review",nr/"review-supported-source-quadratics-in-near-complete-records.md",[[1,138]],[],nr/"freeze.json","review-supported-source-quadratics-in-near-complete-records.md"),
 ("AE",nq/"sources/AE.md",[[55,145]],[[1,273]],nq/"freeze.json","sources/AE.md"),
 ("AE-review",nq/"sources/AE-review.md",[[32,50]],[[1,112]],nq/"freeze.json","sources/AE-review.md"),
]
sources=[]
for label,original,fresh,retained,binding,member in paths:
    freeze=json.loads(binding.read_bytes())
    row=next(r for r in freeze["objects"] if r["path"]==member)
    b=original.read_bytes();meta=ident(b)
    assert all(meta[k]==row[k] for k in meta)
    dest=P/"sources"/(label+".md");dest.parent.mkdir(exist_ok=True)
    dest.write_bytes(b)
    bp=P/"bindings"/(label+"-binding-freeze.json")
    bp.parent.mkdir(exist_ok=True);bp.write_bytes(binding.read_bytes())
    sources.append(dict(label=label,path=str(dest.relative_to(P)),original_path=str(original),
        **meta,fresh_ranges=fresh,retained_ranges=retained,
        binding=str(bp.relative_to(P)),binding_member=member))
writej(P/"source-identities-and-reading.json",
       dict(sources=sources,fresh_full_LF=379,fresh_selected_LF=110,
            retained_disjoint_LF=275,distinct_source_LF=764,
            new_source_review_votes=0,mathematical_programs=0,
            role="Current author previously independently reviewed AE; NQ authored by foundation and reviewed by transport. Old votes not multiplied.",
            semantics="NQ complete theorem, same-law definitions, and supported/full predictor boundary; AE signed signal/noise subGaussian mechanism. Deeper NC/UT/WS/DSS premises retained through these exact adopted statements, not newly fully audited.",
            metadata_successful_invocations=1))
objects=[dict(path=str(p.relative_to(P)),**ident(p.read_bytes()))
         for p in sorted(P.rglob("*")) if p.is_file()]
writej(P/"freeze.json",dict(schema="full-target-UI-author-source-preparation-v1",
    author="/root/new_unit_intake",mathematical_programs=0,
    bound_count=len(objects),packet_count=len(objects)+1,objects=objects))
print(json.dumps(dict(status="source preparation frozen",objects=len(objects)+1,
                     freeze=ident((P/"freeze.json").read_bytes()))))
