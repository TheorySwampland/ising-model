"""New own byte-only metadata for a separate post-freeze reading note."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-postfreeze-reading-note')
OLD = BASE.parent / 'fep-review'
CAND = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate')
DEST = BASE / 'note-freeze.json'

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

if DEST.exists():
    data = json.loads(DEST.read_text(encoding='utf-8'))
    differences = [row['path'] for row in data['bindings'] if identity(Path(row['path'])) != row['identity']]
    if sorted(p.name for p in BASE.iterdir() if p.is_file()) != data['resident_files_including_freeze']:
        differences.append('resident file set')
    print(json.dumps({'mode': 'read-only verification', 'checked_utc': datetime.now(timezone.utc).isoformat(), 'bindings': len(data['bindings']), 'differences': differences, 'freeze': identity(DEST)}))
    if differences:
        raise SystemExit(1)
else:
    resident = [BASE / 'reading-count-clarification.md', Path(__file__)]
    external = [OLD / 'review-freeze.json', OLD / 'opening-contact.md', OLD / 'final-readback.md', CAND / 'opening-and-formation.json']
    bindings = [{'path': str(p), 'location': 'resident', 'identity': identity(p)} for p in resident]
    bindings += [{'path': str(p), 'location': 'external', 'identity': identity(p)} for p in external]
    assert identity(OLD / 'review-freeze.json')['sha256'] == '6d23d0192deb4726a4af7ae17f22aa8aee776630635de0bee5319525da85937e'
    assert identity(OLD / 'opening-contact.md')['LF'] == 11
    assert identity(CAND / 'opening-and-formation.json')['LF'] == 13
    data = {'actor': '/root/selected_spin_route', 'frozen_utc': datetime.now(timezone.utc).isoformat(), 'kind': 'Post-freeze reviewer prose count clarification only', 'review_verdict_changed': False, 'new_vote': 0, 'candidate_repairs': 0, 'mathematical_programs': 0, 'received_helper_execution': 0, 'old_peer_remote_writes': 0, 'bindings': bindings, 'bound_count': len(bindings), 'resident_files_including_freeze': sorted([p.name for p in resident] + [DEST.name]), 'self_identity_not_bound': True}
    with DEST.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'freeze': identity(DEST), 'note': identity(resident[0]), 'bindings': len(bindings), 'resident_files': 3}))
