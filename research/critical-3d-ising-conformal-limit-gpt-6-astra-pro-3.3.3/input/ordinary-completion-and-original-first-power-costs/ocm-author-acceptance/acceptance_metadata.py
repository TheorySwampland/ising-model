"""New OCM author-reception text metadata; no mathematical or received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'oct13-ordinary-completion-author-acceptance'
REVIEW = BASE / 'oct13-ordinary-completion-complete-review'
CANDIDATE = BASE / 'oct12-post-apq-adaptive-response-route'
FIELDS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')
PINS = {
    REVIEW / 'review-freeze.json': '5039e12f682e62c63a8df1670de5076ec4ca70a389fffa019b83c415f183bd63',
    REVIEW / 'complete-independent-review.md': '5dd3ad754fe86a1d9020bea22987fc926fa84047896f227b284af1f3bf5010ad',
    CANDIDATE / 'candidate-freeze.json': '94d4daad32e51d90e89466684e55cabea8727df6c179003ee985127d35d01615',
    CANDIDATE / 'ordinary-completion-density-and-original-gaussian-common-mass.md': 'ab689411a4d89726ee423f8443c23963804849050285f86264af1b5344681074',
}
actual = {}
comparisons = []


def located(value):
    path = Path(value).resolve()
    assert path.is_relative_to(BASE), str(path)
    assert path.is_file(), str(path)
    return path


def identify(value):
    path = located(value)
    key = str(path)
    if key not in actual:
        data = path.read_bytes()
        data.decode('utf-8', errors='strict')
        actual[key] = {
            'path': key, 'bytes': len(data), 'lf': data.count(b'\n'),
            'cr': data.count(b'\r'), 'final_lf': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
        }
    return actual[key]


def checked(row):
    result = identify(row['path'])
    for field in FIELDS:
        assert result[field] == row[field], (row['path'], field, result[field], row[field])
    return result


def document(path):
    return json.loads(located(path).read_text(encoding='utf-8'))


def exact_set(folder, members, freeze):
    expected = {str(located(row['path'])) for row in members} | {str(located(freeze))}
    observed = {str(path.resolve()) for path in folder.rglob('*') if path.is_file()}
    assert observed == expected, (str(folder), sorted(observed - expected), sorted(expected - observed))
    comparisons.append({'kind': 'exact file set', 'directory': str(folder), 'files': len(observed)})


def write_new(name, value):
    destination = HERE / name
    assert destination.parent == HERE and not destination.exists(), str(destination)
    with destination.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def receive():
    for path, expected in PINS.items():
        assert identify(path)['sha256'] == expected, str(path)
    review = document(REVIEW / 'review-freeze.json')
    candidate = document(CANDIDATE / 'candidate-freeze.json')
    intake = document(REVIEW / 'candidate-intake.json')
    extra = document(REVIEW / 'extra-bindings.json')
    assert len(review['members']) == review['member_count'] == 11
    assert len(review['external_bindings']) == review['external_binding_count'] == 64
    assert len(candidate['members']) == candidate['member_count'] == 12
    assert len(candidate['external_bindings']) == candidate['external_binding_count'] == 30
    for row in review['members'] + review['external_bindings']:
        checked(row)
    exact_set(REVIEW, review['members'], REVIEW / 'review-freeze.json')
    for row in candidate['members']:
        checked(row)
    for row in candidate['external_bindings']:
        measured = checked(row['actual'])
        if row['supplied_sha256'] is not None:
            assert measured['sha256'] == row['supplied_sha256'], row['label']
    exact_set(CANDIDATE, candidate['members'], CANDIDATE / 'candidate-freeze.json')
    assert intake['candidate_members'] == candidate['members']
    checked(intake['candidate_freeze'])
    author_sources = {row['label']: row['actual'] for row in candidate['external_bindings']}
    review_sources = {row['label']: row['actual'] for row in intake['original_source_bindings']}
    assert author_sources == review_sources and len(author_sources) == 30
    comparisons.append({'kind': 'author/reviewer direct source joins', 'rows': 30})
    assert len(extra['objects']) == extra['extra_object_count'] == 21
    for row in extra['objects']:
        checked(row)
    comparisons.append({'kind': 'review extra object identity joins', 'rows': 21})
    assert len(extra['relations']) == extra['relation_count'] == 42
    for relation in extra['relations']:
        if relation['kind'] == 'paired review literal target identity':
            text = located(relation['review_path']).read_text(encoding='utf-8')
            assert relation['target_sha256'] in text, relation['source']
            if relation['source'] == 'NFK':
                target = identify(BASE / 'oct12-posterior-old-source-preparation/received/NFK-author-main.md')
            else:
                target = author_sources[relation['source'] + '-main']
            assert (target['git_blob'] in text) == relation['literal_target_git_blob_present']
            comparisons.append({'kind': 'literal review target checked', 'source': relation['source'],
                                'blob_present': relation['literal_target_git_blob_present']})
    for label in ('NFK-main', 'NFK-review', 'CFK-main', 'CFK-review'):
        old_path = BASE / ('oct12-posterior-old-source-preparation/received/' + label + '.md')
        assert located(author_sources[label]['path']).read_bytes() == located(old_path).read_bytes()
        comparisons.append({'kind': 'canonical/prior copy byte equality', 'label': label})
    canonical = located(author_sources['NFK-main']['path']).read_bytes()
    body = located(BASE / 'oct12-posterior-old-source-preparation/received/NFK-author-main.md').read_bytes()
    assert b''.join(canonical.splitlines(keepends=True)[4:]) == body
    comparisons.append({'kind': 'NFK four-line wrapper removal', 'equal': True})
    apq_folder = BASE / 'oct12-actual-posterior-author-acceptance'
    apq = document(apq_folder / 'author-acceptance-freeze.json')
    for row in apq['members']:
        checked(row)
    exact_set(apq_folder, apq['members'], apq_folder / 'author-acceptance-freeze.json')
    assert len(actual) == 76, len(actual)
    return {
        'actor': '/root/positive_response_recovery', 'candidate': 'OCM-v1',
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Direct current identities and stated finite joins; no mathematical check or ancestral read inheritance.',
        'objects': [actual[key] for key in sorted(actual)], 'unique_objects': len(actual),
        'comparisons': comparisons, 'differences': [],
        'old_relation_replay_scope': 'All 42 received relation records read; only the listed current identity, literal, copy, wrapper and file-set comparisons replayed.',
        'received_helpers_executed': False, 'remote_operations': 0,
    }


mode = sys.argv[1] if len(sys.argv) == 2 else ''
assert mode in ('capture', 'seal'), mode
result = receive()
if mode == 'capture':
    write_new('received-identities.json', result)
    print(json.dumps({'mode': mode, 'created_utc': result['created_utc'],
                      'unique_objects': result['unique_objects'], 'comparisons': len(comparisons),
                      'differences': 0, 'catalog': identify(HERE / 'received-identities.json')}, ensure_ascii=False))
else:
    earlier = document(HERE / 'received-identities.json')
    assert earlier['objects'] == result['objects']
    own_files = sorted(path for path in HERE.rglob('*') if path.is_file())
    members = [identify(path) for path in own_files]
    frozen = {
        'actor': '/root/positive_response_recovery', 'candidate': 'OCM-v1',
        'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'disposition': 'Actual author accepts complete review within stated scope; candidate unchanged; zero new votes.',
        'members': members, 'member_count': len(members), 'resident_files_including_freeze': len(members) + 1,
        'external_catalog': identify(HERE / 'received-identities.json'),
        'external_objects_rechecked': result['unique_objects'],
        'finite_comparisons_rechecked': len(comparisons), 'differences': [],
        'mathematical_programs': 0, 'received_helper_execution': False, 'remote_operations': 0,
        'self_identity': 'Printed after write; whole freeze reading follows without rewriting it.',
    }
    write_new('author-acceptance-freeze.json', frozen)
    exact_set(HERE, members, HERE / 'author-acceptance-freeze.json')
    print(json.dumps({'mode': mode, 'frozen_utc': frozen['frozen_utc'],
                      'member_count': len(members), 'resident_files': len(members) + 1,
                      'unique_external_objects': result['unique_objects'], 'differences': 0,
                      'freeze': identify(HERE / 'author-acceptance-freeze.json'),
                      'response': identify(HERE / 'actual-author-acceptance.md')}, ensure_ascii=False))
