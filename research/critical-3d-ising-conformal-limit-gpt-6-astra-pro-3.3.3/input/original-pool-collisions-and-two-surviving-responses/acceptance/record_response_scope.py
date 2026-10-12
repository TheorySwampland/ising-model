from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/pcr-review-author-response')
REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')

def identity(p):
    b = Path(p).read_bytes(); b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'), 'final_LF': b.endswith(b'\n'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def read(p):
    return json.loads(Path(p).read_text())

stamp = datetime.now(timezone.utc).isoformat()
fc = read(REVIEW/'formula-prose-request-coverage.json')
manual = [
 'Accept the same-law sum-of-two-survivors comparison; fixed cap and parity measurability remain explicit.',
 'Accept the unchanged V and both ordered priors, including repeated physical marks.',
 'Accept both true integer residual sources and restoration of the original full kernel.',
 'Accept parity measurability only for the root comparison; the finite/error scope remains larger.',
 'Accept the separate raw and augmented masses and the actual conditional variance A_N.',
 'Accept fixed-coin odd increasing connection functions and the exact diagonal split.',
 'Accept first-sign orthogonality and the existing factor four after the correct average.',
 'Accept the literal credited FCC four-distinct remainder; no normalization substitution.',
 'Accept the pool diagonal and original-V root response; do not replace it by the raw certificate.',
 'Accept the complete finite inequality with constants1,4,4 and the pool-mass square.',
 'Accept the exact polynomial partition retaining Q_aD_b once.',
 'Accept only the discarded D_aO_b bound, not a bound of this kind for Q_aD_b.',
 'Accept all four cross-equality estimates, positive enlargements and scalar Jensen.',
 'Accept the pair correction with one ordered conversion and exactly the original factor four.',
 'Accept the same actual density and lambda V W_E in all three coefficients; zero conventions stay.',
 'Accept the original-law Cauchy estimate for general bounded pre-color j; no reciprocal-pool moment.',
 'Accept the exact old L1/L4 interpolation and actual homogeneous all-real source family.',
 'Accept the constants and unoptimized rate; a growing cap must retain its explicit cost.',
 'Accept the fixed-source exterior-square identity before the homogeneous Gaussian inequality.',
 'Accept the credited root-fusion formula at fixed original coins and support, including connected cases.',
 'Accept the one genuine anchor-bit comparison with the actual residuals and other bits fixed.',
 'Accept the per-component mass inequality and nonnegative vertex summation.',
 'Accept the p inverse upper comparison for the diagonal only, under the stated parity field.',
 'Accept the p squared lower padding comparison and its exact selection/gate limitations.',
 'Accept the diagonal q-feedback expectation identity, not a pointwise positive representation.',
 'Accept only the survivor-sum liminf implication and the retained normalized error epsilon/m.',
 'Accept the same actual pool Gaussian statistic and response alpha J, without latent information or surplus.'
]
assert len(manual) == len(fc['formulas']) == 27
formula_responses = []
for i,(e,response) in enumerate(zip(fc['formulas'],manual),1):
    assert e['tag'] == 'PCR'+str(i)
    formula_responses.append({'tag': e['tag'], 'main_LF': [e['start_LF'],e['end_LF']],
                              'review_record_pointer': '/formulas/'+str(i-1),
                              'review_analysis': e['independent_analysis'],
                              'author_response': response, 'objection': None, 'candidate_change': False})
request_responses = []
for e in fc['complete_requests']:
    request_responses.append({'group': e['group'], 'complete_original_request': e['full_request'],
                              'complete_reviewer_response': e['independent_response'],
                              'author_response_section': 'author-response.md section '+str(e['group']),
                              'author_position': 'Accept complete response within the original hypotheses; no objection or edit.',
                              'new_independent_vote': False})
coverage = {'actor': '/root/source_response_route', 'recorded_utc': stamp,
            'kind': 'Complete author response after actual full review reading; manual position data, not executable proof',
            'review_coverage': {'path': str(REVIEW/'formula-prose-request-coverage.json'), 'identity': identity(REVIEW/'formula-prose-request-coverage.json')},
            'main': {'path': str(AUTHOR/'original-unit-pool-collisions-and-two-surviving-responses.md'), 'identity': identity(AUTHOR/'original-unit-pool-collisions-and-two-surviving-responses.md')},
            'formula_responses': formula_responses,
            'complete_prose_blocks': [{**e,'author_position':'Accepted after rereading this entire unchanged main block; no edit.'} for e in fc['continuous_prose_blocks']],
            'complete_request_responses': request_responses,
            'author_acceptance': 'Accept the one complete scoped PASS', 'author_objections': 0,
            'candidate_changes': 0, 'new_independent_votes': 0, 'original_problem': 'OPEN'}
p=OUT/'author-response-coverage.json'; assert not p.exists()
p.write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n')

review_full = {'complete-independent-review.md':'complete LF1–80/81–158',
               'source-scope-and-roles.md':'complete current EOF',
               'execution-and-contact.md':'complete current EOF, including later third-clipping appendix',
               'failure-and-recovery.json':'complete current JSON',
               'final-readback.md':'complete current EOF',
               'opening-contact.json':'complete current JSON',
               'formula-prose-request-coverage.json':'all27 formula records,10 full prose blocks,10 full requests and every nonarray field',
               'source-and-object-coverage.json':'all20 candidate,19 source,3 authority records and every other field',
               'review-freeze.json':'all nonbinding headers; entire direct bound bytes/fileset verified; not a new raw1143-line human display',
               'candidate-intake-verification.json':'all nonarray fields,41 binding roles,20 names,3 evidence identities,19 nonduplicate join fields; copies checked directly',
               'received-metadata-verification.json':'all nonarray and nonduplicate relation/phase/formula/section fields; clipped28 relation list fully recovered',
               'prefreeze-verification.json':'all nonarray guards and all33 resident path/residency fields; repeated identities directly checked'}
author_current = {'original-unit-pool-collisions-and-two-surviving-responses.md':'complete current LF1–110/111–220/221–310',
                  'complete-independent-review-request.md':'complete current16LF',
                  'source-reading-and-contributions.md':'complete current42LF',
                  'formation-start.md':'complete current16LF',
                  'execution-and-contact.md':'complete current27LF',
                  'author-readback.md':'complete current23LF'}
scope_records=[]
for p in sorted(REVIEW.rglob('*')):
    if not p.is_file(): continue
    rel=str(p.relative_to(REVIEW))
    if rel.startswith('received-candidate/'):
        key=rel.removeprefix('received-candidate/')
        scope=author_current.get(key,'exact unchanged own prior complete author reading reused, with current byte/copy check; no new whole reread')
        if p.suffix=='.py': scope='inert current bytes only; own historical author-helper reading is not current execution or a new helper reading'
        category='unchanged original candidate copy; author personal scope'
    elif p.suffix=='.py':
        scope='inert byte and metadata identity only; not newly claimed as complete helper-code reading'
        category='received review helper, not a mathematical source'
    else:
        scope=review_full[rel]
        category='new complete review reception according to precise scope'
    scope_records.append({'path':str(p),'identity':identity(p),'category':category,'author_actual_current_reading':scope,
                          'other_actor_reading_inherited':False,'received_helper_execution':False})
assert len(scope_records)==36
prep_records=[]
prep_full={'preparation.md','resumption-and-final-scope.md','execution-and-contact.md','final-readback.md',
           'opening-contact.json','pause-for-lts-author-response.json','resume-after-lts-author-response.json'}
for p in sorted(PREP.rglob('*')):
    if not p.is_file():continue
    rel=str(p.relative_to(PREP))
    if rel in prep_full: scope='complete current text/JSON read; it records the reviewer actor, not my execution'
    elif rel=='source-reading-coverage.json':scope='all19 records with nested joins and all other fields; structured groups1–5,6–10,11–15,16–19'
    elif rel=='preparation-freeze.json':scope='all nonbinding headers and direct71-binding/exact20-file verification; no full deep ancestor reading'
    elif rel.startswith('sources/') or rel=='received-old-source-locators.json':scope='exact previously personally read old QPF/locator bytes; current metadata verification only'
    elif p.suffix=='.py':scope='inert byte/metadata identity only; no received execution or new full helper read'
    else:scope='byte/identity authority only; selected nested evidence is read through the complete preparation source scope; no whole raw-body reading claim'
    prep_records.append({'path':str(p),'identity':identity(p),'author_actual_current_reading':scope,
                         'other_actor_reading_inherited':False})
assert len(prep_records)==20
obj=read(REVIEW/'source-and-object-coverage.json')
old=[]
for e in obj['old_sources']:
    old.append({'label':e['label'],'path':e['path'],'identity':e['identity'],
                'author_personal_full_reading_anchor':str(AUTHOR/'source-preparation/source-scope.json'),
                'author_prior_full_reading_retained':True,'new_whole_body_reread_in_this_response':False,
                'reviewer_scope_read_as_another_actor_record':True,'new_source_vote':False})
scope={'actor':'/root/source_response_route','recorded_utc':stamp,'review_resident_records':scope_records,
       'independent_preparation_resident_records':prep_records,'own_old_source_records':old,
       'own_author_source_scope_identity':identity(AUTHOR/'source-preparation/source-scope.json'),
       'roles':{'PCR_author':'/root/source_response_route','PCR_one_independent_reviewer':'/root/main_frontier_audit',
                'root':'coordination, actual separate intake and sole publication; no PCR proof step or new vote',
                'author_old_QPF_PPD_ACW_review_roles':'historical only; no PCR independent vote'},
       'copy_path_reading_precision':'Complete current author readings were displayed from the original qpf-geometric-response-route paths. The received-candidate copy records transfer those scopes only through the independently verified exact byte equality. No second display of each copy file is claimed.',
       'new_source_primary_repository_acquisitions':0,'mathematical_programs':0,'received_helper_execution':0,
       'current_display_clips_recovered':1,'current_failed_shell_UV':0,'draft_inline_delimiter_correction_before_freeze':True,
       'author_acceptance':'one complete scoped PASS accepted after full reading','original_problem':'OPEN'}
p=OUT/'reception-scope.json';assert not p.exists();p.write_text(json.dumps(scope,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'recorded_utc':stamp,'coverage':identity(OUT/'author-response-coverage.json'),
                  'scope':identity(OUT/'reception-scope.json'),'records':[27,10,10,36,20,19]},indent=2))
