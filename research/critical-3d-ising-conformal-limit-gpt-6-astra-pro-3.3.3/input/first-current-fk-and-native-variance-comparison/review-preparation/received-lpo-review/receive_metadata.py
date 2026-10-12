"""Self-authored LPO receipt metadata. Never executes or imports candidate code."""
from pathlib import Path
from datetime import datetime, timezone
import json
import hashlib

HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent.parent / "oct11-selected-spin-route/next-completed-unit-noise-response"
PREP = HERE.parent / "lpo-review-preparation"

def ident(path):
    body = path.read_bytes()
    body.decode("utf-8")
    return {"bytes":len(body),"LF":body.count(b"\n"),"CR":body.count(b"\r"),
            "final_LF":body.endswith(b"\n"),"sha256":hashlib.sha256(body).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(body)).encode()+b"\0"+body).hexdigest()}

def verify(row,path):
    actual=ident(path)
    for key,value in row.items():
        if key in actual:
            assert actual[key]==value,(str(path),key,value,actual[key])
    return actual

candidate_freeze=AUTHOR/"lpo-freeze.json"
assert ident(candidate_freeze)["sha256"]=="f1ba716c4e1b70eb24fa70542ca20de9a9e745fd3932111fa779f58a5f5d7bae"
freeze=json.loads(candidate_freeze.read_bytes())
assert len(freeze["bound_objects"])==30
assert freeze["main"]["sha256"]=="aaf38c6b4c8f470e54e0dbe2fc59b6db1541200fa4175584d3a37d11765008e7"
prep_freeze=PREP/"freeze.json"
assert ident(prep_freeze)["sha256"]=="6738346c9feca86d54f86896d97c9b70fefe573c29c83ab396be332cd25f7da2"
pf=json.loads(prep_freeze.read_bytes())
for row in pf["files"]:verify(row,PREP/row["path"])
coverage=json.loads((PREP/"source-reading-coverage.json").read_bytes())
known={r["sha256"]:r for r in coverage["records"]+coverage["PPD_records"]}
rows=[]
for row in freeze["bound_objects"]:
    source=Path(row["path"])
    assert source.is_relative_to(AUTHOR)
    actual=verify(row,source)
    target=HERE/"received-lpo"/source.relative_to(AUTHOR)
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("xb") as output:output.write(source.read_bytes())
    assert target.read_bytes()==source.read_bytes()
    previous=known.get(actual["sha256"])
    if source.parent.name=="sources":
        assert previous is not None,source.name
        old=PREP/previous["retained_copy"]
        assert old.read_bytes()==target.read_bytes()
    kind="old_exact_source_copy" if source.parent.name=="sources" else ("received_metadata_helper_text_only" if source.suffix==".py" else "candidate_main_or_metadata")
    rows.append({"author_absolute_path":str(source),"retained_copy":str(target.relative_to(HERE)),**actual,
                 "object_kind":kind,"own_preparation_source_match":previous["retained_copy"] if previous else None,
                 "semantic_reading_claim_from_byte_check":False,"executed_or_imported":False})
target=HERE/"received-lpo/lpo-freeze.json"
with target.open("xb") as output:output.write(candidate_freeze.read_bytes())
retained_preparation=[]
for name in ["freeze.json","independent-source-preparation.md","contact-and-execution.md","source-reading-coverage.json","source-identity-and-reuse.json","final-readback-record.md","prior-primary-scope-clarification.json"]:
    original=PREP/name;target=HERE/"preparation-provenance"/name;target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("xb") as output:output.write(original.read_bytes())
    retained_preparation.append({"original_path":str(original),"retained_copy":str(target.relative_to(HERE)),**ident(original)})
report={"reviewer":"/root/main_frontier_audit","received_utc":datetime.now(timezone.utc).isoformat(),
        "candidate":"LPO-v1","author_freeze":ident(candidate_freeze),"bound_objects_checked":30,
        "candidate_freeze_full_raw_body_read":True,"candidate_freeze_raw_LF":319,
        "whole_candidate_semantic_review_complete":False,"new_candidate_verdict":None,
        "own_preparation_freeze":ident(prep_freeze),"own_preparation_bound_checked":len(pf["files"]),
        "old_source_copies_exactly_matched_to_own_preparation":sum(r["object_kind"]=="old_exact_source_copy" for r in rows),
        "objects":rows,"retained_preparation":retained_preparation,"mismatches":0,
        "new_repository_GETs":0,"remote_writes":0,"mathematical_programs":0,"received_helpers_executed":0,
        "source_scope":"Exact bytes do not create reading identity or a verdict. Every old source used is matched to this same preparer independent frozen preparation; PPD remains unreviewed predecessor source uptake until separately received."}
with (HERE/"received-objects.json").open("x",encoding="utf-8") as out:out.write(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"receipt":ident(HERE/"received-objects.json"),"candidate_bound":30,"old_source_matches":report["old_source_copies_exactly_matched_to_own_preparation"],"prep_bound":len(pf["files"]),"mismatches":0},ensure_ascii=False))
