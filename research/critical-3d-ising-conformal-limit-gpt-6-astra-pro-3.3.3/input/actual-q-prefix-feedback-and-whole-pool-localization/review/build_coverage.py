"""Reviewer-authored metadata and manually reasoned coverage; no mathematics is computed."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-review')
COPY = HERE / 'candidate'
PREP = HERE.parent / 'qpf-review-preparation'
MAIN = 'actual-q-prefix-feedback-and-whole-pool-localization.md'

def ident(path):
    b = path.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def save(name, obj):
    with (HERE / name).open('x', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')

now = datetime.now(timezone.utc).isoformat()
intake = json.loads((HERE / 'candidate-intake.json').read_text())
table = json.loads((COPY / 'source-identities.json').read_text())
old_scope = json.loads((PREP / 'source-scope.json').read_text())
main_lines = (COPY / MAIN).read_text().splitlines()
assert len(main_lines) == 371

# The explanations below are the reviewer's analytic checks, entered manually.
# Python only extracts the manuscript's label and line locations.
formula_checks = [
 ('Whole-response tail statement', [1, 14, 22, 30, 33], [103, 115],
  'The statement is proved by QPF21-22, including both covariance feedback and terminal H. It retains exact finite L_E, cap B and the original two-prior expectation. The critical constant is a separate PPD/GM/SP input, not an assumption on an arbitrary box. No positive-response hypothesis is used.'),
 ('Original variance and ordered prior', [2, 4], [42, 52],
  'For nonzero nonnegative w on the stipulated finite connected graph, V is positive and sum_{a,b} w_a w_b G_ab/V is one. Repeated physical marks stay in the ordered sum; symmetric difference applies only to current source sets. The independent target prior is identical and retained.'),
 ('Actual completed density and mass units', [3, 5, 33], [42, 60],
  'The actual answered decrement, guard, allowed crossing and auxiliary minimum factor are the old RPF/BFV construction. Only its pre-color measurability and 0<=j<=B are used. Z=j W_E/lambda is not a normalized probability, and m=E_P j remains separate. Integer-sensitive j is permitted without parity-measurability claims.'),
 ('Two residual currents and restored kernel', [4], [44, 52],
  'Both exposed integer arrays determine the true residual source sectors. The second source is partial z_F^2 and is not silently emptied at a prefix. At ordinary completion both residual sources are empty, but the appended K_G restores exposed support and original couplings. A later selected Bayes ratio retains j.'),
 ('Initial field and fair q coordinates', [5, 31], [54, 60],
  'Raw components are enumerated by their first vertex in a fixed vertex order, hence the order is determined by N. All original augmentation coins are drawn before q and used only on equal colors. Conditioning on the full initial field leaves independent fair q bits; conditioning on Omega would not. Dummy bits have zero effect.'),
 ('Cluster masses and zero conventions', [6], [62, 72],
  'The full-source masses and pool intersections give Y>=0, |a|<=Y<=W^2/V and |b|<=1. Positive source weights are not changed by the q scan. WE=0 sets b and every pool response to zero; the generating mark supports WE>0 almost surely in the stated original experiment.'),
 ('First-sign identity', [7, 9], [62, 76],
  'The diagonal terms multiply to a*b. Pair orthogonality of independent first signs leaves only matching unordered pairs, with coefficient (q_D+q_Dprime)^2=4 for equal colors and zero otherwise. The denominator is V*WE^2 and all physical collisions remain. H is nonnegative; this identity is the old FCC direct source.'),
 ('Pointwise signed ceiling', [8, 15], [64, 76],
  'The pool product is bounded by WE^2, while first-sign Cauchy gives Eeps|M1 M2|<=VY. Therefore |g|<=Y even on negative samples. QPF7 together with |a*b|<=Y gives H<=2Y. No negative contribution has been discarded.'),
 ('Same original whole-pool coefficient', [9, 16, 32], [64, 86],
  'Multiplying g by Z cancels one factor WE, leaving the exact original denominator lambda*V*WE. E_N holds all original pre-color arguments, record and pool fixed, and integrates the stipulated physical kernel. First-sign, q, coin and original P integration yield this averaged equality; it is not a full-current density change.'),
 ('Monotonicity and conditional association', [10, 12], [74, 82],
  'For fixed coins, q_i times signed connectivity is increasing in every raw color and odd under global reversal. The endpoint flip cases run from {-1,0} to {0,1}; nonnegative mass coefficients preserve monotonicity. Finite product association and bounded finite-coordinate limits give association at every remaining-bit prefix. Initial means are zero.'),
 ('Conditional potentials', [11, 14, 15], [78, 86],
  'A_i and B_i are signed conditional means, distinct from the selection cap B. Conditional association gives C_i>=0 and adding the nonnegative terminal conditional expectation gives R_i>=0. All quantities are on the same initial field and q-prefix law.'),
 ('Half differences and predictable feedback', [12, 13], [78, 86],
  'The next bit is fair, so the two conditional values are A_i plus/minus DeltaA and B_i plus/minus DeltaB. Both half differences are nonnegative and their product is measurable at the current prefix. This analytic gamma is not the IRM mask or a realized signed martingale increment.'),
 ('Conditional drift equations', [13], [80, 84],
  'Averaging the two next-bit products gives A_i B_i+DeltaA DeltaB with no missing factor. The tower property applied to the conditional product and to H yields both drift equations.'),
 ('Inclusive tail and terminal term', [14], [80, 86],
  'At fixed summable source the signed variables are bounded. Martingale convergence makes C_i tend to zero in L1 and R_i tend to H. Finite telescoping and monotone convergence of nonnegative gamma yield the all-k>=i tail, with its present coefficient and the genuine H term.'),
 ('Complete conditional ceiling', [15], [82, 86],
  'R_i=E[g|F_i]-A_i B_i, |E[g|F_i]|<=Y_i, |A_i|<=Y_i and |B_i|<=1 give R_i<=2Y_i. At index zero oddness kills both means, giving the sharper R_0<=Y_0. This simultaneously controls feedback and terminal future.'),
 ('Exact positive decomposition in expectation', [16], [82, 86],
  'Initial measurability and nonnegativity of Z permit the inclusive identity to be integrated with the original completed weight. J=E Z(sum gamma+H)>=0 and J<=E ZY follow. The positive sample sum is not asserted equal to g pointwise.'),
 ('Complete colored-output density and base moments', [17], [88, 99],
  'CFK supplies one marked connection density, whose generating-prior sum is rho. The independent target prior integrates to one only in this unselected marginal. BFV complete-field conditional Jensen for the average of two squared magnetizations, base replica independence and even-moment pairing give k!, not a full-current Radon-Nikodym identity.'),
 ('Actual source-biased exponential moment', [18], [92, 101],
  'Under the actual output, moments are E_base rho^(k+1). Positive-series summation of the old (k+1)! bound gives (1-theta)^(-2), and the second moment is at most 6. Ordinary independent FK moment constants are not imported.'),
 ('Maximum including random initial value', [19], [99, 101],
  'Conditional Jensen gives exp(Y_i/2)<=E[exp(Y/2)|F_i]. The nonnegative martingale maximal inequality, first at finite horizon and then increasing the horizon, uses its total mean at most 4. This includes random Y_0; the terminal tail follows from the same exponential budget.'),
 ('First analytic cutoff', [20], [103, 115],
  'The strict crossing Y_i>T retains the preceding coefficient causing the next excessive prefix. Crossing at zero removes the full response. Every retained coefficient is at most 2T, and on no crossing Y<=T so h_T<=2T. The terminal event need not be a finite-prefix observable.'),
 ('Whole loss by deterministic-stage disintegration', [21], [105, 113],
  'On each tau=i event, Z and the event are F_i measurable. The inclusive identity gives the conditional loss R_i; summing disjoint stages uses Tonelli. The bound R_i<=2Y_i and a second tower step produce 2E[ZY;tau<infinity], accounting for both positive components.'),
 ('Exact tail polynomial and norm cost', [22, 1], [109, 115],
  'The low-terminal-value part contributes 4T^2 exp(-T/2). Tail integration of Y^2 contributes (4T^2+16T+32) exp(-T/2). Cauchy with EZ^2<=B^2 L_E^2 gives the displayed square root and exp(-T/4), coefficient 2. The alternative sqrt(6) B L_E and selected bad mass remain unnormalized.'),
 ('Stopped inclusive budget', [23], [117, 125],
  'After a first crossing the remaining stopped future is zero. Before it, deleting future cutoff restrictions only increases the nonnegative original tail, whose conditional mean is R_i<=2T=c. This is an inequality, not a claimed equality of stopped and unstopped potentials.'),
 ('Weighted moments with finite terminal closure', [24], [119, 129],
  'Close the finite sequence by eta_l=E[h_T|F_l]. Its inclusive future budget is c. Nondecreasing multiset expansion and last-index conditioning keep repetitions and measurable Z, and preserve the true first mean; n=1 is equality. eta_l converges but is not monotone. Fatou for powers and exact E Z eta_l plus feedback MCT prove the limiting bound.'),
 ('Finite and infinity response marks', [25], [125, 129],
  'If J_T=0 then ZX_T=0 almost surely and no probability is formed. If positive, finite weights Za_i/J_T plus the terminal weight Zh_T/J_T total one and yield sample density ZX_T/J_T. This is a response tilt, not j dP/m.'),
 ('Relative exponential and response tail', [26], [125, 129],
  'Applying the moment inequality at n+1 yields the response-series coefficient n+1, so the same positive J_T cancels. The bound (1-theta)^(-2) and theta=1/2 tail follow. No Gamma law equality, stochastic domination, or arbitrary-event comparison to original P follows.'),
 ('Second accumulated cutoff', [27], [131, 141],
  'The strict threshold is on the sum before stage i. It retains the increment producing the crossing, and retains the terminal term only on no crossing of the entire scan. All finite decisions are predictable under the original q field.'),
 ('Complete cap and relative loss', [28], [133, 137],
  'At a finite crossing the preceding sum is at most uc and the final retained increment at most c. With no crossing the feedback sum is at most uc and the terminal contribution at most c. A finite crossing forces X_T>uc, so the loss is dominated by the response tail. This also handles u=0 and zero response mass.'),
 ('Marked total variation', [29], [135, 141],
  'For u=2 log(4/epsilon), retained mass is at least (1-epsilon)J_T. The retained law is conditioning on the exact marked event, with a separate infinity branch. Supremum-over-events TV is 1-retained mass ratio; L1 has factor two. Finite-mark prefix cancellation requires fixed full initial data; it is not claimed for the terminal mark or forgotten data.'),
 ('Original Gaussian units and true pool norm', [30], [143, 151],
  'The fixed-source GM6 identity includes collisions and the exterior covariance square. Its unchanged generating-prior sum and GM5 F_u<=lambda_R give E W_K^2<=2lambda_R^2. SP padding conditional only on the coarse parity field and Jensen give p_D^2 E W_E^2<=E W_K^2. j^2<=B^2 is inserted after integration. Exact L_E is retained off the homogeneous critical Gaussian model.'),
 ('Same Gaussian statistic', [31], [145, 161],
  'The coefficient vector on a positive pool has squared norm one, so the two noise aggregates are conditionally independent unit Gaussians. The original profile, finite intensity and record field are fixed. WE=0 gives statistic zero. q, raw currents and coins are not added to the observer.'),
 ('Exact original observable coefficient', [32], [151, 161],
  'Noise averaging under the original completed law gives alpha_R times the full J_R with U=M1 M2/V_R. Analytic cutoff summands supply positive expectation certificates, not extra observable statistics or permission to change j.'),
 ('Normalized mass cost and remaining floor', [33], [153, 161],
  'Division is only for m_R>0, retains B_R L_E,R/m_R and its displayed threshold cost, and requires separate changing-coupling bounds. At zero mass responses vanish and no normalized law is formed. A fixed response floor would imply a retained floor with the stated sample cap, but that floor is not proved.')
]
assert len(formula_checks) == 33
formulas = []
for number, (title, related, report_range, reasoning) in enumerate(formula_checks, 1):
    tag = 'QPF' + str(number)
    locations = [i for i, line in enumerate(main_lines) if '\\tag{'+tag+'}' in line]
    assert len(locations) == 1, tag
    at = locations[0]
    starts = [i for i in range(at+1) if main_lines[i].strip() == '\\[']
    ends = [i for i in range(at, len(main_lines)) if main_lines[i].strip() == '\\]']
    assert starts and ends
    formulas.append(dict(tag=tag, tag_LF=at+1, display_LF=[starts[-1]+1, ends[0]+1],
                         title=title, related_tags=['QPF'+str(i) for i in related],
                         review_report_LF=report_range, analytic_check=reasoning,
                         disposition='Verified within stated scope', required_change=False,
                         reviewer_repair=False))
assert [m.group(1) for line in main_lines for m in re.finditer(r'\\tag\{(QPF\d+)\}', line)] == [r['tag'] for r in formulas]

block_specs = [
 (1,17,'Result, original response and nonconclusion',[1],
  'The opening is an absolute same-law tail statement and a conditional relative step. It explicitly gives no response floor and changes neither original stopping nor observer.'),
 (18,44,'Both ordered priors, actual record and completed density',[2,3],
  'All collisions, integer answers and actual ordinary pool remain; the broader j class only requires the stipulated pre-color cap.'),
 (45,66,'Two true residuals, physical kernel and full initial field',[4,5],
  'Exposed support is restored, augmentation probabilities and N-dependent enumeration are exact, and q independence is at the initial field rather than conditional on Omega.'),
 (67,95,'Cluster expansion, zero cases and signed ceilings',[6,7,8],
  'First-sign diagonal and pair products yield the exact coefficients. Negative g remains allowed; the full-pool zero convention is consistent.'),
 (96,113,'Whole coefficient and product-color association',[9,10],
  'First-sign then color/coin averaging retains every original pre-color argument. Endpoint monotonicity and global oddness prove the conditional association source.'),
 (114,137,'Potentials, half differences and drift',[11,12,13],
  'The analytic gamma is predictable and distinct from the IRM mask; next fair-bit averaging has the correct half-difference normalization.'),
 (138,159,'Infinite inclusive tail and complete positive decomposition',[14,15,16],
  'Bounded martingales, L1 terminal covariance and positive telescoping keep the genuine terminal H. The complete R bound improves its index-zero constant.'),
 (160,174,'Unselected source bias and base-field moments',[17],
  'Complete CFK output and BFV full-field two-replica Jensen are used. The target prior integrates out only for this unselected output.'),
 (175,190,'Actual exponential budget and maximal tail',[18,19],
  'Source bias shifts the moment order. Positive series and conditional Jensen give the actual-law bounds, including random Y_0.'),
 (191,214,'First stopping definition and complete stopped loss',[20,21],
  'Strict crossing, stage-zero branch and terminal retention are correct. Deterministic-stage disintegration avoids an unjustified optional limit.'),
 (215,230,'Tail integration, cap and normalized bad-event probability',[22],
  'Every polynomial constant is checked analytically, as are Cauchy, the sqrt6 alternative and the retained B/m probability denominator.'),
 (231,242,'Old RT method and its new-joint hypotheses',[23],
  'Only the abstract ordered-future budget is transferred; the actual current/physical law and terminal component are verified anew.'),
 (243,252,'Complete weighted moments and terminal closure',[24],
  'Finite eta closure, inclusive repeated-index recursion, n=1, integrability and nonmonotone Fatou passage preserve the same first mean.'),
 (253,271,'Marked response probability, zero mean and relative tail',[25,26],
  'Finite and terminal atoms exhaust the law. The same global mean cancels from its exponential bound, but no original-law density shortcut is asserted.'),
 (272,290,'Second predictable cutoff, overshoot and sample cap',[27,28],
  'Both the finite crossing and no-crossing terminal branches obey the complete (u+1)c cap, including strict threshold zero.'),
 (291,305,'Marked conditioning, exact TV and finite-prefix cancellation',[29],
  'The conditional law is correct at full initial data, finite stage and complete prefix; non-atomic data, terminal exclusion and unmarked marginal caveats are explicit.'),
 (306,319,'Original critical pool norm and its source proof',[30],
  'GM6 fixed physical marks with its exterior square and GM5 Gaussian positivity precede genuine coarse-parity SP padding. Cap insertion is later.'),
 (320,335,'Original Gaussian observer and exact noise coefficient',[31,32],
  'The unit-noise aggregate is record measurable, the original intensity/profile remain fixed, and analytic retention is not new observer information.'),
 (336,346,'Normalized density cost and conditional response-floor example',[33],
  'Positive-mass division and fixed B/m assumptions remain explicit; changing-p and positive-J hypotheses are not silently paid.'),
 (347,353,'Critical complete-component construction and full two-prior source',[],
  'CFK complete-component data precede the limiting output, then both original full priors are restored at fixed real R with exact squared mass. j is defined directly on the limiting law.'),
 (354,360,'Countable conditional, stop, Gaussian and full-real limits',[],
  'Finite-coordinate association, simultaneous versions, L1 martingale convergence, Tonelli, separate terminal Fatou and direct base exponential series justify their distinct passages. Only then R varies over all reals.'),
 (361,371,'Historical attribution, source law boundaries and open geometry',[],
  'Peer methods retain their old independent ordinary FK law and author credit. FCC immediate-source wording retains its MPC ancestry; no new proof or vote is assigned by name. The unpaid positive response and original target remain open.')
]
blocks = []
previous = 0
for index, (start, end, title, nums, check) in enumerate(block_specs, 1):
    assert start == previous+1 and start <= end
    previous = end
    blocks.append(dict(index=index, main_LF=[start,end], title=title,
                       tags=['QPF'+str(n) for n in nums], unnumbered_text_check=check,
                       complete_read=True, disposition='Verified within stated scope'))
assert len(blocks) == 22 and previous == 371

request_lines = (COPY / 'complete-independent-review-request.md').read_text().splitlines()
request_groups = []
request_targets = [
 ([2,3,4,5],[2,3],[42,52]),
 ([5,6,31],[3,4,18],[54,60]),
 ([6,7,8,9,10],[4,5],[62,76]),
 ([11,12,13,14,15,16],[6,7],[78,86]),
 ([17,18,19],[8,9],[88,101]),
 ([20,21,22],[10,11],[103,115]),
 ([23,24,25,26],[12,13,14],[117,129]),
 ([27,28,29],[15,16],[131,141]),
 ([30,31,32,33],[17,18,19,20,21],[143,161]),
 (list(range(1,34)),[1,12,22],[163,185])
]
for lineno, line in enumerate(request_lines,1):
    match = re.match(r'^(\d+)\. (.+)$', line)
    if not match:
        continue
    index = int(match.group(1))
    tags_, blocks_, report_range = request_targets[index-1]
    request_groups.append(dict(group=index, request_LF=lineno, verbatim_request=match.group(2),
                               formula_tags=['QPF'+str(n) for n in tags_],
                               continuous_block_indices=blocks_, report_LF=report_range,
                               conclusion='Completely checked; no required change or supplied repair.',
                               disposition='Verified within stated scope'))
assert [r['group'] for r in request_groups] == list(range(1,11))
save('formula-and-request-coverage.json', dict(
    recorded_utc=now, reviewer='/root/source_response_route', candidate='QPF-v1',
    coverage_method='Manual analytic review; script extracts labels and checks coverage indices only. No mathematical program.',
    main=dict(path=str(COPY/MAIN),**ident(COPY/MAIN)),
    main_read_ranges_initial=[[1,130],[131,255],[256,371]],
    main_complete_reread_during_final_coverage=[[1,135],[136,270],[271,371]],
    formulas=formulas, continuous_text_blocks=blocks, request_groups=request_groups,
    counts=dict(formula_tags=33, continuous_text_blocks=22, all_main_LF=371, request_groups=10,
                required_changes=0, blockers=0, unresolved_mathematical_objections=0, reviewer_repairs=0),
    nonblocking_note='N1: immediate FCC attribution preserves its own older MPC source-chain credit; no requested manuscript change.',
    verdict='PASS within stated scope', independent_QPF_votes=1, original_problem='OPEN'))

# Independently inspect only the selected locator fields of the already bound WPV
# manifest. Do not treat those fields as a new primary GET or whole ancestor read.
locator_records = []
locator_paths = sorted({r['locator_manifest'] for r in table['old_copies'] if 'locator_manifest' in r})
assert len(locator_paths) == 1
wpv_path = Path(locator_paths[0])
wpv_data = json.loads(wpv_path.read_text())
for candidate_row in table['old_copies']:
    if 'locator_manifest' not in candidate_row:
        continue
    matches = [(i,r) for i,r in enumerate(wpv_data['records']) if r['copied_path']==candidate_row['copied_path']]
    assert len(matches) == 1
    pos, original_row = matches[0]
    projection = {'copied_path': original_row['copied_path'],
                  'inherited_fixed_source_locators': original_row.get('inherited_fixed_source_locators', [])}
    assert projection['inherited_fixed_source_locators'] == candidate_row['inherited_fixed_source_locators']
    locator_records.append(dict(original_json_pointer='/records/'+str(pos), selected_fields=projection,
                                candidate_copy=candidate_row['copied_path'], exact_selected_fields_equal=True))
assert len(locator_records) == 14
wpv_bound = [r for r in intake['objects'] if r['original_path']==str(wpv_path)]
assert len(wpv_bound) == 1 and ident(wpv_path) == wpv_bound[0]['actual']
save('wpv-locator-verification.json', dict(
    checked_utc=now, checker='Self-written build_coverage.py via uv run --no-project python',
    original_path=str(wpv_path), identity=ident(wpv_path), selected_records=locator_records,
    selection_count=len(locator_records), differences=0,
    scope='Original manifest LF1-90, including its header and opening source records, were directly read. These exact 14 copied_path/inherited_fixed_source_locators projections were extracted and are to be read back. No whole WPV source-manifest semantic reread, new original GET, deep ancestor check, or new proof adoption.'))

current_source_ranges = {
 'cfk-main.md': [[1,350]], 'fcc-main.md': [[1,301]],
 'bfv-main.md': [[1,130]], 'ssg-main.md': [[18,142]],
 'ppd-main.md': [[1,80],[110,235]], 'gm-main.md': [[1,104]],
 'response-weighted-tightness-batch-17.md': [[168,230],[260,380],[402,477]],
 'batch-17-report.md': [[101,141]]
}
source_summaries = []
source_by_copy = {}
for old in old_scope['records']:
    source_name = Path(old['authorized_original']).name
    relative = 'sources/'+source_name
    copy_path = COPY/relative
    identity = ident(copy_path)
    assert identity == old['identity']
    index = old['index']
    ranges = current_source_ranges.get(source_name, [])
    summary = dict(index=index, candidate_relative_path=relative, identity=identity,
                   own_frozen_preparation_scope=dict(path=str(PREP/'source-scope.json'),
                                                    json_pointer='/records/'+str(index-1)),
                   exact_preparation_copy=str(old['retained_copy']),
                   prior_category=old['category'],
                   whole_body_read_in_preparation=old['current_whole_body_read'],
                   whole_body_read_personally_before_preparation=old['earlier_personal_whole_body_read'],
                   current_review_LF=ranges,
                   current_semantic_scope=('Complete current reread' if ranges==[[1,identity['LF']]]
                                           else 'Prior complete reading plus current targeted ranges' if ranges
                                           else 'Personal prior complete reading reused; no new complete reread'),
                   roles_and_vote_scope=old['roles_and_vote_scope'])
    source_summaries.append(summary)
    source_by_copy[relative] = summary
assert len(source_summaries) == 35
assert sum(x['identity']['LF'] for x in source_summaries[:16]) == 6333
assert sum(x['identity']['LF'] for x in source_summaries[16:]) == 4331

core_full = {
 MAIN, 'author-readback.md','complete-independent-review-request.md','execution-and-contact.md',
 'opening-contact.json','pre-b17-formation.md','pre-b17-formation-freeze.json',
 'initial-source-identities.json','source-identities.json','source-final-verification.json',
 'source-reading-and-contributions.md'
}
authority_ranges = {'sources/root-agents.md':[[1,30]], 'sources/own-problem.md':[[1,18]],
                    'sources/peer-entry.md':[[1,67]], 'sources/own-entry.md':[[1,14],[409,448]]}
remote_by_evidence = {r['get_evidence']:r for r in table['remote_copies']}
remote_by_copy = {r['copied_path']:r for r in table['remote_copies']}
old_by_original = {r['original_path']:r for r in table['old_copies']}
authority_paths = {r['path'] for r in table['old_authority_freeze_identities']}
whole_nav = {'get-evidence/fresh-main-ref.json','get-evidence/head-git-commit.json',
             'get-evidence/peer-new-git-commit.json','get-evidence/b17-commit.json',
             'get-evidence/peer-unit-listing-sanitized.json',
             'get-evidence/b17-unit-listing-sanitized.json'}
object_records = []
for pos, received in enumerate(intake['objects'],1):
    author_record = received['author_record']
    path = author_record['path']
    record = dict(index=pos, candidate_binding_json_pointer='/bound_objects/'+str(pos-1),
                  original_path=received['original_path'], review_copy=received.get('review_copy'),
                  author_residency=author_record['residency'], identity=received['actual'],
                  byte_check='All recorded identity fields equal at independent reception; no candidate/source edit.',
                  actual_current_LF=[])
    if author_record['residency']=='resident':
        if path in core_full:
            record.update(category='Complete current candidate or core record', actual_current_LF=[[1,received['actual']['LF']]],
                          semantic_scope='Whole text and every nonduplicate field read; current author claims remain attributed to that actor.')
            if path==MAIN:
                record['coverage_reference']='formula-and-request-coverage.json: all 33 formulas, 22 continuous blocks and ten requests.'
        elif path in source_by_copy:
            old = source_by_copy[path]
            record.update(category='Own complete old-source reading, current range separately stated',
                          old_source_index=old['index'], actual_current_LF=old['current_review_LF'],
                          semantic_scope=old['current_semantic_scope'])
            record['direct_identity_relation'] = ('direct-source-verification.json: saved GET UTF8/returned-blob/copy'
                                                if path in remote_by_copy else 'direct-source-verification.json: exact old direct member/original/copy')
        elif path in authority_ranges:
            record.update(category='Instruction or navigation source', actual_current_LF=authority_ranges[path],
                          semantic_scope=('Full text read; governs scope or navigation, not a new mathematical premise.'
                                          if path!='sources/own-entry.md'
                                          else 'Only opening and latest navigation ranges read; full bytes checked. No claim of whole 448-LF ENTRY reading.'))
        elif path=='old-source-locators.json':
            record.update(category='Exact prior fully read locator', semantic_scope='All 459 LF were read in the independently frozen old preparation; current exact-byte equality only.',
                          prior_scope_reference=str(PREP/'source-scope.json'))
        elif path in {'prepare_source_metadata.py','qpf_packet_metadata.py'}:
            record.update(category='Received helper, complete inert text only', actual_current_LF=[[1,received['actual']['LF']]],
                          semantic_scope='Every line read as text. Never executed, imported or sourced; no result credited from execution.')
        elif path in remote_by_evidence:
            r=remote_by_evidence[path]
            record.update(category='Saved author full-body GET wrapper',
                          semantic_scope='UTF8 body, returned blob, URL, copy and final-record identity independently parsed and checked. Body reading is the linked source scope; raw escaped wrapper is not a claimed fresh whole reading.',
                          decoded_body_copy='candidate/'+r['copied_path'],
                          direct_verification_reference='direct-source-verification.json')
            if r['copied_path'] in source_by_copy:
                record['old_source_index']=source_by_copy[r['copied_path']]['index']
            if path=='get-evidence/root-agents.json':
                record['actual_current_LF']=[[1,received['actual']['LF']]]
                record['semantic_scope']+=' This 16-LF wrapper was also read completely as text.'
        elif path in whole_nav:
            record.update(category='Saved author navigation, complete metadata text', actual_current_LF=[[1,received['actual']['LF']]],
                          semantic_scope='Whole commit/ref or seven-row sanitized listing read; no underlying additional mathematical source thereby read or adopted.')
        elif path.startswith('get-evidence/') and path.endswith('-tree.json'):
            record.update(category='Saved tree metadata, relevant leaves only',
                          semantic_scope='Parsed all payload bytes and duplicate headers; semantically read header fields and direct source leaves in direct-source-verification.json. No complete interpretation of unrelated leaves or implied body reads.',
                          direct_verification_reference='direct-source-verification.json: 11 navigation objects and 20 direct tree/source matches collectively.')
        else:
            raise AssertionError(('unclassified resident',path))
    elif path in old_by_original:
        r=old_by_original[path]
        old = source_by_copy[r['copied_path']]
        record.update(category='External original of an exact reviewed source copy',
                      old_source_index=old['index'], semantic_scope='Same exact body as linked source copy; semantic reading is counted once at that copy and prior scope.',
                      exact_source_copy='candidate/'+r['copied_path'],
                      direct_verification_reference='direct-source-verification.json: original/direct-frozen-member/copy/final-record equality')
    elif path in authority_paths:
        selected=[r for r in table['old_copies'] if r['authority_freeze']==path]
        record.update(category='External source authority, selected direct members only',
                      selected_original_paths=[r['original_path'] for r in selected],
                      semantic_scope='Whole identity checked; only these directly relevant member fields parsed/read. No entire ancestor package verification or new ancestor-body reading.',
                      direct_verification_reference='direct-source-verification.json')
        if path.endswith('/gcv-freeze.json'):
            record['additional_contact_boundary']='First authorized GCV metadata-only access; its two BFV source members checked. GCV main, formulas, roles and request remain unopened.'
    elif path==str(wpv_path):
        record.update(category='External locator manifest, selected fields only', actual_current_LF=[[1,90]],
                      semantic_scope='Original opening LF1-90 read, plus exact 14 copied_path/inherited_fixed_source_locators projections checked and read through wpv-locator-verification.json. No full semantic manifest reread or new primary-source adoption.',
                      direct_verification_reference='wpv-locator-verification.json')
    else:
        raise AssertionError(('unclassified external',path))
    object_records.append(record)
freeze_id=ident(COPY/'qpf-freeze.json')
object_records.append(dict(index=110, candidate_binding_json_pointer=None,
                          original_path=intake['freeze']['path'], review_copy=str(COPY/'qpf-freeze.json'),
                          author_residency='resident freeze, not self-bound', identity=freeze_id,
                          byte_check='Pinned formal handoff SHA256/blob and exact retained bytes equal.',
                          category='Complete candidate freeze', actual_current_LF=[[1,1252]],
                          semantic_scope='Full 1252 LF read, including all 109 bindings and all 85 resident names. Does not imply whole semantic reading of each bound metadata tree.'))
assert len(object_records)==110 and len({r['original_path'] for r in object_records})==110
category_counts={}
for row in object_records:
    category_counts[row['category']]=category_counts.get(row['category'],0)+1
save('source-object-coverage.json', dict(
    recorded_utc=now, reviewer='/root/source_response_route', candidate='QPF-v1',
    rules=[
      'All 109 candidate bindings and the freeze have direct independently checked identities; body reading and hashing are different claims.',
      'The 35 old source bodies/roles were completely read personally at the precise frozen stages. The present review reuses those exact identities and states any new ranges.',
      'Complete current mathematical main and core records are read in full. Large tree wrappers and old authority manifests are only semantically inspected at specified direct fields.',
      'No former source vote becomes a QPF vote; historical similarly named actors are not current agents.',
      'Received helper text is inert. No mathematical program, new GET, remote write, frozen-object modification or forbidden new mathematical body.'
    ],
    candidate_freeze=dict(path=intake['freeze']['path'],**freeze_id),
    own_preparation_freeze=dict(path=str(PREP/'preparation-freeze.json'),**ident(PREP/'preparation-freeze.json')),
    old_source_records=source_summaries, objects=object_records, category_counts=category_counts,
    counts=dict(author_bound=109, author_resident_bound=84, author_external_bound=25,
                author_resident_files_with_freeze=85, objects_with_freeze=110, old_source_records=35,
                full_current_source_rereads=2, prior_full_plus_current_targeted_sources=6,
                prior_full_sources_reused_without_new_body_reread=27,
                saved_body_GET_relations=20, old_direct_members=19, authority_identities=5,
                selected_WPV_locator_records=14, own_prior_source_matches=35,
                required_changes=0, blockers=0, reviewer_repairs=0),
    current_source_reading_recovery='One outer output clipping affected FCC156-301 in a parallel FCC/BFV read. The entire FCC156-301 range was displayed again standalone and read; no span remains unrecovered.',
    final_vote_scope='One complete independent QPF review, not a new vote on any source; PASS only within stated scope.',
    original_problem='OPEN'))
print(json.dumps(dict(recorded_utc=now, formulas=len(formulas), continuous_main_blocks=len(blocks),
                      requests=len(request_groups), candidate_objects=len(object_records),
                      own_prior_sources=len(source_summaries), selected_WPV_locator_records=len(locator_records),
                      category_counts=category_counts, differences=0, mathematical_programs=0),
                 ensure_ascii=False))
