"""APQ author reception: newly written text identity bookkeeping only."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sys

WORK = Path('/workspace/scratch/028fc82c1e64')
DEST = WORK / 'oct12-actual-posterior-author-acceptance'
REVIEW = WORK / 'oct12-actual-posterior-complete-review'
AUTHOR = WORK / 'oct12-post-wmj-original-response-floor'
KEYS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')
REVIEW_PIN = {
    'path': str(REVIEW / 'review-freeze.json'),
    'bytes': 31475, 'lf': 874, 'cr': 0, 'final_lf': True,
    'sha256': '7e4a1936fabc1423bdb04eda8693aadd44bc9efc090a539c78060228117132e9',
    'git_blob': '23807fdd7d8e8ffbdfc1b2cbfad635e7bebd589a',
}


def stamp():
    return datetime.now(timezone.utc).isoformat()


def read_identity(location):
    path = Path(location)
    if not path.is_absolute() or WORK not in path.resolve().parents:
        raise ValueError('Only supplied paths within this workspace are read')
    payload = path.read_bytes()
    payload.decode('utf-8')
    framed = b'blob ' + str(len(payload)).encode('ascii') + b'\x00' + payload
    return dict(path=str(path), bytes=len(payload), lf=payload.count(b'\n'),
                cr=payload.count(b'\r'), final_lf=payload.endswith(b'\n'),
                sha256=hashlib.sha256(payload).hexdigest(),
                git_blob=hashlib.sha1(framed).hexdigest())


def differences(expected, found):
    return [dict(field=key, expected=expected[key], actual=found[key])
            for key in KEYS if expected[key] != found[key]]


def members_of(folder):
    return sorted(str(path) for path in folder.rglob('*') if path.is_file())


def inspect_inputs():
    pinned = read_identity(REVIEW_PIN['path'])
    if differences(REVIEW_PIN, pinned):
        raise ValueError('Delivered review freeze differs from its six-field pin')
    book = json.loads(Path(REVIEW_PIN['path']).read_text(encoding='utf-8'))
    if len(book['members']) != 10 or len(book['external_actual_bindings']) != 59:
        raise ValueError('Unexpected supplied review scope')
    requests = [('delivered_review_freeze', REVIEW_PIN)]
    requests += [('review_member', item) for item in book['members']]
    requests += [(item['role'], item['actual'])
                 for item in book['external_actual_bindings']]
    records = []
    failures = []
    observed = {}
    for role, expected in requests:
        actual = read_identity(expected['path'])
        if actual['path'] in observed:
            raise ValueError('Duplicate external object in delivered inventory')
        delta = differences(expected, actual)
        records.append(dict(role=role, identity=actual, differences=delta))
        observed[actual['path']] = actual
        failures += [dict(path=actual['path'], **entry) for entry in delta]
    author_book = json.loads((AUTHOR / 'candidate-freeze.json').read_text(encoding='utf-8'))
    joins = []
    for entry in author_book['members'] + author_book['external_bindings']:
        check = differences(entry, observed[entry['path']])
        joins.append(dict(path=entry['path'], differences=check))
        failures += [dict(path=entry['path'], **item) for item in check]
    wanted_review = sorted([REVIEW_PIN['path']] + [item['path'] for item in book['members']])
    wanted_author = sorted([str(AUTHOR / 'candidate-freeze.json')] +
                           [item['path'] for item in author_book['members']])
    file_sets = []
    for folder, expected in ((REVIEW, wanted_review), (AUTHOR, wanted_author)):
        actual = members_of(folder)
        missing = sorted(set(expected) - set(actual))
        extra = sorted(set(actual) - set(expected))
        file_sets.append(dict(directory=str(folder), expected_files=len(expected),
                              actual_files=len(actual), missing=missing, extra=extra))
        if missing or extra:
            failures.append(dict(field='resident_file_set', directory=str(folder),
                                 missing=missing, extra=extra))
    if len(records) != 70 or len(joins) != 48:
        raise ValueError('Unexpected number of direct objects or candidate joins')
    return dict(objects=records, object_count=len(records), verified_fields=list(KEYS),
                candidate_binding_joins=joins, candidate_binding_join_count=len(joins),
                file_sets=file_sets, differences=failures, difference_count=len(failures))


def create_json(filename, content):
    path = DEST / filename
    with path.open('x', encoding='utf-8', newline='\n') as output:
        output.write(json.dumps(content, ensure_ascii=False, indent=2) + '\n')
    if json.loads(path.read_text(encoding='utf-8')) != content:
        raise ValueError('Immediate JSON readback differs')
    return read_identity(path)


def reception():
    result = inspect_inputs()
    if result['differences']:
        print(json.dumps(result['differences'], ensure_ascii=False))
        raise SystemExit(1)
    content = dict(author='/root/positive_response_recovery', candidate='APQ-v1',
                   received_review_freeze=REVIEW_PIN, created_utc=stamp(),
                   method='Direct actual UTF-8 bytes; supplied manifests are data only.',
                   semantic_scope='Identities do not assert new full readings of external bodies.',
                   **result)
    target = create_json('received-identities.json', content)
    print(json.dumps(dict(action='receive', completed_utc=stamp(), objects=70,
                          candidate_joins=48, file_sets=2, differences=0, output=target)))


def sealing():
    previous = json.loads((DEST / 'received-identities.json').read_text(encoding='utf-8'))
    current = inspect_inputs()
    for key in current:
        if current[key] != previous[key]:
            raise ValueError('External reception changed before seal: ' + key)
    own_paths = members_of(DEST)
    freeze_path = str(DEST / 'author-acceptance-freeze.json')
    if freeze_path in own_paths:
        raise ValueError('The acceptance is already frozen')
    own_objects = [read_identity(path) for path in own_paths]
    content = dict(author='/root/positive_response_recovery', candidate='APQ-v1',
                   created_utc=stamp(),
                   disposition='Actual author accepts the entire review unchanged; zero new votes.',
                   members=own_objects, member_count=len(own_objects),
                   resident_files_including_freeze=len(own_objects)+1,
                   external_catalog=read_identity(DEST / 'received-identities.json'),
                   external_objects_rechecked=70, candidate_binding_joins_rechecked=48,
                   external_file_sets_rechecked=2, differences=[],
                   scope='No mathematical code, received-helper execution or remote operations.',
                   self_identity='Not recursively stored; emitted after actual writing and readback.')
    frozen = create_json('author-acceptance-freeze.json', content)
    if members_of(DEST) != sorted(own_paths + [freeze_path]):
        raise ValueError('New acceptance file set differs after seal')
    for expected in own_objects:
        if differences(expected, read_identity(expected['path'])):
            raise ValueError('Acceptance member changed during final readback')
    print(json.dumps(dict(action='seal_and_readback', completed_utc=stamp(),
                          objects_rechecked=70, candidate_joins=48, file_sets=2,
                          differences=0, members=len(own_objects), freeze=frozen)))


if len(sys.argv) != 2 or sys.argv[1] not in ('receive', 'seal'):
    raise SystemExit('usage: author_acceptance_metadata.py receive|seal')
if sys.argv[1] == 'receive':
    reception()
else:
    sealing()
