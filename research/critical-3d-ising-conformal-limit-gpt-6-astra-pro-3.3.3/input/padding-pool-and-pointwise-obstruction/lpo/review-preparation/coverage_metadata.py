"""Self-authored factual reading ledger. Text/identity metadata only, no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib

HERE=Path(__file__).resolve().parent
intake=json.loads((HERE/"source-identity-and-reuse.json").read_bytes())
current={
 "LH-main":[[1,105],[106,209]],"LH-review":[[1,83]],
 "IRM-main":[[1,110],[111,198]],"IRM-review":[[1,50],[51,95]],
 "OC-main":[[1,125],[126,245]],"CD-main":[[1,110],[111,209]],"CD-review":[[1,45],[46,87]],
 "CGP-main":[[1,120],[121,218]],"CGP-review":[[1,75],[76,143]],
 "IH-main":[[1,100],[101,146],[207,273],[400,420]],
 "SSG-main":[[18,143],[196,273],[347,421]],
 "SSG-review":[[118,143],[183,261]],"SSG-role-ledger":[[1,36]],
 "MPC-main":[[282,362]],"AGENTS":[[1,30]],"original-problem":[[1,18]]
}
contracts={
 "LH-main":"Original chi, predictable mask, actual answered completion, bounded auxiliary thinning optimum, normalized hit lift, ordered partner representation and its unchanged ordinary future; late positivity/vanishing is not supplied generally.",
 "LH-review":"Entire old83-LF review reread as a source: all original source denominators, auxiliary class, collision conventions, finite/root-record critical passage and nonconclusions; no inherited vote.",
 "IRM-main":"Exact fixed SQ corridor, same image tuple sector A_s inside input P_u, xi<=K on that sector only, original growing numeric cap/guard, unchanged early horizon, conditional collapse-family late mass, original completion loss and no native lower comparison.",
 "IRM-review":"Entire old95-LF review reread; cap-dependent versus fixed-K bounds, input/image source distinction, actual decrements, positive liminf family hypotheses and complete ordinary continuation.",
 "OC-main":"Whole canonical original-heavy answer plus original future, J as actual decrement sum rather than compensator, initial-xi domination, residual fresh-spin/positive-cone upper budgets and unpaid odd overlap. No new complete OC-review or SP-ancestry review.",
 "CD-main":"Whole pre-query cap including retained crossing answer, J<=min(xi,Lambda), P-based terminal/future restriction, proper-Q identity only for T-measurable completed density, original loss and credited fresh W2/full-record comparison with exact mass.",
 "CD-review":"Entire old87-LF review; v1 future-measurability clarification resolved in preserved v2, one-sided padding t^2, actual H_tau, weighted proper common law through T and conditional fresh upper marginal; no new ancestor vote.",
 "CGP-main":"First personal whole218-LF reading at fixed10ca: actual completed-event Holder/geometry transfer with initial-Lp and positive mass assumptions, full original weighted clock versus unweighted lifetime, only the specified ray-envelope divergence, finite full signed pin-sector mixture with positive-coupling support.",
 "CGP-review":"First personal whole143-LF complete review reading: all CGP1-15 reconstructions, v1/v2 finite-domain clarification, CT/PCC/OC inputs and their inherited scope, normalized conditional-label law and why envelope divergence is not an optimal-response upper theorem.",
 "IH-main":"Prior personal whole420 retained. Current234 LF cover original/proper/ordinary stopping, source feasibility, normalized r/r0 conditional law, ancillary integer magnitudes, ordinary empty residual sources, unsuccessful likelihood bound and exact critical/source order. Entropy-chain and branch sections outside these ranges not newly displayed.",
 "CFK-main":"Prior personal whole350 and fixed10ca source reused: exact original current-color-augmentation-spin joint, natural density/L2 and actual complete-root/count/zero-boundary passage. No new current-body display or primary-ancestry review.",
 "CFK-review":"Prior personal whole211 retained, not226. Current identity-only reuse; old review status does not substitute for the previously read CFK construction.",
 "NFK-main":"Prior personal whole246 retained: fixed generating-source physical density, hidden-mark natural prior, nonexistence of a source-independent conditional prefix kernel and distinctions of observation law.",
 "NFK-review":"Prior personal whole108 retained with its law boundaries; no new review vote or current whole-body display.",
 "SSG-main":"Prior personal whole421 retained; current279 LF directly revisit SSG1-11 actual source/record/Bayes kernels, SSG17-24 certified monochromatic block and scalar Gaussian statistic, SSG30-33 original profile and lower convolution comparison, and complete critical/source/noise passages.",
 "SSG-review":"Prior personal whole261 retained. Current105 LF reread complete block-statistic/oracle argument, original strength and all-real comparison, natural-versus-selected moment distinction, all limiting/source/role scope.",
 "SSG-role-ledger":"Exact old36-LF ledger fully reread; SCL credit and unavailable body not upgraded to an adopted source; current author versus historical actors separated.",
 "MPC-main":"Prior personal complete390 as its nonauthor reviewer, again complete during FCC. Current81 LF for exact critical SG all-integer input, floor-R all-real lambda, both bubble/V and lambda^2/V limits, conditional Jensen and quantitative raw-certificate scope.",
 "MPC-review":"My own full298-LF nonauthor review reused at its immutable identity. No new main-body display or additional vote.",
 "SG-main":"Prior personal full202 at fixedde7 then exact fixed-f6 identity reused; actual critical free-state MMS/IR and weak all-integer susceptibility, not unread strict refinement. Current body not redisplayed.",
 "SG-review":"Prior personal full164 retained as source-adoption boundary; does not provide unread stronger primary or strict-refinement proof.",
 "GM-main":"Prior personal full201 at independent fixed-f6 GET, with FCC targeted reread. Retain GM5 homogeneous Gaussian upper comparison and GM6 fixed-physical-source two-hit identity before IIC; no new whole-body display or adaptive-pool lower conclusion.",
 "GM-review":"Prior personal full114 at independent fixed-f6 GET retained. PPD's GM use is understood against that previously complete source scope, not borrowed author reading.",
 "FCC-main":"Previously fully read and independently reviewed by this same preparer; frozen301-LF main retained. PPD formation's historical pending status is not rewritten by subsequent FCC review completion.",
 "FCC-own-review":"My own completed288-LF FCC review is retained unchanged after actual71-bound freeze. It supplies no PPD or LPO vote and makes no current author role.",
 "AGENTS":"Fixed root instruction30 LF fully reread. All Python via uv; exploration subagent does not read AGENTS2.",
 "original-problem":"Exact original18-LF formalization fully reread; actual critical free Z3, fixed pure power, all real mesh, all Schwartz moments, OS/clustering, non-Gaussian and full Mobius remain OPEN."
}
nfk_manifest=HERE/"own-prior-evidence/antic-preparation/fixed-source-manifest.json"
nfk_old=next(r for r in json.loads(nfk_manifest.read_bytes())["source_files"] if r["repository_path"].endswith("/natural-fk-input-and-original-prefix-kernel.md"))
nfk_path=nfk_old["repository_path"]
nfk_source=HERE.parent/"antic-preparation"/nfk_old["copy_path"]
assert nfk_source.read_bytes()==(HERE/"sources/NFK-main.md").read_bytes()
records=[]
for index,row in enumerate(intake["new_source_copies"]):
 sid=row["id"];ranges=current.get(sid,[])
 assert all(1<=a<=b<=row["LF"] for a,b in ranges)
 covered=set(i for a,b in ranges for i in range(a,b+1))
 whole=covered==set(range(1,row["LF"]+1))
 kind=row["source_kind"]
 mathematical=kind not in ["personally_complete_author_role_ledger","old_instruction_or_original_problem"]
 prior=kind!="new_own_fixed_10ca_whole_file_GET"
 locator={"repository_ref":row.get("repository_ref"),"repository_path":row.get("repository_path"),"git_blob":row["git_blob"]}
 if row.get("fixed_source_binding"):locator.update(row["fixed_source_binding"])
 if sid=="NFK-main":
  locator.update({"repository_ref":"10ca00b79a25321da9d5e850f9a72963e11e7dde","repository_path":nfk_path,"provenance":"Exact own earlier fixed source row explicitly expanded from retained antic manifest; old intermediate null is preserved in intake history, not used as an absent locator."})
 records.append({"id":sid,"retained_copy":row["retained_copy"],"object_kind":"mathematical_main_or_complete_review" if mathematical else kind,
  **{k:row[k] for k in ["bytes","LF","CR","sha256","git_blob"]},"locator":locator,
  "own_prior_complete_body":prior,"current_actual_body_ranges":ranges,"current_distinct_body_LF":len(covered),
  "current_complete_body":whole,"cumulative_personal_complete_body":prior or whole,
  "own_history_record_pointer":"source-identity-and-reuse.json#new_source_copies["+str(index)+"]",
  "actual_contract_and_boundary":contracts[sid],"new_review_vote":False,"LPO_candidate_exposure":False})

math=[r for r in records if r["object_kind"]=="mathematical_main_or_complete_review"]
new=[r for r in math if not r["own_prior_complete_body"]]
full=[r for r in math if r["current_complete_body"]]
partial=[r for r in math if r["current_distinct_body_LF"] and not r["current_complete_body"]]
assert len(math)==24 and len(new)==2 and sum(r["LF"] for r in new)==361
assert len(full)==9 and sum(r["LF"] for r in full)==1487
assert len(partial)==4 and sum(r["current_distinct_body_LF"] for r in partial)==699
ppd=[]
for row in intake["PPD_retained_objects"]:
 name=Path(row["retained_copy"]).name
 if name.startswith("genuine-"):scope={"body_read_kind":"complete","actual_body_ranges":[[1,105],[106,210],[211,296]],"scope":"All27 PPD formulas, proofs, tables and limits understood as predecessor candidate source, not a complete independent PPD review or approved LPO premise."}
 elif name=="ppd-freeze.json":scope={"body_read_kind":"complete_structural_metadata","actual_structure_read":"All top-level fields and all48 bound rows, batches1-24 and25-48; no claim that the484 raw JSON lines were all displayed consecutively."}
 else:scope={"body_read_kind":"complete","actual_body_ranges":[[1,row["LF"]]],"scope":"Entire predecessor roles/request/readback; its PPD-review request is source material, not an assignment to perform or pre-record that review."}
 ppd.append({**row,**scope,"preparer_PPD_review_vote":False,"LPO_candidate_exposure":False})

data={"preparer":"/root/main_frontier_audit","compiled_utc":datetime.now(timezone.utc).isoformat(),
 "LPO_candidate_body_formula_roles_request_received_or_read":False,"topic_blindness_claim":False,
 "source_objects":len(records),"mathematical_source_objects":len(math),"prior_personally_complete_math":len(math)-len(new),
 "first_full_old_math_bodies_now":len(new),"first_full_old_math_LF_now":361,
 "current_full_math_bodies":9,"current_full_math_LF":1487,"current_targeted_math_bodies":4,"current_targeted_math_LF":699,
 "current_math_body_LF_excluding_PPD":2186,"PPD_candidate_main_full_LF":296,
 "current_instruction_and_role_full_LF":84,"records":records,"PPD_records":ppd,
 "own_previous_metadata_current_reads":"Relevant exact old source-history rows and parent manifest fields read structurally; old whole JSON files are not all claimed as newly displayed. Initial main previews and clipped navigation are not additional body LF.",
 "new_authenticated_repository_calls":{"identity":1,"whole_UTF8_files":2,"direct_trees":2,"network_retries":0,"network_failures":0},
 "local_copy_serialization_repair":"Two new CGP copies initially had one extra final LF from own patch serialization; restored before whole-body reading after exact returned/tree Git blob comparison. See copy-serialization-repair.json.",
 "navigation_display_truncations":1,"navigation_recovery":"Overbroad keyword rg on IH/SSG/MPC clipped. A bounded headings-only inventory followed; all actually needed passages were displayed in exact listed ranges. No clipped display is counted as whole or additional body reading.",
 "metadata_display_truncations":1,"metadata_display_recovery":"The aggregate functions output of two successful coverage-structure displays clipped around records13-16. All four records were then individually redisplayed in full; every coverage field and record has now been read structurally. This is separate from the earlier navigation clipping.",
 "own_patch_context_mismatches":1,"own_patch_context_recovery":"A metadata-ledger insertion expected a separate navigation_recovery line, but the writer used one combined line. The patch was rejected without edits; after reading the exact context the corrected patch succeeded. No source body, old freeze, or candidate was changed.",
 "new_primary_GETs":0,"retained_primary_scope":"HJK: own prior FCC-preparation primary-source-provenance.json. DCP: exact own earlier same-pool-physical-preparation source-coverage primary field, separately retained with its matched old freeze binding in prior-primary-scope-clarification.json. Both retain their actual old semantic ranges; no new primary, whole typed-FK/KS ancestry, or Newman premise is claimed.",
 "not_newly_read_or_adopted":["LPO main, contributions, request, new formulas","root MCE or gated new drafts","independent PPD review not yet delivered","PPD SP278/P21-review239 full bodies and other unopened ancestor bodies","new whole OC/IH independent reviews or complete CT/PCC/KS ancestry","strict susceptibility refinement","whole unavailable SCL","whole Newman PDF/images/raw","PPD helper and source-manifest semantic contents"],
 "source_authors_or_root_readings_inherited":False,"preparer_roles":"Actual continuing nonauthor MSB/QAC/ACM/MPC/FCC reviewer; source reader for SSG/CMS and old sources. No current LPO or PPD authorship, proof contribution, review verdict or new source vote.",
 "received_helpers_executed":False,"mathematical_programs_executed":False,"original_problem":"OPEN"}
p=HERE/"source-reading-coverage.json";assert not p.exists();p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
b=p.read_bytes();print(json.dumps({"file":p.name,"bytes":len(b),"LF":b.count(b"\n"),"sha256":hashlib.sha256(b).hexdigest(),"sources":27,"math":24,"full_math_LF":1487,"partial_math_LF":699,"PPD_main_LF":296},ensure_ascii=False))
