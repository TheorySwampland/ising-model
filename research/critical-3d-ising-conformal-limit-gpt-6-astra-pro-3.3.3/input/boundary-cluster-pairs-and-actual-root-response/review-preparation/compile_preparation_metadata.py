"""Self-authored descriptive source coverage and binding metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/bcr-review-preparation')
AUDIT = OUT.parent


def load(p):
    return json.loads(p.read_text(encoding='utf-8'))


def ident(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}


def write(p, d):
    with p.open('x', encoding='utf-8', newline='\n') as h:
        h.write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')


intake = load(OUT / 'source-intake.json')
acceptance = load(OUT / 'post-intake-rpf-author-acceptance.json')
contracts = {
    'LH': 'True answered loss, parity-answer ratio, full ordinary future and minimal auxiliary-source hit rate; not a replacement of the live second residual source.',
    'IRM': 'Exact whole-chi/min-hit masks, original cap/guard and late/retained conditions; fixed corridor B=K0 and positive mass remain explicit.',
    'OC': 'Original ordinary-completion cylinder and both true residual source sets; vacuum only after actual completion.',
    'CD': 'Capped original completion and terminal-variance budget, same original measure and true completed record.',
    'IH': 'Nominal predictable prefix, actual integer likelihood factorization and cancellation under the prescribed history.',
    'CFK': 'Original current-q-FK-two-spin kernel, first-current augmentation, exact source bias, fixed-source and complete-component critical passage.',
    'NFK': 'Natural physical density and the original prefix information field; signed source insertion is not a positive posterior.',
    'SSG': 'Visible actual selected physical spins, monochromatic sufficient statistic, original unit Gaussian noises and prescribed profile; lower/upper source moments kept distinct.',
    'MPC': 'Mixed actual pool response, all four ordered marks, exact original density and full connectivity passage; certificate decay does not bound the response from above.',
    'SG': 'Existing all-integer/all-real susceptibility adoption and original Gaussian source bounds; strict-refinement body and full DCP Theorem1.2 proof remain outside personal reading.',
    'GM': 'Actual homogeneous Gaussian F_R(v)<=lambda_R and original root first/second moments at all real R; no arbitrary profile/IIC substitution.',
    'FCC': 'Original augmentation/current certificates and four-original-component pool response; paid certificate decay is not a native optimal-response conclusion.',
    'CGP': 'Original Gaussian/prefix response contracts and field of conditioning; preserved as same-person complete background.',
    'AGENTS': 'Exact root instructions; all Python via uv, no AGENTS2 or Forum bodies. Instruction identity, not a proof.',
    'original': 'Actual critical free Z3, target fixed pure power, full-real-mesh unique non-Gaussian conformal field and all original quantifiers remain OPEN.',
    'NPF': 'Original terminal full-pool/loss budget and conditional prediction scope; no fresh-pool substitution.',
    'CMS': 'Current-only nonnegative j suffices for full-N coefficient-square bound; ordinary residual-vacuum bubble/loss certificates require record measurability.',
    'CCS': 'Source allocation, ordered-pair normalization and original colored base; not an arbitrary remixture.',
    'PPD': 'Genuine padding, actual WE first/second moments and original unit-noise J; review first received after own LPO freeze, no history rewrite.',
    'LPO': 'True one-answer integer law and optimal same-pool prediction; the disappearing-mass original atom is not a fixed-positive-mass IRM counterexample.',
    'SP': 'Actual synchronous two-current ordinary history, complete raw root, all zero queries, genuine padding and SP8 exact deletion budget.',
    'RPF': 'Exact r-fusion, restricted parity-measurable j, original Gaussian/mass, full-K internal integers and zero boundary, signed covariance and sufficient-only root route.',
}
old = []
for row in intake['same_person_old_source_reuse']:
    prefix = row['id'].split('-')[0]
    old.append({'id': row['id'], 'object_kind': row['object_kind'],
                'path': row['existing_frozen_path'], 'identity': row['identity'],
                'same_person_prior_complete': row['prior_personal_complete_body'],
                'current_complete_read': False, 'current_selected_body_ranges': [],
                'scope': contracts[prefix], 'prior_evidence': row['prior_evidence'],
                'exact_prior_record_preserved_at': 'source-intake.json#same_person_old_source_reuse/' + row['id'],
                'locator': row.get('exact_prior_record', {}).get('locator'),
                'this_phase_new_vote': False, 'other_agents_reading_inherited': False})

new = [{
    'id': 'FNC-main', 'path': 'received-fnc/first-current-fk-completion-and-native-variance-comparison.md',
    'identity': ident(OUT / 'received-fnc/first-current-fk-completion-and-native-variance-comparison.md'),
    'current_first_personal_complete': True, 'actual_complete_ranges': [[1,112],[113,224],[225,336]],
    'scope': 'All FNC1-19 and unnumbered proofs, role/scope, finite square, exact information fields, original priors, full-K and all-real limits. Old author candidate source uptake; no FNC or BCR independent verdict.',
    'proof_contracts': ['FNC1-5 actual experiment and coarse/full conditional laws',
                        'FNC6-10 signed weighted comparison and original moment budgets',
                        'FNC11 local graph-law distinction, including source bias',
                        'FNC12-19 full finite square and restricted original Gaussian calibration',
                        'Section7 complete-root/FK localization, fixed deletion, full source priors then all-real scaling'],
    'prior_independent_review_formally_received': False, 'new_review_vote': False,
}]
for row in intake['HV_current_full_records']:
    new.append({'id': row['id'], 'path': row['retained_copy'], 'identity': row['identity'],
                'fixed_source': row['fixed_source'], 'current_first_personal_complete': True,
                'actual_complete_ranges': row['actual_complete_LF_ranges'],
                'scope': 'Entire current HV main1-32 or complete review; all finite derivations, three distinct experiments, exact bias, critical and mesh limits, source/role/failure boundaries.',
                'old_review_exact_object': '719 LF mathematical freeze99b0029106be4eb5947901f1f1bb2f0f85c8b51f; current733 main not personally diffed against that old body.',
                'new_GET_by_current_reader': False, 'root_GET_is_not_current_reader_GET': True,
                'peer_ancestor_and_primary_reading_inherited': False, 'new_review_vote': False})

roles = []
for name, count in [('source-reading-and-contributions.md',64),('complete-independent-review-request.md',23),
                     ('author-readback.md',11),('hv-source-preparation.md',15)]:
    p = OUT / 'received-fnc' / name
    assert ident(p)['LF'] == count
    roles.append({'path': str(p.relative_to(OUT)), 'identity': ident(p), 'actual_complete_ranges': [[1,count]],
                  'scope': 'Entire FNC old-source formation, role, request or self-readback record; no transferred vote.',
                  'current_first_personal_complete': True, 'new_review_vote': False})
roles.append({'path': 'received-rpf-author-acceptance/selected-author-acceptance.md',
              'identity': ident(OUT / 'received-rpf-author-acceptance/selected-author-acceptance.md'),
              'actual_complete_ranges': [[1,15]], 'scope': 'Entire post-intake RPF author acceptance, not a new vote; BCR status indirectly mentioned, no candidate formulas.',
              'current_first_personal_complete': True, 'new_review_vote': False})
metadata = []
for name, scope in [
    ('fnc-freeze.json','All headers and32 bound rows structurally read; historical zero verdict preserved.'),
    ('comparison-source-manifest.json','All headers and23 records, every field, structurally read.'),
    ('execution-and-integrity.json','Every header/list/record read;23 source checks and all4 old freeze records; first37 nested checks read in first schema display, remaining records subsequently. Author execution, not current reader execution.'),
    ('source-contact.json','Complete61 LF raw text read; selected author HV/RPF/PPD contact history only.'),
    ('hv-preparation-freeze.json','Complete51 LF raw text read, including4 bound; selected historical checkpoint only.'),
]:
    p = OUT / 'received-fnc' / name
    metadata.append({'path': str(p.relative_to(OUT)), 'identity': ident(p), 'actual_read_scope': scope})
metadata.append({'path': 'received-rpf-author-acceptance/acceptance-freeze.json',
                 'identity': ident(OUT / 'received-rpf-author-acceptance/acceptance-freeze.json'),
                 'actual_read_scope': 'Complete159 LF raw text and13 bound rows read. Two specified acceptance identities checked, not a repeat of all13 or deeper ancestors.'})

write(OUT / 'source-reading-coverage.json', {
    'kind': 'BCR independent old-source reading coverage, not candidate review',
    'preparer': '/root/main_frontier_audit', 'compiled_utc': datetime.now(timezone.utc).isoformat(),
    'BCR_candidate_body_formulas_roles_request_read': False, 'BCR_verdict': None,
    'topic_known': True, 'blind_review_claim': False,
    'new_complete_mathematical_sources': new, 'new_complete_math_body_count': 3,
    'new_complete_math_LF': 1499, 'new_complete_role_request_readback_sources': roles,
    'new_complete_role_request_readback_LF': 128,
    'new_author_metadata_sources': metadata, 'prior_same_person_source_reuse': old,
    'prior_same_person_source_count': 45, 'prior_same_person_mathematical_count': 38,
    'prior_same_person_mathematical_LF': 8533,
    'old_source_reread_body_LF_this_phase': 0,
    'FNC_review_formally_received': False,
    'RPF_author_acceptance_post_initial_intake': 'post-intake-rpf-author-acceptance.json',
    'primary_and_deeper_ancestor_scope': 'No new primary or direct peer HC/SP/PV/M body read. HV/FNC direct proof contracts and personally complete CFK/SSG/SP/etc are the adopted sources. Existing critical zero-magnetization premise retained; no fresh full ADCS/HJK/ADCTW/FKG/Edwards-Sokal proof-reading claim. Old DCP scope unchanged.',
    'RG_contact': intake['RG_contact'],
    'BCR_indirect_contact': acceptance['BCR_indirect_contact'],
    'forbidden_body_or_mathematical_contact': False,
    'current_new_GET': 0, 'mathematical_programs': 0, 'received_helpers_executed_or_imported': 0,
    'new_review_votes': 0, 'current_command_failures': 0, 'current_display_clipping': 1,
    'current_mathematical_body_display_clipping': 0,
    'display_clipping_recovery': {'scope': 'metadata display only; external-source-bindings rows30-32', 'reported_omitted_tokens': 186, 'mathematical_body_clipping': False, 'recovery': 'Rows29-33 independently redisplayed completely in the following tool call; rows30-32 read in full.', 'recovered': True, 'recovery_recorded_utc': '2026-10-12T05:25:11.495854+00:00'},
    'inherited_locator_provenance_wording': 'Any this-phase wording inside a verbatim old locator or exact_prior_record is the historical RPF preparation/source phase. Current BCR preparation has zero repository GET and zero newly reread old mathematical-body LF; the enclosing prior_evidence/current_scope fields govern present use.',
    'metadata_counts_are_not_math_proof': True, 'original_problem': 'OPEN',
})

bindings = {}
for row in old:
    bindings[row['path']] = {'path': row['path'], **row['identity'],
                              'binding_kind': 'existing_immutable_personal_source', 'source_id': row['id']}
for row in intake['existing_metadata_evidence_bindings']:
    bindings.setdefault(row['path'], {'path': row['path'], **row['identity'],
                                      'binding_kind': 'existing_immutable_personal_or_author_evidence'})
for p, scope in [
    (Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/peer3310-batch14-intake/acquisition-record.json'), 'HV identity extraction only; no RG source-body adoption'),
    (Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/peer3310-batch14-intake/intake-freeze.json'), 'HV selected binding identity only; all7 root bound not rechecked'),
    (AUDIT / 'rpf-review-preparation/own-prior-evidence/lpo-review-preparation/prior-primary-scope-clarification.json', 'Same-person old DCP reading limit, not new paper reading'),
]:
    bindings[str(p)] = {'path': str(p), **ident(p), 'binding_kind': 'existing_identity_or_scope_evidence', 'scope': scope}
write(OUT / 'external-source-bindings.json', {
    'kind': 'Exact old-source references without duplicate body copies',
    'preparer': '/root/main_frontier_audit', 'count': len(bindings),
    'entries': [bindings[k] for k in sorted(bindings)],
    'all_paths_readonly_and_previously_authorized': True,
    'no_RG_body_paths': True, 'no_BCR_or_root_unassigned_candidate_paths': True,
    'external_binding_is_not_new_full_reading': True,
})
print(json.dumps({'result':'compiled','coverage_identity':ident(OUT/'source-reading-coverage.json'),
                  'external_binding_count':len(bindings),'external_bindings_identity':ident(OUT/'external-source-bindings.json')},ensure_ascii=False))
