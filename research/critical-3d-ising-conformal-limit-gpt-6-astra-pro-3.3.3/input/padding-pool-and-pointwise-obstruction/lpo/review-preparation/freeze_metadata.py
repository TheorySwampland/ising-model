"""Self-authored byte/range/provenance validation and freeze only. No mathematical computation or imported received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
PPD = HERE.parent.parent / "oct11-selected-spin-route/next-four-component-pool"

def identity(p):
    b = p.read_bytes()
    b.decode("utf-8")
    return {"bytes":len(b), "LF":b.count(b"\n"), "CR":b.count(b"\r"),
            "final_LF":b.endswith(b"\n"), "sha256":hashlib.sha256(b).hexdigest(),
            "git_blob":hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def compare(row, p):
    actual = identity(p)
    aliases = {"LF_bytes":"LF", "CR_bytes":"CR"}
    for key, expected in row.items():
        field = aliases.get(key, key)
        if field in actual:
            assert actual[field] == expected, (str(p), field, expected, actual[field])
    return actual

def validate():
    intake = json.loads((HERE / "source-identity-and-reuse.json").read_bytes())
    coverage = json.loads((HERE / "source-reading-coverage.json").read_bytes())
    assert not coverage["LPO_candidate_body_formula_roles_request_received_or_read"]
    rows = {r["id"]:r for r in coverage["records"]}
    for row in intake["new_source_copies"]:
        target = HERE / row["retained_copy"]
        compare(row, target)
        compare(rows[row["id"]], target)
        if row.get("own_previous_source"):
            assert target.read_bytes() == Path(row["own_previous_source"]).read_bytes()
        if row.get("allowed_LPO_old_copy_byte_comparison"):
            old = Path(row["allowed_LPO_old_copy_byte_comparison"])
            assert old.parent.name == "sources"
            assert target.read_bytes() == old.read_bytes()
    for row in intake["own_prior_evidence_copies"] + intake["PPD_retained_objects"]:
        compare(row, HERE / row["retained_copy"])
        assert (HERE / row["retained_copy"]).read_bytes() == Path(row["original_absolute_path"]).read_bytes()
    old_count = 0
    for row in intake["old_parent_freezes_checked"]:
        path = Path(row["manifest"])
        compare(row, path)
        parent = json.loads(path.read_bytes())
        for bound in parent["files"]:
            item = Path(bound["path"])
            if not item.is_absolute():
                item = path.parent / item
            compare(bound, item)
            old_count += 1
    ppd = json.loads((PPD / "ppd-freeze.json").read_bytes())
    compare(intake["PPD_freeze_identity"], PPD / "ppd-freeze.json")
    for row in ppd["bound_objects"]:
        path = Path(row["path"])
        assert path.is_relative_to(PPD)
        compare(row, path)
    primary = json.loads((HERE / "prior-primary-scope-clarification.json").read_bytes())
    compare(primary["source_manifest"], Path(primary["source_manifest"]["path"]))
    compare(primary["source_freeze"], Path(primary["source_freeze"]["path"]))
    source = json.loads(Path(primary["source_manifest"]["path"]).read_bytes())
    assert source["primary"] == primary["exact_prior_DCP_primary_field"]
    compare(primary["matched_source_manifest_binding"], Path(primary["source_manifest"]["path"]))
    for row in coverage["records"]:
        read = set()
        for first,last in row["current_actual_body_ranges"]:
            assert 1 <= first <= last <= row["LF"]
            read.update(range(first,last+1))
        assert len(read) == row["current_distinct_body_LF"]
        assert (len(read) == row["LF"]) == row["current_complete_body"]
    initial = json.loads((HERE / "fixed-get-initial-record.json").read_bytes())
    locator = json.loads((HERE / "fixed-get-locator-and-identity.json").read_bytes())
    leaves = {r["sha"]:r for r in locator["new_work_tree_GET"]["actual_target_leaves_read"]}
    for row in initial["actual_gets"][:2]:
        actual = identity(HERE / "sources" / (row["id"] + ".md"))
        assert actual["git_blob"] == row["response_metadata"]["sha"]
        assert actual["bytes"] == leaves[actual["git_blob"]]["size"]
    assert old_count == 247 and len(ppd["bound_objects"]) == 48
    return {"validated_utc":datetime.now(timezone.utc).isoformat(),
            "source_copies_checked":len(intake["new_source_copies"]),
            "own_prior_evidence_copies_checked":len(intake["own_prior_evidence_copies"]),
            "PPD_retained_objects_checked":len(intake["PPD_retained_objects"]),
            "old_parent_bound_checked":old_count,"PPD_original_bound_checked":48,
            "additional_DCP_prior_metadata_bound_checked":1,
            "source_range_records_checked":len(coverage["records"]),"mismatches":0,
            "received_code_executed":False,"mathematical_program_executed":False,
            "LPO_candidate_exposure":False,"candidate_verdict":None}

def save_new(name, value):
    with (HERE / name).open("x", encoding="utf-8") as target:
        target.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

assert len(sys.argv) == 2 and sys.argv[1] in ["check", "freeze"]
assert not (HERE / "freeze.json").exists()
result = validate()
if sys.argv[1] == "check":
    save_new("pre-freeze-validation.json", result)
    print(json.dumps(result, ensure_ascii=False))
else:
    assert (HERE / "final-readback-record.md").is_file()
    files = []
    for path in sorted(HERE.rglob("*")):
        if path.is_file():
            assert not path.is_symlink()
            row = {"path":str(path.relative_to(HERE)), **identity(path)}
            assert row["CR"] == 0 and row["final_LF"]
            files.append(row)
    frozen = {"kind":"Independent old-source preparation frozen before LPO body/formula/roles/request delivery; not a candidate review",
              "preparer":"/root/main_frontier_audit","frozen_utc":datetime.now(timezone.utc).isoformat(),
              "topic_known":True,"topic_blindness_claim":False,
              "LPO_body_formula_roles_request_received_or_read":False,
              "PPD_status":"Permitted predecessor candidate source uptake only; full independent review not received; no vote supplied here",
              "new_review_votes":0,"candidate_verdict":None,"original_problem":"OPEN",
              "write_root":str(HERE),"fixed_new_source_ref":"10ca00b79a25321da9d5e850f9a72963e11e7dde",
              "actual_new_repository_calls":{"identity":1,"whole_UTF8_files":2,"direct_trees":2,"retries":0,"network_failures":0},
              "new_primary_GETs":0,"read_scope":{"old_source_objects":27,"math_objects":24,"prior_personally_full_math":22,"new_first_full_math":2,"new_first_full_math_LF":361,"current_complete_math_bodies":9,"current_complete_math_LF":1487,"current_targeted_math_bodies":4,"current_targeted_math_LF":699,"current_math_LF_excluding_PPD":2186,"PPD_main_full_LF":296},
              "final_validation":result,"bound_file_count":len(files),"files":files,
              "freeze_excludes_itself":True,"prior_source_candidate_and_freeze_modified":False,
              "remote_writes":0,"mathematical_programs_executed":0,"received_helpers_executed":0,
              "metadata_scope":"UTF-8 bytes, SHA256, Git blobs, paths and literal reading ranges only. These checks do not prove mathematics."}
    save_new("freeze.json", frozen)
    print(json.dumps({"bound_files":len(files),"freeze":identity(HERE / "freeze.json"),"final_validation":result}, ensure_ascii=False))
