from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64').resolve()
OUT = BASE / 'oct12-conditional-color-author-acceptance'
REVIEW = BASE / 'oct12-conditional-color-complete-review'
CANDIDATE = BASE / 'oct12-original-surplus-variance-route'
WMJ = BASE / 'oct12-whole-matrix-complete-review' / 'review-freeze.json'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
ALIASES = {'lf': 'LF', 'cr': 'CR', 'final_lf': 'final_LF'}

def clock():
    return datetime.now(timezone.utc).isoformat()

def safe_path(value):
    path = Path(value)
    path = (BASE / path).resolve() if not path.is_absolute() else path.resolve()
    if not path.is_relative_to(BASE):
        raise ValueError('Path outside the task workspace')
    return path

def read_identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    measured = {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
    }
    return data, measured

def write_new(path, payload):
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write('\n')

def file_names(directory):
    return sorted(str(path.relative_to(directory)) for path in directory.rglob('*') if path.is_file())

def check_identity(checks, observed, label, path, expected):
    path = safe_path(path)
    data, actual = read_identity(path)
    wanted = {ALIASES.get(key, key): value for key, value in expected.items()}
    if not wanted or any(key not in FIELDS for key in wanted):
        raise ValueError('Unexpected identity key')
    ok = all(actual[key] == value for key, value in wanted.items())
    checks.append({'label': label, 'path': str(path.relative_to(BASE)), 'ok': ok})
    if not ok:
        raise ValueError(json.dumps({'label': label, 'expected': wanted, 'actual': actual}))
    observed[str(path.relative_to(BASE))] = {'identity': actual, 'data': data}
    return actual

def check_file_set(checks, directory, expected, label):
    actual = file_names(directory)
    ok = actual == sorted(expected)
    checks.append({'label': label, 'path': str(directory.relative_to(BASE)), 'ok': ok})
    if not ok:
        raise ValueError(json.dumps({'label': label, 'expected': expected, 'actual': actual}))

def intake():
    if (OUT / 'intake-identities.json').exists() or (OUT / 'received-review').exists():
        raise ValueError('Intake already exists')
    checks, observed = [], {}
    check_identity(checks, observed, 'root review freeze pin', REVIEW / 'review-freeze.json', {
        'bytes': 25693, 'LF': 739, 'CR': 0, 'final_LF': True,
        'sha256': '749e21b2fdbf30d8678a35e0d3594d1daadc35a461c6329c57fc23e57520f27f',
        'git_blob': '1244b9557af107b936aead35ae4c1198216a2106'})
    check_identity(checks, observed, 'root complete review pin', REVIEW / 'complete-independent-review.md', {
        'bytes': 30579, 'LF': 204, 'CR': 0, 'final_LF': True,
        'sha256': 'f6e04127763f0ef23ac5490f6cf53486d83861086e4113b25964292d5098bf6d',
        'git_blob': '161e31c777b75a4a5eb0d8d121d6a7d48ad49904'})
    freeze = json.loads((REVIEW / 'review-freeze.json').read_text())
    if len(freeze['bound_objects']) != 59:
        raise ValueError('Unexpected review binding count')
    for row in freeze['bound_objects']:
        check_identity(checks, observed, 'review binding', row['path'], row['identity'])
    check_file_set(checks, REVIEW, freeze['resident_files'], 'complete independent review file set')
    check_identity(checks, observed, 'own original candidate freeze pin', CANDIDATE / 'candidate-freeze.json', {
        'bytes': 11267, 'LF': 367, 'CR': 0, 'final_LF': True,
        'sha256': '39cfb96a16b3bd2b2e9ef20b71393809ebf90120bc48eb4c8bc48732e51adcdd',
        'git_blob': '479b61e5e319bf2dbb27c8ad62a05856079b0f22'})
    check_identity(checks, observed, 'own original candidate main pin', CANDIDATE / 'conditional-quotient-colors-and-the-original-variance-surplus.md', {
        'bytes': 27672, 'LF': 358, 'CR': 0, 'final_LF': True,
        'sha256': '3af40800ed3d1c6608d70799a79c0496ea8a6ca0653ade4e808905656169f6e1',
        'git_blob': 'b7d0cecd7c6680dfd25f72abae45b0544cd60eb2'})
    candidate = json.loads((CANDIDATE / 'candidate-freeze.json').read_text())
    for row in candidate['members']:
        check_identity(checks, observed, 'own candidate declared member', CANDIDATE / row['relative_path'], row['identity'])
    candidate_files = sorted([row['relative_path'] for row in candidate['members']] + ['candidate-freeze.json'])
    check_file_set(checks, CANDIDATE, candidate_files, 'complete original candidate file set')
    check_identity(checks, observed, 'preceding WMJ review freeze boundary', WMJ, {
        'bytes': 33369, 'LF': 923, 'CR': 0, 'final_LF': True,
        'sha256': '11bfe716f2be03ba87b018c32d06b0bd5f56daad31412acd4eec2d3d107cc239',
        'git_blob': '76d85d1bbad711da5ef2d60a32d5408ec0f386c5'})
    snapshots = []
    (OUT / 'received-review').mkdir()
    for name in freeze['resident_files']:
        original = str((REVIEW / name).relative_to(BASE))
        target = OUT / 'received-review' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as handle:
            handle.write(observed[original]['data'])
        snapshots.append({'original': original, 'snapshot': str(target.relative_to(BASE)), 'identity': observed[original]['identity']})
    result = {
        'actor': '/root/p70_source_recovery', 'role': 'actual CQA author reception; acceptance pending complete reading',
        'formed_utc': clock(), 'check_count': len(checks), 'difference_count': 0, 'checks': checks,
        'original_bindings': [{'path': path, 'identity': observed[path]['identity']} for path in sorted(observed)],
        'snapshot_register': snapshots, 'review_file_set': sorted(freeze['resident_files']),
        'candidate_file_set': candidate_files, 'scope': 'Text identities only; no mathematical or received-code execution',
    }
    write_new(OUT / 'intake-identities.json', result)
    print(json.dumps({'formed_utc': result['formed_utc'], 'checks': len(checks), 'differences': 0,
                      'original_bindings': len(observed), 'exact_review_snapshots': len(snapshots)}))

def seal():
    if (OUT / 'acceptance-freeze.json').exists():
        raise ValueError('Acceptance is already frozen')
    receipt = json.loads((OUT / 'intake-identities.json').read_text())
    checks, observed = [], {}
    for row in receipt['original_bindings']:
        check_identity(checks, observed, 'unchanged original binding', row['path'], row['identity'])
    for row in receipt['snapshot_register']:
        check_identity(checks, observed, 'unchanged exact review snapshot', row['snapshot'], row['identity'])
    check_file_set(checks, REVIEW, receipt['review_file_set'], 'unchanged review file set')
    check_file_set(checks, CANDIDATE, receipt['candidate_file_set'], 'unchanged candidate file set')
    members = []
    for name in file_names(OUT):
        _, current = read_identity(OUT / name)
        if current['CR'] or not current['final_LF']:
            raise ValueError('Resident text CR or terminal-LF failure: ' + name)
        members.append({'path': name, 'identity': current})
    result = {
        'actor': '/root/p70_source_recovery', 'unit': 'Ising 3.3.3',
        'role': 'actual author acceptance of the complete CQA-v1 independent review',
        'frozen_utc': clock(), 'author_response': 'actual-author-acceptance.md',
        'new_independent_votes_by_this_author': 0, 'original_problem': 'OPEN',
        'mathematical_programs': 0, 'received_programs_executed': 0, 'remote_operations': 0,
        'final_checks': checks, 'final_check_count': len(checks), 'difference_count': 0,
        'members': members, 'member_count_excluding_freeze': len(members),
        'resident_files_including_freeze': len(members) + 1,
    }
    write_new(OUT / 'acceptance-freeze.json', result)
    print(json.dumps({'frozen_utc': result['frozen_utc'], 'checks': len(checks), 'differences': 0,
                      'members': len(members), 'files_including_freeze': len(members) + 1,
                      'freeze_identity': read_identity(OUT / 'acceptance-freeze.json')[1],
                      'response_identity': read_identity(OUT / 'actual-author-acceptance.md')[1]}))

if len(sys.argv) != 2 or sys.argv[1] not in ('intake', 'seal'):
    raise SystemExit('Choose metadata-only intake or seal')
if sys.argv[1] == 'intake':
    intake()
else:
    seal()
