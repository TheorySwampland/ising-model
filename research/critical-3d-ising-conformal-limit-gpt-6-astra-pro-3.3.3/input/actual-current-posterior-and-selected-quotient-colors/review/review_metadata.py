"""Selfwritten APQ review metadata only; no mathematical operations or received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'oct12-actual-posterior-complete-review'
CANDIDATE = ROOT / 'oct12-post-wmj-original-response-floor'
FIELDS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')

def identity(path):
    path = Path(path)
    data = path.read_bytes()
    return {
        'path': str(path),
        'bytes': len(data),
        'lf': data.count(b'\n'),
        'cr': data.count(b'\r'),
        'final_lf': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
    }

def compare(expected, actual):
    return [{'field': field, 'expected': expected[field], 'actual': actual[field]}
            for field in FIELDS if field in expected and expected[field] != actual[field]]

def write_new(name, value):
    path = OUT / name
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    return identity(path)

def receive():
    freeze_path = CANDIDATE / 'candidate-freeze.json'
    freeze = json.loads(freeze_path.read_text(encoding='utf-8'))
    expected_freeze = {
        'bytes': 19190, 'lf': 498, 'cr': 0, 'final_lf': True,
        'sha256': '5e7126ae43a33fd69f821c2e804b7a0827823e92087ef9848c881e48b9d2e076',
        'git_blob': 'e2d80461e692cbe14bae645829aee6be62832469',
    }
    rows = []
    rows.append({'role': 'submitted_freeze', 'actual': identity(freeze_path), 'expected': expected_freeze})
    for item in freeze['members']:
        rows.append({'role': 'candidate_member', 'expected': item, 'actual': identity(item['path'])})
    external = freeze['external_bindings']
    for item in external:
        rows.append({'role': 'candidate_external_binding', 'expected': item, 'actual': identity(item['path'])})
    expected_paths = {str(freeze_path)} | {item['path'] for item in freeze['members']}
    actual_paths = {str(p) for p in CANDIDATE.rglob('*') if p.is_file()}
    mismatch = []
    for row in rows:
        row['differences'] = compare(row['expected'], row['actual'])
        mismatch.extend({'path': row['actual']['path'], **entry} for entry in row['differences'])
    if expected_paths != actual_paths:
        mismatch.append({'field': 'candidate_file_set', 'missing': sorted(expected_paths - actual_paths),
                         'extra': sorted(actual_paths - expected_paths)})
    result = {
        'reviewer': '/root/p70_source_recovery', 'candidate': 'APQ-v1',
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'method': 'Direct actual-byte identities; received JSON is data only. No source-helper execution.',
        'objects': rows, 'object_count': len(rows),
        'candidate_resident_files': len(actual_paths), 'external_bindings': len(external),
        'candidate_file_set_matches': expected_paths == actual_paths,
        'differences': mismatch, 'difference_count': len(mismatch),
        'semantic_reading': 'Identity checks do not imply complete semantic reading.',
    }
    result_id = write_new('candidate-and-source-identities.json', result)
    print(json.dumps({'operation': 'receive', 'objects': len(rows), 'candidate_files': len(actual_paths),
                      'external_bindings': len(external), 'differences': len(mismatch), 'output': result_id}))
    if mismatch:
        raise SystemExit(1)

def support():
    spec = json.loads((OUT / 'supplemental-source-spec.json').read_text(encoding='utf-8'))
    rows = []
    differences = []
    for expected in spec['objects']:
        actual = identity(expected['path'])
        changes = compare(expected, actual)
        rows.append({'role': 'reviewer_supplemental_source_binding', 'expected': expected,
                     'actual': actual, 'differences': changes})
        differences.extend({'path': actual['path'], **entry} for entry in changes)
    result = {'created_utc': datetime.now(timezone.utc).isoformat(), 'objects': rows,
              'object_count': len(rows), 'differences': differences, 'difference_count': len(differences),
              'semantic_scope': 'Exact identities preserve the distinct earlier personal reading and present reread scopes.'}
    output = write_new('supplemental-source-identities.json', result)
    print(json.dumps({'operation': 'support', 'objects': len(rows), 'differences': len(differences), 'output': output}))
    if differences:
        raise SystemExit(1)

def seal():
    reception = json.loads((OUT / 'candidate-and-source-identities.json').read_text(encoding='utf-8'))
    supplement = json.loads((OUT / 'supplemental-source-identities.json').read_text(encoding='utf-8'))
    rebound = []
    differences = []
    for old in reception['objects'] + supplement['objects']:
        actual = identity(old['actual']['path'])
        changes = compare(old['actual'], actual)
        rebound.append({'role': old['role'], 'actual': actual, 'differences': changes})
        differences.extend({'path': actual['path'], **entry} for entry in changes)
    expected_candidate_paths = {row['actual']['path'] for row in reception['objects']
                                if row['role'] in ('submitted_freeze', 'candidate_member')}
    actual_candidate_paths = {str(p) for p in CANDIDATE.rglob('*') if p.is_file()}
    if expected_candidate_paths != actual_candidate_paths:
        differences.append({'field': 'candidate_file_set',
                            'missing': sorted(expected_candidate_paths - actual_candidate_paths),
                            'extra': sorted(actual_candidate_paths - expected_candidate_paths)})
    if differences:
        print(json.dumps({'operation': 'seal', 'differences': differences}))
        raise SystemExit(1)
    members = [identity(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name != 'review-freeze.json']
    result = {
        'reviewer': '/root/p70_source_recovery', 'candidate': 'APQ-v1',
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'state': 'Complete review frozen; verdict and exact scope are in complete-independent-review.md.',
        'members': members, 'member_count': len(members), 'resident_files_including_freeze': len(members) + 1,
        'external_actual_bindings': rebound, 'external_recheck_objects': len(rebound),
        'external_recheck_differences': differences,
        'candidate_file_set_matches': expected_candidate_paths == actual_candidate_paths,
        'execution_scope': 'Only this selfwritten fully read metadata program; no mathematical code, no received code execution.',
        'self_hash_policy': 'The freeze does not recursively contain its own identity; actual identity is printed after writing.',
    }
    print(json.dumps({'operation': 'seal', 'external_objects': len(rebound), 'differences': 0,
                      'members': len(members), 'freeze': write_new('review-freeze.json', result)}))

if len(sys.argv) != 2 or sys.argv[1] not in ('receive', 'support', 'seal'):
    raise SystemExit('usage: review_metadata.py receive|support|seal')
if sys.argv[1] == 'receive':
    receive()
elif sys.argv[1] == 'support':
    support()
else:
    seal()
