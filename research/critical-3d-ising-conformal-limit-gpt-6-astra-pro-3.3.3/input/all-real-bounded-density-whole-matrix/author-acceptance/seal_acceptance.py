from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

base = Path('/workspace/scratch/028fc82c1e64')
packet = base / 'oct12-all-real-bounded-matrix-author-acceptance'
review = base / 'oct12-all-real-bounded-matrix-complete-review'
destination = packet / 'author-acceptance-freeze.json'
if destination.exists():
    raise SystemExit('Refuse to replace a frozen packet')

def identity(path):
    raw = path.read_bytes()
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

pins = [
    (packet / 'direct-review-reception.json', 'fd03ff70149cd530013986dbc8de56c882781b011c246b5985c762280d4835ee'),
    (review / 'review-freeze.json', '91d0cc4b154681cd598e4033967bf34695f46c240c9e2c7bae423c6fb30b19d0'),
]
for path, expected in pins:
    if identity(path)['sha256'] != expected:
        raise SystemExit('Pinned source changed: ' + str(path))
receipt = json.loads((packet / 'direct-review-reception.json').read_text())
review_freeze = json.loads((review / 'review-freeze.json').read_text())
external = [{'path': str(review / 'review-freeze.json'), 'identity': identity(review / 'review-freeze.json')}]
for row in review_freeze['bound_objects']:
    actual = identity(Path(row['path']))
    if actual != row['identity']:
        raise SystemExit('Direct source changed: ' + row['path'])
    external.append({'path': row['path'], 'identity': actual})
sets = []
for row in receipt['file_sets']:
    root = Path(row['root'])
    actual = sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file())
    if actual != row['expected']:
        raise SystemExit('Protected file set changed: ' + str(root))
    sets.append({'root': str(root), 'files': actual})
names = ['actual-author-acceptance.md', 'actual-reading-and-execution.md',
         'direct-review-reception.json', 'final-readback.md', 'opening-and-role.md',
         'receive_review.py', 'seal_acceptance.py']
actual_names = sorted(p.relative_to(packet).as_posix() for p in packet.rglob('*') if p.is_file())
if actual_names != sorted(names):
    raise SystemExit('Unexpected author packet file set')
members = [{'path': name, 'identity': identity(packet / name)} for name in sorted(names)]
value = {'unit': 'Ising 3.3.3', 'actor': '/root', 'role': 'Actual original ARB application author',
         'frozen_utc': datetime.now(timezone.utc).isoformat(),
         'disposition': 'Accept unchanged ARB-v1 and its complete independent review',
         'complete_review_votes_received': 1, 'root_independent_votes': 0,
         'required_corrections': 0, 'blockers': 0, 'unresolved_objections': 0,
         'review_repairs': 0, 'original_problem': 'OPEN',
         'members': members, 'external_bindings': external, 'protected_file_sets': sets,
         'own_resident_files_including_freeze': len(names) + 1,
         'actual_seal_checks': {'pins': len(pins), 'direct_source_identities': len(review_freeze['bound_objects']),
                                'protected_file_sets': len(sets), 'own_file_set': 1, 'differences': 0},
         'received_helpers_executed': 0, 'mathematical_program': False,
         'next_step': 'Actual whole freeze read and later additive publication; neither is self-certified here.'}
destination.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'frozen_utc': value['frozen_utc'], 'checks': value['actual_seal_checks'],
                  'members': len(members), 'external_bindings': len(external),
                  'freeze_identity': identity(destination),
                  'acceptance_identity': identity(packet / 'actual-author-acceptance.md')}, ensure_ascii=False))
