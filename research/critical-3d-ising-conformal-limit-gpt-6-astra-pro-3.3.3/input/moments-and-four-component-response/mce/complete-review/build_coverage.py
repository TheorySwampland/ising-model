"""Self-authored document bookkeeping; no mathematical checking or helper imports."""
from pathlib import Path
import datetime
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
MAIN = HERE / "received/current-certificate-exponential-tail-and-density-cost.md"
data = MAIN.read_bytes()
lines = data.decode().splitlines()
observed = []
for number, line in enumerate(lines, 1):
    match = re.search(r"\\tag\{MCE(\d+)\}", line)
    if match:
        observed.append((int(match.group(1)), number))
assert [number for number, _ in observed] == list(range(1, 28))
tag_lines = dict(observed)


def save_unfrozen(filename, value):
    assert not (HERE / "review-freeze.json").exists(), "Do not change frozen coverage"
    with (HERE / filename).open("w", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, indent=2, ensure_ascii=False)
        stream.write("\n")


checks = [
    (1, [9, 18], "Same full Gaussian, original positive V and two ordered pi priors; physical repeated marks retained.",
     "SSG1; MPC1 and MPC13. Lambda in MCE5 means the original sum w(z)G(0,z), not a new normalizer."),
    (2, [18, 26], "All complete positive integer-current components including isolates; nonnegative C_N and fixed-R bound C_N<=W^2.",
     "Actual sourced-plus-vacuum marked P; ordinary completion is appended without changing N."),
    (3, [26, 44], "CMS10 conditional square and same K_G(N) given all pre-color data; actual marginal h_w eta and L2 bound sqrt3.",
     "CMS10-11; SSG3-4; CFK F11-14. Independence is only under reference eta."),
    (4, [37, 44], "All integer orders follow from nonnegative coefficient domination by exp(z^2/2); (2n)!/(2^n n!)=(2n-1)!!.",
     "QAC2-3; same-reviewer prior bounded Newman primary reading; no signed source, higher Ursell, or actual spectator extension."),
    (5, [46, 55], "MPC original-prior first moment retains both bubble/V and 2 lambda^2/V; actual all-real R^(-1/3) rate.",
     "MPC27-28 and35-36, its complete fixed-source passage and actual final full review. Not needed for abstract moment inequalities."),
    (6, [59, 65], "Raising the CMS inequality and Jensen with convex exponent n/2 for every integer n>=2; odd n allowed.",
     "Fixed-R deterministic bounded source gives conditional integrability before uniform moment estimates."),
    (7, [67, 77], "Average P, retain h_w, Cauchy against eta, use only eta independence and all-order even moment ceiling.",
     "E X^n<=sqrt3(2n-1)!!; n=2 gives d^2<=3sqrt3 and d<=3. No invalid n=1 Jensen."),
    (8, [79, 87], "Monotone nonnegative finite partial sums; exact Gaussian-square series with only 1+t removed.",
     "The bound establishes rather than assumes the MGF; 0<=t<1/2."),
    (9, [87, 95], "At t=1/4 use (2n-1)!!<=2^n n!, sum n>=2 is at most sqrt3/2, 1+d/4<=7/4.",
     "Uniform constant3 and Markov tail under original P, valid without d<=1."),
    (10, [99, 108], "T=4p log(e/d)>=4p; x^p exp(-x/4) decreases on the tail; integrate the exponential moment.",
     "Every fixed real p>=2, 0<d<=1; no unproved density or tail identity."),
    (11, [108, 118], "Small part T^(p-1)d plus tail divided by d L^(p-1), with d^(p-1)L<=dL<=1.",
     "Exact A_p; d=0 zero, d>1 not in log domain; all fixed positive moments vanish if d vanishes."),
    (12, [120, 127], "Substitute p=2: A_2=8+192/e^2 and E X^2<=A_2 d log(e/d).",
     "Subsequent strengthening of unchanged MPC33, not an amendment or inherited vote."),
    (13, [131, 139], "Each actual pool source mass v_beta(K)<=W_K; mixed certificate and CW fourth-power sum bounded by X_N^2.",
     "Pre-color original-current dependence allowed; legal observation measurability remains an extra MPC interface."),
    (14, [141, 160], "Pointwise j<=B multiplies MCE12 on exactly P; no change of law.",
     "0<d<=1, zero branches elsewhere, actual sector bound only; unnormalized selected integral."),
    (15, [148, 160], "Holder q,q' and MCE11 with p=2q' give exponent (2q'-1)/q'=2-1/q'=1+1/q.",
     "J=||j||Lq(P), q fixed>1; q=infinity returns bounded case; no q=1 claim or mass lower bound."),
    (16, [162, 172], "Substitute the whole increasing d log(e/d) at d<=CR^(-1/3); logarithm alone cannot be bounded this way.",
     "Every sufficiently large real R and B_R=o(R^(1/3)/log R). Requires MCE5, the separately adopted MPC28/36 input."),
    (17, [174, 182], "For a=1/q', b=2-1/q', derivative sign is a-b/log(e/d)>0 eventually.",
     "Correct real-scale/log powers, fixed-q constants and sufficient J_R growth range; no Binder or alpha relation."),
    (18, [184, 192], "Rearrange MCE16 under the same g_R>=g0>0 and j<=B_R.",
     "One-way necessary density allowance only; no attaining construction, sharpness, or physical response floor."),
    (19, [196, 204], "Fair first-spin signs give conditional mean0; A_N is conditional variance and q,Omega-average of sum_D W_D^2.",
     "Same K_G(N), fixed original V, no latent component becomes observed."),
    (20, [206, 217], "Jensen for every n>=1, Cauchy retaining h_w, unused replica integrates1; sqrt((4n-1)!!)<=4^n n!.",
     "Actual original physical marginal, no conditional replica independence or pointwise h_w bound."),
    (21, [219, 229], "Nonnegative series gives E exp(Y/8)<=1+sqrt3<3; X>=0 and common-P Cauchy give sum exponential bound.",
     "No X,Y independence and no small first moment of Y assumed."),
    (22, [231, 241], "T=32rL, XY<=Z^2/4 and z^(2r)exp(-z/16) decreases beyond T for every fixed real r>=1.",
     "Tail at most3*4^(-r)*(32r)^(2r)*L^(2r)*(d/e)^(2r); zero product handled directly."),
    (23, [241, 250], "Small part<=dT^(2r-1); divide tail by dL^(2r-1), use d^(2r-1)L<=1.",
     "Exact D_r, same zero and d>1 scope; all fixed real r>=1, no small EY premise."),
    (24, [252, 265], "Bounded case r=1; Lq case r=q' plus original-P Holder gives same density/log exponents.",
     "Rate substitution via complete expression. Separate actual physical remainder domination by C_N A_N required."),
    (25, [269, 275], "Ordinary P-conditional expectations on two arbitrary pre-color sub-sigma-fields.",
     "They need not coincide or be nested; not selected-law means."),
    (26, [277, 286], "Tower preserves E barX=d; separate Jensen preserves exponentials, Cauchy on common P controls their sum.",
     "No equality of conditional laws or independence; full second sigma-field permits original Y_N."),
    (27, [288, 297], "Repeat the identical small/tail split using only nonnegativity, E barX=d and sum exponential bound.",
     "Same D_r for all real r>=1; j need not be measurable for either field; optional a_R uses separately paid pointwise domination."),
]
formula_rows = []
for number, proof_lf, check, boundary in checks:
    formula_rows.append({"formula": f"MCE{number}", "actual_tag_LF": tag_lines[number],
                         "manuscript_argument_LF": proof_lf,
                         "analytic_check": check, "scope_or_dependency": boundary,
                         "conclusion": "verified as stated", "mandatory_corrections": 0,
                         "reviewer_supplied_candidate_repairs": 0})

whole_ranges = [
    (1, 6, "Title, formation-time pending history, exact raw-certificate question and OPEN boundary"),
    (7, 56, "Original law, source conventions, full kernel, all four old interfaces and rate dependency"),
    (57, 96, "Every integer moment, odd n, d bound, full exponential-series argument and Markov tail"),
    (97, 128, "All fixed real higher powers, exact threshold constants, all d branches and lower powers"),
    (129, 161, "Actual current-dependent pool/density domination, Lq norm law and mass normalization"),
    (162, 193, "Whole-expression monotonicity, all-real rates, growing density range and one-way cost"),
    (194, 266, "Conditional physical variance, factorial bounds, sum exponential and mixed moments/densities"),
    (267, 298, "Two arbitrary information fields, conditional means, same tail proof and optional extra domination"),
    (299, 307, "Fixed-law limits, physical nonconclusions, sole authorship, later actual MPC disposition"),
]
covered = set()
body_rows = []
for start, end, scope in whole_ranges:
    covered.update(range(start, end + 1))
    body_rows.append({"LF": [start, end], "all_unnumbered_and_numbered_text_covered": True,
                      "scope": scope, "review_disposition": "verified within stated scope"})
assert covered == set(range(1, len(lines) + 1))

groups = [
    (1, 5, list(range(1, 6)), "Full original law/source interfaces, precise QAC all-order input, separately accepted MPC rate"),
    (2, 7, [6, 7], "All integer conditional Jensen, correct independent reference, normalizations and integrability"),
    (3, 9, [8, 9], "Nonnegative series, exact removed coefficients, constant3 and original-law tail"),
    (4, 11, [10, 11, 12], "Every real p>=2, threshold calculus, A_p, zero/large d and all positive powers"),
    (5, 13, [13, 14, 15], "Actual raw mixed/CW domination, bounded/Lq density, true P and selected mass"),
    (6, 15, [16, 17, 18], "Whole-function rate substitution, fixed-q constants, sufficient growth and necessary cost"),
    (7, 17, [19, 20, 21], "Conditional mean zero/variance identity, marginal moment, factorial and sum exponential"),
    (8, 19, [22, 23, 24], "Every real mixed power, D_r, density costs and separate remainder prerequisite"),
    (9, 21, [25, 26, 27], "Unrelated information fields, common original probability, outer density and pointwise interface"),
    (10, 23, list(range(1, 28)), "Whole307LF, all30+freeze, old/new source/roles, CFK/FRA dedup, limits and actual execution"),
]
request_rows = [{"request_group": number, "actual_request_LF": request_lf,
                 "formulas": [f"MCE{n}" for n in formulas], "complete_scope": scope,
                 "report_section": number, "disposition": "PASS within stated scope",
                 "mandatory_corrections": 0, "unresolved_review_blockers": 0}
                for number, request_lf, formulas, scope in groups]
save_unfrozen("formula-and-request-coverage.json", {
    "kind": "Complete personal analytic MCE-v1 formula, unnumbered text and request coverage",
    "recorded_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "main_sha256": hashlib.sha256(data).hexdigest(), "actual_main_LF": len(lines),
    "formula_count": len(formula_rows), "request_group_count": len(request_rows),
    "formulas": formula_rows, "whole_manuscript_partition": body_rows,
    "request_groups": request_rows, "all_main_lines_covered": True,
    "mathematical_program": False,
    "metadata_script_scope": "Only verifies document tag/line coverage structure. All proof checks are this reviewer's written analytic reasoning, not program results.",
    "candidate_repairs": 0, "final_disposition": "PASS within the exact stated scope"})

receipt = json.loads((HERE / "intake-receipt.json").read_text())
source_reconciliation = json.loads((HERE / "source-identity-reconciliation.json").read_text())
source_by_path = {row["received_path"]: row for row in source_reconciliation["candidate_sources"]}
new_full_sources = {"received/sources/mpc-author-acceptance.md",
                    "received/sources/mpc-acceptance-freeze.json",
                    "received/sources/mpc-source-clarification.md",
                    "received/sources/mpc-clarification-freeze.json"}
targeted = {
    "received/sources/ssg-main.md": [[18, 63]],
    "received/sources/cms-main.md": [[1, 123]],
    "received/sources/qac-main.md": [[1, 35]],
    "received/sources/qac-review.md": [[19, 59]],
    "received/sources/mpc-main.md": [[14, 50], [119, 148], [251, 390]],
}
object_rows = []
for row in receipt["candidate_bound_files"]:
    local = row["local_path"]
    item = {key: value for key, value in row.items()}
    if local not in source_by_path:
        item["semantic_read_stage"] = "Full direct current MCE-phase reading"
        item["full_current_read_LF"] = [1, row["LF"]]
        if local.endswith("current-certificate-exponential-tail-and-density-cost.md"):
            item["actual_main_display_passes"] = [[[1, 160], [161, 307]], [[1, 164], [165, 307]]]
        if local.endswith("source-reading-and-contributions.md"):
            item["clipped_redisplay_recovered"] = "A later aggregate redisplay clipped its middle; the full44LF was separately redisplayed and read."
        if local.endswith(".py"):
            item["helper_read_only_not_executed_or_imported"] = True
    elif local in new_full_sources:
        item["semantic_read_stage"] = "Full new post-preparation source/disposition note or manifest"
        item["full_current_read_LF"] = [1, row["LF"]]
        item["not_added_retroactively_to_preparation"] = True
    else:
        item["semantic_read_stage"] = "Same reviewer's prior full personal reading reused after exact-byte verification"
        item["prior_full_read_LF"] = [1, row["LF"]]
        item["new_full_reread_claimed"] = False
        item["current_targeted_reread_LF"] = targeted.get(local, [])
        item["same_byte_preparation_paths"] = source_by_path[local]["same_byte_paths_in_own_147_bound_preparation"]
        item["not_another_actors_reading"] = True
    item["identity_verified"] = True
    item["mismatches"] = 0
    object_rows.append(item)
manifest_row = dict(receipt["candidate_manifest"])
manifest_row.update({"semantic_read_stage": "Full direct initial author-freeze reading before main",
                     "full_current_read_LF": [1, receipt["candidate_manifest"]["LF"]],
                     "identity_verified": True, "mismatches": 0})
extra_notes = []
for packet in source_reconciliation["external_post_preparation_note_packets"]:
    for row in packet["bound_objects"]:
        if row["local_path"].startswith("post-preparation-source-notes/"):
            extra_notes.append({**row, "full_current_read_LF": [1, row["LF"]],
                                "recursive_FCC_main_or_packet_opened": False})
reuse = json.loads((HERE / "old-source-reuse.json").read_text())
save_unfrozen("source-object-coverage.json", {
    "kind": "All candidate objects and actual direct/prior/post-preparation reading classification",
    "recorded_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "reviewer": "/root/source_response_route",
    "candidate_bound_count": len(object_rows), "candidate_manifest": manifest_row,
    "candidate_bound_objects": object_rows,
    "classification_counts": {"current_author_objects_full": 9,
                              "own_prior_source_objects_full_reused": 17,
                              "new_post_preparation_source_objects_full": 4,
                              "author_freeze_full": 1},
    "additional_full_post_preparation_metadata": extra_notes,
    "additional_exact_old_support_reuse": reuse["objects"],
    "old_preparation_original_path": receipt["old_preparation"]["path"],
    "old_preparation_sha256": receipt["old_preparation"]["sha256"],
    "copying_or_hashing_is_not_semantic_reading": True,
    "indirect_only": ["FCC finite C_N A_N motivation and identity in formally received MCE/locator notes",
                     "Ten unchanged unread old MPC source bodies retain only the disclosed indirect context from the complete MPC review"],
    "unread_unadopted_candidate_main_bodies": ["ACM", "FCC", "subsequent pool or CCB candidates"],
    "new_primary_GETs": 0, "new_primary_full_assets": 0,
    "received_helpers_executed": 0, "mathematical_programs": 0,
    "additional_ancestor_votes": 0,
    "final_MCE_review_scope": "Complete exact-object nonauthor review, not source adoption alone"})
print(json.dumps({"formulas": len(formula_rows), "request_groups": len(request_rows),
                  "main_LF_covered": len(covered), "candidate_objects": len(object_rows),
                  "extra_note_metadata": len(extra_notes), "old_support_copies": len(reuse["objects"]),
                  "mathematical_program": False}))
