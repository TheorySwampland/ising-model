from pathlib import Path
import hashlib,json,shutil
root=Path(__file__).resolve().parent
base=root.parents[1]
def ident(p):
 b=p.read_bytes()
 return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),"sha256":hashlib.sha256(b).hexdigest(),"git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}
def walk(x):
 if isinstance(x,dict):
  yield x
  for v in x.values(): yield from walk(v)
 elif isinstance(x,list):
  for v in x: yield from walk(v)
sources=[
("AR","averaged-current-return-followup/short-source-switching-and-gaussian-return.md","averaged-current-return-followup/freeze.json","short-source-switching-and-gaussian-return.md"),
("AR-review","averaged-current-return-review/review-short-source-switching-and-gaussian-return.md","averaged-current-return-review/freeze.json","review-short-source-switching-and-gaussian-return.md"),
("GI","ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md",None,None),
("GI-review","ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-growing-window-pair-source-iic.md",None,None)]
for key in ("CT","CT-review","GW","GW-review","FE","FE-review","ID","ID-review"):
 sources.append((key,"iic-source-review/source-preparation/sources/"+key+".md","iic-source-review/source-preparation/freeze.json","sources/"+key+".md"))
for key in ("WS","WS-review"):
 sources.append((key,"full-target-linear-ui-review/source-preparation/sources/"+key+".md","full-target-linear-ui-review/source-preparation/freeze.json","sources/"+key+".md"))
for key in ("RP","RP-review"):
 sources.append((key,"peer335-batch31-intake/sources/"+key+".md","peer335-batch31-intake/freeze.json","sources/"+key+".md"))
expect={"GI":"ff8fcd45dc523acdc4581e2adb498ae5eb9e6d551aece1de61c13374e69c0a3c","GI-review":"9a4d4c7ea645f4ecc56a68f328878232dba9c720266673ed4d4b97cc4ce9f237"}
snapshot_path=base/"log-spatial-budgets-cas-parent-1.json"
snapshot=json.loads(snapshot_path.read_text())
assert snapshot["head"]=="601aac3804579cd5739063b1ae66197deb2ac26f"
assert snapshot["commit"]["tree"]["sha"]=="cc1c453cd96365d09a5db6885e413c944f98df72"
rows=[]
before={}
for key,src,freeze,bound_path in sources:
 p=base/src; d=ident(p); before[src]=d
 binding={}
 if freeze:
  matches=[r for r in walk(json.loads((base/freeze).read_text())) if r.get("path")==bound_path and "sha256" in r]
  assert matches,(key,"missing freeze row")
  assert any(r["sha256"]==d["sha256"] and r.get("git_blob")==d["git_blob"] for r in matches),(key,"identity mismatch")
  binding={"original_freeze":freeze,"bound_path":bound_path,"exact_match":True}
 else:
  assert d["sha256"]==expect[key]
  path=src.removeprefix("ising-model/")
  matches=[r for r in walk(snapshot) if r.get("path")==path and r.get("type")=="blob"]
  assert matches and all(r["sha"]==d["git_blob"] for r in matches)
  binding={"fixed_ref":snapshot["head"],"true_tree":snapshot["commit"]["tree"]["sha"],"repo_path":path,"tree_entry":matches[0],"fresh_remote_GET":False,"basis":"reused root-supplied exact snapshot plus local byte identity"}
 dst=root/"sources"/(key+".md");dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
 assert ident(dst)==d
 rows.append({"key":key,"path":str(dst.relative_to(root)),"copied_from":src,**d,"binding":binding})
bindings=[
("AR-author-freeze.json","averaged-current-return-followup/freeze.json"),
("AR-review-freeze.json","averaged-current-return-review/freeze.json"),
("AR-reading-correction.md","averaged-current-return-postfreeze-reading-correction/reading-and-handoff-correction.md"),
("AR-reading-correction-freeze.json","averaged-current-return-postfreeze-reading-correction/freeze.json"),
("prior-IIC-preparation-freeze.json","iic-source-review/source-preparation/freeze.json"),
("prior-IIC-source-identities.json","iic-source-review/source-preparation/source-identities.json"),
("prior-IIC-read-scope.json","iic-source-review/source-preparation/read-scope.json"),
("peer335-intake-freeze.json","peer335-batch31-intake/freeze.json"),
("peer335-source-identities.json","peer335-batch31-intake/source-identities.json"),
("prior-FUI-preparation-freeze.json","full-target-linear-ui-review/source-preparation/freeze.json"),
("prior-FUI-source-identities.json","full-target-linear-ui-review/source-preparation/source-identities-and-reading.json")]
br=[]
for name,src in bindings:
 p=base/src;d=ident(p);before[src]=d
 dst=root/"bindings"/name;dst.parent.mkdir(exist_ok=True);shutil.copyfile(p,dst)
 assert ident(dst)==d
 br.append({"path":str(dst.relative_to(root)),"copied_from":src,**d})
manifest={"status":"old-source preparation before candidate access","sources":rows,"bindings":br,"snapshot":{"original_path":str(snapshot_path),"identity":ident(snapshot_path),"fresh_remote_GET":False},"new_primary_open":1,"mathematical_programs":0,"received_helpers_executed":0,"candidate_read":False}
(root/"source-identities.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
for src,d in before.items(): assert ident(base/src)==d,(src,"changed")
objects=[{"path":str(p.relative_to(root)),**ident(p)} for p in sorted(root.rglob("*")) if p.is_file() and p!=root/"freeze.json"]
f={"schema":"independent-IIC-root-mass-old-source-preparation-v1","status":"FROZEN BEFORE NEW CANDIDATE ACCESS","preparer":"new_unit_intake","date_utc":"2026-10-09","packet_count":len(objects)+1,"bound_count":len(objects),"original_source_files":len(rows),"main":"source-preparation.md","fresh_full_repo_LF":2173,"fresh_selected_repo_LF":656,"retained_complete_repo_LF":760,"new_primary_selected_renderer_lines":80,"new_review_votes":0,"mathematical_programs":0,"metadata_invocations":1,"received_helpers_executed":0,"all_original_sources_unchanged":True,"objects":objects}
(root/"freeze.json").write_text(json.dumps(f,ensure_ascii=False,indent=2)+"\n")
for row in objects:
 assert ident(root/row["path"])=={k:v for k,v in row.items() if k!="path"}
print(json.dumps({"packet_count":len(objects)+1,"bound_count":len(objects),"main":ident(root/"source-preparation.md"),"freeze":ident(root/"freeze.json"),"source_count":len(rows),"candidate_read":False,"all_original_sources_unchanged":True},indent=2))

