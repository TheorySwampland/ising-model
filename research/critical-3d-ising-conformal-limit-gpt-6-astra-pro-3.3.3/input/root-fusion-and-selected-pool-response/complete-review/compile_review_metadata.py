"""Self-authored review metadata only. No candidate helper import or mathematics run."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
PREP = ROOT.parent / "rpf-review-preparation"
RECEIVED = ROOT / "received-rpf"
NOW = datetime.now(timezone.utc).isoformat()


def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest())


def put(name, obj):
    path = ROOT / name
    assert not path.exists(), f"Refusing overwrite: {path}"
    with path.open("x", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


receipt = json.loads((ROOT / "candidate-reception.json").read_text())
prep = json.loads((ROOT / "own-before-candidate-preparation/source-reading-coverage.json").read_text())
manifest = json.loads((RECEIVED / "source-manifest.json").read_text())
main = RECEIVED / "root-fusion-and-parity-measurable-irm-pool-response.md"
main_id = identity(main)
assert main_id["LF"] == 294
assert main_id["sha256"] == "f1daf3771fda1fb490795e2ba7d1c5bc35411da6af15d3239c92dcd5d74cfecc"
tags = re.findall(r"\\tag\{(RPF\d+)\}", main.read_text())
assert tags == [f"RPF{i}" for i in range(1, 21)]

# All following proof assessments are manually authored text, not program-derived results.
FORMULAS = [
    (1, 16, 24, "原模型、双原 prior 与 source 单位", "原临界 free Z3、R>=1 实数、w/lambda/V/delta 和 p 固定；有限图另用真实原 V 与任意正 comparison lambda。物理重复标签保留。", "SP/IH/SSG 原概率与 source 合同", "finite algebra / actual homogeneous Gaussian constants separated"),
    (2, 32, 41, "实际 whole-chi 与 minimum-hit projected density", "保留真实 d=L-Lnext，LH clipped normalized hit fraction；m_aux=0 伴随零 mass。旧 IRM masks parity 可测，telescope 使 j<=1_As xi<=B。", "LH5-10, IRM12-17, OC8-13, IH magnitude cancellation", "only stated IRM parity masks; no arbitrary count-sensitive selector"),
    (3, 49, 56, "实际 queried padding 条件律", "ordinary completion 后两 residual sources 真空；conditional even-zero probability sech J，双零 sech^2 J。finite independent union bits 的 p=tanh^2 J 与真 remainder 独立；j 在 coarse field 抵消。", "SP2-5, SSG5-8", "condition on parity record plus targets, not full integers"),
    (4, 62, 66, "原 root-color coefficient", "先平均 first-spin signs 得 b；r_i=E[Uq_i] 是旧 CMS coefficient / V，旧 flip 给 Vr_i>=W_Ki^2。", "SSG17-19 / CMS4-6", "same full N and original augmentation kernel"),
    (5, 71, 79, "精确 root fusion", "旧 color equality 概率1/2；qi 1_eq=(qi+qj)/2，故条件旧项为 ri+rj；forcing 原边仅另加 2 WD_i WD_j /V，已连接分支零。", "old product q law plus author finite proof", "kernel comparison only, no current sampling-law monotonicity"),
    (6, 83, 86, "genuine root-padding 单调", "每个 queried double-even edge 碰 A；翻 bit 只融合 root 或不变，用 RPF5 与另一 r>=0。positive even magnitudes 仅影响 counts，不改变此 kernel partition。", "SP3-5 and RPF5", "r_K only, no Y_N/U^2/mixed-fourth monotonicity"),
    (7, 94, 100, "full pool 到 queried positive block", "MPC mixed coefficients 在同 N 非负，限制 v 到 T 合法；M_T1 M_T2=WT^2 q_K 给 V WT^2 rK，J 保留 lambda V WE。", "MPC5-12, PPD original J", "T subset K is certified; full E not assumed monochromatic"),
    (8, 102, 106, "两个 bit-association 下界", "parity-known double-even anchors 给 EWT>=pWE，Jensen 给二阶 p^2；WT、WT^2、rK 同一 product bits 上 nonnegative increasing，先固定真实 residual currents。", "SP genuine anchors / RPF6", "conditional original residual law and same bit product"),
    (9, 110, 116, "same-law padding fee", "j 与 WE 在 coarse field 固定，除 WE 后平均得到 J>=p^2 R；R非负。同 gate 插入两边仍有效。", "RPF7-8", "no fixed-gate positive response supplied"),
    (10, 122, 127, "原 profile 的 unit-noise block statistic", "coefficients sqrt(w/WT) 的范数1，signal sqrt(alpha WT/lambda)；two noises independent，T 来自可见 integers，不透露 latent K。", "SSG Gaussian observation and certified block", "supported prior has WT>0; formal zero block convention"),
    (11, 142, 155, "未归一 response / trial second moment / energy", "noise averaging 给 alpha E[j WT/lambda rK] 和 E[j(1+theta)^2]；one-power padding 用 p。moment bound 保留 m、2B alpha/p、2B alpha^2/p^2；finite-measure CS 无漏 m。", "RPF8/10, PPD19, GM5-6", "finite graph keeps exact denominator; m=0 never normalized"),
    (12, 159, 168, "正有界 sine probe", "global q flip 去常数项；unit independent noises 给 exp(-t^2)，root posterior 给 r_beta sin^2(t sqrt(theta))；gate restriction允许4/pi^2 下界再用同 gate p-fee。", "RPF8/10 and exact binary channel", "0<alpha<=alpha0, t^2 alpha0 L<=pi^2/4; no unscaled alpha->0 floor"),
    (13, 174, 179, "conditional physical variance root deletion", "固定外部 colors/coins，root +/- 的 squared-mass increments half-sum 等于旧 b*qK coefficient。删除 K vertices 且 source zero-extended，因此 VrK=A_N-A_ext。", "SSG19/CMS6 flip, author deletion identification", "pointwise kernel identity before current averaging"),
    (14, 187, 193, "完整根记录的实际 exterior factorization", "K/internal two integers/zero boundary/four marks 重建全部 ordinary history；sources inside K 使 actual exterior independent vacua。vacuum physical kernel 平均为 hole free product，g在K-field可测方可提出。", "finite factorial weights, CFK vacuum and complete roots, SP", "no unexposed exterior-sensitive weight; fixed-hole passage separately proved"),
    (15, 197, 202, "selected 单副本非严格 variance floor", "RPF4/14 非负根系数，加 SP8 E(1-v)=delta，得 E jY>=E jv>=m-Bdelta。normalization requires m>0。", "RPF14 and SP8", "not strict excess and cannot square into selected U^2"),
    (16, 208, 215, "实际 selected weighted excess 分解", "g=jWE/lambda 固定R有界且K-field可测；add/subtract 1 gives R=X+D。", "RPF14", "same original j, source, prior, lambda and optional gate"),
    (17, 217, 223, "完整 deletion error 的 sqrt-delta 支付", "GKS zero-extended deletion gives 0<=1-v<=1；Cauchy 用原 EW_E^2/lambda^2<=2/p^2 与 SP8，得到 sqrt2 B/p sqrt(delta)。", "SP8, original GM/PPD pool moments", "original all-real Gaussian only for displayed constant"),
    (18, 227, 232, "方向、positive part 与同 gate", "R>=0,D>=0,D<=epsilon，所以 X>=-epsilon 且 R>=X_+；结合 J>=p^2R 得两条正确下界。", "RPF9/16/17", "fixed B,p collapse family is stipulated, no positive X proved"),
    (19, 236, 240, "unselected hidden-mark calibration", "CFK output rho B、E_Brho=1，故 E_PY=E_Brho^2；RPF14 g=1 与 SP8 给 E_Pr=Var_Brho+delta。", "CFK F7-11 and SP8", "unselected P; independent target integrates to one"),
    (20, 242, 246, "实际 selector covariance", "展开 E Z(Y-1)，保留 Cov_P(Z,Y) 与 (EZ)Var_Brho；fusion 不给 Y 或此 covariance sign。", "RPF19 / elementary expectation identity", "negative covariance cannot be discarded")
]

formula_records = [dict(formula=f"RPF{i}", display_LF=[a,b], subject=title,
                        independent_check=check, exact_source_contract=src,
                        retained_boundary=boundary, conclusion="PASS within stated scope",
                        mandatory_correction=False, proof_program_used=False)
                   for i,a,b,title,check,src,boundary in FORMULAS]

UNNUMBERED = [
    ("U01", [[1,14]], "整篇 outcome、sole author 与原问题 OPEN；没有提前付正J。"),
    ("U02", [[25,28]], "有限任意 source vs homogeneous Gaussian moment constants；双原 prior、rich/coarse record 和实际 kernel。"),
    ("U03", [[42,48],[57,58]], "actual projected density、parity measurability、integer cancellation、零辅助 mass、禁止 count-sensitive generalization。"),
    ("U04", [[67,70],[80,82],[87,88]], "CMS系数单位、color-equality半概率、augmentation已连接case、root-only fusion说明。"),
    ("U05", [[91,93],[101,107]], "MPC f_ij polynomial positivity、anchor选择、Jensen、last-bit covariance完整论证。"),
    ("U06", [[109,109],[117,118]], "同一原 conditional law 积分与同gate，不断言固定gate支付。"),
    ("U07", [[128,137]], "rich record/原 profile、WT>0、独立root-sign symmetry，完整tanh-product posterior和Q，包括Q(0)。"),
    ("U08", [[139,140]], "原 GM 一点／两点 root moments，F<=lambda仅homogeneous；SP genuine padding 后得到原 WE矩。"),
    ("U09", [[156,158],[169,170]], "finite exact denominator、mass零分支、[0,1]test、fixed-record Lip、sin区间／centering。"),
    ("U10", [[180,186],[194,196]], "删根half-sum、完整K-field可测性、factorial exterior vacuum、physical hole marginal、g适用域。"),
    ("U11", [[203,207],[216,216],[224,226],[233,234]], "非严格floor不能平方、g bounded、同gate误差项、fixed-IRM-family限序。"),
    ("U12", [[235,235],[241,241],[247,248]], "unselected density校准和negative covariance边界。"),
    ("U13", [[249,266]], "全文旧LPO6特化：N/N'、heavy方向、两prior、common second actual source/parity/magnitude、原ordinaryfuture、zero minor/bridge/prospective、terminal gate内置。"),
    ("U14", [[268,273]], "mass不能当weighted response；LH partner、CGP pin law均不同；LPO小质量原子不是IRM平均反例；rootblock仅充分。"),
    ("U15", [[274,280]], "finite algebra -> actual countable kernel；finite path witness、完整root integer/closed-boundary atom、非bare cylinder连接通行。"),
    ("U16", [[282,282]], "fixed-hole zero-current event正概率exp(-2 sum J)，同coins删edge使aug components包含，固定hole完整physical kernel通行。"),
    ("U17", [[284,284]], "两个full original priors，exact normalizers，deleted source covariance uniform tail，阈值直接在criticalrecord定义。"),
    ("U18", [[286,289]], "finite pool Gaussian与full source L2，all-real R及alpha/L/t顺序，zero/repeated/bridge/positive-deficit输入边界。"),
    ("U19", [[290,294]], "全部credit、限定dedup、无数学程序／新primary／remote，未支付结论仍OPEN。")
]
unnumbered_records = [dict(id=i, actual_LF=ranges, independent_check=check,
                            conclusion="PASS within stated scope", omitted=False)
                      for i,ranges,check in UNNUMBERED]

REQUESTS = [
    (1,"Original experiment and density measurability",["RPF1","RPF2","RPF3"],["U02","U03"],"真实IRM全部具体mask在coarse parity field；original-heavy整数ratio取消，second law共用；未泛化到任意j。"),
    (2,"Fixed-kernel coefficient and exact fusion",["RPF4","RPF5","RPF6"],["U04"],"半概率、两个根系数之和、2/V修正、同rawcomponent不变；每个bit触root。"),
    (3,"Actual padding payment",["RPF7","RPF8","RPF9"],["U05","U06"],"同N source coefficients非负、同conditional product bits、真residual currents、p/p^2及gate精确。"),
    (4,"Legal observed block and its posterior",["RPF10","RPF11"],["U07","U08","U09"],"完整四标rich record透露T不透露K；unitnoise、tanh后验、原profile与未归一m全核。"),
    (5,"Bounded positive test",["RPF12"],["U09"],"[0,1]、fixedrecordLip、exp(-t^2)、sin^2区间、alpha0 L t限制与alpha0/zero/mass边界。"),
    (6,"Deletion and complete-root conditional law",["RPF13","RPF14","RPF15"],["U10","U11","U15","U16"],"pointwise rootflip、四标completeK internal/zero boundary、实际exterior vacuum与fixedhole physical passage；floor非严格。"),
    (7,"Actual weighted decomposition",["RPF16","RPF17","RPF18"],["U11"],"原WE/lambda、sqrt2 B/p、同gate、方向、fixedIRMcorridor正mass只继承stipulatedfamily。"),
    (8,"Unselected calibration and true branch law",["RPF19","RPF20"],["U12","U13","U14"],"rho output、保留covariance；全文LPO6原heavy-answerfuture与两residual sources；LPO早期小mass边界。"),
    (9,"Critical/countable limits and all-real scales",[],["U15","U16","U17","U18"],"complete roots/tails与supportedintegeratoms，fixed-holecondition概率及containment；fullpriors在fixedR恢复，后scale，不假设threshold连续。"),
    (10,"Full source, role, novelty and nonconclusion audit",[],["U01","U14","U19"],"全部294LF、73roles、27request、11readback和38对象；32source和旧metadata全scope；CFK211纠错；一份当前非作者票，原问题OPEN。")
]
requests = [dict(group=i, title=t, formulas=f, unnumbered=u, independent_check=c,
                 conclusion="PASS within stated scope", mandatory_correction=False)
            for i,t,f,u,c in REQUESTS]

SECTIONS = [
    (1,14,"title/outcomes/roles"),(15,28,"original experiment and units"),
    (29,58,"actual IRM density and parity factorization"),(59,88,"root fusion"),
    (89,118,"same-pool padding"),(119,140,"legal block posterior and pool moments"),
    (141,157,"finite-measure energy"),(158,170,"bounded sine test"),
    (171,195,"root deletion and complete-root disintegration"),(196,204,"selected variance floor"),
    (205,224,"weighted decomposition and error"),(225,234,"positive-part consequences"),
    (235,248,"unselected calibration and covariance"),(249,273,"old branch expansion and nonconverse"),
    (274,289,"critical/full source/all-real limits"),(290,294,"contributions/execution/OPEN")
]
covered = [line for a,b,_ in SECTIONS for line in range(a,b+1)]
assert covered == list(range(1,295))
coverage = dict(kind="complete RPF-v1 nonauthor formula/request/body review", reviewer="/root/main_frontier_audit",
                compiled_utc=NOW, candidate_main_identity=main_id,
                actual_entire_main_read_ranges=[[1,150],[151,294]],
                repeated_same_ranges_counted_as_new_objects=False,
                formulas=formula_records, unnumbered_and_credited=unnumbered_records,
                request_groups=requests,
                continuous_body_partition=[dict(LF=[a,b],subject=s,full_read=True,proof_scope_checked=True) for a,b,s in SECTIONS],
                body_LF_coverage=294, formula_count=20, request_group_count=10,
                verdict="PASS within stated scope", mandatory_corrections=[], blockers=[], unresolved_mathematical_objections=[],
                mathematical_programs=0, metadata_counts_are_not_math_proof=True,
                original_problem="OPEN")

READS = {
    "sources/lh-main.md":[[1,209]], "sources/irm-main.md":[[1,198]],
    "sources/sp-main.md":[[1,156],[212,278]], "sources/cfk-main.md":[[1,304]],
    "sources/cfk-review.md":[[118,211]], "sources/gm-main.md":[[1,90]],
    "sources/cms-main.md":[[1,122],[129,169]], "sources/mpc-main.md":[[34,231]],
    "sources/lpo-main.md":[[1,126]], "sources/ssg-main.md":[[1,112],[166,235]],
    "sources/mpc-roles.md":[[1,55]], "sources/root-agents.md":[[1,30]],
    "sources/own-problem.md":[[1,18]],
    "own-old-source-support/IH-main.md":[[1,108]],
    "own-old-source-support/OC-main.md":[[1,123]],
    "own-old-source-support/CD-main.md":[[1,115]],
}
CONTRACTS = {
    "cfk":"Original current/color/augmentation physical kernel, hidden-mark rho density, complete-root tail/TV and summable-source restoration; no bare-cylinder global-event adoption.",
    "ccs":"Original coloring/physical overlap identity; no sourced current-support association.",
    "ssg":"Actual four-mark integer posterior and certified monochromatic block; original profile and natural source bias.",
    "cms":"Root-color flip normalization and complete-N vs ordinary residual-vacuum measurability distinction.",
    "sp":"Original one-pair NS record, connected queried core, genuine integer padding, complete deletion SP8 and fixed-source limits.",
    "gm":"Only original finite-source one/two-hit identities and homogeneous Gaussian F<=lambda; not IIC law or new root-relative prior.",
    "lh":"Actual answered loss, normalized clipped minimum-hit lift and original-vs-auxiliary future/source weights.",
    "irm":"Fixed corridor/image density B=K0, original cap/guard/late/retained masks; positive mass conditional on stipulated family.",
    "mpc":"Same-N nonnegative mixed-source coefficients and actual infinite kernel; previous reviewer vote not a new vote.",
    "cgp":"Different plus-pin conditional law and covariance; boundary/deduplication only.",
    "ppd":"Original unit-noise full-pool J and actual original pool moments; its old candidate status text remains historical.",
    "lpo":"Original-heavy continuation with both priors/second residual source and small-mass pointwise boundary; no averaged IRM obstruction.",
    "IH":"Original nominal parity policy and integer magnitude cancellation in proper likelihood.",
    "OC":"Genuine original-heavy answer and unchanged ordinary continuation; terminal score not a predictable compensator.",
    "CD":"Exact cap/guard priority, retained crossing answer and completed-selector measurability distinction.",
    "PPD":"Actual complete independent source review first received/read after own LPO freeze, during RPF preparation; no inherited reviewer identity.",
}
META_SCOPES = {
    "sources/ppd-author-freeze.json":"All headers/main/formula tags and all48 bound rows structurally read; nested bodies are not all newly semantically read.",
    "sources/ppd-source-manifest.json":"All headers and40 complete source records read in batches1-20/21-40; historical CFK226 typo retained and corrected by actual211 identity.",
    "sources/lpo-author-freeze.json":"All headers/main/tags and30 bound rows structurally read; later own LPO verdict does not amend this earlier candidate state.",
    "sources/lpo-source-manifest.json":"All20 complete list-form records read as1-10/11-20; prior author reading scope is not reviewer reading.",
}

source_records=[]
for src in receipt["candidate_sources"]:
    rel=src["candidate_source_path"]
    local=RECEIVED/rel
    ident=identity(local)
    for key in ident:
        assert ident[key]==src[key], (rel,key)
    prior=src["own_before_candidate_source_record"]
    mrow=next(x for x in manifest["records"] if x["identity"]["sha256"]==ident["sha256"])
    name=Path(rel).name
    metadata=rel in META_SCOPES
    role=name.endswith("-roles.md") or name in ("root-agents.md","own-problem.md")
    kind="source_metadata" if metadata else ("role_instruction_problem" if role else "mathematical_main_or_complete_review")
    ranges=READS.get(rel,[])
    for a,b in ranges: assert 1<=a<=b<=ident["LF"]
    contract=META_SCOPES.get(rel, CONTRACTS.get(name.split('-')[0], "Role/instruction/problem provenance; not a mathematical proof or independent vote."))
    if role:
        contract="Role, instruction or original-problem provenance only. Attribution/quantifiers are checked; no mathematical proof is adopted from a role ledger."
    row=dict(id=rel,retained_copy="received-rpf/"+rel,original_source_path=src["original_source_path"],
             object_kind=kind,identity=ident,
             fixed_source_locators=mrow.get("inherited_fixed_source_locators"),
             current_copy_bytes_verified=True,prior_own_preparation_record=prior["id"] if prior else None,
             prior_personal_complete_body=bool(prior and prior["cumulative_personal_complete_body"]),
             prior_reading_evidence="own-before-candidate-preparation/source-reading-coverage.json" if prior else None,
             actual_current_body_LF=ranges,current_full_body_read=ranges==[[1,ident["LF"]]],
             current_structural_metadata_read=META_SCOPES.get(rel),
             cumulative_personal_complete_body=(not metadata and (bool(prior and prior["cumulative_personal_complete_body"]) or ranges==[[1,ident["LF"]]])),
             proof_or_source_contract=contract,other_agents_reading_inherited=False,new_ancestor_review_vote=False)
    if rel=="sources/mpc-roles.md":
        row["prior_personal_complete_body"]=True
        row["prior_reading_evidence"]="/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/mpc-review/review-freeze.json"
        row["earlier_own_role_ledger_contact"]="Own completed MPC review phase; outside the27 prep source-row matches. Current all55 LF read again."
    source_records.append(row)

support_records=[]
for src in receipt["own_old_source_support"]:
    rel=src["retained_copy"]
    ident=identity(ROOT/rel)
    for key in ident: assert ident[key]==src[key], (rel,key)
    prior=next(x for x in prep["records"] if x["sha256"]==ident["sha256"])
    ranges=READS.get(rel,[])
    for a,b in ranges: assert 1<=a<=b<=ident["LF"]
    support_records.append(dict(id=prior["id"], retained_copy=rel, original_source_path=src["original_path"],
                                identity=ident, current_copy_bytes_verified=True,
                                prior_own_preparation_record=prior["id"],
                                prior_personal_complete_body=prior["cumulative_personal_complete_body"],
                                prior_reading_evidence="own-before-candidate-preparation/source-reading-coverage.json",
                                actual_current_body_LF=ranges,current_full_body_read=ranges==[[1,ident["LF"]]],
                                fixed_locator=prior["locator"],
                                proof_or_source_contract=CONTRACTS[Path(rel).name.split('-')[0]],
                                other_agents_reading_inherited=False,new_ancestor_review_vote=False))

prior_only=[]
for name in ["NFK-main","NFK-review","LPO-own-review"]:
    p=next(x for x in prep["records"] if x["id"]==name)
    prior_only.append(dict(id=name, exact_old_bound_path=str(PREP/p["retained_copy"]),
                           identity={k:p[k] for k in ["bytes","LF","CR","final_LF","sha256","git_blob"]},
                           original_locator=p["locator"], prior_personal_complete_body=True,
                           actual_current_body_LF=[],current_scope="Exact prior own whole reading/role reused; no current redisplay or new review vote.",
                           present_review_source_copy=False, covered_by_prep_72_bound_identity_check=True))

math_sources=[x for x in source_records if x["object_kind"]=="mathematical_main_or_complete_review"]
assert len(math_sources)==22
assert sum(x["identity"]["LF"] for x in math_sources)==5159
assert all(x["prior_personal_complete_body"] for x in math_sources)
current_math_LF=sum(b-a+1 for x in math_sources for a,b in x["actual_current_body_LF"])+sum(b-a+1 for x in support_records for a,b in x["actual_current_body_LF"])
assert current_math_LF==2133
assert sum(x["identity"]["LF"] for x in support_records)==1158
object_records=[]
top_scopes={
    "author-readback.md":"Entire11 LF read as author self-check and formation history, not independent review.",
    "complete-independent-review-request.md":"Entire27 LF and all10 groups read and separately answered in formula-and-request coverage.",
    main.name:"Entire294 LF read in1-150/151-294, repeated full analytic reread; all20 tags and unnumbered text reviewed.",
    "source-reading-and-contributions.md":"Entire73 LF source/role/execution/novelty boundary read; other agents' reading not inherited.",
    "source-manifest.json":"All headers/end fields,32 complete records and6 freeze rows structurally read; no continuous692-LF raw-display claim.",
    "rpf-freeze.json":"All headers/main/tags and37 bound rows structurally read;38 received identities independently checked."
}
for obj in receipt["candidate_files"]:
    row=dict(obj)
    rel=str(Path(obj["retained_copy"]).relative_to("received-rpf"))
    if rel in top_scopes:
        row["current_semantic_scope"]=top_scopes[rel]
    else:
        src=next(x for x in source_records if x["id"]==rel)
        row["current_semantic_scope"]="Exact full source-object scope in source_records/id="+rel
    object_records.append(row)
sources_out=dict(kind="Actual RPF source/object uptake, not inherited reading",reviewer="/root/main_frontier_audit",compiled_utc=NOW,
                 candidate_source_count=32,source_records=source_records,
                 own_support_count=5,own_support_records=support_records,
                 explicit_prior_only_reuse=prior_only,
                 candidate_mathematical_bodies=22,candidate_math_LF=5159,
                 support_mathematical_bodies=5,support_math_LF=1158,
                 all_math_source_bodies_previously_personally_complete=True,
                 first_new_personal_math_ancestor_bodies_after_RPF_receipt=0,
                 actual_current_unique_math_body_LF=2133,current_math_bodies_with_reread_ranges=13,
                 actual_current_full_role_instruction_problem_LF=103,
                 current_RPF_main_roles_request_readback_full_LF=dict(main=294,roles=73,request=27,readback=11),
                 current_main_manifest_structural_scope="All headers/end fields, all32 complete records and all6 old-freeze rows; not692-LF continuous raw display.",
                 current_RPF_freeze_structural_scope="All headers/main/tags and37 bound rows read.",
                 candidate_objects=object_records,
                 six_old_freezes_byte_checked=receipt["six_old_freeze_checks"],
                 six_old_bound_total_currently_verified_at_reception=197,
                 own_prior_preparation_check=receipt["own_prep_freeze_check"],
                 own_prep_evidence_copies=receipt["own_prior_evidence"],
                 current_remote_GET=0,current_primary_GET=0,
                 deeper_primary_scope="No new primary query or full-paper audit. Prior scopes unchanged; CFK complete-component theorem and its source contract, not PASS alone, underlie the fixed-hole proof.",
                 PPD_review_contact="First formally received/read after own LPO freeze, in completed RPF preparation; later status never rewritten into LPO.",
                 historical_CFK_count="211 LF actual source; historical226-LF typo in immutable old PPD metadata retained, not another review.")
sources_out["new_ancestor_review_votes"]=0
sources_out["RPF_vote"]="One current complete nonauthor review only"
sources_out["original_problem"]="OPEN"

events=dict(kind="Current RPF review execution boundary",reviewer="/root/main_frontier_audit",compiled_utc=NOW,
            new_directory_exclusively_created_utc="2026-10-12T04:31:11.893625+00:00",
            reception_verified_utc="2026-10-12T04:36:20.840185+00:00",
            current_source_prep_freeze_sha256="edaa10f4b23540192a1d6827608b1ae543a0442c735762e48fcb0b8ea6ddf32c",
            pre_prep_candidate_body_or_formula_contact=False,topic_blindness_claim=False,
            current_received_candidate="RPF-v1 only",
            shell_or_metadata_nonzero_exit_before_this_compile=0,
            source_or_candidate_identity_mismatches_at_reception=0,
            navigation_display_clipping=[
                dict(id="E1",kind="old-source rg display",detail="IH/OC combined rg8448 tokens clipped at7000; never counted whole body.",recovery="Complete IH1-108/OC1-123 actual contracts read; unshown other hits not adopted."),
                dict(id="E2",kind="outer independent-call display",detail="CMS/MPC/LPO/MPC-roles output10148 clipped at10000; LPO excerpt omitted148 tokens.",recovery="LPO1-126 wholly redisplayed untruncated. Candidate RPF unaffected."),
                dict(id="E3",kind="old-source rg display",detail="SSG/CMS broad query5410 tokens clipped at2500; never counted as whole reading.",recovery="Actual proof excerpts SSG1-112/166-235 and CMS1-122/129-169 fully read; remaining unshown hits unused.")],
            candidate_main_clipped_reads=0,unresolved_adopted_body_gaps=0,
            author_metadata_failures_are_current_reviewer_failures=False,
            own_prep_failures_are_current_review_failures=False,
            new_remote_GET=0,new_primary_GET=0,remote_writes=0,other_unit_writes=0,
            received_helpers_executed_or_imported=0,mathematical_programs=0,
            python="self-authored metadata only; uv run --no-project python",
            prohibited_MGC_MCE_FNC_HV_candidate_contact=False,AGENTS2_or_Forum_body_read=False,
            reviewer_proof_repair_or_coauthorship=False,
            old_freezes_modified=False,candidate_files_modified=False,
            verdict="PASS within stated scope",mandatory_corrections=[],blockers=[],original_problem="OPEN")

put("formula-and-request-coverage.json",coverage)
put("source-object-coverage.json",sources_out)
put("execution-events.json",events)
print(json.dumps(dict(compiled_utc=NOW,formulas=len(formula_records),unnumbered=len(unnumbered_records),requests=len(requests),whole_main_LF=len(covered),sources=len(source_records),support=len(support_records),prior_only=len(prior_only),current_math_LF=current_math_LF),ensure_ascii=False))
