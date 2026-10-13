"""Root-authored finite identity for the actually saved SPL receipt."""
from pathlib import Path
import hashlib
import json

path = Path('/workspace/scratch/028fc82c1e64/oct13-static-pair-sum-publication-preparation/publication-receipt.json')
assert path.is_file() and not path.is_symlink()
data = path.read_bytes()
doc = json.loads(data.decode('utf-8'))
assert doc['research_commit'] == 'a320a01100542d6a113b5bcb152591cedaa14f7b'
assert len(doc['full_raw_readback']['results']) == 165
assert doc['full_raw_readback']['differences'] == 0
identity = dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
print(json.dumps(dict(path=str(path), identity=identity, complete_saved_json_parsed=True,
                     mathematical_programs=0, receipt_own_publication_not_claimed=True)))
