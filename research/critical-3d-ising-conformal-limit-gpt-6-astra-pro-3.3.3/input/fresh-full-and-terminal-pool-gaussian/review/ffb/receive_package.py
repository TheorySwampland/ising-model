"""Reviewer-written metadata-only receipt; never imports or executes received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/ffb-review')
SOURCE = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/fresh-full-baseline')
EXPECTED_MANIFEST_SHA256 = '555dd8643458c01cf8d030c91035a7ea63fe7e80a8a938516c0a8a9d9a2c4520'
EXPECTED_PREP_SHA256 = '59ed36055d0f0bf13361e1ed20e77d477c0347f7d19eac921948c95bdc697278'

def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

manifest_bytes = (SOURCE/'candidate-freeze.json').read_bytes()
assert identity(manifest_bytes)['sha256'] == EXPECTED_MANIFEST_SHA256
manifest = json.loads(manifest_bytes)
assert len(manifest['files']) == 12
assert manifest['current_independent_verdict'] is None
prep_path = ROOT.parent/'fresh-gaussian-review-preparation/preparation-freeze.json'
prep_bytes = prep_path.read_bytes()
assert identity(prep_bytes)['sha256'] == EXPECTED_PREP_SHA256
prep = json.loads(prep_bytes)
for row in prep['files']:
    found = identity((prep_path.parent/row['path']).read_bytes())
    assert all(row[key] == value for key, value in found.items()), row['path']
received = ROOT/'received'
assert not received.exists(), 'Receipt directory must be new'
payloads = []
for row in manifest['files']:
    relative = Path(row['path'])
    assert not relative.is_absolute() and '..' not in relative.parts
    data = (SOURCE/relative).read_bytes()
    found = identity(data)
    assert all(row[key] == value for key, value in found.items()), row['path']
    payloads.append((relative, data, found))
received.mkdir()
(received/'candidate-freeze.json').write_bytes(manifest_bytes)
for relative, data, found in payloads:
    target = received/relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    assert identity(target.read_bytes()) == found
receipt = {
    'kind': 'FFB-v1 actual full packet receipt and byte verification',
    'reviewer': '/root/source_response_route',
    'received_at_utc': datetime.now(timezone.utc).isoformat(),
    'source_directory': str(SOURCE),
    'candidate_manifest': identity(manifest_bytes),
    'old_source_preparation': {'path': str(prep_path), **identity(prep_bytes)},
    'candidate_bound_count': len(payloads),
    'candidate_bound_LF': sum(found['LF'] for _, _, found in payloads),
    'candidate_verdict': None,
    'candidate_proofs_read_at_receipt': False,
    'mathematical_programs': 0,
    'received_helpers_executed': 0,
    'candidate_mutations': 0,
    'old_preparation_bound_files_unchanged': len(prep['files']),
    'files': [{'path': str(relative), **found} for relative, _, found in payloads]
}
(ROOT/'initial-receipt.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({key: receipt[key] for key in ['received_at_utc', 'candidate_manifest', 'candidate_bound_count', 'candidate_bound_LF', 'candidate_verdict', 'old_preparation_bound_files_unchanged']}, ensure_ascii=False, indent=2))
