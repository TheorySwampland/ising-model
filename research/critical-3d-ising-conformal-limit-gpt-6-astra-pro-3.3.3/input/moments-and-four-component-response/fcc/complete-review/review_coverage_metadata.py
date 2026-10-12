"""Reviewer-authored reading/coverage metadata; no mathematical checker or imported helper."""
from pathlib import Path
from datetime import datetime, timezone
import json
import re

HERE = Path(__file__).resolve().parent
receipt = json.loads((HERE / "intake-receipt.json").read_bytes())
author_sources = json.loads((HERE / "received-fcc/fcc-source-manifest.json").read_bytes())["sources"]
prep = json.loads((HERE / "retained-own-evidence/fcc-preparation/source-reading-coverage.json").read_bytes())
old_mpc = json.loads((HERE / "retained-own-evidence/mpc-review/source-object-coverage.json").read_bytes())
prep_by_sha = {row["sha256"]: row for row in prep["records"]}
mpc_by_sha = {row["sha256"]: row for row in old_mpc["records"]}
author_by_copy = {"received-fcc/" + row["copied_path"]: row for row in author_sources}

formula_checks = [
    (1, "1", "Original ordinary terminal pool, full exposed integer restoration and supported vacuum residuals; general selected Bayes ratio retains j.", "SSG5–11; NFK/IH/OC; NPF terminal pool; LH actual completed weight"),
    (2, "1", "Conditional fair first-spin second moment equals S_Omega; C<=A_N<=W²; A_N is unnormalized and Y=A_N/V.", "CFK/NFK/SSG original physical kernel"),
    (3, "1", "P_ij<=1/2 before conditioning on Omega; d_i and A_N-C=Σa_i d_i include both ordered endpoints.", "CMS3 and original independent component colors"),
    (4, "2", "Exact full CMS10 right side C²+4J+4T; never identified with the complete physical conditional moment.", "CMS main233 / complete review207, both reread in full"),
    (5, "2", "Substitution of J<=C(A-C), T<=CA gives exactly 8CA-3C²; C<=A ensures nonnegativity.", "FCC6–7 with exact CMS10 lower theorem"),
    (6, "2", "Nonnegative pair bracket, symmetric endpoint collection, and a_i²<=C give J<=C(A-C) with no factor lost.", "Finite nonnegative mass algebra"),
    (7, "2", "Conditional Jensen for d_i² then augmented-component grouping gives T<=CA on the same kernel.", "Conditional Jensen and deterministic mass grouping"),
    (8, "3", "Original infinite critical free Z3 covariance, actual Gaussian w_R, original lambda_R and V_R; no deletion renormalization.", "CFK/NFK fixed-source construction; SG; SSG profile"),
    (9, "3", "MPC complete fixed-sector connection passage, both pairing terms, all-real ratios, exact 105 sqrt3 L4 ceiling and L1-to-L2 interpolation checked.", "MPC full390; own prior complete MPC review298; CFK F17–23; SG; GM5; SSG31"),
    (10, "4", "A_N²<=E_N M1⁴; natural h_w eta and eighth Wick ceiling yield E Y²<=sqrt315.", "SSG3–4; QAC7–8; same natural density and nonnegative-source Wick bound"),
    (11, "4", "Same-P Cauchy yields 315^(1/4) sqrt(E X²); no selected density was inserted into an unselected identity.", "FCC9–10"),
    (12, "4", "j<=B applied after the pointwise full-certificate bound yields 0<=E[jL]/V²<=8B e_R on every fixed-B all-real family.", "FCC5 and FCC11; actual OC/LH j only"),
    (13, "5", "T_N is the exact conditional mixed moment with a pre-color source v<=w; no new current prior.", "MPC mixed-kernel construction"),
    (14, "5", "f_ij=f_ji and component sums give exact Q_a and Q_b; overlapping and diagonal indices retained.", "MPC5–8; original q/coins/epsilon kernel"),
    (15, "5", "Every f is coordinatewise increasing and globally odd at fixed coins; finite-bit association induction then coin average gives nonnegative coefficients.", "MPC6 proof reproduced; no conditional-q independence"),
    (16, "5", "Independent epsilon expansion, orthogonal unordered pairs and (q_D+q_E)² give exactly factor4, including empty color classes.", "MPC8 complete proof"),
    (17, "6", "Off-diagonal disjoint unordered pairs have factor4; H_D H_E uses two distinct raw components in each distinct augmented component; all four raw components distinct.", "FCC14–16; after-q-average positivity only"),
    (18, "7", "Every discarded contribution is nonnegative after the prescribed average; separate 2CA+4CA+4CA costs give 10CA.", "FCC19–21 full collision accounting"),
    (19, "7", "Diagonal/off-diagonal expansion and E D_aD_b>=0 justify the subtraction; |Q| bounds yield 2CA.", "FCC15 and S_Omega mass identity"),
    (20, "7", "Each of i=k,i=l,j=k,j=l costs CA; common-root sign product is the joint connectivity indicator; nonnegative union overcount is harmless.", "b_i<=a_i and exact cluster grouping"),
    (21, "7", "Expand P_DP_E-H_DH_E; source domination and Σ c_D<=C give a separate 4CA variance cost.", "FCC16–17 exact epsilon variance"),
    (22, "8", "Original alpha_R w_R/lambda_R channel on actual E_beta; same record information and no latent current/color/coin oracle.", "SSG/MPC original Gaussian experiment"),
    (23, "8", "Record-measurable coefficients give signal M_v/sqrtA and independent noises of variance rho<=1; rho=0 handled without division.", "MPC17; unchanged A=lambda W/alpha"),
    (24, "8", "kappa and r4 use exactly the same original j, P, kernel and V^-2 normalization.", "Actual selected full-current law; no fresh replacement"),
    (25, "8", "Pointwise 10CA integrated against actual j gives 10B e_R; product response is exactly k kappa.", "FCC11 and FCC18; independent centered Gaussian noise"),
    (26, "9", "Projection under F/m with energy integrated under F gives denominator m+6Bk+3sqrt3 Bk²; source-moment monotonicity used conditionally; m=0 is zero.", "MPC15–20, actual natural density, FCC15–16"),
    (27, "10", "Global q-flip zero mean, exact damping, averaged leading positivity, sixth-degree AM–GM and twelfth Wick moment give sqrt31185/3; conditional Lipschitz and original strength checked.", "MPC21–23; SSG31 lower plus GM5/MPC28 upper; separate locator clarification"),
    (28, "11", "v=w makes T=V² E_N U²; same error compares the actual selected bulk moment to r4_bulk.", "FCC18 and FCC24–25"),
    (29, "11", "Only the originally stipulated fixed-B, positive-mass, original-source Binder-collapse family invokes QAC; finite delta(B/m)^8 condition and m^9/B^8 cost retained.", "QAC1–14 and complete own review225, both reread; no collapse-family existence or pool capture"),
]
main_lines = (HERE / "received-fcc/augmentation-certificate-decay-and-four-component-pool-response.md").read_text().splitlines()
tag_lines = {}
for line_number, line in enumerate(main_lines, 1):
    match = re.search(r"\\tag\{(FCC\d+)\}", line)
    if match:
        assert match.group(1) not in tag_lines
        tag_lines[match.group(1)] = line_number
assert list(tag_lines) == ["FCC" + str(i) for i in range(1, 30)]
formula_records = [{"formula": "FCC" + str(i), "candidate_tag_LF": tag_lines["FCC" + str(i)],
                    "full_review_section": section, "disposition": "PASS within stated scope",
                    "analytic_check": check, "source_contract": source, "mandatory_correction": False}
                   for i, section, check, source in formula_checks]
request_checks = [
    (1, [1,2,3], ["1"], "Both original pi priors, physical collisions, original integer restoration, proper/ordinary contract, current-only versus record-measurable selection and unchanged physical kernel."),
    (2, [4,5,6,7], ["2"], "Complete CMS source/review reread; exact full lower right side and every finite 8CA-3C² step; isolates/zero masses and no edge monotonicity."),
    (3, [8,9,10,11,12], ["3","4"], "Full MPC dependency and actual status, fixed-sector complete-connection TV, both critical ratios, all-real scope, density/Jensen constants and same-selection decay."),
    (4, [13,14,15,16], ["5"], "Fixed-coin increasing/odd proof, complete product association induction, later coin average and exact epsilon identity including shared indices."),
    (5, [17], ["6"], "Both remainder definitions, all ordered/unordered factors, four distinct original components and average-only coefficient positivity."),
    (6, [18,19,20,21], ["7","12"], "All diagonal, four cross-equality and epsilon-variance collision costs; b=0,b=a,fewer than four components and countable sums."),
    (7, [22,23,24,25,26], ["8","9","12"], "Actual same-pool observer, true selected posterior, original source/strength, measurable coefficients, exact product response, unnormalized m denominator and zero cases."),
    (8, [27], ["10"], "Fair-q mean zero, Gaussian damping, full sine error and AM–GM-before-source-comparison, sqrt31185/3, Lipschitz and correctly located original k bounds."),
    (9, [28,29], ["11"], "Exact finite QAC hypotheses and mass/ceiling powers; bulk localization only; pool upper comparison cannot pay pool lower bound or native surplus."),
    (10, list(range(1,30)), ["0","3","12","13"], "Complete countable and critical limits, actual completion, Gaussian projection, all object identities, real prior reading, dedup, authorship, pending-status chronology and received-helper nonexecution."),
]
unnumbered = [
    {"scope":"Introduction and original problem", "review_sections":["0","13"], "check":"No full selected-moment upper bound or original critical conformal-limit solution claimed."},
    {"scope":"Current measurability and ordinary completion", "review_sections":["1"], "check":"General selected Bayes ratio and narrower residual-vacuum conditional law kept distinct."},
    {"scope":"Four-component coefficients and index cases", "review_sections":["5","6","7"], "check":"Association and epsilon orthogonality precede positivity; all four cross-equalities explicitly charged."},
    {"scope":"Positive original-strength trial consequence", "review_sections":["10"], "check":"Divide by alpha before uniform small-t comparison; alpha_R may tend to zero; only scaled floors under separately paid r4>=r0."},
    {"scope":"All critical/countable/Gaussian passages", "review_sections":["3","12"], "check":"Complete-component TV is distinct from finite-path approximation on an already defined full kernel; fixed-R source/noise limits precede real-scale limits."},
    {"scope":"Bulk/pool/native nonconclusions", "review_sections":["11","13"], "check":"Testing-mass positions are not relabeled as LH auxiliary hit or original target priors; no pool fraction, kernel gap, native surplus or collapse-family existence follows."},
    {"scope":"Role and metadata histories", "review_sections":["0","13"], "check":"Candidate pending MPC historical status retained; actual MPC acceptance is post-prep source uptake; two pre-delivered locator clarifications are not mathematical repairs or new votes."},
]
coverage = {"reviewer":"/root/main_frontier_audit", "candidate":"FCC-v1",
            "compiled_utc":datetime.now(timezone.utc).isoformat(),
            "candidate_sha256":"87df3bba44528c8fd59e8b8869d4f9fbc03f65b89ef89d8d695c7d22407d0a1e",
            "scope":"All 29 formulas, all 10 review-request groups and all unnumbered arguments; detailed analytic proof is the complete review, not this metadata table.",
            "verdict":"PASS within stated scope", "mandatory_corrections":0, "unresolved_blockers":0,
            "candidate_mathematical_repairs":0, "formula_count":29, "request_group_count":10,
            "formulas":formula_records,
            "request_groups":[{"group":group,"formulas":["FCC"+str(i) for i in indices],"review_sections":sections,
                               "disposition":"PASS within stated scope","complete_scope_checked":check}
                              for group,indices,sections,check in request_checks],
            "unnumbered_coverage":unnumbered,
            "edge_cases":["w nonzero and V>0", "zero prior sectors", "all physical mark collisions", "isolated vertices and zero component mass", "b=0", "b=a", "fewer than four raw components", "empty color classes", "rho=0", "m=0 including B=0", "countably many components at fixed summable source", "alpha_R tending to zero", "conditional Binder-collapse family only"],
            "metadata_not_mathematical_test":True, "received_helper_execution":False,
            "old_or_other_candidate_votes_added":0, "original_problem":"OPEN"}
(HERE / "formula-and-request-coverage.json").write_text(json.dumps(coverage, ensure_ascii=False, indent=2)+"\n")

full_rereads = {
    "cms-main.md":[[1,130],[131,233]], "cms-review.md":[[1,105],[106,207]],
    "mpc-main.md":[[1,140],[141,270],[271,390]], "qac-main.md":[[1,170]],
    "qac-review.md":[[1,120],[121,225]],
}
targeted_rereads = {
    "cfk-main.md":[[155,270],[271,350]], "cfk-review.md":[[105,211]],
    "ssg-main.md":[[18,143],[333,402]], "gm-main.md":[[1,95]],
}
metadata_sources = {"ssg-roles.md","mpc-roles.md","mpc-review-request.md","mpc-source-manifest.json","mpc-author-freeze.json"}
contracts = {
    "gm":"Only original homogeneous Gaussian GM5 is adopted; IIC mass theorem remains a different law.",
    "fra":"Previously fully read deduplication context: root-mass-biased FK and single-current attachment, not actual two-current physical posterior.",
    "swq":"Previously fully read fixed-support original-mu experiment; not transferred to selected physical K_G(N).",
    "scpp":"Previously fully read single-current positive component plus independent original spins; different experiment.",
    "peer335-rp":"Previously fully read original common-output likelihood/filter and root-relative source law; not this selected kernel.",
    "sg":"Actual critical free-state MMS/IR and all-integer susceptibility lower bound; no unread strict refinement adoption.",
    "cfk":"Original marked current/q/augmentation/physical law, complete component TV and fixed summable-source recovery; no cylinder-only global passage.",
    "nfk":"Exact natural physical h_w eta, original integer-prefix and physical-kernel restoration; no fresh replacement.",
    "npf":"Actual full terminal pool and original completion/loss contract; no fresh-law conclusion newly claimed by FCC.",
    "lh":"Normalized actual auxiliary hit and original answered-loss density; no identification with FCC's four testing positions.",
    "ssg":"Original source-biased physical density, current conditional kernel, actual completion, moment ceilings and original Gaussian lower comparison.",
    "cms":"Exact full CMS10 lower certificate and current-only versus record-only corollary distinction; no adoption of its unpaid positive geometry.",
    "qac":"Finite selected moment with original nonnegative source, actual B,m,delta and exact fixed-family hypotheses; no selected CLT or native surplus.",
    "mpc":"Entire fixed proof of mixed coefficient positivity, complete-sector critical raw decay, original same-pool Gaussian trial and its exact role history.",
}
source_records = []
for copy in receipt["received_files"]:
    name = Path(copy["received_copy"]).name
    record = {k:copy[k] for k in ("original_absolute_path","received_copy","bytes","LF","CR","sha256","git_blob")}
    record["raw_bytes_verified"] = True
    record["reading_or_vote_inherited_from_author_or_root"] = False
    record["new_ancestor_vote"] = False
    if copy["received_copy"] in author_by_copy:
        author = author_by_copy[copy["received_copy"]]
        previous_prep = prep_by_sha.get(copy["sha256"])
        previous_mpc = mpc_by_sha.get(copy["sha256"])
        assert previous_prep or previous_mpc or name == "mpc-author-freeze.json", name
        record["cumulative_personal_complete_body_read"] = True
        if name in full_rereads:
            record["current_semantic_category"] = "previous_personal_full_source_completely_reread"
            record["current_full_body_ranges"] = full_rereads[name]
        elif name in targeted_rereads:
            record["current_semantic_category"] = "previous_personal_full_source_with_targeted_reread"
            record["current_targeted_body_ranges"] = targeted_rereads[name]
        elif name in ("root-agents.md","own-problem.md"):
            record["current_semantic_category"] = "complete_instruction_or_original_obligation_reread"
            record["current_full_body_ranges"] = [[1,copy["LF"]]]
        else:
            record["current_semantic_category"] = "previous_personal_full_read_reused_without_new_whole_body_display"
            record["current_full_body_ranges"] = []
        record["object_kind"] = "prior_role_or_manifest_metadata" if name in metadata_sources else ("instruction_or_problem" if name in ("root-agents.md","own-problem.md") else "mathematical_source_or_complete_review")
        if previous_prep:
            record["own_prior_scope_pointer"] = "retained-own-evidence/fcc-preparation/source-reading-coverage.json#id=" + previous_prep["id"]
            record["previous_phase_scope"] = {"category":previous_prep["current_semantic_category"],"actual_ranges":previous_prep["current_actual_body_read_ranges"],"cumulative_complete":previous_prep["cumulative_complete_body_understanding"]}
            record["fixed_source_binding"] = previous_prep["fixed_source_binding"]
        elif previous_mpc:
            record["own_prior_scope_pointer"] = "retained-own-evidence/mpc-review/source-object-coverage.json#index=" + str(previous_mpc["index"])
            record["previous_phase_scope"] = {"category":previous_mpc["reviewer_semantic_category"],"actual_scope":previous_mpc["actual_scope"]}
            record["fixed_source_binding"] = {"repository_ref":previous_mpc.get("repository_ref"),"repository_path":previous_mpc.get("repository_path"),"git_blob":copy["git_blob"]}
        else:
            record["own_prior_scope_pointer"] = "retained-own-evidence/mpc-review/source-reading-and-scope.md#2"
            record["previous_phase_scope"] = "Entire actual 581-LF original MPC author freeze personally read during MPC review; original 52 bound objects freshly reverified in FCC intake."
            record["fixed_source_binding"] = {"immutable_author_freeze_sha256":copy["sha256"]}
        stem = name.replace("-main.md","").replace("-review.md","")
        if name.startswith("mpc-"):
            stem = "mpc"
        if name == "ssg-roles.md":
            stem = "ssg"
        record["adoption_or_dedup_scope"] = contracts.get(stem,"Exact prior instruction, original obligation or role/identity metadata only.")
    else:
        record["current_semantic_category"] = "current_complete_received_object_read"
        record["current_full_body_ranges"] = [[1,copy["LF"]]]
        record["cumulative_personal_complete_body_read"] = True
        record["object_kind"] = "received_metadata_helper_TEXT_ONLY" if name == "fcc_metadata.py" else "candidate_or_formally_delivered_role_identity_object"
        if name == "augmentation-certificate-decay-and-four-component-pool-response.md":
            record["first_full_body_ranges"] = [[1,105],[106,205],[206,301]]
            record["current_full_body_ranges"] = [[1,105],[106,205],[206,301]]
            record["additional_targeted_rereads"] = [[1,105]]
        if name == "fcc-source-manifest.json":
            record["current_full_body_ranges"] = [[1,285],[286,539]]
        record["scope_note"] = "Full received object read after FCC preparation freeze. Exact role/manifest descriptions do not confer mathematical reading of separately named ancestors. Helper is text only and never executed or imported."
    source_records.append(record)

evidence_records = []
for copy in receipt["retained_own_evidence_copies"]:
    record = {k:copy[k] for k in ("original_absolute_path","received_copy","bytes","LF","CR","sha256","git_blob")}
    record["category"] = "own_previous_frozen_reading_or_review_evidence"
    record["actual_current_scope"] = "Prior personal complete scope reused; current exact byte comparison and copy only, not a new entire body display."
    if copy["received_copy"].endswith("mpc-review/source-reading-and-scope.md"):
        record["actual_current_scope"] = "Entire 100 LF reread in this FCC review to recover own GM/FRA/RP actual full-reading and fixed GET scope."
    if copy["received_copy"].endswith("mpc-review/source-object-coverage.json"):
        record["actual_current_scope"] = "Structured read of top-level keys and all six GM/FRA/peer335-RP main/review records; remainder reused from own earlier frozen complete metadata reading."
    record["new_vote"] = False
    evidence_records.append(record)

source_coverage = {
    "reviewer":"/root/main_frontier_audit", "candidate":"FCC-v1",
    "compiled_utc":datetime.now(timezone.utc).isoformat(),
    "received_objects_including_three_freezes":48, "author_source_copies":34,
    "mathematical_source_or_review_bodies":27, "all_27_personally_complete_before_this_intake":True,
    "source_bodies_completely_reread_now":5, "their_LF":1225,
    "source_bodies_targeted_reread_now":4, "their_distinct_targeted_LF":594,
    "current_math_source_LF_excluding_candidate":1819,
    "source_metadata_or_role_objects":5, "instruction_or_original_problem_objects":2,
    "new_primary_GETs":0, "new_repository_GETs":0, "new_mathematical_source_bodies_first_read_in_this_review":0,
    "helper_policy":"The entire received helper159 is text-only. Only independently authored reviewer metadata scripts execute through uv.",
    "source_stage_note":"Previous_phase_scope fields retain their original phase-relative wording. They are not new FCC reading claims or another agent's identity.",
    "old_locator_clarification":"CFK review is actual211 LF, not226; SSG31 supplies only lower Gaussian comparison, GM5/MPC28 upper. Separate delivered clarification is bound unchanged.",
    "received_records":source_records, "retained_own_evidence_records":evidence_records,
    "primary_scope_pointer":"retained-own-evidence/fcc-preparation/primary-source-provenance.json",
    "unread_or_unadopted":["root MCE", "selected subsequent pool candidates", "AE main/review", "new strict-SG refinement", "unrecovered SCL whole body", "TPG later versions as FCC premises", "new whole primary/typed-FK/Burton–Keane ancestry audit"],
    "original_problem":"OPEN", "current_FCC_author":False,
    "votes":"One new FCC review only on completion; preceding QAC/ACM/MPC/MSB reviews remain their original separate votes. No source or acceptance vote is duplicated."}
(HERE / "source-object-coverage.json").write_text(json.dumps(source_coverage, ensure_ascii=False, indent=2)+"\n")
print(json.dumps({"formula_records":len(formula_records),"request_groups":len(request_checks),
                  "received_scope_records":len(source_records),"own_evidence_records":len(evidence_records),
                  "first_read_mathematical_sources":0,"current_full_source_LF":1225,"current_selected_source_LF":594,
                  "math_program":False},ensure_ascii=False))
