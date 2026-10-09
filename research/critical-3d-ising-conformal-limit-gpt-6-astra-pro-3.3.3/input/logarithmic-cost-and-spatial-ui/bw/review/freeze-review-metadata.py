"""Self-written metadata-only review archive and freeze; no mathematical code."""
from pathlib import Path
import hashlib, json, datetime

BASE=Path("/workspace/scratch/028fc82c1e64")
OUT=BASE/"bounded-window-linear-ui-continuation-review"
AUTHOR=BASE/"bounded-window-linear-ui-followup"
PREP=BASE/"bounded-window-ui-review/source-preparation"
assert not (OUT/"freeze.json").exists()
def identity(b):
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def emit(rel,obj):
    p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
def copy(rel,b):
    p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
    assert p.read_bytes()==b
    return identity(b)
def packet(root,prefix,pin):
    fb=(root/"freeze.json").read_bytes()
    assert identity(fb)["sha256"]==pin
    f=json.loads(fb);old={}
    for row in f["objects"]:
        rel=row["path"];p=root/rel;b=p.read_bytes();i=identity(b)
        assert all(row[k]==v for k,v in i.items()),rel
        copy(prefix+"/"+rel,b);old[rel]=i
    copy(prefix+"/freeze.json",fb);old["freeze.json"]=identity(fb)
    actual={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()}
    assert actual==set(old), (root,actual-set(old),set(old)-actual)
    assert len(old)==f["packet_count"] and len(old)-1==f["bound_count"]
    return f,old

af,ai=packet(AUTHOR,"author-packet","f0bde1064562d9abb8ee83bd102771450b9596fe450d8dd1e196bfe761ea0c71")
pf,pi=packet(PREP,"source-preparation","0ca8829b2056a7166b1a7ff534f9ed26a1d1191e59adca2a76168bed83bc19f9")
assert len(ai)==28 and len(pi)==27
matched=[]
for rel,i in ai.items():
    if rel.startswith("sources/") and rel in pi:
        assert i==pi[rel]
        assert (AUTHOR/rel).read_bytes()==(PREP/rel).read_bytes()
        matched.append(rel)
assert len(matched)==13
emit("identity-verification.json",{
 "author_packet":str(AUTHOR),"author_freeze":ai["freeze.json"],
 "author_objects_verified":28,"preparation_packet":str(PREP),"preparation_freeze":pi["freeze.json"],
 "preparation_objects_verified":27,"matching_shared_source_count":13,"matching_sources":matched,
 "scope":"All frozen member identities and complete copied bytes; no received helper execution.",
 "originals_unchanged":True})

fresh={
 "FUI.md":[[1,186]],"NQ.md":[[1,240]],"UT.md":[[1,65]],
 "GW.md":[[75,112]],"GW-review.md":[[43,90]],"LP.md":[[145,185]],
 "SM-review.md":[[72,116]],"SA.md":[[263,332]]}
old=json.loads((PREP/"source-ledger.json").read_bytes())
covered={}
for row in old["source_records"]:
    covered[row["key"]+".md"]={n for tag in ["fresh_ranges","retained_ranges"]
        for a,b in row[tag] for n in range(a,b+1)}
fresh_count=0;new_count=0;records=[]
for key,ranges in fresh.items():
    lines={n for a,b in ranges for n in range(a,b+1)}
    fresh_count+=len(lines);new_count+=len(lines-covered.get(key,set()))
    records.append({"source":key,"fresh_posthandoff_ranges":ranges,
      "LF":len(lines),"new_coverage_vs_preparation":len(lines-covered.get(key,set())),
      "identity":ai["sources/"+key] if "sources/"+key in ai else pi["sources/"+key]})
assert fresh_count==733 and new_count==115
emit("review-reading-and-scope.json",{
 "reviewer":"/root/transport_review","candidate_full_LF":211,"review_request_full_LF":15,
 "author_ledger_full_LF":13,"candidate_read_only_after_preparation_freeze":True,
 "preparation_reading":pf["reading_totals"],
 "posthandoff_reading_operations_LF":733,"new_distinct_coverage_LF":115,
 "total_distinct_old_repository_source_LF":2829,
 "records":records,
 "primary":"61 selected official DSS parse lines in prior frozen independent preparation; 0 new primary calls in the review phase.",
 "complete_sources":"FUI, FUI-review, NQ, NQ-review, AE, AE-review freshly complete in preparation; NC/NC-review, UT/UT-review, WS/WS-review retained at complete scope.",
 "selected_sources":"LP/LP-review and GW/GW-review remain selected as precisely recorded in preparation plus posthandoff ranges. SA263–332 and SM-review72–116 are context only.",
 "no_recursive_full_read_claim":True,
 "role_scope":"Reviewer authored AH/RH, OQ/FF, KR and reviewed NC/NQ/SO; no BW proof contribution. BW alone receives one new vote.",
 "new_ancestor_review_votes":0})
emit("execution-and-disposition.json",{
 "verdict":"PASS","mandatory_corrections":0,"new_successor_review_votes":1,"new_ancestor_review_votes":0,
 "mathematical_programs":0,"received_helpers_executed":0,"metadata_successful_invocations":1,
 "metadata_failed_invocations":0,"metadata_command":"uv run --no-project python bounded-window-linear-ui-continuation-review/freeze-review-metadata.py",
 "read_only_filename_guess_failures":2,
 "failed_reads":["bounded-window-linear-ui-followup/author-ledger.md","bounded-window-linear-ui-followup/source-ledger.json"],
 "repair":"rg --files located author-and-execution-ledger.md and source-reading-and-scope.json; both actually read.",
 "author_reported_executions":"3 successful metadata operations, 0 mathematical programs, 0 received helpers; not rerun or recounted as this review's executions.",
 "new_primary_or_remote_requests":0,"repository_or_remote_mutations":0,"external_posts":0,
 "boundary":"Finite deterministic windows, original full source/V and law; all finite strengths. Scale convergence retains the same SQ deficit-zero branch. Unrestricted UI and original conformal target remain open."})
for root,old in [(AUTHOR,ai),(PREP,pi)]:
    for rel,i in old.items(): assert identity((root/rel).read_bytes())==i
objects=[{"path":str(p.relative_to(OUT)),**identity(p.read_bytes())}
  for p in sorted(OUT.rglob("*")) if p.is_file() and p!=OUT/"freeze.json"]
main=next(x for x in objects if x["path"]=="review-spatial-budget-for-full-target-predictor.md")
emit("freeze.json",{
 "schema":"BW-complete-nonauthor-review-v1","unit":"Ising 3.3.3",
 "created_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "reviewer":"/root/transport_review","verdict":"PASS","mandatory_corrections":0,
 "new_successor_review_votes":1,"new_ancestor_review_votes":0,
 "mathematical_programs":0,"received_helpers_executed":0,
 "author_freeze_sha256":ai["freeze.json"]["sha256"],"preparation_freeze_sha256":pi["freeze.json"]["sha256"],
 "main":main,"bound_count":len(objects),"packet_count":len(objects)+1,"objects":objects})
print(json.dumps({"main":main,"freeze":identity((OUT/"freeze.json").read_bytes()),
  "packet_count":len(objects)+1,"bound_count":len(objects),"author_unchanged":True,"prep_unchanged":True},indent=2))
