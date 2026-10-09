"""Independent old-source copying/identity metadata. No mathematical program."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

B = Path("/workspace/scratch/028fc82c1e64")
O = B / "full-target-linear-ui-review/source-preparation"
assert not (O/"freeze.json").exists()

def identity(data):
    return {"bytes":len(data),"LF":data.count(b"\n"),"CR":data.count(b"\r"),
            "sha256":hashlib.sha256(data).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()}

def check(path, expected):
    got=identity(path.read_bytes())
    for k in ("bytes","LF","CR","sha256","git_blob"):
        if k in expected:
            assert got[k]==expected[k],(str(path),k)
    return got

def put(rel,data):
    p=O/rel
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():
        assert p.read_bytes()==data
    else:
        p.write_bytes(data)
    return identity(data)

def json_out(rel,obj):
    return put(rel,(json.dumps(obj,ensure_ascii=False,indent=2)+"\n").encode())

nqdir=B/"near-complete-quadratic-followup"
nqrdir=B/"near-complete-even-continuation-review"
rmdir=B/"proper-q-root-moment-continuation-review"
pins={
    "NQ-author-freeze.json":(nqdir/"freeze.json","43602c5ae4ada351c2e575d074a4aff5f8961b6f301c3671feeedbdd1e4ab9cf"),
    "NQ-review-freeze.json":(nqrdir/"freeze.json","7cb43dcdbe7775bcc872e0c493117ebe0762d5d27b1838bcf0bd911e7aa4d428"),
    "RM-review-freeze.json":(rmdir/"freeze.json","0de4f79729f6ac0896c7fb9f0f2f17f8a8bbd92fed5bbb89ef356de55289905e"),
}
freezes={}
for name,(path,sha) in pins.items():
    check(path,{"sha256":sha})
    freezes[name]=json.loads(path.read_text())
    put("bindings/"+name,path.read_bytes())
put("bindings/NQ-sources-and-scope.json",(nqdir/"sources-and-scope.json").read_bytes())
put("bindings/RM-source-reading.json",(rmdir/"source-reading.json").read_bytes())

def bound_row(freeze,rel):
    rows=freeze.get("objects",freeze.get("files",[]))
    return next(row for row in rows if row["path"]==rel)

sources=[]
def source(label,path,freeze_name,bound_path,fresh,retained,full_status):
    row=bound_row(freezes[freeze_name],bound_path)
    ident=check(path,row)
    ranges=lambda rr:{n for a,b in rr for n in range(a,b+1)}
    fs,rt=ranges(fresh),ranges(retained)
    assert max(fs|rt,default=0)<=ident["LF"]
    rel="sources/"+label+".md"
    put(rel,path.read_bytes())
    sources.append({"label":label,"path":rel,"copied_from":str(path),**ident,
        "fresh_ranges":fresh,"retained_ranges":retained,
        "fresh_LF":len(fs),"retained_disjoint_LF":len(rt-fs),
        "covered_LF":len(fs|rt),"reading_status":full_status,
        "binding":{"freeze":"bindings/"+freeze_name,"bound_path":bound_path}})

source("NQ",nqdir/"supported-source-quadratics-in-near-complete-records.md",
       "NQ-author-freeze.json","supported-source-quadratics-in-near-complete-records.md",[[1,241]],[],"fresh_full")
source("NQ-review",nqrdir/"review-supported-source-quadratics-in-near-complete-records.md",
       "NQ-review-freeze.json","review-supported-source-quadratics-in-near-complete-records.md",[[1,138]],[],"fresh_full")
specs={
 "NC":([[1,207]],[],"fresh_full"),
 "NC-review":([],[[1,127]],"retained_full"),
 "AE":([[1,155],[218,273]],[[1,273]],"fresh_selected_with_retained_full"),
 "AE-review":([],[[1,112]],"retained_full"),
 "UT":([[1,296]],[],"fresh_full"),
 "UT-review":([],[[1,356]],"retained_full"),
 "WS":([],[[1,210]],"retained_full"),
 "WS-review":([],[[1,104]],"retained_full"),
 "SQ":([],[[108,155]],"retained_selected"),
}
for label,(fresh,retained,status) in specs.items():
    source(label,nqdir/"sources"/(label+".md"),"NQ-author-freeze.json",
           "sources/"+label+".md",fresh,retained,status)
for label,end in [("GW",205),("GW-review",85)]:
    source(label,rmdir/"author-v1/sources"/(label+".md"),"RM-review-freeze.json",
           "author-v1/sources/"+label+".md",[],[[1,end]],"retained_selected")
assert len(sources)==13
fresh_full=sum(r["fresh_LF"] for r in sources if r["reading_status"]=="fresh_full")
fresh_selected=sum(r["fresh_LF"] for r in sources if r["reading_status"]!="fresh_full")
retained=sum(r["retained_disjoint_LF"] for r in sources)
assert (fresh_full,fresh_selected,retained)==(882,211,1309)
json_out("source-identities-and-reading.json",{
    "schema":"full-target-linear-UI-independent-source-preparation-v1",
    "sources":sources,"source_objects":13,
    "fresh_full_LF":fresh_full,"fresh_selected_LF":fresh_selected,
    "retained_disjoint_LF":retained,"distinct_covered_repo_LF":fresh_full+fresh_selected+retained,
    "new_review_votes":0,"new_ancestor_review_votes":0,
    "candidate_not_accessed":True,"candidate_proof_not_received":True,
    "source_locators_only_from_author":True,
    "GW_scope":"Prepared by parent request; no GW proof premise imposed on unseen candidate.",
})
json_out("primary-reading.json",{
    "source":"Ding–Song–Sun, A New Correlation Inequality for Ising models with external fields",
    "url":"https://arxiv.org/html/2107.09243v3",
    "version_header":"arXiv:2107.09243v3 [math.PR], 28 Mar 2022",
    "retrieval_refs":["turn111view0","turn112view0"],
    "fresh_web_opens":2,"selected_returned_parse_ranges":[[48,84],[263,286]],
    "selected_returned_parse_lines":61,
    "scope":"Finite model setup, Theorem1.1, Corollary1.3, nearby caveats, and both short Corollary1.3 derivations.",
    "full_induction_read":False,"full_paper_read":False,
    "HTML_or_PDF_original_bytes_saved":False,
    "bounded_summary":"For the finite ferromagnet, arbitrary external fields admit an entrywise covariance ceiling by the zero-field correlation. The derivative of the finite boundary-influence comparison gives the corollary. Neither a covariance Loewner order by the original kernel nor monotonicity along all signed field rays is asserted.",
})
json_out("execution-and-roles.json",{
    "preparer":"/root/foundation_audit",
    "old_roles":["NQ sole author","AE sole author","NC coauthor","AH/RH nonauthor reviewer","history/geometry author and reviewer"],
    "candidate_author":"/root/new_unit_intake",
    "candidate_status":"NOT_ACCESSED; waiting for separate final freeze",
    "proof_contributions_to_candidate":0,"new_review_votes":0,"new_ancestor_votes":0,
    "mathematical_programs":0,"received_helper_executions":0,
    "metadata_successful_invocations":1,"metadata_failed_invocations":0,
    "command":"uv run --no-project python full-target-linear-ui-review/source-preparation/prepare_and_freeze.py",
    "primary_web_opens":2,"new_remote_repository_GETs":0,
    "old_packets_modified":False,"repository_or_remote_mutations":False,
    "reading_note":"Prior full readings retained only from preparer's own frozen histories; author/reviewer ledgers not borrowed as new reading.",
})
for name,(path,sha) in pins.items():
    check(path,{"sha256":sha})
for r in sources:
    check(Path(r["copied_from"]),r)
objects=[{"path":str(p.relative_to(O)),**identity(p.read_bytes())}
         for p in sorted(O.rglob("*")) if p.is_file()]
freeze={
    "unit":"Ising 3.3.3","packet":"full-target-linear-ui-independent-source-preparation-v1",
    "created_utc":datetime.now(timezone.utc).isoformat(),
    "status":"FROZEN_BEFORE_CANDIDATE_ACCESS",
    "new_review_votes":0,"new_ancestor_review_votes":0,"mathematical_programs":0,
    "reading_totals":{"fresh_full_repo_LF":fresh_full,"fresh_selected_repo_LF":fresh_selected,
                      "retained_disjoint_repo_LF":retained,"primary_selected_parse_lines":61},
    "bound_count":len(objects),"packet_count":len(objects)+1,"objects":objects}
json_out("freeze.json",freeze)
print(json.dumps({"main":identity((O/"source-preparation.md").read_bytes()),
                  "freeze":identity((O/"freeze.json").read_bytes()),
                  "packet_count":len(objects)+1,"bound_count":len(objects)},indent=2))
