"""Reviewer-written byte bookkeeping only. Does not import/execute any copied helper."""
from pathlib import Path
import hashlib,json,shutil,sys
ROOT=Path("/workspace/scratch/028fc82c1e64")
OUT=Path(__file__).resolve().parent
def ident(p):
 b=p.read_bytes()
 return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),"sha256":hashlib.sha256(b).hexdigest(),"git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}
def dump(p,d):
 p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def verify(src,expected):
 f=src/"freeze.json"
 assert ident(f)["sha256"]==expected
 j=json.loads(f.read_text());rows=j["objects"]
 actual={str(p.relative_to(src)) for p in src.rglob("*") if p.is_file()}
 assert actual=={r["path"] for r in rows}|{"freeze.json"}
 for row in rows:
  current=ident(src/row["path"])
  for k in current: assert current[k]==row[k],(src,row["path"],k)
 return {"path":str(src),"bound":len(rows),"files":len(actual),"freeze":ident(f)}
pairs=[
("six-spin-ising-inverse-followup","author-packet","878b025817e74256c3014f5dc3c7b46f41bf8fcd91089cca9f117a866d5de207"),
("finite-ising-inverse-continuation-review/source-preparation","pre-candidate-source-preparation","cc825914964d590019a554e4fbe5eb91e2cb39066b733852a721fbcc0926b02b")]
state=[]
for original,destination,expected in pairs:
 src=ROOT/original;record=verify(src,expected)
 if sys.argv[1]=="prepare":
  assert not (OUT/destination).exists()
  shutil.copytree(src,OUT/destination)
 copy=verify(OUT/destination,expected)
 for p in src.rglob("*"):
  if p.is_file(): assert p.read_bytes()==(OUT/destination/p.relative_to(src)).read_bytes()
 state.append({**record,"copy":destination,"unchanged":True})
main=ROOT/"six-spin-ising-inverse-followup/parallel-path-ising-and-six-spin-sign-boundary.md"
assert ident(main)["sha256"]=="179a4f2fe64b1b57d468c129281b24443f84696c6f85bb5f5cd226668fd49538"
for row in json.loads((ROOT/"six-spin-ising-inverse-followup/source-identities.json").read_text())["objects"]:
 original=Path(row["original"]);copied=ROOT/"six-spin-ising-inverse-followup"/row["copy"]
 for k,v in ident(original).items():assert row[k]==v,(row["copy"],k)
 assert original.read_bytes()==copied.read_bytes()
if sys.argv[1]=="prepare":
 dump(OUT/"identity-evidence.json",{"status":"all exact original author/preparation identities verified and copied unchanged","packets":state,"author_main":ident(main),"author_source_copies_verified":11,"review_math_programs":0,"review_uv_metadata_invocations_at_this_stage":1,"received_helper_executions":0})
 print(json.dumps({"verified_packets":state,"copied_files":sum(x["files"] for x in state)},indent=2))
elif sys.argv[1]=="freeze":
 objects=[{"path":str(p.relative_to(OUT)),**ident(p)} for p in sorted(OUT.rglob("*")) if p.is_file() and p!=OUT/"freeze.json"]
 dump(OUT/"freeze.json",{"status":"Complete nonauthor review PASS; zero mandatory corrections","main":"review-parallel-path-ising-and-six-spin-sign-boundary.md","objects":objects,"packet_count":len(objects)+1,"bound_count":len(objects),"review_math_programs":0,"review_uv_metadata_invocations":2,"received_helper_executions":0})
 print(json.dumps({"packet_count":len(objects)+1,"bound_count":len(objects),"main":ident(OUT/"review-parallel-path-ising-and-six-spin-sign-boundary.md"),"freeze":ident(OUT/"freeze.json"),"original_packets_unchanged":True},indent=2))
else: raise ValueError("prepare or freeze only")
