from pathlib import Path
import json
import hashlib
from datetime import datetime, timezone

BASE=Path("/workspace/scratch/028fc82c1e64")
OUT=BASE/"logarithmic-target-cost-review"
AUTHOR=BASE/"logarithmic-target-cost-followup"
PREP=BASE/"target-growth-review/source-preparation"
assert not (OUT/"freeze.json").exists()

def ident(b):
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())

def save_json(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n")

def copy_verified_packet(src,dest,expected_sha):
    fb=(src/"freeze.json").read_bytes()
    assert ident(fb)["sha256"]==expected_sha
    j=json.loads(fb)
    declared={r["path"]:r for r in j["objects"]}
    actual={str(p.relative_to(src)) for p in src.rglob("*") if p.is_file()}
    assert actual==set(declared)|{"freeze.json"}, (src,actual-set(declared))
    old={}
    for rel in sorted(actual):
        data=(src/rel).read_bytes()
        meta=ident(data)
        if rel in declared:
            for key in ("bytes","LF","CR","sha256","git_blob"):
                assert meta[key]==declared[rel][key],(rel,key)
        target=dest/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(data)
        assert target.read_bytes()==data
        old[rel]=meta
    return old,j

author_objects,author_freeze=copy_verified_packet(
    AUTHOR,OUT/"author-packet",
    "9e2484db8f2c52740ee4d01a880dae52c4682d7082490d02b654fb14fe080548")
prep_objects,prep_freeze=copy_verified_packet(
    PREP,OUT/"source-preparation",
    "b1b71a20e30ca80c22236f9fb1fdc1338c23488ae0fd2d35ff976967276907d8")
assert len(author_objects)==22 and len(prep_objects)==33
main="logarithmic-target-cost-and-joint-root-tails.md"
assert author_objects[main]["sha256"]=="3304cce78cebba5fd28e440666b4cf1d3167289a13aa4f10abe5ec2e649657b1"

source_ledger=json.loads((AUTHOR/"source-identities-and-reading.json").read_bytes())
sources=[]
for row in source_ledger["objects"]:
    src=Path(row["source"])
    b=src.read_bytes()
    copied=(AUTHOR/row["copy"]).read_bytes()
    assert b==copied
    assert ident(b)==row["identity"]
    prep_path=PREP/"sources"/(row["label"]+".md")
    matched_prep=prep_path.is_file()
    if matched_prep:
        assert prep_path.read_bytes()==b
    sources.append(dict(label=row["label"],original=str(src),author_copy=row["copy"],
        matched_preparation_copy=matched_prep,**ident(b)))
assert len(sources)==14 and sum(x["matched_preparation_copy"] for x in sources)==10

im_path=BASE/"initial-source-feasibility-diagnostic/sources/initial-gaussian-source-response.md"
im=im_path.read_bytes()
assert ident(im)["sha256"]=="64d693ccc44777172d3e1449c64e7a8e40a3f5ad7730210f38c0495f3666316c"
(OUT/"additional-sources").mkdir(exist_ok=True)
(OUT/"additional-sources/IM-selected-scope-full-bytes.md").write_bytes(im)

save_json(OUT/"source-reading-and-role-scope.json",dict(
    preparer_and_reviewer="/root/transport_review",
    new_author="/root",
    review_role="complete nonauthor review of LG only",
    prior_roles=["OQ and FF author","KR/RH/AH author","SO reviewer"],
    source_preparation_preceded_candidate=True,
    candidate_full_read_LF=226,
    request_full_read_items=9,
    prep_fresh_complete_source_LF=1874,
    prep_retained_complete_CP_LF=453,
    posthandoff_selected=[
        dict(label="GW",ranges=[[76,214]],LF=139),
        dict(label="GW-review",ranges=[[43,90]],LF=48),
        dict(label="WS",ranges=[[1,110]],LF=110),
        dict(label="GI",ranges=[[1,100]],LF=100),
        dict(label="SO",ranges=[[38,92]],LF=55),
        dict(label="IM",ranges=[[1,82]],LF=82)],
    posthandoff_selected_total_LF=534,
    distinct_fresh_source_LF_across_prep_and_review=2253,
    counting_note="GI100 and SO55 duplicate preparation full reads; WS/GW have earlier retained whole readings but no fresh whole reading asserted here.",
    extra_IM=dict(path="additional-sources/IM-selected-scope-full-bytes.md",scope="Only LF1–82 semantically read here",**ident(im)),
    primary_scope="Independent preparation official v2 selected setup/(1.7)/application restrictions retained; no new web call or whole-primary audit in review phase.",
    no_TP_main_adoption=True,
    source_ledger_scope="All scope and identity fields read; publication binding rows mechanically checked, not new semantic reading of every path.",
    sources=sources))

save_json(OUT/"verification-and-execution.json",dict(
    verdict="PASS",mandatory_corrections=0,
    all_numbered_claims="LG1–19 and all prose/limits",
    author_packet_file_count=22,author_bound_count=21,
    preparation_packet_file_count=33,preparation_bound_count=32,
    source_originals_exact_matches=14,
    preparation_source_matches=10,
    author_packet_modified=False,preparation_packet_modified=False,
    mathematical_programs=0,received_helpers_executed=0,
    new_independent_review_votes=1,new_ancestor_votes=0,
    mathematical_verification="Analytic reconstruction, not a numerical replay.",
    metadata_successes=2,metadata_failures=0,
    metadata_operations=[
        "Independent inline uv Python inspection of every author source-scope and identity field.",
        "This independently written uv Python copy/identity/evidence/freezing script."
    ],
    prior_preparation_metadata_failure="Preserved in its immutable ledger; separate from this review phase.",
    new_web_calls=0,new_repository_GETs=0,remote_mutations=0,
    command="uv run --no-project python logarithmic-target-cost-review/seal-review.py"))

for src,old in ((AUTHOR,author_objects),(PREP,prep_objects)):
    for rel,meta in old.items():
        assert ident((src/rel).read_bytes())==meta,(src,rel)
for p in OUT.rglob("*"):
    if p.is_file():
        assert b"\x08" not in p.read_bytes(),p
review_name="review-logarithmic-target-cost-and-joint-root-tails.md"
review=ident((OUT/review_name).read_bytes())
objects=[dict(path=str(p.relative_to(OUT)),**ident(p.read_bytes()))
         for p in sorted(OUT.rglob("*")) if p.is_file() and p != OUT/"freeze.json"]
freeze=dict(schema="LG-complete-nonauthor-review-freeze-v1",
    created_utc=datetime.now(timezone.utc).isoformat(),unit="Ising 3.3.3",
    author="/root",reviewer="/root/transport_review",
    verdict="PASS",mandatory_corrections=0,
    main=dict(path=review_name,**review),
    accepted_author_main=author_objects[main],
    author_freeze_sha256=author_objects["freeze.json"]["sha256"],
    preparation_freeze_sha256=prep_objects["freeze.json"]["sha256"],
    new_independent_review_votes=1,new_ancestor_votes=0,
    mathematical_programs=0,received_helpers_executed=0,
    bound_count=len(objects),packet_count=len(objects)+1,objects=objects)
save_json(OUT/"freeze.json",freeze)
print(json.dumps(dict(directory=str(OUT),review=freeze["main"],
    freeze=ident((OUT/"freeze.json").read_bytes()),
    bound_count=len(objects),packet_count=len(objects)+1),ensure_ascii=False,indent=2))
