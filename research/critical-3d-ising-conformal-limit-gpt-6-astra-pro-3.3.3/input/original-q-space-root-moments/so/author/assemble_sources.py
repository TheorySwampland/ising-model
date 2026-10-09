"""SO metadata only: immutable byte copies, hashes, bounded path checks."""
from pathlib import Path
import hashlib, json

BASE = Path("/workspace/scratch/028fc82c1e64")
HERE = Path(__file__).resolve().parent
DEST = HERE / "sources"
DEST.mkdir(exist_ok=True)

def ident(data):
    return dict(bytes=len(data), LF=data.count(b"\n"), CR=data.count(b"\r"),
        sha256=hashlib.sha256(data).hexdigest(),
        git_blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest())

def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n")

def check(data, expected):
    got = ident(data)
    for key in ("bytes", "LF", "CR", "sha256", "git_blob"):
        if key in expected:
            assert got[key] == expected[key], (key, got[key], expected[key])
    return got

def frozen_row(packet, path):
    obj=json.loads((BASE/packet/"freeze.json").read_text())
    rows=obj["objects"]
    return next(x for x in rows if x["path"]==path)

records=[]
local_specs=[
 ("OQ","core-tail-followup","original-query-occupation-and-polynomial-core-cost.md","fresh complete",192),
 ("OQ-review","original-q-occupation-continuation-review","review-original-query-occupation-and-polynomial-core-cost.md","retained complete; own previous review",165),
 ("WS","core-tail-followup","sources/WS.md","fresh complete",210),
 ("WS-review","core-tail-followup","sources/WS-review.md","retained complete",104),
 ("FF","core-tail-followup","sources/FF.md","retained complete",230),
 ("FF-review","core-tail-followup","sources/FF-review.md","retained complete",145),
 ("HSA","peer334-batch29-root-intake","sources/hit-source-anchor-payment-batch29.md","fresh complete",309),
 ("HSA-review","peer334-batch29-root-intake","sources/review-hit-source-anchor-payment-batch29.md","fresh complete",252),
 ("HSA-root-intake","peer334-batch29-root-intake","intake.md","fresh complete; report scope only",101),
]
for key,packet,path,scope,nlf in local_specs:
    src=BASE/packet/path
    data=src.read_bytes()
    got=check(data,frozen_row(packet,path))
    assert got["LF"]==nlf
    dst=DEST/(key+".md")
    assert not dst.exists()
    dst.write_bytes(data)
    records.append(dict(key=key,path=str(dst.relative_to(HERE)),original_path=str(src),
        binding_freeze=str(BASE/packet/"freeze.json"),scope=scope,**got))

snapshot=json.loads((BASE/"native-occupation-preparation-parent.json").read_text())
ref="0c683707cc4ddedc252f4b73759ff85fe62d47ea"
tree_sha="342757e594dde964e718c40c7554448fdde22eb5"
assert snapshot["head"]==ref and snapshot["commit"]["sha"]==ref
assert snapshot["commit"]["tree"]["sha"]==tree_sha and snapshot["tree"]["sha"]==tree_sha
assert snapshot["tree"].get("truncated",False) is False
rows={r["path"]:r for r in snapshot["tree"]["tree"]}
prefix="research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/"
remote_specs=[
 ("BAC","branch-root-amplitude-compression-batch30.md","work/",350),
 ("BAC-review","review-branch-root-amplitude-compression-batch30.md","work/",251),
 ("BAC-ledger-v2","branch-root-amplitude-compression-sources-batch30.json","input/",172),
 ("BAC-revision","branch-root-amplitude-compression-versions-batch30.json","input/",63),
]
bindings=[]
for key,name,folder,nlf in remote_specs:
    response=HERE/"bac-intake"/(name+".response.json")
    payload=json.loads(response.read_text())
    assert payload["ref"]==ref
    result=payload.get("response",payload.get("result"))
    assert not result.get("isError",False)
    body=result["structuredContent"]["content"].encode()
    path=prefix+folder+name
    got=ident(body)
    assert got["git_blob"]==rows[path]["sha"]==result["structuredContent"]["sha"]
    assert got["bytes"]==rows[path]["size"] and got["LF"]==nlf
    dst=DEST/(key+(".json" if name.endswith(".json") else ".md"))
    assert not dst.exists()
    dst.write_bytes(body)
    records.append(dict(key=key,path=str(dst.relative_to(HERE)),fixed_ref=ref,
       repository_path=path,actual_acquisition="immutable GitHub fetch_file GET",
       response_path=str(response.relative_to(HERE)),scope="fresh complete",**got))
    bindings.append(rows[path])

revision=json.loads((DEST/"BAC-revision.json").read_text())
v2=(DEST/"BAC-ledger-v2.json").read_text()
check(v2.encode(),revision["ledger_v2"])
v1=v2
for change in revision["changes"]:
    # These exact text strings contain no JSON escape characters.
    assert v1.count(change["new"])==1
    v1=v1.replace(change["new"],change["old"])
v1data=v1.encode()
got=check(v1data,revision["ledger_v1"])
path=prefix+"input/branch-root-amplitude-compression-sources-batch30-v1.json"
assert rows[path]["sha"]==got["git_blob"] and rows[path]["size"]==got["bytes"]
(DEST/"BAC-ledger-v1.reconstructed.json").write_bytes(v1data)
records.append(dict(key="BAC-ledger-v1-reconstructed",path="sources/BAC-ledger-v1.reconstructed.json",
    scope="metadata-only inverse of the two provenance corrections; no independent fresh full read",
    actual_acquisition="reconstructed locally; not an additional GET",fixed_ref=ref,
    repository_path=path,**got))
bindings.append(rows[path])
dump(HERE/"snapshot-path-bindings.json",dict(
    snapshot_source=str(BASE/"native-occupation-preparation-parent.json"),
    snapshot_identity=ident((BASE/"native-occupation-preparation-parent.json").read_bytes()),
    acquisition="root supplied snapshot, not a new commit/tree GET by this agent",
    fixed_ref=ref,true_tree=tree_sha,tree_truncated=False,
    tree_entries=len(rows),bound_paths=bindings))
dump(HERE/"sources-and-read-scope.json",dict(
    schema="SO-source-scope-v1",unit="Ising 3.3.3",author="/root/new_unit_intake",
    fresh_source_LF=sum(r["LF"] for r in records if r["scope"].startswith("fresh")),
    sources=records,remote_file_GETs=4,mathematical_programs=0,
    ancestor_new_review_votes=0,DRC_RCF_full_proofs="not freshly read; not SO proof premises"))
assert sum(r["LF"] for r in records if r["scope"].startswith("fresh"))==1900
receipt=dict(operation="metadata source assembly",status="completed",
    actual_invocation="uv run --no-project python original-q-spatial-occupation-followup/assemble_sources.py",
    source_objects=len(records),remote_file_GETs=4,mathematical_programs=0,
    received_helpers_run=0,old_objects_modified=False,source_fullread_LF=1900)
dump(HERE/"source-assembly-receipt.json",receipt)
print(json.dumps(receipt))
