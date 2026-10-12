"""Self-written PCR old-source receipt metadata; no proof evaluation or received code."""
import datetime
import hashlib
import json
from pathlib import Path

P = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())


def check(path, expected):
    value = identity(path)
    differences = {key: [expected.get(key), value[key]] for key in FIELDS if expected.get(key) != value[key]}
    assert not differences, (str(path), differences)
    return value


locator = json.loads((P/'received-old-source-locators.json').read_text())
authority = {}
authority_records = []
for row in locator['old_authority_identities']:
    path = Path(row['path'])
    value = check(path, row)
    data = json.loads(path.read_text())
    array_name = 'bound_objects' if 'bound_objects' in data else 'bound_files'
    mapping = {}
    for item in data[array_name]:
        item_path = Path(item['path'])
        if not item_path.is_absolute():
            item_path = path.parent/item_path
        mapping[str(item_path.resolve())] = item
    authority[row['path']] = (array_name, mapping)
    authority_records.append(dict(path=str(path), identity=value, selected_member_array=array_name,
                                  selected_member_count=0,
                                  read_scope='Raw identity, schema and exactly selected offered old-source member rows only; no deeper body replay'))

copies = {'QPF main':'qpf-main.md', 'QPF own review':'qpf-review.md', 'QPF own source scope':'qpf-source-scope.md'}
(P/'sources').mkdir()
records = []
for index, row in enumerate(locator['objects'], 1):
    path = Path(row['path'])
    value = check(path, row)
    array_name, mapping = authority[row['old_direct_authority']]
    member = mapping[str(path.resolve())]
    assert {key: member[key] for key in FIELDS} == value
    record = dict(record=index, label=row['label'], path=str(path), identity=value,
                  old_direct_authority=row['old_direct_authority'], authority_member_array=array_name,
                  selected_original_binding=member, differences={},
                  receipt_does_not_imply_body_reading=True,
                  initial_reading_state='New complete body reading pending' if row['label'] in copies
                  else 'Same-person earlier complete reading to be joined to exact own frozen evidence',
                  copy=None)
    if row['label'] in copies:
        destination = P/'sources'/copies[row['label']]
        with destination.open('xb') as handle:
            handle.write(path.read_bytes())
        check(destination, value)
        record['copy'] = str(destination)
    records.append(record)
    for item in authority_records:
        if item['path'] == row['old_direct_authority']:
            item['selected_member_count'] += 1

result = dict(actor='/root/main_frontier_audit', received_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
              kind='Independent PCR old-source receipt before any new PCR candidate contact',
              locator_identity=identity(P/'received-old-source-locators.json'), source_records=records,
              authority_records=authority_records, source_count=len(records), authority_count=len(authority_records),
              new_exact_body_copies=len(copies), identity_differences=0, member_differences=0,
              received_helpers_executed_imported_sourced=0, mathematical_programs=0,
              new_remote_GETs=0, deep_ancestor_replay=False, other_actor_checks_inherited=False,
              PCR_new_proof_or_request_or_formation_or_freeze_opened=False,
              new_PCR_review_votes=0, PCR_verdict=None, old_frozen_remote_peer_writes=0)
with (P/'source-intake-verification.json').open('x', encoding='utf-8') as handle:
    handle.write(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({key:value for key,value in result.items() if key not in ('source_records','authority_records')}, ensure_ascii=False))
print(json.dumps(authority_records, ensure_ascii=False))
