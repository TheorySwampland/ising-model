from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

root = Path(__file__).resolve().parent
expected = json.loads((root / 'source-expected-v2.json').read_text())['sources']

def ident(data):
    return {
        'bytes': len(data),
        'LF': data.count(b'\n'),
        'CR': data.count(b'\r'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }

normalizations = []
source_ids = []
for entry in expected:
    path = root / entry['local_path']
    data = path.read_bytes()
    if ident(data)['git_blob'] != entry['sha']:
        if data.endswith(b'\n') and ident(data[:-1])['git_blob'] == entry['sha']:
            path.write_bytes(data[:-1])
            data = data[:-1]
            normalizations.append({'path': entry['local_path'], 'action': 'remove extraction-added final LF only; exact Git blob then matches'})
        else:
            raise RuntimeError('Source identity mismatch: ' + entry['local_path'])
    source_ids.append({**entry, **ident(data)})

payload = {'commit': '10ca00b79a25321da9d5e850f9a72963e11e7dde', 'sources': source_ids,
           'extraction_normalizations': normalizations,
           'math_execution': 0, 'received_helpers_executed': 0,
           'new_review_votes': 0}
(root / 'source-identities.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
frozen = []
for path in sorted(root.rglob('*')):
    if path.is_file() and path.name != 'preparation-freeze.json':
        frozen.append({'path': str(path.relative_to(root)), **ident(path.read_bytes())})
freeze = {'kind': 'old-source-only preparation before any new candidate',
          'agent': '/root/source_response_route',
          'frozen_at_utc': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),
          'commit': payload['commit'], 'files': frozen,
          'independence': 'No current candidate/formula/request or other current agent work read before freeze.',
          'new_response_theorem': False, 'new_review_verdict': None}
dst = root / 'preparation-freeze.json'
if dst.exists():
    raise RuntimeError('Preparation freeze already exists; refusing overwrite')
dst.write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'sources': len(source_ids), 'files_bound': len(frozen),
                  'extraction_normalizations': len(normalizations),
                  'freeze': str(dst), **ident(dst.read_bytes())}, indent=2))
