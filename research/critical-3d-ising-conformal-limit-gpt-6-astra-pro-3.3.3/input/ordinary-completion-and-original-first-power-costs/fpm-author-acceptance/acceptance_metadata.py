"""Own finite identity/reception/sealing utility; no mathematical computation."""
from pathlib import Path
import datetime
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'oct13-first-power-author-acceptance'
CANDIDATE = BASE / 'oct12-original-first-power-mixed-cost-route'
REVIEW = BASE / 'oct13-first-power-complete-review'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
MEMBERS = {'opening-and-role.md', 'acceptance_metadata.py', 'reception-identities.json',
           'actual-author-response.md', 'reading-and-source-scope.md', 'execution-and-final-readback.md'}
PINS = [
    (REVIEW / 'review-freeze.json', 19346, 537, '095b80f9f5c1ac4be350e316f4f3aa79ecf0bb34bdd94471b4ed6799acc65821', '36c8b2f33b063d1c41e6cc3a4caa6060fe3162e7'),
    (REVIEW / 'complete-independent-review.md', 28360, 210, '7ef8265881aa2ac5c2a83d08d3abddf826f3b0999b5c170daad0eadbe14a5fce', 'fa328db34954ab72862bb6360838e978e0cd371f'),
    (CANDIDATE / 'candidate-freeze.json', 10871, 48, '07bdafb1fa0ea0e6d829010683a9cdc210fd4570fe192a3f6fa7bbcad2b5efd1', '345fec90e05b2df73e309a049136bfac1fa10c90'),
    (CANDIDATE / 'original-first-power-marked-kernels-and-j-cost.md', 27757, 335, '1b70a356e6b1f56f57cb439e928b40534f74e12b0446b89a4633a01bee4116f0', '9fb6acb4dc20a1d331c080716a76b84195cdf99d'),
]

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def identity(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file() or not path.is_relative_to(BASE):
        raise ValueError('Not an allowed regular workspace file: ' + str(path))
    data = path.read_bytes()
    data.decode('utf-8')
    return dict(zip(FIELDS, (len(data), data.count(b'\n'), data.count(b'\r'), data.endswith(b'\n'),
        hashlib.sha256(data).hexdigest(), hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest())))

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def names(directory):
    return {str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()}

def write_new(path, value):
    if path.parent != HERE:
        raise ValueError('Write outside the new reception directory')
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def receive():
    measured, compared = {}, 0
    def check(path, expected):
        nonlocal compared
        key = str(path)
        if key not in measured:
            measured[key] = identity(Path(key))
        if set(expected) != set(FIELDS) or measured[key] != expected:
            raise ValueError('Identity mismatch: ' + key)
        compared += 1
    for path, size, lf, sha, blob in PINS:
        check(path, dict(zip(FIELDS, (size, lf, 0, True, sha, blob))))
    rf = read_json(REVIEW / 'review-freeze.json')
    cf = read_json(CANDIDATE / 'candidate-freeze.json')
    for row in rf['bound_members'] + rf['external_objects'] + cf['bound_objects'] + cf['direct_old_objects']:
        check(Path(row['path']), row['identity'])
    receipt = read_json(REVIEW / 'received-object-identities.json')
    for row in receipt['external_objects']:
        check(Path(row['path']), row['identity'])
    expected_review = {str(Path(r['path']).relative_to(REVIEW)) for r in rf['bound_members']} | {'review-freeze.json'}
    expected_candidate = {str(Path(r['path']).relative_to(CANDIDATE)) for r in cf['bound_objects']} | {'candidate-freeze.json'}
    if names(REVIEW) != expected_review or names(CANDIDATE) != expected_candidate:
        raise ValueError('An immutable packet file set differs')
    return {'UTC': now(), 'actor': '/root/blc_adoption_recovery', 'mode': 'actual original-author byte reception',
        'direct_distinct_objects': len(measured), 'six_field_binding_checks': compared,
        'immutable_file_sets': [{'path': str(REVIEW), 'count': len(expected_review)}, {'path': str(CANDIDATE), 'count': len(expected_candidate)}],
        'bound_objects': [{'path': key, 'identity': measured[key]} for key in sorted(measured)],
        'differences': [], 'scope': 'Direct supplied pins, review/candidate leaf bindings and immediate reception joins only; no ancestor inventory or historical execution replay.'}

mode = sys.argv[1] if len(sys.argv) == 2 else ''
if mode == 'receive':
    value = receive()
    target = HERE / 'reception-identities.json'
    write_new(target, value)
    print(json.dumps({'UTC': value['UTC'], 'distinct': value['direct_distinct_objects'], 'bindings': value['six_field_binding_checks'], 'sets': value['immutable_file_sets'], 'differences': [], 'saved': str(target), 'identity': identity(target)}))
elif mode == 'seal':
    value = receive()
    earlier = read_json(HERE / 'reception-identities.json')
    if value['bound_objects'] != earlier['bound_objects'] or names(HERE) != MEMBERS:
        raise ValueError('Reception changed or the own six-member set differs')
    freeze = {'schema': 'fpm-actual-original-author-acceptance-freeze-v1', 'UTC': now(), 'actor': '/root/blc_adoption_recovery',
        'status': 'Actual author accepts the entire unchanged FPM-v1 and complete nonauthor review at their exact stated scope.',
        'new_independent_votes': 0, 'required_changes': 0, 'optional_changes': 0, 'unresolved_blockers': 0, 'new_proof_repairs': 0,
        'bound_objects': [{'path': str(HERE / name), 'identity': identity(HERE / name)} for name in sorted(MEMBERS)],
        'resident_files_including_freeze': 7, 'direct_recheck_objects': value['direct_distinct_objects'], 'direct_recheck_bindings': value['six_field_binding_checks'],
        'immutable_file_sets': value['immutable_file_sets'], 'differences': [],
        'limits': 'All-real endpoint, positive original J and complete non-Gaussian conformal-limit goal OPEN; no received helper execution or old-file/remote write.'}
    target = HERE / 'author-acceptance-freeze.json'
    write_new(target, freeze)
    print(json.dumps({'UTC': freeze['UTC'], 'saved': str(target), 'identity': identity(target), 'rechecked_objects': value['direct_distinct_objects'], 'rechecked_bindings': value['six_field_binding_checks'], 'differences': []}))
elif mode == 'verify':
    freeze = read_json(HERE / 'author-acceptance-freeze.json')
    for row in freeze['bound_objects']:
        if identity(Path(row['path'])) != row['identity']:
            raise ValueError('Own frozen leaf mismatch: ' + row['path'])
    if names(HERE) != MEMBERS | {'author-acceptance-freeze.json'}:
        raise ValueError('Own frozen seven-file set differs')
    value = receive()
    if value['bound_objects'] != read_json(HERE / 'reception-identities.json')['bound_objects']:
        raise ValueError('External reception changed after sealing')
    print(json.dumps({'UTC': now(), 'own_members': len(MEMBERS), 'own_set': len(names(HERE)), 'external_objects': value['direct_distinct_objects'], 'external_bindings': value['six_field_binding_checks'], 'differences': [], 'freeze_identity': identity(HERE / 'author-acceptance-freeze.json'), 'response_identity': identity(HERE / 'actual-author-response.md')}))
else:
    raise ValueError('Choose receive, seal, or verify')
