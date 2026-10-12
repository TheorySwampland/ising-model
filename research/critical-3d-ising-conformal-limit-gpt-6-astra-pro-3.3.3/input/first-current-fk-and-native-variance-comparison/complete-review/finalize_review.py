"""Own FNC review byte validation and freeze; no received code or mathematical program.

Run validate only after actual semantic readback, then write/read final-readback.md,
and run freeze. Existing outputs are never overwritten.
"""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-hv-weighted-variance-response')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review-preparation')
RPF_REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rpf-review')
RPF_ACCEPT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rpf-review-author-acceptance')
KEYS = ('bytes','LF','CR','final_LF','sha256','git_blob')


def read(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    assert path.name not in {'AGENTS2.md','retained-gram-response.md','retained-gram-response-review.md'}
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def ident(data):
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
            'final_LF':data.endswith(b'\n'),'sha256':sha256(data).hexdigest(),
            'git_blob':sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def check(path, expected):
    actual = ident(read(path))
    assert all(actual[k] == expected[k] for k in KEYS), str(path)
    return actual


def load(path):
    return json.loads(read(path))


def write(name, value):
    path = BASE / name
    assert not path.exists()
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')


def check_manifest(path, key, expected_count, expected_sha):
    data = read(path)
    assert sha256(data).hexdigest() == expected_sha
    manifest = json.loads(data)
    assert len(manifest[key]) == expected_count
    for row in manifest[key]:
        source = Path(row['path'])
        if not source.is_absolute():
            assert '..' not in source.parts
            source = path.parent / source
        check(source,row)
    return {'path':str(path),'identity':ident(data),'bound_key':key,
            'bound_checked':expected_count,'differences':[]}


mode = sys.argv[1]
assert mode in {'validate','freeze'}
assert not (BASE / 'review-freeze.json').exists()
scope = load(BASE / 'final-source-object-coverage.json')
formula = load(BASE / 'formula-and-request-coverage.json')
earlier = load(BASE / 'independent-source-identity-check.json')

if mode == 'validate':
    assert not (BASE / 'final-verification.json').exists()
    assert len(scope['records']) == 116
    copies_checked = []
    for row in scope['records']:
        copy_data = read(BASE / row['retained_path'])
        check(BASE / row['retained_path'],row)
        assert copy_data == read(row['original_path']), row['retained_path']
        copies_checked.append(row['retained_path'])
    manifests = [
        check_manifest(AUTHOR/'fnc-freeze.json','bound_objects',32,'a28d7e3ed4529daed9501e030d50216c6b850642803e66d0cdc408730edbcddb'),
        check_manifest(PREP/'preparation-freeze.json','bound_files',161,'027ef3a589aea66cdaf935afc9157ce462aa746297561521c4a3f219595294b4'),
        check_manifest(RPF_REVIEW/'review-freeze.json','bound_files',62,'787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32'),
        check_manifest(RPF_ACCEPT/'acceptance-freeze.json','bound_objects',13,'403c23c25930216f14596ab9999b7da2b7c27b5b76b6634cdbe1cd479fa92469'),
    ]
    old = []
    for manifest in earlier['old_manifest_checks']:
        check(manifest['path'],manifest['identity'])
        original_manifest = load(manifest['path'])
        assert len(original_manifest[manifest['bound_key']]) == manifest['bound_checked']
        for row in manifest['members']:
            check(row['path'],row)
        old.append({key:manifest[key] for key in ('path','identity','bound_key','bound_checked','differences')})
    assert sum(row['bound_checked'] for row in old) == 45
    source_checks = []
    for row in earlier['source_original_relationships']:
        actual = check(row['original_path'],row['identity'])
        assert read(row['original_path']) == read(AUTHOR/row['author_relative_path']) == read(BASE/row['reviewer_copy'])
        source_checks.append({'original_path':row['original_path'],'author_relative_path':row['author_relative_path'],
                              'reviewer_copy':row['reviewer_copy'],'sha256':actual['sha256']})
    assert len(source_checks) == 23
    body = []
    for row in formula['continuous_whole_body_and_unnumbered_groups']:
        lo,hi = row['whole_body_LF']
        body.extend(range(lo,hi+1))
    assert body == list(range(1,337))
    assert [row['formula'] for row in formula['formulas']] == [f'FNC{i}' for i in range(1,20)]
    assert [row['group'] for row in formula['request_groups']] == list(range(1,11))
    assert len(formula['continuous_whole_body_and_unnumbered_groups']) == 22
    own_core = []
    for name in ('complete-independent-review.md','source-reading-and-scope.md','contact-and-execution.md',
                 'formula-and-request-coverage.json','final-source-object-coverage.json'):
        own_core.append({'path':name,**ident(read(BASE/name))})
    report = load(BASE/'late-rpf-review-intake.json')
    acceptance = load(BASE/'late-rpf-author-acceptance-intake.json')
    result = {
        'kind':'FNC-v1 actual final prefreeze byte verification after complete semantic review/readback',
        'reviewer':'/root/source_response_route','checked_utc':datetime.now(timezone.utc).isoformat(),
        'own_uv_invocations_through_this_validation':7,'own_metadata_nonzero_exits':1,
        'display_clipping_episodes':2,'adopted_semantic_gaps_unresolved':[],
        'retained_original_copy_pairs_checked':116,'retained_copy_paths':copies_checked,
        'major_manifests_checked':manifests,'author_ancestor_manifests_checked':old,
        'author_ancestor_bound_total_freshly_rechecked':45,'author_source_original_copy_relationships_checked':source_checks,
        'late_acceptance_existing_aliases_checked_via_original_bound_and_retained_copy':9,
        'RPF_reviewer_or_acceptor_deep_checks_inherited':False,
        'formula_metadata':{'formulas':19,'continuous_whole_body_groups':22,'request_groups':10,'exact_continuous_LF':336},
        'own_core_file_identities_after_readback':own_core,
        'actual_semantic_readback':{
            'current_report':'Entire155 LF read by cat.',
            'current_source_prose':'Entire79 LF read by cat.',
            'current_execution':'Original whole50 LF read, then final34-52 LF reread after factual metadata-scope clarification; all final52 LF covered.',
            'formula_coverage':'Entire754 LF,1-377/378-754; every field actually read.',
            'final_source_coverage':'Entire2892 LF read in six contiguous482-line blocks; after two metadata-only classification edits, both complete changed records reread by jq. All116 records and every nested field/headers/tails covered.',
            'candidate':'Entire336 LF twice,64roles/23request/11readback repeated whole; all466 source and926 integrity and old15/61/51 current whole read.',
            'late_RPF_review':'Entire200/93/49/40/894/1863/17/53/257/636;reception explicit selected fields only.',
            'late_RPF_acceptance':'15/159/154 full;5856-LF identity explicit selected fields/headers only.',
            'PPD_acceptance_integrity':'1335-LF object not claimed full; exact nonrepeated fields/headers only.',
        },
        'old_stage_pending_states_preserved':True,
        'late_RPF_review_received_utc':report['recorded_utc'],
        'late_RPF_acceptance_received_utc':acceptance['recorded_utc'],
        'source_coverage_two_metadata_only_aliases_corrected_before_freeze':True,
        'candidate_or_old_frozen_objects_modified':False,
        'received_helpers_executed_imported_or_sourced':0,'mathematical_programs':0,
        'new_repository_or_primary_GET':0,'remote_writes':0,
        'metadata_verification_is_not_mathematical_proof':True,
        'verdict':'PASS within stated scope','mandatory_corrections':[],'blockers':[],'unresolved_math_objections':[],
        'new_FNC_complete_nonauthor_votes':1,'new_ancestor_votes':0,'original_problem':'OPEN',
        'differences':[],
    }
    write('final-verification.json',result)
    print(json.dumps({'checked_utc':result['checked_utc'],'copies':116,'author_bound':32,'own_prep_bound':161,
                      'late_RPF_bound':62,'late_acceptance_bound':13,'old_author_bound':45,'source_relationships':23,
                      'verification_identity':ident(read(BASE/'final-verification.json')),'core':own_core,'differences':[]},ensure_ascii=False))
else:
    validation = load(BASE/'final-verification.json')
    assert (BASE/'final-readback.md').is_file()
    for row in validation['own_core_file_identities_after_readback']:
        check(BASE/row['path'],row)
    for row in scope['records']:
        check(BASE/row['retained_path'],row)
        assert read(BASE/row['retained_path']) == read(row['original_path'])
    files = sorted(path for path in BASE.rglob('*') if path.is_file())
    assert not any(path.is_symlink() for path in files)
    entries = [{'path':str(path.relative_to(BASE)),**ident(read(path))} for path in files]
    freeze = {
        'kind':'FNC-v1 one complete independent nonauthor review freeze',
        'reviewer':'/root/source_response_route','candidate_author':'/root/selected_spin_route',
        'frozen_utc':datetime.now(timezone.utc).isoformat(),
        'verdict':'PASS within stated scope','mandatory_corrections':[],'blockers':[],'unresolved_math_objections':[],
        'new_FNC_complete_nonauthor_votes':1,'new_ancestor_review_votes':0,
        'root_role':'Coordinator and sole remote publisher; no new FNC proof step or independent review vote.',
        'reviewer_candidate_repair_or_proof_coauthorship':False,
        'main':{'path':'received/first-current-fk-completion-and-native-variance-comparison.md',**ident(read(BASE/'received/first-current-fk-completion-and-native-variance-comparison.md'))},
        'author_freeze':{'path':'received/fnc-freeze.json',**ident(read(BASE/'received/fnc-freeze.json'))},
        'own_prior_preparation_freeze':{'path':'prior-preparation/preparation-freeze.json',**ident(read(BASE/'prior-preparation/preparation-freeze.json'))},
        'complete_review':{'path':'complete-independent-review.md',**ident(read(BASE/'complete-independent-review.md'))},
        'actual_final_readback':{'path':'final-readback.md',**ident(read(BASE/'final-readback.md'))},
        'actual_final_verification':{'path':'final-verification.json',**ident(read(BASE/'final-verification.json'))},
        'formula_count':19,'whole_main_LF':336,'continuous_whole_body_and_unnumbered_groups':22,'complete_request_groups':10,
        'retained_original_copy_objects':116,'author_objects_including_freeze':33,
        'final_validation_counts':{'author_bound':32,'own_prep_bound':161,'late_RPF_review_bound':62,'late_RPF_acceptance_bound':13,'old_author_four_manifest_bound':45,'source_original_copy_relationships':23},
        'late_RPF_review_and_acceptance_are_sources_not_new_FNC_votes':True,
        'RPF_formation_prep_and_initial_review_pending_history_preserved':True,
        'full_initial_and_final_source_object_scope':True,
        'received_helpers_executed_imported_or_sourced':0,'mathematical_programs':0,
        'own_uv_invocations_through_freeze':8,'own_metadata_nonzero_exit':1,'current_display_clipping_episodes':2,
        'unrecovered_adopted_semantic_gaps':[],
        'new_repository_or_primary_GET':0,'remote_writes':0,'old_frozen_objects_modified':False,
        'RG_indirect_summary_formula_contact_preserved':True,'RG_direct_original_body_read_hash_copy_or_adoption':False,
        'BCR_name_pending_label_only_contact_in_late_acceptance':True,'BCR_body_formula_hash_copy_adoption':False,
        'HV_current733_and_review430_read_prior':True,'HV_old719_direct_get_or_diff':False,
        'original_problem':'OPEN',
        'unpaid':['positive actual selected comparison-cost-plus-gain average','positive fixed-mass IRM J','native surplus and original conformal limit'],
        'bound_count':len(entries),'bound_files':entries,
    }
    write('review-freeze.json',freeze)
    # Actual byte readback after freeze creation; no file is changed here.
    frozen = load(BASE/'review-freeze.json')
    for row in frozen['bound_files']:
        check(BASE/row['path'],row)
    actual_set = {str(p.relative_to(BASE)) for p in BASE.rglob('*') if p.is_file()}
    assert actual_set == {r['path'] for r in frozen['bound_files']} | {'review-freeze.json'}
    print(json.dumps({'frozen_utc':frozen['frozen_utc'],'bound_count':len(entries),'files_with_freeze':len(actual_set),
                      'freeze_identity':ident(read(BASE/'review-freeze.json')),'review':frozen['complete_review'],
                      'postfreeze_actual_readback_differences':0,'actual_file_set_difference':0,
                      'mathematical_programs':0,'received_helper_execution':0,'original_problem':'OPEN'},ensure_ascii=False))
