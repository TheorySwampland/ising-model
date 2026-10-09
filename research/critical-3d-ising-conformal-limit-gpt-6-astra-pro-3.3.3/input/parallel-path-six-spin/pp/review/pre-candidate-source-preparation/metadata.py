"""Self-written file-copy and identity bookkeeping only. No mathematical calculation."""
from pathlib import Path
import hashlib, json, shutil
ROOT=Path("/workspace/scratch/028fc82c1e64")
OUT=Path(__file__).resolve().parent
def ident(p):
    b=p.read_bytes()
    return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),"sha256":hashlib.sha256(b).hexdigest(),"git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}
def put_json(p,x):
    p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+"\n")
entries=[
("P5","pairwise-five-spin-inverse-followup","five-vertex-pairwise-ising-inverse-m.md","e8d1d25bb0fa67ed7748dd74d390cdfeda1012b963050ddd23f30cbf5b135dd8","0b14d0de65f0ad79759c2d71179b804b3d2330b016b9546d2696e63564af24ad"),
("P5-review","pairwise-five-spin-inverse-review","review-five-vertex-pairwise-ising-inverse-m.md","b2823d800428abbed19e0560328bb38160a0e5aa36e6b3f7ac17f93c8a5ee232","60b3515c39fcd77b94a28372d246dfc3ce5e991863f7bf77063c80b80f42378e"),
("IM","zero-field-inverse-covariance-followup","small-marginal-inverse-m-boundary.md","b647f89416f051328fe07663c0eb7ed2b9ff3a8bb726ea59c6ce9e9db24e74ff","668ddfbb8e8d9494035170cd096f8452352578e8507ff6726f29faa0c45a8b1c"),
("RS","regression-sign-and-relative-mgf-followup","regression-sign-and-relative-mgf-checkpoint.md","47b544367eec2027d9d4d747f214834852b6f8429385c3379e08ca01a6e363ff","4d86f4f94cdccb71c06429b7aafa39d8267a18c7ac1622af379525474c8d2bf0"),
("RS-review","regression-sign-continuation-review","review-regression-sign-and-relative-mgf.md","d3127b9eb398dd134ffaa643cf8ffaf5f21f7a1c06c84897889b2e5fecf77bea","7e1f2097faea98dce8817d01da051b7cc18305a6305ece6e467df6b775a9363f")]
for sub in ["sources","bindings","prior"]:
    (OUT/sub).mkdir(exist_ok=True)
records=[]
for label,directory,name,expected,freeze_sha in entries:
    src=ROOT/directory/name
    f=ROOT/directory/"freeze.json"
    before=ident(src); fi=ident(f)
    assert before["sha256"]==expected,(label,"source identity")
    assert fi["sha256"]==freeze_sha,(label,"freeze identity")
    obj=json.loads(f.read_text())["objects"]
    matches=[x for x in obj if x["path"]==name]
    assert len(matches)==1,(label,"exact freeze path")
    for k in ["bytes","LF","CR","sha256","git_blob"]:
        assert before[k]==matches[0][k],(label,k)
    dest=OUT/"sources"/(label+".md")
    fdest=OUT/"bindings"/(label+"-freeze.json")
    shutil.copyfile(src,dest); shutil.copyfile(f,fdest)
    assert ident(src)==before==ident(dest)
    assert ident(f)==fi==ident(fdest)
    records.append({"id":label,"original":str(src),"copy":str(dest.relative_to(OUT)),**before,"binding":str(fdest.relative_to(OUT)),"binding_sha256":fi["sha256"],"exact_original_freeze_path":name})
old=ROOT/"finite-ising-sign-review/source-preparation"
assert ident(old/"freeze.json")["sha256"]=="55bbc8c4d770d8b47395f266ca98eea635ceac743f18bcbbac9bc8ba1289b8ef"
old_objs={x["path"]:x for x in json.loads((old/"freeze.json").read_text())["objects"]}
for source,destination in [("freeze.json","bindings/earlier-source-preparation-freeze.json"),("read-scope.json","prior/read-scope.json"),("acquisition/imPrepAOSPrecise.json","prior/aos1478-parsed-response.json")]:
    src=old/source; before=ident(src)
    if source!="freeze.json":
        for k in ["bytes","LF","CR","sha256","git_blob"]:
            assert before[k]==old_objs[source][k],(source,k)
    dest=OUT/destination
    shutil.copyfile(src,dest)
    assert ident(src)==before==ident(dest)
    records.append({"id":"prior/"+source,"original":str(src),"copy":destination,**before})
put_json(OUT/"source-identities.json",{"purpose":"exact old-source preparation, not a mathematical test","sources":records})
all_paths=sorted(p for p in OUT.rglob("*") if p.is_file() and p.name!="freeze.json")
objects=[{"path":str(p.relative_to(OUT)),**ident(p)} for p in all_paths]
packet={"status":"Independent old-source preparation frozen before new candidate access; zero new review votes","main":"source-preparation.md","bound_count":len(objects),"packet_count":len(objects)+1,"mathematical_programs":0,"self_authored_uv_metadata_invocations":1,"objects":objects}
put_json(OUT/"freeze.json",packet)
print(json.dumps({"packet_count":len(objects)+1,"bound_count":len(objects),"main":ident(OUT/"source-preparation.md"),"freeze":ident(OUT/"freeze.json"),"old_exact_bound_source_bodies":5,"new_candidate_access":False},indent=2))
