"""New BGR author-reception metadata only; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'oct13-boundary-fragment-author-acceptance'
REVIEW = BASE / 'oct13-boundary-fragment-complete-review'
CANDIDATE = BASE / 'oct13-post-ocm-original-positive-response'
PREPARATION = BASE / 'oct13-bgr-review-source-preparation'
RECEIPT = HERE / 'actual-reception-identities.json'
FREEZE = HERE / 'acceptance-freeze.json'
ANCHORS = {
    REVIEW / 'review-freeze.json': {
        'bytes': 4308, 'LF': 122, 'CR': 0, 'final_LF': True,
        'sha256': '6b0a6588be343ff1de484d57cfc89343bb1802f2a3191c91d9c73065f636209b',
        'git_blob': '4eafe537dcf1b9f462a5baf4f64e4a39f7c010e7'},
    REVIEW / 'complete-independent-review.md': {
        'bytes': 20038, 'LF': 124, 'CR': 0, 'final_LF': True,
        'sha256': '3e06ba8edff9d10286c763d5517597c640c206372237c5360400624cb14c96ff',
        'git_blob': 'f8f8da5e5dd6f4d2f2db7415da7382188a7ae845'},
    CANDIDATE / 'candidate-freeze.json': {
        'bytes': 31410, 'LF': 931, 'CR': 0, 'final_LF': True,
        'sha256': 'd4f3d6c627abe297e972682aa5ee949f29662019131bfbb4b0031557dc204cde',
        'git_blob': '326a0d82e56c50c8b66ade640b6959ec2538d313'},
}

def utc():
    return datetime.now(timezone.utc).isoformat()

def allowed_file(value):
    path = Path(value)
    if not path.is_absolute() or not path.is_relative_to(BASE):
        raise ValueError('Path outside the stated finite workspace: ' + str(path))
    if path.is_symlink() or not path.is_file():
        raise ValueError('Expected regular existing file: ' + str(path))
    return path

def identity(value):
    path = allowed_file(value)
    data = path.read_bytes()
    data.decode('utf-8', errors='strict')
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
    }

def read_json(path):
    return json.loads(allowed_file(path).read_text(encoding='utf-8'))

def names(directory):
    return sorted(str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file())

def check_identity(path, expected):
    actual = identity(path)
    if actual != expected:
        raise ValueError('Identity mismatch: ' + str(path))
    return actual

def check_sources():
    objects = {}
    statement_count = 0
    def bind(path, expected):
        nonlocal statement_count
        path = allowed_file(path)
        actual = check_identity(path, expected)
        statement_count += 1
        if str(path) in objects and objects[str(path)] != actual:
            raise ValueError('Conflicting metadata: ' + str(path))
        objects[str(path)] = actual
    for path, expected in ANCHORS.items():
        bind(path, expected)
    frozen = read_json(REVIEW / 'review-freeze.json')
    for item in frozen['bound_objects']:
        bind(item['path'], item['identity'])
    old = read_json(REVIEW / 'candidate-reception.json')
    supplemental = read_json(REVIEW / 'supplemental-reading-evidence.json')
    for document in (old, supplemental):
        for item in document['bound_objects']:
            bind(item['path'], item['identity'])
    if len(old['bound_objects']) != 100 or len(supplemental['bound_objects']) != 2:
        raise ValueError('Unexpected received binding counts')
    review_names = sorted([str(Path(i['path']).relative_to(REVIEW)) for i in frozen['bound_objects']] + ['review-freeze.json'])
    sets = [(REVIEW, review_names), (CANDIDATE, old['candidate_files']), (PREPARATION, old['unchanged_preparation_files'])]
    for directory, expected in sets:
        if names(directory) != sorted(expected):
            raise ValueError('Resident set mismatch: ' + str(directory))
    equalities = []
    for item in old['peer_same_bytes']:
        equalities.append([item['candidate'], item['own_fully_read_preparation']])
    equalities.append([
        str(BASE / 'oct11-selected-spin-route/rpf-review-author-acceptance/selected-author-acceptance.md'),
        str(BASE / 'oct11-main-frontier-audit/bcr-review-preparation/received-rpf-author-acceptance/selected-author-acceptance.md'),
    ])
    for left, right in equalities:
        if allowed_file(left).read_bytes() != allowed_file(right).read_bytes():
            raise ValueError('Whole-byte equality mismatch')
    report = (REVIEW / 'complete-independent-review.md').read_text(encoding='utf-8')
    for literal in ('d85cb8935608d56d416fb147a186bc1c3a20ec8abcc1299f1564b70dd7c073dc', ANCHORS[CANDIDATE / 'candidate-freeze.json']['sha256']):
        if literal not in report:
            raise ValueError('Missing exact candidate target in review')
    return {
        'UTC': utc(), 'actor': '/root/positive_response_recovery',
        'scope': 'Direct identity reception only. Historical reviewer reading and proof votes are not inherited.',
        'counts': {'distinct_objects': len(objects), 'identity_statements': statement_count,
                   'identity_fields': 6 * statement_count, 'resident_sets': 3,
                   'whole_byte_equalities': len(equalities), 'literal_review_targets': 2},
        'bound_objects': [{'path': path, 'identity': objects[path]} for path in sorted(objects)],
        'resident_sets': [{'directory': str(directory), 'files': sorted(expected)} for directory, expected in sets],
        'whole_byte_equalities': equalities, 'differences': 0,
    }

def save_exclusive(path, value):
    if path.parent != HERE:
        raise ValueError('Writing is restricted to this new reception directory')
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')

def same_receipt(current, old):
    for key in ('counts', 'bound_objects', 'resident_sets', 'whole_byte_equalities', 'differences'):
        if current[key] != old[key]:
            raise ValueError('Source receipt changed: ' + key)

mode = sys.argv[1] if len(sys.argv) == 2 else ''
if mode == 'capture':
    result = check_sources()
    save_exclusive(RECEIPT, result)
    print(json.dumps({'mode': mode, 'UTC': utc(), 'counts': result['counts'], 'differences': 0}))
elif mode == 'seal':
    same_receipt(check_sources(), read_json(RECEIPT))
    if FREEZE.exists():
        raise ValueError('Freeze already exists')
    members = [{'path': str(HERE / name), 'identity': identity(HERE / name)} for name in names(HERE)]
    result = {'UTC': utc(), 'actor': '/root/positive_response_recovery',
              'scope': 'Actual author reception of the one whole BGR review; zero new independent votes.',
              'members': members, 'resident_files_including_freeze': len(members) + 1,
              'source_receipt': str(RECEIPT), 'differences': 0}
    save_exclusive(FREEZE, result)
    print(json.dumps({'mode': mode, 'UTC': utc(), 'freeze': identity(FREEZE), 'files': len(members) + 1, 'differences': 0}))
elif mode == 'check':
    same_receipt(check_sources(), read_json(RECEIPT))
    frozen = read_json(FREEZE)
    for item in frozen['members']:
        check_identity(item['path'], item['identity'])
    expected = sorted([str(Path(i['path']).relative_to(HERE)) for i in frozen['members']] + ['acceptance-freeze.json'])
    if names(HERE) != expected:
        raise ValueError('Acceptance resident set changed')
    print(json.dumps({'mode': mode, 'UTC': utc(), 'files': len(expected), 'differences': 0}))
else:
    raise ValueError('Use exactly capture, seal or check')
