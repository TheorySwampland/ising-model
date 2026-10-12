"""Own FNC reviewer metadata: receive the later RPF author acceptance only."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review')
SOURCE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rpf-review-author-acceptance')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
assert not (BASE / 'late-rpf-author-acceptance').exists()
assert not (BASE / 'late-rpf-author-acceptance-intake.json').exists()


def read(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    assert path.name not in {'AGENTS2.md', 'retained-gram-response.md', 'retained-gram-response-review.md'}
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': sha256(data).hexdigest(),
            'git_blob': sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


freeze_data = read(SOURCE / 'acceptance-freeze.json')
assert sha256(freeze_data).hexdigest() == '403c23c25930216f14596ab9999b7da2b7c27b5b76b6634cdbe1cd479fa92469'
freeze = json.loads(freeze_data)
assert freeze['bound_count'] == len(freeze['bound_objects']) == 13
existing = json.loads(read(BASE / 'received-objects.json'))['copies']
existing += json.loads(read(BASE / 'independent-source-identity-check.json'))['new_copies']
existing += json.loads(read(BASE / 'late-rpf-review-intake.json'))['copies']
by_hash = {}
for row in existing:
    by_hash.setdefault(row['sha256'], []).append(row['retained_path'])
copies, all_objects = [], []
for row in freeze['bound_objects'] + [{'path': str(SOURCE / 'acceptance-freeze.json'), **identity(freeze_data)}]:
    original = Path(row['path'])
    data = read(original)
    actual = identity(data)
    assert all(actual[key] == row[key] for key in KEYS), str(original)
    if original.parent == SOURCE:
        relative = 'late-rpf-author-acceptance/' + original.name
        destination = BASE / relative
        assert not destination.exists()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        assert destination.read_bytes() == data
        entry = {'original_path': str(original), 'retained_path': relative, **actual}
        copies.append(entry)
        mode = 'new exact copy'
    else:
        assert actual['sha256'] in by_hash
        relative = by_hash[actual['sha256']][0]
        assert read(BASE / relative) == data
        mode = 'existing exact retained object reused without duplication'
    all_objects.append({'original_path': str(original), 'retained_path': relative, 'retention_mode': mode, **actual})
assert len(copies) == 5 and len(all_objects) == 14
result = {
    'reviewer': '/root/source_response_route',
    'task': 'FNC-v1 complete independent nonauthor review',
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'late_author_acceptance_formally_delivered_after_rpf_review_reading': True,
    'acceptance_freeze_identity': identity(freeze_data),
    'bound_objects_independently_checked': 13,
    'objects_including_freeze': 14,
    'new_retained_copies': 5,
    'existing_retained_objects_reused': 9,
    'copies': copies,
    'objects': all_objects,
    'actual_current_semantic_scope': {
        'selected-author-acceptance.md': 'Entire 15 LF read.',
        'acceptance-freeze.json': 'Entire 159 LF read.',
        'opening-contact.json': 'Entire 154 LF read.',
        'identity-verification.json': 'All non-collection fields and semantic_scope; complete review/author_packet/reviewer_preparation headers and six old-freeze headers excluding bound_checks. Not a full 5856-LF raw reading or inheritance of underlying checks.',
        'verify_reception_metadata.py': 'Bytes/identity only; not semantically reviewed, executed, imported, or sourced.',
        'nine_existing_objects': 'Exact previously read RPF author main/freeze and late RPF review main/scope/execution/readback/formula/object-coverage/freeze; no extra vote or new raw reading implied.',
    },
    'author_acceptance_new_votes': 0,
    'RPF_complete_nonauthor_votes': 1,
    'our_new_RPF_votes': 0,
    'root_acceptance_or_checks_claimed_as_own': False,
    'FNC_author_and_own_prep_pending_history_preserved': True,
    'incidental_contact': 'BCR name and its pending-history label were encountered in this delivered acceptance; no BCR body, formula, source uptake, hash, or copy.',
    'own_uv_metadata_invocations_through_this_step': 5,
    'earlier_one_metadata_failure_preserved': True,
    'mathematical_programs': 0,
    'received_helper_execution_import_or_source': False,
    'remote_GET_or_write': 0,
    'old_objects_modified': False,
    'differences': [],
    'original_problem': 'OPEN',
}
(BASE / 'late-rpf-author-acceptance-intake.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({key: result[key] for key in ('recorded_utc', 'bound_objects_independently_checked', 'new_retained_copies', 'existing_retained_objects_reused', 'differences')}))
