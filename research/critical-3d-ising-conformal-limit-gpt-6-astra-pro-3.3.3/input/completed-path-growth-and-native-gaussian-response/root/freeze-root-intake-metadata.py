"""Root PGR reception freeze; exact local publication mapping only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-root-continuation/pgr-root-intake'

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

mapping = json.loads((D/'original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count'] == 330 and mapping['resident_extras_count'] == 130
assert mapping['all_identity_and_fileset_differences'] == 0
for row in mapping['original_bindings']:
    assert identity(row['original_resolved_path']) == row['expected_identity']
    assert identity(row['local_exact_target_evidence']) == row['expected_identity']
for row in mapping['publication_extra_files']:
    assert identity(W/row['source']) == row['expected']
target = D/'reception-freeze.json'
assert not target.exists()
rows = []
for path in sorted(D.rglob('*')):
    if not path.is_file():
        continue
    assert not path.is_symlink()
    rel = str(path.relative_to(D))
    role = 'Root reception, direct metadata, contact or publication mapping; no new PGR proof or vote'
    if rel.startswith('referenced-objects/'):
        role = 'Exact selected external byte copy; original role preserved in 330-binding map; no whole ancestor replay'
    elif path.suffix == '.py':
        role = 'Root-owned metadata source; failed initial version retained as inert history; no mathematical execution'
    rows.append(dict(path=rel, role=role, **identity(path)))
result = dict(kind='Immutable root complete PGR reception before publication', actor='/root', unit='Ising 3.3.3',
              frozen_utc=datetime.now(timezone.utc).isoformat(), bound_objects=rows, bound_count=len(rows),
              resident_files_including_freeze=len(rows)+1, original_packets=4, original_bindings=330,
              original_resident_files=130, reference_counts=mapping['reference_counts'],
              exact_new_reference_files=len(mapping['exact_new_copy_files']),
              complete_nonauthor_PGR_votes=1, author_acceptance_complete=True, mandatory=0, optional=0,
              blockers=0, unresolved_mathematical_objections=0, candidate_proof_repairs=0,
              root_new_proof=False, root_new_independent_votes=0, mathematical_programs=0,
              received_helper_execute_import_source=0, original_problem='OPEN',
              old_backend_fully_stopped='UNKNOWN',
              remote_publication='Pending actual nonforce expected-parent update and complete fixed-commit readback',
              self_excluded=True)
with target.open('x') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
for row in rows:
    got = identity(D/row['path'])
    assert all(got[k] == row[k] for k in got)
assert sorted(str(p.relative_to(D)) for p in D.rglob('*') if p.is_file()) == sorted(
    [r['path'] for r in rows]+['reception-freeze.json'])
print(json.dumps(dict(path=str(target), identity=identity(target),
                     bindings=len(rows), files=len(rows)+1, differences=0)))
