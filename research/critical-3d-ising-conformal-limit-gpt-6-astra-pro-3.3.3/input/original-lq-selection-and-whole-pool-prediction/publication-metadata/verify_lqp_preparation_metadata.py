"""Root-written fixed-remote metadata and whole UTF-8 source-body comparison."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-root-continuation'
R = D/'lqp-root-intake'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
frames = json.loads((D/'lqp-actual-preparation-frames.json').read_bytes())
mapping = json.loads((D/'lqp-mapping-candidates.json').read_bytes())
responses = json.loads((D/'lqp-old-reference-responses.json').read_bytes())

def identity(b):
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def leaf(frame, path):
    rows = [x for x in frame['tree'] if x['path'] == path]
    assert len(rows) == 1
    return rows[0]

ref = frames['actual_ref']['object']['sha']
assert ref == frames['actual_commit']['sha'] == '1e65502c8c5b6bf57a2168e2866f05122307ddc8'
assert frames['actual_commit']['tree']['sha'] == frames['actual_root']['sha']
assert leaf(frames['actual_root'], 'research')['sha'] == frames['actual_research']['sha']
assert leaf(frames['actual_root'], 'AGENTS.md')['sha'] == '0f0b092d419aeb62b1cccce22a8c66929b38e05a'
assert leaf(frames['actual_research'], U.split('/')[1])['sha'] == frames['actual_own']['sha'] == '11a829e7d54b535a1338720701e2716aa55ac50c'
for key in ('input', 'work', 'output'):
    assert leaf(frames['actual_own'], key)['sha'] == frames['actual_'+key]['sha']
for key in ('actual_root', 'actual_research', 'actual_own', 'actual_input', 'actual_work', 'actual_output'):
    assert frames[key]['truncated'] is False
assert not any(x['path'] == mapping['package'].split('/',1)[1] for x in frames['actual_input']['tree'])
expected = {x['original_resolved_path']:x for x in mapping['external_paths'] if not x['new_copy_required']}
assert len(expected) == len(responses) == 15
checks = []
seen = set()
for x in responses:
    path = x['original_resolved_path']
    assert path in expected and path not in seen
    seen.add(path)
    row = expected[path]
    b = x['content'].encode('utf-8')
    assert identity(b) == row['expected_identity'] == x['expected_identity']
    assert b == Path(row['local_exact_target_evidence']).read_bytes() == Path(path).read_bytes()
    assert x['ref'] == ref and x['path'] == U+'/'+row['unit_destination']
    assert x['returned_blob'] == row['expected_identity']['git_blob']
    checks.append({k:v for k,v in x.items() if k not in ('content', 'expected_identity')} |
                  dict(actual_complete_utf8_identity=identity(b), exact_local_body_equal=True))
result = dict(kind='Actual LQP publication preparation, complete fixed old-file bodies compared',
              actor='/root', unit='Ising 3.3.3', checked_utc=datetime.now(timezone.utc).isoformat(),
              **frames, own_sha=frames['actual_own']['sha'], same_own_as_preceding_PCR_receipt=True,
              old_reference_checks=checks, old_reference_errors=[],
              old_reference_check_scope='15 actual complete fixed-reference UTF-8 responses, all six identities and exact source/stage bodies compared; six complete nonrecursive tree frames; no new mathematical source reading inferred.',
              old_backend_fully_stopped='UNKNOWN', unconfirmed_oct8_continuation_credited=False,
              root_preparation_verifier_failures=0, remote_mutations_in_this_preparation=0, differences=0,
              mathematical_programs=0, received_helper_execution_import_source=0, original_problem='OPEN')
out = R/'publication-preparation-observation.json'
with out.open('x', encoding='utf-8') as f:
    f.write(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(output=str(out), identity=identity(out.read_bytes()),
                      old_complete_bodies=15, actual_nonrecursive_tree_frames=6, differences=0)))

