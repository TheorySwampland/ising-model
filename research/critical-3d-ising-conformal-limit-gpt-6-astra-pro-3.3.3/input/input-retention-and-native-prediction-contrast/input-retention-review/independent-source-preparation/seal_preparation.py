"""Self-written metadata only. Does not execute received programs or mathematics."""
from pathlib import Path
import hashlib
import json
import shutil

B = Path("/workspace/scratch/028fc82c1e64")
D = Path(__file__).resolve().parent
assert D == B / "input-retained-mark-review/source-preparation"
assert not (D / "freeze.json").exists()

def identity(p):
    b = p.read_bytes()
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest())

def dump(p, o):
    p.write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n")

def lines(rs):
    return {i for a,b in rs for i in range(a,b+1)}

def runs(ss):
    out=[]
    for i in sorted(ss):
        if out and out[-1][1]+1 == i:
            out[-1][1]=i
        else:
            out.append([i,i])
    return out

P = "input-image-record-interface-followup/source-preparation/sources/"
S = "selected-sector-retained-mask-followup/source-preparation/sources/"
# label, original relative path, expected SHA256, fresh lines, previously read lines.
cfg = [
("SQE",P+"SQE.md","3d599e24471ce081ef622a6161de8bbb4ced338d09e5328cf2fdc6771ac2b9ca",[[1,145]],[[1,145]]),
("SQE-review",P+"SQE-review.md","544f1e6a919cb66d50780b83bd5951d6833d76c585fddebc1d7fc219820f90c5",[],[[1,84]]),
("IRI","input-image-record-interface-followup/whole-record-gaussian-scale-transfer.md","d016f836cd4dc9040cb3461dcbfa4c7dab86375dc50fe29ca5f8420e5a3e24be",[[1,184]],[[1,184]]),
("IRI-review","input-image-record-interface-continuation-review/review-whole-record-gaussian-scale-transfer.md","8a2780c6f9284b663c434feea200d127d3099fc7f09c4086cb75765ad7d412f8",[[1,87]],[]),
("SRP-v2","selected-sector-retained-mask-followup-v2/selected-scale-high-correlation-and-retained-prefixes.md","fe5ba59ca9f0edf222fc49cd1592d8f3103750f5a209ac450d0a7b5ae492011e",[[1,214]],[]),
("SRP-review","selected-sector-retained-mask-continuation-review/review-selected-scale-high-correlation-and-retained-prefixes.md","ddcbf8865b0bdd3a76a48aaed6c2dc82cf5a0627e75429caa84aa90a18742314",[[1,124]],[]),
("HC",S+"HC.md","2b9418ad9a321ed1e0336aa6ecf1652de9898a8faba852a011a17874ec537e8b",[[1,318]],[]),
("HC-review",S+"HC-review.md","01fad727fc01ea516684bd50f37540c0e2881151762f639dd25558fbf2dd0538",[[1,117]],[]),
("FD",S+"ns-common-prefix-source-disagreement.md","13ded3d6fbaca035766c2a851257122d5b02a95e42c60407fe79a427639ed28a",[[1,333]],[]),
("FD-review",S+"review-p36-common-prefix-source-disagreement.md","b476ea55170a071202eb0c437867219c7b4f14478e6e02d58d254aaedcb5b812",[[1,94]],[]),
("SIE",S+"SIE.md","3136ec2d478b6c505302ba248d2155c1c9e6a17a13fc4ca183043e4bef2511da",[[333,450]],[[1,499]]),
("SIE-review",S+"SIE-review.md","9e943be8c71b7d61fd2546b21fd0f5016b3b55f92f539d3088aabb233098dc9a",[],[[1,188]]),
("SUI",S+"SUI.md","6ee2e150c6dbb83ab6ddc729c8e2969b94e0b638d9f75fb9e12fbd859a966a0e",[[1,108]],[[1,252]]),
("SUI-review",S+"SUI-review.md","44f4370711b15e4c340d9f0988e381765dffc13960764c5bd73626f553307110",[],[[1,107]]),
("SNC-v2",P+"SNC-v2.md","8cb955c06248708bd3fcbf000100d9ec1b5732b16238cb17f83481e1768b1a8e",[],[[1,177]]),
("SNC-review",P+"SNC-review.md","0fc8b441842ef4b7b50c692a96df95f9153f1d52c30268fde8708f4dee30b2e9",[],[[1,79]]),
("SSW",P+"SSW.md","d1b5bd8070d221b5c2f8b2be2af42dea2f84005d4fd060f7f5457bcfd22b0db2",[[215,277]],[[1,293]]),
("SSW-review",P+"SSW-review.md","14ce58f9b9df9e39cd6782107b36584969d2738fadd926a7f4c71a276628737a",[],[[1,119]]),
("GW",P+"GW.md","45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814",[[78,126]],[[1,520],[650,1018]]),
("GW-review",P+"GW-review.md","a0938349fc1fb21474e0a9f9cd101a4e7e17b85c29c7706d59d63966edd613e5",[],[[1,189]])
]
binding_cfg = {
"prior-own-SNC-prep-reading.json":"selected-scale-native-capture-review/source-preparation/read-scope.json",
"prior-own-SNC-prep-freeze.json":"selected-scale-native-capture-review/source-preparation/freeze.json",
"prior-own-SQE-prep-reading.json":"sq-selected-scale-interface-review/source-preparation/identities-and-reading.json",
"prior-own-SQE-prep-freeze.json":"sq-selected-scale-interface-review/source-preparation/freeze.json",
"prior-own-IRI-prep-reading.json":"input-image-record-interface-followup/source-preparation/sources-and-reading.json",
"prior-own-IRI-prep-freeze.json":"input-image-record-interface-followup/source-preparation/freeze.json",
"SRP-old-source-identities.json":"selected-sector-retained-mask-followup/source-preparation/identities-and-reading.json",
"SRP-v1-freeze.json":"selected-sector-retained-mask-followup/freeze.json",
"SRP-v2-freeze.json":"selected-sector-retained-mask-followup-v2/freeze.json",
"SRP-v2-correction.json":"selected-sector-retained-mask-followup-v2/correction.json",
"SRP-v1-to-v2.diff":"selected-sector-retained-mask-followup-v2/v1-to-v2.diff",
"SRP-review-freeze.json":"selected-sector-retained-mask-continuation-review/freeze.json",
"IRI-freeze.json":"input-image-record-interface-followup/freeze.json",
"IRI-review-freeze.json":"input-image-record-interface-continuation-review/freeze.json",
"SQE-freeze.json":"sq-selected-scale-interface-followup/freeze.json",
"SQE-review-freeze.json":"sq-selected-scale-interface-continuation-review/freeze.json",
"SIE-binding.json":"selected-scale-native-capture-frontier/source-preparation/bindings/SIE.json",
"SUI-binding.json":"selected-scale-native-capture-frontier/concurrent-SUI/identities.json",
"P33-identities.json":"core-kl-payment-followup/p33-sources/identities.json",
"SNC-v2-freeze.json":"selected-scale-native-capture-frontier-v2/freeze.json",
"SNC-v2-correction.json":"selected-scale-native-capture-frontier-v2/correction.json"
}
before = {}
for _,origin,sha,_,_ in cfg:
    p=B/origin
    ident=identity(p)
    assert ident["sha256"] == sha, (origin,ident)
    before[origin]=ident
for origin in binding_cfg.values():
    before[origin]=identity(B/origin)

# Exact old attribution-only correction; no frozen object is changed.
cor=json.loads((B/binding_cfg["SRP-v2-correction.json"]).read_text())
v1=B/"selected-sector-retained-mask-followup/selected-scale-high-correlation-and-retained-prefixes.md"
v2=B/"selected-sector-retained-mask-followup-v2/selected-scale-high-correlation-and-retained-prefixes.md"
before[str(v1.relative_to(B))]=identity(v1)
a=v1.read_bytes()
for ch in cor["changes"]:
    old,new=ch["old_literal"].encode(),ch["new_literal"].encode()
    assert a.count(old)==1
    a=a.replace(old,new)
assert a==v2.read_bytes()
assert identity(v1)==cor["v1_main"] and identity(v2)==cor["v2_main"]

# The precise SIE two-line canonical banner mapping is an identity check only.
sie_raw=B/"own126-initial-excess-intake/sources/author-v2.md"
before[str(sie_raw.relative_to(B))]=identity(sie_raw)
sie_canonical=(B/(S+"SIE.md")).read_bytes()
assert b"".join(sie_canonical.splitlines(keepends=True)[2:])==sie_raw.read_bytes()

(D/"sources").mkdir()
(D/"bindings").mkdir()
records=[]
old_bind=json.loads((B/binding_cfg["SRP-old-source-identities.json"]).read_text())
for label,origin,sha,fresh,prior in cfg:
    src=B/origin
    rel="sources/"+label+".md"
    shutil.copyfile(src,D/rel)
    ident=identity(D/rel)
    assert ident==before[origin]
    universe=set(range(1,ident["LF"]+1))
    fs,ps=lines(fresh),lines(prior)
    assert fs<=universe and ps<=universe
    rr=ps-fs
    bind=[q["binding"] for q in old_bind["sources"] if q["sha256"]==sha]
    records.append(dict(label=label, path=rel, original_path=str(src),**ident,
                        fresh_ranges=fresh,retained_ranges=runs(rr),
                        unread_ranges=runs(universe-fs-ps),
                        fresh_LF=len(fs),retained_disjoint_LF=len(rr),
                        unread_LF=len(universe-fs-ps),
                        old_binding=bind,
                        reader="/root/new_unit_intake"))
bindings=[]
for name,origin in binding_cfg.items():
    rel="bindings/"+name
    shutil.copyfile(B/origin,D/rel)
    assert identity(D/rel)==before[origin]
    bindings.append(dict(path=rel,original_path=str(B/origin),**identity(D/rel),
                         scope="exact old identity/reading/version metadata; not inherited mathematical reading"))
fresh=sum(r["fresh_LF"] for r in records)
retained=sum(r["retained_disjoint_LF"] for r in records)
unread=sum(r["unread_LF"] for r in records)
dump(D/"identities-and-reading.json",dict(
    role="candidate-before independent old-source preparation; zero votes",
    candidate_read=False,candidate_formula_received_or_supplied=False,
    mathematical_source_objects=len(records),fresh_LF=fresh,
    disjoint_retained_LF=retained,unread_LF=unread,
    sources=records,metadata=bindings,
    scope_exclusions=["No fresh primary/deeper GI IM CR IH KS SD magnetic theorem audit",
                      "No fresh SA main or b43 LC/Early main/review reading",
                      "No current candidate, Forum or AGENTS2 body",
                      "No remote GET or all-tree reading"]))
dump(D/"execution.json",dict(
    self_written_uv_metadata_successes=1,self_written_uv_metadata_failures=0,
    functions_exec_parse_failures=1,
    failure_detail="Unescaped markdown backticks in a String.raw JavaScript template caused SyntaxError before nested apply_patch execution; no file write. Retry removed literal backticks.",
    mathematical_programs=0,received_helpers_executed=0,GET=0,primary_requests=0,
    repository_writes=0,remote_mutations=0,new_proof_contributions=0,
    new_review_votes=0,new_ancestor_votes=0,
    command="uv run --no-project python input-retained-mark-review/source-preparation/seal_preparation.py"))
after={origin:identity(B/origin) for origin in before}
assert after==before
dump(D/"identity-verification.json",dict(
    success=True,old_originals_unchanged=len(before),old_originals=before,
    source_copies_exact=len(cfg),binding_copies_exact=len(binding_cfg),
    SRP_v1_to_v2_exact=True,SIE_two_line_banner_inverse_exact=True,
    metadata_is_not_mathematical_testing=True))
objects=[]
for p in sorted(D.rglob("*")):
    if p.is_file() and p.name!="freeze.json":
        objects.append(dict(path=str(p.relative_to(D)),**identity(p)))
dump(D/"freeze.json",dict(status="INDEPENDENT_OLD_SOURCE_PREPARATION_FROZEN_BEFORE_CANDIDATE_ACCESS",
                          reader="/root/new_unit_intake",objects=objects,
                          bound_count=len(objects),total_files=len(objects)+1,
                          fresh_LF=fresh,disjoint_retained_LF=retained,unread_LF=unread,
                          new_review_votes=0,new_proof_contributions=0))
for row in objects:
    assert identity(D/row["path"])=={k:row[k] for k in ("bytes","LF","CR","sha256","git_blob")}
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),fresh_LF=fresh,
                      disjoint_retained_LF=retained,unread_LF=unread,
                      main=identity(D/"source-preparation.md"),
                      freeze=identity(D/"freeze.json")),ensure_ascii=False))
