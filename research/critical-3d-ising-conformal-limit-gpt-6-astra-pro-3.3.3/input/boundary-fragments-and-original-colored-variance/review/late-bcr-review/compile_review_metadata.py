"""Serialize the reviewer's manual judgments and exact source identities.

No probability/graph/moment calculation is performed. Formula tags and LF ranges
are parsed only to index the already manually read and checked manuscript.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64')
OWN = BASE / 'oct11-main-frontier-audit/bcr-review'
AUTHOR = BASE / 'oct11-selected-spin-route/next-native-conditional-source-response'
PREP = BASE / 'oct11-main-frontier-audit/bcr-review-preparation'
assert not (OWN / 'review-freeze.json').exists()
STAMP = datetime.now(timezone.utc).isoformat()

def identity(p):
    b = p.read_bytes()
    b.decode('utf-8')
    return {'bytes':len(b), 'LF':b.count(b'\n'), 'CR':b.count(b'\r'),
            'final_LF':b.endswith(b'\n'), 'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def write_new(name, value):
    with (OWN/name).open('x') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')

manual_formula_rows = [
 (1, '原 probability / ordered priors',
  'π=w_aw_bG_ab/V 归一；生成 sourced-plus-vacuum 与独立同原 target prior 保留。物理重复标签不删除，只有源集用对称差；finite connected J>0 保证正 V 与有权 source sectors。',
  'CFK/SP/原 problem 与本文 finite setup',
  '不使用 deleted prior；零 prior 不条件除法。'),
 (2, '真实普通完成与查询几何',
  '每个原 queried edge 碰 charged core，A⊆T⊆E 且T⊆K。proper prospective target-separating answer 排除而 ordinary completion 继续原 policy；初始 n2 零源不表示 live residual2 零源。',
  'SP2–5、IRM/IH/OC 原完成合同',
  '不是任意停止记录或改变 future 的几何。'),
 (3, '实际 answered-loss / whole-chi / minimum-hit',
  'd 为真实回答 loss decrement；ω 的0分母分支为0，hit辅助量先积分。原/shifted first-current magnitude factor 和共同 second-current answer factor 相消，故指定原 masks/cap/guard/late/targets parity measurable。固定corridor B=K0保留。',
  'LH3–10、IRM12–17、RPF2完整证明',
  '不扩展到所有integer-predictable或exterior-current selectors；未替换true second residual source。'),
 (4, '原未归一权重与共同gate',
  'Z=jWE/λ；fixed summable w 给Z≤BW/λ，ZL=Z1WE≤Lλ可测且≤Z。finite arbitrary graph λ只是正比较单位，实际用原λR。',
  'BCR2–3、原PPD/RPF单位',
  '一般非负integrable full-K权重仅扩展条件恒等式，不自动扩展padding lower bound；m=0不归一化。'),
 (5, 'full-K数据与双真空外部',
  '归纳重建下一query；内部答数已存，跨K答数均零。四marks、所有internal两integers、zero boundary重建真j/E/rates。supported full atom上sources均在K，factorial weights和Z0(H)^2给两独立exterior vacua。',
  'SP几何、RPF full-K reconstruction、本文逐步factorization',
  'full-K不降成geometry/parity；不在live prefix宣称vacuum。critical先supported atoms与complete localization。'),
 (6, '原双current物理核的cross coin',
  'raw components公平q；equal-q边独立p1=1-exp(-2J)。first-spin公平sign定义两原physicalspins；边界coin与后来exterior graph相互独立按原构造。',
  'CFK F1–11 / SSG actual kernel',
  '区别single-current 1-exp(-J)、conditional exterior p2=1-exp(-4J)、padding pD=tanh²J。'),
 (7, 'U、Y与root coefficient原单位',
  'M1M2除原V；同一actual kernel下两first/second magnetization square conditional means相同，r=EN[UqK]保留真实原N。',
  'SSG/CMS/CFK同池核',
  '原source bias未变成reference product experiment；r不是Y的edge monotonicity。'),
 (8, '旧root-flip删除恒等式',
  '固定exterior colors/coins，root±分别合并相应distinct组件，其square increments半和就是U的qK系数。root不存在的exterior项fairqK平均为0，得Vr=A_N-Aout≥0。',
  'SSG19、CMS4–6、RPF13，本文未编号重述',
  'old proof credit不计为BCR新贡献；不主张Y在current partial order单调。'),
 (9, '完整条件后几何函数与加权等号',
  'K已是一个raw union-connected block，核不看内部magnitudes；full-K条件下exterior law只依赖hole K。barY=vK+barr，Z full-field可测给EZr=EZbarr。',
  'BCR5/8、CFK vacuum physical marginal',
  '不先假设j与marks/counts独立；latentK不加入observer。'),
 (10, 'boundary attach probability',
  'D有n条cross edges，每边原p1独立；至少一条成功概率h=1-exp(-2Jn)。有限K只对应有限cross edges及有限个非零h。',
  'BCR6与fixed exterior joint law',
  'n=0给h=0；boundary p1不能换成exterior p2。'),
 (11, '共同root color的单项与pair系数',
  '给exterior(q,Ω)和rootq后不同D的cross coin sets不交；平均单一fair rootq给h/2及hh′1samecolor/2。不是两个独立fair root signs。',
  'BCR10、原joint color law',
  '不因不同D就乘无条件marginals；不假设exterior q在给定Ω后独立。'),
 (12, '同色distinct无序pair和记号',
  'B±按实际q分色，Q只含D<D′且同色，b和q^partial为exterior average。固定enumeration避免二次计数；q^partial非负mass不同于qK random sign。',
  'BCR10–11',
  '零weight、空exterior/不存在pair给0；diagonal cluster square在其他项。'),
 (13, 'exact三项root response',
  '完整increment a²+2aΣIDWD+2ΣpairsIDID′WDWD′；两个2分别抵消BCR11的1/2。得到Vbarr=a²+ab+qpartial；加旧exterior variance即VbarY。',
  'BCR8/11/12与正文square展开',
  '同一实际kernel；不是fresh terminal scalar，未重新独立抽exterior physicalspins。'),
 (14, 'joint boundary mass的4常数',
  'Q=(B+²+B-²-Σh²WD²)/2；h≤1与B+²+B-²≥Btotal²/2给Sout+Q≥Btotal²/4。ESout=VH，BCR13另两项非负，故EBtotal²≤4VbarY，b≤2sqrt(VbarY)。',
  'BCR13、CFK vacuum marginal、Cauchy',
  '无Y edge monotonicity、FNC cost sign或新conditional moment假设。'),
 (15, 'actual critical original Gaussian scale',
  'wR、λR、VR完全原样，R从所有实R≥1取；pD固定critical正数。每个fixedR先构造actual free state与full priors。',
  '原problem、GM/SSG/MPC原profile合同',
  'finite arbitrary graph不领取homogeneous critical constants；不改profile或临界态。'),
 (16, '四个原P moment inputs',
  'PPD19给WE²/λ²≤2/pD²；natural density L2≤sqrt3加μM8≤105V4及Jensen给EY²≤sqrt315；GM6按原genprior平均给WK²≤2λ²；MPC32条件X4≤ENU4及同density给EX4≤105sqrt3。',
  'GM6/PPD17/19、FCC10/PPD10、MPC32及本人完整review阅读',
  '原P、jP、reference μ⊗²区分；targetprior只积分1，不把selectedspins独立；未用MCE/MGC。'),
 (17, 'root-square Hölder interpolation',
  'x=WK²/V≤X，Ex≤2q且Ex4≤105sqrt3；x²=x^(2/3)x^(4/3)配3/2与3给Ex²≤(Ex)^(2/3)(Ex4)^(1/3)，平方根得到theta的1/6和1/3幂。',
  'BCR16、Hölder',
  '不平方selected variance lower bound，不要求新higher moment。'),
 (18, '同Z的三项非负分解',
  '乘full-K可测原Z积分BCR13，A/T/B均非负且和为R。a、b、q、V与原source scale一致。',
  'BCR9/13/17',
  'Z未归一化；不得只对其中部分term改gate。'),
 (19, '两次原P Cauchy的常数',
  'j≤B和E(WE/λ)²≤cp²给A≤cpB sqrt(Ex²)；barY conditional equality给E ZbarY=E ZY≤cpB sqrt(EY²)=cpB315^(1/4)。',
  'BCR5/16/17/18',
  '不能在不充分条件字段上抽出Z；不假设Z与Y独立。'),
 (20, 'linear remainder与all-real error',
  'BCR14使T≤2E Zsqrt(x)sqrt(barY)；在有限非负measure ZdP上Cauchy得2sqrt(AE ZbarY)，代入给2cpB315^(1/8)sqrt(theta)。q≤C/R得A O(BR^-1/3)、T和epsilon O(BR^-1/6)。',
  'BCR14/19、MPC31/36、GM5、SSG31',
  'fixedB,pD；无Binder collapse或positive m假设；ZL≤Z可同gate重用，不支付固定gate正signal。'),
 (21, '真实同色distinct boundary-pair quantity',
  'Xi保留actual Z、originalV和exterior joint平均，只取两个互异且均碰boundary的同色complete components。finiteK与summablew使所有mass sums合法。',
  'BCR10/12及定义',
  'single component或丢samecolor的total mass不是该正量的下界。'),
 (22, 'p1²比较与root证书方向',
  'boundary touch等价n≥1，p1≤h≤1；非负pair逐项比较得p1²Xi≤B≤Xi。A,T非负且已付epsilon给B≤R≤B+epsilon。',
  'BCR20/21',
  '这是root response比较，不是full J/optimal predictor上界。'),
 (23, '原同池Gaussian response和信息',
  'J使用actual j、ENU-product、λVW_E原分母；Yz两noise records使用原alpha/profile/λ。observer只有β与两records。RPF的J≥pD²R仅对真实parity selectors给J≥pD²p1²Xi。',
  'SSG/PPD/RPF既有observer和padding证明',
  'm=0不normalize，WE=0用0；不公开K/q/coins。alpha=0无正signal，不反转lower route，不给selectedU² upper。'),
 (24, '真实整数/marks/source weight',
  'D内m1/m2 sources=(a△b,0)、union connected遍及D、singleton zero允许；factorial currentweights保留。原j、E和两orderedmarks先按完整data求值；targetπ仍原。',
  'BCR1/5、finite current normalization',
  '不是auxfuture或arbitrary lower mass；不在提前marginalization中丢selection correlation。'),
 (25, 'finite原prior cancellation与V²',
  'Z_ab=G_ab Z0，所以genprior乘两currentlaws的G只消一次，余wawb/(VZ0²)。cross zero weight1，exterior和为Z0(H)²；B额外除V给V²。targetπ已在W(D)中。',
  'BCR24及未编号normalizer等式',
  '无deleted prior/无限partition quotient；criticalTheta为actualconditionedZ，不从m正推出weightedpair正，不假设capfinitebox连续。'),
 (26, 'FNC same-Z原auxiliary接口',
  'n1加1-exp(-J)独立coins，same original F deletion；C signed，M是nonnegativeweights加边gain；Hβ minus K等于G minus K，与ferromagneticvariance comparison给Q≥0。FNC coarseparity与fullinteger核分开。',
  'FNC4–9完整旧main及后到完整独审；RPF rootdeletion',
  '共享n1不等于auxgraph与物理核独立；不能给C正号。'),
 (27, 'exactidentity后的两边error符号',
  'FNC R=C+M+Q 与R-B∈[0,epsilon]给C+M-B=(R-B)-Q；下界-Q，上界epsilon成立。',
  'BCR18–20、FNC8–9',
  '没有把cost/gain分别正化；同gate须每项同用。'),
 (28, '明确collapse族下net constraint',
  'Q≤cpB sqrt(delta)，fixedB/fixedcorridor且delta→0时，结合epsilon→0夹出C+M-B→0。gate后同样因非负domination。',
  'BCR27、FNC9、原SPdelta合同',
  '不宣称collapse族存在，不支付正Xi/J/native surplus；finiteC4 sign calibration不是actual critical IRM反例。'),
]

lines = (AUTHOR/'boundary-cluster-pairs-in-the-actual-root-response.md').read_text().splitlines()
tag_lines = {}
for i,line in enumerate(lines,1):
    match = re.search(r'\\tag\{BCR(\d+)\}',line)
    if match:
        tag_lines[int(match.group(1))] = i
assert sorted(tag_lines) == list(range(1,29))
formula_records = []
for n,subject,check,source,boundary in manual_formula_rows:
    tag = tag_lines[n]
    start = max(i for i in range(1,tag+1) if lines[i-1].strip() == r'\[')
    end = next(i for i in range(tag,len(lines)+1) if lines[i-1].strip() == r'\]')
    formula_records.append({'formula':f'BCR{n}', 'display_LF':[start,end], 'tag_LF':tag,
                            'subject':subject, 'manual_independent_check':check,
                            'source_contract':source, 'retained_boundary':boundary,
                            'conclusion':'PASS within stated scope',
                            'mandatory_correction':False, 'mathematical_program':False})

manual_groups = [
 ('U01',1,8,'全稿目标与实际来源形成史','原根route、两项error和unpaid distinct samecolor pair明确；作者形成期RPF/FNC pending不改写，MGC未读与原题OPEN保留。'),
 ('U02',9,26,'完整原probability和ordinary/proper几何','原两个ordered priors、diagonal sources、positivecore查询、真second residualsource和proper prospective exclusion逐句核。'),
 ('U03',27,50,'实际j、parity可测性、λ与gate','所有d/omega/masks/capguardlate原定义、magnitude cancellation、Z integrability以及一般fullK权重与padding不同扩展范围核。'),
 ('U04',51,66,'完整K重建与双vacuum','每步query/count/source更新归纳；supported atom的factorial factorization；targets/counts在合法阶段才隐藏。'),
 ('U05',67,89,'实际kernel和旧rootflip证明','fair rawq、p1coins、fairfirstsign、U/Y/r原V，以及root±merge increment半和和nonnegativity均核。'),
 ('U06',90,105,'fixedhole jointkernel和geometry平均','conditionalexterior的p2描述与boundaryp1区分；singleinternalblock independence from counts only after fullconditioning；Z可抽出与latent非observer。'),
 ('U07',106,124,'finitecrossedges和commonrootcolor','h_D、不同D的conditionalcoin independence、samecolor/half factors完整核；不误设q givenΩ独立。'),
 ('U08',125,151,'exactnonnegative三项representation','B±/Q定义、无序distinct、真实increment、pair factor2抵消、qpartial与randomq记号、空/单分量/异色边界核。'),
 ('U09',152,166,'boundary-square inequality','未编号Q展开、Sout+Q≥B²/4、ESout=VH、b≤2sqrt(VbarY)的所有常数与所不用前提核。'),
 ('U10',167,186,'固定criticalGaussian与全部momentlaw','原profileallrealR≥1和4矩来源、naturalL2/reference独立与selectedlaw区别；GM6原prior、target总质量1核。'),
 ('U11',187,202,'q/theta与Hölder','全部未编号definitions、x≤X、3/2与3指数、theta幂和非selectedsquare范围核。'),
 ('U12',203,222,'同Z三项与原PCauchy','A/T/B非负，EZbarY=EZY须fullfield，cpB和315^1/4保留。'),
 ('U13',223,239,'linearerror、总rate和gate','在ZdP上而非归一化newlaw用Cauchy；2、315^1/8、theta^1/2与q^1/6 rate核；noBinder/no mpositive/noalpha及fixedgate范围核。'),
 ('U14',240,259,'actualXi与同色pair比较','two distinctactualboundaryclusters完整jointsum；h下界p1，两边比较和不能singlemass推出pairpositive核。'),
 ('U15',260,278,'Gaussianobserver与credited充分方向','J原分母/intensity/β/noise/no latentinput、zero conventions；未编号J≥pD²p1²Xi及lower不能倒推upper核。'),
 ('U16',279,296,'完整internalcounts与sourceweight','Dconnectedallvertices、singletonzero、factorialweight、bothmarks、真j/E先求值、boundaryzeros、targetprior未变核。'),
 ('U17',297,316,'normalizer与criticalTheta','未编号G消去、outsideZ0²、V和V²以及target含V；Thetaactualcritical、no infinitequotient/capcontinuity/mass-to-pairlower核。'),
 ('U18',317,342,'完整FNC组合','actualauxcoin与两field、signedC/nonnegativeM,Q、sameZidentity、-Q到epsilon、fixedBcollapse与同gate、finitecalibration边界核。'),
 ('U19',343,350,'criticalcompleteconnectivity和fixedhole','fixedsupportedatom、complete-root tightness、conditionalzeroeventpositive、nonpercolation/原coinsdeletedsubcomponents、finiteboundarycount/Tonelli核。'),
 ('U20',351,356,'fullsource/allreal/observer次序','fixedR先restoresource/component/prior，再scale；实际threshold在原law定义；GMupper/SSGlower/MPCrate和m归一化次数/noalpha positive核。'),
 ('U21',357,365,'贡献去重、source边界、全部非结论','BCR新conditionalboundary/disintegration/error与FCCfourcomponent/RPFflip/FNC成本旧成果区分；originalOPEN、无native positivity/no reversedcertificate、全角色/execution核。'),
]
group_records = [{'id':i, 'whole_body_LF':[a,b], 'subject':s,
                  'manual_check_including_unnumbered_proofs':c,
                  'entire_range_read':True, 'conclusion':'PASS within stated scope',
                  'mandatory_correction':False} for i,a,b,s,c in manual_groups]
covered = [i for row in group_records for i in range(row['whole_body_LF'][0],row['whole_body_LF'][1]+1)]
assert covered == list(range(1,366))

manual_requests = [
 (1,'Original probability and two prior/source sectors',['BCR1','BCR2','BCR3','BCR4'],['U02','U03'],
  '完整两原priors、物理重复、actual NS/proper/ordinaryfuture、wholeχ/minhit原masks及parity cancellation全部核，保留每个live second residualsource。'),
 (2,'Complete-K information and conditional factorization',['BCR5'],['U04','U06','U19'],
  '每queryinteger重建与真j/rate/WE，fullsupportedatom的两vacuum factorization，以及先保留marks/counts、后geometry平均均核。'),
 (3,'Actual physical kernel and old flip normalization',['BCR6','BCR7','BCR8','BCR9'],['U05','U06'],
  '原rawcolors/firstsigns/crossp1/conditionalp2/auxcoin分开；oldrootflip原V、deletekernel和conditionalgeometrymean完整核；latent不公开。'),
 (4,'Joint exterior colors and finite boundary coins',['BCR10','BCR11','BCR12','BCR13','BCR14'],['U07','U08','U09'],
  'h、singlecommonroot的两个half、同色distinctpair与increment2抵消、zero/componentcases以及4VbarY全部手核。'),
 (5,'Actual moment inputs and legitimate laws',['BCR15','BCR16','BCR17','BCR18','BCR19'],['U10','U11','U12'],
  'GM/PPD/MPC/FCC本人完整source/review合同和当前指定reread核；原P和jP及μ⊗²不混，holder/cauchy常数逐项正确。'),
 (6,'Paid remainder, constants and all-real scope',['BCR18','BCR19','BCR20','BCR21','BCR22'],['U12','U13','U14','U20'],
  'A/T/B非负、theta/epsilon、q≤C/R、fixedB,pD、noBinder/positive-mass要求、samegate与p1²Xi两边比较完整核。'),
 (7,'Exact source weight before marginalization',['BCR24','BCR25'],['U16','U17'],
  '两internalintegersectors、bothorderedpairs、actualj和E、factorialweights、Z_ab=G_abZ0、outsideZ0²、目标prior、V²和criticalTheta全部核。'),
 (8,'Same observer and no reverse conclusion',['BCR23'],['U15','U20','U21'],
  'β与真实pool records的原units不变；onlyspecifiedparityselectors适用Jlower，m/WE零约定、alpha边界、不由rootdecay推fullprediction或selectedU²上界核。'),
 (9,'FNC constraint with all hypotheses',['BCR26','BCR27','BCR28'],['U18'],
  '完整旧FNC336及late155review采用实际相同law；parity/fullinteger条件核、共享current、C/M/Qidentity、-Q号、samegate/fixedBcollapse、finiteC4范围完整核。'),
 (10,'Complete limits, sources, novelty and roles',[],['U01','U04','U06','U13','U17','U19','U20','U21'],
  '完整365两次读及source/package作用域核；criticalcompletecomponents不能仅cylinderTV，fixedholepositiveconditioning、两fullpriors、threshold定义、allreal与observer次序核。真实scope/roles、sourcepending历史与晚到FNCreview/acceptance另记；46绑定与所有对象身份核。'),
]
request_records = [{'group':n,'title':t,'formulas':f,'whole_body_groups':u,
                    'manual_independent_check':c,'conclusion':'PASS within stated scope',
                    'mandatory_correction':False} for n,t,f,u,c in manual_requests]

formula_doc = {
    'kind':'BCR-v1 complete independent nonauthor formula/request/whole-body coverage',
    'reviewer':'/root/main_frontier_audit', 'compiled_utc':STAMP,
    'candidate_identity':identity(AUTHOR/'boundary-cluster-pairs-in-the-actual-root-response.md'),
    'actual_complete_main_reads':{'first':[[1,125],[126,250],[251,365]],
                                 'second_before_report':[[1,125],[126,250],[251,365]]},
    'candidate_main_clipping':0, 'formula_count':28, 'formulas':formula_records,
    'whole_body_group_count':len(group_records), 'whole_body_LF_covered':365,
    'continuous_whole_body_and_unnumbered_groups':group_records,
    'request_group_count':10, 'request_groups':request_records,
    'mathematical_programs':0, 'received_helper_execution':0,
    'manual_judgments_not_program_generated_proof':True,
    'verdict':'PASS within stated scope','mandatory_corrections':[], 'blockers':[],
    'unresolved_mathematical_objections':[], 'candidate_repaired_or_modified':False,
    'reviewer_new_proof_contribution':False, 'new_BCR_complete_nonauthor_votes':1,
    'new_ancestor_votes':0, 'original_problem':'OPEN',
}
write_new('formula-and-request-coverage.json',formula_doc)

intake = json.loads((OWN/'candidate-intake-and-source-identity.json').read_text())
late_fnc = json.loads((OWN/'late-fnc-review-reception.json').read_text())
late_acceptance = json.loads((OWN/'late-fnc-author-acceptance-reception.json').read_text())
scope_by_top = {
    'boundary-cluster-pairs-in-the-actual-root-response.md':'Full365 LF twice; every BCR1–28 and every unnumbered proof, source/role/scope statement manually reviewed.',
    'source-reading-and-contributions.md':'Entire59 LF read; actual author/reader/root roles and all historical pending states examined.',
    'complete-independent-review-request.md':'Entire25 LF read twice; all ten complete request groups covered.',
    'execution-record.md':'Entire15 LF read; author counts and no-program/old-object boundaries are attributed to author, not my execution.',
    'author-readback.md':'Entire11 LF read; actual EOF checked; not treated as an independent vote.',
    'opening-contact.json':'All fields structurally read; pre-reading and offered-but-unread source history retained.',
    'source-manifest.json':'All nonrecord headers and all37 records, every field structurally read in1–13/14–26/27–37; exact source origins/identities checked.',
    'old-object-integrity.json':'All nonbinding headers and all six record headers actually read. All162 nested rows/schema/keys/mismatch fields mechanically compared to exact original freeze entries, not162 old bodies rehashed or all2050 raw LF displayed.',
    'bcr_metadata.py':'Entire288 LF read as text only. Never executed, imported, or sourced; metadata mechanics do not establish mathematics.',
    'bcr-freeze.json':'All nonbinding headers and all46 full binding rows structurally read; all46 actual identities/fileset checked. Freeze adds one identity, not a source proof.',
}
top = []
for r in intake['retained_top_copies']:
    name = Path(r['retained_copy']).name
    top.append({'original_path':r['original_path'], 'retained_path':str(OWN/r['retained_copy']),
                'identity':r['identity'], 'scope':scope_by_top[name],
                'other_actors_reading_or_checks_inherited':False})

contract_map = {
    'cfk':'Actual current→colors→augmented graph→two-spin kernel, natural source density and L2, fixed-pair complete-component critical passage and full summable-source prior restoration. Full prior theorem/main/review contract adopted; no new primary GET or whole deeper nonpercolation-ancestor review claimed.',
    'ssg':'Actual physical moment and Gaussian observer normalization, raw-block/root-flip and fixed original Gaussian lower variance comparison. SSG31 is lower; GM5 pays upper. No fresh scalar substitution or stronger field.',
    'cms':'Old root-flip coefficient/deletion normalization and full actual N kernel; full-current nonnegative selection and completed-record-only residual vacuum extensions are kept distinct.',
    'sp':'Actual nominal synchronous ordinary trace, true residual-source charges, genuine parity-padding variables, positive queried core geometry, deletion loss delta and complete-trace passage.',
    'gm':'Original homogeneous Gaussian Fz≤lambda and fixed-generating-source two-hit bound with original prior normalization; actual current targeted39–107 also includes IIC context which is not transplanted.',
    'mpc':'Natural physical domination, raw-score fourth moment and all-real original Gaussian ratio/rate; complete-connectivity passage and insufficient-certificate nonconclusions. Own actual earlier complete review is reused, not counted anew.',
    'ppd':'Genuine padding, original pool-mass budget, unit-noise finite-measure observer and original root-square prior average. Full complete review was actually received after LPO freeze and that chronology remains.',
    'fcc':'Original physical variance moment and full four-component polynomial used for deduplication; no transplant of a raw certificate upper bound to full pool response. Own complete review reused; current author acceptance adds0votes.',
    'lh':'Actual loss decrements, normalized hit-prefix rate, zero-source sectors and source-responsive loss/hit identities; no artificial auxiliary future as the observed original future.',
    'irm':'Original fixed xi sector/cap schedule/corridor, whole-chi/min-hit masks and actual original input retention, source-normalization cancellation, fixed B contract. Original problem stays OPEN.',
    'rpf':'Actual root-fusion coefficient, parity-measurable genuine padding, full-K/internal-integer/root-deletion law, J≥pD²R sufficient direction and fixed-hole passage. My own earlier complete review/acceptance source is distinct from author formation pending.',
    'fnc':'Actual first-current auxiliary FK and distinct parity/full-integer conditional kernels, signed C+M+Q=R, original Q budget, finite C4 calibration scope. Author336 main personally complete in prep; full155 review and author acceptance arrived during this review.',
}
sources = []
for r in intake['sources']:
    basename = Path(r['copied_path']).name
    prefix = basename.split('-')[0]
    anchors = r.get('same_person_preparation_evidence')
    if anchors:
        anchors = {k:v for k,v in anchors.items() if k in ('collection','record_name','path','identity')}
    locators = []
    seen = set()
    for loc in r.get('inherited_fixed_source_locators',[]):
        key = (loc.get('repository_ref'),loc.get('repository_path'),loc.get('recorded_in'))
        if key not in seen:
            seen.add(key)
            locators.append(loc)
    sources.append({
        'candidate_source_path':r['candidate_source_path'],
        'source_original_readonly_path':r['original_readonly_path'],
        'identity':r['identity'], 'mathematical_body':r['mathematical_body'],
        'current_actual_ranges':r['current_actual_complete_or_selected_ranges'],
        'same_person_prior_evidence':anchors,
        'actual_scope':r['scope'],
        'adopted_contract_or_role':contract_map.get(prefix,'Root instruction or original problem, personally fully read earlier; not a mathematical theorem or review vote.'),
        'fixed_locator_evidence':locators,
        'new_source_GET':0, 'new_ancestor_vote':0,
        'source_copy_differences':r['source_copy_differences'],
        'other_agents_reading_inherited':False,
    })

evidence_paths = [PREP/n for n in ('freeze.json','independent-source-preparation.md',
    'contact-and-execution.md','source-reading-coverage.json','source-intake.json',
    'external-source-bindings.json','final-readback.md')]
evidence_paths += [BASE/'oct11-main-frontier-audit/rpf-review'/n for n in
                   ('review-freeze.json','complete-independent-review.md','source-reading-and-scope.md')]
evidence = [{'path':str(p),'identity':identity(p),
             'scope':'My own immutable earlier complete preparation/review evidence. Exact identity and declared actual ranges reused; no new full raw display or child-binding reexecution implied.'}
            for p in evidence_paths]

late_core = []
late_scope = {
    'complete-independent-review.md':'Full155 LF read as late source; reviewer source_response owns one FNC vote, my new FNC votes0.',
    'source-reading-and-scope.md':'Full79 LF read; source_response actual source/role scope does not become my reading.',
    'contact-and-execution.md':'Full52 LF read; source_response historical failures remain that actor/stage.',
    'final-readback.md':'Full48 LF read; other actor actual reading/checks are not inherited.',
    'formula-and-request-coverage.json':'All headers, all19 formula rows, all22 whole-body/unnumbered rows and all10 request rows structurally read; not a new FNC review.',
    'final-source-object-coverage.json':'All nonrecord headers; records1–48 selected path/category/ranges/scope fields; records49–116 all except repeated six identity fields. Affected77–89 projection fully redisplayed after outer clipping; not all2892 rawLF.',
    'final-verification.json':'All fields except retained_copy_paths, author_source_original_copy_relationships_checked, own_core_file_identities_after_readback. All4 major and4 ancestor headers read; not my327 deeper checks.',
    'review-freeze.json':'All non-bound headers and all134 bound pathnames read;134 identities/fileset checked. Wrong-schema raw display clipped and not counted as full1315LF; needed headers restored.',
}
for r in late_fnc['retained_core']:
    late_core.append({**r,'scope':late_scope[Path(r['retained']).name]})
late_acc_scope = {
    'selected-author-acceptance.md':'Full13 LF; author accepted unchanged FNC scopedPASS, zero new votes/repair.',
    'author-reading-and-execution.md':'Full37 LF; actual author reading/checks remain theirs; source pending history and original OPEN retained.',
    'opening-contact.json':'Full18 LF; BFV pending/name/freeze hash mentioned as metadata only, original BFV object not opened/hashed/copied.',
    'acceptance-freeze.json':'Full178 LF/all18 bound records;18 identities and resident6files checked. Other old child checks not inherited.',
}
late_acc_core = [{**r,'scope':late_acc_scope[Path(r['retained']).name]}
                for r in late_acceptance['retained_core']]
late_acc_external = [
    {'path':str(BASE/'oct11-selected-spin-route/fnc-review-author-acceptance/identity-verification.json'),
     'identity':late_acceptance['identity_verification_original_identity'],
     'scope':late_acceptance['identity_verification_actual_scope']},
    {'path':str(BASE/'oct11-selected-spin-route/fnc-review-author-acceptance/verify_fnc_reception_metadata.py'),
     'identity':identity(BASE/'oct11-selected-spin-route/fnc-review-author-acceptance/verify_fnc_reception_metadata.py'),
     'scope':'Bytes only. Not semantically read, executed, imported or sourced.'},
]

object_doc = {
    'kind':'BCR-v1 complete object/source scope with immutable stage history',
    'reviewer':'/root/main_frontier_audit','compiled_utc':STAMP,
    'candidate_bound_count':46, 'candidate_fileset_with_freeze':47,
    'current_top_objects_count':len(top),'candidate_top_objects':top,
    'author_source_records_count':37,'author_source_records':sources,
    'same_person_prior_complete_mathematical_objects':22,
    'same_person_prior_complete_mathematical_LF':5500,
    'current_targeted_old_math_LF':646,
    'targeted_LF_count_scope':'646 distinct previously covered LF; later CFK209–293 reread adds85 repeated LF, not new coverage.',
    'later_CFK_verification_reread_LF':[209,293],
    'old_math_selected_display_LF_including_repeat':731,
    'current_complete_acceptance_body_LF_before_FNC':24,
    'current_complete_acceptance_freeze_LF_before_FNC':66,
    'source_original_copy_checks':37,
    'old_six_manifest_identity_checks':intake['old_integrity_nested_fields_structurally_compared_to_original_freezes'],
    'old162_rows_structural_check_not_new_body_execution':True,
    'own_prep89_bindings_reexecuted_current':False,
    'exact_own_prior_evidence':evidence,
    'late_FNC_independent_review':{
        'receipt':'late-fnc-review-reception.json', 'received_after_BCR_initial_intake':True,
        'bound_checked':134,'fileset_with_freeze':135,'retained_core':late_core,
        'source_response_vote_count':1,'my_new_FNC_votes':0,
        'deep327_other_reader_checks_inherited':False,
        'initial_pending_history_unchanged':True,
    },
    'later_FNC_author_acceptance':{
        'receipt':'late-fnc-author-acceptance-reception.json',
        'bound_checked':18,'resident_files_with_freeze':6,'retained_core':late_acc_core,
        'additional_bound_external_evidence':late_acc_external,
        'current_status':'Author accepted unchanged scoped PASS; no objections/repair/new votes.',
        'early_late_FNC_review_receipt_then_pending_acceptance_preserved':True,
    },
    'other_late_source_objects_byte_only': 'FNC review other bound files, two root receipt files in acceptance and undeclared received helper bodies were only identity-checked; no new semantic-reading claim. Exact own old aliases retain only their old declared scope.',
    'primary_source_scope':{
        'new_repository_GET':0,'new_primary_GET':0,
        'own_prior_DCP_SG_reading':'Reuse exact own frozen actual ranges, no new whole primary or strict-refinement adoption.',
        'CFK_deeper_predecessor':'Adopt fully read CFK fixed-source/critical complete-component theorem and proof contract at its actual stated scope; do not claim a fresh complete independent audit of every earlier primary/nonpercolation source.',
        'IIC':'GM current39–107 reread includes IIC context; only original finite/summable-source GM5/6 adopted, no IIC transplant.',
    },
    'current_contact_roles':{
        'sole_BCR_new_proof_author':'/root/selected_spin_route',
        'root':'Direction/scope coordination and sole publisher; generic pair bound already in BCR14, no new proof.',
        'this_reviewer':'Current complete nonauthor BCR reviewer; no proof repair/coauthorship. Earlier MSB/QAC/ACM/MPC/FCC/LPO/RPF complete reviewer identities preserved; old source-reader roles separate.',
        'SSG_CMS_PPD_reviews':'Actually read as prior sources; not my independent votes.',
        'FNC_review':'Late actual full source_response review, not my new FNC vote.',
        'FNC_acceptance':'Late actual author acceptance, zero votes.',
        'topic_known_not_blind':True,
        'MGC_MCE_RG':'Names/roles/scope statements seen in delivered ledgers only; no original bodies opened/hashed/copied/adopted.',
        'BFV':'Name/pending/freeze-locator/hash metadata seen only in explicitly delivered FNC acceptance; original BFV source freeze/body/formulas not opened/hashed/copied/adopted.',
    },
    'metadata_exceptions':{'own_nonzero_exits':2,'own_display_clippings':3,
                           'candidate_main_clipping':0,'unresolved_adopted_semantic_gaps':0,
                           'full_details':'failure-and-recovery.json'},
    'received_helpers_executed_imported_sourced':0,'mathematical_programs':0,
    'remote_writes':0,'old_frozen_or_candidate_bytes_modified':False,
    'new_BCR_complete_nonauthor_votes':1,'new_ancestor_votes':0,
    'verdict':'PASS within stated scope','mandatory_corrections':[],'blockers':[],
    'unresolved_mathematical_objections':[],'original_problem':'OPEN',
}
write_new('source-object-coverage.json',object_doc)
print(json.dumps({'compiled_utc':STAMP,'formula_count':28,'whole_body_groups':len(group_records),
                  'body_LF':365,'requests':10,'author_sources':37,
                  'formula_file':identity(OWN/'formula-and-request-coverage.json'),
                  'source_file':identity(OWN/'source-object-coverage.json')},ensure_ascii=False))
