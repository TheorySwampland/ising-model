"""Independent metadata comparisons for PCR receipt; received helpers remain inert."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review')
COPY = HERE/'received-candidate'
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes':len(data), 'LF':data.count(b'\n'), 'CR':data.count(b'\r'),
            'final_LF':data.endswith(b'\n'), 'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def same(row, actual):
    assert all(row[k] == actual[k] for k in FIELDS)


def read(relative):
    return json.loads((COPY/relative).read_text())


receipt = json.loads((HERE/'candidate-intake-verification.json').read_text())
candidate = read('candidate-freeze.json')
checkpoint = read('source-preparation/preparation-freeze.json')
checkpoint_rows = []
for row in checkpoint['bound_objects']:
    actual = identity(row['path'])
    same(row, actual)
    matches = [item for item in candidate['bound_objects'] if item['path'] == row['path']]
    assert len(matches) == 1
    same(matches[0], actual)
    checkpoint_rows.append({'path':row['path'], 'identity':actual, 'candidate_member_equal':True})
assert len(checkpoint_rows) == 28
actual_checkpoint_files = sorted(p.name for p in (AUTHOR/'source-preparation').iterdir() if p.is_file())
assert actual_checkpoint_files == sorted(checkpoint['resident_files_including_freeze'])
assert len(actual_checkpoint_files) == 6

scope = read('source-preparation/source-scope.json')
old = json.loads((PREP/'source-intake-verification.json').read_text())
old_by_path = {row['path']:row for row in old['source_records']}
scope_joins = []
for row in scope['source_objects']:
    path = row['identity']['path']
    prior = old_by_path[path]
    same(row['identity'], prior['identity'])
    assert row['own_direct_authority'] == prior['old_direct_authority']
    scope_joins.append({'source_name':row['name'], 'path':path,
                        'own_prior_record':prior['record'], 'exact_identity_equal':True,
                        'author_reading_not_inherited':True})
assert len(scope_joins) == 19

main = COPY/'original-unit-pool-collisions-and-two-surviving-responses.md'
lines = main.read_text().splitlines()
coverage = read('author-formula-and-request-coverage.json')
same(coverage['main'], identity(main))
assert len(lines) == 310
observed_tags = re.findall(r'\\tag\{(PCR[0-9]+)\}', main.read_text())
assert observed_tags == ['PCR'+str(i) for i in range(1,28)]
formula_rows = []
for row in coverage['formulas']:
    excerpt = '\n'.join(lines[row['start_LF']-1:row['end_LF']])
    assert excerpt == row['actual_display']
    assert row['tag'] in observed_tags
    assert row['independent_verdict'] is None
    formula_rows.append({'tag':row['tag'], 'start_LF':row['start_LF'],
                         'end_LF':row['end_LF'], 'literal_display_equal':True})
assert [row['tag'] for row in formula_rows] == observed_tags
cursor = 1
for row in coverage['continuous_main_coverage']:
    assert row['start_LF'] == cursor
    assert row['end_LF'] >= cursor
    cursor = row['end_LF']+1
assert cursor == 311
request = COPY/'complete-independent-review-request.md'
same(coverage['request'], identity(request))
request_rows = []
for line in request.read_text().splitlines():
    match = re.fullmatch(r'([0-9]+)\. (.+)', line)
    if match:
        request_rows.append({'group':int(match[1]), 'full_request':match[2]})
assert request_rows == coverage['complete_requests']
assert [row['group'] for row in request_rows] == list(range(1,11))

phase = read('prefreeze-verification.json')
final = read('final-verification.json')
earlier = {row['path']:row for row in phase['candidate_core']}
phase_rows = []
for row in final['phase3_to_current_core']:
    path = row['current_identity']['path']
    assert row['phase_identity'] == earlier[path]
    same(row['current_identity'], identity(path))
    changed = any(row['phase_identity'][key] != row['current_identity'][key] for key in FIELDS)
    assert changed == row['authorized_prefreeze_change']
    assert changed == (Path(path).name == 'execution-and-contact.md')
    phase_rows.append({'name':row['name'], 'earlier_LF':row['phase_identity']['LF'],
                       'current_LF':row['current_identity']['LF'], 'changed_before_candidate_freeze':changed})

result = {
    'actor':'/root/main_frontier_audit', 'verified_utc':datetime.now(timezone.utc).isoformat(),
    'kind':'Independent direct metadata and literal coverage verification; not proof evaluation',
    'checkpoint_bindings':checkpoint_rows, 'checkpoint_binding_count':28,
    'checkpoint_resident_files':actual_checkpoint_files,
    'author_source_to_own_preparation_joins':scope_joins,
    'literal_formulas':formula_rows, 'continuous_sections':coverage['continuous_main_coverage'],
    'complete_request_groups':10, 'phase_history_comparison':phase_rows,
    'earlier_execution_body_newly_read':False,
    'scope':'28 checkpoint bodies newly hashed; six-file set and candidate memberships checked. All 19 source identities joined to own frozen preparation. All 27 literal formula displays, ten continuous text blocks and ten full request texts checked. Earlier 24-LF execution identity is historical metadata, not a newly obtained old body.',
    'differences':0, 'received_helpers_executed_imported_sourced':0,
    'mathematical_programs':0, 'whole_ancestor_collections_replayed':False,
}
with (HERE/'received-metadata-verification.json').open('x', encoding='utf-8') as stream:
    json.dump(result, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps({key:value for key,value in result.items() if key not in
                 ('checkpoint_bindings','author_source_to_own_preparation_joins',
                  'literal_formulas','continuous_sections','phase_history_comparison')}, ensure_ascii=False, indent=2))
