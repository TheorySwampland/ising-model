"""Root GCV reception freeze; exact metadata only, no received code execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

root=Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/gcv-root-intake')
target=root/'reception-freeze.json'
assert not target.exists()

def ident(path):
    b=Path(path).read_bytes()
    b.decode('utf-8',errors='strict')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

mapping=json.loads((root/'original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count']==178 and mapping['resident_extras_count']==55
for row in mapping['original_bindings']:
    assert ident(row['original_resolved_path'])==row['identity']
    assert ident(row['local_exact_target_evidence'])==row['identity']
paths=sorted(p for p in root.rglob('*') if p.is_file())
assert len(paths)==21
rows=[dict(path=p.relative_to(root).as_posix(),**ident(p)) for p in paths]
record=dict(kind='Root complete GCV reception and publication mapping freeze',actor='/root',
    frozen_utc=datetime.now(timezone.utc).isoformat(),unit='Ising 3.3.3',
    author='selected_spin_route',complete_nonauthor_reviewer='main_frontier_audit',
    scoped_independent_verdict='PASS within stated scope',independent_votes=1,
    author_acceptance_and_separate_sequence_note_received=True,
    candidate_mathematical_repairs=0,root_new_proof_contributions=0,root_new_review_votes=0,
    original_immutable_binding_references_verified=178,original_resident_files=55,
    reference_disposition=dict(this_batch=106,already_published=72,new_external_copy=1),
    sequence_precision='Actual preparation before candidate handoff; isolated reversed category retained. Acceptance final11LF model reception was after freeze, as explicitly clarified in independent later note.',
    source_and_primary_scope='Actual reading and identity scopes are in each reception record. QPF freeze copied only for chronology; no mathematical or child-binding adoption by this package.',
    bound_count=len(rows),resident_files_including_freeze=len(rows)+1,
    bound_objects=rows,mathematical_programs=0,received_helper_execution_import_source=0,
    peer_or_remote_writes=0,old_background_fully_stopped='UNKNOWN',original_problem='OPEN',
    publication='Not yet performed at this root freeze; actual outcomes belong in a later separate receipt.')
with target.open('x') as f:
    f.write(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}=={r['path'] for r in rows}|{target.name}
print(json.dumps(dict(path=str(target),identity=ident(target),bound_count=len(rows),files=len(rows)+1,
    original_references_checked=178,differences=0)))
