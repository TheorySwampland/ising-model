"""Self-written metadata-only preparation freezer. No mathematical tests."""
from pathlib import Path
import json, hashlib, datetime

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "bounded-window-ui-review/source-preparation"
assert not (OUT / "freeze.json").exists(), "Never overwrite a frozen packet"

def ident(b):
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def emit(rel, obj):
    p=OUT/rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n")
def copy(rel, p):
    b=p.read_bytes()
    q=OUT/rel
    q.parent.mkdir(parents=True, exist_ok=True)
    q.write_bytes(b)
    assert q.read_bytes()==b
    return ident(b)
def check_pin(p, record):
    got=ident(p.read_bytes())
    for k,v in got.items():
        assert record[k]==v, (str(p), k, record[k], v)
    return got

OLD=BASE/"full-target-linear-ui-review/source-preparation"
fuia=BASE/"full-target-linear-ui-followup"
fuir=BASE/"full-target-linear-ui-continuation-review"
bindings={}
for key, p, wanted in [
    ("FUI-author", fuia/"freeze.json", "6d19ec2f35b66283280703a6fa829da0f3c4447de02457806c76234b609182b4"),
    ("FUI-review", fuir/"freeze.json", None),
    ("prior-source-preparation", OLD/"freeze.json", "28b5f1c79143e492e6728d1caade2e99127c48c18662d2b88a1d91083a421ff4")]:
    b=p.read_bytes()
    if wanted: assert ident(b)["sha256"]==wanted
    bindings[key]={"origin":str(p),"identity":copy("bindings/"+key+"-freeze.json",p),
                   "objects":{x["path"]:x for x in json.loads(b)["objects"]}}

specs=[
 ("FUI",fuia/"full-target-predictor-fourth-moment-budget.md","FUI-author","full-target-predictor-fourth-moment-budget.md",[[1,186]],[]),
 ("FUI-review",fuir/"review-full-target-predictor-fourth-moment-budget.md","FUI-review","review-full-target-predictor-fourth-moment-budget.md",[[1,127]],[]),
]
complete={"AE":273,"AE-review":112,"NQ":241,"NQ-review":138}
for key,lf in complete.items():
    specs.append((key,OLD/"sources"/(key+".md"),"prior-source-preparation","sources/"+key+".md",[[1,lf]],[]))
selected={"NC":([[1,65]],[[1,207]]),"NC-review":([],[[1,127]]),
 "UT":([[1,105]],[[1,296]]),"UT-review":([],[[1,356]]),
 "WS":([[1,95]],[[1,210]]),"WS-review":([],[[1,104]]),
 "GW":([[75,112]],[[76,214]]),"GW-review":([[43,68]],[[43,90]])}
for key,(fresh,retained) in selected.items():
    specs.append((key,OLD/"sources"/(key+".md"),"prior-source-preparation","sources/"+key+".md",fresh,retained))

ledger=[]
originals=[]
for key,p,binding,member,fresh,retained in specs:
    got=check_pin(p,bindings[binding]["objects"][member])
    copied=copy("sources/"+key+".md",p)
    assert got==copied
    originals.append((p,got))
    ledger.append({"key":key,"origin":str(p),"copy":"sources/"+key+".md","identity":got,
      "binding":binding,"member":member,"fresh_ranges":fresh,"retained_ranges":retained,
      "complete_fresh":key in {"FUI","FUI-review",*complete.keys()}})

snap=BASE/"near-complete-posterior-upload-parent.json"
sb=snap.read_bytes(); s=json.loads(sb)
assert s["head"]=="5529b376b2298f489d2c5f0fec5fdd0cb1dcb665"
assert s["tree"]["sha"]=="2c28e1be622da361be74f93caf60731efd8a400f"
assert s["tree"]["truncated"] is False
rows={x["path"]:x for x in s["tree"]["tree"]}
upath="research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/"
lprows=[]
for key,name,fresh in [("LP","linear-plane-projection.md",[[1,65],[145,185]]),
                       ("LP-review","review-linear-plane-projection.md",[[1,43]])]:
    rel=upath+name; p=BASE/"ising-model"/rel
    got=ident(p.read_bytes()); row=rows[rel]
    assert row["sha"]==got["git_blob"] and row["size"]==got["bytes"]
    assert row["type"]=="blob"
    copy("sources/"+key+".md",p); originals.append((p,got)); lprows.append(row)
    ledger.append({"key":key,"origin":str(p),"copy":"sources/"+key+".md","identity":got,
      "binding":"captured full true tree; no new remote GET",
      "fresh_ranges":fresh,"retained_ranges":[],"complete_fresh":False})
emit("bindings/LP-selected-tree-binding.json",{
 "snapshot":str(snap),"snapshot_identity":ident(sb),"head":s["head"],"true_tree":s["tree"]["sha"],
 "captured_at":s.get("read_at"),"new_remote_requests":0,"rows":lprows})

fresh_full=fresh_selected=retained_disjoint=0
for x in ledger:
    fr={j for a,b in x["fresh_ranges"] for j in range(a,b+1)}
    rr={j for a,b in x["retained_ranges"] for j in range(a,b+1)}
    if x["complete_fresh"]: fresh_full+=len(fr)
    else: fresh_selected+=len(fr)
    retained_disjoint+=len(rr-fr)
assert (fresh_full,fresh_selected,retained_disjoint)==(1077,478,1159)
emit("source-ledger.json",{
 "preparation_only":True,"candidate_access":False,"source_count":len(ledger),
 "fresh_complete_LF":fresh_full,"fresh_selected_LF":fresh_selected,
 "retained_disjoint_LF":retained_disjoint,"unique_covered_repo_LF":fresh_full+fresh_selected+retained_disjoint,
 "primary_lines_separate":61,"source_records":ledger,
 "reading_origin_note":"NQ and NQ-review were freshly read at their own frozen author/review paths, then these byte-identical old prepared copies were bound; selected NC/UT/WS were read at NQ's frozen source paths. Other reading paths are as recorded. Source copy identity does not imply unread lines were read."})
emit("primary/primary-reading.json",{
 "title":"A New Correlation Inequality for Ising models with external fields",
 "authors":"Ding, Song, Sun","url":"https://arxiv.org/html/2107.09243v3",
 "version":"v3, 2022-03-28","fresh_selected_parse_ranges":[[48,84],[263,286]],
 "fresh_selected_parse_lines":61,"web_tool_calls":2,"web_commands":["open","find","open"],
 "first_references":["turn115view0","turn115view1"],
 "scope":"Finite nonnegative-coupling setup, Theorem 1.1, Corollary 1.3 and caveats; both short corollary derivations. No full paper/induction/mixing reading.",
 "raw_capture":"dss-proof-tool-result.json","capture_kind":"MCP returned tool result, not original HTML or PDF",
 "display_boundary":"Aggregate first display truncated outside adopted setup range; required proof lines were subsequently explicitly displayed completely.",
 "retained_note":"Earlier primary setup-header/version observations retained; no new theorem taken from search snippets."})
emit("execution-and-roles.json",{
 "reviewer":"/root/transport_review","unit":"Ising 3.3.3",
 "new_review_votes":0,"ancestor_votes":0,"candidate_read":False,
 "roles":"AH/RH, OQ/FF and KR author; NC/NQ/SO reviewer. No authorship of FUI/AE or the prospective candidate.",
 "mathematical_programs":0,"received_helpers_executed":0,
 "metadata_successes":2,"metadata_failures":0,
 "metadata_executions":["inline uv Python snapshot-schema inspection","this self-written uv metadata-only source copy/binding/freeze script"],
 "external_primary_web_calls":2,"new_repository_GETs":0,
 "repository_or_remote_writes":0,"external_messages":0,
 "old_source_unchanged_readback":True})
for p,got in originals: assert ident(p.read_bytes())==got
for v in bindings.values(): assert ident(Path(v["origin"]).read_bytes())==v["identity"]
objects=[{"path":str(p.relative_to(OUT)),**ident(p.read_bytes())}
         for p in sorted(OUT.rglob("*")) if p.is_file() and p.name!="freeze.json"]
main=next(x for x in objects if x["path"]=="source-preparation.md")
emit("freeze.json",{"schema":"bounded-window-ui-independent-source-preparation-v1",
 "unit":"Ising 3.3.3","created_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "status":"FROZEN_BEFORE_CANDIDATE_ACCESS","new_review_votes":0,"mathematical_programs":0,
 "main":main,"bound_count":len(objects),"packet_count":len(objects)+1,
 "reading_totals":{"fresh_complete_repo_LF":1077,"fresh_selected_repo_LF":478,
 "retained_disjoint_repo_LF":1159,"unique_repo_LF":2714,"primary_selected_parse_lines":61},
 "objects":objects})
print(json.dumps({"main":main,"freeze":ident((OUT/"freeze.json").read_bytes()),
                  "packet_count":len(objects)+1,"bound_count":len(objects)},indent=2))
