from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

# Fresh metadata projection using the actually observed five-field mapping schema.
# The failed first own helper stays intact. Received helpers are never executed.
OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/bpt-review-preparation')
SOURCE = OUT / 'sources/peer334-peer334-ledger.json'
MAP_FIELDS = ('bytes', 'LF', 'CR', 'sha256', 'git_blob')

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                final_LF=raw.endswith(b'\n'), sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

ledger = json.loads(SOURCE.read_text(encoding='utf-8'))
locator = json.loads((OUT / 'old-source-locators.json').read_text(encoding='utf-8'))
core_ids = ['peer334-ER', 'peer334-TR', 'peer334-GS', 'peer334-ARE-check',
            'peer334-ARE-author-acceptance', 'peer334-DE', 'peer334-DE-check',
            'peer334-DE-author-clarification']
top_keys = ['document', 'unit', 'created_utc', 'original_problem', 'authorized_scope', 'status',
            'previous_fully_closed_batch', 'initial_current_remote', 'initial_current_remote_clock',
            'repository_guide', 'report', 'ENTRY', 'mathematical_scope', 'formation_roles',
            'program_and_permission_boundary', 'new_formal_candidate_votes', 'new_ancestor_votes', 'final_status']
mappings = []
for source_id in core_ids:
    original = next(r for r in locator['source_objects'] if r['id'] == source_id)
    target = original['locator']['repository_path']
    matched = [(i, r) for i, r in enumerate(ledger['new_frozen_publication_mappings']) if r['path'] == target]
    if len(matched) != 1:
        raise ValueError('not one exact published mapping for ' + source_id)
    index, row = matched[0]
    actual = {key: row['expected'][key] for key in MAP_FIELDS}
    expected = {key: original[key] for key in MAP_FIELDS}
    if actual != expected:
        raise ValueError('actual five-field identity mismatch for ' + source_id)
    mappings.append({'id': source_id, 'mapping_index_zero_based': index,
                     'exact_publication_mapping': row, 'matches_handed_five_field_identity': True,
                     'final_LF_not_a_field_of_old_mapping': True})
projection = {'actor': '/root/source_response_route', 'created_utc': datetime.now(timezone.utc).isoformat(),
              'source_path': str(SOURCE), 'source_identity': identity(SOURCE),
              'scope': 'Requested old top-level identities/math/roles/program fields and eight exact publication mappings only',
              'top_level_requested_fields': {key: ledger[key] for key in top_keys},
              'mapping_count': len(mappings), 'mappings': mappings,
              'schema_recovery': 'First own helper wrongly required final_LF in old five-field mappings. Full first mapping was read; all eight actual five-field identities now match. Source UTF8/finalLF already checked independently in initial intake.',
              'old_deep_guards_replayed': False, 'other_actor_reading_inherited': False,
              'BPT_candidate_contact': False, 'new_BPT_votes': 0}
with (OUT / 'peer-ledger-requested-projection.json').open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(projection, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'created_utc': projection['created_utc'], 'requested_top_keys': top_keys,
                  'exact_mappings': len(mappings), 'differences': 0}, ensure_ascii=False))
