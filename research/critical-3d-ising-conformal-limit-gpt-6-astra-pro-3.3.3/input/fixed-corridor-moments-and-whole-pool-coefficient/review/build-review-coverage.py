"""Own metadata/text assembly only. No mathematical formula is evaluated."""
from pathlib import Path
import json
import hashlib
import re
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/cmu-review")
PREP = BASE.parent / "cmu-review-preparation"
AUTHOR = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-qsr-original-pool-response-route")
MAIN = AUTHOR / "fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md"

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def identity(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    }

def write_new(name, obj):
    path = BASE / name
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
    return {"path": str(path), **identity(path)}

reception = read_json(BASE / "candidate-reception-verification.json")
relations = read_json(BASE / "source-relation-verification.json")
lines = MAIN.read_text(encoding="utf-8").splitlines()
assert len(lines) == 280
assert identity(MAIN) == {key: reception["author_main"][key] for key in identity(MAIN)}

formula_checks = [
    "Original full Gaussian, original external V squared, homogeneous comparisons only; V/W is comparable to lambda and is not identified with it.",
    "Both ordered original pair priors retained. Summing xi yields 3-2 delta, not one; repeated physical labels and true later second residual are preserved.",
    "Complete positive total-current components retain positive even counts. Actual ordinary pool includes zero-query endpoints. W_E is positive; E need not be a subset of K_a.",
    "Full colored-field definitions and original physical kernel checked. Its average holds all pre-color data and the realized pool fixed.",
    "Exact source-biased field marginal only. Factorial moments, full variance, d second moment and T4 budget checked from WPV; no full-current density identity.",
    "The exact fixed IRM corridor envelope applies at every displacement including zero, with the original outside branch.",
    "All separately fixed root/pool moments, strict likelihood moments and nonnegative real mixed powers are paid on the same corridor by the following proofs and bounded-radius remainder.",
    "Original coefficient with lambda V W_E denominator; pre-color 0<=j<=xi class and full-kernel positivity only after the whole physical average.",
    "Finite-scale quantitative bound follows from same-measure Holder, real-p exponential cutoff and exact source bias, including zero s and strict kappa<1/2.",
    "Original likelihood and original completed-pool cuts give nonnegative uniform mass/coefficient differences; no new stopping rule or order-uniform tail.",
    "u>=1/2 gives u^(3/2)<=2^(gamma-3/2)u^gamma. OPRM hypothesis is literally satisfied for each fixed strict gamma on the unchanged corridor.",
    "For any fixed finite p choose one gamma>3/2 with p below the strict OPRM threshold. Root union is bounded by the sum of the two original-law root masses.",
    "Original parity-conditioned genuine padding precedes conditional Jensen. T subset K_a, with p_D=tanh(beta_c)^2; no selected-padding independence.",
    "Inner shell sum includes zero; fixed epsilon makes its mass at most half the homogeneous susceptibility lower bound, giving the annular lower bound.",
    "The positive even integer m and integer n have the stated order bounds for R>=8/epsilon. Upper and lower axial comparisons use the same original covariance.",
    "The adopted GRC/SUI axial log-convex secant and lower MMS give an exponential lower bound at every displacement. GRC's record theorem is not transplanted.",
    "Exact original two-pair sum keeps both denominator powers and V^-2. Repeated-label pairing and extended nonnegative sums are valid.",
    "Negative powers are paid by the reconstructed lower bound; half-Gaussian absorption and square completion give both factors and strict t<2 shell integrability. All normalizer powers cancel.",
    "Absolute four-sign bound applied with all pre-color data fixed. Full-kernel positivity supplies the lower bound and paid mixed moments ensure finite integrability.",
    "Factorial moments imply E exp(rho/2)<=2. The real-p scalar maximum yields the displayed A_p and exponential tail at power p+1.",
    "Exact rho bias retained. Low-rho terms use d^2 and a_*^2<=T4; complementary terms use the p+1 exponential tail with the 3/2 coefficient.",
    "L=4 log(A_p/s) is admissible and balances the remainder. Minkowski yields the stated logarithmic power; zero s is treated under both field laws.",
    "Union bound and j<=xi retain exponents 1+theta<2 and finite n. Mass loss is uniform over the stated densities.",
    "Each discarded coefficient uses full-kernel positivity and the two exact mixed moments xi^(1+theta) X rho and xi X^(n+1) rho.",
    "Actual whole-prior answered decrements telescope below xi. Auxiliary rate normalized then integrated; actual source, heavy answer, ordinary future and parity extension preserved.",
    "IRM whole-prior retained cost plus chi>=f yields m_*. LH no-hit loss is at most delta without bounded-sector K. Given collapse family only; fixed B,L chosen afterward.",
    "Normalization keeps 1/m and a specified positive mass bound. Positive limiting normalized coefficient and delta collapse imply positive liminf of the full variance, but do not prove either quantity positive."
]
proof_ranges = [
    [13,22],[23,32],[33,42],[43,49],[50,59],[60,71],[72,80],
    [81,89],[90,99],[100,112],[113,121],[122,128],[129,139],
    [140,146],[147,154],[155,162],[163,168],[169,184],[185,194],
    [195,203],[204,209],[210,218],[219,225],[226,236],[237,247],
    [248,256],[257,266]
]
formula_records = []
for number, check in enumerate(formula_checks, 1):
    matches = [i for i, line in enumerate(lines) if re.search(r"\\tag\{CMU" + str(number) + r"\}", line)]
    assert len(matches) == 1
    index = matches[0]
    start = max(i for i in range(index + 1) if lines[i].strip() == r"\[")
    stop = next(i for i in range(index, len(lines)) if lines[i].strip() == r"\]")
    formula_records.append({
        "tag": "CMU" + str(number), "display_lines": [start + 1, stop + 1],
        "exact_display_text": "\n".join(lines[start:stop + 1]),
        "complete_associated_main_range": proof_ranges[number - 1],
        "reviewer_check": check, "result": "PASS within stated scope",
        "required_changes": [], "reviewer_repair": False
    })
body_groups = [
    {"lines": [1,12], "scope": "Title, exact source locators, author role, novelty statement, original critical model and OPEN boundary.", "result": "PASS"}
]
for number, line_range in enumerate(proof_ranges, 1):
    body_groups.append({"lines": line_range, "scope": formula_checks[number - 1], "result": "PASS"})
body_groups.extend([
    {"lines": [267,274], "scope": "All useful-scope and nonconclusion paragraphs, original observer, full versus smaller field, source/volume/full-Gaussian/real-corridor order.", "result": "PASS"},
    {"lines": [275,280], "scope": "All attribution, withdrawn novelty, prior roles, source reading and execution boundaries; no candidate self-vote.", "result": "PASS"}
])
covered = [line for group in body_groups for line in range(group["lines"][0], group["lines"][1] + 1)]
assert covered == list(range(1,281))
request_text = (AUTHOR / "complete-independent-review-request.md").read_text(encoding="utf-8")
request_rows = [line for line in request_text.splitlines() if re.match(r"^\d+\.\s", line)]
assert len(request_rows) == 10
request_answers = [
    "PASS: Section 2 of the complete review checks both ordered priors, repetitions, true residuals, actual ordinary pool, original physical kernel and full-field marginal-only source bias.",
    "PASS: Section 3 checks the actual all-displacement envelope, strict fixed gamma choice, original-P OPRM normalization and same unchanged corridor for each fixed order.",
    "PASS: Section 3 checks root versus union mass, original conditional queried padding and Jensen before selection. No arbitrary selected density is inserted into the conditional bit law.",
    "PASS: Section 4 reconstructs shell and annular bounds, integer rounding, exact adopted axial contract, Gaussian absorption, both prior denominators, diagonals, strict t<2 and bounded radii.",
    "PASS: Sections 4-5 check real mixed powers, zero factors, reciprocal Holder slack and the same original joint law, with pre-color j and fixed-field sign indefiniteness retained.",
    "PASS: Section 5 checks the real-p maximum, factorial exponential budget, source-bias power, cutoff constants, zero s, s<=1, logarithmic exponents and strict kappa range.",
    "PASS: Section 6 checks both nonnegative differences and the precise mixed moments paying original likelihood/pool cuts uniformly over j, without a new stop.",
    "PASS: Section 6 independently checks the whole-prior row, actual answered decrements, normalized minimum-hit rate, parity extension, genuine future and LH no-hit loss without bounded-sector K.",
    "PASS: Sections 6-7 keep m and 1/m, original units and observer; the claimed variance necessity follows, while positive physical response and optimal predictor upper bounds remain unpaid.",
    "PASS: Sections 8-9 and the source/execution ledgers cover all direct objects, exact own old reading, roles, withdrawn routes, author prefreeze repair and every current recovery. Original problem OPEN."
]
coverage = {
    "actor": "/root/source_response_route", "kind": "Complete independent CMU formula, continuous-prose and request coverage",
    "assembled_utc": datetime.now(timezone.utc).isoformat(), "main_path": str(MAIN),
    "main_identity": identity(MAIN), "main_complete_read": [1,280], "formulas": formula_records,
    "continuous_main_groups": body_groups, "main_all_280_lines_exactly_once": True,
    "complete_original_request_text": request_text,
    "requests": [{"number": i+1, "exact_request": text, "determination": request_answers[i]} for i,text in enumerate(request_rows)],
    "original_request_header_and_closing": "Read in full; candidate preparation and exposure sequence, no helper execution and no prefilled verdict respected.",
    "verdict": "PASS within stated scope", "required": 0, "optional": 0, "blocking": 0,
    "unresolved": 0, "repairs": 0, "new_independent_CMU_votes": 1, "new_ancestor_votes": 0,
    "mathematical_programs": 0, "literal_formula_extraction_is_metadata_only": True, "original_problem": "OPEN"
}

current_ranges = {
    "IRM-main": [[1,198]], "IRM-review": [[1,95]], "OPRM-main": [[1,372]],
    "LH-main": [[1,209]], "GRC-review": [[1,137]], "GRC-main": [[1,60],[187,260]],
    "RPF-main": [[1,155]], "PPD-main": [[12,120]], "WPV-main": [[1,196]],
    "bco-main": [[240,328]], "PRT-main": [[1,140]], "agents": [[1,30]]
}
source_records = []
for old in relations["30_personal_source_projections"]:
    item = dict(old)
    item["prior_stage_category_is_the_frozen_preparation_stage_not_this_review"] = True
    item["current_review_complete_displayed_ranges"] = current_ranges.get(old["id"], [])
    item["current_review_status"] = "Exact own prior complete reading reused; any present reread is listed separately."
    item["current_review_new_vote_on_this_source"] = 0
    item["new_primary_GET"] = False
    source_records.append(item)
assert len(source_records) == 30
source_map = {row["path"]: row for row in source_records}
context_rows = [row for row in relations["39_source_and_context_direct_relations"] if row["context_only"]]
context_map = {row["path"]: row for row in context_rows}
authority_rows = relations["7_authority_headers_and_identities"]
authority_map = {row["path"]: row for row in authority_rows}
evidence_rows = relations["4_old_evidence_direct_members"]
evidence_map = {row["path"]: row for row in evidence_rows}
contexts = {
    "afn-main": "Current byte/member identity and complete author context/evidence fields only. Mathematical body not read or adopted in this review; not a CMU premise.",
    "ifm-main": "Current byte/member identity and complete author context/evidence fields only. Mathematical body not read or adopted in this review; not a CMU premise.",
    "radm-main": "Current byte/member identity and complete author context/evidence fields only. Mathematical body not read or adopted in this review; not a CMU premise.",
    "rpc-main": "Current byte/member identity and complete author context/evidence fields only. Mathematical body not read or adopted in this review; not a CMU premise.",
    "PGR": "Current byte/member identity and complete author context fields only. Mathematical body not read or adopted in this review; no PGR vote or inherited main_frontier reading.",
    "bcr-main": "Current alias byte/member identity and author context fields. This actor has separate earlier full BCR reading in boundary-mass preparation/BFV review; no new current body read or BCR premise is claimed.",
    "PCR": "Current alias byte/member identity and author context fields. This actor is the old PCR sole proof author and completed its author response; not a CMU coauthor or a new PCR reviewer.",
    "ACW": "Current alias byte/member identity and author context fields. This actor is the old complete ACW nonauthor reviewer. Generic tail attribution is recognized as old, without claiming a new current full ACW reread.",
    "LH-actual-display-alias": "Exact same-byte alias of registered LH; own current full LH209 reading applies to the body by verified identity. Alias is not counted as a second source or another full read."
}
author_objects = []
for row in reception["rows"]:
    path = row["canonical_path"]
    record = {
        "index": row["index"], "path": path, "identity": row["actual_identity"],
        "author_kind": row["author_kind"], "copy_path": row.get("copy_path"),
        "all_six_identity_fields_matched": row["matches_all_declared_identity_fields"]
    }
    if row["author_kind"] == "resident":
        name = Path(path).name
        record["category"] = "author resident"
        record["reading_scope"] = (
            "Exact immutable 593-LF old locator already fully read in own preparation; full current byte identity reused."
            if name == "old-source-locators.json" else
            "Full current text/semantic reading, LF 1-" + str(row["actual_identity"]["LF"]) + ("; received helper remains inert and was never executed/imported/sourced/adapted." if name.endswith(".py") else ".")
        )
    elif path in source_map:
        record["category"] = "registered exact old source"
        record["source_id"] = source_map[path]["id"]
        record["reading_scope"] = "Full exact own frozen preparation scope reused; current reread ranges in the 30-source records."
    elif path in context_map:
        record["category"] = "author exploration-only context or equal-body alias"
        record["source_id"] = context_map[path]["id"]
        record["reading_scope"] = contexts[record["source_id"]]
    elif path in authority_map:
        record["category"] = "old direct binding authority"
        record["reading_scope"] = "Actual full bytes checked; all relevant header fields and selected direct members read via the complete relation projection. Entire transitive member collection not reverified or inherited."
        record["relation_projection_key"] = "7_authority_headers_and_identities"
    elif path in evidence_map:
        record["category"] = "old reading evidence"
        if path.endswith("/next-original-p-response-frontier/source-reading-and-contributions.md"):
            record["reading_scope"] = "Full current 79-LF role/source ledger read."
        elif path.endswith("/next-original-p-response-frontier/old-source-preparation-locators.json"):
            record["reading_scope"] = "Exact earlier own full 203-LF locator reading reused; current direct identity/member checked."
        elif "/rpf-review-preparation/" in path:
            record["reading_scope"] = "All 13 relevant complete old source records projected and read, with scalar headers and actual LF 1-90 / 1540-1677 header-tail displays. No claim to literal whole 1677-LF reading or all old objects."
        else:
            record["reading_scope"] = "All 10 relevant complete old source records projected and read, with scalar headers and actual LF 1-85 display. No claim to literal whole 1059-LF reading or all old objects."
    else:
        raise AssertionError("Unclassified handed object: " + path)
    author_objects.append(record)
author_objects.append({
    "index": 67, "path": str(AUTHOR / "candidate-freeze.json"),
    "identity": identity(AUTHOR / "candidate-freeze.json"), "author_kind": "author freeze",
    "copy_path": str(BASE / "received/candidate-freeze.json"),
    "category": "whole author freeze identity and binding manifest",
    "reading_scope": "Full 723-LF current manifest read; all 66 direct objects and exact 17 author/copy file sets independently checked.",
    "all_six_identity_fields_matched": True
})
assert len(author_objects) == 67
scope = {
    "actor": "/root/source_response_route", "kind": "Complete CMU direct object and actual personal source scope",
    "assembled_utc": datetime.now(timezone.utc).isoformat(),
    "own_preparation_freeze": {"path": str(PREP / "preparation-freeze.json"), **identity(PREP / "preparation-freeze.json")},
    "own_preparation_scope": {"path": str(PREP / "source-scope.json"), **identity(PREP / "source-scope.json")},
    "old_preparation_not_rewritten": True, "current_full_candidate_read": [1,280],
    "source_records": source_records, "author_objects": author_objects,
    "author_context_scope_never_inherited": True, "source_count": 30, "author_object_count_including_freeze": 67,
    "current_math_reread_scope": {
        "five_full": ["OPRM-main","IRM-main","IRM-review","LH-main","GRC-review"],
        "six_selected": ["GRC-main","RPF-main","PPD-main","WPV-main","bco-main","PRT-main"],
        "unique_line_total_within_these_eleven_objects": 1834,
        "governance_current_full": "agents: LF 1-30",
        "search_previews_not_added_to_complete_ranges": True
    },
    "new_unhanded_mathematical_source_or_FEP_review_contact": False,
    "new_primary_full_paper_or_GET": False, "author_or_root_reading_inherited": False,
    "this_CMU_new_proof_author": "/root/main_frontier_audit",
    "root_role": "Question, coordination and reception only; zero supplied new proof or repair.",
    "reviewer_role": "One complete independent CMU review; zero CMU proof contribution. Prior SSG/PPD/ACW reviewer and PCR/FEP author roles remain separate.",
    "direct_metadata": {"author_bound": 66, "author_resident_including_freeze": 17, "equal_resident_copies": 17, "source_relation_checks": 300, "differences": 0},
    "metadata_readback_scope": {
        "source_relation_report": "Header/result, all 30 own source projections, all 39 direct source/context relations, all 7 authority headers and all 4 evidence members read; 300 execution check rows are generated assertions, not a claimed literal prose reading.",
        "author_evidence_projection": "Complete 787 LF, including all 23 selected complete author records and scalar headers.",
        "candidate_reception_report": "Header/result read; all 66 identity rows structurally carried into this completely read author-object coverage. Repeated six-field assertion rows are not counted as source mathematics."
    },
    "current_review_display_clips": 2, "all_needed_clipped_ranges_recovered": True,
    "received_helper_execution_import_source_or_adaptation": 0, "mathematical_programs": 0,
    "remote_GET_or_writes": 0, "old_objects_modified": 0, "original_problem": "OPEN"
}
result = [
    write_new("formula-prose-request-coverage.json", coverage),
    write_new("source-and-object-coverage.json", scope)
]
print(json.dumps({"outputs": result, "formula_tags": len(formula_records), "body_groups": len(body_groups), "requests": len(request_rows), "sources": len(source_records), "author_objects": len(author_objects), "literal_math_evaluation": False}, ensure_ascii=False, indent=2))
