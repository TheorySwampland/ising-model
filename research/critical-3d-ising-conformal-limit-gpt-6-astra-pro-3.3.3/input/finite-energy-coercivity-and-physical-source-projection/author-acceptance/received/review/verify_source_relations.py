"""Reviewer-authored checks of FEP source projections and chronology identities only."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review')
CANDIDATE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate')
IDENTITY_KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def data_at(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def observed_identity(path):
    payload = Path(path).read_bytes()
    payload.decode('utf-8')
    return {'bytes': len(payload), 'LF': payload.count(b'\n'), 'CR': payload.count(b'\r'), 'final_LF': payload.endswith(b'\n'), 'sha256': hashlib.sha256(payload).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(payload)).encode('ascii') + b'\0' + payload).hexdigest()}


def object_digest(value):
    representation = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(representation).hexdigest()


def fields_from(member):
    source = member.get('identity', member)
    return {key: source[key] for key in IDENTITY_KEYS if key in source}


checks = []


def check(label, expected, observed):
    result = {'label': label, 'equal': expected == observed}
    if expected != observed:
        result.update({'expected': expected, 'observed': observed})
    checks.append(result)


sources = data_at(CANDIDATE / 'source-identity-and-scope.json')
closure_path = Path(sources['source_closure']['path'])
closure = data_at(closure_path)
closed_scope_path = next(Path(row['path']) for row in sources['source_closure_evidence'] if Path(row['path']).name == 'completed-source-scope.json')
closed_scope = data_at(closed_scope_path)
check('closure count', closure['bound_count'], len(closure['bound_files']))
for member in closure['bound_files']:
    expected = fields_from(member)
    actual = observed_identity(member['path'])
    check('closure direct bytes: ' + member['path'], expected, {key: actual[key] for key in expected})

records = []
for current in sources['records']:
    old_index = current['old_closure_record_index'] - 1
    member_index = current['old_closure_direct_member_index'] - 1
    old = closed_scope['records'][old_index]
    member = closure['bound_files'][member_index]
    label = current['label']
    check('canonical closed record: ' + label, current['old_closure_record_canonical_sha256'], object_digest(old))
    check('closed path: ' + label, current['path'], old['path'])
    check('closed identity: ' + label, current['identity'], old['identity'])
    check('closed personal scope: ' + label, current['exact_old_actual_read_scope'], old['actual_mathematical_or_metadata_scope'])
    check('closed stage: ' + label, current['old_stage'], old['stage'])
    check('closed anchor: ' + label, current['personal_anchor'], old.get('personal_anchor'))
    check('closed anchor pointer: ' + label, current['personal_anchor_pointer'], old.get('personal_anchor_pointer'))
    check('member path: ' + label, current['path'], member['path'])
    check('member identity: ' + label, current['identity'], fields_from(member))
    records.append({'label': label, 'path': current['path'], 'source_index_one_based': current['index'], 'closed_record_index_one_based': old_index + 1, 'closed_record_sha256': object_digest(old), 'closed_member_index_one_based': member_index + 1, 'all_current_scope_fields_match_closed_record': current['exact_old_actual_read_scope'] == old['actual_mathematical_or_metadata_scope'], 'scope_meaning': 'This author source record was actually displayed in full in this review; equality preserves old subrecord identity, not reviewer reading or a new source vote.'})

history = {Path(row['path']).name: row for row in sources['history_objects']}
prefix_path = Path(history['formation-prefix-verification.json']['path'])
prefix_report = data_at(prefix_path)
prefix_details = []
for row in prefix_report['formation_prefix_checks']:
    prefix = b''.join(Path(row['path']).read_bytes().splitlines(keepends=True)[:row['first_lf']])
    actual = {'bytes': len(prefix), 'lf': prefix.count(b'\n'), 'sha256': hashlib.sha256(prefix).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(prefix)).encode('ascii') + b'\0' + prefix).hexdigest()}
    check('peer historical exact formation prefix: ' + row['path'], row['identity'], actual)
    prefix_details.append({'path': row['path'], 'first_lf': row['first_lf'], 'actual_identity': actual, 'whole_current_formation_already_read_in_own_preparation': True})

chronology = []
for row in sources['history_objects']:
    path = Path(row['path'])
    if path.name.endswith('-freeze.json'):
        manifest = data_at(path)
        nonarrays = {key: value for key, value in manifest.items() if not isinstance(value, list)}
        chronology.append({'path': str(path), 'identity': observed_identity(path), 'nonarray_fields': nonarrays, 'list_keys_and_lengths': {key: len(value) for key, value in manifest.items() if isinstance(value, list)}, 'read_scope': 'Chronology and nonarray metadata only; no claimed full response/review or descendant body reading.'})

result = {'actor': '/root/selected_spin_route', 'checked_utc': datetime.now(timezone.utc).isoformat(), 'kind': 'Independent source-record and chronology metadata checks, not mathematical testing', 'closed_source': {'path': str(closed_scope_path), 'identity': observed_identity(closed_scope_path)}, 'closure_manifest': {'path': str(closure_path), 'identity': observed_identity(closure_path)}, 'closure_direct_bindings': len(closure['bound_files']), 'current_source_relations': records, 'prefixes': prefix_details, 'chronology': chronology, 'checks': checks, 'check_count': len(checks), 'differences': [row for row in checks if not row['equal']], 'source_body_reading_not_inferred_by_metadata': True, 'received_helpers_executed_imported_or_sourced': 0, 'mathematical_programs': 0, 'old_or_remote_writes': 0}
output = REVIEW / 'source-relation-verification.json'
with output.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'output': str(output), 'identity': observed_identity(output), 'check_count': len(checks), 'differences': result['differences']}, ensure_ascii=False))
if result['differences']:
    raise SystemExit(1)
