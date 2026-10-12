"""Fresh FEP manifest writer/verifier. Metadata only; no received-helper imports."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / 'candidate-freeze.json'

def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def verify(body):
    differences = []
    for item in body['bound_files']:
        if identity(item['path']) != item['identity']:
            differences.append(item['path'])
    names = sorted(p.name for p in HERE.iterdir() if p.is_file())
    if names != body['resident_files_including_freeze']:
        differences.append('resident file set')
    print(json.dumps({'mode': 'read-only verification', 'bindings': len(body['bound_files']),
                      'resident_files_including_freeze': len(names), 'differences': differences,
                      'manifest': identity(MANIFEST)}, ensure_ascii=False))
    if differences:
        raise SystemExit('frozen identity mismatch')

if '--verify' in sys.argv[1:]:
    verify(json.loads(MANIFEST.read_text()))
else:
    if MANIFEST.exists():
        raise SystemExit('refuse to replace existing candidate freeze')
    scope = json.loads((HERE / 'source-identity-and-scope.json').read_text())
    preflight = json.loads((HERE / 'prefreeze-verification.json').read_text())
    if preflight['differences']:
        raise SystemExit('unresolved prefreeze metadata differences')
    if not (HERE / 'author-readback.md').is_file():
        raise SystemExit('actual complete author readback record required')
    resident = sorted(p for p in HERE.iterdir() if p.is_file())
    bound = [{'path': str(p), 'location': 'resident', 'identity': identity(p)} for p in resident]
    for obj in scope['external_binding_plan']:
        if identity(obj['path']) != obj['identity']:
            raise SystemExit('old source changed since author preflight')
        bound.append({'path': obj['path'], 'location': 'external', 'identity': obj['identity']})
    main = HERE / 'finite-energy-coercivity-and-original-physical-source-projection.md'
    if identity(main) != preflight['main']['identity']:
        raise SystemExit('main changed after author preflight')
    body = {
        'actor': '/root/source_response_route', 'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'kind': 'FEP-v1 complete author candidate awaiting independent complete nonauthor review',
        'main': {'path': str(main), 'identity': identity(main)},
        'complete_review_request': str(HERE / 'complete-independent-review-request.md'),
        'source_closure': scope['source_closure'], 'pure_old_locator': scope['pure_old_locator'],
        'resident_bound_count': len(resident), 'external_bound_count': len(scope['external_binding_plan']),
        'bound_count': len(bound),
        'resident_files_including_freeze': sorted([p.name for p in resident] + [MANIFEST.name]),
        'bound_files': bound,
        'proof_author': '/root/source_response_route',
        'root_contribution': 'Research question, old-source/overlap coordination and publication only; no FEP proof step.',
        'complete_nonauthor_review_count': 0, 'verdict': 'pending independent complete review',
        'source_scope': '30 exact old locator objects, complete stated own prior reading and actual additional ranges; bounded historical sources, not repository-wide review.',
        'preflight_check_count': preflight['check_count'], 'preflight_differences': 0,
        'execution': {'mathematical_programs': 0, 'received_helper_execution_import_source': 0,
                      'old_frozen_mutations': 0, 'other_unit_mutations': 0, 'remote_writes': 0},
        'original_problem': 'OPEN', 'self_identity_not_bound': True,
    }
    MANIFEST.write_text(json.dumps(body, ensure_ascii=False, indent=2) + '\n')
    verify(body)
