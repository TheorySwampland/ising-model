"""Own metadata-only reception of formally delivered late FNC root records."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/boundary-mass-review-preparation')
ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/fnc-root-intake')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def raw(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def ident(data):
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=sha256(data).hexdigest(),
                git_blob=sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


scope_path = BASE / 'source-scope.json'
before_data = raw(scope_path)
assert sha256(before_data).hexdigest() == '110a6c4fceb0fff1417e299bd3164e49de88a8b75dead8a71bf978b498c8f59e'
scope = json.loads(before_data)
assert len(scope['records']) == 60 and scope['retained_copies'] == 18
assert not (BASE / 'late-fnc-root-reception').exists()
assert not (BASE / 'late-fnc-root-intake.json').exists()
assert not (BASE / 'preparation-freeze.json').exists()
now = datetime.now(timezone.utc).isoformat()
received = []
for name, lf in [('review-reception.md', 33), ('root-review-verification.json', 165)]:
    source = ROOT / name
    data = raw(source)
    identity = ident(data)
    assert identity['LF'] == lf
    received.append(dict(original_path=str(source),
                         retained_path='late-fnc-root-reception/' + name,
                         **identity))

# Check only the three stated freeze identities, without rerunning root's 327 bindings.
root_record = json.loads(raw(ROOT / 'root-review-verification.json'))
freeze_identity_checks = []
for record in root_record['current_major_manifest_checks']:
    actual = ident(raw(record['path']))
    assert actual == record['identity']
    freeze_identity_checks.append(dict(path=record['path'], **actual,
                                       current_scope='freeze identity only, no inherited root member check'))

(BASE / 'late-fnc-root-reception').mkdir()
for record in received:
    destination = BASE / record['retained_path']
    destination.write_bytes(raw(record['original_path']))
    assert raw(destination) == raw(record['original_path'])
    scope['records'].append(dict(
        object_key='late-fnc-root/' + Path(record['original_path']).name,
        original_path=record['original_path'],
        retained_paths=[record['retained_path']],
        **{key:record[key] for key in KEYS},
        source_actor='/root',
        reading_category='current_first_personal_complete_late_old_source_disposition',
        current_display_ranges=[[1,record['LF']]],
        role_and_use='Actual full reading of late root FNC review intake; root is coordinator/publisher, not a new FNC reviewer or proof author; root binding counts are reported source facts and are not inherited.',
        current_new_review_votes=0,
        received_helper_execution_import_source=False))

scope['late_contact_history'] = dict(
    prior_scope_compiled_utc=scope['compiled_utc'],
    prior_scope_FNC_status=scope['own_FNC_review'],
    actual_late_record_intake_utc=now,
    receipt_at_its_writing='Root complete intake finished, author handoff still pending in that receipt.',
    later_parent_message='Root sent its completed intake to selected for author acceptance; acceptance not yet completed or delivered to this reader.',
    personally_read_now='Root review-reception.md 33 LF and root-review-verification.json 165 LF in full.',
    root_327_116_23_8_checks_inherited=False,
    root_KeyError_and_recovery='Root reported one failed original_readonly_path lookup and recovery with actual last-two-record schema; this is root execution, not ours.',
    FNC_own_postfreeze_third_31token_clipping='Previously disclosed and recovered after immutable FNC review freeze; root receipt now records the late fact.',
    next_candidate='BFV name and author-freeze/root-reading status received only after broad topic; no body/formulas/roles/request opened.',
    BCR_full_independent_review='Still pending formal delivery; no review verdict inferred.')
scope['own_FNC_review'] = 'One complete scoped PASS already frozen; late root intake records personally read in full, author acceptance not formally delivered.'
scope['source_objects_distinct'] = 62
scope['retained_copies'] = 20
scope['late_FNC_root_freeze_identity_checks'] = freeze_identity_checks
scope['current_own_uv_invocations'] = 4
scope['current_own_command_nonzero'] = 2
scope['current_own_orchestration_syntax_failures'] = 1
scope['current_own_display_clipping_episodes'] = 4
scope['late_execution_recoveries'] = [
    'JS apply_patch orchestration failed to parse because an unescaped Markdown backtick terminated a template literal; no nested tool ran and no file was written.',
    'Fourth clipping: a header query accidentally retained own-member arrays, showing 4611 tokens under a 3500-token cap. Final complete scope readback will cover all fields; no unreturned field is claimed read from this display.',
    'Second read-only jq failure: retained_copies is an integer count in source-scope.json, not an array. Correct actual schema was read; corrected query returned all requested scalar/header and first/last record fields.'
]
scope['late_source_intake_utc'] = now
scope_path.write_text(json.dumps(scope, ensure_ascii=False, indent=2) + '\n')
receipt = dict(kind='Own late FNC root old-source disposition intake, before BFV candidate contact',
               reader='/root/source_response_route', recorded_utc=now,
               copied_records=received, copied_count=2,
               three_root_named_freeze_identities=freeze_identity_checks,
               scope_before=ident(before_data), scope_after=ident(raw(scope_path)),
               distinct_source_records=62, retained_copies_total=20,
               own_uv_invocations_through_this_intake=4,
               own_readonly_jq_nonzero=2, own_orchestration_syntax_failures=1,
               own_display_clipping_episodes=4,
               root_member_checks_inherited=False,
               mathematical_programs=0, received_helper_execution_import_source=0,
               old_frozen_objects_modified=False, BFV_candidate_content_contact=False,
               BCR_independent_review_status='pending formal delivery',
               FNC_author_acceptance_status='not formally delivered',
               differences=[])
(BASE / 'late-fnc-root-intake.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(dict(recorded_utc=now, source_records=62, retained_copies=20,
                      late_records=received, scope_identity=ident(raw(scope_path)),
                      differences=[]), ensure_ascii=False))
