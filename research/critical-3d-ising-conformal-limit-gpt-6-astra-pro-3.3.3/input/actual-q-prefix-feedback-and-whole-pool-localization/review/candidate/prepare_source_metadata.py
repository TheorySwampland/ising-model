from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-fk-feedback-comparison')
AUTHOR = ROOT.parent
WORKSPACE = AUTHOR.parent

def identity(path):
    body = path.read_bytes()
    return {'bytes': len(body), 'LF': body.count(b'\n'), 'CR': body.count(b'\r'),
            'final_LF': body.endswith(b'\n'), 'sha256': hashlib.sha256(body).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(body)).encode() + b'\0' + body).hexdigest()}

def write_new(path, value):
    with path.open('x', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')

def member(freeze, path):
    d = json.loads(freeze.read_text())
    rows = next(d[k] for k in ['bound_objects', 'bound_files', 'files', 'bound'] if k in d)
    matches = [r for r in rows if (Path(r['path']) if Path(r['path']).is_absolute() else freeze.parent / r['path']).resolve() == path.resolve()]
    if len(matches) != 1:
        raise ValueError(('unique frozen member required', str(path), len(matches)))
    actual = identity(path)
    mismatch = [k for k in actual if k in matches[0] and actual[k] != matches[0][k]]
    if mismatch:
        raise ValueError((str(path), mismatch))
    return {'authority_freeze': str(freeze), 'original_path': str(path),
            'original_frozen_member': matches[0]['path'], 'compared_fields': [k for k in actual if k in matches[0]],
            **actual, 'differences': mismatch}

wpv = AUTHOR / 'next-whole-pool-colored-variance'
gcv = AUTHOR / 'next-even-variance-actual-selector'
fcc = AUTHOR / 'next-augmentation-pool-observation'
fccr = WORKSPACE / 'oct11-main-frontier-audit/fcc-review'
wpvr = WORKSPACE / 'oct11-main-frontier-audit/wpv-review'
jobs = []
for name in ['cfk-main.md', 'cfk-review.md', 'ssg-main.md', 'ssg-review.md', 'ssg-roles.md',
             'ppd-main.md', 'ppd-review.md', 'ppd-roles.md', 'gm-main.md', 'gm-review.md',
             'rpf-main.md', 'rpf-review.md', 'rpf-roles.md']:
    jobs.append((name, wpv / 'sources' / name, wpv / 'wpv-freeze.json'))
for name in ['bfv-main.md', 'bfv-review.md']:
    jobs.append((name, gcv / 'sources' / name, gcv / 'gcv-freeze.json'))
jobs.extend([
    ('fcc-main.md', fcc / 'augmentation-certificate-decay-and-four-component-pool-response.md', fcc / 'fcc-freeze.json'),
    ('fcc-review.md', fccr / 'complete-independent-review.md', fccr / 'review-freeze.json'),
    ('wpv-main.md', wpv / 'whole-pool-response-and-colored-fk-variance.md', wpv / 'wpv-freeze.json'),
    ('wpv-review.md', wpvr / 'complete-independent-review.md', wpvr / 'review-freeze.json')
])
old_manifest = json.loads((wpv / 'source-manifest.json').read_text())
old_rows = {r['copied_path']: r for r in old_manifest['records']}
copies = []
for name, source, freeze in jobs:
    row = member(freeze, source)
    target = ROOT / 'sources' / name
    with target.open('xb') as f:
        f.write(source.read_bytes())
    if target.read_bytes() != source.read_bytes():
        raise ValueError(('copy', name))
    row['copied_path'] = str(target.relative_to(ROOT))
    row['exact_copy'] = True
    inherited = old_rows.get('sources/' + name)
    if inherited:
        row['inherited_fixed_source_locators'] = inherited.get('inherited_fixed_source_locators', [])
        row['locator_manifest'] = str(wpv / 'source-manifest.json')
    copies.append(row)

remote = []
for evidence in sorted((ROOT / 'get-evidence').glob('*.json')):
    result = json.loads(evidence.read_text())
    if not isinstance(result, dict):
        continue
    item = result.get('structuredContent', {})
    if not isinstance(item, dict) or not isinstance(item.get('sha'), str):
        continue
    body = item.get('content')
    if not isinstance(body, str):
        raise ValueError(('missing utf8 body', str(evidence)))
    candidates = [p for p in (ROOT / 'sources').iterdir() if p.is_file() and p.read_bytes() == body.encode('utf-8')]
    if len(candidates) != 1:
        raise ValueError(('unique retained body required', str(evidence), [p.name for p in candidates]))
    actual = identity(candidates[0])
    if actual['git_blob'] != item['sha']:
        raise ValueError(('returned Git blob mismatch', str(evidence)))
    remote.append({'copied_path': str(candidates[0].relative_to(ROOT)), 'get_evidence': str(evidence.relative_to(ROOT)),
                   **actual, 'returned_blob': item['sha'], 'returned_blob_matches': True,
                   'exact_retained_UTF8_body': True, 'display_url': item.get('display_url')})

freezes = sorted({freeze for _, _, freeze in jobs})
record = {'kind': 'QPF source-byte verification; not mathematical proof or inherited review',
          'actor': '/root/selected_spin_route', 'created_utc': datetime.now(timezone.utc).isoformat(),
          'fresh_initial_ref': '3ae914283f6720581d07a0b283e8fe022e4ff2f6',
          'later_B17_ref': 'd7713db95404c390b69b6c474307a1be682eceeb',
          'remote_copies': remote, 'remote_copy_count': len(remote),
          'old_copies': copies, 'old_copy_count': len(copies),
          'old_authority_freeze_identities': [{'path': str(p), **identity(p)} for p in freezes],
          'old_full_packages_reverified': 0, 'identity_differences': 0,
          'mathematical_programs': 0, 'received_helpers_executed_imported_sourced': 0,
          'remote_or_peer_writes': 0}
write_new(ROOT / 'source-identities.json', record)
print(json.dumps({'remote_copies': len(remote), 'old_copies': len(copies), 'direct_old_members': len(copies),
                  'old_freeze_identities': len(freezes), 'differences': 0}))
