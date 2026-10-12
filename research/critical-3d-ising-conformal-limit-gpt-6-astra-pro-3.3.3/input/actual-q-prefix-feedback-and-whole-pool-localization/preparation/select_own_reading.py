"""Self-written QPF UV metadata ordinal 3: exact selected own-reading projection."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-review-preparation')
raw = json.loads((ROOT / 'prior-reading-candidates.json').read_text())
selection = {
    17: ('even-overlap-review-preparation', '/records/12'),
    18: ('even-overlap-review-preparation', '/records/13'),
    19: ('ssg-review', '/main'),
    20: ('ppd-review-preparation', '/canonical_reading_records/75'),
    21: ('ssg-review', '/bound_package_objects/2'),
    22: ('ppd-review', '/all_received_objects/0'),
    23: ('acw-review', '/direct_bound_objects/32'),
    24: ('ppd-review', '/all_received_objects/5'),
    25: ('ppd-review-preparation', '/canonical_reading_records/51'),
    26: ('ppd-review-preparation', '/canonical_reading_records/52'),
    27: ('fnc-review', '/records/27'),
    28: ('fnc-review', '/records/50'),
    29: ('fnc-review', '/records/28'),
    30: ('bfv-review', '/records/2'),
    31: ('even-overlap-review-preparation', '/records/21'),
    32: ('ppd-review-preparation', '/canonical_reading_records/37'),
    33: ('ppd-review-preparation', '/canonical_reading_records/7'),
    34: ('acw-review', '/direct_bound_objects/27'),
    35: ('acw-review', '/direct_bound_objects/28'),
}
records = []
for row in raw['records']:
    anchor_dir, pointer = selection[row['source_index']]
    found = [item for item in row['matching_own_prior_records']
             if Path(item['anchor_path']).parent.name == anchor_dir and item['json_pointer'] == pointer]
    assert len(found) == 1
    records.append({'source_index': row['source_index'], 'current_copy': row['current_copy'],
                    'identity': row['identity'], 'selected_same_reader_record': found[0],
                    'current_semantic_reading_of_this_exact_projection': 'To be actually displayed and assessed before final preparation freeze.'})
result = {'kind': '19 exact selected personal historical reading records; no other actor reading is inherited',
          'reader': '/root/source_response_route', 'own_current_UV_metadata_ordinal': 3,
          'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'old_anchors': raw['old_anchors'], 'records': records,
          'candidate_contact': False, 'candidate_votes': 0, 'mathematical_programs': 0,
          'received_helper_execution_import_source': 0,
          'scope': 'Exact selected JSON records and their own freeze memberships only. No all-ancestor validation or new whole display of their other records.'}
output = ROOT / 'prior-reading-projection.json'
assert not output.exists()
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
data = output.read_bytes()
print(json.dumps({'path': str(output), 'bytes': len(data), 'LF': data.count(b'\n'),
                  'sha256': hashlib.sha256(data).hexdigest(),
                  'rows': [{'index': row['source_index'],
                            'selected_record_keys': list(row['selected_same_reader_record']['exact_record']),
                            'selected_record_json_LF': json.dumps(row['selected_same_reader_record']['exact_record'], indent=2).count('\n') + 1}
                           for row in records]}, ensure_ascii=False))
