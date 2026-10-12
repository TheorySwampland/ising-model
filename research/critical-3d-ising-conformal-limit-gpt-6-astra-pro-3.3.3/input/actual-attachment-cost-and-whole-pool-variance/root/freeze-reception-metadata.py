"""Root ACW reception freeze: byte/path metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

root = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/acw-root-intake')
target = root/'reception-freeze.json'
assert not target.exists()

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
        final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

mapping = json.loads((root/'original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count'] == 217
assert mapping['resident_extras_count'] == 126
assert mapping['this_batch_reference_count'] == 195
assert mapping['old_published_reference_count'] == 22
for row in mapping['original_bindings']:
    assert identity(row['original_resolved_path']) == row['identity']
    assert identity(row['local_exact_target_evidence']) == row['identity']
paths = sorted(p for p in root.rglob('*') if p.is_file())
assert len(paths) == 26, len(paths)
rows = [dict(path=p.relative_to(root).as_posix(), **identity(p)) for p in paths]
record = dict(kind='Root complete ACW reception and exact publication mapping freeze',
    actor='/root', frozen_utc=datetime.now(timezone.utc).isoformat(), unit='Ising 3.3.3',
    sole_new_proof_author='/root/main_frontier_audit',
    complete_nonauthor_reviewer='/root/source_response_route',
    scoped_independent_verdict='PASS within stated scope', independent_votes=1,
    author_complete_acceptance_received=True, candidate_mathematical_repairs=0,
    root_new_proof_contributions=0, root_new_review_votes=0,
    original_immutable_binding_references_verified=217, original_resident_files=126,
    reference_disposition=dict(this_batch=195, already_published=22, new_external_copies=4),
    exact_source_scope='Actor-specific reading, original saved-source identities and direct reuse scopes remain in the reception records. Copying old evidence or pause records adopts no new mathematics or transitive check.',
    sequence='Complete old-source preparation before formal candidate handoff; complete review reception before author response; root final prose model-read before this freeze.',
    bound_count=len(rows), resident_files_including_freeze=len(rows)+1,
    bound_objects=rows, mathematical_programs=0, received_helper_execution_import_source=0,
    peer_or_remote_writes=0, old_background_fully_stopped='UNKNOWN', original_problem='OPEN',
    publication='Not performed at this freeze; later receipt records actual latest parent, full fixed-commit readbacks and CAS outcomes.')
with target.open('x') as f:
    f.write(json.dumps(record, ensure_ascii=False, indent=2)+'\n')
actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual == {r['path'] for r in rows}|{target.name}
print(json.dumps(dict(path=str(target), identity=identity(target),
    frozen_utc=record['frozen_utc'], bound_count=len(rows), files=len(rows)+1,
    original_references_checked=217, differences=0)))
