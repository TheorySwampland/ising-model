"""New author-side metadata only. Stage exact old sources, or finalize freeze."""
from pathlib import Path
import json,hashlib,datetime,sys
BASE=Path("/workspace/scratch/028fc82c1e64")
OUT=BASE/"sliced-odd-trial-amplitude-followup"
assert not (OUT/"freeze.json").exists()
def ident(b):
 return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),sha256=hashlib.sha256(b).hexdigest(),
  git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def put(rel,obj):
 p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
def cp(rel,p):
 b=p.read_bytes();q=OUT/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);assert q.read_bytes()==b
 return ident(b)
sp=BASE/"space-root-moments-cas-parent-2.json";sb=sp.read_bytes();sn=json.loads(sb)
assert sn["head"]=="26cf718ba10c3d7a97f0281d861892d960b69654"
assert sn["tree"]["sha"]=="9cf8e96b7b56bc36bdf8d0a7d9349766cc82cef3" and sn["tree"]["truncated"] is False
q=BASE/"physical-odd-overlap-interface/sources"
c=BASE/"own111-completed-geometry-intake/sources"
w=BASE/"bounded-window-ui-review/source-preparation/sources"
p=BASE/"pcc-component-amplitude-source-preparation/sources"
specs=[
 ("OT",q/"OT.md",[[1,154]],[],"completed-law legal trial and unchanged exact covariance cost"),
 ("ST",q/"ST.md",[[1,251]],[],"slice map and actual diagonal lower bound; ray envelope remains separate"),
 ("P40-review",q/"OT-review.md",[[1,100]],[],"complete OT/ST discussion read; remaining SG review not claimed"),
 ("CGP",c/"CGP.md",[[1,218]],[],"canonical v2 complete; original completed-measure spatial tail"),
 ("CGP-review",c/"CGP-review.md",[[1,143]],[],"complete v2 review; scope correction retained"),
 ("WS",w/"WS.md",[[1,110]],[[1,210]],"WS4–5 all-real original Gaussian calibration"),
 ("WS-review",w/"WS-review.md",[],[[1,104]],"retained complete old review"),
 ("PCC",p/"PCC.md",[],[[1,384]],"retained complete old source in prior own110 and amplitude preparation"),
 ("PCC-review",p/"PCC-review.md",[],[[1,137]],"retained complete old review"),
 ("CT",p/"CT.md",[],[[1,243]],"retained complete full-component bound and all-real scope"),
 ("CT-review",p/"CT-review.md",[],[[1,296]],"retained complete old review"),
 ("problem",BASE/"ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/problem.md",[[1,18]],[],"original pure-power Schwartz second-moment contract")]
def stage():
 records=[];before=[]
 for key,path,fr,rr,scope in specs:
  i=cp("sources/"+key+".md",path);before.append((path,i))
  matches=[r for r in sn["tree"]["tree"] if r.get("type")=="blob" and r.get("sha")==i["git_blob"] and r.get("size")==i["bytes"]]
  assert matches,key
  preferred=[r for r in matches if "/work/" in r["path"]] or [r for r in matches if r["path"].endswith("/input/problem.md")] or matches
  records.append({"key":key,"origin":str(path),"copy":"sources/"+key+".md",**i,
    "fresh_ranges":fr,"retained_ranges":rr,"scope":scope,
    "tree_matching_paths":[r["path"] for r in preferred],"new_GET":key in {"OT","ST","P40-review"}})
 for key in ("OT","ST","OT-review"):cp("responses/"+key+".json",BASE/"physical-odd-overlap-interface/responses"/(key+".json"))
 cp("context/NLC-intake.md",BASE/"own113-nonlocal-compression-intake/intake.md")
 cp("context/NLC-intake-freeze.json",BASE/"own113-nonlocal-compression-intake/freeze.json")
 cp("context/preceding-interface-checkpoint.md",BASE/"physical-odd-overlap-interface/research-checkpoint.md")
 cp("context/pcc-amplitude-preparation-freeze.json",BASE/"pcc-component-amplitude-source-preparation/freeze.json")
 cp("context/pcc-amplitude-preparation-memo.md",BASE/"pcc-component-amplitude-source-preparation/memo.md")
 cp("context/prior-normalization-application-audit.md",BASE/"ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/concurrent-refresh-52d694c8.md")
 put("snapshot-binding.json",{"snapshot":str(sp),"snapshot_identity":ident(sb),"fixed_ref":sn["head"],
  "true_tree":sn["tree"]["sha"],"truncated":False,"new_snapshot_GET":False})
 fresh_complete=fresh_selected=retained=0
 for r in records:
  fs={n for a,b in r["fresh_ranges"] for n in range(a,b+1)}
  rs={n for a,b in r["retained_ranges"] for n in range(a,b+1)}
  if len(fs)==r["LF"]:fresh_complete+=len(fs)
  else:fresh_selected+=len(fs)
  retained+=len(rs-fs)
 put("source-ledger.json",{"records":records,"source_count":len(records),
  "reading":{"fresh_complete_LF":fresh_complete,"fresh_selected_LF":fresh_selected,
   "retained_disjoint_LF":retained,"unique_repo_source_LF":fresh_complete+fresh_selected+retained},
  "context_reading":"NLC main/review/report/audit full517LF in separately frozen intake; prior PCC/HSA/BAC memo full; another agent CGP intake navigation only. Prior normalization application audit selected100–135 only, no inherited proof.",
  "CGP_display_repair":"Combined main/review display truncated review introduction; full review was subsequently read1–80 and81–143.",
  "primary":"No new external primary theorem or paper used.",
  "roles":"Root and transport joint authors. OT/ST/CGP ancestor statements retain source credit; no new ancestor votes."})
 for path,i in before:assert ident(path.read_bytes())==i
 print(json.dumps({"stage":"success","source_count":len(records),"fresh_complete":fresh_complete,
  "fresh_selected":fresh_selected,"retained_disjoint":retained},indent=2))
if len(sys.argv)==1:
 stage()
else:
 assert sys.argv[1]=="freeze"
 # Do not restage or alter any preserved context. Recheck exact staged sources.
 ledger=json.loads((OUT/"source-ledger.json").read_bytes())
 for r in ledger["records"]:
  i=ident((OUT/r["copy"]).read_bytes())
  assert all(r[k]==v for k,v in i.items())
  assert ident(Path(r["origin"]).read_bytes())==i
 assert (OUT/"root-pre-freeze-reading.json").exists(),"Record the actual coauthor reading before freeze"
 put("execution-ledger.json",{"mathematical_programs":0,"received_helpers_executed":0,
  "metadata_successful_invocations":4,"metadata_failed_invocations":0,
  "operations":["uv fixed-tree OT/ST/P40 path selection","uv original problem identity/tree check",
   "uv prepare-and-freeze.py source staging","uv prepare-and-freeze.py freeze"],
  "immutable_source_GETs":3,"new_snapshot_GETs":0,"Forum_reads_or_posts":0,
  "repository_or_remote_writes":0,"old_sources_unchanged":True})
 objects=[{"path":str(p.relative_to(OUT)),**ident(p.read_bytes())} for p in sorted(OUT.rglob("*")) if p.is_file() and p!=OUT/"freeze.json"]
 main=next(x for x in objects if x["path"]=="actual-inverse-cost-of-the-sliced-odd-trial.md")
 put("freeze.json",{"schema":"STA-joint-author-freeze-v1","unit":"Ising 3.3.3",
  "authors":["/root","/root/transport_review"],"status":"AUTHOR_FROZEN_REQUIRES_COMPLETE_NONAUTHOR_REVIEW",
  "created_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
  "main":main,"source_count":12,"mathematical_programs":0,"new_independent_review_votes":0,
  "bound_count":len(objects),"packet_count":len(objects)+1,"objects":objects})
 print(json.dumps({"main":main,"freeze":ident((OUT/"freeze.json").read_bytes()),
  "packet_count":len(objects)+1,"bound_count":len(objects)},indent=2))
