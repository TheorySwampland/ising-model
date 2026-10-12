"""Self-authored identity/copy/freeze metadata only. No mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route')
HERE = ROOT / 'next-completed-unit-noise-response'
MAIN = HERE / 'actual-one-answer-lh-hit-and-vanishing-pool-observation.md'


def identity(path):
    path = Path(path)
    data = path.read_bytes()
    return {'path': str(path), 'bytes': len(data), 'LF': data.count(b'\n'),
            'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def write_json(path, value):
    path = Path(path)
    assert not path.exists(), f'refuse to overwrite {path}'
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def check_freeze(path, key):
    path = Path(path)
    data = json.loads(path.read_text())
    rows = data[key]
    failures = []
    for row in rows:
        p = Path(row['path'])
        if not p.is_absolute():
            p = path.parent / p
        got = identity(p)
        for field in ['bytes', 'LF', 'CR', 'sha256', 'git_blob']:
            if field in row and row[field] != got[field]:
                failures.append({'path': str(p), 'field': field, 'expected': row[field], 'actual': got[field]})
    assert not failures, failures
    return {'freeze': identity(path), 'bound_count': len(rows), 'mismatches': failures}


if sys.argv[1] == 'prepare':
    assert not (HERE / 'lpo-freeze.json').exists()
    src = ROOT / 'sources'
    old = ROOT / 'next-selected-moment' / 'old-sources'
    reviewer = ROOT.parent / 'oct11-source-response-route'
    items = [
        ('LH main', src / 'work/minimal-source-hit-lift-of-the-original-late-chi.md', 'lh-main.md', 'new full reread 1–120 retained across current context handoff; 121–209 freshly displayed'),
        ('LH complete review', src / 'work/review-minimal-source-hit-lift-of-the-original-late-chi.md', 'lh-review.md', 'fresh full 1–83'),
        ('IRM main', old / 'original-input-retention-on-sq-corridors.md', 'irm-main.md', 'fresh full 1–110 and 111–198'),
        ('IRM complete review', old / 'review-original-input-retention-on-sq-corridors.md', 'irm-review.md', 'fresh full 1–50 and 51–95'),
        ('SSG main', ROOT / 'selected-physical-spins-and-gaussian-observations.md', 'ssg-main.md', 'same-author previously full 421; fresh 1–185 and 190–300 this batch'),
        ('SSG complete independent review', reviewer / 'ssg-review/complete-independent-review.md', 'ssg-review.md', 'previously actually full 261 and author-accepted; no new full reread claimed'),
        ('CFK main', src / 'peer336/work/current-fk-completion.md', 'cfk-main.md', 'previously personally full 350 in separately frozen preparation; this batch rg navigation only'),
        ('CFK complete review', src / 'peer336/msg/current-fk-completion-review.md', 'cfk-review.md', 'previously personally full 211 in separately frozen preparation; not 226'),
        ('NFK main', src / 'work/natural-fk-input-and-original-prefix-kernel.md', 'nfk-main.md', 'previously personally full 246 in separately frozen preparation'),
        ('NFK complete review', src / 'work/review-natural-fk-input-and-original-prefix-kernel.md', 'nfk-review.md', 'previously personally full 108 in separately frozen preparation'),
        ('IH main', src / 'peer331/work/ns-predictable-prefix-information.md', 'ih-main.md', 'previously personally full 420; fresh 1–90 this batch; no new complete review received'),
        ('OC main', src / 'peer331/work/ns-original-completion-energy-audit.md', 'oc-main.md', 'fresh full 1–125 and 126–245; no separate complete OC review newly obtained or claimed'),
        ('MPC main', ROOT / 'next-terminal-natural-observation/mixed-source-pool-prediction-and-current-certificate-decay.md', 'mpc-main.md', 'same-author previously full 390; fresh source locator and Section 7 exact susceptibility passage'),
        ('MPC complete independent review', ROOT.parent / 'oct11-main-frontier-audit/mpc-review/complete-independent-review.md', 'mpc-review.md', 'previously actually full 298 and author-accepted in separately frozen acceptance'),
        ('PPD current author main', ROOT / 'next-four-component-pool/genuine-padding-pool-mass-and-response-certificate-decay.md', 'ppd-main.md', 'same-author previously full 296; current candidate, no independent verdict'),
        ('PPD contribution ledger', ROOT / 'next-four-component-pool/ppd-source-reading-and-contributions.md', 'ppd-ledger.md', 'same-author previously full 46; provenance only'),
        ('CGP main', src / 'work/completed-geometry-and-pinned-response-interface.md', 'cgp-main.md', 'fresh full 1–150 and 151–218; deduplication, not new pin-response premise'),
        ('CGP complete review', HERE / 'sources/review-completed-geometry-and-pinned-response-interface.md', 'review-completed-geometry-and-pinned-response-interface.md', 'fresh full 1–80 and 81–143; new fixed-10ca full GET'),
        ('CD main', src / 'work/capped-original-completion-and-terminal-variance.md', 'cd-main.md', 'fresh full 1–140 and 141–209; stopping/density contract and deduplication'),
        ('CD complete review', HERE / 'sources/review-capped-original-completion-and-terminal-variance.md', 'review-capped-original-completion-and-terminal-variance.md', 'fresh full 1–45 and 46–87; new fixed-10ca full GET'),
    ]
    old_preparation = json.loads((ROOT / 'preparation-freeze.json').read_text())
    prep_rows = {r['path']: r for r in old_preparation['sources']}
    tree_json = json.loads((ROOT.parent / 'oct11-root-continuation/fixed-unit-tree.json').read_text())
    tree_rows = tree_json['tree']
    tree_by_name = {r['path']: r for r in tree_rows}
    acquisition = json.loads((HERE / 'new-review-source-acquisition.json').read_text())
    new_refs = {Path(r['path']).name: r for r in acquisition}
    manifest = []
    for label, original, name, read_scope in items:
        original_id = identity(original)
        target = HERE / 'sources' / name
        if target.exists():
            assert target.read_bytes() == original.read_bytes(), str(target)
        else:
            target.write_bytes(original.read_bytes())
        copied = identity(target)
        assert copied['sha256'] == original_id['sha256']
        fixed_source = None
        if original.is_relative_to(src):
            rel = str(original.relative_to(src))
            row = prep_rows.get(rel)
            if row:
                assert row['git_blob'] == original_id['git_blob'], (label, row, original_id)
                fixed_source = {'ref': old_preparation['fixed_ref'], 'url': row['url'], 'git_blob': row['git_blob']}
        if original.is_relative_to(old):
            rel = 'work/' + original.name
            row = tree_by_name[rel]
            assert row['sha'] == original_id['git_blob'], (label, row, original_id)
            fixed_source = {'ref': '10ca00b79a25321da9d5e850f9a72963e11e7dde', 'repository_path': 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/' + rel, 'git_blob': row['sha']}
        if name in new_refs:
            r = new_refs[name]
            assert r['git_blob'] == original_id['git_blob']
            fixed_source = {'ref': r['ref'], 'repository_path': r['repository_path'], 'git_blob': r['git_blob']}
        manifest.append({'label': label, 'original': original_id, 'copy': copied, 'actual_read_scope': read_scope, 'fixed_source': fixed_source})
    write_json(HERE / 'source-manifest.json', manifest)
    checks = [
        check_freeze(ROOT / 'next-four-component-pool/ppd-freeze.json', 'bound_objects'),
        check_freeze(ROOT / 'next-terminal-natural-observation/mpc-freeze.json', 'bound_objects'),
        check_freeze(ROOT / 'next-augmentation-pool-observation/fcc-freeze.json', 'bound_files'),
    ]
    write_json(HERE / 'predecessor-integrity.json', checks)
    print(json.dumps({'sources': len(manifest), 'source_copy_mismatches': 0, 'predecessor_bound_counts': [r['bound_count'] for r in checks], 'predecessor_mismatches': 0, 'main': identity(MAIN)}, indent=2))
elif sys.argv[1] == 'seal':
    assert not (HERE / 'lpo-freeze.json').exists()
    text = MAIN.read_text()
    tags = re.findall(r'\\tag\{LPO(\d+)\}', text)
    assert tags == [str(i) for i in range(1, 21)], tags
    controls = [ord(c) for c in text if ord(c) < 32 and c not in '\n\t']
    assert not controls, controls
    for p in HERE.rglob('*'):
        if p.is_file() and p.suffix == '.md':
            assert p.read_bytes().endswith(b'\n'), str(p)
    check_freeze(ROOT / 'next-four-component-pool/ppd-freeze.json', 'bound_objects')
    check_freeze(ROOT / 'next-terminal-natural-observation/mpc-freeze.json', 'bound_objects')
    check_freeze(ROOT / 'next-augmentation-pool-observation/fcc-freeze.json', 'bound_files')
    files = sorted(p for p in HERE.rglob('*') if p.is_file())
    freeze = {'candidate': 'LPO-v1', 'author': '/root/selected_spin_route',
              'status': 'frozen author candidate; no independent verdict',
              'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
              'main': identity(MAIN), 'formula_tags': tags, 'complete_review_request_groups': 10,
              'new_proof_coauthors': [], 'root_role': 'direction and post-derivation scope checks; no new proof step',
              'independent_review_verdicts': [], 'MCE_received_or_read': False,
              'mathematical_programs': 0, 'received_helpers_executed': 0,
              'remote_writes': 0, 'root_only_publication': True, 'original_problem': 'OPEN',
              'bound_objects': [identity(p) for p in files]}
    write_json(HERE / 'lpo-freeze.json', freeze)
    print(json.dumps({'freeze': identity(HERE / 'lpo-freeze.json'), 'main': identity(MAIN), 'bound_count': len(files), 'formula_tags': tags, 'verdicts': []}, indent=2))
elif sys.argv[1] == 'verify':
    result = check_freeze(HERE / 'lpo-freeze.json', 'bound_objects')
    print(json.dumps(result, indent=2))
else:
    raise ValueError('Use prepare, seal or verify.')
