"""Author-written metadata only. No numerical mathematics or external writes."""
from pathlib import Path
import json, hashlib

P = Path(__file__).resolve().parent
BASE = P.parent
def ident(b):
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def readj(p):
    return json.loads(p.read_bytes())
def writej(p,o):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+"\n")
def copy(p,q):
    q.parent.mkdir(parents=True,exist_ok=True)
    q.write_bytes(p.read_bytes())
def check(b,row):
    got=ident(b)
    for k in ("bytes","LF","CR","sha256","git_blob"):
        if k in row:
            assert got[k]==row[k],(k,got[k],row[k])
    return got
def span(rs):
    return set(i for a,b in rs for i in range(a,b+1))

oq=BASE/"core-tail-followup"
prep=BASE/"proper-q-spatial-tail-review/source-preparation"
oqfreeze=readj(oq/"freeze.json")
oqmap={r["path"]:r for r in oqfreeze["objects"]}
oqscope=readj(oq/"sources-and-scope.json")
oldbylabel={r["label"]:r for r in oqscope["objects"]}
pscope=readj(prep/"source-identities-and-reading.json")
pmap={r["path"]:r for r in pscope["sources"]}
bindings = {
 "OQ-author-freeze.json":oq/"freeze.json",
 "OQ-source-scope.json":oq/"sources-and-scope.json",
 "OQ-review-freeze.json":BASE/"original-q-occupation-continuation-review/freeze.json",
 "SO-preparation-freeze.json":prep/"freeze.json",
 "SO-preparation-identities.json":prep/"source-identities-and-reading.json",
 "SD-author-freeze.json":prep/"bindings/SD-author-freeze.json",
}
for name,original in bindings.items():
    copy(original,P/"bindings"/name)
sources=[]
specs=[
 ("OQ",oq/"original-query-occupation-and-polynomial-core-cost.md",[],[[1,192]],
  oqmap["original-query-occupation-and-polynomial-core-cost.md"]),
 ("OQ-review",BASE/"original-q-occupation-continuation-review/review-original-query-occupation-and-polynomial-core-cost.md",[],[[1,165]],None),
]
fresh={"OE":[[1,297]],"LCN":[[110,159]],"FRA":[[1,120]]}
retained={"NS":266,"NS-review":173,"FRA":207,"FRA-review":123,"WS":210,"WS-review":104,"FF":230,"FF-review":145}
for name in ("NS","NS-review","OE","LCN","FRA","FRA-review","WS","WS-review","FF","FF-review"):
    specs.append((name,oq/"sources"/(name+".md"),fresh.get(name,[]),
                  [[1,retained[name]]] if name in retained else [],
                  oqmap["sources/"+name+".md"]))
orfreeze=readj(bindings["OQ-review-freeze.json"])
specs[1]=(*specs[1][:-1],next(r for r in orfreeze["objects"] if r["path"]=="review-original-query-occupation-and-polynomial-core-cost.md"))
for name,rs in {
    "GW":[[76,194]],"GW-review":[[43,80]],
    "CT":[[1,139],[182,214]],"CT-review":[[58,85]],
}.items():
    specs.append((name,prep/"sources"/(name+".md"),rs,[],pmap["sources/"+name+".md"]))
sdmap={r["path"]:r for r in readj(bindings["SD-author-freeze.json"])["objects"]}
for name,orig,fr,rr,row in specs:
    b=orig.read_bytes()
    meta=check(b,row)
    if name in ("GW","GW-review","CT","CT-review"):
        check(b,sdmap["sources/"+name+".md"])
    copy(orig,P/"sources"/(name+".md"))
    for ran in fr+rr:
        assert 1<=ran[0]<=ran[1]<=meta["LF"]
    src=dict(label=name,path="sources/"+name+".md",original_path=str(orig),**meta,
             fresh_ranges=fr,retained_ranges=rr,
             fresh_LF=len(span(fr)),retained_disjoint_LF=len(span(rr)-span(fr)))
    if name in oldbylabel:
        src["inherited_remote_binding"]={
            "fixed_ref":oqscope["fixed_ref"],"true_tree":oqscope["true_tree"],
            "matches":oldbylabel[name].get("remote_same_blob_matches",[])}
    src["binding"] = ("bindings/SD-author-freeze.json" if name in ("GW","GW-review","CT","CT-review")
                      else "bindings/OQ-review-freeze.json" if name=="OQ-review"
                      else "bindings/OQ-author-freeze.json")
    sources.append(src)

snap_path=BASE/"near-complete-posterior-upload-parent.json"
snap=readj(snap_path)
ref="5529b376b2298f489d2c5f0fec5fdd0cb1dcb665"
tree="2c28e1be622da361be74f93caf60731efd8a400f"
assert snap["head"]==snap["commit"]["sha"]==ref
assert snap["commit"]["tree"]["sha"]==tree
treebody=snap["tree"]
assert treebody["truncated"] is False
leaves={r["path"]:r for r in treebody["tree"] if r["type"]=="blob"}
rawpins={
 "PCC":("ec701829e131a2736557b91cc12f170f2bcd27cd535d93ea43e49501a10a8265","be0d54a86ae5b9b54fa1bfdb08b4fb0ab469250d",34472,382),
 "PCC-review":("0844efaf6a724ad66ee7d7ae91e522e9a6b7293e14c053fa0f707e09999eda45","de3343edc7ae3b6e72f1ca0a05be9ed859282d26",21678,135),
}
selected=[]
maps=[]
for name,lf in (("PCC",384),("PCC-review",137),("PCC-report",127)):
    response=P/"own110-intake"/(name+".response.json")
    obj=readj(response); out=obj["result"]["structuredContent"]
    assert obj["ref"]==ref
    body=out["content"].encode()
    meta=ident(body); assert meta["LF"]==lf
    leaf=leaves[obj["path"]]
    assert leaf["sha"]==out["sha"]==meta["git_blob"]
    assert leaf["size"]==len(body)
    (P/"sources"/(name+".md")).write_bytes(body)
    sources.append(dict(label=name,path="sources/"+name+".md",
                        original_path=out["display_url"],**meta,
                        fresh_ranges=[[1,lf]],retained_ranges=[],fresh_LF=lf,
                        retained_disjoint_LF=0,
                        fixed_ref=ref,true_tree=tree,repository_path=obj["path"],
                        acquisition_response=str(response.relative_to(P))))
    selected.append(leaf)
    if name in rawpins:
        lines=body.splitlines(keepends=True)
        assert lines[2].startswith(b"Publication navigation:") and lines[3]==b"\n"
        raw=b"".join(lines[:2]+lines[4:])
        sha,blob,size,nlf=rawpins[name]
        rawmeta=check(raw,dict(sha256=sha,git_blob=blob,bytes=size,LF=nlf,CR=0))
        rawpath="own110-intake/"+name+".raw.md"
        (P/rawpath).write_bytes(raw)
        maps.append(dict(canonical="sources/"+name+".md",raw=rawpath,
                         removed_canonical_LF=[3,4],body_otherwise_identical=True,**rawmeta))
writej(P/"own110-intake/canonical-raw-mapping.json",maps)
writej(P/"own110-intake/fixed-snapshot-binding.json",
       dict(fixed_ref=ref,true_tree=tree,snapshot_original_path=str(snap_path),
            snapshot_identity=ident(snap_path.read_bytes()),truncated=False,
            commit=snap["commit"],selected_leaves=selected,
            semantics="Root acquired actual snapshot; this author independently checks metadata and three own immutable GET bodies."))
freshn=sum(r["fresh_LF"] for r in sources)
retn=sum(r["retained_disjoint_LF"] for r in sources)
freshfull=sum(r["fresh_LF"] for r in sources if r["fresh_ranges"]==[[1,r["LF"]]])
assert (freshn,retn,freshfull)==(1472,1695,945),(freshn,retn,freshfull)
manifest=dict(schema="RM-author-source-identities-and-reading-v1",sources=sources,
              copied_source_count=len(sources),fresh_complete_LF=freshfull,
              fresh_selected_LF=freshn-freshfull,fresh_total_LF=freshn,
              retained_disjoint_LF=retn,distinct_local_source_read_LF=freshn+retn,
              external_primary_selected_web_lines=58,
              external_primary_scope="See primary-reading.md; not copied or counted as repository LF.",
              independent_review_votes=0,mathematical_programs=0,
              old_binding_manifests_are_metadata_not_new_math_reading=True)
writej(P/"source-identities-and-reading.json",manifest)
writej(P/"metadata-execution.json",
       dict(schema="RM-metadata-execution-v1",metadata_successful_invocations=1,
            metadata_failed_invocations=0,
            commands=["uv run --no-project python proper-q-root-moment-followup/assemble-metadata.py"],
            mathematical_programs=0,received_helpers_executed=0,
            immutable_GitHub_GETs=3,primary_web_operations=4,
            old_files_modified=False,repository_remote_mutations=False))
print(json.dumps(dict(status="metadata assembly PASS",source_count=len(sources),
                      fresh_LF=freshn,retained_disjoint_LF=retn,
                      exact_canonical_raw_maps=len(maps),mathematical_programs=0)))
