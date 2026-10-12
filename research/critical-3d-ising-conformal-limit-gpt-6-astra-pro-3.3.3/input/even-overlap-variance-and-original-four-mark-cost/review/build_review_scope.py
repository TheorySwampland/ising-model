from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/eiv-review')
def read_json(path):
    return json.loads(path.read_bytes())
def ident(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}
def save_new(path, value):
    with path.open('x', encoding='utf-8') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

intake = read_json(HERE / 'candidate-intake.json')
relations = read_json(HERE / 'direct-source-relations.json')
source_map = {r['source_id']: r for r in relations['same_reader_source_relations']}
refreshes = {
    'cfk-main': [[1, 140], [274, 337]],
    'ccs-main': [[127, 197], [241, 265]],
    'irm-main': [[1, 112], [149, 185]],
    'if-main': [[29, 70], [188, 214]],
    'im-main': [[1, 100], [140, 207]],
    'sui-main': [[1, 30], [155, 204], [225, 241]],
    'sl-main': [],
    'ga-main': [[1, 70], [171, 212], [312, 342]],
    'go-main': [[20, 118], [188, 218]],
}
core_ranges = {
    'even-overlap-variance-and-the-original-four-mark-cost.md': [[1, 164], [165, 324]],
    'source-reading-and-contribution-ledger.md': [[1, 75]],
    'complete-independent-review-request.md': [[1, 27]],
    'execution-and-contact.md': [[1, 41]],
    'author-readback.md': [[1, 13]],
    'opening-contact.json': [[1, 24]],
    'source-identity-verification.json': [[1, 248]],
    'final-source-and-context-verification.json': [[1, 274]],
}
rows = []
for item in intake['bound_verifications']:
    record = item['author_record']
    relative = record['path']
    retained = Path(item['retained_path'])
    actual = ident(retained.read_bytes())
    assert actual['sha256'] == item['actual']['sha256']
    source_id = None
    if record['scope'] == 'resident' and relative.startswith('sources/'):
        source_id = retained.stem
        reading = {'category': 'own_prior_complete_source_read_reused_with_exact_identity', 'own_preparation_full_read': True, 'own_preparation_record_id': source_map[source_id]['own_preparation_record_id'], 'own_preparation_JSON_pointer': source_map[source_id]['own_record_JSON_pointer'], 'fresh_main_ranges': refreshes.get(source_id, []), 'fresh_complete_review_reread': False, 'role': 'Direct old mathematical contract or complete source-scope/review evidence; no new ancestor vote.'}
    elif record['scope'] == 'resident' and relative.startswith('source-get/'):
        source_id = retained.stem
        reading = {'category': 'complete_saved_receipt_received_and_body_compared', 'all_nonbody_metadata_read': True, 'decoded_complete_body_matches_own_prior_source': True, 'mathematical_body_reading_basis': 'Identical source body in own complete prior reading; no new reading inferred from encoded/escaped receipt.', 'reviewer_new_GET': False}
    elif record['scope'] == 'resident' and relative.startswith('contact-get/'):
        reading = {'category': 'nonpremise_receipt_metadata_and_unintended_excerpt_contact', 'all_nonbody_metadata_read': True, 'decoded_complete_body_identity_verified': True, 'full_mathematical_body_read': False, 'review_read': False, 'visible_excerpt_scope': 'RH beginning through RH9 and following paragraph beginning; ES ending from finite-calibration lead-in through ES34–40 and Section 7; one clipped wrong-level filter then complete metadata recovery.', 'mathematical_adoption': False}
    elif record['scope'] == 'resident' and relative in ('verify_eiv_sources_metadata.py', 'freeze_eiv_metadata.py'):
        reading = {'category': 'complete_inert_helper_text', 'fresh_ranges': [[1, actual['LF']]], 'executed_imported_sourced': False}
    elif record['scope'] == 'resident' and relative == 'old-source-locators.json':
        reading = {'category': 'exact_own_preparation_complete_locator_reuse', 'prior_complete_ranges': [[1, 149]], 'identical_to_preparation_object': True, 'candidate_body_exposure_from_this_locator': False}
    elif record['scope'] == 'resident' and relative in core_ranges:
        reading = {'category': 'current_complete_candidate_or_companion_text', 'fresh_ranges': core_ranges[relative], 'all_formulas_proofs_and_scope_read_if_mathematical': True}
    elif record['scope'] == 'external' and '/sources/' in relative:
        source_id = retained.name.split('-', 1)[1][:-3]
        assert source_id in source_map
        reading = {'category': 'external_duplicate_of_exact_old_source', 'own_prior_complete_source_read': True, 'own_preparation_record_id': source_map[source_id]['own_preparation_record_id'], 'same_bytes_as_resident_source': True, 'external_full_text_not_reread_separately': True, 'new_ancestor_vote': 0}
    elif retained.name.startswith('07-'):
        reading = {'category': 'BFV_context_exact_own_previously_complete_reviewed_main', 'prior_complete_main_LF': 343, 'new_full_body_reread': False, 'exact_own_reviewed_main_equal': True, 'required_EIV_lemma': False, 'new_BFV_vote': 0}
    elif retained.name.startswith('08-'):
        reading = {'category': 'BFV_context_freeze_identity_and_direct_main_binding', 'all_nonbinding_fields_read': True, 'unique_main_binding_read_and_matched': True, 'other_ancestor_member_rows_reverified': False, 'new_BFV_vote': 0}
    elif retained.name.startswith('09-'):
        reading = {'category': 'postpreparation_new_complete_WPV_context_main', 'fresh_ranges': [[1, 198], [199, 393]], 'role': 'Root and selected coauthor body; EIV Section 6 upper-bound direction and context only.', 'required_EIV_lemma': False, 'new_WPV_vote': 0, 'other_WPV_companions_opened': False}
    elif retained.name.startswith('10-'):
        reading = {'category': 'WPV_context_freeze_identity_and_direct_main_binding', 'all_nonbinding_fields_read': True, 'unique_main_binding_read_and_matched': True, 'other_44_member_rows_reverified': False, 'new_WPV_vote': 0}
    elif retained.name.startswith('11-'):
        reading = {'category': 'BCR_historical_acceptance_freeze_identity_and_status', 'all_nonbinding_fields_read': True, 'all_23_members_reverified': False, 'new_BCR_vote': 0}
    else:
        raise AssertionError(relative)
    rows.append({'ordinal': len(rows) + 1, 'original_path': item['original_path'], 'retained_path': str(retained), 'author_binding_scope': record['scope'], 'identity': actual, 'own_actual_read_scope': reading})
freeze_path = Path(intake['author_freeze_retained'])
rows.append({'ordinal': 55, 'original_path': intake['author_freeze_original'], 'retained_path': str(freeze_path), 'author_binding_scope': 'author_freeze_itself', 'identity': ident(freeze_path.read_bytes()), 'own_actual_read_scope': {'category': 'current_complete_author_freeze_text', 'fresh_ranges': [[1, 570]], 'all_54_direct_bindings_independently_verified': True, 'author_directory_44_file_set_matched': True, 'deeper_ancestor_execution_inherited': False}})
assert len(rows) == 55

coverage = read_json(HERE / 'formula-and-request-coverage.json')
main_path = HERE / 'received-author/even-overlap-variance-and-the-original-four-mark-cost.md'
text = main_path.read_text()
tags = re.findall(r'\\tag\{(EIV\d+)\}', text)
assert tags == ['EIV' + str(i) for i in range(1, 27)]
assert [r['tag'] for r in coverage['formulas']] == tags
covered_lines = []
for group in coverage['complete_body_groups']:
    a, b = group['main_range']
    covered_lines.extend(range(a, b + 1))
assert covered_lines == list(range(1, 325))
assert len(coverage['requests']) == 10
request_lines = (HERE / 'received-author/complete-independent-review-request.md').read_text().splitlines()
for row in coverage['requests']:
    assert request_lines[row['request_LF'] - 1].startswith(str(row['request_number']) + '. ')

categories = {}
for row in rows:
    key = row['own_actual_read_scope']['category']
    categories[key] = categories.get(key, 0) + 1
output = {'kind': 'EIV complete direct author-object coverage and actual source scope', 'reviewer': '/root/source_response_route', 'compiled_utc': datetime.now(timezone.utc).isoformat(), 'author_bound_count': 54, 'author_freeze_count': 1, 'direct_original_and_retained_object_pairs': 55, 'records': rows, 'category_counts': categories, 'own_old_source_relation_file': 'direct-source-relations.json', 'old_preparation_scope_reused_only_at_exact_own_identity': True, 'all_18_old_sources_exact': True, 'complete_source_review_meaning': 'Own prior complete source/review text reading; not a new independent review of its ancestry or execution of historical checks.', 'WPV_postprep_new_full_context_read': True, 'RH_ES_postprep_clipped_formula_exposure': True, 'OV_main_and_freeze_opened': False, 'BFV_author_acceptance_delivered': False, 'new_ancestor_votes': 0, 'new_EIV_independent_votes': 1, 'EIV_verdict': 'PASS within stated scope', 'received_helpers_executed_imported_sourced': 0, 'mathematical_programs': 0, 'remote_or_other_unit_writes': 0, 'original_problem': 'OPEN'}
save_new(HERE / 'source-object-coverage.json', output)
check = {'kind': 'EIV textual coverage integrity only; no mathematical calculation', 'verified_utc': datetime.now(timezone.utc).isoformat(), 'formula_tags': tags, 'formula_rows': len(coverage['formulas']), 'body_groups': len(coverage['complete_body_groups']), 'body_line_coverage': [1, 324], 'body_gaps': [], 'body_overlaps': [], 'request_rows': len(coverage['requests']), 'request_line_locators_match': True, 'direct_object_rows': len(rows), 'category_counts': categories, 'mathematical_programs': 0}
save_new(HERE / 'coverage-integrity.json', check)
print(json.dumps({'compiled_utc': output['compiled_utc'], 'direct_objects': len(rows), 'formula_rows': len(tags), 'body_groups': len(coverage['complete_body_groups']), 'request_rows': len(coverage['requests']), 'gaps_or_identity_failures': 0, 'category_counts': categories}))
