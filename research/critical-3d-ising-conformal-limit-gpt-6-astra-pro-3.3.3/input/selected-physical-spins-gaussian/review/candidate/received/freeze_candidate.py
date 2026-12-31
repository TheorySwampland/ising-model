"""Self-authored byte/source metadata only. Run with uv run; no mathematical test."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route')
PREP_SHA = '4369377fa6293ba972b034b3dae326ffaf5252701d244d558bbb4827ac52c988'
MAIN_SHA = '0185ae2de1b1912e6e31cd94478f29e953dbf7882b41208f8f99ba2182b8474a'
REF = '10ca00b79a25321da9d5e850f9a72963e11e7dde'
REPO = 'TheorySwampland/ising-model'


def metadata(path):
    raw = path.read_bytes()
    return {
        'path': str(path.relative_to(ROOT)),
        'bytes': len(raw),
        'LF': raw.count(b'\n'),
        'CR': raw.count(b'\r'),
        'sha256': hashlib.sha256(raw).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest(),
    }


def write_new_json(path, value):
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


prep_path = ROOT / 'preparation-freeze.json'
assert metadata(prep_path)['sha256'] == PREP_SHA
prep = json.loads(prep_path.read_text())
old_source_checks = []
for source in prep['sources']:
    meta = metadata(ROOT / 'sources' / source['path'])
    assert meta['sha256'] == source['sha256']
    assert meta['git_blob'] == source['sha'] == source['git_blob']
    old_source_checks.append({'path': meta['path'], 'sha256': meta['sha256'], 'git_blob': meta['git_blob'], 'unchanged': True})

supplements = []
for name, blob, scope in [
    ('complete-posterior-energy-comparison.md', '473ae7988c6debac984b1eced2f4721bf2a90513', 'Section 8 original Gaussian intensity definition only'),
    ('gaussian-likelihood-moment-budget.md', '711bf6e6c0d8a34be51cda78d0d000bd2599c0d1', 'Section 5 original Gaussian intensity definition only'),
]:
    meta = metadata(ROOT / 'post-preparation-sources' / name)
    assert meta['git_blob'] == blob
    supplements.append({**meta, 'remote_blob': blob, 'repo_path': 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/' + name, 'adopted_scope': scope, 'full_math_audit_claimed': False})

supplement_manifest = {
    'agent': '/root/selected_spin_route',
    'repository': REPO,
    'fixed_ref': REF,
    'status': 'post-preparation definition supplement; no review vote',
    'preparation_sha256': PREP_SHA,
    'sources': supplements,
    'old_scl_recovery': {
        'reported_blob': '1097bb9fb85743e743e765c712cb0ac0980e8e25',
        'reported_sha256': '5858ec1e9dd75b950c9d3d8cc921b29569f0a662b8ba1fac3f4c9a67c1bffb0e',
        'reported_LF': 178,
        'tool': 'mcp__codex_apps__github_fetch_blob',
        'result': 'HTTP 404 NOT_FOUND',
        'body_recovered': False,
        'review_package_recovered': False,
        'actual_scope': 'parent-disclosed summary only, after preparation freeze',
    },
}
write_new_json(ROOT / 'post-preparation-source-manifest.json', supplement_manifest)

main_path = ROOT / 'selected-physical-spins-and-gaussian-observations.md'
main_meta = metadata(main_path)
assert main_meta['sha256'] == MAIN_SHA
assert main_meta['LF'] == 421
text = main_path.read_text()
tags = re.findall(r'\\tag\{SSG(\d+)\}', text)
assert tags == [str(i) for i in range(1, 34)]
assert text.count('\\[') == text.count('\\]') == 33
request = (ROOT / 'complete-independent-review-request.md').read_text()
assert MAIN_SHA in request
assert len(re.findall(r'^\d+\. \*\*', request, flags=re.M)) == 10

bound_files = [
    'selected-physical-spins-and-gaussian-observations.md',
    'complete-independent-review-request.md',
    'contribution-and-execution-ledger.md',
    'post-preparation-source-disclosure.md',
    'post-preparation-source-manifest.json',
    'post-preparation-sources/complete-posterior-energy-comparison.md',
    'post-preparation-sources/gaussian-likelihood-moment-budget.md',
    'history/ssg-initial-unfrozen-draft.md',
    'history/initial-draft-preservation.json',
    'preparation-freeze.json',
    'preparation.md',
    'source-acquisition.json',
    'freeze_preparation.py',
    'freeze_candidate.py',
]
frozen = {
    'agent': '/root/selected_spin_route',
    'unit': 'Ising 3.3.3',
    'version': 'SSG-v1',
    'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
    'status': 'author-frozen candidate; full nonauthor review requested; no PASS recorded',
    'repository_read_ref': REF,
    'root_only_publication': True,
    'original_problem': 'OPEN; fixed-power full-mesh non-Gaussian conformal limit not proved',
    'main': main_meta,
    'formula_tags': ['SSG' + tag for tag in tags],
    'requested_review_groups': 10,
    'old_preparation_sha256': PREP_SHA,
    'old_full_math_bodies': prep['full_mathematical_bodies'],
    'old_full_math_LF': prep['full_mathematical_LF'],
    'new_external_math_programs': [],
    'received_helpers_executed': [],
    'metadata_program_only': True,
    'bound_files': [metadata(ROOT / name) for name in bound_files],
    'old_sources_unchanged': old_source_checks,
    'review_verdicts': [],
}
write_new_json(ROOT / 'candidate-freeze.json', frozen)
print(json.dumps({'main': main_meta, 'freeze': metadata(ROOT / 'candidate-freeze.json'), 'supplement': metadata(ROOT / 'post-preparation-source-manifest.json'), 'request': metadata(ROOT / 'complete-independent-review-request.md'), 'old_sources_unchanged': len(old_source_checks), 'supplement_blobs_verified': len(supplements), 'formula_tags': len(tags), 'review_groups': 10, 'review_verdicts': []}, indent=2))
