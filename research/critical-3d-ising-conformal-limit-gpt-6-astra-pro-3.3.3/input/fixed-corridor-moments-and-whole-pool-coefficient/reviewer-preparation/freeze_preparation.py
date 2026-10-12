"""Fresh own one-time immutable CMU old-source preparation freeze."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent
DEST = HERE / 'preparation-freeze.json'
if DEST.exists():
    raise FileExistsError(DEST)


def ident(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}


scope = json.loads((HERE / 'source-scope.json').read_text())
verification = json.loads((HERE / 'final-verification.json').read_text())
if verification['differences']:
    raise RuntimeError('Unresolved verification differences')
if not (HERE / 'final-readback.md').exists():
    raise FileNotFoundError('Actual final-readback.md must exist before freeze')
residents = sorted(p for p in HERE.rglob('*') if p.is_file() and p != DEST)
bound = [{'path': str(p), 'location': 'resident', 'identity': ident(p)} for p in residents]
for source in scope['external_bindings']:
    if ident(source['path']) != source['identity']:
        raise RuntimeError('Changed external source: ' + source['path'])
    bound.append({'path': source['path'], 'location': 'external', 'identity': source['identity']})
if len({row['path'] for row in bound}) != len(bound):
    raise RuntimeError('Duplicate binding path')
body = {
    'actor': '/root/source_response_route', 'kind': 'Independent CMU old-source preparation; no candidate handoff yet',
    'frozen_utc': datetime.now(timezone.utc).isoformat(),
    'CMU_new_proof_author': '/root/main_frontier_audit',
    'CMU_body_formula_roles_request_or_formation_contact': False,
    'topic_blindness_claim': False, 'new_CMU_proof_contributions': 0,
    'new_CMU_complete_nonauthor_votes': 0, 'CMU_verdict': None,
    'old_source_objects': 30, 'mathematical_objects': 28,
    'prior_personal_complete_reused_objects': 26, 'new_complete_mathematical_objects': 4,
    'new_complete_mathematical_LF': 891, 'current_targeted_prior_math_LF': 240,
    'prior_authority_current_full_LF': 48,
    'handed_old_authorities_direct_scope_only': 5, 'own_reading_scopes_selected': 4,
    'entire_exact_personal_record_projections': 26,
    'initial_intake_checks': 69, 'preparation_checks': 127,
    'final_direct_checks': verification['check_count'], 'differences': [],
    'execution': {'mathematical_programs': 0, 'received_helper_execution_import_source_or_adaptation': 0,
                  'new_remote_or_primary_GET': 0, 'remote_writes': 0, 'old_object_writes': 0,
                  'own_metadata_command_failures': 0, 'orchestration_parse_failures': 1, 'display_clipping_episodes': 2,
                  'adopted_semantic_fields_unrecovered': 0},
    'historical_pending_and_late_review_times_not_backfilled': True,
    'FEP_scope_used_for_prior_reading_only_not_unreviewed_new_proof': True,
    'main_preparation': {'path': str(HERE / 'preparation.md'), 'identity': ident(HERE / 'preparation.md')},
    'execution_record': {'path': str(HERE / 'execution-and-contact.md'), 'identity': ident(HERE / 'execution-and-contact.md')},
    'final_readback': {'path': str(HERE / 'final-readback.md'), 'identity': ident(HERE / 'final-readback.md')},
    'resident_bound_count': len(residents), 'external_bound_count': len(scope['external_bindings']),
    'bound_count': len(bound), 'resident_files_including_freeze': len(residents) + 1,
    'paths_are_absolute': True, 'bound_files': bound,
    'freeze_excludes_itself': True, 'original_problem': 'OPEN',
}
DEST.write_text(json.dumps(body, ensure_ascii=False, indent=2) + '\n')
differences = [row['path'] for row in bound if ident(row['path']) != row['identity']]
observed_set = {str(p) for p in HERE.rglob('*') if p.is_file()}
expected_set = {str(p) for p in residents} | {str(DEST)}
print(json.dumps({'frozen_utc': body['frozen_utc'], 'freeze': ident(DEST),
                  'bound': len(bound), 'resident_files_including_freeze': len(observed_set),
                  'binding_differences': differences, 'file_set_equal': observed_set == expected_set},
                 ensure_ascii=False))
if differences or observed_set != expected_set:
    raise SystemExit('Postfreeze identity difference')
