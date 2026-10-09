"""Self-written exact-text intake metadata. Does not execute archived helpers."""
from pathlib import Path
import json,hashlib,datetime
BASE=Path("/workspace/scratch/028fc82c1e64")
OUT=BASE/"own113-nonlocal-compression-intake"
assert not (OUT/"freeze.json").exists()
def ident(b):
 return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),sha256=hashlib.sha256(b).hexdigest(),
  git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def put(path,o):
 p=OUT/path;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+"\n")
sp=BASE/"space-root-moments-cas-parent-2.json";sb=sp.read_bytes();sn=json.loads(sb)
ref="26cf718ba10c3d7a97f0281d861892d960b69654";tree="9cf8e96b7b56bc36bdf8d0a7d9349766cc82cef3"
assert sn["head"]==ref and sn["tree"]["sha"]==tree and sn["tree"]["truncated"] is False
rows={r["path"]:r for r in sn["tree"]["tree"]}
U="research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/"
specs=[("main","work/nonlocal-compression-and-odd-even-deficit.md"),
 ("review","work/review-nonlocal-compression-and-odd-even-deficit.md"),
 ("report","output/continuation-nonlocal-compression-2026-10-09.md"),
 ("audit","input/nonlocal-compression-source-audit.md"),
 ("originals","input/nonlocal-compression-intake/frozen-manuscripts.json")]
ids=[]
for key,path in specs:
 response=json.loads((OUT/"responses"/(key+".json")).read_bytes())
 sc=response["structuredContent"];b=sc["content"].encode()
 p=OUT/"sources"/path;i=ident(b);r=rows[U+path]
 assert p.read_bytes()==b and r["sha"]==i["git_blob"]==sc["sha"] and r["size"]==i["bytes"]
 ids.append({"key":key,"path":U+path,"copy":"sources/"+path,**i,
  "read_scope":"complete canonical semantic text" if key!="originals" else "archive structure and every original string identity; metadata bodies/helpers not semantic full read",
  "tree_row":r})
d=json.loads((OUT/"sources"/specs[-1][1]).read_bytes());orig={}
for o in d["objects"]:
 b=o["content"].encode();i=ident(b)
 for k in ("bytes","LF","sha256"):assert i[k]==o[k],(o["key"],k)
 assert i["git_blob"]==o["blob_sha"]
 p=OUT/"originals"/(o["key"]+(".json" if "metadata" in o["key"] else ".md"))
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 orig[o["key"]]={"path":str(p.relative_to(OUT)),**i}
maps=[]
for key,path,okey in [("main",specs[0][1],"OC113_main"),("review",specs[1][1],"OC113_review")]:
 b=(OUT/"sources"/path).read_bytes();ls=b.splitlines(keepends=True)
 assert ls[2].startswith(b"Publication navigation: ") and ls[3]==b"\n"
 restored=b"".join(ls[:2]+ls[4:])
 assert restored==(OUT/orig[okey]["path"]).read_bytes()
 maps.append({"canonical":path,"original":orig[okey],"removed_LF":[3,4],
  "removed_UTF8":b"".join(ls[2:4]).decode(),"restored":ident(restored),
  "all_other_bytes_equal":True})
put("source-identities.json",{"fixed_ref":ref,"true_tree":tree,"snapshot":str(sp),
 "snapshot_identity":ident(sb),"snapshot_new_GET":False,"records":ids})
put("originals-and-mapping.json",{"originals":orig,"canonical_inverse":maps,
 "archive_helpers":"Preserved inert in original archive; not executed or treated as proof."})
read_lf=sum(i["LF"] for i in ids if i["key"]!="originals")
put("execution-and-reading.json",{"reader":"/root/transport_review","fresh_complete_canonical_LF":read_lf,
 "source_counts":{i["key"]:i["LF"] for i in ids},"immutable_file_GETs":5,
 "metadata_successes":3,"metadata_failures":0,"mathematical_programs":0,
 "received_helpers_executed":0,"new_review_votes":0,"Forum_body_reads":0,"external_posts":0,
 "repository_or_remote_writes":0,
 "other_read_scope":"Complete own PCC18/HSA/BAC memo reread; another agent's CGP intake read only for navigation, not inherited mathematical main/review reading.",
 "roles":"AH/RH, OQ/FF/KR author and NC/NQ/SO/BW reviewer. No NLC proof contribution or additional review."})
objs=[{"path":str(p.relative_to(OUT)),**ident(p.read_bytes())} for p in sorted(OUT.rglob("*")) if p.is_file() and p!=OUT/"freeze.json"]
main=next(i for i in objs if i["path"]=="intake.md")
put("freeze.json",{"schema":"own113-NLC-bounded-readonly-intake-v1","unit":"Ising 3.3.3",
 "created_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "fixed_ref":ref,"true_tree":tree,"new_review_votes":0,"mathematical_programs":0,
 "main":main,"bound_count":len(objs),"packet_count":len(objs)+1,"objects":objs})
print(json.dumps({"main":main,"freeze":ident((OUT/"freeze.json").read_bytes()),
 "packet_count":len(objs)+1,"bound_count":len(objs),"fresh_complete_canonical_LF":read_lf},indent=2))
