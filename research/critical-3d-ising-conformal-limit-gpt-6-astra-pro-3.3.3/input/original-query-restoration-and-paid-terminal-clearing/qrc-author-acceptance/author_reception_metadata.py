"""Author-written QRC reception metadata; no mathematical calculation."""

from datetime import datetime, timezone
from hashlib import sha1, sha256
import json
from pathlib import Path
import sys


BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'oct12-qrc-author-review-acceptance'
REVIEW = BASE / 'oct12-qrc-complete-review'
AUTHOR = BASE / 'oct12-positive-response-recovery'
PIN = 'ba85d911591cc2ca3697d63dfff42b4560fb42c5e7a5fd06655cf35fe775318e'


def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    prefix = b'blob ' + str(len(data)).encode('ascii') + b'\x00'
    return {'bytes': len(data), 'LF': data.count(b'\n'),
            'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
            'sha256': sha256(data).hexdigest(),
            'git_blob': sha1(prefix + data).hexdigest()}


def inventory(path):
    return sorted(str(p.relative_to(path)) for p in path.rglob('*') if p.is_file())


def verify_received():
    freeze_path = REVIEW / 'review-freeze.json'
    freeze = json.loads(freeze_path.read_text(encoding='utf-8'))
    candidate = json.loads((AUTHOR / 'qrc-freeze.json').read_text(encoding='utf-8'))
    checks = []
    for row in freeze['bound_objects']:
        actual = identity(Path(row['path']))
        checks.append({'kind': 'bound_file', 'path': row['path'],
                       'expected': row['identity'], 'actual': actual,
                       'ok': actual == row['identity']})
    actual_freeze = identity(freeze_path)
    checks.append({'kind': 'parent_freeze_pin', 'path': str(freeze_path),
                   'expected_sha256': PIN, 'actual': actual_freeze,
                   'ok': actual_freeze['sha256'] == PIN})
    expected_author = sorted([row['relative_path'] for row in candidate['members']]
                             + ['qrc-freeze.json'])
    for directory, expected in [(AUTHOR, expected_author),
                                (REVIEW, sorted(freeze['resident_files']))]:
        actual = inventory(directory)
        checks.append({'kind': 'resident_set', 'path': str(directory),
                       'expected': expected, 'actual': actual, 'ok': actual == expected})
    differences = [row for row in checks if not row['ok']]
    return {'actor': '/root/positive_response_recovery', 'unit': 'Ising 3.3.3',
            'checked_at_utc': datetime.now(timezone.utc).isoformat(),
            'scope': 'Finite bytes, JSON identity declarations and resident sets only',
            'checks': checks, 'check_count': len(checks),
            'differences': differences, 'mathematical_programs': 0,
            'received_program_operations': 0}


def save(name, value):
    path = HERE / name
    if path.exists():
        raise RuntimeError('Refusing to overwrite: ' + str(path))
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return path


mode = sys.argv[1]
receipt = verify_received()
if receipt['differences']:
    print(json.dumps({'mode': mode, 'differences': receipt['differences']}, ensure_ascii=False))
    raise SystemExit(1)
if mode == 'receive':
    output = save('direct-author-reception.json', receipt)
elif mode == 'seal':
    members = [{'relative_path': name, 'identity': identity(HERE / name)}
               for name in inventory(HERE)]
    inputs = [{'path': str(path), 'identity': identity(path)} for path in [
        AUTHOR / 'query-restoration-variance-and-paid-terminal-clearing.md',
        AUTHOR / 'qrc-freeze.json', REVIEW / 'complete-independent-review.md',
        REVIEW / 'review-freeze.json']]
    result = {'actor': '/root/positive_response_recovery', 'unit': 'Ising 3.3.3',
              'candidate': 'QRC-v1', 'role': 'Actual original-author reception; no review vote',
              'decision': 'Accept complete review without candidate change; original goal OPEN',
              'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
              'members': members, 'direct_inputs': inputs,
              'preservation_recheck': {'check_count': receipt['check_count'],
                                       'differences': receipt['differences']},
              'new_independent_votes_by_this_actor': 0,
              'received_program_operations': 0, 'mathematical_programs': 0}
    output = save('author-acceptance-freeze.json', result)
else:
    raise ValueError('Expected receive or seal')
print(json.dumps({'mode': mode, 'output': str(output), 'identity': identity(output),
                  'check_count': receipt['check_count'], 'differences': []}, ensure_ascii=False))
