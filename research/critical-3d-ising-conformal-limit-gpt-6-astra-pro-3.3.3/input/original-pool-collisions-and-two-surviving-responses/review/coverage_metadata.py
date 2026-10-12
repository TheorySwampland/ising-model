"""Self-written text/identity coverage. All analytic notes are manually written prose."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

HOME_REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review')
COPY = HOME_REVIEW/'received-candidate'
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')


def read(path):
    return json.loads(Path(path).read_text())


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes':len(data), 'LF':data.count(b'\n'), 'CR':data.count(b'\r'),
            'final_LF':data.endswith(b'\n'), 'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def write_new(name, data):
    with (HOME_REVIEW/name).open('x', encoding='utf-8') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


FORMULA_NOTES = [
('PCR1','Composition uses the nonnegative finite error and the two-sided diagonal/root comparison. The whole response retains both the root and original-unit FCC remainder; it has no root-only upper bound.','Review sections1,5–7; parity-measurable actual j and fixed critical B,p for the displayed vanishing error.'),
('PCR2','Both ordered priors normalize by the unchanged V. The original first current is sourced and the second is vacuum; the independently drawn target pair has the same full prior. Colliding physical marks are retained.','Review section2; finite connected free graph, common positive J, nonzero nonnegative w, V>0 and lambda>0.'),
('PCR3','The exposed integer boundaries produce the actual two residual source sets. The second sector can be nonempty at a live prefix. Ordinary completion, not proper stopping alone, empties both. The full original kernel restores exposed counts.','Review section2; original ordinary future and prospective-answer exclusion retained.'),
('PCR4','The root comparison requires the stated parity field. The two exact RPF/IRM densities satisfy it because the common conditional count-magnitude laws cancel; arbitrary integer-sensitive selections do not.','Review sections2,6; general bounded pre-color j remains admissible only for the finite/error parts.'),
('PCR5','Masses and their raw/augmented partitions are unnormalized and nonnegative. Sum b equals the actual pool weight when v=w1_E. First-sign averaging makes A_N the actual conditional physical variance.','Review section3; E_N keeps all pre-color data fixed and is not a record average at fixed total N.'),
('PCR6','At fixed coins each signed connection coefficient is increasing and globally odd in the independent raw colors, including the diagonal convention. The exact off-diagonal split retains all ordered terms.','Review section3; no independence after conditioning on Omega.'),
('PCR7','Distinct unordered first-spin pairs are orthogonal. Their two-replica color factor is four on equal-color pairs, giving the displayed whole mixed expectation.','Review section3; coefficient positivity is after the prescribed q/coin average, not samplewise.'),
('PCR8','The retained object is exactly FCC17: unordered disjoint raw pairs have factor four; h_D h_Dprime uses two raw components in each of two different augmented components.','Review section3 and current FCC128–205; no source-hit or IIC substitution.'),
('PCR9','Averaging first signs gives E[U q_i]=E[Q_a q_i]/V, and hence the retained diagonal is V times sum b_i squared r_i. Association gives r_i>=0.','Review section3; r_i contains augmented outside response and is not replaced by a_i squared/V.'),
('PCR10','Every discarded group is nonnegative after averaging. The three independently reconstructed bounds have coefficients1,4,4 and retain b_Sigma squared before any normalization.','Review section4; all fixed pre-color sources0<=v<=w, including zero b_Sigma.'),
('PCR11','Expanding Q_b=D_b+O_b and Q_a=D_a+O_a only in the latter term yields exactly Q_aD_b+D_aO_b+O_aO_b. Nothing is omitted or duplicated.','Review section4; exact polynomial identity before expectation.'),
('PCR12','The averaged monomial signs come from product association. Absolute values bound D_a by C_N and O_b by the sum of off-diagonal b products, at most b_Sigma squared.','Review section4; this bound is not asserted for retained Q_aD_b.'),
('PCR13','For each of four cross-equalities, the product is a common-connection indicator. Enlarge sums, group as c_D A_D B_D, then c_D<=sqrt(C_N)B_D, A_D<=sqrt(S), sum B_D squared<=b_Sigma squared and Jensen.','Review section4; union overcounts only nonnegative terms and costs at most four copies.'),
('PCR14','With x_D=A_D B_D, x_Dx_Dprime-h_Dh_Dprime=c_Dx_Dprime+c_Dprime x_D-c_Dc_Dprime. Discarding the last term and color restriction gives an ordered sum with no further factor two.','Review section4; use sum c_D<=sqrt(C_N)b_Sigma and sum A_D B_D<=sqrt(S)b_Sigma; original factor four retained.'),
('PCR15','All three coefficients use identical j, both original priors and denominator lambda V W_E. Supported original records have positive W_E, and the zero convention handles formal exceptions.','Review section5; fixed-source quotient bounded by B W cubed/(lambda V); m=0 implies j=0 almost surely.'),
('PCR16','The already proved W_E squared cancels one pool denominator. Apply j<=B on the nonnegative error, Cauchy with W_E/lambda, and another Cauchy to E[X Y]. The exponents1/2 and1/4 are correct.','Review section5; no reciprocal-pool moment or selected residual independence.'),
('PCR17','PPD8 explicitly retains both bubble/V and2lambda squared/V. L1/L4 interpolation with E X fourth<=105sqrt3 gives the exact C_X d to2/3 bound.','Review section5; same original homogeneous critical Gaussian source at every real R; no arbitrary-hole uniform bound.'),
('PCR18','PPD10 gives E Y squared<=sqrt315 under the original natural marginal. The actual original pool has L2 norm<=sqrt2/p. Substituting produces powers d to1/3 and1/6 with all stated constants.','Review section5; optional d=O(R to-1/3) gives O(B R to-1/18); variable B retains the explicit cost.'),
('PCR19','Multiply the fixed-pair GM equality by the original generating prior, keep all repeated physical labels, and sum the untranslated weights. The two polarized terms coincide. Retain the true exterior square until the inequality.','Review section5; homogeneous F_u<=lambda and genuine padding yield the pool bound; target prior is unselected here.'),
('PCR20','Conditioning two old raw colors equal gives the fused color law. The probability1/2 cancels with q_i times the equality indicator, producing r_K+r_i; forced joining contributes nonnegative2A_1A_2/V.','Review section6; same original coins, positive even support, already-connected and successful-coin branches covered.'),
('PCR21','With the actual residuals and every other bit fixed, zero-anchor r_z is at most the positive-anchor root response. The one-bit mean is therefore at most r_K1, and nonnegative r_K0 gives the p inverse bound.','Review section6; core vertices are in the root for both bit values; no unrelated component monotonicity is invoked.'),
('PCR22','Each b_i<=W_E and r_i>=0, so b_i squared/W_E<=b_i termwise; summing source weights by their actual raw components gives the physical-vertex sum.','Review section6; zero-pool convention retained and countable positive sums use Tonelli.'),
('PCR23','Parity conditioning fixes the original j, W_E and source weights. Multiply the one-anchor inequality for each vertex, then sum and average actual residuals to get exactly p inverse times R.','Review section6; only the retained diagonal is upper bounded.'),
('PCR24','The root pool mass contains W_T. W_T squared and r_K are increasing nonnegative functions of genuine padding bits. Product association plus E W_T>=p W_E gives the p squared lower comparison.','Review section6; same parity-measurable j/W_E, identical bounded gates and original residuals; no integer-sensitive extension.'),
('PCR25','D_b and O_b split the next-bit conditional half-difference into two nonnegative parts. Apply the conditional covariance telescope to Q_a/V and D_b/W_E squared, whose initial means vanish and final covariance vanishes.','Review section7; average first and use bounded fixed-source countable martingale convergence; expectation identity only, terminal remainder retained.'),
('PCR26','Because0<p<1, the coefficients of the sum of two nonnegative survivors can be weakened to p squared and p inverse. A positive whole liminf forces their sum, not a fixed branch, after the error vanishes.','Review section7; normalization retains epsilon/m and does not generate positive mass or response.'),
('PCR27','The observable uses only beta and the actual Gaussian pool. Its coefficient vector has norm one; signal and two centered independent aggregate noises give response alpha J under the same unnormalized density.','Review sections7–8; original nonnegative alpha, zero-pool convention, no latent side information, nonlinear upper bound or native surplus.')
]

PROSE_NOTES = [
'Whole title, sole author and zero historical review status were read. My current vote is separate and follows complete review.',
'The advertised gap is the original reciprocal-pool normalization. The theorem leaves both survivors and states no positive lower bound.',
'Original marks, two residual sources, proper/ordinary history, full kernel, two probability parameters and parity-only selection scope were checked in full.',
'All raw/augmented masses, old association proof, first-sign expansion, literal FCC remainder and retained root coefficient were checked.',
'All discarded collision groups, equal-index branches, grouping enlargements, nonnegative overcounts and constants1,4,4 were independently reconstructed.',
'All zero cases, integrability, original-law Cauchy steps, exact moment constants, fixed-source GM square, finite/deleted scope and all-real costs were checked.',
'The original parity conditional law, anchor choices, residual independence, support-only fusion, per-vertex upper bound, lower association and identical gate scope were checked.',
'The q telescope, terminal part, survivor sum, liminf branch issue, normalized mass cost, RPF excess substitution and distinct V-squared remainder limit were checked.',
'The same Gaussian statistic and alpha, fixed-source complete-record rather than cylinder passage, both prior cutoffs, countable sums and all-real order were checked.',
'Complete contribution, indirect author topic contact, rejected routes, limited novelty and every unpaid original conclusion were read and kept distinct from the verdict.'
]

REQUEST_NOTES = [
'All310LF,27displays,all unnumbered clauses and the entire new packet were read. Direct41 plus author-checkpoint28 and own preparation joins were checked. Root/author/old reviewer roles remain distinct; no author verdict was inherited.',
'Both original ordered priors, collisions, actual integer futures, nonempty live second source, proper prospective exclusion, ordinary completion, full kernel and A/T/E/K distinctions are retained. Padding uses only the smaller parity field.',
'Fixed-coin monotonicity and oddness justify averaged coefficient signs. Orthogonality gives factor four; FCC remainder and Q_aD_b are exactly retained. Signed realized products are not declared positive.',
'The full finite estimate was independently proved in review section4. All four possible cross-equalities are covered, positive sums may be enlarged, and ordered conversion of the pair correction costs exactly the existing four.',
'Division occurs only after W_E squared. Both Cauchy steps and all constants/exponents were checked against PPD8/10/19. No j is moved through an unselected conditional law and no reciprocal pool bound is assumed.',
'The full fixed-pair GM identity includes physical collisions and a true zero-extended exterior square. Only original homogeneous Gaussian convolution supplies F<=lambda. Original priors and actual padding are used; exact moments remain on arbitrary finite or deleted graphs.',
'The actual anchor bit is conditioned with residuals and all other bits fixed. The fusion coefficient uses probability one half correctly, positive even magnitude has no extra effect, and already-connected branches work. The sum yields p inverse, not a whole-moment monotonicity assertion.',
'The two actual IRM densities are parity measurable by their original answer likelihood factorization. The lower product association uses increasing W_T squared and r_K. General count atoms are excluded. Same bounded gates, zero W_E/m/B and epsilon/m boundaries are all included.',
'The diagonal/off-diagonal q feedback and terminal pair remainder have their actual mean identity. The Gaussian statistic retains its profile, alpha and information domain. Complete current-component passage, fixed source, full priors, countable coordinates and all-real R follow the credited exact contracts.',
'PCR1/26 follows with the stated constants and only a sum-of-survivors liminf implication. RPF weighted excess keeps its collapse error and unknown sign; WPV/ACW remain upper bounds. Original-unit four-component decay, positive response/mass, optimal prediction, native surplus and original closure are not inferred.'
]

CANDIDATE_SCOPES = {
'original-unit-pool-collisions-and-two-surviving-responses.md':('complete main310, current LF1–120/121–240/241–310','All27 formulas, unnumbered proofs, source/conditioning, limits and nonconclusions independently reviewed.'),
'complete-independent-review-request.md':('complete16LF, all10 groups','All requested objects and mathematical branches explicitly answered.'),
'source-reading-and-contributions.md':('complete42LF','Actual sole authorship, old proof credit, author source checkpoint and indirect contact boundaries.'),
'formation-start.md':('complete16LF','Rejected shortcuts, algebra-before-author-checkpoint chronology and abandoned path idea; not candidate proof premises.'),
'execution-and-contact.md':('complete current27LF','Actual current candidate stage; earlier24LF is separately identified historical metadata.'),
'author-readback.md':('complete23LF','Author actual readback and successful operations, without inheriting them as reviewer executions.'),
'author-formula-and-request-coverage.json':('complete347LF after solo redisplay','All fields read; exact27 display strings,10 text blocks and10 full requests independently compared.'),
'prefreeze-verification.json':('complete285LF','Historical phase3 snapshot; no claim that its execution24 identity is the current27 member.'),
'final-verification.json':('complete314LF','All current/earlier identity fields and selected member records read; direct relationships independently checked.'),
'candidate-freeze.json':('complete552LF','All41 current bindings and all scope/role/execution fields read; independently verified with exact20 files.'),
'old-source-locators.json':('exact same-person prior complete245LF reuse','Permitted pure old source contact before main delivery; matched to own preparation copy, no candidate content.'),
'source-preparation/preparation.md':('complete47LF','Author source checkpoint and actual nonblind chronology, not this reviewer independent preparation.'),
'source-preparation/final-readback.md':('complete9LF','Author source-stage readback and prospective freeze boundary.'),
'source-preparation/source-scope.json':('complete393LF','All19 source and3 authority records plus all header/end fields; author personal reading is not inherited.'),
'source-preparation/preparation-freeze.json':('complete305LF','All28 direct source-checkpoint bindings read and newly checked; exact6 files, no full ancestor replay.'),
'build_candidate_metadata.py':('complete117LF as inert text','Received metadata helper; not executed/imported/sourced/adapted and not mathematical evidence.'),
'freeze_candidate.py':('complete115LF as inert text','Received metadata helper; not executed/imported/sourced/adapted and not mathematical evidence.'),
'verify_final_candidate.py':('complete143LF as inert text','Received metadata helper; not executed/imported/sourced/adapted and not mathematical evidence.'),
'source-preparation/build_source_checkpoint.py':('complete91LF as inert text','Received metadata helper; not executed/imported/sourced/adapted and not mathematical evidence.'),
'source-preparation/freeze_source_checkpoint.py':('complete38LF as inert text','Received metadata helper; not executed/imported/sourced/adapted and not mathematical evidence.')
}

SOURCE_CURRENT_RANGES = [
[],[],[[91,163]],[],[],[[167,330]],[],[[128,205]],[],
[[1,180],[237,296]],[],[[1,118],[171,294]],[],[],[],[],[],[[1,177],[178,278]],[]
]

SOURCE_NOTES = [
'Governance only; exact instruction30 previously fully read. No AGENTS2 or Forum access.',
'Exact original problem18 previously fully read; all original field/conformal conclusions remain OPEN.',
'Whole371 previously fully read in independent preparation; current covariance/feedback proof rechecked. Original full pre-color field, q order and terminal term are preserved.',
'Whole185 personally read in preparation. Source_response owns that old QPF review; no QPF vote is added by me.',
'Whole93 personally read in preparation. Actual prior source scope, not imported deeper source reading.',
'Whole350 personally held; current complete critical integer/cluster/color/source passage rechecked. No whole infinite configuration TV or growing-scale tail.',
'Whole211 personally held; exact old review scope reused. No new CFK vote or primary acquisition.',
'Whole301 personally held; current full mixed expansion, literal four-component remainder and old collision cost rechecked. MPC ancestry retained.',
'Whole288 is my old complete nonauthor FCC review, exactly reused with no additional FCC vote.',
'Whole296 personally held; original-law moment, genuine padding, fixed-source GM square and actual reciprocal-pool boundary rechecked. No IIC or changed-observer transfer.',
'Whole197 personally read at its actual earlier stage. Source_response owns its one old review; not a current PCR proof or my PPD vote.',
'Whole294 personally held; actual IRM parity densities, root fusion, full-K exterior and weighted-excess scope rechecked. Padding and full-K measurability remain different contracts.',
'Whole200 is my exact earlier complete RPF review, not an extra RPF vote.',
'Whole393 personally held as prior WPV reviewer. Separate upper-bound context only; root/selected proof authorship retained.',
'Whole143 is my exact earlier complete WPV review. It provides no new PCR authorship or extra vote.',
'Whole310 personally held as ACW sole author. General Lq and actual-cap families remain separate upper-bound context.',
'Whole140 personally fully read during ACW author acceptance. Source_response review remains its one old independent vote.',
'Whole278 now completely reread as well as previously held. Original parity trace, actual integer padding, residual cloud and fixed-source critical limits only.',
'Whole239 personally held. Historical combined review reused; its EJ/SR discussions are not new direct main-body reading.'
]


def build():
    receipt = read(HOME_REVIEW/'candidate-intake-verification.json')
    author = read(COPY/'author-formula-and-request-coverage.json')
    report_id = identity(HOME_REVIEW/'complete-independent-review.md')
    assert [x[0] for x in FORMULA_NOTES] == [x['tag'] for x in author['formulas']]
    formulas = []
    for (tag,note,scope), received in zip(FORMULA_NOTES,author['formulas'],strict=True):
        formulas.append({'tag':tag,'start_LF':received['start_LF'],'end_LF':received['end_LF'],
                         'actual_display':received['actual_display'],'independent_analysis':note,
                         'scope_and_evidence':scope,'outcome':'PASS within stated scope','required_change':None})
    prose = []
    for block,note in zip(author['continuous_main_coverage'],PROSE_NOTES,strict=True):
        prose.append({'start_LF':block['start_LF'],'end_LF':block['end_LF'],'section':block['section'],
                      'complete_unnumbered_review':note,'outcome':'PASS within stated scope'})
    requests = []
    for request,note in zip(author['complete_requests'],REQUEST_NOTES,strict=True):
        requests.append({**request,'independent_response':note,'outcome':'COVERED','required_change':None})
    formula_doc = {
        'actor':'/root/main_frontier_audit','created_utc':datetime.now(timezone.utc).isoformat(),
        'kind':'Complete independent mathematical coverage; prose is manual review, not executable proof',
        'candidate_main':author['main'],'review_main':report_id,
        'formula_count':27,'formulas':formulas,'continuous_prose_blocks':prose,'complete_requests':requests,
        'whole_verdict':'PASS within stated scope','independent_whole_review_votes':1,
        'ancestor_votes_added':0,'required_changes':0,'optional_changes':0,
        'mathematical_blockers':0,'unresolved_objections':0,'candidate_repairs':0,
        'original_problem':'OPEN'
    }
    write_new('formula-prose-request-coverage.json',formula_doc)
    candidate_objects = []
    for copied in receipt['exact_candidate_copies']:
        relative = str(Path(copied['copy']).relative_to(COPY))
        actual_range,scope = CANDIDATE_SCOPES[relative]
        assert identity(copied['copy']) == copied['identity']
        candidate_objects.append({'relative_path':relative,'original_path':copied['source'],
                                  'received_copy':copied['copy'],'identity':copied['identity'],
                                  'actual_reading':actual_range,'current_scope':scope,
                                  'received_helper_execution':False})
    assert len(candidate_objects) == len(CANDIDATE_SCOPES) == 20
    preparation = read(PREP/'source-reading-coverage.json')
    prior_by_path = {row['path']:row for row in preparation['records']}
    sources = []
    for joined,ranges,note in zip(receipt['same_person_old_source_joins'],SOURCE_CURRENT_RANGES,SOURCE_NOTES,strict=True):
        prior = prior_by_path[joined['path']]
        assert prior['identity'] == joined['identity']
        sources.append({'label':joined['label'],'path':joined['path'],'identity':joined['identity'],
                        'own_preparation_evidence':str(PREP/'source-reading-coverage.json'),
                        'own_preparation_record':prior['record'],'prior_complete_same_person_reading':True,
                        'current_additional_full_ranges':ranges,'actual_scope_and_role':note,
                        'old_authority':joined['old_direct_authority'],'new_ancestor_vote':False})
    source_paths = {row['path'] for row in sources}
    authorities = []
    for row in receipt['candidate_bindings']:
        if row['author_kind'] != 'resident' and row['path'] not in source_paths:
            authorities.append({'path':row['path'],'identity':row['identity'],
                                'current_scope':'Exact identity and selected old-source member relations only; no new full raw authority-body reading or entire ancestor set replay.',
                                'proof_evidence_by_hash_only':False,'new_review_vote':False})
    assert len(sources) == 19 and len(authorities) == 3
    doc = {
        'actor':'/root/main_frontier_audit','created_utc':datetime.now(timezone.utc).isoformat(),
        'kind':'Every offered current object and exact own old-source uptake',
        'own_preparation_freeze':receipt['own_preparation_freeze'],
        'candidate_freeze':receipt['candidate_freeze'],
        'candidate_objects':candidate_objects,'candidate_objects_including_freeze':20,
        'old_sources':sources,'old_source_count':19,'old_authorities':authorities,'old_authority_count':3,
        'unique_direct_candidate_objects_including_freeze':42,
        'current_candidate_complete_new_reads':19,'exact_old_locator_full_read_reuses':1,
        'all_new_mathematical_main_read':True,'current_math_source_acquisitions_outside_preparation':0,
        'author_primary_or_deep_checks_inherited':False,'root_checks_inherited':False,
        'received_helpers_executed_imported_sourced_adapted':0,'mathematical_programs':0,
        'new_repository_or_primary_GETs':0,'new_ancestor_votes':0,'original_problem':'OPEN'
    }
    write_new('source-and-object-coverage.json',doc)
    print(json.dumps({'created_utc':doc['created_utc'],
                      'formula_prose_request_coverage':identity(HOME_REVIEW/'formula-prose-request-coverage.json'),
                      'source_object_coverage':identity(HOME_REVIEW/'source-and-object-coverage.json'),
                      'formula_records':27,'continuous_prose_records':10,'request_records':10,
                      'candidate_objects':20,'old_source_objects':19,'old_authorities':3,
                      'differences':0},ensure_ascii=False,indent=2))


def inspect():
    name,key,start,end = sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
    doc = read(HOME_REVIEW/name)
    assert key in doc and isinstance(doc[key],list)
    headers = {k:v for k,v in doc.items() if not isinstance(v,list)}
    print(json.dumps({'file':name,'all_nonlist_header_fields':headers,
                      'array':key,'record_count':len(doc[key]),'actual_records_1_based':[start+1,end],
                      'records':doc[key][start:end]},ensure_ascii=False,indent=2))


if sys.argv[1] == 'build':
    build()
elif sys.argv[1] == 'inspect':
    inspect()
else:
    raise SystemExit('Only metadata build and exact record display are supported')
