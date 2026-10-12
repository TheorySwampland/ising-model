"""Self-written exact text/JSON relationship checks for author reception; no proof computation."""
from pathlib import Path
from datetime import datetime, timezone
import json
import hashlib
import re

DEST = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/lts-review-author-acceptance')
REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/lts-review')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def read(name):
    return json.loads((REVIEW/name).read_text())


def identity(path):
    path = Path(path)
    data = path.read_bytes()
    data.decode('utf-8')
    return {'path': str(path), 'bytes': len(data), 'LF': data.count(b'\n'),
            'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def assert_identity(expected, actual):
    assert all(expected[key] == actual[key] for key in FIELDS)


def write_new(name, value):
    with (DEST/name).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


coverage = read('formula-and-request-coverage.json')
notes = read('review-coverage-notes.json')
lines = (REVIEW/'candidate/local-thermal-scores-and-the-original-colored-variance-gap.md').read_text().splitlines()
requests = (REVIEW/'candidate/complete-independent-review-request.md').read_text().splitlines()
assert len(lines) == 275
assert len(coverage['formulas']) == len(notes['formula_notes']) == 29
for record in coverage['formulas']:
    start, end = record['display_LF']
    assert record['exact_display'] == '\n'.join(lines[start-1:end])
    assert '\\tag{'+record['tag']+'}' in lines[record['tag_LF']-1]
    assert notes['formula_notes'][record['tag']] == record['reviewer_analytic_check']
assert [record['tag'] for record in coverage['formulas']] == re.findall(r'\\tag\{(LTS\d+)\}', '\n'.join(lines))
last = 0
for record, note in zip(coverage['continuous_main_sections'], notes['continuous_section_notes'], strict=True):
    first, end = record['main_LF']
    assert first == last+1
    assert record['heading'] == lines[first-1]
    assert record['reviewer_analytic_check'] == note
    last = end
assert last == len(lines)
for record, note in zip(coverage['unnumbered_proof_checks'], notes['unnumbered_proof_checks'], strict=True):
    assert all(record[key] == value for key, value in note.items())
for record, note in zip(coverage['request_groups'], notes['request_notes'], strict=True):
    assert requests[record['request_LF']-1] == str(record['group'])+'. '+record['verbatim_request']
    assert record['reviewer_response'] == note

author_freeze = read('candidate/lts-freeze.json')
scope = read('source-and-object-scope.json')
assert len(scope['records']) == len(author_freeze['bound_objects'])+1 == 41
for record, original in zip(scope['records'][:-1], author_freeze['bound_objects'], strict=True):
    assert record['original_path'] == original['path']
    assert_identity(record['identity'], original)
assert_identity(scope['records'][-1]['identity'], identity(REVIEW/'candidate/lts-freeze.json'))

raw = read('metadata/candidate-intake.json')
projection = read('metadata/intake-reading-projection.json')
special = {'author_bundle', 'own_preparation_bundle', 'source_relations'}
for key, value in raw.items():
    if key not in special:
        assert projection[key] == value
for name in ('author_bundle', 'own_preparation_bundle'):
    a, b = raw[name], projection[name]
    for key, value in a.items():
        if key != 'records':
            assert b[key] == value
    for original, compact in zip(a['records'], b['records'], strict=True):
        assert original['index'] == compact['index']
        assert original['actual']['path'] == compact['path']
        assert compact['actual_identity'] == {key: original['actual'][key] for key in FIELDS}
        assert compact['declared_nonidentity_fields'] == {key: value for key, value in original['declared'].items() if key not in FIELDS and key != 'path'}
        assert_identity(original['declared'], original['actual'])
        assert compact['declared_identity_equals_actual'] is True
for original, compact in zip(raw['source_relations'], projection['source_relations'], strict=True):
    for key, value in original.items():
        if key != 'prepared_identity':
            assert compact[key] == value
    assert_identity(original['prepared_identity'], original['identity'])
    assert compact['prepared_identity_equals_actual'] is True

all_headers = {key: value for key, value in projection.items() if key not in special and key != 'candidate_copies'}
compact_bundles = {}
for name in ('author_bundle', 'own_preparation_bundle'):
    bundle = projection[name]
    compact_bundles[name] = {
        key: value for key, value in bundle.items() if key != 'records'
    }
    compact_bundles[name]['all_declared_nonidentity_fields_and_identity_locators'] = [
        {'index': record['index'], 'path': record['path'],
         'declared_nonidentity_fields': record['declared_nonidentity_fields'],
         'identity_sha256': record['actual_identity']['sha256'],
         'identity_pointer_in_received_projection': '/'+name+'/records/'+str(index)+'/actual_identity',
         'declared_identity_equals_actual': record['declared_identity_equals_actual']}
        for index, record in enumerate(bundle['records'])
    ]
semantic_reading = {
    'actor': '/root/main_frontier_audit',
    'scope': 'All non-repeated intake contracts and every source relationship; repeated exact identity dictionaries are independently equal and referenced, not claimed as new raw whole-file reading',
    'received_projection': identity(REVIEW/'metadata/intake-reading-projection.json'),
    'received_raw_intake': identity(REVIEW/'metadata/candidate-intake.json'),
    'all_top_level_nonbundle_fields': all_headers,
    'both_bundles_with_all_nonidentity_fields': compact_bundles,
    'all_15_candidate_copy_records': projection['candidate_copies'],
    'all_16_source_relation_records': projection['source_relations'],
    'raw_to_received_projection_relationship': 'every repeated field exactly compared; identity compression verified, zero differences',
    'no_root_or_reviewer_deep_checks_inherited': True,
    'new_review_votes': 0,
}
write_new('review-intake-semantic-reading.json', semantic_reading)
result = {
    'actor': '/root/main_frontier_audit',
    'checked_utc': datetime.now(timezone.utc).isoformat(),
    'metadata_only': True,
    'formula_text_and_notes': 29,
    'continuous_sections': 9,
    'complete_main_LF': 275,
    'unnumbered_topics': 17,
    'verbatim_requests': 10,
    'source_scope_to_original_author_members': 41,
    'raw_intake_to_projection_fields': 'all; exact repeated identity compression checked',
    'original_author_record_count': len(raw['author_bundle']['records']),
    'reviewer_preparation_record_count': len(raw['own_preparation_bundle']['records']),
    'candidate_copy_records': len(raw['candidate_copies']),
    'source_relationship_records': len(raw['source_relations']),
    'differences': 0,
    'reviewer_raw_deep_member_checks_reexecuted': False,
    'root_846_checks_inherited': False,
    'new_independent_LTS_votes': 0,
    'received_helpers_executed_imported_sourced': 0,
    'mathematical_programs': 0,
    'original_problem': 'OPEN',
}
write_new('coverage-and-projection-verification.json', result)
print(json.dumps(result, ensure_ascii=False))
print(json.dumps({'semantic_reading': identity(DEST/'review-intake-semantic-reading.json')}, ensure_ascii=False))
