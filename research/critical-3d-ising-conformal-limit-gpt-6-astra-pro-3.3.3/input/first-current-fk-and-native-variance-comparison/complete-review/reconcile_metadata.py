"""Own reviewer metadata; no mathematical computation and no received helper execution."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-hv-weighted-variance-response')
PPD_ACCEPT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/ppd-review-author-acceptance')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
assert not (BASE / 'source-object-coverage.json').exists()


def read(path):
    path = Path(path)
    assert path.name not in {'retained-gram-response.md', 'retained-gram-response-review.md', 'AGENTS2.md'}
    assert path.is_file() and not path.is_symlink()
    return path.read_bytes()


def ident(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': sha256(data).hexdigest(),
            'git_blob': sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def check(path, expected):
    actual = ident(read(path))
    assert all(actual[key] == expected[key] for key in FIELDS), str(path)
    return actual


receipt = json.loads(read(BASE / 'received-objects.json'))
source_manifest = json.loads(read(BASE / 'received/comparison-source-manifest.json'))
author_execution = json.loads(read(BASE / 'received/execution-and-integrity.json'))
source_rows = []
for row in source_manifest['records']:
    original = row.get('original_readonly_path', row.get('original_delivered_readonly_path'))
    assert original is not None
    actual = check(original, row['identity'])
    check(AUTHOR / row['copied_path'], row['identity'])
    check(BASE / 'received' / row['copied_path'], row['identity'])
    source_rows.append({'original_path': original, 'author_relative_path': row['copied_path'],
                        'reviewer_copy': 'received/' + row['copied_path'], 'identity': actual,
                        'fixed_locators': row.get('inherited_fixed_source_locators', []),
                        'fixed_ref': row.get('repository_ref'), 'repository_path': row.get('repository_path')})
assert len(source_rows) == 23

old_groups = []
for group in author_execution['old_freeze_checks']:
    manifest_path = Path(group['freeze'])
    check(manifest_path, group['identity'])
    manifest = json.loads(read(manifest_path))
    keys = [key for key in ('bound_objects', 'bound_files', 'files') if key in manifest]
    assert len(keys) == 1
    members = manifest[keys[0]]
    assert isinstance(members, list) and len(members) == group['bound_count']
    checked = []
    for row in members:
        path = Path(row['path'])
        if not path.is_absolute():
            path = manifest_path.parent / path
        checked.append({'path': str(path), **check(path, row)})
    old_groups.append({'path': str(manifest_path), 'identity': group['identity'],
                       'bound_key': keys[0], 'bound_checked': len(checked), 'members': checked,
                       'differences': []})
assert sum(group['bound_checked'] for group in old_groups) == 45

new_copies = []
for name in ('selected-author-acceptance.md', 'acceptance-freeze.json', 'actual-readback-and-integrity.json'):
    original = PPD_ACCEPT / name
    destination = BASE / 'posthandoff-ppd-acceptance' / name
    assert not destination.exists()
    destination.parent.mkdir(parents=True, exist_ok=True)
    data = read(original)
    destination.write_bytes(data)
    assert read(destination) == data
    new_copies.append({'original_path': str(original),
                       'retained_path': str(destination.relative_to(BASE)), **ident(data)})

prior_matches = {row['current_source']: row for row in receipt['source_match_scope']}
targeted = {
    'received/sources/cfk-main.md': [[1,178],[179,308]],
    'received/sources/sp-main.md': [[1,126]],
    'received/sources/irm-main.md': [[75,198]],
    'received/sources/lh-main.md': [[1,124]],
    'received/sources/ppd-main.md': [[160,256]],
    'received/sources/rpf-main.md': [[1,108],[109,134],[155,258]],
    'received/sources/history-variance-loss.md': [[440,485],[485,650]],
}
full_core = {
    'author-readback.md': [[1,11]],
    'comparison-source-manifest.json': [[1,466]],
    'complete-independent-review-request.md': [[1,23]],
    'execution-and-integrity.json': [[1,463],[464,926]],
    'first-current-fk-completion-and-native-variance-comparison.md': [[1,168],[169,336]],
    'hv-preparation-freeze.json': [[1,51]],
    'hv-source-preparation.md': [[1,15]],
    'source-contact.json': [[1,61]],
    'source-reading-and-contributions.md': [[1,64]],
    'fnc-freeze.json': [[1,356]],
}
uses = {
    'ccs-main.md': 'Original two-current component allocation and conditional 2J current; no replacement by ordinary FK.',
    'ccs-review.md': 'Previously personally read full source review; no new ancestor vote.',
    'cfk-main.md': 'F4 single-current augmentation; F5-F11 natural colored base and source bias; F15-F23 current/complete-root construction.',
    'cfk-review.md': 'Exact 211-LF old full review and scope, reused without adding a vote.',
    'gm-main.md': 'Original fixed-mark Gaussian source and external-square identities behind PPD19; no new GM theorem.',
    'gm-review.md': 'Complete earlier personally read 114-LF scope of fixed-source GM6.',
    'history-variance-loss.md': 'Ordinary FK biased completion is a different history; fixed-source critical cluster localization; historical719 not acquired.',
    'history-variance-loss-review.md': 'Whole430 personally read in prep, scoped historical719 review; zero transfer of votes or primary reading.',
    'irm-main.md': 'Exact IRM12-17 bounded corridor projected whole-chi/min-hit masks, original answered loss and real-radius conditional family.',
    'irm-review.md': 'Previously personally complete review; original scope and roles not transferred.',
    'lh-main.md': 'LH3-10 deterministic prefix correlations and normalized clipped hit rate, true second residual and original future retained.',
    'lh-review.md': 'Previously personally complete review; no re-audit vote.',
    'own-problem.md': 'Unchanged original fixed-power full-mesh unique non-Gaussian conformal-limit problem remains OPEN.',
    'ppd-main.md': 'PPD19 true unselected Gaussian pool budgets and PPD23 unit-noise J definition; no critical finite-square substitution.',
    'ppd-review.md': 'My own prior complete197LF PPD review, now wholly reread; exact N1 and source/history boundaries retained.',
    'ppd-roles.md': 'Selected sole PPD author; original PPD formation and ancestor status not rewritten.',
    'root-agents.md': 'Actual root constraints fully read in prep; no AGENTS2/Forum and root sole publisher.',
    'rpf-freeze.json': 'Pending author source identity, not an independent verdict.',
    'rpf-main.md': 'RPF2-9 restricted parity selection/padding; RPF13-19 complete-K exterior identity and sufficient root route directly rechecked for FNC use.',
    'rpf-roles.md': 'Selected sole RPF author; RPF formation predates HV; review pending at FNC formation and current reviewer receipt.',
    'rpf-source-manifest.json': 'Exact32 old source identities and historical locator scope; no new full ancestor adoption from metadata.',
    'sp-main.md': 'SP2-5 actual synchronous parity trace, complete K and deletion geometry; SP8 original unselected deficit.',
    'sp-review.md': 'Old complete P21 review personally read; current source reuse is not a new SP vote.',
}
author_rows = []
for row in receipt['copies']:
    if row['kind'] != 'candidate':
        continue
    path = row['retained_path']
    relative = path.removeprefix('received/')
    entry = {'retained_path': path, 'original_path': row['original_path'],
             **{key: row[key] for key in FIELDS}, 'new_ancestor_votes': 0,
             'received_helper_execution_or_import': False}
    if relative in full_core:
        entry.update(category='current_complete_raw_body', actual_display_ranges=full_core[relative],
                     scope='Entire object, all formulas or nonrepeated and repeated metadata fields, actually read.')
        if relative == 'execution-and-integrity.json':
            entry['display_recovery'] = 'First combined outer result clipped part of464-926; standalone whole464-926 then returned and read.'
    else:
        assert relative.startswith('sources/')
        name = Path(relative).name
        entry['mathematical_or_role_use'] = uses[name]
        if name == 'ppd-review.md':
            entry.update(category='current_complete_raw_body', actual_display_ranges=[[1,197]],
                         prior_role='This same reader authored the frozen complete PPD review, one historical vote only.')
        else:
            old = prior_matches[path]
            assert old['prior_canonical_path'] is not None
            entry.update(category='prior_same_reader_complete_with_current_targeted_reread' if path in targeted else 'prior_same_reader_complete_reused',
                         actual_display_ranges=targeted.get(path, []),
                         prior_scope_anchor='prior-preparation/source-scope.json#canonical_records:' + old['prior_canonical_path'],
                         prior_category=old['prior_reading_category'],
                         prior_actual_reading=old['prior_actual_reading'],
                         same_bytes_do_not_infer_reading=True)
    author_rows.append(entry)
assert len(author_rows) == 33

evidence = []
for row in receipt['copies']:
    if row['kind'] == 'candidate':
        continue
    entry = {'retained_path': row['retained_path'], 'original_path': row['original_path'],
             **{key: row[key] for key in FIELDS}, 'new_votes': 0}
    if row['kind'] == 'root intake after preparation freeze':
        entry.update(category='current_complete_raw_body', actual_display_ranges=[[1,row['LF']]],
                     role_scope='Root coordination/intake report personally read now; its execution and reading remain root actions, not reviewer actions.')
    else:
        entry.update(category='own_frozen_preparation_evidence_reused_identity_and_selected_fields',
                     current_full_raw_display_claim=False,
                     scope='My own actual pre-candidate preparation is immutable; exact copied evidence and declared fields reused, not freshly reread in full here.')
    evidence.append(entry)
for row in new_copies:
    name = Path(row['retained_path']).name
    entry = dict(row)
    entry['contact'] = 'First direct PPD acceptance uptake during FNC review after FNC prep freeze; not backfilled into prep.'
    entry['new_votes'] = 0
    if name == 'actual-readback-and-integrity.json':
        entry.update(category='current_all_nonbinding_semantic_fields_and_headers',
                     actual_scope='All non-verified_freezes fields, including four semantic_reading objects, plus both verified-freeze headers excluding checked_objects. Recovered after an initial wrong deletion-key selector emitted/clipped repeated arrays. No full1335LF claim; author122child checks not rerun here.')
    else:
        entry.update(category='current_complete_raw_body', actual_display_ranges=[[1,row['LF']]],
                     displayed_original_before_retaining_copy=True)
    evidence.append(entry)
assert len(evidence) == 15

recorded = datetime.now(timezone.utc).isoformat()
audit = {
    'reviewer': '/root/source_response_route', 'recorded_utc': recorded,
    'source_original_relationships': source_rows, 'source_original_relationship_count': 23,
    'old_manifest_checks': old_groups, 'old_manifest_bound_total': 45,
    'new_copies': new_copies, 'all_retained_copies': receipt['retained_copies'] + len(new_copies),
    'author32_and_prior_prep161_already_independently_checked': True,
    'PPD_acceptance122child_checks_claimed_as_current_reviewer_checks': False,
    'RPF_final_independent_review_received': False,
    'received_helper_execution': False, 'mathematical_programs': 0,
    'own_uv_invocations_through_this_step': 2, 'new_GETs': 0, 'remote_writes': 0,
    'differences': [], 'old_source_and_candidate_bytes_modified': False,
    'original_problem': 'OPEN',
}
coverage = {
    'reviewer': '/root/source_response_route', 'candidate': 'FNC-v1', 'recorded_utc': recorded,
    'whole_author_bound_count': 32, 'whole_author_objects_with_manifest': 33,
    'author_records': author_rows, 'evidence_records': evidence,
    'whole_author_object_coverage_complete': True, 'evidence_object_count': 15,
    'RPF_pending_no_new_vote': True, 'FNC_final_verdict': None,
    'RG_indirect_summary_formula_contact_only_no_direct_original_uptake': True,
    'new_primary_reading': False, 'no_inherited_external_primary_reader_roles': True,
    'own_current_review_display_clipping_events_so_far': 2,
    'clipped_missing_semantic_fields_used_without_recovery': False,
    'full1335LF_PPD_acceptance_integrity_display_claim': False,
    'original_problem': 'OPEN',
}
for name, data in [('independent-source-identity-check.json', audit), ('source-object-coverage.json', coverage)]:
    destination = BASE / name
    assert not destination.exists()
    destination.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'recorded_utc': recorded, 'source23_rechecked': len(source_rows),
                  'old45_bound_rechecked': sum(g['bound_checked'] for g in old_groups),
                  'posthandoff_PPD_acceptance_copies': len(new_copies),
                  'retained_copies': 48, 'author_object_records': len(author_rows),
                  'evidence_object_records': len(evidence), 'differences': []}, indent=2))
