from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/eiv-review')
PREP = HERE.parent / 'even-overlap-review-preparation'
AUTHOR = HERE / 'received-author'
EXTERNAL = HERE / 'received-external'

def ident(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def read_json(path):
    return json.loads(path.read_bytes())

def save_new(path, obj):
    with path.open('x', encoding='utf-8') as handle:
        handle.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

intake = read_json(HERE / 'candidate-intake.json')
own_scope = read_json(PREP / 'source-scope.json')
own_records = {r['id']: r for r in own_scope['records']}
own_freeze = read_json(PREP / 'preparation-freeze.json')
own_bindings = {r['path']: r for r in own_freeze['bound_objects']}
author_source_records = read_json(AUTHOR / 'source-identity-verification.json')['sources']
author_source_records = {r['id']: r for r in author_source_records}
locators = read_json(AUTHOR / 'old-source-locators.json')
locator_map = {}
for row in locators['sources']:
    for kind in ('main', 'review'):
        locator_map[row['id'].lower() + '-' + kind] = row[kind]
relations = []
for pair in intake['same_reader_source_pairs']:
    source_id = pair['source_id']
    family, kind = source_id.split('-')
    own_id = family.upper() + ('-review' if kind == 'review' else '')
    old = own_records[own_id]
    data = Path(pair['author_retained']).read_bytes()
    actual = ident(data)
    assert data == Path(old['path']).read_bytes()
    for key in actual:
        assert actual[key] == old[key], (own_id, key)
    author_record = author_source_records[source_id]
    for key in ('bytes', 'sha256', 'git_blob'):
        assert actual[key] == author_record[key]
    assert actual['LF'] == author_record['lf'] and actual['CR'] == author_record['cr']
    locator = locator_map[source_id]
    assert locator['path'] == author_record['repository_path'] == old['fixed_locator']['path']
    assert locator['blob'] == actual['git_blob'] == old['fixed_locator']['blob']
    for receipt in intake['author_saved_get_decodes']:
        if Path(receipt['source_path']).stem == source_id:
            fields = receipt['saved_receipt_fields_except_body']
            assert fields['display_url'].endswith('/' + locator['path'])
            assert fields['repository'] == 'TheorySwampland/ising-model'
    relations.append({'source_id': source_id, 'own_preparation_record_id': own_id, 'own_record_JSON_pointer': '/records/' + str(own_scope['records'].index(old)), 'original_author_path': pair['author_original'], 'retained_author_path': pair['author_retained'], 'own_preparation_path': old['path'], 'identity': actual, 'fixed_repository_path': locator['path'], 'own_prior_reading_category': old['category'], 'own_prior_reading_ranges': old.get('current_raw_ranges'), 'own_prior_complete_read_scope': old['actual_scope'], 'old_source_roles': old.get('source_roles'), 'identical_source_bytes_and_all_identity_fields': True, 'new_ancestor_vote': 0})
assert len(relations) == 18
contact_records = []
for name in ('rh-main', 'es-main'):
    path = AUTHOR / 'contact-get' / (name + '.json')
    record = read_json(path)
    nested = record['structuredContent']
    assert nested['encoding'] == 'utf-8'
    data = nested['content'].encode('utf-8')
    actual = ident(data)
    assert actual['git_blob'] == nested['sha']
    assert record['ref'] == locators['ref']
    assert nested['display_url'].endswith('/' + record['path'])
    contact_records.append({'id': name, 'receipt_path': str(path), 'all_wrapper_and_return_fields_except_body': {**{k: v for k, v in record.items() if k != 'structuredContent'}, 'structuredContent': {k: v for k, v in nested.items() if k != 'content'}}, 'decoded_identity': actual, 'returned_blob_and_path_match': True, 'reviewer_body_read_scope': 'Unintended clipped visible excerpt only after wrong-level jq filter; corrected all nonbody fields read. RH beginning through RH9 and start of following paragraph; ES visible ending from the finite-calibration lead-in through ES34–40 and Section 7. Neither complete body nor review read.', 'mathematical_adoption': False, 'received_helper_execution': 0})
context_members = []
for freeze_name, main_name, retained_name in [('08-bfv-freeze.json', 'boundary-fragments-and-the-original-colored-fk-variance-budget.md', '07-boundary-fragments-and-the-original-colored-fk-variance-budget.md'), ('10-wpv-freeze.json', 'whole-pool-response-and-colored-fk-variance.md', '09-whole-pool-response-and-colored-fk-variance.md')]:
    freeze = read_json(EXTERNAL / freeze_name)
    rows = [row for row in freeze['bound_objects'] if row['path'] == main_name]
    assert len(rows) == 1
    actual = ident((EXTERNAL / retained_name).read_bytes())
    for key, value in actual.items():
        assert value == rows[0][key], (freeze_name, key)
    assert all(actual[key] == freeze['main'][key] for key in actual)
    context_members.append({'retained_freeze': str(EXTERNAL / freeze_name), 'retained_main': str(EXTERNAL / retained_name), 'freeze_identity': ident((EXTERNAL / freeze_name).read_bytes()), 'original_main_binding': rows[0], 'actual_main_identity': actual, 'direct_main_member_match': True, 'other_ancestor_members_reverified': False})
old_bfv_copy = HERE.parent / 'bfv-review/received-author/boundary-fragments-and-the-original-colored-fk-variance-budget.md'
assert old_bfv_copy.read_bytes() == (EXTERNAL / '07-boundary-fragments-and-the-original-colored-fk-variance-budget.md').read_bytes()
prep_evidence = []
for name in ('preparation.md', 'execution-and-contact.md', 'final-readback.md', 'source-scope.json', 'reuse-and-source-verification.json', 'sources/root-agents.md', 'sources/own-problem.md'):
    path = PREP / name
    actual = ident(path.read_bytes())
    assert all(actual[k] == own_bindings[str(path)][k] for k in actual)
    prep_evidence.append({'path': str(path), 'identity': actual, 'own_freeze_member_match': True, 'all_prior_package_members_reverified': False})
result = {'kind': 'EIV independent direct source and context relations; metadata only', 'verified_utc': datetime.now(timezone.utc).isoformat(), 'same_reader_source_relations': relations, 'nonpremise_receipts': contact_records, 'context_main_member_relations': context_members, 'own_BFV_original_reviewed_main': {'path': str(old_bfv_copy), 'identity': ident(old_bfv_copy.read_bytes()), 'equals_formally_delivered_BFV_context': True}, 'own_preparation_direct_evidence': prep_evidence, 'own_preparation_freeze': {'path': str(PREP / 'preparation-freeze.json'), 'identity': ident((PREP / 'preparation-freeze.json').read_bytes())}, 'direct_relation_failures': [], 'no_new_repository_or_primary_GET': True, 'math_or_received_helper_execution': 0, 'current_review_verdict': None}
save_new(HERE / 'direct-source-relations.json', result)
print(json.dumps({'verified_utc': result['verified_utc'], 'source_relations': len(relations), 'nonpremise_receipt_decodes': len(contact_records), 'context_main_member_relations': len(context_members), 'own_preparation_direct_members': len(prep_evidence), 'own_BFV_main_equal': True, 'differences': 0, 'math_or_received_helper_execution': 0}))
