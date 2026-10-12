"""Self-authored literal proof-coverage ledger and byte identity checks; no mathematical computation."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re

HERE=Path(__file__).resolve().parent
AUTHOR=HERE.parent.parent/'oct11-selected-spin-route/next-completed-unit-noise-response'
PREP=HERE.parent/'lpo-review-preparation'

def ident(p):
    b=p.read_bytes();b.decode('utf-8')
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'final_LF':b.endswith(b'\n'),
            'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def compare(row,p):
    actual=ident(p)
    aliases={'LF_bytes':'LF','CR_bytes':'CR'}
    for k,v in row.items():
        field=aliases.get(k,k)
        if field in actual:assert actual[field]==v,(str(p),k,v,actual[field])
    return actual

def new_json(name,data):
    with (HERE/name).open('x',encoding='utf-8') as f:f.write(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

receipt=json.loads((HERE/'received-objects.json').read_bytes())
old_coverage=json.loads((PREP/'source-reading-coverage.json').read_bytes())
old_by_hash={r['sha256']:r for r in old_coverage['records']+old_coverage['PPD_records']}
old_ranges={
    'ih-main.md':[[1,105]],'cd-main.md':[[1,95]],'irm-main.md':[[35,55],[92,190]],
    'lh-main.md':[[1,155],[190,209]],'ssg-main.md':[[18,143],[196,273],[390,421]],
    'mpc-main.md':[[282,321]],'cfk-main.md':[[167,293]]}
contracts={
 'ih-main.md':'Original fixed nominal rule, independent original target prior, prospective pre-separation proper T, initially shifted source with original nominal charges, positive supported source ratios, actual finite completed records.',
 'cd-main.md':'Exact crossing/termination/guard priority, strict chosen Lambda/rho witness, actual decrement, original-heavy answer then original ordinary future, no terminal compensator shortcut; fresh-spin theorems used only for scope separation.',
 'irm-main.md':'The unchanged bounded separated image sector, actual original input masks, fixed high-correlation threshold and prospective original source maximum, index-zero exclusion from positive late horizon, conditional positive-total-mass family and its unpaid actual physical response.',
 'irm-review.md':'Own full95-LF preparation reading retained. Current bounded rg navigation located its explicit repeated-mark and same-sector qualifications; no new whole reading or old review vote is claimed.',
 'lh-main.md':'Actual chi and decreasing loss, signed minor, true auxiliary source, zero-safe bounded thinning and normalized appendage; one-answer M0=0/M1=m/tau1=1; ordinary future preserved; complete-root critical passage.',
 'lh-review.md':'Own full83-LF preparation reading retained, including all old denominators, no new unrestricted minimization, ordered target and actual future boundaries.',
 'ssg-main.md':'Actual integer-source factorization and original C_G; fixed-pair kappa/G density, full-record selection, certified monochromatic root response, independent replica-flip symmetry, full Gaussian sufficient statistic/Q, fixed-source critical/source/noise order.',
 'ssg-review.md':'Own prior complete261-LF independent review uptake and preparation targeted reading retained. The prior reviewer vote is not substituted for the personally read SSG kernels and posterior proof.',
 'ssg-ledger.md':'Own exact36-LF full preparation reading retained; selected author/root coordinator roles and unavailable SCL boundary.',
 'cfk-main.md':'Previously own complete350-LF main; now complete-source construction §§5-9 reread: fixed integer local law, FK tail transfer, complete finite root records with zero boundary, actual coloring/augmentation and density passage.',
 'cfk-review.md':'Own prior complete211-LF reading retained, not226. Current headings-only navigation; no current complete primary or typed-FK ancestor review.',
 'nfk-main.md':'Own full246-LF preparation identity retained; natural fixed-source and hidden-mark physical law, conditional current/physical law distinctions.',
 'nfk-review.md':'Own full108-LF preparation identity retained; no new vote or whole-body reread this phase.',
 'oc-main.md':'Own full245-LF preparation reading retained; actual original-heavy completion, actual decrements versus predictable compensation, ordinary future and fresh terminal law distinction.',
 'mpc-main.md':'Own whole390 as its nonauthor reviewer retained; current Section7 passage gives weak integer SG and floor-R all-real lambda divergence. Mixed-source positivity for LPO2 is reused from the previously fully reviewed main, not a PPD lower premise.',
 'mpc-review.md':'My immutable full298-LF MPC nonauthor review reused, no additional vote and no LPO authorship.',
 'ppd-main.md':'Full296-LF predecessor candidate personally read before LPO receipt. Only explicit unit-noise/gate definitions and research boundaries are used; no independent PPD review is presumed by this record.',
 'ppd-ledger.md':'Full46-LF predecessor candidate ledger personally read before LPO receipt; author history and pending-review status at formation preserved.',
 'cgp-main.md':'My independent fixed10ca full218-LF GET/read in frozen preparation; geometry Holder bounds and signed finite plus-pin mixture deduplicated, not adopted as an actual pool-response theorem.',
 'review-completed-geometry-and-pinned-response-interface.md':'My independent fixed10ca full143-LF GET/read in frozen preparation; complete review and published-versus-historical-body identity distinction retained.',
 'review-capped-original-completion-and-terminal-variance.md':'My full87-LF preparation review reading retained; proper T-measurability qualification and original P future selection are kept.'}
source_records=[]
for row in receipt['objects']:
    path=HERE/row['retained_copy'];compare(row,path)
    assert path.read_bytes()==Path(row['author_absolute_path']).read_bytes()
    old=row['object_kind']=='old_exact_source_copy';name=path.name
    ranges=old_ranges.get(name,[]) if old else [[1,row['LF']]]
    distinct={i for a,b in ranges for i in range(a,b+1)}
    assert all(1<=a<=b<=row['LF'] for a,b in ranges)
    previous=old_by_hash.get(row['sha256']) if old else None
    source_records.append({**row,'current_actual_full_raw_body_read':not old,'current_actual_body_ranges':ranges,
        'current_distinct_body_LF':len(distinct),'prior_personal_complete_source':old,
        'exact_own_preparation_scope_record':previous,
        'LPO_adoption_or_object_scope':contracts[name] if old else ('Entire144-LF received helper read as text for metadata scope; never execute/import; its source paths are not authority to open unassigned new drafts.' if path.suffix=='.py' else 'Entire new candidate main/metadata body read as listed; factual identities and authorship/scope statements checked at their proper evidentiary level.'),
        'current_formula_verdict_from_hash_or_old_review':False,'object_covered_for_current_review':True})
new_json('source-object-coverage.json',{'reviewer':'/root/main_frontier_audit','compiled_utc':datetime.now(timezone.utc).isoformat(),
  'candidate_bound_objects':30,'received_freeze_extra_object':{'path':'received-lpo/lpo-freeze.json',**ident(HERE/'received-lpo/lpo-freeze.json'),'current_actual_full_raw_body_read':True,'actual_body_range':[1,319]},
  'old_exact_source_objects':21,'current_old_source_targeted_bodies':len(old_ranges),'current_old_source_targeted_distinct_LF':sum(r['current_distinct_body_LF'] for r in source_records if r['object_kind']=='old_exact_source_copy'),
  'records':source_records,'navigation_only':['IRM-main bounded keyword inventory before exact body ranges','IRM-review explicit-scope rg contexts; prior full95-LF reading retained','CFK main/review headings for passage location','main formula-tag/section anchors and author file inventory'],
  'PPD_status_at_initial_intake':'Predecessor candidate main already fully read during preparation; complete independent PPD review not yet received at LPO intake. Later formal delivery, if any, recorded separately without changing this time-stamped fact.',
  'source_reviews_as_votes_for_LPO':False,'received_helper_execution':False,'mathematical_program_execution':False,
  'new_primary_or_repository_GETs':0,'mismatches':0})

proofs=[
('Original state/source/normalization','Actual critical free G, nonnegative summable full Gaussian, original V and lambda; both ordered physical pairs retain independent pi and repetitions. Fixed-R sums finite, V/lambda positive.','§3'),
('Actual mixed coefficient','MPC mixed-source positivity on C_G; |T|<=W^2 W_E^2 gives fixed-R Phi ceiling. j and both prior factors remain; PPD contributes definition rather than an unproved lower theorem.','§3'),
('Deleted-source normalizers','Original supported nonbridge prefix retains both source sets. p_r and q_r are genuine parity factorization with their separate N,N-prime normalizers.','§4'),
('Heavy parity and TV','Cross multiplication gives opposite signed parity differences; heavy even for positive minor and odd for negative minor. Shared second kernel does not make its residual source vacuum.','§4'),
('Original conditional future','Keep actual past counts, common second parity and real parity-conditioned count magnitudes; residual sources update in both colors, reconstruct full original G and continue original nominal rule through tau.','§4'),
('Completed min-hit response expansion','Multiply actual answer probabilities by actual lost density before integrating terminal Phi; original heavy branch and normalized LH hit probability yield the displayed coefficient. Zero/bridge conventions, target independence boundary, future restrictions and telescope ensure finite nonnegative full sum.','§4'),
('Fixed-policy witness and edge correlation','Existing first ambient vertex/incident edge choose legal witness without changing orders. A fixed bypass path and finite energy give 0<g,c<1; finite edge restoration yields c=(g+t)/(1+tg).','§5'),
('First parity values, xi, chi','With original S=X=E and S2 empty, deleted normalizers are g,1,1,g; minor negative, q1/p1=gc. Initial xi=1/c^2 and LH chi=1-c^2 retain repeated physical slots.','§5'),
('True one-answer physical law','Strict Lambda/rho permit first answer; (1,0) clears original nominal sources at tau=T=1 while proper residual E remains feasible. Original residual vacua integrate C_G with revealed 1_e retained.','§5'),
('All actual auxiliary mass is hit','Auxiliary vacuum source has H_aux=1, S contained in two root union, exterior weight1 and negative sign on nonconnection; M0=0 and switching gives m=M1=1-g^2, tau1=1.','§6'),
('Actual positive completed density','q1/p1=gc<1 gives actual loss c^-2(1-gc); multiply chi=1-c^2, yielding exact j0>0 and j0<=xi. No mismatch answer or magnitude restriction is resampled.','§6'),
('Exact integer count probability','Finite current sums Z_G^E=cosh(J) Z_D^0(g+t), Z_G^0=cosh(J) Z_D^0(1+tg); actual count weights J Z_D^0 and Z_D^0 give p_beta. Fixed deletion/cylinder passage, not infinite partition ratios.','§6'),
('Bounded submeasure of original completion','Original initial tuple mask, first-query predictable restriction and after-answer (1,0) indicator produce j0 times one full-record atom. No probability normalization enters density j_R.','§6'),
('Both original priors and full-real mass','Multiply both ordered pi atoms, including c^2, retaining w_a^2 w_b^2; m V^2 tends j0 p_beta c^2. V diverges via its Gaussian diagonal sum, so total mass vanishes; tuple-conditional mass is different.','§6'),
('Normalized physical domination','The same fixed-source natural joint has kappa_ab/c<=1/c. Restrict the genuine count event, divide by its positive actual p_beta, and get C_beta=1/(c p_beta), uniform in R. Source-prior constants cancel only when conditioning on this fixed atom.','§7'),
('Root response bounds under actual law','SSG root-color difference gives r>=W_E^2/V on the revealed monochromatic block; Cauchy with E_eta U^2=1 and true C_beta gives r^2<=E_nu U^2<=C_beta. This is not bulk-variance decay.','§7'),
('Exact per-mass unit-noise response','M_E,i=W_E root_i gives J/m=(W_E/lambda)r. All lower/upper factors match; original all-real lambda diverges, W_E tends2. Every fixed L gate becomes identically true on this atom.','§7'),
('Original profile and scalar normalization','Preserve s_z=alpha_R w_z/lambda, bounded nonnegative alpha_R and independent standard noises. Pool-normalized coefficients have squared norm1 and signal sqrt(theta_R); no added dose or changed source.','§8'),
('Entire pool sufficient statistic and posterior','Separate replica-flip symmetry gives independent fair roots and E[U|roots]=r times their product. Each two-point Gaussian vector has only its L_i projection informative; orthogonal noise is independent. Bayes posterior yields exact full-pool conditional mean and Q product energy, with zero-strength convention.','§8'),
('Optimal energy, true mass and limit','Q(theta)<=min(theta,1), r^2<=C_beta and bounded alpha give optimal energy<=C_beta(alpha W_E/lambda)^2 ->0. Multiply by actual m_R for unnormalized energy; information removal cannot increase projection. No extension to alpha growing like lambda.','§8')]
body_path=HERE/'received-lpo/actual-one-answer-lh-hit-and-vanishing-pool-observation.md'
lines=body_path.read_text().splitlines()
anchors={int(re.search(r'\\tag\{LPO(\d+)\}',line).group(1)):i for i,line in enumerate(lines,1) if re.search(r'\\tag\{LPO(\d+)\}',line)}
assert list(anchors)==list(range(1,21)) and len(lines)==230
formula_records=[]
for i,(title,reason,section) in enumerate(proofs,1):
    formula_records.append({'formula':'LPO'+str(i),'actual_tag_LF':anchors[i],'actual_entire_main_read':[1,230],'review_report_section':section,'issue_examined':title,'independent_check':reason,'result':'PASS within stated scope','mandatory_corrections':[],'blockers':[],'verification_method':'Personal analytic reading/reconstruction; no mathematical program; tag count is metadata only.'})
requests=[
('Original experiment and observation',[1,2],'Critical free original state, both pi factors, current source/kernel and mixed positivity; no PPD positive premise.'),
('Exact future branches',[3,4,5,6],'Heavy sign, joint count conditioning, actual S2, target-dependence boundary, min-hit normalization, bridges, terminal restriction and finite sum.'),
('Witness under fixed policy',[7,8],'Fixed first vertex/edge, connected deleted graph, finite-energy strict bounds and initially shifted-vacuum nominal policy.'),
('Proper and ordinary stopping',[8,9],'Exact cap/guard priority, no separating answer, original tau=1 versus feasible nonvacuum proper residual at T=1, full C_G.'),
('Actual auxiliary hit and loss',[10,11],'Actual LH auxiliary F/sign/thinning, hit probability1, original-heavy decrement and bounded positive density.'),
('Exact count and source mass',[12,13,14],'Finite current weight derivation, count-cylinder critical limit, real bounded submeasure, both ordered source atoms and vanishing total mass.'),
('Conditional physical density',[15,16,17],'Fixed-source density, true conditional record probability, no hidden 1/m, same-kernel root response, Cauchy normalization and all bounds.'),
('Whole-pool Gaussian prediction',[18,19,20],'Exactly two endpoint pool, independent fair roots, all four Gaussian coordinates, complete sufficiency and optimal posterior/energy, mass and bounded-alpha scope.'),
('Actual scope versus IRM',[6,14,17,20],'Fixed L gate, exact IRM repeated-slot/image sector distinction, high-correlation/source guards/late index, m->0, no positive-total-mass or native/field contradiction.'),
('Limits provenance integrity',list(range(1,21)),'Fixed source then free boxes/complete roots/deletions, full source restoration then all-real R; zero denominators, exact old role/read scope, metadata versus proof, current source and predecessor checks.')]
request_records=[{'request_group':i,'title':title,'formula_numbers':nums,'complete_scope_checked':detail,'request_body_full_read':[1,16],'result':'PASS within stated scope','mandatory_corrections':[],'blockers':[]} for i,(title,nums,detail) in enumerate(requests,1)]
unnumbered=[
{'main_range':[1,15],'scope':'Title/introduction, actual pointwise theorem and vanishing two-prior total mass, inherited bookkeeping versus new atomic calculation, sole-author/zero-prior-vote claims read with role evidence.'},
{'main_range':[16,33],'scope':'Definitions outside formulas: independent priors, actual C_G, current/record extension, fixed-R Phi ceiling and no fresh-spin substitution.'},
{'main_range':[34,70],'scope':'Branch conditional future, target independence limitation, actual count kernels, min-hit versus whole chi, zero/bridge/terminal score cases, nonnegative summation and LH/CGP comparison limits.'},
{'main_range':[71,115],'scope':'Policy-compatible witness, deletion positivity and finite energy, distinct endpoints versus repeated slots, strict cap/guard and feasible proper stop, real residual future, unchanged auxiliary restriction.'},
{'main_range':[116,140],'scope':'Direct finite count-weight proof and positive fixed-deletion limit; full-record restriction; fixed tuple mass versus total original prior mass; all-real V divergence.'},
{'main_range':[141,172],'scope':'R-independent normalized physical law, conditioning with true p_beta, source-prior cancellation only on atom, root signs and WE, gate statement for every fixed positive L.'},
{'main_range':[173,211],'scope':'Original noise profile and full-output sufficiency, orthogonal coordinates, separate replica flips, posterior/Q argument, zero alpha, all side information, normalization and growing-intensity exclusion.'},
{'main_range':[212,230],'scope':'All IRM exclusions, no retained-family/native/bulk-variance conclusion, still unpaid actual branch response; complete-component versus cylinder passage; fixed full source and limit order; all author/source/execution boundaries.'}]
for row in unnumbered:row.update({'result':'Covered; consistent with stated pointwise scope','mandatory_corrections':[],'blockers':[]})
new_json('formula-and-request-coverage.json',{'reviewer':'/root/main_frontier_audit','compiled_utc':datetime.now(timezone.utc).isoformat(),'candidate_main':ident(body_path),
 'actual_full_main_read':[1,230],'all_formula_count':20,'all_request_group_count':10,'all_unnumbered_ranges_cover_entire_main':True,
 'formulas':formula_records,'requests':request_records,'unnumbered_arguments':unnumbered,
 'verdict':'PASS within the stated pointwise scope','mandatory_corrections':0,'blockers':0,'candidate_repairs':0,'original_problem':'OPEN','new_PPD_vote':False})

pred=json.loads((HERE/'received-lpo/predecessor-integrity.json').read_bytes())
checks=[]
for row in pred:
    original=Path(row['freeze']['path'])
    assert original.name in ['ppd-freeze.json','mpc-freeze.json','fcc-freeze.json']
    compare(row['freeze'],original)
    frozen=json.loads(original.read_bytes())
    key='bound_files' if original.name=='fcc-freeze.json' else 'bound_objects'
    for bound in frozen[key]:
        source=Path(bound['path'])
        if not source.is_absolute():source=original.parent/source
        assert not any(word in str(source) for word in ['AGENTS2','/MCE/','/mass-gate/','next-irm-j'])
        compare(bound,source)
    assert len(frozen[key])==row['bound_count']
    target=HERE/'predecessor-freezes'/original.name;target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('xb') as out:out.write(original.read_bytes())
    checks.append({'original_path':str(original),'retained_copy':str(target.relative_to(HERE)),**ident(original),'bound_checked':len(frozen[key]),'mismatches':0,'semantic_body_reading_inferred':False})
new_json('independent-predecessor-check.json',{'reviewer':'/root/main_frontier_audit','checked_utc':datetime.now(timezone.utc).isoformat(),'checks':checks,'total_bound_checks':sum(r['bound_checked'] for r in checks),'mismatches':0,'received_code_executed':False,'proof_scope':'Independent byte check of explicit predecessor freezes only; no new semantic full reading or new vote is generated.'})
for name in ['source-object-coverage.json','formula-and-request-coverage.json','independent-predecessor-check.json']:
    print(json.dumps({'file':name,**ident(HERE/name)},ensure_ascii=False))
