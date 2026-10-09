"""AH author-packet identity freeze. No mathematical test or calculation."""
from pathlib import Path
import hashlib
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'posterior-hessian-continuation'


def identity(b):
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest())


def write_new(path, obj):
    b = (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode()
    assert not path.exists(), str(path)
    path.write_bytes(b)
    return identity(b)


assert not (OUT / 'freeze.json').exists()
ledger = json.loads((OUT / 'sources-and-scope.json').read_text())
snapshot_path = Path(ledger['provided_snapshot'])
assert identity(snapshot_path.read_bytes()) == ledger['provided_snapshot_identity']
snapshot = json.loads(snapshot_path.read_text())
assert snapshot['head'] == ledger['fixed_frontier_ref']
assert snapshot['tree']['sha'] == snapshot['commit']['tree']['sha'] == ledger['true_tree']
assert not snapshot['tree']['truncated']
leaves = {r['path']: r for r in snapshot['tree']['tree'] if r['type'] == 'blob'}

for row in ledger['source_objects']:
    b = (OUT / row['path']).read_bytes()
    b.decode('utf-8')
    got = identity(b)
    for k, value in got.items():
        assert row[k] == value, (row['path'], k)
    if 'repository_path' in row:
        leaf = leaves[row['repository_path']]
        assert leaf['sha'] == got['git_blob'] and leaf['size'] == got['bytes']
    else:
        assert b == Path(row['original_local_path']).read_bytes()
        old_freeze = Path(row['bound_by'])
        assert identity(old_freeze.read_bytes()) == row['original_freeze_identity']
        old_rows = json.loads(old_freeze.read_text())['objects']
        original_rel = str(Path(row['original_local_path']).relative_to(old_freeze.parent))
        old_row, = [r for r in old_rows if r['path'] == original_rel]
        for k, value in got.items():
            assert old_row[k] == value
    for p in row.get('latest_snapshot_exact_blob_paths', []):
        assert leaves[p]['sha'] == got['git_blob']

main = OUT / 'all-strength-raw-hessian-via-innovations.md'
main_text = main.read_text()
assert re.findall(r'\\tag\{AH(\d+)\}', main_text) == [str(i) for i in range(1, 21)]
assert main.read_bytes().count(b'\r') == 0

write_new(OUT / 'execution-ledger.json', {
    'scope': 'Author AH-v1 only; metadata runs are not mathematical validation.',
    'mathematical_program_runs': 0,
    'numeric_or_symbolic_checks': 0,
    'independent_review_votes_in_author_packet': 0,
    'immutable_github_source_reads': 3,
    'successful_uv_python_metadata_invocations_including_this_freeze': 4,
    'metadata_invocation_history': [
        'Inline uv Python: locate peer335 CM paths in the provided true tree.',
        'Inline uv Python: bounded filename selection for posterior/innovation/Hessian ancestors.',
        'uv run --no-project python posterior-hessian-continuation/bind_sources.py: copy and bind exact source strings.',
        'uv run --no-project python posterior-hessian-continuation/freeze_packet.py: recheck source identities and create this final author manifest.'
    ],
    'failed_text_searches': [
        'One rg WS locator failed because an opening brace was not escaped; the relevant text was then directly read.'
    ],
    'author_final_reads': [
        'Entire AH-v1 main, review request, author self-check and source ledger were read before freezing.',
        'Final repeated source spot checks: PAT LF1-110 and WS LF1-95. These overlap retained complete or freshly selected scopes and do not inflate whole-source counts.'
    ],
    'fresh_complete_source_LF': 891,
    'fresh_selected_source_distinct_LF': 290,
    'retained_complete_context_LF': 1290,
    'writes': 'Only this new scratch directory. No old source, old freeze, repository path, other unit or remote ref changed.',
    'author': 'transport_review',
    'root_role': 'Research question, range checking and old WS source locator only; no innovation-diffusion or MMSE-tail proof step supplied.',
    'status': 'AUTHOR_FROZEN_PENDING_COMPLETE_NONAUTHOR_REVIEW'
})

objects = []
for path in sorted(OUT.rglob('*')):
    if path.is_file():
        b = path.read_bytes()
        b.decode('utf-8')
        objects.append(dict(path=str(path.relative_to(OUT)), **identity(b)))
assert len(objects) == 19, len(objects)
freeze_ident = write_new(OUT / 'freeze.json', {
    'unit': 'Ising 3.3.3',
    'version': 'AH-v1',
    'author': 'transport_review',
    'date_utc': '2026-10-09',
    'status': 'AUTHOR_FROZEN_PENDING_COMPLETE_NONAUTHOR_REVIEW',
    'main': 'all-strength-raw-hessian-via-innovations.md',
    'mathematical_program_runs': 0,
    'new_independent_reviews': 0,
    'source_objects': 11,
    'objects': objects
})
print(json.dumps(dict(main=identity(main.read_bytes()), freeze=freeze_ident,
                     bound_objects=len(objects), total_files=len(objects)+1), indent=2))
