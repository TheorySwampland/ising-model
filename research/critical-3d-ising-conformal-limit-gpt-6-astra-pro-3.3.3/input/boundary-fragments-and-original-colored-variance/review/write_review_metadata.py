"""Own BFV manual-review metadata serialization; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
MAIN = HERE / 'received-author/boundary-fragments-and-the-original-colored-fk-variance-budget.md'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
NOW = datetime.now(timezone.utc).isoformat()


def read_json(path):
    return json.loads((HERE / path).read_text())


def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                final_LF=raw.endswith(b'\n'), sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest())


def save(name, data):
    with (HERE / name).open('x') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


manual_formulas = [
    ('原 probability 与两个完整 ordered priors', 'V>0，π总和1；所有重复 physical marks保留，仅源集用对称差。给生成pair后的两integer current law不变。K是实际完整raw union component，包括对角生成singleton。', 'CFK F7、SP原概率、BFV finite setup', '无deleted prior或预先删除target pair。'),
    ('真实 answered-loss / whole-chi / minimum-hit', 'd为实际已回答loss；辅助hit已以真实normalized law积分，ω零分母为0。cap/guard/proper prospective exclusion/allowed crossing/late/γ及fixed corridor B都来自原IRM12–17和RPF2。完整K数据逐步重建β/F/E/j/Z。', 'LH3–10、IRM12–17、RPF2、SP几何', 'live第二残源不换vacuum；不扩成任意integer-dependent mask。'),
    ('原physical kernel和同Z根响应', 'q fair rawblocks、同色p1 augmentation、fair firstsign构成原K_G。r≥0且r≤Y用root-flip deletion；Z为完整K字段可测，故EZr=EZbar r。', 'CFK F1–11、RPF4/13–14', 'latent完整K字段不公开；无Z独立性假设。'),
    ('完整 colored-FK base field', 'S/T4/ρ/d含全部components及isolates。Base physical marginal为两原replicas，给q是coupling2J的FK参数1-exp(-4J)，区别actualaugmentationp1。Eρ=1。', 'CFK F7–11', '不等同CCS coloring-only密度。'),
    ('两conditional second moments', '给完整(q,Ω)的firstsigns公平独立，secondsign乘固定qC，两条件secondmoments皆S；U的条件mean为d。直接证明完整字段。', 'CFK完整sign kernel、BFV4', '不从较粗字段norm反向提升。'),
    ('2−δ 和 k! full-field预算', '条件Jensen与独立原replicas给四阶交叉项(2m4+2V²)/(4V²)=2−δ。非负源even moment卷积由(1−z)^(-1/2)平方的系数得k!；(-1)!!=1保留全部端点。', 'CCS14–15方法及完整review、原even moments', '旧CFK较松常数仍有效；不是新primary范围。'),
    ('原source-bias后的三阶根矩24', '原hidden-mark输出ρB；Y=E_Nρ，故EPY³≤EBρ⁴≤24。r≤Y和完整K conditional Jensen给EPbar r³≤24。额外ρ不能漏。', 'CFK F7–11、RPF deletion、BFV6', '只未选择norm；targetprior仅此合法积分1。'),
    ('真实完整根外部和h/κ/κ2', '保留四marks及internal counts条件化完整zero-boundary atom，factorial weights给两独立exterior vacua。h=1-exp(-2J nboundary)，仅有限边界接触components非零。', 'RPF13、BCR5/10、BFV§4', '内部normalizers和两prior仍在原完整K law；非liveprefixvacuum。'),
    ('单一共同root color的half系数', '给exterior joint(q,Ω)和rootcolor，不同D coinsets不交。单一fairroot平均给h/2与hhprime*1samecolor/2；不能乘无条件marginals。', 'BCR11与原kernel', '不假设q给Ω后独立；pair不是1/4。'),
    ('旧BCR三项root response', 'total-square increase为a²+2aΣIWD+2ΣpairsIIprimeWDWDprime，两个2抵掉half，得Vbar r=a²+ab+qpartial。完整未编号rootflip证明已核。', 'BCR13、RPF旧flip/deletion', '旧证明归旧来源；empty/singleton/zero components覆盖。'),
    ('新增遗漏diagonal比较', '增强root mass square为(a+ΣIWD)²，比total-square increment多ΣIWD²，其条件mean为Vκ/2，故L=bar r+κ/2。', 'BFV8–10的完整展开', '两种root二阶mass不可混同；重复marks未删。'),
    ('非负fragment与deletion上界', '0≤h²≤h≤1给κ2≤κ≤EH ΣWD²/V=v；普通ferromagnetic source-zero-extension deletion给v≤1。', '原spin variance比较、CFK exterior marginal', '不声明raw-current support随机单调。'),
    ('实际marked output law', '保持wawb/V与1(a↔b in Ω)的精确baseB密度。currents给marks law不变；独立targetpair留到未选择平均才积分1。', 'CFK F7及完整review', '不是auxiliary joint或deleted-source prior。'),
    ('原增强root square平均', '按同组件orderedpairs求和wawb WCa²/V²给T4含diagonal。Rademacher m4/V²=3Eρ²−2ET4，故EPL=3υ/2+δ。', 'CFK marked law、经典fourth moment', '不能把EPL误写为υ+δ。'),
    ('原root response平均', '先firstsign平均U得d，再sum qK=q_a的原标记权又得d，EPr=EBd²。Pplus/Pminus条件上使用disjoint signs，ρ²−d² mixed moment等于1−δ，得EPr=υ+δ。', 'RPF19旧calibration、BFV直接复核', '只条件plus/minus独立；不宣称无条件独立。'),
    ('精确原P碎片预算', 'BFV11两边原P平均，减EPL−EPr=(3υ/2+δ)−(υ+δ)，得EPκ=υ；完整marks/counts只在此未选择expectation最终积分。', 'BFV11/14/15', '与SP8/κ≤v相容但不循环依赖consistencycheck。'),
    ('同实际Z的D1/D2', 'κ²≤κ及EPκ=υ；原P Cauchy和||Z||2≤B LE给D2≤D1≤B LE sqrtυ。Θ(K)=E[Z|K]保留全部source/count/selector相关性。', 'BFV12/16、原P Cauchy', '不把未选择平均当选择后mean或正lower。'),
    ('根响应四分之一次方上界', '非负bar r的Cauchy插值Ebar r²≤(Ebar r Ebar r³)^1/2≤sqrt(24(υ+δ))，再和原Z做Cauchy。有限图保留真实LE。', 'BFV7/15/17', '无selected positive moment或monotonicity输入。'),
    ('原Gaussian常数和必要条件', '固定GM6 marks及外部平方、原π平均给EWK²≤2λ²；genuine queried padding给LE≤sqrt2/pD。根上界四次方常数4*24=96。B=0不除，m=0不normalize，positive normalized-root liminf需明确m0/r0/fixedB/pD/δcollapse。', 'GM5–6、SP、PPD17–19', '正根/正mass前提未由本文支付；非原Gaussian有限图不得套常数。'),
    ('旧two-color exactrelation', 'H+I=2E Z(Bplus²+Bminus²)/V=2D2+4Bpartial，保留h²WD²diagonal及无序同色distinctpairs。', 'BCR两色代数', '旧代数无新root/本review贡献。'),
    ('selected boundary-square上下界', 'H/I非负及Bpartial≤R，移项给lower max(0,H/4−B LE sqrtυ/2)与各square≤4Rupper+2B LE sqrtυ。', 'BFV10/17/18/20', 'diagonal趋零不表示pair正。'),
    ('unthinned真实pair比较', '真实contact n≥1给p1≤h≤1，逐项非负比较p1²Xi≤Bpartial≤R；原Z/V、同色和互异components全保留。', 'BCR contactquantity、BFV18/21', 'root/pair decay不扩大为全池Jupper。'),
    ('有符号first-current辅助约束', 'n1加1-exp(-J)coins与actualparity remainder，用同Z得EZS(ωminus)=EZV(GminusF)。fullK identity给R=C+M+Q；M/Q≥0而C signed；t=1−v,Et=δ,t²≤t给Q≤B LE sqrtδ，故−Qbound≤C+M≤Rupper。', 'FNC4–9、SP8、RPF complete-root', '共享n1不供independence；无C单独sign或criticalfinitegraph反例。'),
    ('原same-poolGaussian系数及充分方向', 'richβ不增latent信息；noise标准差1且强度sqrt(αw/λ)，J原分母λ V WE。WE=0约定0；reviewedRPF genuinepadding对原parityselectors给J≥pD²R。', 'SSG/PPD原observer、RPF7–9', '不反向推J/predictor/selectedU²upper；α0noise且旧positive-strength/gate保留。'),
]
assert len(manual_formulas) == 24
lines = MAIN.read_text().splitlines()
tagged = [(i+1, int(match.group(1))) for i,line in enumerate(lines)
          if (match := re.search(r'\\tag\{BFV(\d+)\}', line))]
assert [number for _,number in tagged] == list(range(1,25))
formula_rows = []
for (tag_line, number), (subject, check, source, boundary) in zip(tagged, manual_formulas):
    start = max(i+1 for i in range(tag_line) if lines[i].strip() == r'\[')
    end = next(i+1 for i in range(tag_line, len(lines)) if lines[i].strip() == r'\]')
    formula_rows.append(dict(formula=f'BFV{number}', display_LF=[start,end], tag_LF=tag_line,
                             subject=subject, manual_independent_check=check,
                             source_contract=source, retained_boundary=boundary,
                             conclusion='PASS within stated scope', mandatory_correction=False))

manual_body = [
    (1,12,'目标/范围/形成史','独立新作者身份、原题OPEN、root-route范围与wholepool非结论完整核。'),
    (13,24,'原有限law/marks/completeK','原Vδπ、twoorderedpriors、integersectors、diagonal及singletonroot核。'),
    (25,41,'真selector与完整信息重建','全部d/ω/capguard/proper/late/γ及fullK可测归纳、parity与integer范围核。'),
    (42,52,'实际K_G和root coefficient','q/p1/signs与两个replicas、r非负、同Z条件平均与latent边界核。'),
    (53,72,'完整basefield的条件矩','p2与p1区别、fullS/T4/ρ/d、两conditionalsecondmoments、coarserprojection边界核。'),
    (73,89,'全部moment证明和旧方法归属','2−δ交叉项、k!系数证明、(-1)!!、旧looserceilings合法性核。'),
    (90,97,'source bias与cubic24','未选择ρBlaw、Y conditionalJensen、r≤Y、目标prior合法积分与selectednorm边界核。'),
    (98,109,'完整根双vacuum与h定义','两整数内外factorization、源/marknormalizers、joint exterior kernel、a/v/h/κ/κ2核。'),
    (110,118,'commonrootcolor attachment','独立仅在给rootcolor与exteriorjoint后、half系数、非乘marginals核。'),
    (119,132,'旧BCRroot展开完整证明','Qpartialdistinctsamecolor无序、total-square increase、rootflip与系数核。'),
    (133,149,'rootmass额外diagonal及删除范围','L定义、L−r=κ/2、零组件/空exterior、κ2≤κ≤v≤1、非rawcurrentmonotonicity核。'),
    (150,168,'markednormalization与增强root均值','精确marked输出、targetprior适时积分、diagonalpairs、Rademacherfourth与3υ/2+δ核。'),
    (169,191,'root mean直接证明及精确budget','EPr=EBd²、plus/minusconditionalindependence、全部mixed等式、EPκ=υ及非循环consistency核。'),
    (192,208,'actualweightedfragment payment','LE定义、D1/D2、两步Cauchy、实际Θ(K)不可常量替换核。'),
    (209,223,'根norm插值','全部未编号Cauchy说明、24及quarterpower、有限图保留LE核。'),
    (224,240,'原criticalGaussian/real尺度/量词','原wRλRVR、pD、GM/PPD预算、96、B0/m0边界和所有positive normalized-root liminf前提核。'),
    (241,259,'weightedtwo-color定义与归属','H/I/Bpartial同Z、未编号定义、diagonal系数、旧BCRcredit核。'),
    (260,284,'boundarysquare与Xi后果','BFV21/22全部上下界、contactpairs定义、p1²、fixedbounds下collapse而无positivepair/fullJupper核。'),
    (285,301,'完整FNC辅助约束','全部auxcoins/graphs/A1/C/M/Q定义、conditionalparity接口、sameZidentity与signednet、formationpending核。'),
    (302,322,'原observer和未付fixedmass目标','noiseunits/β/WE0/J方向、α0与oldgate、Θcorrelation、fixedmass不等于正根核。'),
    (323,329,'finiteatoms至critical/fixedhole','完整zero-boundaryfactorization、CFKexit/completeTV而非cylinder、positivepriorpairconditioning、fixedhole正概率与samecoin包含核。'),
    (330,335,'两个fullpriors及allrealpassage','四markmass(VA/V)²、固定R全部momentsdomination、actualthreshold先构造、finite-rootrecordcountability、变量bounds核。'),
    (336,343,'贡献去重/来源/全部nonconclusions','selectedsoleproof、oldCFK/CCS/RPF/BCR/GM/FNC/HV、root两色chronology、无正J/R/Binder/limit/CCV核。'),
]
body_rows=[]
next_line=1
for index,(start,end,subject,check) in enumerate(manual_body,1):
    assert start == next_line and end >= start
    next_line=end+1
    body_rows.append(dict(id=f'U{index:02d}', whole_body_LF=[start,end], subject=subject,
                          manual_check_including_unnumbered_proofs=check, entire_range_read=True,
                          conclusion='PASS within stated scope', mandatory_correction=False))
assert next_line == len(lines)+1 == 344
request_specs=[
    ('原 probability/actual completed weight',list(range(1,4)),['U02','U03','U04'],'报告§3；源/两prior/真整数、全部原selector和信息重建完整检查。'),
    ('Full colored-FK field/two-replica moments',list(range(4,8)),['U05','U06','U07'],'报告§4；完整CFK/CCS正文和review、crossmoments/k!/sourcebias24逐项检查。'),
    ('Complete-root disintegration/boundary attachment',list(range(8,11)),['U08','U09','U10'],'报告§5；原fullK条件、双vacuum、单一rootcolor及所有half/零情况检查。'),
    ('Rootsquare/exact fragment budget',list(range(11,17)),['U11','U12','U13'],'报告§5–6；L与totalincrement区别、two-marknormalization、diagonal、plus/minus证明及budget检查。'),
    ('Same-density payment/interpolation',list(range(17,20)),['U14','U15','U16'],'报告§7；actualΘ、Cauchy、GM6外部平方、genuinepadding、24/sqrt2/pD/96和全部量词检查。'),
    ('Boundary squares/pairs',list(range(20,23)),['U17','U18'],'报告§8；oldtwocolor、h²diagonal、nonnegativebounds、p1²contactpairs及wholepool边界检查。'),
    ('Signed auxiliary comparison',[23],['U19'],'报告§8；原n1辅核、sameZparityremainder、C/M/Q所有定义/符号/不推出单独sign检查。'),
    ('Exactly original Gaussian observer',[24],['U20'],'报告§9；unitnoise/β/no latent、WE0、原充分方向、α0与oldgate前提检查。'),
    ('Finite/critical/full-source/all-real passages',[],['U03','U08','U13','U16','U18','U19','U20','U21','U22'],'报告§9及各节；completecomponents非local、fixedhole、两fullpriors、全部moments、threshold与allreal检查。'),
    ('Complete sources/contributions/execution/nonconclusions',[],['U01','U23'],'报告§1–2/10及全包scope/execution；所有source精确身份/个人实际范围、晚到BCR时序、角色去重、helpers不执行及OPEN检查。'),
]
requests=[dict(group=i,title=title,formulas=[f'BFV{k}' for k in nums],
               whole_body_groups=groups,manual_independent_check=check,
               conclusion='PASS within stated scope',mandatory_correction=False)
          for i,(title,nums,groups,check) in enumerate(request_specs,1)]
formula_data=dict(kind='BFV-v1 complete independent formula/request/whole-body coverage',
                  reviewer='/root/source_response_route',compiled_utc=NOW,
                  candidate_identity=identity(MAIN),actual_full_main_reads=[[[1,175],[176,343]],[[1,175],[176,343]]],
                  candidate_main_clipping=0,formula_count=24,whole_body_group_count=len(body_rows),
                  whole_body_LF_covered=343,request_group_count=10,
                  formulas=formula_rows,continuous_whole_body_and_unnumbered_groups=body_rows,
                  request_groups=requests,verdict='PASS within stated scope',
                  mandatory_corrections=[],blockers=[],unresolved_mathematical_objections=[],
                  new_BFV_complete_nonauthor_votes=1,new_ancestor_votes=0,
                  candidate_or_old_source_repaired=False,reviewer_candidate_proof_contribution=False,
                  metadata_only_tag_and_LF_continuity_check_not_a_math_program=True,
                  received_helper_execution_import_source=0,mathematical_programs=0,original_problem='OPEN')

receipt=read_json('candidate-reception.json')
late=read_json('late-bcr-reception.json')
registry_specs=[('prior-preparation/source-scope.json','records'),
                ('prior-fnc/final-source-object-coverage.json','records')]
registries=[(name,read_json(name)[key]) for name,key in registry_specs]


def prior_anchors(sha):
    anchors=[]
    for registry,rows in registries:
        for index,row in enumerate(rows):
            if row.get('sha256') != sha:
                continue
            anchors.append(dict(registry=registry,record_index_zero_based=index,
                                old_object=row.get('object_key',row.get('retained_path',row.get('original_path'))),
                                old_category=row.get('reading_category',row.get('category')),
                                old_current_ranges=row.get('current_display_ranges',row.get('actual_display_ranges',[])),
                                old_scope=row.get('scope',row.get('mathematical_or_role_use',row.get('role_and_use'))),
                                same_reader='/root/source_response_route',
                                exact_identity_match=True,not_a_new_raw_read_or_vote=True))
    return anchors


current_source_ranges={
    'root-agents.md':[[1,30]],'own-problem.md':[[1,18]],
    'cfk-main.md':[[1,178],[179,350]],'cfk-review.md':[[1,211]],
    'ccs-main.md':[[1,289]],'ccs-review.md':[[1,195]],
    'rpf-main.md':[[1,89],[90,225],[226,294]],
    'fnc-main.md':[[1,89],[90,200],[291,336]],
    'bcr-main.md':[[95,167]],'gm-main.md':[[1,100]],'sp-main.md':[[1,120]],
    'irm-main.md':[[111,198]],'ppd-main.md':[[134,210]],
    'hv-main.md':[[337,439],[680,733]],'hv-review.md':[[1,58]],
}
source_uses={
    'root':'完整根AGENTS governing scope；不读AGENTS2/Forum，root唯一发布。',
    'own':'原实际critical Z3 fixedpower/fullmesh目标OPEN。',
    'cfk':'原marked输出与hiddenmarkρB、actualK_G、完整(q,Ω)signkernel、fixed-sourcecomplete-componentcritical/full-prior合同；不继承更深primary阅读。',
    'ccs':'旧双replica条件Jensen和原nonnegative-sourceevenmoments；BFV直接核明fullfield再用方法。',
    'sp':'原ordinary/proper NS合同、真实queriedintegerpadding与fullK deletion deficit；第二live残源保留。',
    'gm':'GM5原Gaussian convolutionupper与GM6fixedmarks twohit/外部square、原π平均；无IIC prior移植。',
    'ppd':'原genuinepadding池质量budget和λ/V/noise单位；本人历史一票和N1countability边界，不加新票。',
    'lh':'真实loss/hit和auxnormalizedratio；保留原第二残源和普通未来。',
    'irm':'指定wholeχ/minhit、fixedcorridorB、capguard/propercrossinglate；不造任意selector。',
    'rpf':'原fullK reconstruction、rootflip/deletion/原rootmean、genuinepadding同池充分方向；review为main_frontier旧一票。',
    'bcr':'完整条件双vacuum、共同rootcolor attachment、同色distinctpair和旧twocolor代数；形成期pending，晚到review单列。',
    'fnc':'actual n1辅助FK与parity/fullinteger fields、same-Z signed C+M+Q；本人旧完整审查，形成期pending不回写。',
    'hv':'旧ordinaryFK/source-biased singlecurrent history的经典fourthmoment去重；review绑定历史719而当前main733，历史bytes未取得差分。',
}

top_scopes={
    'boundary-fragments-and-the-original-colored-fk-variance-budget.md':('current_complete_raw_body',[[1,175],[176,343]],'全文两次、24式、全部未编号证明/限序/来源/角色/非结论。'),
    'bfv-freeze.json':('current_complete_raw_metadata',[[1,240],[241,479]],'全479 LF；46绑定/47fileset本人核回。'),
    'source-reading-and-contributions.md':('current_complete_raw_body',[[1,53]],'全文恢复初次74tokenclip后完整读，末次与request再次全文读；所有角色/阅读属于实际actor。'),
    'complete-independent-review-request.md':('current_complete_raw_body',[[1,23]],'十组完整请求全文两次，全部逐项审。'),
    'execution-record.md':('current_complete_raw_body',[[1,17]],'全文；作者自报执行不继承。'),
    'author-readback.md':('current_complete_raw_body',[[1,11]],'全文；不是独立票。'),
    'opening-contact.json':('current_complete_raw_metadata',[[1,19]],'全部字段，作者形成期pending保留。'),
    'source-manifest.json':('current_complete_raw_metadata',[[1,250],[251,500],[501,750],[751,1000],[1001,1250],[1251,1510]],'全部37records全部字段；1–250外层裁剪后完整恢复。'),
    'old-object-integrity.json':('current_declared_structured_metadata_scope',[],'全部非records头、8records除checks外全部字段、各第一个check；8旧freeze身份本人核；314childrows未全文读/未重跑/未继承。'),
    'bfv_metadata.py':('received_helper_bytes_only',[],'只核bytes，不语义读、不执行/import/source。'),
}
late_top_scopes={
    'complete-independent-review.md':('current_complete_raw_body',[[1,161]],'完整BCR旧source review，初combinedclip后单独全文恢复；BCR票归main_frontier，仅采用来源范围。'),
    'source-reading-and-scope.md':('current_complete_raw_body',[[1,88]],'完整来源/角色/实际范围；combinedclip后全cat恢复。'),
    'contact-and-execution.md':('current_complete_raw_body',[[1,61]],'完整执行/接触；原审者2error5clipping不算本人的次数，combinedclip后全cat恢复。'),
    'final-readback.md':('current_complete_raw_body',[[1,47]],'全部actual readback；原审者的深checks不继承。'),
    'opening-contact.json':('current_complete_raw_metadata',[[1,20]],'全部初始接触与scope字段。'),
    'failure-and-recovery.json':('current_complete_raw_metadata',[[1,86]],'全部历史/追加错误与恢复字段，旧未恢复flag保持原阶段。'),
    'formula-and-request-coverage.json':('current_complete_structured_metadata',[],'全headers、28formula全部字段、21wholebody全部字段、10request全部字段，非908 LF逐行raw claim。'),
    'source-object-coverage.json':('current_complete_structured_metadata',[],'全非集合头/尾、37来源所有字段、10top、6oldfreeze、10旧证据、lateFNC8及accept4+2external全部字段；sources[4:7]恢复1069tokenclip。'),
    'candidate-intake-and-source-identity.json':('current_declared_structured_metadata_scope',[],'全部字段除sources、candidate_all_bound_checked、retained_top_copies；含6旧freeze headers。未重跑162child或借其prep89。'),
    'late-fnc-review-reception.json':('current_declared_structured_metadata_scope',[],'全部字段除checks；8core、4matching对象与reading/roles/exception字段完整，134child未重跑。'),
    'late-fnc-author-acceptance-reception.json':('current_declared_structured_metadata_scope',[],'全部字段除checks，包括其中5961 metadata的nonrepeated projection/3headers/8old/2later；不是本人新全文5961或327checks。'),
    'prefreeze-validation.json':('current_declared_structured_metadata_scope',[],'全部字段除candidate_checks/source_original_copy_checks/retained_copy_checks/old_freeze_identity_checks/external_final_expected_identity_checks/resident_snapshot_before_this_validation；仅原审者自报。'),
    'review-freeze.json':('current_declared_structured_metadata_scope',[],'所有非bound头、88pathnames和首末record全部字段实际读；88直接身份/40fileset本人核，非978raw全文。'),
}
root_scopes={
    'preparation-reception.md':('current_complete_raw_body',[[1,17]],'root完成旧prep接收的全文；不继承其深层检查。'),
    'candidate-reception.md':('current_complete_raw_body',[[1,15]],'root作者对象接收全文；实际EOF15，不沿用先前估计17。'),
    'candidate-verification.json':('current_complete_raw_metadata',[[1,131]],'全部131LF；root ownchecks属root，非本人的数学验证。'),
    'root-preparation-verification.json':('current_declared_structured_metadata_scope',[],'全字段除direct_packets/canonical_original_checks/retained_original_pairs/BCR_original_source_pairs/exact_same_reader_nested_scope_equalities/selected_previous_freeze_member_bindings/historical_freeze_identity_checks/prior_scope_registries；另direct_packets[0] keys。非1216raw全文。'),
}
all_copies=receipt['author_records']+receipt['evidence_records']+late['copies']
assert len(all_copies)==104
assert len({row['retained_path'] for row in all_copies})==104
current_body_alias={}
for row in receipt['author_records']:
    if '/sources/' in row['retained_path']:
        current_body_alias.setdefault(row['sha256'],row['retained_path'])

records=[]
for item in all_copies:
    name=item['retained_path']
    path=HERE/name
    assert identity(path)=={field:item[field] for field in FIELDS}
    anchors=prior_anchors(item['sha256'])
    scope=''
    ranges=[]
    if name.startswith('received-author/sources/'):
        basename=Path(name).name
        ranges=current_source_ranges.get(basename,[])
        prefix=basename.split('-')[0]
        scope=source_uses[prefix]
        if basename.endswith('.json'):
            scope='精确旧来源freeze/manifest身份、形成状态及本人已声明metadata范围；不是数学定理或新票。数学采用只来自该来源已读main，不能由此manifest供应。'
        elif basename.endswith(('-roles.md','-scope.md','-contact.md','-readback.md','-acceptance.md')):
            scope='精确旧作者/审者角色、来源、接触、执行或接受状态；不是该来源的数学定理或新独立票，实际完整范围见个人prior anchor。'
        if ranges and sum(b-a+1 for a,b in ranges)==item['LF']:
            category='prior_own_complete_with_current_complete_raw_reread'
        elif ranges:
            category='prior_own_complete_with_current_targeted_reread'
        else:
            category='prior_own_exact_declared_scope_reused'
        assert anchors, basename
    elif name.startswith('received-author/'):
        category,ranges,scope=top_scopes[Path(name).name]
    elif name.startswith('root-intake/'):
        category,ranges,scope=root_scopes[Path(name).name]
    elif name.startswith('prior-preparation/'):
        category='own_prior_preparation_exact_scope_reused'
        scope='本人已冻候选前准备的原正文/metadata和真实实际范围复用；全包43绑定本次核回，新的37来源projection只计该projection，不冒称本次再逐行读全原JSON。'
    elif name.startswith('prior-fnc/'):
        category='own_prior_FNC_review_exact_scope_reused'
        scope='本人原完整FNC独审对象与冻结scope复用；本次只核freeze和4指定成员及所列source-registry projection，不重跑134/327或增加FNC票。'
    elif name.startswith('late-bcr-review/received-bcr/'):
        if name.endswith('.py'):
            category='received_helper_bytes_only'
            scope='完整旧BCR helper bytes核回/保留，不语义读或执行/import/source。'
        else:
            category='own_prior_BCR_preparation_exact_scope_reused'
            scope='BCR author原对象在本人旧prep实际全稿/相应metadata范围已经读；新alias本人无额外raw显示，已确认与旧scope相同hash。'
            assert anchors, name
    elif name.startswith('late-bcr-review/post-intake-fnc-review/'):
        category='own_prior_FNC_review_exact_scope_reused'
        scope='本人原FNC8核心对象完全相同，自写late receiver逐一核回；原全稿/全文/结构metadata范围复用，不由BCR审者日志继承。'
    elif name.startswith('late-bcr-review/post-intake-fnc-author-acceptance/'):
        category='own_prior_FNC_acceptance_exact_scope_reused'
        scope='本人本次BFV旧准备阶段已正式接收且按原范围读过的FNC接受对象；后到BCRalias不加raw阅读或票。'
        assert anchors, name
    elif name.startswith('late-bcr-review/'):
        if name.endswith('.py'):
            category='received_helper_bytes_only'
            scope='只核byte identity/保留inert代码；不语义读或执行/import/source。'
        else:
            category,ranges,scope=late_top_scopes[Path(name).name]
    else:
        raise AssertionError(name)
    records.append(dict(retained_path=name,original_path=item['original_path'],
                        **{field:item[field] for field in FIELDS},
                        category=category,actual_current_display_ranges=ranges,
                        actual_current_structured_scope_or_use=scope,
                        same_reader_prior_anchors=anchors,
                        original_alias_no_extra_raw_display_from_copy=True,
                        received_helper_execution_import_source=False,new_ancestor_votes=0))

external=[]
for item in late['checks']:
    if item['resident']:
        continue
    anchors=prior_anchors(item['sha256'])
    alias=current_body_alias.get(item['sha256'])
    if item['original_path'].endswith('.py'):
        category='received_helper_bytes_only'
        scope='晚到BCR88之一的external helper，仅byte核回，未语义读/执行/import/source。'
    elif alias:
        category='same_exact_body_as_current_BFV_source_alias'
        scope='与本review received-author精确同体；数学采用仅按该alias的本人真实完整/旧scope与当前重读，不由晚到审者记录继承。'
    elif anchors:
        category='own_prior_exact_declared_scope_reused'
        scope='本人旧prep/FNC冻结registry中精确同体；只复用其实际已有范围，本次external新rawdisplay为0。'
    else:
        category='late_other_reader_evidence_bytes_only'
        scope='其他reviewer旧prep证据，仅在正式交付的88绑定内核byte；未实际语义读其原正文/metadata，更不继承其阅读或票。'
    external.append(dict(original_path=item['original_path'],**{field:item[field] for field in FIELDS},
                         category=category,actual_current_display_ranges=[],
                         actual_current_structured_scope_or_use=scope,
                         matching_current_alias=alias,same_reader_prior_anchors=anchors,
                         received_helper_execution_import_source=False,new_ancestor_votes=0))
assert len(external)==49

source_data=dict(
    kind='BFV-v1 whole-object personal reading and source scope; locations are not unique-content counts',
    reviewer='/root/source_response_route',compiled_utc=NOW,
    candidate_main_identity=identity(MAIN),candidate_bound_count=46,candidate_fileset_including_freeze=47,
    retained_author_objects=47,retained_own_and_root_evidence=17,retained_late_BCR_objects=40,
    retained_location_records=104,late_external_location_records=49,
    records=records,late_external_records=external,
    author_source_records_count=37,
    author_source_identity_and_exact_same_reader_scope_map='candidate-reception.json#source_records',
    author_old_eight_freeze_identity_scope=receipt['old_freeze_identity_checks'],
    old314_author_child_checks_reexecuted_or_inherited=False,
    prior_registries=[dict(path=name,identity=identity(HERE/name),records=len(rows)) for name,rows in registries],
    current_registry_scope_recovery='所有37条source的path及每个personal match的registry/category/scope/ranges投影已实际读；0:12在前阶段，12:24/24:37在schema恢复后。不是5652 LF intake raw全文。',
    own_current_top_metadata_scope={
        'candidate-reception.json':'自写生成和完整header、47/17身份、37source/oldscope map以实际声明字段读；不宣称全部5652 raw逐行display。',
        'late-bcr-reception.json':'自写88/40byte verification/copy，所有非checks/copies字段全文投影；88checks与40copies实际执行，scope见本表。',
        'mathematical_serialization':'24/23/10均为本人已完成手工判断；程序仅parse tag/LF、确认coverage及写metadata。'
    },
    current_contact_roles={
        'sole_BFV_new_proof_author':'/root/selected_spin_route',
        'root':'协调、scope提问、唯一publisher；非BFV proof author，后续WPV贡献不追溯。',
        'reviewer':'MSB旧作者；SSG/CMS/FFB/TPG/MCE/PPD/MGC/FNC实际旧完整reviewer；本次BFV第一张完整非作者票。',
        'SSG_historical_author':'selected，旧冻结贡献账优先；root协调不回写成其证明作者。',
        'BCR':'作者形成及本人prep时pending；本review开始后正式晚到main_frontier161全审，一张BCR票属其，本人0新BCR票。',
        'FNC':'本人旧完整独审；接受已在BFV prep后到阶段实际接收；形成时pending不回写。',
        'RPF':'main_frontier旧一张review，selected接受；旧形成pending不回写。',
        'HV':'当前733main/430review本人已完整读；review固定历史719，原719 bytes未取得或diff，不加票。',
        'topic':'宽主题/BFV名称和freeze metadata已知；候选前prep未接触其正文/公式，非零主题盲审。',
    },
    limits_and_nonconclusions={
        'complete_field':'两replica physicalbase完整(q,Ω)，原markedρB与原P、jP区分。',
        'selectors':'仅BFV2原j/parity可测范围；fullK字段用于条件外部且不公开。',
        'passage':'finite/fixedsource+marks/completecritical/fixedhole/fullGaussian两priors/actualthresholds/allrealR。',
        'original_problem':'OPEN；无positiveactualR/J或fullpoolpredictionupper。',
    },
    forbidden_original_access={
        'WPV':False,'RG_two_originals':False,'RP_two_originals':False,
        'AGENTS2_Forum':False,
        'RG_indirect_summary_formula_contact':'此前已披露且保留；不写成零接触，不作数学采用。',
        'MGC_MCE':'本人旧review身份存在；BFV作者未读/未采用，不移植为BFV前提。',
    },
    execution_at_serialization={
        'own_UV_metadata_runs_before_this_writer':2,'this_writer_is_own_UV_metadata_only':True,
        'own_nonzero_command_exits':0,'own_semantic_schema_projection_misses':1,
        'schema_miss':'jq首轮误用path/matched_prior_records输出null与empty，未报成功；真实author_copied_path/own_prior_registry_matches恢复并完整读12:24/24:37。',
        'own_display_clipping_episodes':7,'all_adopted_fields_recovered':True,
        'candidate_main_clipping':0,'received_helper_execution_import_source':0,
        'mathematical_programs':0,'new_repository_or_primary_GET':0,'remote_writes':0,
    },
    verdict='PASS within stated scope',mandatory_corrections=[],blockers=[],
    unresolved_mathematical_objections=[],reviewer_candidate_authorship_or_proof_repair=False,
    new_BFV_complete_nonauthor_votes=1,new_ancestor_votes=0,old_frozen_objects_modified=False,
    original_problem='OPEN')
save('formula-and-request-coverage.json',formula_data)
save('final-source-object-coverage.json',source_data)
print(json.dumps(dict(compiled_utc=NOW,formulas=len(formula_rows),whole_body_groups=len(body_rows),
                      request_groups=len(requests),body_LF=len(lines),retained_objects=len(records),
                      late_external_records=len(external),metadata_only=True),ensure_ascii=False))
