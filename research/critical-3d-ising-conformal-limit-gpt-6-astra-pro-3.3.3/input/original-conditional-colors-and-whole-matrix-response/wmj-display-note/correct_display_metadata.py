"""New metadata/text-only display repair; never writes the old frozen directory."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone
root = Path('/workspace/scratch/028fc82c1e64')
out = root / 'oct12-whole-matrix-review-preparation-display-note'
original = root / 'oct12-whole-matrix-review-preparation/old-contract-preparation.md'
data = original.read_bytes()
assert hashlib.sha256(data).hexdigest() == '68e712cbc1167ee4fa6ee7f940f689a7f0c9139f28c125433dd485746584bc27'
assert data.count(b'\r') == 1 and data[:data.index(b'\r')].count(b'\n')+1 == 45
fixed = data.replace(b'\r', b'\\r')
target = out / 'old-contract-preparation-readable.md'
assert not target.exists()
target.write_bytes(fixed)
def identity(value):
    return dict(bytes=len(value), LF=value.count(b'\n'), CR=value.count(b'\r'), sha256=hashlib.sha256(value).hexdigest(), git_blob=hashlib.sha1(b'blob '+str(len(value)).encode()+b'\0'+value).hexdigest())
members = [dict(path=p.name, identity=identity(p.read_bytes())) for p in sorted(out.iterdir()) if p.is_file()]
record = dict(actor='/root/p70_source_recovery',formed_at_utc=datetime.now(timezone.utc).isoformat(), original_path=str(original), original_identity=identity(data), readable_path=str(target), readable_identity=identity(fixed), literal_change='one CR at original LF45 replaced by bytes 0x5c 0x72', old_files_modified=False, new_review_votes=0, members_before_identity=members, later_complete_saved_readback='Not preclaimed; actual completion will be in handoff.')
(out/'display-identity.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record['readable_identity']))
