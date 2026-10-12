"""Self-written PCR receipt metadata only; no received code or mathematics is run."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())


def equal(expected, actual):
    assert all(expected[key] == actual[key] for key in FIELDS)


def write_new(path, value):
    with Path(path).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


freeze_path = AUTHOR/'candidate-freeze.json'
freeze_identity = identity(freeze_path)
assert freeze_identity['sha256'] == '320862619ac0a8f44915dab2ffbc4772a7d2ac98978785ad9c646f800a5a951c'
freeze = json.loads(freeze_path.read_text())
assert freeze['main']['sha256'] == '807c0066d1523a9f5580d90c419dcfa4d1e41aea5a575df14cefe592172f43cf'
assert len(freeze['bound_objects']) == freeze['bound_count'] == 41
assert len({row['path'] for row in freeze['bound_objects']}) == 41
records = []
for row in freeze['bound_objects']:
    actual = identity(row['path'])
    equal(row, actual)
    records.append({'path': row['path'], 'identity': actual, 'author_kind': row['kind']})
equal(freeze['main'], identity(freeze['main']['path']))
actual_files = sorted(str(path.relative_to(AUTHOR)) for path in AUTHOR.rglob('*') if path.is_file())
assert actual_files == freeze['resident_relative_paths_including_freeze']
assert len(actual_files) == 20

own_freeze_path = PREP/'preparation-freeze.json'
own_freeze_identity = identity(own_freeze_path)
assert own_freeze_identity['sha256'] == '586ceeebf2d114c89e63cad56c19d4451ee2c699b63163e75bd990c0e46e953a'
own_freeze = json.loads(own_freeze_path.read_text())
own_evidence = []
for name in ('source-intake-verification.json', 'own-reuse-verification.json', 'source-reading-coverage.json'):
    path = PREP/name
    match = [row for row in own_freeze['bound_objects'] if row['path'] == str(path)]
    assert len(match) == 1
    actual = identity(path)
    equal(match[0]['identity'], actual)
    own_evidence.append({'path': str(path), 'identity': actual})
old_intake = json.loads((PREP/'source-intake-verification.json').read_text())
candidate_by_path = {row['path']: row for row in records}
source_joins = []
for old in old_intake['source_records']:
    assert old['path'] in candidate_by_path
    equal(old['identity'], candidate_by_path[old['path']]['identity'])
    authority = json.loads(Path(old['old_direct_authority']).read_text())
    assert old['selected_original_binding'] in authority[old['authority_member_array']]
    source_joins.append({'label': old['label'], 'path': old['path'],
                        'identity': old['identity'], 'prior_reading_record': old['record'],
                        'old_direct_authority': old['old_direct_authority'],
                        'same_person_preparation_join': True})
assert len(source_joins) == 19

copy_root = REVIEW/'received-candidate'
assert not copy_root.exists()
copy_records = []
for relative in actual_files:
    source = AUTHOR/relative
    destination = copy_root/relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open('xb') as stream:
        stream.write(source.read_bytes())
    source_id, copy_id = identity(source), identity(destination)
    assert source_id == copy_id
    copy_records.append({'source': str(source), 'copy': str(destination), 'identity': copy_id})

result = {
    'actor': '/root/main_frontier_audit',
    'verified_utc': datetime.now(timezone.utc).isoformat(),
    'phase': 'Formal complete candidate receipt after immutable independent source preparation',
    'candidate_freeze': {'path': str(freeze_path), 'identity': freeze_identity},
    'own_preparation_freeze': {'path': str(own_freeze_path), 'identity': own_freeze_identity},
    'candidate_bindings': records, 'candidate_binding_count': len(records),
    'candidate_resident_files': actual_files, 'candidate_file_count': len(actual_files),
    'exact_candidate_copies': copy_records,
    'own_selected_preparation_evidence': own_evidence,
    'same_person_old_source_joins': source_joins,
    'scope': 'All 41 direct candidate bodies and 20 resident copies are byte checked. The 19 prior source joins and three own evidence members are checked. No whole ancestor binding sets are replayed; identity checks alone are not reading claims.',
    'candidate_main_read': False,
    'independent_verdict': None,
    'differences': 0,
    'received_helpers_executed_imported_sourced': 0,
    'mathematical_programs': 0,
    'remote_or_old_object_writes': 0,
}
write_new(REVIEW/'candidate-intake-verification.json', result)
print(json.dumps({key:value for key,value in result.items() if key not in
                 ('candidate_bindings','candidate_resident_files','exact_candidate_copies',
                  'own_selected_preparation_evidence','same_person_old_source_joins')}, ensure_ascii=False, indent=2))
