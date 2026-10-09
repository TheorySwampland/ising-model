from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
base=root.parent
def ident(p):
 b=p.read_bytes()
 return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),"sha256":hashlib.sha256(b).hexdigest(),"git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}
packets=[("iic-root-mass-followup","author-packet","0fff299cd63be34adb39c9f212f8e75b10830a082efa458a99cf0d3b248c343b",22),("iic-root-mass-review/source-preparation","independent-source-preparation","e34cfb1747370f861fc95dc54ac95aa2d631db67eb97f600499820f4bd474d83",34)]
preserved=[]
for src,dst,sha,count in packets:
 p=base/src
 assert ident(p/"freeze.json")["sha256"]==sha
 f=json.loads((p/"freeze.json").read_text())
 objects=f["objects"];paths={r["path"] for r in objects}|{"freeze.json"}
 assert paths=={str(q.relative_to(p)) for q in p.rglob("*") if q.is_file()} and len(paths)==count
 for row in objects:
  got=ident(p/row["path"])
  assert all(got[k]==row[k] for k in got),(src,row["path"])
 assert paths=={str(q.relative_to(root/dst)) for q in (root/dst).rglob("*") if q.is_file()}
 for path in paths:
  assert (p/path).read_bytes()==(root/dst/path).read_bytes(),path
 preserved.append({"original":src,"copy":dst,"files":count,"bound":len(objects),"freeze":ident(p/"freeze.json"),"unchanged":True})
objects=[{"path":str(p.relative_to(root)),**ident(p)} for p in sorted(root.rglob("*")) if p.is_file() and p!=root/"freeze.json"]
f={"schema":"complete-GM-nonauthor-review-v1","status":"PASS; zero mandatory corrections","reviewer":"new_unit_intake","date_utc":"2026-10-09","main":"review-gaussian-root-mass-in-the-original-current-iic.md","packet_count":len(objects)+1,"bound_count":len(objects),"candidate_review_votes":1,"ancestor_review_votes":0,"mathematical_programs":0,"received_helpers_executed":0,"reviewer_metadata_invocations":2,"preserved_packets":preserved,"objects":objects}
(root/"freeze.json").write_text(json.dumps(f,ensure_ascii=False,indent=2)+"\n")
for row in objects: assert ident(root/row["path"])=={k:v for k,v in row.items() if k!="path"}
print(json.dumps({"packet_count":len(objects)+1,"bound_count":len(objects),"main":ident(root/f["main"]),"freeze":ident(root/"freeze.json"),"original_author_unchanged":True,"original_preparation_unchanged":True,"mathematical_programs":0,"metadata_invocations":2},indent=2))

