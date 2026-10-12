"""Self-authored BCR old-source preparation metadata, not a math checker.

Copy only newly received FNC top-level records and the two direct HV bodies.
Reuse exact already-frozen personal source evidence by absolute identity binding.
Never execute/import a received helper; never open RG or unassigned candidates.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-main-frontier-audit/bcr-review-preparation'
FNC = BASE / 'oct11-selected-spin-route/next-hv-weighted-variance-response'
HV = BASE / 'oct11-root-continuation/peer3310-batch14-intake'
RPF_REVIEW = BASE / 'oct11-main-frontier-audit/rpf-review'
RPF_PREP = BASE / 'oct11-main-frontier-audit/rpf-review-preparation'
RPF_AUTHOR = BASE / 'oct11-selected-spin-route/next-irm-minimum-hit-response'
ID_KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def same(path, expected):
    got = identity(path)
    assert all(got[k] == expected[k] for k in ID_KEYS if k in expected), str(path)
    return got


def write_json(path, data):
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def verify_freeze(path, key, expected_sha):
    got = identity(path)
    assert got['sha256'] == expected_sha, str(path)
    doc = load(path)
    for row in doc[key]:
        target = Path(row['path'])
        if not target.is_absolute():
            target = path.parent / target
        same(target, row)
    return {'path': str(path), 'identity': got, 'bound_count_checked': len(doc[key]),
            'differences': 0, 'scope': 'Current byte verification only; no new semantic reading by hashing.'}


assert OUT.is_dir() and (OUT / 'opening-contact.json').is_file()
assert not (OUT / 'source-intake.json').exists()
checks = []
checks.append(verify_freeze(RPF_REVIEW / 'review-freeze.json', 'bound_files',
                          '787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32'))
checks.append(verify_freeze(RPF_PREP / 'freeze.json', 'bound_files',
                          'edaa10f4b23540192a1d6827608b1ae543a0442c735762e48fcb0b8ea6ddf32c'))
checks.append(verify_freeze(RPF_AUTHOR / 'rpf-freeze.json', 'bound_objects',
                          'cbac80213f3db59e26ab2149b2abc5474ad92699416eab46453a30d7aab3bcd6'))
fnc_freeze = load(FNC / 'fnc-freeze.json')
assert fnc_freeze['main']['sha256'] == 'd2bff12c6995a2cbfd4bfb71aaed0b39a729e2b73fda8586f703a752725e601d'
assert len(fnc_freeze['bound_objects']) == 32
checks.append(verify_freeze(FNC / 'fnc-freeze.json', 'bound_objects', identity(FNC / 'fnc-freeze.json')['sha256']))
checks.append(verify_freeze(FNC / 'hv-preparation-freeze.json', 'bound_objects',
                          '87900ce04a27dc4a654b326827cbc2d633d8cc5d4b36a5defcbb5aa4b78b719a'))

source_manifest = load(FNC / 'comparison-source-manifest.json')
assert len(source_manifest['records']) == 23
source_checks = []
for row in source_manifest['records']:
    original = Path(row.get('original_readonly_path', row.get('original_delivered_readonly_path')))
    copied = FNC / row['copied_path']
    same(original, row['identity'])
    same(copied, row['identity'])
    assert original.read_bytes() == copied.read_bytes()
    source_checks.append({'fnc_source': str(copied), 'original_source': str(original),
                          'identity': row['identity'], 'differences': 0})

(OUT / 'received-fnc').mkdir()
(OUT / 'sources').mkdir()
copies = []
for row in fnc_freeze['bound_objects']:
    if '/' not in row['path']:
        original = FNC / row['path']
        target = OUT / 'received-fnc' / row['path']
        with target.open('xb') as handle:
            handle.write(original.read_bytes())
        same(target, row)
        copies.append({'original_path': str(original), 'retained_copy': str(target.relative_to(OUT)),
                       'identity': identity(target), 'differences': 0})
target = OUT / 'received-fnc/fnc-freeze.json'
with target.open('xb') as handle:
    handle.write((FNC / 'fnc-freeze.json').read_bytes())
copies.append({'original_path': str(FNC / 'fnc-freeze.json'),
               'retained_copy': str(target.relative_to(OUT)), 'identity': identity(target), 'differences': 0})
assert len(copies) == 10

acquisition = load(HV / 'acquisition-record.json')
hv_freeze = load(HV / 'intake-freeze.json')
hv_names = ('history-variance-loss.md', 'history-variance-loss-review.md')
hv_bounds = [row for row in hv_freeze['bound_files'] if Path(row['path']).name in hv_names]
assert len(hv_bounds) == 2
hv_receipts = [row for row in acquisition['sources'] if Path(row['path']).name in hv_names]
assert len(hv_receipts) == 2
hv_records = []
for oldname, newname, ranges in [('history-variance-loss.md', 'HV-main.md', [[1,245],[246,490],[491,733]]),
                                  ('history-variance-loss-review.md', 'HV-review.md', [[1,215],[216,430]])]:
    original = HV / oldname
    expected = next(row for row in hv_bounds if Path(row['path']).name == oldname)
    origin = next(row for row in hv_receipts if Path(row['path']).name == oldname)
    got = same(original, expected)
    assert got['git_blob'] == origin['returned_sha'] == origin['expected_tree_blob']
    target = OUT / 'sources' / newname
    with target.open('xb') as handle:
        handle.write(original.read_bytes())
    same(target, got)
    copies.append({'original_path': str(original), 'retained_copy': str(target.relative_to(OUT)),
                   'identity': got, 'differences': 0})
    hv_records.append({'id': newname[:-3], 'retained_copy': str(target.relative_to(OUT)),
                       'identity': got, 'fixed_source': origin,
                       'current_first_personal_complete': True, 'actual_complete_LF_ranges': ranges,
                       'current_GET': False, 'root_GET_is_not_my_GET': True,
                       'new_review_vote': False})

acq_bound = next(row for row in hv_freeze['bound_files'] if Path(row['path']).name == 'acquisition-record.json')
same(HV / 'acquisition-record.json', acq_bound)
write_json(OUT / 'HV-acquisition-extract.json', {
    'kind': 'Selected HV provenance only; not a copy or semantic read of the RG bodies',
    'current_reader': '/root/main_frontier_audit',
    'original_acquisition': {'path': str(HV / 'acquisition-record.json'), **identity(HV / 'acquisition-record.json')},
    'original_intake_freeze': {'path': str(HV / 'intake-freeze.json'), **identity(HV / 'intake-freeze.json')},
    'actual_selected_acquisition_rows': hv_receipts, 'actual_selected_bound_rows': hv_bounds,
    'all_seven_root_bound_files_rechecked': False,
    'RG_files_neither_opened_nor_hashed': True,
    'RG_indirect_metadata_contact': 'Directory filenames and HV/FNC provenance text mention RG and its historical author freeze; no RG body, review, formula or mathematical result was opened/adopted.',
    'HV_review_object_limit': 'Current full main 733 LF; review targets mathematical freeze 719 LF, blob 99b0029106be4eb5947901f1f1bb2f0f85c8b51f. The 719-LF body was not acquired or independently diffed here. Current main states status/provenance-only changes.',
    'root_acquisition_or_ancestor_reading_not_inherited': True,
})

prior = load(RPF_PREP / 'source-reading-coverage.json')
prior_review = load(RPF_REVIEW / 'source-object-coverage.json')
reuse = []
for row in prior['records']:
    path = RPF_PREP / row['retained_copy']
    got = same(path, row)
    assert row['cumulative_personal_complete_body'] is True
    reuse.append({'id': row['id'], 'object_kind': row['object_kind'],
                  'existing_frozen_path': str(path), 'identity': got,
                  'prior_personal_complete_body': True, 'current_body_read_ranges': [],
                  'current_scope': 'Exact same-person prior complete reading reused; no new full redisplay claimed.',
                  'prior_evidence': {'path': str(RPF_PREP / 'source-reading-coverage.json'),
                                     'identity': identity(RPF_PREP / 'source-reading-coverage.json'),
                                     'record_id': row['id']},
                  'exact_prior_record': row, 'other_persons_reading_inherited': False,
                  'new_review_vote': False})
for item_id, path, evidence, kind in [
    ('RPF-main', RPF_REVIEW / 'received-rpf/root-fusion-and-parity-measurable-irm-pool-response.md',
     RPF_REVIEW / 'formula-and-request-coverage.json', 'mathematical_main_or_complete_review'),
    ('RPF-own-review', RPF_REVIEW / 'complete-independent-review.md',
     RPF_REVIEW / 'review-freeze.json', 'mathematical_main_or_complete_review'),
    ('RPF-author-roles', RPF_REVIEW / 'received-rpf/source-reading-and-contributions.md',
     RPF_REVIEW / 'source-object-coverage.json', 'role_instruction_or_problem'),
    ('MPC-author-roles', RPF_REVIEW / 'received-rpf/sources/mpc-roles.md',
     RPF_REVIEW / 'source-object-coverage.json', 'role_instruction_or_problem'),
]:
    reuse.append({'id': item_id, 'object_kind': kind, 'existing_frozen_path': str(path),
                  'identity': identity(path), 'prior_personal_complete_body': True,
                  'current_body_read_ranges': [],
                  'current_scope': 'Personally complete in the just-frozen RPF review; exact role and source record reused.',
                  'prior_evidence': {'path': str(evidence), 'identity': identity(evidence)},
                  'other_persons_reading_inherited': False, 'new_review_vote': False})
assert len(reuse) == 45

old_hashes = {row['identity']['sha256'] for row in reuse}
old_metadata_hashes = {row['sha256'] for row in load(RPF_REVIEW / 'review-freeze.json')['bound_files']}
new_hv_hashes = {row['identity']['sha256'] for row in hv_records}
for row in source_checks:
    digest = row['identity']['sha256']
    if digest in new_hv_hashes:
        row['semantic_scope'] = 'Current first personal complete HV main/review; no independent FNC/BCR verdict.'
    elif digest in old_hashes:
        row['semantic_scope'] = 'Personally complete old mathematical or role body, reused by exact identity.'
    else:
        assert digest in old_metadata_hashes
        row['semantic_scope'] = 'Old RPF metadata previously structurally read; byte/source provenance, not a math body.'

metadata_refs = []
for path in [RPF_REVIEW / 'review-freeze.json', RPF_REVIEW / 'source-object-coverage.json',
             RPF_REVIEW / 'formula-and-request-coverage.json', RPF_REVIEW / 'source-reading-and-scope.md',
             RPF_REVIEW / 'contact-and-execution.md', RPF_REVIEW / 'final-readback.md',
             RPF_PREP / 'freeze.json', RPF_PREP / 'source-reading-coverage.json',
             RPF_PREP / 'source-intake-and-reuse.json', RPF_PREP / 'independent-source-preparation.md',
             RPF_PREP / 'contact-and-execution.md', RPF_PREP / 'final-readback.md',
             RPF_AUTHOR / 'rpf-freeze.json', RPF_AUTHOR / 'source-manifest.json']:
    metadata_refs.append({'path': str(path), 'identity': identity(path),
                          'scope': 'Existing immutable personal or author source evidence; no current full body reread claimed.'})

result = {
    'kind': 'BCR independent old-source intake and exact personal reuse',
    'preparer': '/root/main_frontier_audit', 'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'candidate_BCR_received_or_read': False, 'BCR_verdict': None, 'new_review_votes': 0,
    'FNC_current_scope': 'Complete author candidate and metadata source uptake; independent FNC review not formally received.',
    'FNC_frozen_main': fnc_freeze['main'], 'FNC_freeze_identity': identity(FNC / 'fnc-freeze.json'),
    'FNC_current_full_read': {'main_ranges': [[1,112],[113,224],[225,336]], 'roles_LF': 64,
                              'request_LF': 23, 'author_readback_LF': 11, 'HV_preparation_LF': 15},
    'FNC_metadata_actual_scope': 'All freeze headers and32 bound rows; all23 manifest records and headers; complete source-contact61 and HV-preparation-freeze51; every execution field,23 checks and all4 old-freeze records (first37 checks read in earlier schema display).',
    'copied_objects': copies, 'new_copy_count': len(copies),
    'FNC_source_original_copy_checks': source_checks, 'FNC_source_count': 23,
    'HV_current_full_records': hv_records,
    'current_first_personal_complete_math_bodies': 3,
    'current_first_personal_complete_math_LF': 1499,
    'same_person_old_source_reuse': reuse, 'same_person_old_source_reuse_count': len(reuse),
    'existing_metadata_evidence_bindings': metadata_refs,
    'current_freeze_byte_checks': checks,
    'current_raw_bound_checks_including_overlaps': sum(row['bound_count_checked'] for row in checks),
    'hashing_is_not_semantic_reading': True,
    'current_remote_GET': 0, 'current_primary_GET': 0, 'remote_writes': 0,
    'received_helpers_executed_or_imported': 0, 'mathematical_programs': 0,
    'old_frozen_packages_modified': False, 'differences': 0,
    'RG_contact': 'Nonzero indirect filename/role/freeze-identity mention contact; RG main/review body and mathematics not opened or adopted.',
    'BCR_root_intake_MGC_MCE_other_new_candidate_contact': False,
    'own_prior_critical_primary_scope_not_expanded': prior['primary_scope'],
    'old_peer_HC_SP_PV_M_and_complete_primary_papers_newly_read': False,
    'new_theorem_uptake_from_unread_peer_ancestors_or_review_alone': False,
    'original_problem': 'OPEN',
}
write_json(OUT / 'source-intake.json', result)
print(json.dumps({'result': 'completed', 'recorded_utc': result['recorded_utc'],
                  'copies': len(copies), 'FNC_source_checks': len(source_checks),
                  'same_person_reuse_records': len(reuse), 'freeze_check_counts': [row['bound_count_checked'] for row in checks],
                  'raw_bound_checks_including_overlaps': result['current_raw_bound_checks_including_overlaps'],
                  'differences': 0, 'intake_identity': identity(OUT / 'source-intake.json'),
                  'FNC_freeze_identity': result['FNC_freeze_identity']}, ensure_ascii=False))
