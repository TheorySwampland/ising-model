"""Self-written metadata-only identity inventory; never executes read sources."""
from pathlib import Path
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
ROWS = {
    'RPF-main': 'oct11-selected-spin-route/next-irm-minimum-hit-response/root-fusion-and-parity-measurable-irm-pool-response.md',
    'RPF-review': 'oct11-main-frontier-audit/rpf-review/complete-independent-review.md',
    'RPF-author-acceptance': 'oct11-main-frontier-audit/bcr-review-preparation/received-rpf-author-acceptance/selected-author-acceptance.md',
    'SP-main': 'oct11-main-frontier-audit/rpf-review-preparation/sources/SP-main.md',
    'SP-review': 'oct11-main-frontier-audit/rpf-review-preparation/sources/SP-review.md',
    'PPD-main': 'oct11-main-frontier-audit/rpf-review-preparation/sources/PPD-main.md',
    'PPD-review': 'oct11-main-frontier-audit/rpf-review-preparation/received-PPD-review/complete-independent-review.md',
    'MPC-main': 'oct11-main-frontier-audit/rpf-review-preparation/sources/MPC-main.md',
    'MPC-review': 'oct11-main-frontier-audit/rpf-review-preparation/sources/MPC-review.md',
    'CFK-main': 'oct11-main-frontier-audit/rpf-review-preparation/sources/CFK-main.md',
    'CFK-review': 'oct11-main-frontier-audit/rpf-review-preparation/sources/CFK-review.md',
    'BLC-context': 'oct11-main-frontier-audit/post-bpt-branching-response-route/local-plaquette-abundance-and-the-original-pool-response.md',
    'BPT-context': 'oct11-main-frontier-audit/post-rce-parity-connectivity-response-route/bridge-conditioning-and-exponential-tails-of-original-path-roots.md',
    'WPV-context': 'oct11-selected-spin-route/next-whole-pool-colored-variance/whole-pool-response-and-colored-fk-variance.md',
    'AGENTS': 'oct11-main-frontier-audit/same-pool-physical-preparation/source-copies/AGENTS.md',
}

def identify(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {
        'bytes': len(data),
        'lf': data.count(b'\n'),
        'cr': data.count(b'\r'),
        'final_lf': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }

result = {'scope': 'Metadata identities only; no source execution or mathematical checking',
          'sources': [{'label': key, 'path': str(ROOT / path), 'identity': identify(ROOT / path)}
                      for key, path in ROWS.items()]}
print(json.dumps(result, ensure_ascii=False, indent=2))
