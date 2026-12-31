"""Self-authored PPD old-source receipt: byte/JSON/copy metadata only.

This script never executes or imports source helpers and does no mathematics.
"""
from pathlib import Path
import datetime
import hashlib
import json
import shutil

OWN = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route')
DEST = OWN / 'ppd-review-preparation'
FCC = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-augmentation-pool-observation')
TREE = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/fixed-unit-tree.json')

def identity(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def copy_checked(src, dst, expected=None):
    actual = identity(src)
    if expected:
        for key in actual:
            if key in expected:
                assert actual[key] == expected[key], (src, key, actual[key], expected[key])
    assert not dst.exists(), dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    assert identity(dst) == actual
    return {'original_path': str(src), 'copy_path': str(dst), **actual,
            'copy_matches': True, 'text_read_status': 'receipt is metadata only; actual reading tracked separately'}

manifest = FCC / 'fcc-freeze.json'
assert identity(manifest)['sha256'] == '53636ec53ffc3f69f36a94a0dcc3fb69e4179a064afbf7c893de079918155723'
data = json.loads(manifest.read_text())
assert len(data['bound_files']) == 41
rows = []
for row in data['bound_files']:
    rel = Path(row['path'])
    assert not rel.is_absolute() and '..' not in rel.parts
    rows.append(copy_checked(FCC/rel, DEST/'received-fcc'/rel, row))
manifest_row = copy_checked(manifest, DEST/'received-fcc/fcc-freeze.json')

tree = json.loads(TREE.read_text())
assert tree['sha'] == '0bc162c63006f0d174c227e2cc7eedb50042cc85'
assert not tree['truncated']
sp_rows = []
for name, blob in [('SP.md','53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5'),
                   ('SP-review.md','fed141c144440dab2c29f080e5b66b1e5bd5b086')]:
    rel = 'input/input-retention-and-native-prediction-contrast/contrast-review/independent-preparation/sources/'+name
    matches = [r for r in tree['tree'] if r['path'] == rel]
    assert len(matches) == 1 and matches[0]['sha'] == blob
    row = copy_checked(OWN/'source/ancestors'/name, DEST/'source-reuse'/name, {'git_blob': blob})
    row.update({'fixed_ref': '10ca00b79a25321da9d5e850f9a72963e11e7dde',
                'repository': 'TheorySwampland/ising-model',
                'full_repo_path': 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/'+rel,
                'actual_fixed_tree_leaf': matches[0],
                'fixed_tree_provenance': 'Root prior actual fixed GitHub GET, same-session readonly tree reuse; no new PPD GET claimed'})
    sp_rows.append(row)

prior = []
for rel, target in [
 ('mce-review-preparation/preparation-freeze.json','mce-preparation-freeze.json'),
 ('mce-review-preparation/final-source-scope.json','mce-preparation-source-scope.json'),
 ('mce-review/review-freeze.json','mce-review-freeze.json'),
 ('mce-review/source-reading-and-scope.md','mce-review-source-scope.md'),
 ('mce-review/execution-and-contact.md','mce-review-execution.md'),
 ('mce-review/received/sources/mpc-full-review.md','mpc-full-review.md'),
]:
    src = OWN/rel
    if src.exists():
        prior.append(copy_checked(src, DEST/'own-history'/target))
    else:
        prior.append({'requested_original_path': str(src), 'copy_path': None,
                      'exists': False, 'note': 'Metadata locator check only; actual correct path to be found before any claim of retained body'})

receipt = {'task': 'PPD independent old-source preparation',
 'actor': '/root/source_response_route',
 'receipt_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'preparation_initial_clock_utc': '2026-10-12 02:36:37 UTC',
 'new_directory_absence_checks': 'test ! -e returned exit 0 before mkdir; mkdir succeeded',
 'PPD_candidate_received': False,
 'PPD_candidate_or_root_mass_gate_or_selected_followup_opened': False,
 'FCC_received_as': 'Earlier frozen author source, not prospective PPD candidate',
 'FCC_review_received_at_this_receipt': False,
 'FCC_prior_contact': 'MCE author-reported finite motivation and FCC identity/locator notes only; no prior direct FCC main/proof reading',
 'FCC_author_manifest_independent_review_verdicts_at_freeze': data['independent_review_verdicts'],
 'FCC_bound_count': len(rows), 'FCC_rows': rows, 'FCC_manifest': manifest_row,
 'SP_rows': sp_rows, 'fixed_tree_identity': {'path': str(TREE), **identity(TREE)},
 'own_history_rows': prior,
 'mathematical_programs': False, 'received_helpers_executed_or_imported': False,
 'all_copies_match': True,
 'receipt_is_not_full_reading_claim': True}
out = DEST/'initial-source-receipt.json'
assert not out.exists()
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'fcc_bound':len(rows),'fcc_manifest_match':True,'sp_fixed_leaves_match':2,
 'own_history_copied':sum(r.get('copy_matches',False) for r in prior),
 'unresolved_metadata_locators':[r['requested_original_path'] for r in prior if r.get('exists') is False],
 'received_helpers_executed':False,'mathematical_programs':False,'receipt':str(out)},ensure_ascii=False))
