"""Final author metadata binding only. No mathematical calculation or test."""
from pathlib import Path
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'finite-fault-correlation-followup'

def identity(p):
    b = p.read_bytes()
    return {'path': str(p.relative_to(OUT)), 'bytes': len(b),
            'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

sources = json.loads((OUT/'sources-and-scope.json').read_text())
checked = []
for r in sources['source_records']:
    p = OUT/r['packet_path']
    actual = identity(p)
    for key in ('bytes', 'LF', 'CR', 'sha256', 'git_blob'):
        assert actual[key] == r[key], (r['label'], key)
    assert p.read_bytes() == Path(r['original_local_path']).read_bytes()
    checked.append({'label': r['label'], 'copy_equals_original': True,
                    'fixed_snapshot_blob_match': True, **actual})
main = OUT/'relative-finite-fault-correlations-and-core-kl.md'
assert identity(main)['CR'] == 0
assert not (OUT/'freeze.json').exists(), 'Do not mutate an existing author freeze'
evidence = {'kind': 'identity evidence, not mathematical verification',
            'source_checks': checked, 'mathematical_programs': 0,
            'metadata_execution_order': 3,
            'prior_metadata_attempts': 'First prepare assertion failed on an overstrict /work/ review-path assumption; second corrected prepare completed. This is the third metadata run.'}
(OUT/'identity-evidence.json').write_text(json.dumps(evidence, indent=2)+'\n')
objects = [identity(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name != 'freeze.json']
freeze = {'schema': 'FF-author-freeze-v1', 'status': 'author frozen, pending full separate nonauthor review',
          'author': '/root/transport_review', 'main': str(main.relative_to(OUT)),
          'independent_review_votes_in_this_packet': 0, 'mathematical_programs': 0,
          'metadata_runs': 3, 'metadata_failures': 1,
          'role_note': 'Root independently overlapped the entropy application after the author had sent it; no retroactive seed attribution; root not independent reviewer. See contribution ledger.',
          'objects': objects}
(OUT/'freeze.json').write_text(json.dumps(freeze, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'main': identity(main), 'freeze': identity(OUT/'freeze.json'),
                  'bound_objects': len(objects), 'total_files': len(objects)+1}, indent=2))
