from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent.parent
REVIEW = ROOT / "oct11-selected-spin-route/lqp-review"
CANDIDATE = BASE.parent / "lq-original-pool-prediction-route"
PREP = ROOT / "oct11-selected-spin-route/lq-pool-review-preparation"
if (BASE / "reception-scope.json").exists() or (BASE / "author-response-coverage.json").exists():
    raise RuntimeError("completed scope must not be overwritten")
data = json.loads((BASE / "intake-verification.json").read_text())
author_scope = json.loads((CANDIDATE / "source-scope.json").read_text())
review_scope = json.loads((REVIEW / "source-object-reading.json").read_text())
response = (BASE / "author-response.md").read_text()
request = (CANDIDATE / "complete-independent-review-request.md").read_text()
review_coverage = (REVIEW / "formula-and-request-coverage.md").read_text()

def identity(p):
    b = p.read_bytes()
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def digest(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()

complete_review = {
    "complete-independent-review.md": "c7ece3: all136",
    "formula-and-request-coverage.md": "2cd8dc: all185 after outer-clip recovery",
    "reviewer-source-scope.md": "90d87e: all61 after outer-clip recovery",
    "execution-and-contact.md": "90d87e: all49 after outer-clip recovery",
    "final-readback.md": "90d87e: all27 after outer-clip recovery",
    "opening-contact.json": "15ffef: all nonduplicate20-LF fields displayed structurally",
}
complete_author = {
    "original-lq-selection-and-whole-pool-prediction.md": "cd5f85:1-130;49ea3d:131-250;238803:251-362",
    "complete-independent-review-request.md": "ef0196:all17",
    "source-reading-and-contributions.md": "e1f55e:all70 after outer-clip recovery",
    "opening-and-formation.md": "e1f55e:all11",
    "execution-and-contact.md": "e1f55e:all59 after outer-clip recovery",
    "author-readback.md": "e1f55e:all26",
    "author-proof-checklist.md": "6bbc7c:all61",
}
complete_prep = {
    "preparation-note.md": "a01b6b:all64",
    "roles-and-reading-scope.md": "a01b6b:all58",
    "execution-and-contact.md": "a01b6b:all41",
    "final-readback.md": "a01b6b:all13",
    "opening-contact.json": "2a29c8:all fields27LF structurally",
}
own_sources = {r["identity"]["path"]: r for r in author_scope["source_records"]}
own_provenance = {r["identity"]["path"]: r for r in author_scope["old_provenance_records"]}
records = []
for row in data["guarded_objects"]:
    p = Path(row["path"])
    result = {"path": str(p), "identity": row["identity"]}
    if p.parent == REVIEW:
        if p.name in complete_review:
            result.update(category="current_complete_text_or_opening", actual_reading=complete_review[p.name])
        elif p.suffix == ".py":
            result.update(category="received_helper_inert_bytes_only", actual_reading="No full code read claimed; metadata bytes only; never executed/imported/sourced.")
        elif p.name == "source-object-reading.json":
            result.update(category="current_complete_nonduplicate_semantic_projection",
                          actual_reading="2a0b07 header and records1-15;048c5e records16-25;6e5101 records26-39. All scope/role/range fields read; repeated identities independently rehashed. Final19 relation array exactly equals inline19 by aa8de1.",
                          raw_all_1569_LF_display_claim=False)
        elif p.name == "review-freeze.json":
            result.update(category="current_manifest_contract_and_direct_members",
                          actual_reading="09d815 all nonbinding headers; all89 resolved members and12-file set independently rechecked. Not a raw930-LF full display claim.")
        else:
            result.update(category="current_received_metadata_limited_semantic_scope",
                          actual_reading="578ef7 complete nonarray headers/summary, group counts and record shapes; all boolean check status parsed; both78 guards compared equal and independently rehashed. Not full raw102/420-check prose reading or reexecution.",
                          inherited_reviewer_check_count=False)
    elif p.parent == CANDIDATE:
        if p.name in complete_author:
            result.update(category="current_complete_author_body", actual_reading=complete_author[p.name])
        elif p.name == "candidate-freeze.json":
            result.update(category="current_manifest_contract_and_direct_members",
                          actual_reading="2a29c8 all nonbinding headers;19 source relations checked against actual objects, all38bindings and15-file set.")
        elif p.suffix == ".py":
            result.update(category="own_earlier_complete_helper_reading_reused_inert_now",
                          actual_reading="Original author readback records full46/200/229LF. This response only accesses bytes; no new full read or execution.")
        else:
            result.update(category="own_exact_complete_author_stage_reading_reused",
                          actual_reading="Own original author-readback full346 locator/898scope/168source-intake/330prefreeze as applicable; direct identities and19 selected old source projections now rechecked. No new whole-container display claim.")
    elif p.parent == PREP:
        if p.name in complete_prep:
            result.update(category="current_complete_preparation_provenance", actual_reading=complete_prep[p.name])
        elif p.name == "preparation-freeze.json":
            result.update(category="current_manifest_contract_and_direct_members",
                          actual_reading="2a29c8 all nonbinding headers;60members and9-file set rehashed, pending historical state retained.")
        elif p.name == "source-reading-records.json":
            result.update(category="current_selected_19_reviewer_preparation_relations",
                          actual_reading="The19direct records' exact digest/category/ranges/scope/identity compared to current39-object scope. Preparation's other10context records only byte/container scope; not new full semantic reading or adoption.")
        elif p.suffix == ".py":
            result.update(category="received_helper_inert_bytes_only", actual_reading="No code executed/imported/sourced; no new full code read claimed.")
        else:
            result.update(category="received_preparation_metadata_bytes_only",
                          actual_reading="Bound identity only;134 old checks and52 old guards not independently rerun as a prep audit.")
    elif str(p) in own_sources:
        a = own_sources[str(p)]
        result.update(category="own_complete_old_source_reused_exactly",
                      actual_reading="Same actor's complete prior reading at exact author source record, no new source body reread in this response.",
                      label=a["label"], own_author_scope_path=str(CANDIDATE / "source-scope.json"),
                      own_author_scope_record_digest=digest(a),
                      original_personal_anchor=a["personal_anchor_path"],
                      original_personal_pointer=a["personal_anchor_pointer"],
                      original_personal_record_digest=a["personal_anchor_record_sha256"],
                      complete_old_scope=a["prior_record_projection_without_identity"],
                      current_LQP_use=a["current_use"], own_prior_complete=a["own_prior_complete_reading"])
    elif str(p) in own_provenance:
        result.update(category="own_complete_old_provenance_reused_exactly",
                      actual_reading=own_provenance[str(p)]["own_prior_reading"],
                      scope="Formation/reading history only; current direct identity/member match, not a new proof.")
    elif p == Path(author_scope["old_source_anchors"][0]["path"]) or p == Path(author_scope["old_source_anchors"][1]["path"]):
        result.update(category="own_old_anchor_direct_selected_scope",
                      actual_reading="Own prior complete applicable scope retained; current19 exact selected records and3 provenance memberships only. Not all71old bindings rerun.")
    else:
        result.update(category="reviewer_external_authority_or_context_bytes_only",
                      actual_reading="Read and rehashed solely as an explicitly bound old identity; not inherited mathematical reading, actor role or deep execution.")
    records.append(result)

scope = {
    "actor": "/root/source_response_route", "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "role": "sole LQP author receiving one independent selected review, zero new votes",
    "review_source_body_reading_is_new_after_formal_handoff": True,
    "positive_route_paused_before_review": {
        "freeze": str(BASE.parent / "original-positive-response-route/pause-for-lqp-review/pause-freeze.json"),
        "sha256": "ffb026c6dd18537a81f050116ca5a0687792194d31aff7135e5e9ff676336b48"},
    "canonical_objects": records, "canonical_object_count": len(records),
    "review_semantic_record_count": 39, "review_nonduplicate_source_relation_count": 19,
    "own_direct_complete_source_count": 19, "own_old_provenance_count": 3,
    "source_identity_evidence": str(BASE / "intake-verification.json"),
    "old_scope_not_expanded": True, "new_primary_or_remote_gets": 0,
    "received_helpers_executed_imported_sourced": 0, "mathematical_programs": 0,
    "execution_failures": {
        "outer_display_clips": 1, "recovery": "All3affected text groups reread fully in2cd8dc/90d87e/e1f55e",
        "functions_document_write_framing_errors": 1,
        "framing_recovery": "ReferenceError root before any tool write; safe template without Markdown backticks used",
        "failed_uv_runs": 0},
    "candidate_or_review_edits": 0, "author_objections": 0, "proof_repairs": 0,
    "independent_vote_total_for_LQP": 1, "new_independent_votes_by_author": 0,
    "original_problem": "OPEN"
}
(BASE / "reception-scope.json").write_text(json.dumps(scope, ensure_ascii=False, indent=2) + "\n")

parts = re.split(r"^### Request (\d+) — ([^\n]+)\n", response, flags=re.M)
answers = {}
for i in range(1, len(parts), 3):
    answers[int(parts[i])] = {"title": parts[i+1], "text": parts[i+2].split("## 3. Independent reception")[0].strip()}
assert set(answers) == set(range(1,11))
req_lines = {int(a): b for a,b in re.findall(r"^(\d+)\. (.+)$",request,flags=re.M)}
review_answers = {int(a): b for a,b in re.findall(r"^(\d+)\. (.+)$",review_coverage,flags=re.M)}
formula_notes = re.findall(r"^### (LQP\d+) — LF(\d+)\n\n(.*?)(?=^### |^## B\.)", review_coverage, flags=re.M|re.S)
assert len(formula_notes) == 34
groups = [(1,7,1),(8,11,2),(12,14,3),(15,20,4),(21,22,5),(23,25,6),(26,29,7),(30,34,8)]
formula_rows = []
for tag, line, review_text in formula_notes:
    n = int(tag[3:])
    group = next(g for lo,hi,g in groups if lo <= n <= hi)
    formula_rows.append({"tag": tag, "main_tag_LF": int(line), "review_check": review_text.strip(),
                         "author_response_request_group": group,
                         "author_disposition": "Accepted as author after whole-main/whole-review analytic reception; no edit or additional independent vote."})
coverage = {"actor": "/root/source_response_route", "kind": "author's complete response mapping, not an independent review",
            "main_identity": identity(CANDIDATE / "original-lq-selection-and-whole-pool-prediction.md"),
            "review_identity": identity(REVIEW / "complete-independent-review.md"),
            "formula_responses": formula_rows,
            "continuous_main_blocks": [{"block":b,"LF":[int(lo),int(hi)],"review_scope":s,
                                       "author_disposition":"Entire unchanged block reread; its complete review accepted without change."}
                                      for b,lo,hi,s in data["formula_metadata"]["continuous_blocks"]],
            "request_responses": [{"group":i,"full_original_request":req_lines[i],
                                   "full_reviewer_answer":review_answers[i],
                                   "author_answer":answers[i]} for i in range(1,11)],
            "request10_tail_scope": "Attributions after request10 are included in that response; no second vote.",
            "author_objections":0, "candidate_edits":0, "proof_repairs":0, "new_independent_votes":0,
            "original_problem":"OPEN"}
(BASE / "author-response-coverage.json").write_text(json.dumps(coverage, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"scope":identity(BASE/"reception-scope.json"),"coverage":identity(BASE/"author-response-coverage.json"),
                  "canonical_records":len(records),"formula_responses":len(formula_rows),
                  "blocks":len(coverage["continuous_main_blocks"]),"requests":len(coverage["request_responses"])},indent=2))
