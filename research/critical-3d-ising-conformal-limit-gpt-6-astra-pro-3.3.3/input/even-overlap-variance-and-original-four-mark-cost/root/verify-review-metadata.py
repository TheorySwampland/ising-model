"""Root-owned EIV direct metadata intake; never executes received code or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
REVIEW = BASE / 'oct11-source-response-route/eiv-review'
AUTHOR = BASE / 'oct11-selected-spin-route/next-original-colored-variance-comparison'
DEST = BASE / 'oct11-root-continuation/eiv-root-intake/review-verification.json'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
ALIASES = {'lf': 'LF', 'cr': 'CR', 'final_lf': 'final_LF'}


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def byte_identity(data):
    data.decode('utf-8', errors='strict')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def identity(path):
    return byte_identity(Path(path).read_bytes())


def compare(actual, expected):
    expected = expected.get('identity', expected)
    normalized = {ALIASES.get(k, k): v for k, v in expected.items()}
    assert 'sha256' in normalized and 'git_blob' in normalized
    for key in KEYS:
        if key in normalized:
            assert actual[key] == normalized[key], (key, actual[key], normalized[key])
    return actual


def check(path, expected):
    return compare(identity(path), expected)


def bindings(document):
    for key in ('bound_objects', 'bound', 'bound_files'):
        if key in document:
            return document[key]
    raise AssertionError('No binding collection')


def resolved(raw, directory):
    path = Path(raw)
    return (path if path.is_absolute() else directory / path).resolve()


def packet(freeze, expected_sha, expected_count, expected_files):
    value = identity(freeze)
    assert value['sha256'] == expected_sha
    document = read(freeze)
    rows = bindings(document)
    assert len(rows) == expected_count
    resident = {freeze.resolve()}
    checked = []
    external = 0
    for row in rows:
        path = resolved(row['path'], freeze.parent)
        actual = check(path, row)
        if path.is_relative_to(freeze.parent):
            resident.add(path)
        else:
            external += 1
        checked.append({'original_binding_path': row['path'], 'resolved_path': str(path),
                        'identity': actual, 'differences': 0})
    actual_files = {p.resolve() for p in freeze.parent.rglob('*') if p.is_file()}
    assert actual_files == resident and len(resident) == expected_files
    return {'freeze_path': str(freeze), 'freeze_identity': value,
            'bound_count': len(checked), 'external_count': external,
            'resident_files_including_freeze': len(resident),
            'bound_checks': checked, 'fileset_differences': 0}


def member(path, freeze, expected):
    check(path, expected)
    matches = [row for row in bindings(read(freeze))
               if resolved(row['path'], freeze.parent) == Path(path).resolve()]
    assert len(matches) == 1, str(path)
    check(path, matches[0])
    return {'path': str(path), 'freeze': str(freeze), 'differences': 0}


started = datetime.now(timezone.utc).isoformat()
review = packet(REVIEW / 'review-freeze.json',
                '5e0a2d25b19a474e887600e8cb0b5cde843de0615b9db31390a66ee9f5225678', 154, 73)
author = packet(AUTHOR / 'candidate-freeze.json',
                'f33d1f2eeb51eb16b17a3a7cd1c5163f435d358d745c5c885c317440b4eb51b6', 54, 44)
assert review['external_count'] == 82 and author['external_count'] == 11
coverage = read(REVIEW / 'source-object-coverage.json')
pairs = []
for row in coverage['records']:
    check(row['original_path'], row['identity'])
    check(row['retained_path'], row['identity'])
    assert Path(row['original_path']).read_bytes() == Path(row['retained_path']).read_bytes()
    pairs.append({'ordinal': row['ordinal'], 'original': row['original_path'],
                  'retained': row['retained_path'], 'differences': 0})
assert len(pairs) == 55
relations = read(REVIEW / 'direct-source-relations.json')
prep_freeze = Path(relations['own_preparation_freeze']['path'])
check(prep_freeze, relations['own_preparation_freeze']['identity'])
triples, prep_members = [], []
for row in relations['same_reader_source_relations']:
    for key in ('original_author_path', 'retained_author_path', 'own_preparation_path'):
        check(row[key], row['identity'])
    prep_members.append(member(Path(row['own_preparation_path']), prep_freeze, row['identity']))
    triples.append({'source_id': row['source_id'], 'original': row['original_author_path'],
                    'retained': row['retained_author_path'], 'preparation': row['own_preparation_path'],
                    'differences': 0})
assert len(triples) == 18
for row in relations['own_preparation_direct_evidence']:
    prep_members.append(member(Path(row['path']), prep_freeze, row['identity']))
assert len(prep_members) == 25
prior_bfv = relations['own_BFV_original_reviewed_main']
check(prior_bfv['path'], prior_bfv['identity'])
contexts = []
for row in relations['context_main_member_relations']:
    check(row['retained_freeze'], row['freeze_identity'])
    check(row['retained_main'], row['actual_main_identity'])
    matches = [b for b in bindings(read(row['retained_freeze']))
               if b['path'] == row['original_main_binding']['path']]
    assert len(matches) == 1
    compare(row['actual_main_identity'], matches[0])
    contexts.append({'freeze': row['retained_freeze'], 'main': row['retained_main'],
                     'explicit_original_main_binding': matches[0]['path'], 'differences': 0})
assert len(contexts) == 2
intake = read(REVIEW / 'candidate-intake.json')
decodes = []
for row in intake['author_saved_get_decodes']:
    document = read(row['receipt_path'])
    returned = document.get('structuredContent', document)
    data = returned['content'].encode('utf-8')
    actual = compare(byte_identity(data), row['decoded_identity'])
    assert returned['sha'] == actual['git_blob']
    assert data == Path(row['source_path']).read_bytes()
    decodes.append({'receipt': row['receipt_path'], 'source': row['source_path'],
                    'decoded_identity': actual, 'differences': 0})
assert len(decodes) == 12
contacts = []
for row in relations['nonpremise_receipts']:
    document = read(row['receipt_path'])
    returned = document['structuredContent']
    actual = compare(byte_identity(returned['content'].encode('utf-8')), row['decoded_identity'])
    assert returned['sha'] == actual['git_blob']
    contacts.append({'receipt': row['receipt_path'], 'decoded_identity': actual,
                     'new_mathematical_reading_or_adoption': False, 'differences': 0})
assert len(contacts) == 2
older = []
for row in intake['six_author_prior_copy_equalities']:
    data = [Path(row[key]).read_bytes()
            for key in ('external_original', 'external_retained', 'resident_source')]
    assert data[0] == data[1] == data[2]
    older.append({**row, 'differences': 0})
assert len(older) == 6
stage = read(REVIEW / 'final-verification.json')
for row in stage['core_outputs_at_verification']:
    check(row['path'], row)
assert len(stage['core_outputs_at_verification']) == 13
formula = read(REVIEW / 'formula-and-request-coverage.json')
assert len(formula['formulas']) == 26
assert len(formula['complete_body_groups']) == 15 and len(formula['requests']) == 10
report = {
    'kind': 'Actual root EIV complete independent review byte/source-relation intake',
    'actor': '/root', 'started_utc': started, 'packets': [review, author],
    'direct_bound_occurrences': 208, 'original_retained_pairs': pairs,
    'source_original_retained_preparation_triples': triples,
    'specific_preparation_member_checks': prep_members,
    'preparation_freeze_identity': identity(prep_freeze),
    'prior_BFV_retained_main_identity': identity(prior_bfv['path']),
    'context_original_main_memberships': contexts, 'saved_GET_decodes': decodes,
    'nonpremise_contact_decodes': contacts, 'older_source_copy_checks': older,
    'unchanged_stage_five_core_identity_checks': 13,
    'textual_formula_body_request_counts': [26, 15, 10],
    'root_display_events': read(DEST.parent / 'review-display-recovery.json'),
    'no_full_66_preparation_or_ancestor_package_replay_claimed': True,
    'reviewer_execution_or_reading_inherited': False,
    'root_role': 'Coordinator and sole publisher; no EIV proof authorship or new independent vote',
    'received_complete_review': 'PASS within stated scope',
    'mandatory': 0, 'blocking': 0, 'unresolved': 0, 'repairs': 0,
    'existing_EIV_independent_votes': 1, 'new_root_independent_votes': 0,
    'mathematical_programs': 0, 'received_helper_execution_import_source': 0,
    'remote_or_other_unit_writes': 0, 'old_frozen_objects_modified': False,
    'original_problem': 'OPEN', 'differences': 0,
    'completed_utc': datetime.now(timezone.utc).isoformat()
}
with DEST.open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'path': str(DEST), 'identity': identity(DEST),
                  'completed_utc': report['completed_utc'], 'direct_bindings': 208,
                  'original_retained_pairs': 55, 'source_triples': 18,
                  'prep_members': 25, 'saved_decodes': 12, 'nonpremise_decodes': 2,
                  'differences': 0}))
