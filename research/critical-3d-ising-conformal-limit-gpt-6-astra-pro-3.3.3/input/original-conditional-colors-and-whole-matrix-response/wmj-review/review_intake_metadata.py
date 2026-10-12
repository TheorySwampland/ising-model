from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'oct12-whole-matrix-complete-review'
AUTHOR = ROOT / 'oct12-query-restoration-positive-floor'
FIELDS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')

def identity(data):
    return {
        'bytes': len(data),
        'lf': data.count(b'\n'),
        'cr': data.count(b'\r'),
        'final_lf': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }

def local_path(value):
    path = (ROOT / value).resolve()
    path.relative_to(ROOT)
    if not path.is_file():
        raise ValueError('Not an existing local file: ' + value)
    return path

checks = []
captures = {}

def capture(value):
    path = local_path(value)
    data = path.read_bytes()
    relative = str(path.relative_to(ROOT))
    if relative in captures and captures[relative] != data:
        raise ValueError('A source changed during intake: ' + relative)
    captures[relative] = data
    return relative, identity(data)

def compare(label, actual, expected):
    relevant = {key: expected[key] for key in FIELDS}
    checks.append({'label': label, 'expected': relevant, 'actual': actual, 'ok': actual == relevant})

freeze_path = 'oct12-query-restoration-positive-floor/wmj-freeze.json'
freeze_relative, freeze_identity = capture(freeze_path)
compare('root-delivered freeze', freeze_identity, {
    'bytes': 19126, 'lf': 545, 'cr': 0, 'final_lf': True,
    'sha256': 'ae344e44656f3d416536705d634d2e7d255c76affe6325c4d6f22ff269c50a82',
    'git_blob': '7e14ad3203472d7fe5f3f265095ec26b96dca2b3',
})
freeze = json.loads(captures[freeze_relative])
member_paths = [item['path'] for item in freeze['members']]
if len(member_paths) != 15 or len(set(member_paths)) != 15:
    raise ValueError('Unexpected member count or duplicate member path')
for member in freeze['members']:
    relative, actual = capture(member['path'])
    local_path(relative).relative_to(AUTHOR)
    compare('member: ' + relative, actual, member)

main_path = 'oct12-query-restoration-positive-floor/actual-entry-positivity-and-whole-matrix-original-coefficient.md'
compare('root-delivered main', identity(captures[main_path]), {
    'bytes': 24031, 'lf': 251, 'cr': 0, 'final_lf': True,
    'sha256': '433d1f90fd610ec9032fae3a1bfcb0d5e175044159e2bdab82f6455db57ce671',
    'git_blob': '9b8b5a20579c91c1f3a5c185a54f480007437bef',
})
actual_set = sorted(str(path.relative_to(ROOT)) for path in AUTHOR.rglob('*') if path.is_file())
expected_set = sorted(member_paths + [freeze_path])
checks.append({'label': 'complete author file set', 'expected': expected_set, 'actual': actual_set, 'ok': expected_set == actual_set})

rows = freeze['source_rechecks']
if len(rows) != 18:
    raise ValueError('Unexpected bound source row count')
source_register = []
for row in rows:
    expected = row['expected']
    reported = row['actual']
    if expected['path'] != reported['path']:
        raise ValueError('Source expected/reported path mismatch')
    relative, actual = capture(expected['path'])
    compare('source expected: ' + row['source_id'], actual, expected)
    compare('source author-reported actual: ' + row['source_id'], actual, reported)
    source_register.append({'source_id': row['source_id'], 'path': relative, **actual})

differences = [item for item in checks if not item['ok']]
if differences:
    raise ValueError(json.dumps(differences, ensure_ascii=False))

received = OUT / 'received'
received.mkdir(exist_ok=False)
snapshot_register = []
for relative, data in sorted(captures.items()):
    target = received / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(data)
    snapshot_register.append({'original': relative, 'snapshot': str(target.relative_to(ROOT)), **identity(data)})

result = {
    'packet': 'WMJ-v1 independent complete-review intake',
    'reviewer': '/root/p70_source_recovery',
    'formed_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'Byte identities and snapshots only; no mathematical validation and no received code execution.',
    'check_count': len(checks),
    'difference_count': len(differences),
    'author_member_count': len(member_paths),
    'author_file_count_including_freeze': len(actual_set),
    'bound_source_rows': len(rows),
    'distinct_snapshot_count': len(snapshot_register),
    'checks': checks,
    'source_register': source_register,
    'snapshot_register': snapshot_register,
}
with (OUT / 'intake-identities.json').open('x', encoding='utf-8') as stream:
    json.dump(result, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps({key: result[key] for key in ('formed_utc', 'check_count', 'difference_count', 'author_member_count', 'author_file_count_including_freeze', 'bound_source_rows', 'distinct_snapshot_count')}, ensure_ascii=False))
