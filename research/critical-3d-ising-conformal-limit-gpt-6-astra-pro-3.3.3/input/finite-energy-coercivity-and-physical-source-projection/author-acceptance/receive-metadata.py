from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

# Fresh metadata-only receiver authored in this response stage.
# No received code is imported, executed, sourced or adapted.
OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fep-review-author-response')
REV = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review')
NOTE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-postfreeze-reading-note')
CAND = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate')

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

checks = []
def check(kind, path, actual, expected):
    checks.append({'kind': kind, 'path': str(path), 'actual': actual,
                   'expected': expected, 'equal': actual == expected})

definitions = [
    ('review', REV, 'review-freeze.json', 'bound_files',
     '6d23d0192deb4726a4af7ae17f22aa8aee776630635de0bee5319525da85937e', 92, 15),
    ('note', NOTE, 'note-freeze.json', 'bindings',
     '211aa53a868724ada764e3764acd3e26b83bfc2d5a107fb3e38124f1a8a72865', 6, 3),
    ('candidate', CAND, 'candidate-freeze.json', 'bound_files',
     '5a265fbc88ceeb5200ae3d7eff412c4a8dc1ea898d0d7f1e73bffd6ab298ff81', 57, 13)
]
packages = []
manifests = {}
for label, directory, filename, key, sha, count, resident_count in definitions:
    freeze_path = directory / filename
    freeze_identity = identity(freeze_path)
    manifest = read_json(freeze_path)
    manifests[label] = manifest
    check('formal-freeze-sha256', freeze_path, freeze_identity['sha256'], sha)
    entries = manifest[key]
    check('bound-count', freeze_path, len(entries), count)
    check('manifest-bound-count', freeze_path, manifest['bound_count'], count)
    actual_names = sorted(str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file())
    expected_names = sorted(manifest['resident_files_including_freeze'])
    check('exact-resident-file-set', directory, actual_names, expected_names)
    check('resident-file-count', directory, len(actual_names), resident_count)
    direct = []
    for index, entry in enumerate(entries):
        original = Path(entry['path'])
        measured = identity(original)
        check('direct-bound-identity', original, measured, entry['identity'])
        direct.append({'index': index, 'path': str(original), 'location': entry['location'],
                       'identity': measured})
    packages.append({'label': label, 'directory': str(directory),
                     'freeze_path': str(freeze_path), 'freeze_identity': freeze_identity,
                     'bound_count': len(entries), 'resident_files': actual_names,
                     'direct_objects': direct})

review = manifests['review']
candidate = manifests['candidate']
for label, record in [('review-main', review['main']), ('candidate-main', candidate['main']),
                      ('review-target-candidate', review['target_candidate']),
                      ('review-old-preparation', review['old_independent_preparation'])]:
    check(label, record['path'], identity(Path(record['path'])), record['identity'])

ledger = read_json(REV / 'object-reading-ledger.json')
review_external = {x['path']: x['identity'] for x in review['bound_files'] if x['location'] == 'external'}
check('ledger-record-count', REV / 'object-reading-ledger.json', len(ledger['records']), 78)
check('ledger-path-set', REV / 'object-reading-ledger.json',
      sorted(x['path'] for x in ledger['records']), sorted(review_external))
for entry in ledger['records']:
    check('ledger-direct-frozen-identity', entry['path'], entry['identity'], review_external[entry['path']])

reuse = read_json(REV / 'own-source-reuse.json')
check('reviewer-personal-reuse-count', REV / 'own-source-reuse.json', len(reuse['records']), 30)
for entry in reuse['records']:
    check('reuse-candidate-source-bytes', entry['candidate_path'],
          identity(Path(entry['candidate_path'])), entry['identity'])

differences = [x for x in checks if not x['equal']]
if differences:
    raise RuntimeError(json.dumps(differences, ensure_ascii=False, indent=2))

copies = []
for label, directory, filename, key, sha, count, resident_count in definitions[:2]:
    destination = OUT / 'received' / label
    destination.mkdir(parents=True, exist_ok=False)
    names = manifests[label]['resident_files_including_freeze']
    for name in names:
        original = directory / name
        copied = destination / name
        copied.parent.mkdir(parents=True, exist_ok=True)
        with copied.open('xb') as stream:
            stream.write(original.read_bytes())
        check('resident-copy', copied, identity(copied), identity(original))
        copies.append({'original': str(original), 'copy': str(copied), 'identity': identity(copied)})

result = {'actor': '/root/source_response_route',
          'recorded_utc': datetime.now(timezone.utc).isoformat(),
          'kind': 'Fresh author-response direct byte and member intake; not mathematical testing',
          'packages': packages, 'copies': copies, 'checks': checks,
          'check_count': len(checks), 'difference_count': sum(not x['equal'] for x in checks),
          'semantic_reading_inferred': False, 'received_helper_execution': 0,
          'mathematical_programs': 0}
with (OUT / 'direct-intake-verification.json').open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'recorded_utc': result['recorded_utc'], 'checks': result['check_count'],
                  'differences': result['difference_count'], 'copies': len(copies),
                  'packages': [{'label': p['label'], 'bound_count': p['bound_count'],
                                'resident_count': len(p['resident_files'])} for p in packages]},
                 ensure_ascii=False))
