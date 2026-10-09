from pathlib import Path
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
DEST = ROOT / 'minimal-source-hit-native-information-followup'

def ident(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def writej(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def frozen_entry(folder, name):
    freeze = json.loads((folder / 'freeze.json').read_text())
    items = [o for o in freeze['objects'] if o['path'] == name]
    assert len(items) == 1
    got = ident(folder / name)
    item = items[0]
    for key in ('bytes', 'sha256', 'git_blob'):
        assert got[key] == item[key], (name, key)
    return got

prep = DEST / 'source-preparation'
assert ident(prep / 'freeze.json')['sha256'] == '9f03428e749c6dc7ecc23f4cf81bde06aa80a7c5ccbc5d525e6d2c69ad28e47c'
for item in json.loads((prep / 'freeze.json').read_text())['objects']:
    got = ident(prep / item['path'])
    for key in ('bytes', 'sha256', 'git_blob'):
        assert got[key] == item[key], (item['path'], key)

supp = DEST / 'source-supplement'
(supp / 'sources').mkdir(parents=True, exist_ok=True)
(supp / 'bindings').mkdir(exist_ok=True)
specs = [
    ('NA', ROOT / 'natural-prefix-approximation-followup',
     'local-natural-prefix-error-and-deficit-scale.md', [[1, 201]],
     'Full main read after old preparation; deduplication only. Its complete review was not freshly read in this branch.'),
    ('CS', ROOT / 'second-source-certificate-followup',
     'original-second-source-certificates-and-logarithmic-tails.md', [[1, 153]],
     'Full own-author main reread after old preparation; no new review vote. Comparison only, not a premise for C1-C8.'),
    ('SSW', ROOT / 'late-source-hit-frontier-continuation-review/preparation',
     'sources/SSW.md', [[35, 100], [215, 277]],
     'Selected source scope and exact old horizon/retained test only; no fresh full main or complete review reading claimed here.'),
]
source_rows = []
for label, folder, name, ranges, scope in specs:
    source_identity = frozen_entry(folder, name)
    target = supp / 'sources' / f'{label}.md'
    target.write_bytes((folder / name).read_bytes())
    assert ident(target) == source_identity
    binding = supp / 'bindings' / f'{label}-source-freeze.json'
    binding.write_bytes((folder / 'freeze.json').read_bytes())
    source_rows.append({'label': label, 'original_path': str(folder / name),
                        'copied_path': str(target.relative_to(DEST)), **source_identity,
                        'actual_ranges_after_preparation': ranges,
                        'distinct_LF_after_preparation': sum(b-a+1 for a,b in ranges),
                        'scope': scope,
                        'binding': str(binding.relative_to(DEST)),
                        'binding_identity': ident(binding)})

source_rows.append({'label': 'SP additional read',
                    'path': 'source-preparation/sources/SP.md',
                    **ident(prep / 'sources/SP.md'),
                    'actual_ranges_after_preparation': [[1, 84], [240, 278]],
                    'distinct_new_LF_after_preparation': 39,
                    'overlap_LF_reread': 84,
                    'scope': 'Old prep already read 1-180; new passage and contribution range is 240-278. Lines 181-239 are not newly claimed.'})
writej(supp / 'identities-and-reading.json', {
    'new_remote_GETs': 0, 'new_primary_theorems': 0,
    'original_preparation_immutable': ident(prep / 'freeze.json'),
    'after_preparation_distinct_LF': 201 + 153 + 129 + 39,
    'original_preparation_fresh_LF': 965,
    'original_preparation_disjoint_retained_LF': 256,
    'total_distinct_fresh_LF_this_branch': 965 + 201 + 153 + 129 + 39,
    'rows': source_rows,
    'rereads_not_added': ['LH 209 LF', 'NPF 136 LF', 'SP 1-84'],
    'search_only_boundaries': [
        'Local rg searches for Doob/defect/deletion terminology are source discovery, not full-source adoption.',
        'The available Gaussian-source logarithmic comparison mentions peer annealed-defect-deletion, but that ancestor body was not obtained or read in this branch.',
        'The bounded PP filename/text lookup returned no locator; this is not a repository absence or novelty claim.',
        'No Forum or AGENTS2 body was opened.'
    ]})

ledger = '''# Bounded research ledger

Author: transport_review. Root assigned LH-to-native averaging and specified preservation of the actual law, source, second color, completion and retained test. Root received progress formulas but supplied no proof step in C3-C8. Old LH/SNC review roles and own CS authorship are retained, with zero new ancestor review votes. NPF was actually read with its full independent review; its author is new_unit_intake and this agent is not its reviewer.

The old preparation was frozen before the new diagnostic. The exact original preparation and all nineteen bound objects were rechecked without editing them. The later source supplement records only the actual additional scopes. NA is a full-main dedup read without a new full-review claim. CS is a reread of this agent's own old proof, not a new independent audit. SSW selected ranges preserve its existing horizon and test; SP's late range supplies its existing critical record and Gaussian restoration scope.

The substantive outcome remains unclosed. Conditioning an already paid terminal score gives only the elementary maximal estimate C3-C4. C5-C8 identify a true graph-dependent conditional-variance contrast for comparison with earlier fresh-graph prediction. No estimate of its required positive completed average was obtained, and no original LH hit-to-native prediction inequality was proved. The candidate long-stem local cylinder was not proved or adopted and no asymptotic averaged counterexample is asserted. The checkpoint is not proposed as a separate payment batch and has no independent mathematical review.

Every displayed spin prediction remains a free spin sampled on the specified graph after fixing its current record. It is not promoted to selected physical spin, common natural-input kernel, or proper-Q source law. No new scale family, source truncation in the result, altered second source, dropped overshoot, or replacement future is introduced. The original critical non-Gaussian conformal-limit goal remains OPEN.

Execution: zero mathematical programs, numerical/symbolic checks, enumeration, received helpers, remote GETs or new primary theorems. The branch's first self-written uv metadata invocation froze the old preparation; this second self-written uv metadata invocation binds the checkpoint and exact source copies. Both are metadata operations, not proof checks. The old preparation separately records its earlier missing-NPF-locator and nonexistent-LH-v2-directory lookups. After preparation, two attempted guessed filenames (CS and NA) failed with nonexistent-file errors; actual filenames were obtained from rg --files and subsequently read. Neither failed read counts as source verification. Plain rg discovery and wc/cat/sed reads did not execute any repository or received script. No repository, old frozen packet, other unit or remote was modified.
'''
(DEST / 'research-ledger.md').write_text(ledger)
writej(DEST / 'execution.json', {
    'mathematical_programs': 0,
    'received_helpers': 0,
    'new_remote_GETs': 0,
    'new_primary_imports': 0,
    'self_written_uv_metadata_total_in_branch': 2,
    'self_written_uv_metadata_success_total_in_branch': 2,
    'this_invocation': 'uv run --no-project python minimal-source-hit-native-information-followup/freeze_checkpoint.py',
    'post_preparation_failed_source_reads': [
        'second-source-certificate-followup/second-source-connection-certificate-and-weighted-defect.md: file did not exist',
        'natural-prefix-approximation-followup/natural-prefix-approximation-and-deficit-scale.md: file did not exist'
    ],
    'scope': 'metadata and byte preservation only, no mathematical computation'
})

objects = []
for p in sorted(DEST.rglob('*')):
    if p.is_file() and p != DEST / 'freeze.json':
        objects.append({'path': str(p.relative_to(DEST)), **ident(p)})
writej(DEST / 'freeze.json', {
    'status': 'bounded unreviewed research checkpoint; no new payment and no publication batch proposed',
    'unit': 'Ising 3.3.3', 'author': 'transport_review',
    'root_new_proof_contributions': 0,
    'new_mathematical_reviews': 0,
    'original_objective': 'OPEN',
    'bound_count': len(objects), 'total_files': len(objects)+1,
    'objects': objects
})
for rel in ('conditional-completion-and-unpaid-prediction-contrast.md', 'freeze.json'):
    print(json.dumps({'path': str(DEST / rel), **ident(DEST / rel)}, ensure_ascii=False))
print(json.dumps({'total_files': len(objects)+1, 'bound_count': len(objects)}))
