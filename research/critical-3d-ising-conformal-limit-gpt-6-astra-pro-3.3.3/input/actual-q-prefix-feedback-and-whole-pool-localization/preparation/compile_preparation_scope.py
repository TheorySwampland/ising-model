"""Self-written QPF UV metadata ordinal 4; identities and exact scope, not mathematics."""
from pathlib import Path
import datetime
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route')
HERE = BASE / 'qpf-review-preparation'

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def walk(obj, pointer=''):
    if isinstance(obj, dict):
        yield pointer, obj
        for key, value in obj.items():
            yield from walk(value, pointer + '/' + str(key).replace('~', '~0').replace('/', '~1'))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            yield from walk(value, pointer + '/' + str(index))

def sha(obj):
    if not isinstance(obj, dict):
        return None
    return obj.get('sha256') or (obj.get('identity', {}).get('sha256') if isinstance(obj.get('identity'), dict) else None)

def same_fields(obj, expected):
    raw = obj.get('identity') if isinstance(obj.get('identity'), dict) else obj
    return {key: raw[key] == expected[key] for key in expected if key in raw}

intake = json.loads((HERE / 'initial-intake.json').read_text())
projection = json.loads((HERE / 'prior-reading-projection.json').read_text())
prior = {row['source_index']: row for row in projection['records']}
by_index = {row['index']: row for row in intake['rows']}
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
anchor_checks = []
freeze_data = []
for row in projection['old_anchors']:
    path, freeze = Path(row['path']), Path(row['own_freeze_path'])
    assert identity(path) == row['identity']
    assert identity(freeze) == row['own_freeze_identity']
    obj = json.loads(freeze.read_text())
    freeze_data.append((freeze, obj))
    matches = [(pointer, item) for pointer, item in walk(obj)
               if sha(item) == row['identity']['sha256'] and not pointer.endswith('/identity')]
    assert matches
    for _, item in matches:
        assert all(same_fields(item, row['identity']).values())
    anchor_checks.append({'anchor_path': str(path), 'anchor_identity': row['identity'],
                          'freeze_path': str(freeze), 'freeze_identity': row['own_freeze_identity'],
                          'precise_member_pointers': [pointer for pointer, _ in matches],
                          'direct_member_fields_match': True,
                          'all_other_old_freeze_members_not_revalidated': True})

prior_body_checks = []
for index, row in prior.items():
    expected = by_index[index]['identity']
    selected = row['selected_same_reader_record']
    fields = same_fields(selected['exact_record'], expected)
    assert all(fields.values()) and all(key in fields for key in ['bytes', 'LF', 'sha256', 'git_blob'])
    anchor_raw = json.loads(Path(selected['anchor_path']).read_text())
    got = anchor_raw
    for token in selected['json_pointer'].split('/')[1:]:
        token = token.replace('~1', '/').replace('~0', '~')
        got = got[int(token)] if isinstance(got, list) else got[token]
    assert got == selected['exact_record']
    found = None
    for freeze, raw in freeze_data:
        for pointer, item in walk(raw):
            if sha(item) != expected['sha256'] or not isinstance(item.get('path'), str):
                continue
            path = Path(item['path'])
            if not path.is_absolute():
                path = freeze.parent / path
            if not path.is_relative_to(BASE) or not path.is_file():
                continue
            assert identity(path) == expected
            found = {'path': str(path), 'identity': expected,
                     'freeze_path': str(freeze), 'member_pointer': pointer,
                     'current_reading': 'metadata identity only; earlier complete reading is established by the selected personal scope record'}
            break
        if found:
            break
    prior_body_checks.append({'source_index': index, 'all_existing_identity_fields_match': fields,
                              'selected_record_exactly_equals_original_json_pointer': True,
                              'own_prior_body_recheck': found})

ranges = {
  1: [[1,234]], 2: [[1,222]], 3: [[1,152]], 4: [[1,283]], 5: [[1,93]], 6: [[1,87]],
  7: [[1,240],[241,480],[481,709]], 8: [[1,305],[306,610],[611,914]],
  9: [[1,200],[201,381]], 10: [[1,327],[328,654],[655,981]],
  11: [[1,256],[257,512]], 12: [[1,206],[207,412],[413,618]],
  13: [[1,173]], 14: [[1,159]], 15: [[1,190],[191,380]], 16: [[1,220],[221,435]],
  17: [[1,181],[330,350]], 18: [[1,24]], 19: [[18,141]], 20: [], 21: [[1,36]],
  22: [[1,65],[150,180]], 23: [], 24: [[1,46]], 25: [[1,90]], 26: [[1,20]],
  27: [], 28: [], 29: [[1,73]], 30: [[53,97],[150,240]], 31: [], 32: [], 33: [],
  34: [[1,137],[138,229]], 35: []
}
groups = {
  'MH': ([7,8], 'Historical variance_loss main author and gram_response complete reviewer; current main914 differs in identity from review-bound old876. No new vote.', 'MH current main and complete old review'),
  'NI': ([9,10], 'Historical audit_scale proof author and audit_base complete reviewer; no inherited HC authorship or primary reading.', 'NI main and complete review'),
  'PT': ([11,15], 'Historical audit_scale proof author and audit_response complete reviewer; topic/PT26 request distinct from proof authorship.', 'PT/PV exponential localization main and complete review'),
  'CM': ([4,14], 'Historical audit_scale author and historical Lacia/root reviewer; later finite epsilon variant explicitly separate from main.', 'CM cavity-mean obstruction main and review'),
  'RT': ([12,16], 'Historical audit_scale author and audit_response reviewer; current618 exact review435, old599 amendment history not independently diffed here.', 'RT final current main and complete review'),
  'peer-ledger-report': ([1,2,3,5,6,13], 'Historical B16/B17 formation and ledgers; B17 Lacia/audit_report report-consistency vote is distinct from the RT mathematical vote.', 'Complete peer formation, source ledgers and the B17 report'),
  'CFK': ([17,18], 'Old peer336 current-FK source authorship; endpoint-bridge complete reviewer, including final canonical identity. Neither role is ours.', 'Current and physical-kernel law'),
  'SSG': ([19,20,21], 'Selected sole new-proof author; root coordination, source_response_route one existing complete nonauthor review. Historical SCL credit retained.', 'Exact personal old reading, current targeted checks and source roles'),
  'PPD': ([22,23,24], 'Selected sole new-proof author; root coordination, source_response_route one existing complete nonauthor review; N1 remains nonblocking precision.', 'Real padding and original units'),
  'GM': ([25,26], 'Historical transport_review sole new-proof author and new_unit_intake complete reviewer; neither role is inherited by current actors.', 'Real padding and original units'),
  'RPF': ([27,28,29], 'Selected sole new-proof author; main_frontier_audit complete reviewer. Formation pending and later FNC-stage complete review contact are separate times.', 'Exact personal old reading, current targeted checks and source roles'),
  'BFV': ([30,31], 'Selected sole new-proof author; source_response_route one existing complete nonauthor review; WPV later root contribution is not retroactive.', 'Colored variance, full-pool response and remaining denominators'),
  'FCC': ([32,33], 'Selected author and main_frontier_audit complete reviewer. Pending-at-PPD-formation remains historical, later full review was read in our PPD preparation.', 'Real padding and original units'),
  'WPV': ([34,35], 'Root plus selected proof authors; main_frontier_audit complete nonauthor reviewer. We are an earlier EIV-context and ACW-preparation source reader, not WPV reviewer.', 'Colored variance, full-pool response and remaining denominators')
}
records = []
for index, row in by_index.items():
    assert identity(Path(row['authorized_original'])) == row['identity']
    assert identity(Path(row['own_copy'])) == row['identity']
    assert Path(row['authorized_original']).read_bytes() == Path(row['own_copy']).read_bytes()
    group, role, note = next((name, role, note) for name, (indices, role, note) in groups.items() if index in indices)
    if index <= 16:
        category = 'first_current_complete_old_source_read'
    elif index in [21,24,29]:
        category = 'own_prior_complete_with_current_complete_role_reread'
    elif ranges[index]:
        category = 'own_prior_complete_with_current_directed_reread'
    else:
        category = 'own_prior_complete_reused_without_current_body_reread'
    records.append({'index': index, 'group': group, 'authorized_original': row['authorized_original'],
                    'retained_copy': row['own_copy'], 'identity': row['identity'],
                    'original_and_retained_copy_bytes_match': True, 'category': category,
                    'reader': '/root/source_response_route', 'current_contiguous_display_ranges': ranges[index],
                    'current_whole_body_read': index <= 16 or index in [21,24,29],
                    'earlier_personal_whole_body_read': index >= 17,
                    'earlier_exact_record': None if index <= 16 else {
                        'projection_file': 'prior-reading-projection.json', 'source_index': index,
                        'anchor_path': prior[index]['selected_same_reader_record']['anchor_path'],
                        'json_pointer': prior[index]['selected_same_reader_record']['json_pointer'],
                        'all_selected_nested_fields_read_now': True},
                    'roles_and_vote_scope': role, 'substantive_reading_note_section': note,
                    'additional_current_navigation': 'Bounded header/tag/selected paragraph rg output; not a whole reread.' if index in [19,22,25,30,34] else None,
                    'fixed_remote_url_as_delivered_locator_only': row['fixed_remote_url'],
                    'authority_freeze_not_opened': row['authority_freeze_locator_only_not_traversed'],
                    'fresh_remote_GET_here': False, 'new_source_vote': 0,
                    'received_helper_execution_import_source': 0})

pairs = [('MH',8,7),('NI',10,9),('PT',11,15),('CM',4,14),('RT',12,16),
         ('B17-report',2,13),('CFK',17,18),('SSG',19,20),('PPD',22,23),
         ('GM',25,26),('RPF',27,28),('BFV',30,31),('FCC',32,33),('WPV',34,35)]
pair_rows = []
for name, main_index, review_index in pairs:
    main, review = by_index[main_index], by_index[review_index]
    text = Path(review['own_copy']).read_text()
    pair_rows.append({'source': name, 'main_index': main_index, 'review_index': review_index,
                      'main_identity': main['identity'], 'review_identity': review['identity'],
                      'current_main_sha256_literal_in_review_text': main['identity']['sha256'] in text,
                      'review_body_complete_personally_read_current_or_exact_own_prior': True,
                      'special_scope': 'Current MH914 completely read; review709 binds old876 SHA2561d7991b20cb543b5c60fc9b87f65d490e873ef8d22e06cb7efa646f60fda1294/blob1a9826ab4e4e3b6176db88bfb4d6853696000e15. Old876 not obtained/diffed; current status-only relation is the read author statement.' if name == 'MH'
                        else 'Current RT618 and exact435 review; initial599 and 19-line pre-vote change are reported history, not our independent old-body diff.' if name == 'RT'
                        else 'Entire report consistency review includes the separately reported postfreeze conditional completion corollary; no extra RT mathematical vote.' if name == 'B17-report'
                        else 'Existing main/full-review relationship only; no new vote or inheritance of deeper source checks.'})

ledger_relations = []
for ledger_index in [1,3]:
    ledger = json.loads(Path(by_index[ledger_index]['own_copy']).read_text())
    for index in range(1,17):
        if index == ledger_index:
            continue
        target = by_index[index]['identity']
        matches = [(pointer,item) for pointer,item in walk(ledger)
                   if sha(item) == target['sha256'] and not pointer.endswith('/identity')]
        for pointer, item in matches:
            checks = same_fields(item,target)
            assert all(checks.values())
            ledger_relations.append({'ledger_index': ledger_index, 'source_index': index,
                                     'json_pointer': pointer, 'existing_identity_fields_match': checks})

categories = {}
for row in records:
    categories[row['category']] = categories.get(row['category'],0) + 1
scope = {'kind': 'QPF before-candidate independent old-source final preparation scope',
         'actor': '/root/source_response_route', 'created_utc': now, 'own_current_UV_metadata_ordinal': 4,
         'source_count':35, 'source_LF_total':sum(row['identity']['LF'] for row in records),
         'first_current_complete_objects':16, 'first_current_complete_LF':sum(by_index[i]['identity']['LF'] for i in range(1,17)),
         'own_prior_complete_objects':19, 'own_prior_complete_LF':sum(by_index[i]['identity']['LF'] for i in range(17,36)),
         'category_counts':categories, 'records':records, 'main_and_complete_review_relationships':pair_rows,
         'source_identity_and_scope_checks': 'identity-verification.json',
         'projection_actual_readback': {'path':'prior-reading-projection.json','LF':1213,
                                      'ranges':[[1,300],[301,600],[601,900],[901,1213]],
                                      'all19_records_and_nested_fields':True,'all7_anchor_headers_and_member_records':True,
                                      'initial_pending_readback_string_in_projection_is_its_creation_stage_history':True},
         'contact': {'topic_blind':False,'QPF_main_opened':False,'QPF_formulas_received':False,
                     'QPF_roles_request_formation_opened':False,'QPF_new_freeze_opened':False,
                     'QPF_verdict':None,'QPF_review_votes':0,'QPF_proof_contributions':0,
                     'prior_A1_A3_own_authorship_unreviewed_disclosed_not_adopted':True,
                     'indirect_old_source_context_not_zero':True,
                     'no_new_prohibited_OV_MCE_MGC_RG_or_unhanded_candidate_directory_opening':True,
                     'other_actor_reading_or_checks_inherited':False},
         'limits_and_law_boundaries':'preparation.md and reading-notes.md',
         'execution_so_far':{'own_UV_metadata_successes':4,'own_UV_failures':0,'mathematical_programs':0,
                             'received_helpers_executed_imported_sourced':0,'new_remote_GET':0,
                             'remote_or_old_object_writes':0,'display_clippings':2,'display_clippings_recovered':2,
                             'operation_failures':0},
         'root_only_remote_publisher':True,'old_freezes_unchanged':True,'original_problem':'OPEN'}
verify = {'kind':'QPF old-source preparation precise direct identity checks; no all-ancestor validation',
          'actor':'/root/source_response_route','created_utc':now,'own_current_UV_metadata_ordinal':4,
          'source_original_copy_locator_triples':35,'all_source_triples_match':True,
          'own_anchor_and_freeze_checks':anchor_checks,
          'selected_personal_record_checks':prior_body_checks,
          'own_prior_body_found_and_rechecked':sum(row['own_prior_body_recheck'] is not None for row in prior_body_checks),
          'own_prior_body_missing_indices':[row['source_index'] for row in prior_body_checks if row['own_prior_body_recheck'] is None],
          'new_peer_ledger_direct_source_members':ledger_relations,
          'mismatches':[], 'semantic_reading_not_inferred_from_hashes':True,
          'authority_freeze_paths_from_QPF_locator_not_followed':True,
          'received_helpers_or_math_programs_run':0}
for filename, obj in [('source-scope.json',scope),('identity-verification.json',verify)]:
    path = HERE / filename
    assert not path.exists()
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'scope':identity(HERE/'source-scope.json'),'verification':identity(HERE/'identity-verification.json'),
                  'categories':categories,'new_complete_LF':scope['first_current_complete_LF'],
                  'prior_complete_LF':scope['own_prior_complete_LF'],'own_prior_body_checks':verify['own_prior_body_found_and_rechecked'],
                  'missing_indices':verify['own_prior_body_missing_indices'],'ledger_member_relations':len(ledger_relations),
                  'pair_main_sha_not_literal_in_review':[row['source'] for row in pair_rows if not row['current_main_sha256_literal_in_review_text']],
                  'mismatches':[]},ensure_ascii=False))
