"""QPF UV metadata ordinal 2: select exact own historical records only.

No source mathematics is evaluated. No received helper is imported/executed.
No candidate or authority-freeze path outside this explicit own list is opened.
"""
from pathlib import Path
import datetime
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route')
OUT = BASE / 'qpf-review-preparation'
ANCHORS = [
    ('even-overlap-review-preparation/source-scope.json', 'preparation-freeze.json'),
    ('fnc-review/final-source-object-coverage.json', 'review-freeze.json'),
    ('ppd-review-preparation/source-scope.json', 'preparation-freeze.json'),
    ('ppd-review/source-object-coverage.json', 'review-freeze.json'),
    ('acw-review/source-object-coverage.json', 'review-freeze.json'),
    ('bfv-review/final-source-object-coverage.json', 'review-freeze.json'),
    ('ssg-review/coverage.json', 'review-freeze.json'),
]

def ident(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def sha_of(obj):
    if not isinstance(obj, dict):
        return None
    return obj.get('sha256') or (obj.get('identity', {}).get('sha256') if isinstance(obj.get('identity'), dict) else None)

def walk(obj, pointer=''):
    if isinstance(obj, dict):
        yield pointer, obj
        for key, value in obj.items():
            yield from walk(value, pointer + '/' + str(key).replace('~', '~0').replace('/', '~1'))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            yield from walk(value, pointer + '/' + str(index))

intake = json.loads((OUT / 'initial-intake.json').read_text())
targets = {row['identity']['sha256']: row for row in intake['rows'] if row['index'] >= 17}
anchor_rows = []
matches = {sha: [] for sha in targets}
for relative, freeze_name in ANCHORS:
    path = BASE / relative
    raw = json.loads(path.read_text())
    identity = ident(path)
    freeze = path.parent / freeze_name
    freeze_raw = json.loads(freeze.read_text())
    freeze_members = [{'pointer': pointer, 'record': obj} for pointer, obj in walk(freeze_raw)
                      if sha_of(obj) == identity['sha256'] and not pointer.endswith('/identity')]
    assert freeze_members, str(path)
    anchor_rows.append({'path': str(path), 'identity': identity,
                        'own_freeze_path': str(freeze), 'own_freeze_identity': ident(freeze),
                        'exact_freeze_member_records': freeze_members,
                        'current_scope': 'Only the selected matching records below and anchor header/navigation are semantically reread; remaining historical fields not claimed newly read.'})
    for pointer, obj in walk(raw):
        sha = sha_of(obj)
        if sha not in targets or pointer.endswith('/identity') or pointer.endswith('_identity'):
            continue
        matches[sha].append({'anchor_path': str(path), 'json_pointer': pointer, 'exact_record': obj})

rows = []
for sha, row in targets.items():
    rows.append({'source_index': row['index'], 'current_copy': row['own_copy'],
                 'identity': row['identity'], 'matching_own_prior_records': matches[sha],
                 'complete_prior_reading_not_inferred_from_identity_alone': True})
result = {'kind': 'Exact same-reader historical record candidates for QPF old-source preparation',
          'reader': '/root/source_response_route',
          'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'own_current_UV_metadata_ordinal': 2, 'old_anchors': anchor_rows,
          'records': rows, 'unmatched_indices': [row['source_index'] for row in rows if not row['matching_own_prior_records']],
          'own_old_helpers_run': 0, 'mathematical_programs': 0,
          'new_candidate_opened': False, 'old_objects_written': 0}
output = OUT / 'prior-reading-candidates.json'
assert not output.exists()
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'created': str(output), 'identity': ident(output),
                  'anchor_count': len(anchor_rows), 'target_count': len(rows),
                  'matches': [{'index': row['source_index'], 'count': len(row['matching_own_prior_records']),
                               'locations': [item['anchor_path'].split('/')[-2] + item['json_pointer'] for item in row['matching_own_prior_records']]}
                              for row in rows],
                  'unmatched_indices': result['unmatched_indices']}, ensure_ascii=False))
