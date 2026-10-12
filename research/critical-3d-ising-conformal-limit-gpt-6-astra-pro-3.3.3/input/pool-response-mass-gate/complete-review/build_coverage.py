"""Own documentary coverage metadata from completed analytic review; no mathematical tests."""
from pathlib import Path
import collections
import datetime
import hashlib
import json
import re

HERE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/mgc-review")
RECEIVED = HERE / "received"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def ident(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}

def write_new(path, value):
    assert not path.exists()
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

history = json.loads((HERE / "source-identity-and-history.json").read_text(encoding="utf-8"))
intake = json.loads((HERE / "intake-receipt.json").read_text(encoding="utf-8"))
locations = {x["tag"]: x["LF"] for x in history["main_formula_locations"]}
formula_notes = [
 ("MGC1", "§2", "Original Gaussian w, W, lambda, V and fixed p; all real R>=1, no altered profile or coupling uniformity."),
 ("MGC2", "§2", "Both original ordered priors, original V normalization, repeated physical marks, generating source and second vacuum current retained."),
 ("MGC3", "§2", "Actual raw complete components with isolates; X,Y,T use the full K_G and legal pre-color record source, not a fresh H law."),
 ("MGC4", "§2", "MCE natural h_w L2/nonnegative-source moment inputs give original-law exponentials; no selected independence or pointwise density ceiling."),
 ("MGC5", "§2", "Same-P PPD12/19 give T>=0, T<=W_E²A_N and E(W_E/lambda)²<=2/p² with fixed-source GM external square intact."),
 ("MGC6", "§2,§7", "Original H_par only; genuine padding gives Z_E<=p^-2 E[X|H_par], not realized X and not conditioning on j."),
 ("MGC7", "§3", "Probability space, nonnegative variables, finite second/exponential moments; K=0 implies Z=0."),
 ("MGC8", "§3", "Finite original Lq norm, fixed q>2, q'=q/(q-1),1/q+1/2+1/r=1; infinity branch explicit."),
 ("MGC9", "§3", "Full weighted-tail lemma proved by low/high Y split with T=2cr log(eL); exact K,A powers and both L exponents."),
 ("MGC10", "§3", "Hölder q/q' and Z^q'1_{Z>L}<=L^(q'-2)Z² yield K^(1/q')L^(-b), not sqrtK in this term."),
 ("MGC11", "§3", "Hölder q/2/r; y^r exp(-y/c) decreases past cr; high part gives A^(1/r)T(eL)^-2. Integrability and zero-density branches checked."),
 ("MGC12", "§4", "Original T/(lambda V W_E) with zero convention; positive generating mark ensures actual W_E>0; same j and beta."),
 ("MGC13", "§4", "D<=ZY; substitute c8,r2,K2/p²,A3 to get32 andsqrt6. Uniform in R/alpha within unchanged original law and bounded j."),
 ("MGC14", "§4", "Assume genuine uniform J floor first, choose one L from epsilon, retain it on the whole specified family."),
 ("MGC15", "§4", "Strictly smaller positive j0 than liminf on a tail; fixed L; converse by J>=J_L. No family or positivity manufactured."),
 ("MGC16", "§5", "Same output norm-one coefficients, fixed-record Lipschitz, empty-pool F1/2/T0; no extra observation or intensity change."),
 ("MGC17", "§5", "Full q reversal centers U; Gaussian averaging e^-t², sine-error ceiling t4 alpha² W_E²Y/(3lambda²), gate and E jY<=3B reproduce PPD."),
 ("MGC18", "§5", "B>0 follows from genuine J floor; one t>0 depends only fixed j0,B,L,alpha0, not R or output."),
 ("MGC19", "§5", "Positive term>=e^-1t²alpha j0/2; error<=e^-1t²alpha j0/4; final1/4 verified analytically."),
 ("MGC20", "§5", "Conditional expectation under F/m, square integrated against F; visible bounded centered T and Cauchy yield r²/m, then m<=B and1/16. Alpha² scale only."),
 ("MGC21", "§6", "Abstract n^-2 event with Z=n,Y1,j=n or1: all second/exponential/norm/mass calculations independently reconstructed."),
 ("MGC22", "§6", "For n>L weighted tail exactly1; probability-space Lq<=L2 for1<=q<=2. Not an Ising realization or contradiction to uniform bounded B."),
 ("MGC23", "§7", "Original V²-normalized unnormalized kappa; exact FCC/PPD four-component part and nonnegative coefficient sub-polynomial upper direction."),
 ("MGC24", "§7", "Exact old MCE D_s; first fieldH_par,second full pre-color field leavesY, with no independence."),
 ("MGC25", "§7", "Pointwise domination before multiplying j; MCE s1 orq' then Hölder gives log exponent2-1/q', D1=32+768e^-2; q>1 and zero/d>1 branches."),
 ("MGC26", "§8", "MPC all-real d bound inserted into entire eventually increasing d^a log(e/d)^b; exact density growth windows and necessary-only cost."),
 ("MGC27", "§8", "lambda²/V times ZD equals T/V² before averaging. Random Z remains; kappa decay does not upper-bound J or optimal prediction."),
]
formulas = [{"formula": tag, "candidate_tag_LF": locations[tag], "report_section": section,
             "analytic_check_and_scope": note, "result": "PASS within the stated contract",
             "mandatory_correction": None, "candidate_repair": False}
            for tag, section, note in formula_notes]
assert len(formulas) == 27
partitions = [
 (1,8,"Author-stage source disposition and limited new conclusion; no positivity."),
 (9,24,"Original state/profile, both priors, physical marks, counts and unchanged kernel/history."),
 (25,43,"Pre-color data, legal source, unnormalized measure and exact moment premise."),
 (44,60,"Same original-P pool budgets and precise coarse parity conditional bound."),
 (61,86,"Full abstract lemma assumptions, exponents, finite norm and theorem statement."),
 (87,105,"Every low/high proof line, integrability, zero cases and uniform rate."),
 (106,117,"Actual D,J,J_L definitions, positive/zero weight convention."),
 (118,130,"Pointwise application, exact constants, uniformity and Lq response-only scope."),
 (131,146,"Fixed-family gate and liminf equivalence with strict floor and preserved quantifiers."),
 (147,170,"Legal actual unit-noise observable, range/Lipschitz and full old sine input."),
 (171,191,"One fixed t, exact constants, finite-measure conditional energy and no Lq extension."),
 (192,208,"Entire abstract endpoint construction, calculations, positive mass and nonrealization."),
 (209,218,"Exact unscaled normalization and FCC sub-polynomial source object."),
 (219,245,"Two-field application, all constants, original density Hölder, zero and large-d branches."),
 (246,266,"All-real rate, whole-function monotonicity, growth/necessary costs and random-unit distinction."),
 (267,278,"All source/current/Gaussian/gate limits, roles, programs and entire original nonconclusion."),
]
assert partitions[0][0] == 1 and partitions[-1][1] == 278
assert all(partitions[i][1]+1 == partitions[i+1][0] for i in range(len(partitions)-1))
body = [{"LF_range": [a,b], "complete_review": text, "result": "PASS within scope"}
        for a,b,text in partitions]
note_locations = {x["tag"]: x["LF"] for x in history["historical_note_formula_locations"]}
note_map = [
 ("G1","MGC7","Same abstract moment premises."),
 ("G2","MGC8","Exponent identities; historical note lacks explicit finite norm, final main explicitly supplies it before its own freeze."),
 ("G3","MGC9–10","Both terms, threshold and low-part K exponent."),
 ("G4","MGC11","Exponential weighted monotonicity and r-root."),
 ("G5","MGC13","Bounded specialization before K=2/p²."),
 ("G6","MGC3,5,12","Exact original-law variables/kernel and zero convention."),
 ("G7","MGC13–15","Real-pool constants, fixed gate conditional on actual response floor."),
 ("G8","MGC21–22","All endpoint expectations/norm/mass and abstract-only scope."),
 ("G9","MGC6","Actual unselected coarse conditional bound."),
 ("G10","MGC25","Bounded branch, D1 and no j moved through conditioning."),
 ("G11","MGC24–25","Fixed q>1 cost and exact inherited D_s."),
 ("G12","MGC26–27","Whole-function all-real substitution, distinct weighted response normalization."),
]
note_rows = [{"formula": a, "tag_LF": note_locations[a], "current_main_relation": b,
              "analytic_check": c, "historical_status_preserved": True} for a,b,c in note_map]
request_text = (RECEIVED / "complete-independent-review-request.md").read_text(encoding="utf-8").splitlines()
request_rows = []
request_sections = ["§1–2","§3","§4","§4","§5","§6","§7","§8","§9","§1,§10"]
for n,line in enumerate(request_text,1):
    match = re.match(r"^(\d+)\.\s+(.*)$", line)
    if match:
        number = int(match.group(1))
        request_rows.append({"group": number, "request_LF": n, "complete_original_request_text": match.group(2),
                             "report_sections": request_sections[number-1], "result": "PASS within explicit scope",
                             "mandatory_correction": None})
assert len(request_rows) == 10 and [x["group"] for x in request_rows] == list(range(1,11))
coverage = {
    "candidate": "MGC-v1","reviewer": "/root/source_response_route",
    "basis": "Completed personal analytic full review; program only serializes coverage and text identities.",
    "candidate_main": ident(RECEIVED / "uniform-pool-response-mass-gate-and-density-cost.md"),
    "complete_main_readbacks": [[[1,140],[141,278]],[[1,145],[146,278]]],
    "formulas": formulas, "all_unnumbered_main_text_partitions": body,
    "historical_note": {"LF":141,"complete_read":True,"formulas":note_rows,
                        "all_text_partitions":[[1,50],[51,80],[81,92],[93,135],[136,141]],
                        "history_rule":"Old note pending/finiteness wording not rewritten; final main has complete finite-norm premise."},
    "complete_request_groups": request_rows,
    "verdict": "PASS within exact stated scope", "mandatory_corrections":0,
    "blocking_issues":0,"candidate_repairs":0,"new_ancestor_votes":0,"MGC_votes":1,"original_problem":"OPEN",
}
write_new(HERE / "formula-and-request-coverage.json", coverage)

current_ranges = {
 "received/uniform-pool-response-mass-gate-and-density-cost.md":[[1,140],[141,278],[1,145],[146,278]],
 "received/derivation-notes.md":[[1,141]], "received/source-reading-and-contributions.md":[[1,50]],
 "received/complete-independent-review-request.md":[[1,18]], "received/author-readback-record.md":[[1,16]],
 "received/README.md":[[1,9]], "received/candidate-freeze.json":[[1,368]],
 "received/source-manifest.json":[[1,240],[241,480]], "received/source-copy-config.json":[[1,186]],
 "received/pre-freeze-validation.json":[[1,17]], "received/mgc_metadata.py":[[1,119]],
 "received/sources/PPD-main.md":[[230,296],[1,145],[146,229]],
 "received/sources/MCE-author-acceptance.md":[[1,19]],
}
source_manifests = {"received/sources/PPD-author-freeze.json","received/sources/MCE-author-freeze.json",
                    "received/sources/MCE-review-freeze.json"}
source_dict = {x["received_path"]:x for x in history["sources"]}
object_rows = []
for row in intake["objects"]:
    name = row["received_path"]
    assert all(ident(HERE/name)[k] == row[k] for k in KEYS)
    if name in current_ranges:
        category = "current_complete_text_body_or_metadata"
    elif name in source_manifests:
        category = "historical_manifest_identity_only_current"
    else:
        category = "prior_own_complete_semantic_reused_exact_bytes"
    object_rows.append({
        "path":name,"original_author_path":row["original_author_path"],**{k:row[k] for k in KEYS},
        "reading_category":category,"actual_current_full_display_ranges":current_ranges.get(name,[]),
        "earlier_personal_identity_matches":row["earlier_exact_byte_matches_in_own_preparation_or_PPD_review"],
        "original_source_path":source_dict.get(name,{}).get("original_source_path"),
        "new_post_preparation_source_body":name=="received/sources/MCE-author-acceptance.md",
        "role_rule":"MGC root sole author; source roles/old personal reading and votes preserved separately.",
        "received_helper_execution_or_import":False,
        "special_scope":("Complete static helper text only; no execution." if name.endswith("mgc_metadata.py") else
                         "Earlier full SSG reading reused; current rg symmetry lines are navigation/targeted text only."
                         if name=="received/sources/SSG-main.md" else
                         "Historical source pending/acceptance stage retained; no vote transferred."),
        "review_result":"Identity and stated reading/source scope checked",
    })
assert len(object_rows) == 37
extra_rows = []
for row in history["extra_evidence_copies"]:
    name=row["retained_path"]
    extra_rows.append({**row,
        "actual_current_complete_read":name=="prior-ppd-review/source-reading-and-scope.md",
        "current_read_ranges":[[1,80]] if name=="prior-ppd-review/source-reading-and-scope.md" else [],
        "prior_personal_scope":"Original personal full reading/readback preserved; manifests are identity references, not a new semantic reread.",
        "purpose":"Exact independent-preparation, later PPD source disposition/SWQ-SCPP history or FCC identity anchor.",
        "received_helper_execution_or_import":False})
objects = {
 "candidate":"MGC-v1","reviewer":"/root/source_response_route",
 "author_objects_including_manifest":37,"source_count":26,
 "candidate_object_reading_categories":dict(collections.Counter(r["reading_category"] for r in object_rows)),
 "source_categories":{"current_complete_body":2,"prior_personal_complete_semantic":21,"historical_manifest_identity":3},
 "objects":object_rows,"extra_prior_evidence":extra_rows,"extra_evidence_count":13,
 "full_original_source_identity_check":"source-identity-and-history.json",
 "original_old_bindings_checked":[48,30,63,71],"original_old_binding_total":212,
 "own_prep_and_PPD_review_rechecked":[51,74],"identity_differences":0,
 "history_clarification":"SWQ/SCPP were unread at old PPD prep, then personally full941LF in PPD review; RP remains unread. New review clarifies own MGC prep wording without modifying it.",
 "new_primary_GETs":0,"received_helpers_executed_or_imported":False,"mathematical_programs":False,
 "selected_LPO_RPF_HV_IRM_J_or_root_followon_read":False,"original_problem":"OPEN",
}
write_new(HERE / "source-object-coverage.json", objects)
stage = {
 "recorded_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "status":"Coverage/prose stage after completed analytic review; final freeze is authoritative for final byte identities.",
 "own_uv_metadata_invocations_so_far":3,"formula_count":27,"request_groups":10,
 "complete_main_partitions":16,"historical_note_formulas":12,"author_objects":37,
 "source_count":26,"extra_evidence":13,"candidate_object_reading_categories":objects["candidate_object_reading_categories"],
 "current_verdict":"PASS within exact stated scope","mandatory_corrections":0,"blocking_issues":0,"candidate_repairs":0,
 "mathematical_programs":False,"received_helper_execution_or_import":False,
 "files":[{"path":name,**ident(HERE/name)} for name in (
   "complete-independent-review.md","source-reading-and-scope.md","contact-and-execution.md",
   "formula-and-request-coverage.json","source-object-coverage.json","source-identity-and-history.json","intake-receipt.json")],
}
write_new(HERE/"coverage-stage-receipt.json",stage)
print(json.dumps(stage,ensure_ascii=False))
