"""Own QPF old-source preparation: exact authorized local bytes only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-review-preparation')
LOCATOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-fk-feedback-comparison/old-source-locators.json')

def identity(data):
    data.decode('utf-8')
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }

def write_new(path, data):
    with path.open('xb') as handle:
        handle.write(data)

def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()

now = datetime.now(timezone.utc).isoformat()
raw = LOCATOR.read_bytes()
locator = json.loads(raw)
assert locator['count'] == len(locator['old_objects']) == 35
write_new(BASE / 'old-source-locators.json', raw)
(BASE / 'sources').mkdir(exist_ok=False)
rows = []
differences = []
for index, entry in enumerate(locator['old_objects'], 1):
    original = Path(entry['absolute_retained_path'])
    data = original.read_bytes()
    measured = identity(data)
    mismatch = {key: [entry[key], measured[key]] for key in ('bytes', 'LF', 'sha256', 'git_blob') if entry[key] != measured[key]}
    copied = BASE / 'sources' / f'{index:02d}-{original.name}'
    write_new(copied, data)
    if mismatch:
        differences.append({'path': str(original), 'mismatch': mismatch})
    rows.append({
        'index': index, 'authorized_original': str(original), 'own_copy': str(copied),
        'identity': measured, 'locator_fields_match': not mismatch,
        'original_copy_bytes_match': copied.read_bytes() == data,
        'fixed_remote_url': entry.get('fixed_remote_url'),
        'original_readonly_path_locator_only': entry.get('original_readonly_path'),
        'authority_freeze_locator_only_not_traversed': entry.get('authority_freeze'),
        'complete_mathematical_reading_not_inferred_from_this_copy_step': True,
    })
opening = {
    'kind': 'QPF independent pre-candidate old-source opening',
    'actor': '/root/source_response_route', 'actual_copy_opening_utc': now,
    'directory_absence_observed_before_creation_utc': '2026-10-12 09:45:28 UTC',
    'only_directory_created': str(BASE),
    'authorization': 'Parent formally handed only the locator and its 35 old objects after completed immutable ACW review.',
    'locator_actual_entire_read_before_this_step': [[1, 230], [231, 459]],
    'locator_identity': identity(raw), 'topic_blind': False,
    'QPF_candidate_main_formula_formation_roles_request_contact': False,
    'QPF_candidate_vote': None, 'QPF_new_proof_contribution': False,
    'old_proof_actor_identities_inherited': False,
    'current_self_written_UV_metadata_ordinal': 1,
    'current_mathematical_programs': 0, 'received_helper_execution_import_source': 0,
    'new_remote_GET_or_writes': 0, 'old_object_writes': 0,
    'original_problem': 'OPEN',
}
write_new(BASE / 'opening-contact.json', encode(opening))
record = {
    'kind': '35 exactly authorized QPF old-source local receptions',
    'created_utc': now, 'actor': '/root/source_response_route',
    'current_self_written_UV_metadata_ordinal': 1,
    'locator_original': str(LOCATOR), 'locator_copy': str(BASE / 'old-source-locators.json'),
    'locator_identity': identity(raw), 'rows': rows, 'count': len(rows),
    'differences': differences, 'no_authority_freeze_or_other_directory_traversal': True,
    'mathematical_reading_will_be_recorded_separately': True,
    'received_helper_execution_import_source': 0, 'mathematical_programs': 0,
}
write_new(BASE / 'initial-intake.json', encode(record))
print(json.dumps({'created_utc': now, 'count': len(rows), 'differences': differences, 'locator_identity': identity(raw)}))
