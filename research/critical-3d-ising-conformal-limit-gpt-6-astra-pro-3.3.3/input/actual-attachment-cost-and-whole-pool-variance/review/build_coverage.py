from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

base = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review')
prep = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review-preparation')
intake = json.loads((base / 'candidate-intake-corrected.json').read_text())
old_scope = json.loads((prep / 'source-scope.json').read_text())
old_rows = {row['original_path']: row for row in old_scope['canonical_records']}
created = datetime.now(timezone.utc).isoformat()

def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

formula_data = [
 (1,[11,19],'Nonnegative source, V>0, original complete ordered prior and original Binder deficit; arbitrary positive comparison lambda in the finite theorem.','WPV2'),
 (2,[25,33],'Entire original coefficient with lambda V W_E; nonnegative pre-color j, actual m; fixed-source absolute bound W^3 j/(lambda V); zero pool quotient first.','WPV5,31-32; new unbounded-j scope'),
 (3,[35,43],'All complete augmented component masses and their pool intersections; isolates and zero-weight components kept; no raw/augmented component substitution.','WPV6'),
 (4,[45,58],'Hidden-output source bias only, full-field factorial moments, pointwise d/a_star/T4 bounds; target retained in selected factors.','WPV12-14; CFK/BFV/CCS ancestry'),
 (5,[52,58],'Independent base-replica fourth-sign identities give s=upsilon+delta, t=3upsilon/2+delta, s<=1 and s<=t<=3s/2.','WPV15-16'),
 (6,[60,70],'Four-sign expansion and same-q pair sum; possibly negative first term retained; absolute bound through sum a_C b_C <= sqrt(V a_star) W_E.','WPV7-9 plus analytic extension to integrable j'),
 (7,[74,80],'Finite q in (1,2], r>q conjugate, positive Holder gap; p>2 and same-P norms; no endpoint or parameter-uniformity claim.','New ACW exponent selection'),
 (8,[81,89],'n=ceil(p+1) handles fractional p; explicit A_p, Gamma_p and function with separate s=0 definition.','New constants from old exponential cutoff method'),
 (9,[90,96],'Three-factor same-law theorem, after source-biased moment estimates; actual finite graph norms do not imply family-uniform norms.','New ACW theorem'),
 (10,[98,106],'Nonnegative factorial series and binomial series at 1/2; rho^(p+1)<=1+rho^n; A_p=2+2^(n+1)n!.','New fractional-p extension of WPV moment cutoff'),
 (11,[108,118],'Extra source-bias rho preserved; low-rho d^2/T4 bounds use p-2>=0; high-rho integrands <=rho^(p+1); exponential remainder exact.','New p-moment estimate'),
 (12,[120,127],'Holder q,r,p on full extended P before marginalization; pre-color kernel extension preserves j/H norms; no conditional independence.','New law-specific Holder application'),
 (13,[129,135],'L=2 log(A_p/s), tail=s, t<=3s/2, factor-2 log envelope; zero s/density/pool handled without division and fixed p limit.','New quantitative theorem closure'),
 (14,[139,148],'Exact strict GRC records with j>=1, initial index zero, half-open real intervals; distinct upper/lower log-density quantifiers.','GRC; OPRM28-30'),
 (15,[150,161],'Original-P one-path root moment and original-mark likelihood moment on same E_eta; target inert only for unselected root norm; strict ceilings.','OPRM31, GRC11 and PRT4'),
 (16,[163,172],'Actual p_D=tanh^2 beta_c padding on unselected H_par, T subset K_a; Jensen for fixed r before selection; norm factor p_D^-1.','PPD3-4; RGT4-5; PRT9'),
 (17,[176,184],'Original supported positive loss, k<nu, one allocation m_k, hit score, admitted finite cap and zero-before-division conventions.','ICT23; adopted AD2/AGO'),
 (18,[184,191],'Actual j_F and Y_f under same completed P; deterministic f dominates F^2; genuine finite kappa and mass; future-dependent masks remain pre-color.','ICT24'),
 (19,[193,200],'Weighted Cauchy min(xi,Lambda)Y_f; Holder with ell+1 and (ell+1)/ell; low-q and L2 cap branches; no infinite cap.','ICT25-27 and stated AD2 L2 input'),
 (20,[202,210],'Nonempty strict ell/r windows equivalent to (3-eta)^2<3eta and eta>eta_c within allowed range; constants fixed before R.','PRT5-7 plus ACW Holder exponent'),
 (21,[210,220],'Same-family low-q norm and pool norm; exact likelihood power 1/(2ell), no explicit cap factor but actual finite-cap density and cap-dependent kappa remain.','ACW9+16+19, old paid source inputs'),
 (22,[222,232],'q=2 branch requires r>2 and yields p2=2r/(r-2); real sqrt(Lambda kappa) retained and no dominance claim for arbitrary families.','ACW9+16+19'),
 (23,[236,244],'Hand-checked eta=13/10, ell=3/2, r=8, density 1/51 and 2/17, root ceiling 17/2, likelihood 30/17, fixed n=93, p=24 and p2=8/3.','PRT fixed family; ACW21-22'),
 (24,[244,253],'Apply exact factor-2 envelope to both branches; powers 1/24,23/24 and 3/8,5/8, real cap and kappa retained.','ACW13+23'),
 (25,[254,265],'For m>0,s>0 invert both squared bounds to maximum of reciprocal costs; actual m^2 and Lambda^-1; divergence needs positive liminf response ratio.','New normalized necessary cost'),
 (26,[267,276],'Each separate balance is sufficient, not equivalent or claimed paid; normalized version includes m^-2; kappa<=C lambda insufficient alone; all zero cases.','New sufficient vanishing balances'),
 (27,[280,288],'Unchanged Gaussian profile and unit-noise coefficients; conditional independent normal noises; alpha J identity and fixed-source integrability for unbounded j.','WPV31-32, PPD statistic; ACW density extension')
]

main_path = base / 'received-author/actual-attachment-cost-and-whole-pool-variance.md'
main_text = main_path.read_text()
main_lines = main_text.splitlines()
tags = {m.group(1): index for index,line in enumerate(main_lines,1) for m in [re.search(r'\\tag\{(ACW\d+)\}',line)] if m}
formulas = [{'tag': f'ACW{number}', 'tag_LF': tags[f'ACW{number}'], 'complete_reviewed_context': span,
             'analytic_check': detail, 'source_and_new_step': source,
             'verdict': 'PASS within scope', 'required_revision': None}
            for number,span,detail,source in formula_data]

prose_data = [
 ([1,8],'Opening, role independence, motivation, bounded new contribution and nonconclusions.'),
 ([9,23],'Finite setup, original priors, real residual sources and complete kernel.'),
 ([24,43],'Pre-color density, signed integrability, original quotient and all-component definitions.'),
 ([44,70],'Full-field source bias, s/t identities, exact four-sign proof and original-j extension.'),
 ([71,97],'General finite-exponent theorem, constants, actual norm scope.'),
 ([98,106],'Complete factorial-series and noninteger-power proof.'),
 ([107,118],'Complete low/high-rho source-biased proof.'),
 ([119,127],'Same-law Holder argument and absence of independence.'),
 ([128,135],'Cutoff optimization, all zero cases, log envelope and fixed-parameter limits.'),
 ([136,161],'Critical Gaussian profile, strict record family and both real source norm contracts.'),
 ([162,172],'Genuine parity padding and conditional Jensen before selection.'),
 ([173,191],'Actual finite-cap loss, allocation, heavy/ordinary completion and true masks/cost.'),
 ([192,200],'Weighted Cauchy, Holder norm arithmetic and no cap-limit construction.'),
 ([201,220],'Low-q parameter window and first actual-cost theorem.'),
 ([221,232],'Cap-retaining L2 theorem and comparison boundary.'),
 ([233,253],'Completely fixed example and both explicit powers/constants.'),
 ([254,276],'Normalized necessary costs, liminf, sufficient balances and all zero branches.'),
 ([277,290],'Original Gaussian unit-noise statistic, intensity and prediction-direction boundary.'),
 ([291,296],'Complete critical, source, actual-law and real-scale order; original problem OPEN.'),
 ([297,310],'All direct citations, actual authorship/read domains and bounded novelty/execution claims.')
]
prose = [{'range':span,'complete_unnumbered_scope':detail,'verdict':'PASS within scope'} for span,detail in prose_data]
covered = set()
for row in prose:
    covered.update(range(row['range'][0],row['range'][1]+1))
assert covered == set(range(1,311))

request_lines = (base / 'received-author/complete-independent-review-request.md').read_text().splitlines()
request_links = [
 ([1,27], 'Report sections 1-2 and 9; all 34 direct objects and formation scope.'),
 ([1,2,3,16,17], 'Report sections 3,6-7; original priors, sources and completion.'),
 ([2,3,6], 'Report section 3; exact full coefficient and signed majorant.'),
 ([4,5,10,11], 'Report section 4; full field, source bias and identities.'),
 ([7,8,9,10,11,12,13], 'Report section 5; every constant, exponent and zero branch.'),
 ([2,6,7,12,16,19], 'Report sections 3,5-7; actual original norms and conditioning order.'),
 ([14,15,20,23], 'Report section 6-7; exact family and strict moment windows.'),
 ([16,17,18], 'Report section 6; actual padding, original integer law and matching completion.'),
 ([17,18,19,20,21,22], 'Report section 7; both real finite-cap costs.'),
 ([23,24,25,26,27], 'Report sections 7-8; mass/scale/intensity and full limit boundaries.')
]
requests = []
for index,line in enumerate(request_lines,1):
    match = re.match(r'^(\d+)\. ',line)
    if match:
        number = int(match.group(1))
        linked,detail = request_links[number-1]
        requests.append({'group':number,'request_LF':index,'complete_original_request':line,
                         'reviewed_formula_tags':[f'ACW{i}' for i in linked],
                         'disposition_and_scope':detail,'verdict':'PASS within scope','required_revision':None})

formula_record = {'kind':'Complete ACW-v1 analytic formula, unnumbered-prose and request coverage',
                  'actor':'/root/source_response_route','created_utc':created,
                  'main_path':str(main_path),'main_identity':identity(main_path.read_bytes()),
                  'all_tagged_formulas':formulas,'all_main_prose':prose,'complete_request_groups':requests,
                  'formula_count':len(formulas),'prose_group_count':len(prose),'request_count':len(requests),
                  'all_main_LF_covered':len(covered),'text_indexing_only':'No formula value or exponent was evaluated by this metadata script.',
                  'current_verdict':'PASS within stated scope','required_revisions':0,'original_problem':'OPEN'}
(base / 'formula-and-request-coverage.json').write_text(json.dumps(formula_record,ensure_ascii=False,indent=2)+'\n')

directed = {
 'sources-01':[[1,120]],
 'sources-02':[[305,372]],
 'sources-05':[[1,65],[210,277]],
 'sources-07':[[1,63]],
 'sources-11':[[1,90],[134,229]],
 'sources-13':[[1,105]]
}
rows = []
for row in intake['rows']:
    original = row['original_path']
    current = {'candidate_index':row['index'],'kind':row['kind'],'original_path':original,
               'received_copy':row['received_copy'],'identity':row['identity'],
               'all_bytes_original_copy_author_and_own_prior_where_present_match':True}
    previous = old_rows.get(original)
    if previous:
        canonical_id = previous['canonical_id']
        current['prior_own_scope_anchor'] = {'path':str(prep/'source-scope.json'),
                                            'canonical_id':canonical_id,
                                            'scope_sha256':identity((prep/'source-scope.json').read_bytes())['sha256']}
        current['source_tag'] = previous.get('tag')
        current['exact_previous_personal_reading'] = {
            'complete_mathematical_LF':previous.get('complete_personal_mathematical_scope_LF',0),
            'prep_current_complete_body_read':previous.get('current_complete_body_read',False),
            'prep_current_body_ranges':previous.get('current_body_ranges'),
            'prep_prior_personal_complete_body_read':previous.get('prior_personal_complete_body_read'),
            'prep_prior_personal_identity_anchor':previous.get('prior_personal_complete_identity_anchor'),
            'earlier_source_scope_is_not_current_fresh_rereading':True}
        current['review_stage_directed_ranges'] = directed.get(canonical_id,[])
        current['review_stage_full_body_read'] = False
        current['existing_source_roles'] = previous.get('existing_author_reviewer_roles')
        current['adopted_contract'] = previous.get('retained_mathematical_contract')
        current['excluded_expansion'] = previous.get('excluded_claims_and_role_expansions')
        if previous.get('complete_personal_mathematical_scope_LF',0):
            current['semantic_disposition'] = 'Entire mathematical source or complete review personally read before ACW; exact reuse plus only the listed new directed reread. No new source vote.'
        elif original.endswith('/root-agents.md'):
            current['semantic_disposition'] = 'Whole 30-LF instruction previously read; current saved tool response contains the same full decoded body and was fully read. No AGENTS2 body.'
            current['review_stage_full_decoded_body_read'] = True
        else:
            current['semantic_disposition'] = 'Old identity/evidence object: exact previous selected headers and matching WPV/PPD records from own 453-LF direct-evidence projection reused; entire original bytes checked, not all nested metadata semantics.'
            current['previous_selected_evidence_projection'] = str(prep/'direct-evidence-projection.json')
        current['new_independent_review_votes_for_this_old_source'] = 0
    else:
        name = Path(original).name
        if name == 'old-source-preparation-locators.json':
            current['semantic_disposition'] = 'Same pure old locator fully read during preparation, exact byte match; all current 203 LF read again. No earlier candidate formula disclosure.'
        else:
            current['semantic_disposition'] = 'Entire formally handed current author object read in full during this review, including all nonduplicate nested fields and prose; no received code execution.'
        current['review_stage_full_body_read'] = True
        current['review_stage_directed_ranges'] = [[1,row['identity']['LF']]]
    rows.append(current)

scope_record = {'kind':'ACW-v1 entire direct packet and precise same-person source scope',
                'actor':'/root/source_response_route','created_utc':created,'own_current_UV_metadata_ordinal':5,
                'formal_candidate_opening_utc':'2026-10-12T09:14:18.384870+00:00',
                'new_proof_author':'/root/main_frontier_audit','reviewer_is_author':False,
                'preparation_frozen_before_candidate':True,'topic_blind':False,
                'own_preparation_freeze':{'path':str(prep/'preparation-freeze.json'),'identity':identity((prep/'preparation-freeze.json').read_bytes())},
                'author_manifest_current_entire_read':{'path':str(base/'author-freeze.json'),'LF':365,'all_bound_rows_received':34},
                'direct_bound_objects':rows,
                'bound_count':len(rows),'resident_bound_count':27,'external_bound_count':7,
                'old_canonical_count':18,'personally_complete_mathematical_old_objects':14,
                'old_identity_only_objects':3,'old_instruction_objects':1,
                'no_inherited_other_actor_reading':True,'no_new_votes_for_ancestors':True,
                'old_identity_evidence_reuse_boundary':'The own frozen 453-LF projection and recorded raw selected ranges are reused exactly; no current claim of fully rereading old 1911/524/949-LF evidence objects or checking all 87 WPV bindings.',
                'current_direct_provenance_check':'direct-provenance-verification.json: 46 direct consistency checks, zero differences; own local saved-record checks, not fresh GETs.',
                'current_new_primary_or_network_GETs':0,
                'indirect_contacts':'Authorized ICT/RGT/PRT restate MCE/MGC formulas; actual contact retained. No new direct OV/MCE/MGC/RG body access or premise.',
                'separate_roles':'Own PPD review remains one old PPD vote; WPV main old EIV context and new prep full WPV review remain source reading, zero own WPV vote. Own A1-A3 proof remains author work with zero independent review and is not an ACW premise.',
                'received_helper_execution_import_source':0,'mathematical_programs':0,'remote_writes':0,'old_object_writes':0}
(base/'source-object-coverage.json').write_text(json.dumps(scope_record,ensure_ascii=False,indent=2)+'\n')

verification = {'created_utc':created,'own_current_UV_metadata_ordinal':5,'formula_count':len(formulas),
                'prose_groups':len(prose),'all_main_LF_covered':len(covered),'request_groups':len(requests),
                'source_objects':len(rows),'old_canonical_relations':18,
                'generated_objects':[{'path':str(base/name),'identity':identity((base/name).read_bytes())}
                                     for name in ['formula-and-request-coverage.json','source-object-coverage.json']],
                'metadata_only':True,'mathematical_programs':0,'received_helper_execution_import_source':0}
(base/'coverage-build-verification.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(verification,ensure_ascii=False))
