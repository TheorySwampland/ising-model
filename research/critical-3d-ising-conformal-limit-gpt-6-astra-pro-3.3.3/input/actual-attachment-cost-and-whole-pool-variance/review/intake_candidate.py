from pathlib import Path
import json
import hashlib
from datetime import datetime, timezone

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/next-original-p-response-frontier')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review-preparation')

def identity(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

manifest_bytes = (AUTHOR / 'acw-freeze.json').read_bytes()
manifest = json.loads(manifest_bytes)
scope = json.loads((PREP / 'source-scope.json').read_bytes())
old = {item['original_path']: item for item in scope['canonical_records']}
rows = []
differences = []
for index, entry in enumerate(manifest['bound_objects'], 1):
    original = Path(entry['path'])
    data = original.read_bytes()
    measured = identity(data)
    mismatch = {key: {'declared': entry[key], 'actual': measured[key]} for key in measured if entry[key] != measured[key]}
    if mismatch:
        differences.append({'path': str(original), 'mismatches': mismatch})
    if entry['kind'] == 'resident':
        copied = BASE / 'received-author' / original.relative_to(AUTHOR)
    else:
        copied = BASE / 'received-external' / f'{index:02d}-{original.name}'
    copied.parent.mkdir(parents=True, exist_ok=True)
    if copied.exists():
        raise RuntimeError(f'Copy target already exists: {copied}')
    copied.write_bytes(data)
    prior = old.get(str(original))
    old_match = None
    if prior:
        old_data = Path(prior['local_copy']).read_bytes()
        old_match = {'canonical_id': prior['canonical_id'], 'tag': prior.get('tag'),
                     'scope_source': str(PREP / 'source-scope.json'),
                     'copied_bytes_match': old_data == data,
                     'all_identity_fields_match': prior['identity'] == measured,
                     'historical_reading_reused_only_as_recorded': True}
        if old_data != data or prior['identity'] != measured:
            differences.append({'path': str(original), 'old_preparation_mismatch': old_match})
    rows.append({'index': index, 'kind': entry['kind'], 'original_path': str(original),
                 'received_copy': str(copied), 'identity': measured, 'author_declaration_matches': not mismatch,
                 'copy_bytes_match': copied.read_bytes() == data, 'old_preparation_relation': old_match,
                 'current_body_read_at_this_metadata_step': False})

expected_resident = {str(Path(entry['path']).relative_to(AUTHOR)) for entry in manifest['bound_objects'] if entry['kind'] == 'resident'} | {'acw-freeze.json'}
actual_resident = {str(path.relative_to(AUTHOR)) for path in AUTHOR.rglob('*') if path.is_file()}
set_diff = {'missing': sorted(expected_resident - actual_resident), 'extra': sorted(actual_resident - expected_resident)}
if any(set_diff.values()):
    differences.append({'author_resident_fileset': set_diff})
frozen_copy_match = (BASE / 'author-freeze.json').read_bytes() == manifest_bytes
if not frozen_copy_match:
    differences.append({'author_freeze_copy_match': False})
locator_equal = (AUTHOR / 'old-source-preparation-locators.json').read_bytes() == (PREP / 'old-source-preparation-locators.json').read_bytes()
if not locator_equal:
    differences.append({'pure_old_locator_match': False})
record = {'kind': 'ACW-v1 complete direct candidate intake; own metadata only',
          'actor': '/root/source_response_route', 'created_utc': datetime.now(timezone.utc).isoformat(),
          'own_current_UV_metadata_ordinal': 2,
          'author_freeze': {'original_path': str(AUTHOR / 'acw-freeze.json'), 'copy_path': str(BASE / 'author-freeze.json'),
                            'identity': identity(manifest_bytes), 'copy_bytes_match': frozen_copy_match},
          'declared_bound_count': manifest['bound_count'], 'actual_bound_count': len(rows),
          'resident_bound_count': sum(row['kind'] == 'resident' for row in rows),
          'external_bound_count': sum(row['kind'] == 'external' for row in rows),
          'resident_files_including_freeze': len(actual_resident), 'resident_set_differences': set_diff,
          'all_direct_copies_verified': True,
          'own_old_canonical_matches': sum(row['old_preparation_relation'] is not None for row in rows),
          'pure_old_locator_bytes_match': locator_equal,
          'own_preparation_anchor': {'path': str(PREP / 'preparation-freeze.json'), 'identity': identity((PREP / 'preparation-freeze.json').read_bytes())},
          'old_source_scope_anchor': {'path': str(PREP / 'source-scope.json'), 'identity': identity((PREP / 'source-scope.json').read_bytes())},
          'transitive_old_manifest_sets_rechecked': False,
          'no_semantic_reading_claim_from_hash_or_copy': True,
          'rows': rows, 'differences': differences,
          'received_helper_execution_import_source': 0, 'mathematical_programs': 0, 'remote_writes': 0, 'old_object_writes': 0}
(BASE / 'candidate-intake.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'created_utc': record['created_utc'], 'bound': len(rows), 'resident': record['resident_bound_count'],
                  'external': record['external_bound_count'], 'author_files': len(actual_resident),
                  'own_old_canonical_matches': record['own_old_canonical_matches'], 'differences': differences}, ensure_ascii=False))
