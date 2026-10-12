"""Self-authored WPV old-source preparation metadata; no mathematical execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

WORK = Path('/workspace/scratch/028fc82c1e64')
BASE = WORK / 'oct11-main-frontier-audit/wpv-review-preparation'
BFV = WORK / 'oct11-selected-spin-route/next-boundary-pair-mass-budget'
BCR = WORK / 'oct11-main-frontier-audit/bcr-review'
PRIOR = WORK / 'oct11-main-frontier-audit/bcr-review-preparation'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def ident(path):
    p = Path(path)
    assert p.is_file() and not p.is_symlink()
    raw = p.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}


def check(path, expected):
    actual = ident(path)
    assert all(k in expected and expected[k] == actual[k] for k in KEYS), str(path)
    return actual


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_new(name, obj):
    with (BASE / name).open('x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def frozen_rows(path):
    d = load(path)
    key = next(k for k in ('bound_objects', 'bound_files') if isinstance(d.get(k), list))
    rows = {}
    for r in d[key]:
        p = Path(r['path'])
        if not p.is_absolute():
            p = Path(path).parent / p
        rows[str(p.resolve())] = r
    return rows


def resolved_prior_path(path):
    p = Path(path)
    return p if p.is_absolute() else PRIOR / p


assert not (BASE / 'freeze.json').exists()
assert not (BASE / 'source-intake.json').exists()
received = BASE / 'received-bfv'
assert not received.exists()
started = datetime.now(timezone.utc).isoformat()
bf = load(BFV / 'bfv-freeze.json')
assert ident(BFV / 'bfv-freeze.json')['sha256'] == '3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16'
assert bf['bound_count'] == len(bf['bound_objects']) == 46
assert bf['main']['sha256'] == 'e394f66cf222b9e40353c3b31c33a00aa93919d8fd3831e4824eec23407e25c6'
for r in bf['bound_objects']:
    check(BFV / r['path'], r)
expected_files = {str(BFV / r['path']) for r in bf['bound_objects']} | {str(BFV / 'bfv-freeze.json')}
assert {str(p) for p in BFV.rglob('*') if p.is_file()} == expected_files

integrity = load(BFV / 'old-object-integrity.json')
old_headers = []
old_row_maps = {}
for r in integrity['records']:
    fp = Path(r['freeze_path'])
    check(fp, r['freeze_identity'])
    old_row_maps[str(fp)] = frozen_rows(fp)
    old_headers.append({'path': str(fp), 'identity': r['freeze_identity'],
                        'author_bound_count': r['bound_count'], 'current_identity_differences': 0,
                        'old_bound_bodies_reexecuted_by_this_preparer': False})
assert len(old_headers) == 8

bc = load(BCR / 'source-object-coverage.json')
pr = load(PRIOR / 'source-reading-coverage.json')
prior_index = {}
for collection in ('prior_same_person_source_reuse', 'new_complete_mathematical_sources', 'new_complete_role_request_readback_sources'):
    for r in pr[collection]:
        prior_index[r['identity']['sha256']] = {
            'evidence': str(PRIOR / 'source-reading-coverage.json'), 'collection': collection,
            'record_id_or_path': r.get('id', r['path']), 'body_path': str(resolved_prior_path(r['path'])),
            'identity': r['identity'], 'scope': r['scope'],
            'prior_complete': bool(r.get('same_person_prior_complete', r.get('current_first_personal_complete', False))),
            'old_actual_ranges_if_explicit': r.get('actual_complete_ranges', []),
            'fixed_locator': r.get('fixed_source', r.get('locator')),
            'all_current_or_this_phase_words_in_cited_record_refer_to_its_historical_stage': True}
for r in bc['author_source_records']:
    prior_index[r['identity']['sha256']] = {
        'evidence': str(BCR / 'source-object-coverage.json'), 'collection': 'author_source_records',
        'record_id_or_path': r['candidate_source_path'], 'body_path': r['candidate_source_path'],
        'identity': r['identity'], 'scope': r['actual_scope'],
        'prior_complete': bool(r['mathematical_body']) or not r['candidate_source_path'].endswith('.json'),
        'proof_or_role_contract': r['adopted_contract_or_role'],
        'historical_prior_evidence': r['same_person_prior_evidence']}
for r in bc['candidate_top_objects']:
    prior_index[r['identity']['sha256']] = {
        'evidence': str(BCR / 'source-object-coverage.json'), 'collection': 'candidate_top_objects',
        'record_id_or_path': r['original_path'], 'body_path': r['retained_path'],
        'identity': r['identity'], 'scope': r['scope'],
        'prior_complete': Path(r['original_path']).suffix == '.md'}
for name in ('source-reading-and-scope.md', 'contact-and-execution.md', 'final-readback.md'):
    p = WORK / 'oct11-main-frontier-audit/rpf-review' / name
    prior_index[ident(p)['sha256']] = {
        'evidence': str(WORK / 'oct11-main-frontier-audit/rpf-review/review-freeze.json'),
        'collection': 'own complete RPF review frozen resident record', 'record_id_or_path': name,
        'body_path': str(p), 'identity': ident(p), 'prior_complete': True,
        'scope': 'Own previously authored and fully read final RPF role/execution/source/readback record; no new proof or vote.'}

manifest = load(BFV / 'source-manifest.json')
math_names = {'cfk-main.md','cfk-review.md','sp-main.md','sp-review.md','gm-main.md','gm-review.md',
              'ppd-main.md','ppd-review.md','lh-main.md','lh-review.md','irm-main.md','irm-review.md',
              'ccs-main.md','ccs-review.md','rpf-main.md','rpf-review.md','bcr-main.md','fnc-main.md',
              'hv-main.md','hv-review.md'}
focused = {'ccs-main.md': [[115, 179]], 'cfk-main.md': [[72, 165]]}
sources = []
external = []
for i, r in enumerate(manifest['records'], 1):
    p, origin = BFV / r['copied_path'], Path(r['original_readonly_path'])
    check(p, r['identity'])
    check(origin, r['identity'])
    assert p.read_bytes() == origin.read_bytes()
    fp = Path(r['checked_original_binding']['freeze'])
    assert str(fp) in old_row_maps
    check(origin, r['checked_original_binding']['identity'])
    if origin == fp:
        binding_kind = 'Original source is the separately checked freeze itself; no self-bound row is asserted.'
    else:
        row = old_row_maps[str(fp)][str(origin.resolve())]
        assert all(row[k] == r['identity'][k] for k in KEYS)
        binding_kind = 'Exact source path and all six identity fields occur in the indicated original freeze row.'
    prior = prior_index.get(r['identity']['sha256'])
    is_math = p.name in math_names
    if is_math:
        assert prior and prior['prior_complete'], ('missing personal complete math reading', p.name)
    if prior:
        check(prior['body_path'], r['identity'])
    locators = []
    for v in r.get('inherited_fixed_source_locators', []):
        z = {k: v[k] for k in ('repository_ref','repository_path','ref','path','url','git_blob','expected_tree_blob','returned_sha') if k in v}
        if z and z not in locators:
            locators.append(z)
    source = {'record': i, 'path': str(p), 'origin': str(origin), 'identity': r['identity'],
              'original_freeze': str(fp), 'binding_kind': binding_kind,
              'current_origin_copy_prior_identity_differences': 0,
              'mathematical_body': is_math, 'same_person_complete_prior': bool(prior and prior['prior_complete']),
              'same_person_evidence': prior,
              'current_full_body_read': False, 'current_selected_complete_ranges': focused.get(p.name, []),
              'current_scope': 'Prior complete mathematical body and full review reused; only explicitly listed ranges redisplayed.' if is_math else 'Role/instruction/provenance metadata only, with precise prior personal reading if recorded; no theorem or new vote.',
              'projected_unique_fixed_locators_read': locators,
              'inherited_locator_record_count_not_all_raw_fields_claimed': len(r.get('inherited_fixed_source_locators', [])),
              'wrapper_is_not_a_semantic_body': True, 'new_GET': 0, 'new_BFV_or_WPV_review_vote': 0}
    sources.append(source)
    external.append({'path': str(p), 'identity': r['identity'], 'category': 'BFV declared immutable old-source copy',
                     'scope': source['current_scope']})
assert len(sources) == 37 and sum(r['mathematical_body'] for r in sources) == 20

extra_ids = ['OC-main','CD-main','CD-review','IH-main','NFK-main','NFK-review','SSG-main','SSG-review',
             'SSG-role-ledger','MPC-main','MPC-review','SG-main','SG-review','FCC-main','FCC-own-review','CMS-main','CMS-review']
pr_by_id = {r['id']: r for r in pr['prior_same_person_source_reuse']}
extra = []
for name in extra_ids:
    r = pr_by_id[name]
    assert r['same_person_prior_complete']
    p = resolved_prior_path(r['path'])
    check(p, r['identity'])
    scope = r['scope'] if name != 'SSG-role-ledger' else 'Exact SSG author role/source ledger only; not a mathematical theorem or new review vote.'
    item = {'id': name, 'path': str(p), 'identity': r['identity'], 'scope': scope,
            'mathematical_body': name != 'SSG-role-ledger', 'same_person_prior_complete': True,
            'current_body_reread': False, 'current_body_ranges': [],
            'evidence': str(PRIOR / 'source-reading-coverage.json'), 'evidence_record_id': name,
            'fixed_locator': r.get('locator'), 'historical_provenance_wording_not_new_GET': True,
            'new_BFV_or_WPV_vote': 0, 'other_actor_reading_inherited': False}
    extra.append(item)
    external.append({'path': str(p), 'identity': r['identity'], 'category': 'same-person original pool and completion background', 'scope': scope})

evidence_paths = [BCR / name for name in ('review-freeze.json','complete-independent-review.md','source-reading-and-scope.md',
    'contact-and-execution.md','formula-and-request-coverage.json','source-object-coverage.json','final-readback.md',
    'late-fnc-review-reception.json','late-fnc-author-acceptance-reception.json')]
evidence_paths += [PRIOR / name for name in ('freeze.json','source-reading-coverage.json','source-intake.json','post-intake-rpf-author-acceptance.json')]
evidence_paths += [WORK / 'oct11-main-frontier-audit/rpf-review' / name for name in ('review-freeze.json','source-reading-and-scope.md','contact-and-execution.md','final-readback.md')]
evidence_paths += [BCR / 'post-intake-fnc-review' / name for name in ('complete-independent-review.md','source-reading-and-scope.md','contact-and-execution.md','final-readback.md','review-freeze.json')]
evidence_paths += [BCR / 'post-intake-fnc-author-acceptance' / name for name in ('selected-author-acceptance.md','author-reading-and-execution.md','acceptance-freeze.json')]
evidence = []
for p in evidence_paths:
    item = {'path': str(p), 'identity': ident(p),
            'scope': 'Exact immutable personal earlier review/source reception evidence; retain its full versus selected metadata reading scope. No current raw reread or nested child verification inherited.'}
    evidence.append(item)
    external.append({**item, 'category': 'same-person immutable source/role/reading evidence'})
assert ident(BCR / 'review-freeze.json')['sha256'] == '453fd3167065a855556b2b279ca4c39b6513b260b115df69fb92815a0df020e8'
assert ident(PRIOR / 'freeze.json')['sha256'] == '2890c2aa1300ee430d8b08c34fd4e6b8f379a435a2ad27a7556ad90914f1bb0b'
assert len({r['path'] for r in external}) == len(external)

received.mkdir()
retained = []
for p in sorted(BFV.iterdir()):
    if p.is_file():
        dest = received / p.name
        with dest.open('xb') as f:
            f.write(p.read_bytes())
        assert dest.read_bytes() == p.read_bytes()
        retained.append({'original': str(p), 'retained': str(dest), 'identity': ident(dest), 'differences': 0})
assert len(retained) == 10

completed = datetime.now(timezone.utc).isoformat()
intake = {'kind': 'WPV old-source BFV author package intake, no new candidate or review verdict',
          'preparer': '/root/main_frontier_audit', 'started_utc': started, 'completed_utc': completed,
          'BFV_main_identity': ident(BFV / bf['main']['path']), 'BFV_freeze_identity': ident(BFV / 'bfv-freeze.json'),
          'BFV_bound_checked': 46, 'BFV_fileset_with_freeze_checked': 47,
          'source_origin_copy_and_explicit_old_binding_checks': 37, 'old_freeze_header_identities_checked': old_headers,
          'old314_nested_body_checks_reexecuted': False,
          'old_integrity_semantic_read_scope': 'All nonrepeated headers and eight packet headers. The first packet37 metadata rows were incidentally displayed in full; remaining277 rows not claimed as semantically read or body-verified.',
          'retained_top_count': 10, 'retained_top': retained,
          'BFV_actual_complete_main_ranges': [[1,115],[116,230],[231,343]],
          'BFV_actual_full_prose_LF': {'roles':53,'request':23,'execution':17,'author_readback':11,'opening':19},
          'BFV_freeze_semantic_read': 'All headers and all46 bound rows structurally displayed/read; main24 tags and ten requests read.',
          'BFV_manifest_semantic_read': 'All headers and all37 core records incl original/copy identity, checked binding and semantic scope. Unique direct locator fields projected; repeated locator ancestry fields not all raw-read.',
          'received_BFV_helper_scope': '269LF bytes identity only; text not semantically read; never executed/imported/sourced.',
          'same_person_BFV_old_math_count': 20, 'same_person_BFV_old_math_LF': sum(r['identity']['LF'] for r in sources if r['mathematical_body']),
          'focused_old_body_reread_LF': 159, 'new_complete_math_body': 'BFV343 only',
          'BFV_review_status_at_current_preparation': 'Independent review reportedly running; no final review delivered to this preparer.',
          'BCR_FNC_historical_pending_preserved': True, 'WPV_candidate_access': False, 'topic_known_not_blind': True,
          'new_BFV_review_vote': 0, 'new_WPV_review_vote': 0,
          'current_command_failures': 0, 'current_display_clipping': 0,
          'new_primary_or_repository_GET': 0, 'remote_writes': 0, 'mathematical_programs': 0,
          'received_helper_execution_import_source': 0, 'old_objects_written': 0,
          'differences': 0, 'original_problem': 'OPEN'}
coverage = {'kind': 'WPV candidate-before-reading personal source coverage', 'preparer': '/root/main_frontier_audit',
            'recorded_utc': completed, 'new_BFV_full_main_LF': 343, 'new_BFV_formula_count_read_for_source_understanding':24,
            'new_BFV_request_groups_read_for_scope':10, 'new_review_verdict':None,
            'BFV_source_records': sources, 'BFV_source_record_count':37,
            'additional_original_pool_sources': extra, 'additional_source_count':len(extra),
            'own_frozen_evidence': evidence, 'own_frozen_evidence_count':len(evidence),
            'BFV_author_helper_read_scope':'Bytes only; no execution/import/source.',
            'current_selected_old_source_LF':159,
            'same_person_complete_prior_does_not_mean_new_full_reread':True,
            'old_review_votes_not_transferred':True,'BFV_independent_review_not_yet_received':True,
            'WPV_directory_main_formulas_roles_request_read':False,'WPV_new_vote':0,'BFV_new_vote':0,
            'full_K_and_two_original_priors_required':True,'original_Gaussian_profile_and_all_real_order_required':True,
            'metadata_wrappers_not_proof_bodies':True,'deep_primary_or_old314_checks_not_inherited':True,
            'new_GET':0,'received_helpers_executed':0,'mathematical_programs':0,'remote_writes':0,
            'original_problem':'OPEN'}
write_new('source-intake.json', intake)
write_new('source-reading-coverage.json', coverage)
write_new('external-source-bindings.json', {'kind':'Explicit immutable references for WPV old-source preparation','created_utc':completed,
          'count':len(external),'paths_are_absolute':True,'objects':external,'no_nested_child_body_reexecution_claim':True})
print(json.dumps({'completed_utc':completed,'BFV_bound':46,'BFV_fileset':47,'source_pairs':37,'old_freeze_identities':8,
                  'retained_top':10,'old_math_count':20,'old_math_LF':intake['same_person_BFV_old_math_LF'],
                  'extra_source_count':len(extra),'own_evidence':len(evidence),'external_bindings':len(external),
                  'differences':0,'WPV_access':False,'new_review_votes':0},ensure_ascii=False))
