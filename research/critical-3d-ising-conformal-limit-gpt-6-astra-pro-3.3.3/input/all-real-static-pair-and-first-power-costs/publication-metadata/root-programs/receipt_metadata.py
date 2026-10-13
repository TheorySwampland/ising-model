from pathlib import Path
import hashlib
import json

path = Path('/workspace/scratch/028fc82c1e64/oct13-ordinary-completion-first-power-publication-preparation/publication-receipt.json')
raw = path.read_bytes()
value = json.loads(raw)
identity = {'path': str(path), 'bytes': len(raw), 'LF': raw.count(b'\n'),
            'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'),
            'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}
summary = {'research_commit': value['research_commit'],
           'readback_rows': len(value['full_remote_readback']['rows']),
           'readback_failures': sum(not row['full_raw_utf8_equal'] for row in value['full_remote_readback']['rows']),
           'complement_failures': sum(not row['identical'] for row in value['protected_complements']),
           'mathematical_program': False}
print(json.dumps({'identity': identity, 'summary': summary}, ensure_ascii=False))
