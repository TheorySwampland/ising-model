from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

root = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route')
acquisition = json.loads((root / 'source-acquisition.json').read_text())
full = {
    'peer336/work/current-fk-completion.md',
    'peer336/msg/current-fk-completion-review.md',
    'peer336/work/current-color-source.md',
    'peer336/msg/current-color-source-review.md',
    'peer331/work/ns-predictable-prefix-information.md',
    'peer331/work/ns-original-completion-energy-audit.md',
    'work/natural-fk-input-and-original-prefix-kernel.md',
    'work/review-natural-fk-input-and-original-prefix-kernel.md',
    'work/terminal-full-pool-contact-and-prediction.md',
    'work/review-terminal-full-pool-contact-and-prediction.md',
    'work/minimal-source-hit-lift-of-the-original-late-chi.md',
    'work/review-minimal-source-hit-lift-of-the-original-late-chi.md',
    'work/conditional-completion-and-unpaid-prediction-contrast.md',
    'work/review-conditional-completion-and-unpaid-prediction-contrast.md',
}
def identity(path):
    data = path.read_bytes()
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
bound = []
for item in acquisition['sources']:
    ident = identity(root / 'sources' / item['path'])
    assert ident['git_blob'] == item['sha'], (item['path'], ident, item['sha'])
    bound.append({**item, **ident, 'full_mathematical_read':item['path'] in full})
assert len(full) == 14
assert sum(x['LF'] for x in bound if x['full_mathematical_read']) == 2719
packet = dict(agent='/root/selected_spin_route', status='old-source preparation; no candidate verdict',
              fixed_ref=acquisition['fixed_ref'], frozen_at=datetime.now(timezone.utc).isoformat(),
              full_mathematical_bodies=14, full_mathematical_LF=2719,
              sources=bound, preparation=identity(root/'preparation.md'),
              acquisition=identity(root/'source-acquisition.json'),
              metadata_program=identity(root/'freeze_preparation.py'))
target=root/'preparation-freeze.json'
with target.open('x') as out:
    json.dump(packet,out,ensure_ascii=False,indent=2)
    out.write('\n')
print(json.dumps({'freeze':str(target),**identity(target),'sources':len(bound),'full_bodies':14,'full_LF':2719}))
