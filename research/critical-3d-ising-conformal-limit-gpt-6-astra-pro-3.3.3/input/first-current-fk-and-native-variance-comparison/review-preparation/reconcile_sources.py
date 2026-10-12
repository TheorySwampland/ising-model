"""Own metadata only: identities, copies, declared reading scopes. No mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from collections import defaultdict, Counter

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review-preparation')
BASE = ROOT.parent.parent
OWN = ROOT.parent
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
BLOCKED_NAMES = {'retained-gram-response.md', 'retained-gram-response-review.md'}
DIFFS = []

def data(path):
    p = Path(path)
    assert p.name not in BLOCKED_NAMES, str(p)
    assert 'next-hv-weighted-variance-response' not in p.parts, str(p)
    assert p.is_file(), str(p)
    return p.read_bytes()

def identity_bytes(b):
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def identity(path):
    return identity_bytes(data(path))

def read_json(path):
    return json.loads(data(path))

def write_json(name, obj):
    dest = ROOT / name
    assert not dest.exists(), str(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def check(path, expected):
    got = identity(path)
    for key in FIELDS:
        if key in expected and expected[key] != got[key]:
            DIFFS.append({'path': str(path), 'field': key, 'expected': expected[key], 'actual': got[key]})
    return got

def entries(obj):
    for key in ('bound_files', 'bound_objects', 'files'):
        if key in obj:
            rows = obj[key]
            if isinstance(rows, dict):
                rows = [dict(v, path=k) for k, v in rows.items()]
            assert isinstance(rows, list)
            return key, rows
    raise AssertionError('No explicit binding list')

def verify_manifest(path, expected=None):
    path = Path(path)
    mid = check(path, expected or {})
    obj = read_json(path)
    key, rows = entries(obj)
    before = len(DIFFS)
    checked = []
    for row in rows:
        p = Path(row['path'])
        if not p.is_absolute():
            p = path.parent / p
        expected_row = row.get('identity', row)
        got = check(p, expected_row)
        assert 'sha256' in expected_row, str(p)
        checked.append({'path': str(p), **got})
    return {'path': str(path), 'identity': mid, 'bound_key': key,
            'bound_checked': len(rows), 'differences': DIFFS[before:], 'members': checked}

initial = read_json(ROOT / 'initial-intake.json')
copies = list(initial['copies'])
for row in copies:
    check(row['original_path'], row)
    check(ROOT / row['retained_path'], row)

supplemental = []
def copy_exact(src, relative, expected=None):
    src = Path(src)
    got = check(src, expected or {})
    dst = ROOT / relative
    assert not dst.exists(), str(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(data(src))
    assert identity(dst) == got
    row = {'original_path': str(src), 'retained_path': relative, **got,
           'earlier_own_exact_byte_matches': [],
           'byte_match_alone_does_not_prove_semantic_reading': True}
    copies.append(row)
    supplemental.append(row)

mgc_dir = BASE / 'oct11-root-continuation/mgc-root-intake'
mgc_manifest = mgc_dir / 'reception-freeze.json'
mgc_check = verify_manifest(mgc_manifest, {'sha256': '1db0f383e5341766f0f7af38aee723feeed9e51aa35c7001ebc281f9c4b908cd'})
for row in entries(read_json(mgc_manifest))[1]:
    copy_exact(mgc_dir / row['path'], 'received-mgc-acceptance/' + row['path'], row)
copy_exact(mgc_manifest, 'received-mgc-acceptance/reception-freeze.json', mgc_check['identity'])
for stem in ('npf-main.md', 'npf-review.md'):
    copy_exact(OWN / 'ppd-review/received/sources' / stem, 'prior-source-reuse/' + stem)

rpf_manifest = read_json(ROOT / 'received-rpf/source-manifest.json')
source_checks = []
for row in rpf_manifest['records']:
    expected = row['identity']
    current_copy = ROOT / 'received-rpf' / row['local_path']
    original = Path(row['original_readonly_path'])
    source_checks.append({'group': 'RPF32', 'retained_path': str(current_copy.relative_to(ROOT)),
        'original_path': str(original), 'identity': check(original, expected),
        'copy_identity': check(current_copy, expected),
        'locators': row.get('inherited_fixed_source_locators', [])})

lpo_author_dir = BASE / 'oct11-selected-spin-route/next-completed-unit-noise-response'
lpo_manifest = read_json(ROOT / 'received-lpo/source-manifest.json')
for row in lpo_manifest:
    original = Path(row['original']['path'])
    relative = Path(row['copy']['path']).relative_to(lpo_author_dir)
    current_copy = ROOT / 'received-lpo' / relative
    source_checks.append({'group': 'LPO20', 'label': row['label'],
        'retained_path': str(current_copy.relative_to(ROOT)), 'original_path': str(original),
        'identity': check(original, row['original']),
        'copy_identity': check(current_copy, row['copy']), 'locators': row.get('fixed_source')})
for row in read_json(ROOT / 'received-lpo/source-supplement-manifest.json'):
    original = Path(row['original_path'])
    relative = Path(row['copy_path']).relative_to(lpo_author_dir)
    current_copy = ROOT / 'received-lpo' / relative
    source_checks.append({'group': 'LPO1-supplement', 'label': row['label'],
        'retained_path': str(current_copy.relative_to(ROOT)), 'original_path': str(original),
        'identity': check(original, row), 'copy_identity': check(current_copy, row), 'locators': None})

ancestor_checks = [verify_manifest(row['path'], row['identity'])
                   for row in rpf_manifest['old_frozen_integrity']]
assert sum(row['bound_checked'] for row in ancestor_checks) == 197
own_checks = []
for retained in ('ssg-preparation-freeze.json', 'ppd-preparation-freeze.json',
                 'ppd-review-freeze.json', 'mgc-review-freeze.json'):
    prior = next(x for x in initial['prior_own_evidence'] if x['retained_path'] == 'prior-own/' + retained)
    own_checks.append(verify_manifest(prior['original_path'], prior))

text_identity_checks = []
for relative, drop_start, drop_end, expected in [
    ('received-rpf/sources/cgp-main.md', 2, 4,
     {'bytes': 18364, 'LF': 216, 'sha256': '6d393dacb4b2d4949508edcd8393b3037baf9b283b96fcf4d20b9913f4b3ff98',
      'git_blob': '64705d1c5ff98e176e422d202cf4f7a8197f5658'}),
    ('received-lpo/sources/cd-main.md', 0, 4,
     {'bytes': 19485, 'LF': 205, 'sha256': 'da6d4d31c0cbc7fa1027017a8a27ea7e9cff95ece946fc8b8636d3755bfb9007',
      'git_blob': 'c50f99024ca763bb19d40e05875285f0ffab6672'})]:
    lines = data(ROOT / relative).splitlines(keepends=True)
    reconstructed = b''.join(lines[:drop_start] + lines[drop_end:])
    got = identity_bytes(reconstructed)
    for key, value in expected.items():
        assert got[key] == value, (relative, key, got[key], value)
    text_identity_checks.append({'published_copy': relative, 'removed_publication_only_LF': [drop_start + 1, drop_end],
        'in_memory_reconstruction_identity': got, 'review_bound_old_v2_identity_matched': True,
        'old_v1_body_fetched': False, 'source_bytes_modified': False,
        'scope': 'Literal publication text identity only; no mathematics program or reconstructed old metadata reading.'})

current_full = {
 'received-rpf/author-readback.md', 'received-rpf/complete-independent-review-request.md',
 'received-rpf/root-fusion-and-parity-measurable-irm-pool-response.md',
 'received-rpf/source-manifest.json', 'received-rpf/source-reading-and-contributions.md',
 'received-rpf/rpf-freeze.json',
 'received-rpf/sources/root-agents.md', 'received-rpf/sources/own-problem.md',
 'received-rpf/sources/cfk-main.md', 'received-rpf/sources/ccs-main.md',
 'received-rpf/sources/cgp-main.md', 'received-rpf/sources/cgp-review.md',
 'received-lpo/actual-one-answer-lh-hit-and-vanishing-pool-observation.md',
 'received-lpo/author-readback.md', 'received-lpo/complete-independent-review-request.md',
 'received-lpo/new-review-source-acquisition.json', 'received-lpo/predecessor-integrity.json',
 'received-lpo/source-manifest.json', 'received-lpo/source-reading-and-contributions.md',
 'received-lpo/source-supplement-manifest.json', 'received-lpo/lpo-freeze.json',
 'received-lpo/sources/cd-main.md', 'received-lpo/sources/review-capped-original-completion-and-terminal-variance.md',
 'received-lpo-review/complete-independent-review.md', 'received-lpo-review/contact-and-execution.md',
 'received-lpo-review/final-readback-record.md', 'received-lpo-review/formula-and-request-coverage.json',
 'received-lpo-review/independent-predecessor-check.json', 'received-lpo-review/opening-contact.json',
 'received-lpo-review/pre-freeze-validation.json', 'received-lpo-review/received-objects.json',
 'received-lpo-review/source-scope-and-contributions.md', 'received-lpo-review/review-freeze.json',
 'received-lpo-acceptance/selected-author-acceptance.md',
 'received-lpo-acceptance/actual-readback-and-integrity.json', 'received-lpo-acceptance/acceptance-freeze.json',
 'received-hv/acquisition-record.json', 'received-hv/history-variance-loss-review.md',
 'received-hv/history-variance-loss.md', 'received-hv/read-only-intake.md',
 'received-hv/source-reading-receipt.json', 'received-hv/intake-freeze.json',
 'prior-own/ssg-preparation.md', 'prior-own/ssg-contact-history.md',
 'prior-own/ppd-preparation.md', 'prior-own/ppd-review-source-scope.md', 'prior-own/mgc-review-source-scope.md',
 'received-mgc-acceptance/author-acceptance.md', 'received-mgc-acceptance/preparation-reception.md',
 'received-mgc-acceptance/review-reception.md', 'received-mgc-acceptance/review-verification.json',
 'received-mgc-acceptance/reception-freeze.json'
}
structured_full = {'received-lpo-review/source-object-coverage.json':
    'All non-record top/tail fields and all 30 complete records, including every nested old scope field, displayed by jq del(records) and records[0:10], [10:20], [20:30]. Not a raw 1412-LF continuous display.'}
prior_full_names = {
 'received-rpf/sources/ccs-review.md', 'received-rpf/sources/cfk-review.md',
 'received-rpf/sources/cms-main.md', 'received-rpf/sources/cms-review.md',
 'received-rpf/sources/gm-main.md', 'received-rpf/sources/gm-review.md',
 'received-rpf/sources/irm-main.md', 'received-rpf/sources/irm-review.md',
 'received-rpf/sources/lh-main.md', 'received-rpf/sources/lh-review.md',
 'received-rpf/sources/mpc-main.md', 'received-rpf/sources/mpc-review.md', 'received-rpf/sources/mpc-roles.md',
 'received-rpf/sources/ppd-main.md', 'received-rpf/sources/ppd-roles.md',
 'received-rpf/sources/sp-main.md', 'received-rpf/sources/sp-review.md',
 'received-rpf/sources/ssg-main.md', 'received-rpf/sources/ssg-review.md', 'received-rpf/sources/ssg-roles.md',
 'received-lpo/sources/ih-main.md', 'received-lpo/sources/nfk-main.md',
 'received-lpo/sources/nfk-review.md', 'received-lpo/sources/oc-main.md',
 'prior-source-reuse/npf-main.md', 'prior-source-reuse/npf-review.md'
}
own_preparation_rows = read_json(ROOT / 'prior-own/ppd-preparation-source-scope.json')['canonical_reading_records']
own_preparation_by_hash = {x['sha256']: x for x in own_preparation_rows}
own_ssg_by_hash = {x['sha256']: x for x in read_json(ROOT / 'prior-own/ssg-source-identities.json')['source_objects']}
grouped = defaultdict(list)
for row in copies:
    grouped[row['sha256']].append(row)
canonical = []
for digest, group in grouped.items():
    names = [x['retained_path'] for x in group]
    full = [x for x in names if x in current_full]
    struct = [x for x in names if x in structured_full]
    old = [x for x in names if x in prior_full_names]
    if full:
        category = 'current_complete_raw_body'
        read_scope = {'displayed_copy': full[0], 'LF_ranges': [[1, group[0]['LF']]],
                      'extra_complete_displayed_aliases': full[1:]}
    elif struct:
        category = 'current_complete_structured_fields'
        read_scope = {'displayed_copy': struct[0], 'actual_scope': structured_full[struct[0]]}
    elif old:
        category = 'earlier_same_reader_complete_reused'
        read_scope = {'no_new_full_display': True, 'same_reader_scope_evidence':
          ['prior-own/ssg-preparation.md', 'prior-own/ppd-preparation.md',
           'prior-own/ppd-review-source-scope.md', 'prior-own/mgc-review-source-scope.md'],
          'exact_prior_PPD_preparation_record': own_preparation_by_hash.get(digest),
          'exact_prior_SSG_source_record': own_ssg_by_hash.get(digest)}
    else:
        category = 'identity_or_metadata_only_no_current_complete_body_claim'
        read_scope = {'source_body_not_adopted_from_hash': True,
                      'old_full_or_structured_history_not_expanded': True,
                      'received_helpers_never_executed_or_imported': True}
    first = group[0]
    prior_matches = sorted(set(p for x in group for p in x.get('earlier_own_exact_byte_matches', [])))
    for p in prior_matches:
        check(p, first)
    canonical.append({'canonical_path': names[0], 'same_byte_aliases': names[1:],
        **{k:first[k] for k in FIELDS}, 'category': category, 'actual_reading': read_scope,
        'original_paths': sorted(set(x['original_path'] for x in group)),
        'same_reader_exact_prior_byte_matches': prior_matches,
        'alias_reading_is_not_another_display': True, 'new_source_review_votes': 0})

assert not DIFFS, DIFFS
now = datetime.now(timezone.utc).isoformat()
write_json('supplemental-intake.json', {'reader': '/root/source_response_route', 'recorded_utc': now,
    'initial_intake_preserved': identity(ROOT / 'initial-intake.json'), 'new_copies': supplemental,
    'new_copies_count': len(supplemental), 'MGC_acceptance_new_contact_this_preparation': True,
    'MGC_root_actions_are_reported_author_actions_not_my_actions': True,
    'received_helpers_executed_or_imported': False, 'mathematical_programs': 0,
    'FNC_body_formulas_roles_request_contact': False, 'original_problem': 'OPEN'})
write_json('source-original-identity-check.json', {'reader': '/root/source_response_route', 'checked_utc': now,
    'initial_copy_relationships_rechecked': len(initial['copies']),
    'source_original_relationships': source_checks, 'source_relationship_count': len(source_checks),
    'RPF_named_old_manifest_checks': ancestor_checks, 'old_bound_total': 197,
    'own_immutable_manifest_checks': own_checks,
    'own_bound_total': sum(x['bound_checked'] for x in own_checks),
    'MGC_new_acceptance_packet_check': mgc_check, 'literal_publication_identity_checks': text_identity_checks,
    'HV_intake_selected_bound_checked_in_initial_intake': 5, 'HV_intake_total_bound': 7,
    'RG_two_bodies_unread_unhashed_uncopied': True, 'HV_historical_719_body_acquired_or_diffed': False,
    'differences': DIFFS, 'proof_claim_from_hash': False, 'received_helper_execution': False,
    'mathematical_programs': 0, 'own_uv_invocations_through_this_step': 2,
    'initial_intake_unmodified': True, 'remote_GETs': 0, 'remote_writes': 0})
write_json('source-scope.json', {'kind': 'FNC pre-candidate independent old-source scope',
    'reader': '/root/source_response_route', 'recorded_utc': now,
    'retained_copies': len(copies), 'distinct_byte_objects': len(canonical),
    'category_counts': dict(Counter(x['category'] for x in canonical)),
    'canonical_records': canonical,
    'RPF_status': 'Author old source personally read; complete independent review not received; pending, zero new RPF votes.',
    'LPO_status': 'First personal complete manuscript and full review uptake in this preparation; historical one main_frontier_audit vote and later selected author acceptance retained.',
    'HV_status': 'Current733 full main and430 full review read at fixed fcdc5c8 byte identities. Review binds earlier719 math freeze; no independent old719 acquisition/diff.',
    'RG_contact': 'Only root read-only-intake76 summary indirectly encountered; two RG bodies never opened, hashed or copied, and no RG theorem adopted.',
    'CGP_CD_history': 'Current published bodies fully read; only publication lines removed in memory to match review-bound v2 identities. V1/old metadata not newly fetched/read; v1 REVISE history retained.',
    'personal_earlier_roles': 'MSB author; SSG/CMS/FFB/TPG-continuing/MCE/PPD/MGC complete nonauthor reviewer; QAC/MPC/FCC source reader. No earlier role transferred to FNC authorship.',
    'MGC_status_contact': 'At start root complete intake/acceptance not yet delivered. Later actual four-bound reception plus manifest and acceptance11 fully read; no old freeze backfill.',
    'new_FNC_formula_body_roles_request_contact': False, 'topic_known_before_preparation': True,
    'new_FNC_proof_contribution': False, 'FNC_verdict': None,
    'primary_scope': 'No new primary GET or paper read. Earlier own exact DSS/Newman/DCP ranges remain; author/reviewer primary reads are not inherited. No primary raw/PDF/image copied.',
    'prior_reading_rule': 'Whitelist is declared from own actual prior records, never inferred merely from identical hashes; aliases reuse one exact object without adding displays.',
    'old_SWQ_SCPP_RP_history': 'SWQ327/review153 and SCPP241/review220 became personally complete during PPD review after old PPD prep; RP two direct bodies remain unread. No RG or RP theorem used.',
    'received_helpers_executed_or_imported': False, 'mathematical_programs': 0,
    'new_candidate_or_ancestor_votes': 0, 'original_problem': 'OPEN'})
print(json.dumps({'checked_utc': now, 'supplemental_copies': len(supplemental),
    'all_retained_copies': len(copies), 'canonical_objects': len(canonical),
    'categories': dict(Counter(x['category'] for x in canonical)),
    'source_original_relationships': len(source_checks), 'RPF_old_bound_checked': 197,
    'own_old_bound_checked': sum(x['bound_checked'] for x in own_checks),
    'MGC_acceptance_bound_checked': 4, 'literal_publication_checks': len(text_identity_checks),
    'differences': len(DIFFS)}, ensure_ascii=False))
