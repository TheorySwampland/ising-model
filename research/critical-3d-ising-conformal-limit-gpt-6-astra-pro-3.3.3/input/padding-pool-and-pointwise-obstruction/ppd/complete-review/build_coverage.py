"""Own documentary coverage and byte metadata; analytic findings are hand-entered."""
from pathlib import Path
import datetime
import hashlib
import json
import re

HERE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/ppd-review")


def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def save(name, body):
    with (HERE / name).open("x") as handle:
        handle.write(json.dumps(body, ensure_ascii=False, indent=2) + "\n")


main_path = HERE / "received/genuine-padding-pool-mass-and-response-certificate-decay.md"
lines = main_path.read_text().splitlines()
tags = {}
for number, line in enumerate(lines, 1):
    match = re.search(r"\\tag\{PPD(\d+)\}", line)
    if match:
        tags[int(match.group(1))] = number
assert list(tags) == list(range(1, 28))
formula_data = [
    (1, [11, 18], "2", "Original V>0, ordered generating and independent target priors, common J and p, physical collisions and zero support.",
     "Nonnegative diagonal source mass makes V positive. Only parity labels cancel; no target or deleted-graph prior is substituted."),
    (2, [20, 30], "2", "Exact parity sigma-field, richer observer record, E=A union V(F), proper stop, actual ordinary completion and full N.",
     "Sets are coarse-record measurable. General pre-color j is bounded on the original law; the kernel retains queried positive even integers."),
    (3, [34, 41], "3", "A subset T subset E, T subset genuine K, connected queried support, a=b and isolated vertices.",
     "Every queried edge touches the marked core; odd queries join it, and all exterior positive even queries attach to it. Empty trace retains a."),
    (4, [43, 50], "3", "Genuine anchor probabilities and conditional first/second pool mass.",
     "Marginal p coverage gives E[W_T|Hpar]>=p W_E. Conditional Jensen and T subset K give both squared inequalities."),
    (5, [52, 59], "3", "Original X=C_N/V, Z_E=W_E squared/V, conditional-mean comparison.",
     "The marked K is one actual N-component. The bound is by E[X|Hpar], not a pathwise bound by realized X."),
    (6, [59, 65], "3", "Both original unselected expectations and p^-2/p^-4 costs.",
     "Integrate the first bound; square then use conditional Jensen for the second. No selected j is moved inside Hpar conditioning."),
    (7, [67, 75], "4", "Original full Gaussian, lambda, convolution and bubble at every real R>=1.",
     "The homogeneous original profile and covariance are retained; no terminal-graph Fourier input."),
    (8, [77, 83], "4", "Both MPC decay terms, L4 constant and L1/L4 interpolation.",
     "Original mark cancellation retains both crossed pairings. Hölder gives E X^2 <= d^(2/3)(E X^4)^(1/3), with E X^4<=105 sqrt3."),
    (9, [85, 91], "4", "Actual physical U, equal individual replica second moments A_N and Y_N.",
     "Each replica separately has independent fair signs conditional on q/augmentation; their joint law remains coupled."),
    (10, [91, 98], "4", "E Y^2<=sqrt315 and E Y<=3 under the unselected natural law.",
     "Conditional Jensen followed by h_w L2<=sqrt3 and nonnegative-source eighth/fourth ceilings gives the exact constants."),
    (11, [102, 108], "5", "Record-dependent nonnegative pool source and original V^2 mixed moment.",
     "The source is fixed before physical colors, and the actual kernel's averaged source polynomial is nonnegative."),
    (12, [108, 115], "5", "Whole mixed pointwise and selected moment bounds.",
     "Use |M_v|<=W_E and kernel Cauchy, then j<=B on a nonnegative integrand, ordinary Cauchy and PPD6."),
    (13, [117, 128], "5", "Exact FCC four-distinct-raw-component quantity and coefficient four.",
     "Both unordered component-pair factors and the distinct equal-q augmented-component H terms match the old FCC definition."),
    (14, [130, 138], "5", "Exact first-spin expansion and positive sub-polynomial comparison.",
     "Independent epsilon pair orthogonality gives the displayed term. q-average association makes all first coefficients nonnegative; H retention gives 0<=R4<=T."),
    (15, [140, 148], "5", "Whole mixed and R4 decay with exact constants, all-real rate and variable-cost limitations.",
     "Combine sqrt315 and (105 sqrt3)^(1/3) moments to obtain d^(1/3); old d<=C R^-1/3 gives R^-1/9. No Binder or mass assumption."),
    (16, [152, 159], "6", "GM6 fixed physical marks, original G_ab and external deletion square.",
     "Adopt the fully read fixed-source identity and its bounded-descendant passage, including collisions and zero extension, before IIC."),
    (17, [159, 165], "6", "Exact untranslated original-prior root second mass and retained square.",
     "Both source pairings sum to F_uF_v after actual G_ab cancellation; GM5 and sum wwG=V give 2 lambda^2."),
    (18, [165, 171], "6", "Diagonal one-hit mass, factor two, V/W lower and lambda upper.",
     "At u=v both left terms coincide. Weighted Cauchy and F<=lambda give the two bounds, with no selected or pool lower bound."),
    (19, [173, 179], "6", "Actual pool first/second moment budgets, before and after bounded j.",
     "Integrate PPD4 against the original law, use fixed-source GM root moments, then apply j<=B without conditioning the padding on j."),
    (20, [183, 192], "7", "Original physical Gaussian channel, legal pool statistic, A and shrinking noise norm rho.",
     "The signal coefficient is sqrt(alpha/(lambda W)); conditional noise coefficient squared norm is W_E/W. Only beta and actual pool coordinates are observed."),
    (21, [192, 202], "7", "The original statistic's second-moment decay and nonconclusion for a ratio.",
     "Exact noise factors plus (x+y)^2<=2x^2+2y^2 give the displayed 2 and 4. Bounded alpha, E X^2->0 and lambda/W->0 pay both terms."),
    (22, [204, 211], "7", "Norm-one rescaling of the same observations and W_E=0 convention.",
     "Division by sqrt rho changes only a statistic. Supported generating marks imply W_E>0; formal zero pools give zero statistics and ratios."),
    (23, [213, 226], "8", "Exact m_+ term, D_R identity/budget and genuine response alpha J_R.",
     "Independent unit noises give the constant and two signal second moments. W_E mass bounds control D while lambda V W_E remains in J."),
    (24, [226, 234], "8", "Unnormalized selected prediction energy, Cauchy lower bound, J upper bound and m=0.",
     "Condition under F/m only for m>0 and integrate against F. The product trial is L2; J<=B E[W_EY]/lambda gives the stated constant."),
    (25, [236, 243], "8", "Weighted raw certificate G_R, J>=G and the remaining reciprocal pool weight.",
     "Weighted Cauchy gives C_E^2<=C_N W_E^2. PPD19 gives G<=sqrt2 B/p sqrt(E X^2)->0. No J/R4 asymptotic equality is inferred."),
    (26, [247, 259], "9", "Same-law record gate and positive bounded measurable sine test.",
     "The gate is visible, j unchanged and two normalized Gaussian coefficient vectors have norm one. The claimed Lipschitz bound is valid."),
    (27, [259, 268], "9", "Global-q centering, Gaussian factor, exact sine error, conditional lower response and energy.",
     "The error is t^4 alpha^2 W_E^2 Y/(3 lambda^2), bounded on the gate using E jY<=3B. The positive J_R,L premise is explicitly unpaid."),
]
formulas = [{
    "formula": f"PPD{num}", "actual_tag_LF": tags[num], "main_review_range": span,
    "report_section": section, "risk_reviewed": risk, "independent_analytic_check": check,
    "disposition": "PASS within stated scope", "mandatory_correction": None,
} for num, span, section, risk, check in formula_data]
request_data = [
    (1, "2,3", "Original probability, independent target, coarse sigma-field, richer integer record, j, proper/ordinary trajectory and genuine K_G."),
    (2, "3", "Full SP/P21 geometry, true padding, connected T, repeated physical marks and isolated vertices."),
    (3, "3", "Anchor measurability and both Jensen steps; realized-X versus conditional-mean distinction; all p powers."),
    (4, "4", "Exact MPC law, both original bubble terms, L4/L2 interpolation, h_w and all nonnegative-source moment constants."),
    (5, "5", "Full mixed T bound, source adaptation only pre-color, exact FCC R4, factor four, positive coefficients and all-real decay."),
    (6, "6", "Complete GM main/review, fixed GM6 marks and exterior square, original prior cancellation, diagonal factor two and pool budgets."),
    (7, "7", "Original Gaussian profile, visible coordinates, shrinking noise norm, second moment, unit rescaling and formal zero pool."),
    (8, "8", "m_+ versus m, original unnormalized energy, every W_E denominator, J upper/lower direction and vanishing raw certificate."),
    (9, "9", "Record gate, unchanged j, bounded positive trial, Lipschitz constant, q centering, sine error and conditional-only positive response."),
    (10, "1,10,11,12", "Every finite/critical/source/countable/all-real/intensity limit, source information comparison, exact roles, helpers and actual reading."),
]
requests = [{
    "request_group": num, "report_sections": sections, "entire_risk_group_reviewed": text,
    "disposition": "PASS within scope", "mandatory_correction": None,
    "nonblocking_precision": "N1 at main LF274" if num == 10 else None,
} for num, sections, text in request_data]
blocks = [
    ([1, 8], "1,5,7,12", "Candidate status, sole new author, two positive conclusions, disappearing-trial limitation and original OPEN goal."),
    ([9, 31], "2", "Finite law and normalizers, marks, both sigma-fields, proper history, actual j and restored physical kernel."),
    ([32, 51], "3", "Complete SP geometry, conditional actual even-count probabilities, anchor construction, repetitions and Jensen."),
    ([52, 66], "3", "Whole-current score, conditional comparison, squared Jensen and unselected-law distinction."),
    ([67, 99], "4", "Original profile, old MPC moments and scales, individual replica symmetry and physical-density moment calculations."),
    ([100, 116], "5", "Legal random source, nonnegative averaged polynomial, absolute pointwise mass estimate and density/Cauchy order."),
    ([117, 139], "5", "R4 complete definition, q association including diagonals, exact epsilon expansion and all sub-polynomial inequalities."),
    ([140, 149], "5", "Exact decay constants, fixed B,p, every real scale, optional rate and changed-coupling limits."),
    ([150, 180], "6", "GM stage, exterior square, both original source sums, diagonal hit, untranslated mass and exact pool upper moments."),
    ([181, 203], "7", "Physical observations, product-response coefficient, exact Gaussian second moment and why vanishing ratios do not follow."),
    ([204, 235], "7,8", "Original-coordinate norm-one trial, positive and formal zero pools, D/J formulas, projection and zero selected mass."),
    ([236, 244], "8", "Weighted Cauchy raw certificate, correct direction J>=G and no automatic inverse-W_E remainder transfer."),
    ([245, 269], "9", "Visible gate, bounded test, q symmetry, all-error derivation, exact small-t premise and unpaid discarded-sector response."),
    ([270, 281], "10", "All completion and limit orders, complete counts, countable components, Gaussian L2, real scales and alpha/p restrictions."),
    ([282, 296], "11,12", "Every source-table entry, deduplication, actual contribution/role statements and each explicit nonconclusion."),
]
assert [x for (span, _, _) in blocks for x in range(span[0], span[1]+1)] == list(range(1, 297))
findings = [{
    "id": "N1", "severity": "nonblocking expository precision", "main_LF": 274,
    "subject": "Countable coordinates/finite records versus a literally countable whole infinite-current sample space.",
    "assessment": "The actual bounded-density proof constructs the limiting law first and then uses j<=B. It uses no literal countability of every infinite current, no full-current TV and no passage of arbitrary changing j by record TV.",
    "candidate_edit_or_proof_repair_required": False,
}]
save("formula-and-request-coverage.json", {
    "candidate": "PPD-v1", "reviewer": "/root/source_response_route",
    "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "main": {"path": str(main_path.relative_to(HERE)), **identity(main_path)},
    "actual_full_main_reads": [[1,150],[151,296],[1,150],[151,296]],
    "formula_count": 27, "request_group_count": 10,
    "mathematical_review_method": "Personal analytic reconstruction; this script only stores hand-entered coverage and text-tag locations.",
    "formulas": formulas, "complete_request_groups": requests,
    "unnumbered_proof_and_scope_blocks": [
        {"main_range": span, "report_sections": sections, "full_coverage": text,
         "disposition": "PASS within stated scope"} for span, sections, text in blocks
    ],
    "all_main_lines_in_proof_scope_partition": True,
    "findings": findings, "mandatory_revisions": [], "blocking_issues": [],
    "author_repairs_supplied": [], "verdict": "PASS within stated scope",
    "independent_PPD_votes": 1, "new_ancestor_votes": 0, "original_problem": "OPEN",
})

receipt = json.loads((HERE/"intake-receipt.json").read_text())
current_ranges = {
    "received/genuine-padding-pool-mass-and-response-certificate-decay.md": [[1,150],[151,296],[1,150],[151,296]],
    "received/ppd-author-readback.md": [[1,11]],
    "received/ppd-complete-independent-review-request.md": [[1,25]],
    "received/ppd-prior-integrity.json": [[1,58]],
    "received/ppd-source-manifest.json": [[1,225],[226,445],[446,653]],
    "received/ppd-source-reading-and-contributions.md": [[1,46]],
    "received/ppd_metadata.py": [[1,161]],
    "received/sp-acquisition.json": [[1,31]],
    "received/ppd-freeze.json": [[1,484]],
    "received/sources/SP.md": [[1,160],[161,278]],
    "received/sources/SP-review.md": [[1,120],[121,239]],
    "received/sources/gm-main.md": [[1,201]],
    "received/sources/gm-review.md": [[1,114]],
    "received/sources/npf-main.md": [[1,136]],
    "received/sources/npf-review.md": [[1,67]],
    "received/sources/selected-source-clarification.md": [[1,23]],
    "received/sources/selected-source-clarification-freeze.json": [[1,25]],
    "received/sources/swq-main.md": [[1,170],[171,327]],
    "received/sources/swq-review.md": [[1,80],[81,153]],
    "received/sources/scpp-main.md": [[1,125],[126,241]],
    "received/sources/scpp-review.md": [[1,115],[116,220]],
    "received/sources/mpc-main.md": [[39,122],[248,362]],
}
new_source_names = {"swq-main.md","swq-review.md","scpp-main.md","scpp-review.md"}
uses = {
    "SP": "Original nominal parity stop, genuine padding, one connected marked queried component, exact prior and complete-record passage.",
    "gm": "GM5 original homogeneous convolution and GM6 fixed physical-source identity before IIC; square and all collisions retained.",
    "npf": "Exact E includes isolates; completed density keeps actual future/proper restrictions; fresh-H prediction not used on the physical kernel.",
    "mpc": "Actual conditional mixed positivity, raw-current moments, both original bubble terms, all-real scale rate and legal Gaussian trial; prior complete review not a new vote.",
    "fcc": "Exact earlier full augmentation/R4 source and formation roles; actual later complete review is retained separately from author pending history.",
    "ssg": "Original physical density h_w, selected law, positive-source moments, Gaussian profile, sole selected proof authorship and old own review.",
    "cms": "Actual conditional component-square source; old coauthor roles and own complete review unchanged.",
    "cfk": "Fixed physical-sector complete rooted components, internal integer counts/zero crossings, genuine physical kernel; actual review211.",
    "nfk": "Original full-current physical q/augmentation/two-spin kernel and its law; no free-H identification.",
    "lh": "Actual completed answered/late/hit law and untouched second residual source, external square, proper-T and ordinary future.",
    "sg": "Old actual critical infrared decay and integer susceptibility lower bound through MPC; not a newly read primary proof.",
    "swq": "Post-preparation full source comparison only: deterministic support/source before original-mu Gaussian outputs; no sampled-current transfer.",
    "scpp": "Post-preparation full source comparison only: single-current positive component and independently evaluated original-mu prediction.",
    "selected": "Exact old signed CFK count and GM5/SSG31 locator clarification; not a new theorem, repair or vote.",
    "root": "Root AGENTS30 personally fully read in preceding preparation; instructions retained at exact bytes.",
    "own": "Original problem18 personally fully read in preceding preparation; full fixed-power all-real non-Gaussian conformal goal OPEN.",
}
objects = []
all_received = receipt["bound_objects"] + [receipt["manifest"]]
for index, entry in enumerate(all_received, 1):
    rel = entry["local_path"]
    actual = identity(HERE/rel)
    assert all(actual[key] == entry[key] for key in actual)
    ranges = current_ranges.get(rel, [])
    seen = {line for first,last in ranges for line in range(first,last+1)}
    full = seen == set(range(1, actual["LF"]+1))
    old = entry.get("prior_own_preparation_exact_object")
    new = Path(rel).name in new_source_names
    if full:
        category = "current_complete_new_postprep_source" if new else "current_complete_body_or_metadata"
    elif ranges:
        category = "current_targeted_plus_earlier_own_complete"
    else:
        assert old is not None, rel
        category = "earlier_own_complete_reused_exact_bytes"
    if "/sources/" in rel:
        name = Path(rel).name
        stem = name.split("-")[0].split(".")[0]
        use = uses[stem]
    else:
        use = "Current candidate body, full request, role/execution or complete author identity metadata; read in full."
    objects.append({
        "object_index": index, "path": rel, **actual, "received_byte_match": True,
        "current_review_reading_category": category, "actual_current_ranges": ranges,
        "current_full_body_read": full,
        "earlier_own_preparation_exact_match": old is not None,
        "prior_preparation_category": None if old is None else old["current_category_in_prior_prep"],
        "prior_reading_anchor": None if old is None else f"intake-receipt.json bound_objects path {rel}; prior-preparation/source-scope.json at its canonical identity",
        "all_required_content_covered_by_current_or_prior_own_full_read": True,
        "use_and_boundary": use,
        "received_code_execution_or_import": False,
        "new_independent_source_vote": False,
    })
counts = {}
for row in objects:
    key = row["current_review_reading_category"]
    counts[key] = counts.get(key,0)+1
old_evidence = []
for entry in receipt["old_retained_evidence"]:
    rel = entry["local_path"]
    actual = identity(HERE/rel)
    assert all(actual[key] == entry[key] for key in actual)
    old_evidence.append({
        "path": rel, **actual, "received_byte_match": True,
        "reading_scope": "Exact own prior preparation or its fully read actual FCC review/scope/execution/coverage evidence; reused, not a new current full redisplay.",
        "anchor": "prior-preparation/source-scope.json and prior-preparation/final-readback.md; intake-receipt.json old_retained_evidence",
        "new_source_or_vote": False,
    })
save("source-object-coverage.json", {
    "candidate": "PPD-v1", "reviewer": "/root/source_response_route",
    "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "complete_author_bound_count": 48, "author_manifest_count": 1,
    "complete_received_object_count": len(objects), "old_evidence_count": len(old_evidence),
    "source_object_count": 40, "all_source_identities_match_own_frozen_preparation": True,
    "current_reading_category_counts": counts,
    "reading_rule": "Current ranges are actual semantic/text displays. Prior exact own whole reading is reused without relabelling; no author's or other reviewer's reading is inherited.",
    "all_received_objects": objects, "retained_prior_evidence": old_evidence,
    "new_postprep_source_record": "posthandoff-source-intake.json",
    "old_preparation_remains_unchanged": True,
    "unread_RP_bodies_not_in_PPD_packet_and_not_used": True,
    "nested_packets_not_all_recopied_or_newly_read": True,
    "new_primary_GETs": 0, "received_helpers_executed": False,
    "mathematical_programs": False, "source_mismatches": [],
    "forbidden_draft_contact": False, "original_problem": "OPEN",
})

prose = {}
for name in ["complete-independent-review.md", "source-reading-and-scope.md", "contact-and-execution.md"]:
    path = HERE/name
    data = path.read_bytes()
    data.decode("utf-8")
    assert not [byte for byte in data if byte < 32 and byte not in (9,10,13)], name
    prose[name] = identity(path)
save("coverage-stage-receipt.json", {
    "completed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "own_uv_invocation_number": 3, "purpose": "Documentary tag/coverage/identity metadata only.",
    "candidate_formulas": 27, "complete_request_groups": 10, "all_main_LF_partition": 296,
    "candidate_objects": 49, "old_evidence_objects": 12, "reading_categories": counts,
    "no_control_characters_in_current_review_prose": True,
    "current_prose_identities": prose, "byte_mismatches": 0, "mathematical_programs": False,
    "received_helpers_executed_or_imported": False,
})
print(json.dumps({
    "formulas": 27, "request_groups": 10, "main_line_partition": 296,
    "received_objects": len(objects), "old_evidence_objects": len(old_evidence),
    "reading_categories": counts, "mismatches": 0, "prose": prose,
}, ensure_ascii=False))
