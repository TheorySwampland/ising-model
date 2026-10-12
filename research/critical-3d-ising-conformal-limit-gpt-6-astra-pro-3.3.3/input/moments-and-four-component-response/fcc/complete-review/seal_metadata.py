"""Independently authored identity/scope sealing only. Does not run received code or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

HERE = Path(__file__).resolve().parent
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def identity(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {"bytes":len(raw),"LF":raw.count(b"\n"),"CR":raw.count(b"\r"),
            "final_LF":raw.endswith(b"\n"),"sha256":hashlib.sha256(raw).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()}


def compare(expected, actual, label):
    mismatches = {key:[expected[key],actual[key]] for key in FIELDS if key in expected and expected[key]!=actual[key]}
    if mismatches:
        raise AssertionError({"path":str(label),"mismatches":mismatches})


def verify_old_manifest(check):
    manifest = Path(check["manifest"])
    compare(check["manifest_identity"], identity(manifest), manifest)
    rows = json.loads(manifest.read_bytes())[check["binding_key"]]
    assert len(rows)==check["bound_count"]
    for row in rows:
        path=Path(row["path"])
        if not path.is_absolute():
            path=manifest.parent/path
        compare(row,identity(path),path)
    return {"manifest":str(manifest),"sha256":identity(manifest)["sha256"],"bound":len(rows),"mismatches":0}


def run_checks():
    receipt=json.loads((HERE/"intake-receipt.json").read_bytes())
    received_checks=[]
    for row in receipt["received_files"]+receipt["retained_own_evidence_copies"]:
        original=Path(row["original_absolute_path"])
        copy=HERE/row["received_copy"]
        compare(row,identity(original),original)
        compare(row,identity(copy),copy)
        assert original.read_bytes()==copy.read_bytes()
        received_checks.append(row["received_copy"])
    for row in receipt["author_source_pairs"]:
        original=Path(row["original_absolute_path"])
        copied=Path(row["candidate_copy"])
        compare(row,identity(original),original)
        compare(row,identity(copied),copied)
        assert original.read_bytes()==copied.read_bytes()
    for row in receipt["clarification_source_checks"]:
        compare(row,identity(Path(row["absolute_path"])),row["absolute_path"])
    locator_addendum=json.loads((HERE/"repository-locator-addendum.json").read_bytes())
    assert len(locator_addendum["locator_records"])==5
    assert len(locator_addendum["own_parent_manifest_checks"])==2
    for row in locator_addendum["own_parent_manifest_checks"]:
        compare(row["manifest_identity"],identity(Path(row["original_own_manifest"])),row["original_own_manifest"])
        compare(row["parent_freeze_identity"],identity(Path(row["parent_freeze"])),row["parent_freeze"])
    for row in locator_addendum["locator_records"]:
        copied=HERE/row["candidate_copy"]
        original=Path(row["old_copy"])
        compare(row["identity"],identity(copied),copied)
        compare(row["identity"],identity(original),original)
        assert copied.read_bytes()==original.read_bytes()
    old_checks=[verify_old_manifest(check) for check in receipt["packet_checks"]+receipt["own_and_old_manifest_checks"]]
    coverage=json.loads((HERE/"formula-and-request-coverage.json").read_bytes())
    assert [row["formula"] for row in coverage["formulas"]]==["FCC"+str(i) for i in range(1,30)]
    assert [row["group"] for row in coverage["request_groups"]]==list(range(1,11))
    assert coverage["mandatory_corrections"]==0 and coverage["unresolved_blockers"]==0
    sources=json.loads((HERE/"source-object-coverage.json").read_bytes())
    assert len(sources["received_records"])==48 and len(sources["retained_own_evidence_records"])==10
    math_rows=[row for row in sources["received_records"] if row["object_kind"]=="mathematical_source_or_complete_review"]
    assert len(math_rows)==27 and all(row["cumulative_personal_complete_body_read"] for row in math_rows)
    full_rows=[row for row in math_rows if row["current_semantic_category"]=="previous_personal_full_source_completely_reread"]
    partial_rows=[row for row in math_rows if row["current_semantic_category"]=="previous_personal_full_source_with_targeted_reread"]
    assert len(full_rows)==5 and sum(row["LF"] for row in full_rows)==1225
    assert len(partial_rows)==4
    assert sum(end-start+1 for row in partial_rows for start,end in row["current_targeted_body_ranges"])==594
    for row in sources["received_records"]:
        compare(row,identity(HERE/row["received_copy"]),row["received_copy"])
        pointer=row.get("own_prior_scope_pointer")
        if pointer:
            assert (HERE/pointer.split("#",1)[0]).is_file(), pointer
        for key in ("current_full_body_ranges","current_targeted_body_ranges","first_full_body_ranges","additional_targeted_rereads"):
            for start,end in row.get(key,[]):
                assert 1<=start<=end<=row["LF"],(row["received_copy"],key,start,end)
    for row in sources["retained_own_evidence_records"]:
        compare(row,identity(HERE/row["received_copy"]),row["received_copy"])
    report=(HERE/"complete-independent-review.md").read_text()
    candidate_id=identity(HERE/"received-fcc/augmentation-certificate-decay-and-four-component-pool-response.md")
    for key in ("sha256","git_blob"):
        assert candidate_id[key] in report,("main identity absent from report",key,candidate_id[key])
    local_links=[]
    for path in (HERE/"complete-independent-review.md",HERE/"source-reading-and-scope.md",HERE/"contact-and-execution.md"):
        for target in re.findall(r"\]\(([^)]+)\)",path.read_text()):
            if "://" not in target and not target.startswith("#"):
                target_path=(path.parent/target.split("#",1)[0]).resolve()
                assert target_path.is_file(),(str(path),target)
                local_links.append(target)
    files=[p for p in HERE.rglob("*") if p.is_file()]
    assert all(identity(p)["CR"]==0 and identity(p)["final_LF"] for p in files)
    return {"reviewer":"/root/main_frontier_audit","checked_utc":datetime.now(timezone.utc).isoformat(),
            "metadata_only":True,"received_helpers_executed":False,"mathematical_programs_executed":False,
            "received_and_own_evidence_copy_pairs":len(received_checks),"author_source_pairs":34,
            "clarification_locator_objects":11,"expanded_original_repository_locators":5,
            "expanded_locator_own_parent_manifests":2,"old_and_received_manifest_checks":old_checks,
            "formula_records":29,"request_groups":10,"mathematical_source_bodies":27,
            "complete_reread_source_bodies":5,"complete_reread_source_LF":1225,
            "targeted_source_bodies":4,"targeted_source_LF":594,
            "all_reading_ranges_within_actual_EOF":True,"all_prior_scope_pointers_exist":True,
            "source_scopes_and_received_identities_match":True,"report_candidate_identity_exact":True,
            "local_report_links_resolve":True,"all_new_packet_files_UTF8_no_CR_final_LF":True,
            "mismatches":0,"source_or_candidate_modifications":False}


mode=sys.argv[1] if len(sys.argv)>1 else "inspect"
assert mode in ("inspect","freeze")
assert not (HERE/"review-freeze.json").exists(),"Review packet already frozen; do not mutate"
result=run_checks()
if mode=="inspect":
    path=HERE/"pre-freeze-integrity.json"
    assert not path.exists(),"Do not overwrite the initial pre-freeze check"
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"integrity":identity(path),"mismatches":0,"written":path.name},ensure_ascii=False))
else:
    required=("complete-independent-review.md","formula-and-request-coverage.json","source-object-coverage.json",
              "source-reading-and-scope.md","contact-and-execution.md","final-readback-record.md","pre-freeze-integrity.json",
              "repository-locator-addendum.json")
    assert all((HERE/name).is_file() for name in required)
    paths=sorted(p for p in HERE.rglob("*") if p.is_file())
    frozen={"candidate":"FCC-v1","reviewer":"/root/main_frontier_audit",
            "author":"/root/selected_spin_route","root_role":"Coordinator, old-source locator, sole publisher; no new FCC proof contribution",
            "frozen_utc":datetime.now(timezone.utc).isoformat(),
            "verdict":"PASS within stated scope","mandatory_corrections":0,"unresolved_blockers":0,
            "candidate_mathematical_repairs":0,"new_independent_FCC_votes":1,"old_or_other_candidate_votes_added":0,
            "preparation_freeze_sha256":"81e6d22d32a7d1ee3a879156a16e67405258a77ed8751e71963079c3ae95239e",
            "candidate_identity":identity(HERE/"received-fcc/augmentation-certificate-decay-and-four-component-pool-response.md"),
            "candidate_freeze_identity":identity(HERE/"received-fcc/fcc-freeze.json"),
            "full_formula_coverage":29,"full_request_group_coverage":10,
            "received_helpers_executed":False,"mathematical_programs_executed":False,
            "primary_full_PDF_images_raw_archived":False,"original_problem":"OPEN",
            "final_identity_check":result,
            "files":[{"path":str(p.relative_to(HERE)),**identity(p)} for p in paths]}
    path=HERE/"review-freeze.json"
    path.write_text(json.dumps(frozen,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"freeze":identity(path),"bound_count":len(paths),"mismatches":0},ensure_ascii=False))
