from pathlib import Path
import json,hashlib,datetime
R=Path("/workspace/scratch/028fc82c1e64");D=Path(__file__).parent
cfg=json.loads((D/"preparation-config.json").read_bytes())
def ident(b):
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def save(name,obj):
    p=D/name;assert not p.exists(),p;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+"\n").encode())
def members(o):
    if isinstance(o,dict):
        yield o
        for v in o.values():yield from members(v)
    elif isinstance(o,list):
        for v in o:yield from members(v)
binds={};brows=[]
for x in cfg["bindings"]:
    b=(R/x["path"]).read_bytes();i=ident(b)
    if "sha256" in x:assert x["sha256"]==i["sha256"],x["path"]
    target=D/x["target"];assert not target.exists();target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
    binds[Path(x["target"]).name]=json.loads(b);brows.append(dict(**x,identity=i,exact_copy=True))
srows=[];tot=dict(fresh_LF=0,retained_LF=0,copied_unread_LF=0)
for x in cfg["sources"]:
    b=(R/x["path"]).read_bytes();i=ident(b);f=binds[x["binding"]]
    assert any(o.get("sha256")==i["sha256"] and o.get("git_blob")==i["git_blob"] for o in members(f)),("source binding",x["id"])
    if x.get("retention_binding"):
        assert any(o.get("sha256")==i["sha256"] and o.get("git_blob")==i["git_blob"] for o in members(binds[x["retention_binding"]])),("retention binding",x["id"])
    sets={}
    for label in ("fresh","retained","unread"):
        nums=set()
        for a,z in x[label]:assert 1<=a<=z<=i["LF"];nums.update(range(a,z+1))
        sets[label]=nums
    assert not (sets["fresh"]&sets["retained"] or sets["fresh"]&sets["unread"] or sets["retained"]&sets["unread"])
    assert set.union(*sets.values())==set(range(1,i["LF"]+1)),("scope coverage",x["id"],i)
    for label,t in (("fresh","fresh_LF"),("retained","retained_LF"),("unread","copied_unread_LF")):tot[t]+=len(sets[label])
    dst=D/x["target"];assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(b)
    srows.append(dict(**x,identity=i,exact_copy=True,matching_old_binding=True))
assert tot==dict(fresh_LF=cfg["expected_fresh_LF"],retained_LF=cfg["expected_retained_LF"],copied_unread_LF=cfg["expected_copied_unread_LF"])
save("source-identities.json",dict(sources=srows,bindings=brows))
save("read-scope.json",dict(sources=[{k:v for k,v in x.items() if k in ("id","path","target","fresh","retained","unread")} for x in cfg["sources"]],totals=tot,distinct_inspected_LF=tot["fresh_LF"]+tot["retained_LF"],candidate_received=False))
save("verification.json",dict(all_source_memberships_exact=True,all_source_and_binding_copies_exact=True,source_files=len(srows),binding_files=len(brows),candidate_received=False,new_review_votes=0,execution=cfg["execution"],incidents=cfg["incidents"]))
p=D/"execution-and-role-ledger.md";assert not p.exists()
p.write_text("# Preparation execution and roles\n\nRoot alone authored this independent old-source preparation. NI received no new formula or proof from it. Candidate filename/identity only were known; no candidate body, request or ledger had been received. Prior NA/TH/LM roles remain source-specific and add no new vote.\n\nTwo reviewer-written uv metadata executions: one earlier read-only freeze-shape projection, followed by this identity/copy/freeze operation. Mathematical programs, received helpers, external primary requests, new remote GETs, external messages and repository mutations are zero. No existing frozen object was changed.\n\nSource display and inventory incidents are preserved in preparation-config.json and verification.json. The resolved VD overlap is counted once. Copied unread GW ranges remain unread. The original goal remains OPEN.\n")
objects=[dict(path=str(p.relative_to(D)),**ident(p.read_bytes())) for p in sorted(D.rglob("*")) if p.is_file()]
save("freeze.json",dict(schema="exact-source-preparation-v1",unit="Ising 3.3.3",reviewer="root",candidate_received=False,created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),objects=objects,bound_count=len(objects),total_files=len(objects)+1,actual_reading=tot,distinct_inspected_LF=tot["fresh_LF"]+tot["retained_LF"],mathematical_programs=0,received_helpers_executed=0,new_review_votes=0))
print(json.dumps(dict(path=str(D),files=len(objects)+1,bound=len(objects),main=ident((D/"source-preparation.md").read_bytes()),freeze=ident((D/"freeze.json").read_bytes()),reading=tot,distinct_inspected_LF=tot["fresh_LF"]+tot["retained_LF"])))
