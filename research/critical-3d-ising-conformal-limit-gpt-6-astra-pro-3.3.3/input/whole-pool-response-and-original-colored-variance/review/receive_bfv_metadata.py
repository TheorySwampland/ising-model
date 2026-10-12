"""Self-authored late BFV source receipt; identity/copy metadata only."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path('/workspace/scratch/028fc82c1e64')
REVIEW = ROOT / 'oct11-main-frontier-audit/wpv-review'
SOURCE = ROOT / 'oct11-source-response-route/bfv-review'
DEST = REVIEW / 'post-intake-bfv-review'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def ident(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


assert not DEST.exists(), str(DEST)
checked_utc = datetime.now(timezone.utc).isoformat()
freeze_path = SOURCE / 'review-freeze.json'
freeze_id = ident(freeze_path)
assert freeze_id['sha256'] == '9adba01d39697c21c5a9aab1c3b15d7c4c5af6970e5ec7dab5ae37ba3d51a995'
freeze = json.loads(freeze_path.read_text())
bound = {row['path']: row for row in freeze['bound_objects']}
assert len(bound) == 194
scopes = {
    'complete-independent-review.md': 'Full163 LF, displayed1–82 and83–163; all mathematical reasoning and ten-group conclusions read as late source review, not a new BFV vote.',
    'source-reading-and-scope.md': 'Full85 LF; actual prior/current/primary/HV719-versus733/late-BCR and exclusion boundaries read as statements of the original reviewer.',
    'contact-and-execution.md': 'Full65 LF, including appended recovery and late BCR acceptance history; their execution/error counts not inherited.',
    'final-readback.md': 'Full51 LF; first failed verifier and successful recovery,10 display clipping episodes,4 erroring commands/2 nonzero cells are that reviewer\'s history, not mine.',
    'opening-contact.md': 'Full13 LF; topic/metadata contact and then-pending history preserved.',
    'failure-and-recovery.json': 'Full158 LF actual display; all fields read, not execution of any referenced helper.',
    'review-freeze.json': 'All nonbound fields fully read; necessary explicit member rows selected and checked. Not all194 children reexecuted or2009 raw LF read.',
    'formula-and-request-coverage.json': 'All scalar headers and top-key/collection shapes; full BFV4–7,13–16,19,24 records only. Other14 formula rows,23 body rows,10 request rows not newly read from this JSON; full review prose already covers their scope.',
    'final-source-object-coverage.json': 'All scalar headers/top shapes and exact candidate identity,own_current_top_metadata_scope,current_contact_roles,limits_and_nonconclusions,forbidden_original_access,execution_at_serialization,unfrozen_metadata_role_scope_clarification,late_BCR_author_acceptance fields. No new reading of110/49/18 deep records or206 prior anchors.',
    'final-verification.json': 'All scalar fields and top collection shapes only; no125 resident-snapshot records or200 packet child checks rerun or inherited.'
}
retained_names = list(scopes)[:8]
external_names = list(scopes)[8:]
selected = []
for name in scopes:
    path = SOURCE / name
    identity = ident(path)
    if name != 'review-freeze.json':
        row = bound[str(path)]
        assert all(identity[k] == row[k] for k in KEYS), name
    selected.append(dict(original=str(path), identity=identity, actual_read_scope=scopes[name],
                         binding_kind='freeze header identity itself' if name == 'review-freeze.json' else 'explicit frozen member',
                         copied=name in retained_names, mathematical_review_vote_inherited=False))
author_source = ROOT / 'oct11-selected-spin-route/next-whole-pool-colored-variance/sources'
assert ident(author_source / 'bfv-main.md') == freeze['candidate_main_identity']
assert ident(author_source / 'bfv-author-freeze.json') == freeze['author_freeze_identity']

DEST.mkdir()
for row in selected:
    if row['copied']:
        destination = DEST / Path(row['original']).name
        with destination.open('xb') as stream:
            stream.write(Path(row['original']).read_bytes())
        assert ident(destination) == row['identity']
        row['retained'] = str(destination)
receipt = dict(kind='WPV after-complete-mathematical-check late BFV review source uptake',
               receiving_actor='/root/main_frontier_audit', original_BFV_reviewer='/root/source_response_route',
               identity_checked_utc=checked_utc, receipt_written_utc=datetime.now(timezone.utc).isoformat(),
               parent_formal_handoff_received=True, earlier_status_only_record_unchanged=True,
               own_preparation_and_initial_intake_pending_unchanged=True,
               BFV_full_review_main_LF=163, full_scope_LF=85, full_execution_LF=65,
               full_readback_LF=51, full_opening_LF=13, full_failure_LF=158,
               own_BFV_candidate_main_prior_complete_LF=343,
               source_review_verdict='PASS within stated scope', source_review_mandatory_corrections=0,
               source_review_blockers=0, source_review_proof_repairs=0,
               source_review_vote_belongs_to='/root/source_response_route', new_BFV_votes_by_me=0,
               WPV_verdict_obtained_before_this_source_uptake='PASS within stated scope',
               WPV_mathematical_change_due_to_this_receipt=False,
               BFV_author_acceptance_formally_received=False,
               original_review_freeze_identity=freeze_id,
               reported_original_bound_count=194, reported_original_resident_files=128,
               actual_selected_explicit_member_checks=9, actual_original_freeze_identity_checks=1,
               actual_retained_copies=8, actual_external_objects=2, actual_WPV_author_source_relations=2,
               all194_source_review_children_reexecuted=False,
               original_reviewer200_checks_or206_prior_anchors_inherited=False,
               parent240_checks_inherited=False,
               body_source_reading_is_not_another_persons_proof_authorship_or_vote=True,
               selected_objects=selected, differences=0,
               current_metadata_command_failures=0,current_display_clipping=0,
               received_helper_execution_import_source=0, mathematical_programs=0,
               forbidden_EIV_OV_or_other_candidate_access=False, old_frozen_writes=0,
               new_GET=0, remote_writes=0, original_problem='OPEN')
with (DEST / 'reception.json').open('x',encoding='utf-8') as stream:
    stream.write(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(receipt=str(DEST/'reception.json'),identity=ident(DEST/'reception.json'),
                     selected_members=9,freeze_itself=1,copies=8,external=2,WPV_source_relations=2,
                     differences=0,checked_utc=checked_utc),ensure_ascii=False,indent=2))
