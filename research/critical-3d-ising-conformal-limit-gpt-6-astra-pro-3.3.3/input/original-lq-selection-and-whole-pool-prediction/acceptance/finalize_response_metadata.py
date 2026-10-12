from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

BASE = Path(__file__).resolve().parent
MODE = sys.argv[1]
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def read(p):
    return json.loads(p.read_text())

def ident(p):
    b = p.read_bytes()
    b.decode("utf-8")
    return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),"final_LF":b.endswith(b"\n"),
            "sha256":hashlib.sha256(b).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}

def same(p, expected):
    got = ident(p)
    return all(got[k] == expected[k] for k in KEYS if k in expected)

intake = read(BASE / "intake-verification.json")
scope = read(BASE / "reception-scope.json")
coverage = read(BASE / "author-response-coverage.json")
review = Path(intake["packages"][0]["manifest"]).parent
candidate = Path(intake["packages"][1]["manifest"]).parent
response = (BASE / "author-response.md").read_text()
old_guards = intake["guarded_objects"]
for row in old_guards:
    assert same(Path(row["path"]), row["identity"]), row["path"]
review_text = (review / "formula-and-request-coverage.md").read_text()
formula_parts = re.findall(r"^### (LQP\d+) — LF(\d+)\n\n(.*?)(?=^### |^## B\.)", review_text, flags=re.M|re.S)
assert len(formula_parts) == 34
for row, (tag, line, body) in zip(coverage["formula_responses"], formula_parts):
    assert row["tag"] == tag and row["main_tag_LF"] == int(line) and row["review_check"] == body.strip()
full_req = dict((int(i), s) for i,s in re.findall(r"^(\d+)\. (.+)$", (candidate/"complete-independent-review-request.md").read_text(), flags=re.M))
review_answers = dict((int(i), s) for i,s in re.findall(r"^(\d+)\. (.+)$", review_text, flags=re.M))
for row in coverage["request_responses"]:
    i = row["group"]
    assert row["full_original_request"] == full_req[i] and row["full_reviewer_answer"] == review_answers[i]
    assert row["author_answer"]["text"] in response
assert len(coverage["continuous_main_blocks"]) == 22
assert [n for b in coverage["continuous_main_blocks"] for n in range(b["LF"][0],b["LF"][1]+1)] == list(range(1,363))
assert len(scope["canonical_objects"]) == 90
assert {r["path"]:r["identity"] for r in scope["canonical_objects"]} == {r["path"]:r["identity"] for r in old_guards}
author_scope = read(candidate/"source-scope.json")
own = {r["identity"]["path"]:r for r in author_scope["source_records"]}
own_rows = [r for r in scope["canonical_objects"] if r["category"]=="own_complete_old_source_reused_exactly"]
assert len(own_rows) == 19
for r in own_rows:
    a = own[r["path"]]
    dig = hashlib.sha256(json.dumps(a,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    assert r["own_author_scope_record_digest"] == dig
    assert r["complete_old_scope"] == a["prior_record_projection_without_identity"]

extra = [
    BASE.parent/"original-positive-response-route/pause-for-lqp-review/pause-freeze.json",
    BASE.parent/"pcr-review-author-response/acceptance-freeze.json"
]
assert ident(extra[0])["sha256"] == "ffb026c6dd18537a81f050116ca5a0687792194d31aff7135e5e9ff676336b48"
assert ident(extra[1])["sha256"] == "a9c2242a7c8c6d7c3c24401610019d1eec014dccb3e502fb416ea14968691cc1"
if MODE == "precheck":
    target = BASE/"prefreeze-verification.json"
    assert not target.exists()
    result = {
        "actor":"/root/source_response_route","checked_utc":datetime.now(timezone.utc).isoformat(),
        "guarded_old_objects_rehashed":90,"direct_memberships_at_initial_intake":[89,38,60],
        "initial_author_own_checks":576,"coverage_source_text_exact":[34,10,10],
        "continuous_blocks":22,"canonical_object_scope_paths_and_identities":90,
        "own_exact_source_projection_checks":19,"additional_pause_and_PCR_anchor_checks":2,
        "differences":[],
        "resident_identity_snapshot":[{"path":str(p),"identity":ident(p)} for p in sorted(BASE.iterdir()) if p.is_file()],
        "future_freeze_not_preasserted":True}
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"file":str(target),"identity":ident(target),"differences":[]},indent=2))
elif MODE == "freeze":
    target = BASE/"acceptance-freeze.json"
    assert not target.exists()
    assert (BASE/"final-readback.md").exists()
    snap = read(BASE/"prefreeze-verification.json")
    for row in snap["resident_identity_snapshot"]:
        assert same(Path(row["path"]),row["identity"])
    residents = sorted(p for p in BASE.iterdir() if p.is_file())
    bound = [{"path":str(p),"location":"resident",**ident(p)} for p in residents]
    bound += [{"path":r["path"],"location":"external",**r["identity"]} for r in old_guards]
    bound += [{"path":str(p),"location":"external_pause_or_prior_acceptance",**ident(p)} for p in extra]
    manifest = {
        "actor":"/root/source_response_route","frozen_utc":datetime.now(timezone.utc).isoformat(),
        "kind":"LQP-v1 complete author response and acceptance of one selected nonauthor scoped PASS",
        "accepted_independent_review_count":1,"new_independent_votes":0,"author_objections":0,
        "required_changes":0,"mathematical_blockers":0,"unresolved_objections":0,"proof_repairs":0,
        "candidate_edits":0,"review_edits":0,"original_problem":"OPEN",
        "main":str(BASE/"author-response.md"),"main_identity":ident(BASE/"author-response.md"),
        "review_freeze_identity":ident(review/"review-freeze.json"),
        "candidate_freeze_identity":ident(candidate/"candidate-freeze.json"),
        "reading_scope":"Whole main/review/request/prose; all nonduplicate declared scope; exact personal old reuse and metadata-only exclusions retained in reception-scope.json.",
        "resident_bound_count":len(residents),"external_bound_count":len(old_guards)+len(extra),
        "resident_files_including_freeze":sorted([p.name for p in residents]+[target.name]),
        "bound_count":len(bound),"bound_files":bound,
        "execution":{"successful_new_saved_UV_metadata_runs_through_this_freeze":4,
                     "failed_UV_runs":0,"outer_display_clips_recovered":1,
                     "functions_framing_error_before_write_recovered":1,
                     "mathematical_programs":0,"received_helper_execution_import_source":0,
                     "new_primary_or_remote_GETs":0,"old_peer_remote_writes":0},
        "self_identity_not_bound":True,"publication_by_root_is_future_not_preasserted":True}
    target.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
    assert all(same(Path(r["path"]),r) for r in bound)
    print(json.dumps({"freeze":str(target),"identity":ident(target),"bound":len(bound),
                      "resident":len(residents),"external":len(old_guards)+len(extra),
                      "files":len(residents)+1,"differences":[]},indent=2))
elif MODE == "verify":
    target=BASE/"acceptance-freeze.json"
    manifest=read(target)
    assert all(same(Path(r["path"]),r) for r in manifest["bound_files"])
    assert sorted(p.name for p in BASE.iterdir() if p.is_file()) == manifest["resident_files_including_freeze"]
    print(json.dumps({"freeze":str(target),"identity":ident(target),"bound":manifest["bound_count"],
                      "resident_set":len(manifest["resident_files_including_freeze"]),"differences":[]},indent=2))
else:
    raise ValueError(MODE)
