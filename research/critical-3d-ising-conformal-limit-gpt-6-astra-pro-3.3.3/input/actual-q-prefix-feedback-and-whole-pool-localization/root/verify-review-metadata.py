"""Root-written QPF review intake. Byte, JSON, path and textual-index checks only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'oct11-root-continuation/qpf-root-intake'
CAND = ROOT / 'oct11-selected-spin-route/next-actual-fk-feedback-comparison'
PREP = ROOT / 'oct11-source-response-route/qpf-review-preparation'
REV = ROOT / 'oct11-source-response-route/qpf-review'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def read(path):
    return json.loads(Path(path).read_bytes().decode('utf-8'))

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def verify(path, expected, label):
    actual = identity(path)
    e = expected.get('identity', expected)
    compared = [k for k in FIELDS if k in e]
    assert 'sha256' in compared and 'git_blob' in compared, (label, 'missing hash')
    assert all(actual[k] == e[k] for k in compared), (label, str(path), actual, e)
    checks.append(dict(label=label, path=str(path), identity=actual, compared_fields=compared))
    return actual

def resolve(base, raw):
    p = Path(raw)
    return p if p.is_absolute() else base / p

def pointer(data, raw):
    for part in raw.split('/')[1:]:
        key = part.replace('~1', '/').replace('~0', '~')
        data = data[int(key)] if isinstance(data, list) else data[key]
    return data

def members(data):
    for key in ('bound_objects', 'bound_files', 'files'):
        if isinstance(data.get(key), list):
            return data[key]
    raise KeyError('No observed direct-member collection')

def member_for(freeze, path):
    rows = [r for r in members(read(freeze)) if resolve(freeze.parent, r['path']) == Path(path)]
    assert len(rows) == 1, (str(freeze), str(path), len(rows))
    return rows[0]

def package(freeze, sha, count, file_count):
    fid = identity(freeze)
    assert fid['sha256'] == sha
    data = read(freeze)
    rows = members(data)
    assert len(rows) == count
    resident = []
    for index, row in enumerate(rows):
        path = resolve(freeze.parent, row['path'])
        verify(path, row, f'{freeze.name} direct {index}')
        if path.is_relative_to(freeze.parent):
            resident.append(str(path))
    actual = sorted(str(p) for p in freeze.parent.rglob('*') if p.is_file())
    assert actual == sorted(resident + [str(freeze)]) and len(actual) == file_count
    return dict(path=str(freeze), identity=fid, bound_objects=count,
                resident_bound=len(resident), external_bound=count-len(resident),
                resident_files_with_freeze=file_count, all_matches=True)

started = datetime.now(timezone.utc).isoformat()
review_result = package(REV/'review-freeze.json',
    '35faabd675ee8a1c492b55ec5f97d7b98485fb03876baa963c2840c6cd730a92', 136, 103)
author_result = package(CAND/'qpf-freeze.json',
    '9365a7fbf2d5fcc443e64dd1b84cf21dce2cd5599a008db9145720cf2e8c11ee', 109, 85)
rf, af = read(REV/'review-freeze.json'), read(CAND/'qpf-freeze.json')
pf = PREP/'preparation-freeze.json'
verify(pf, rf['own_preparation_freeze'], 'unchanged old preparation freeze')
assert identity(pf)['sha256'] == '389137f40ac50797595f16aaba6cec02de677197193a041eab9be243aaaa3260'
assert (REV/'candidate/qpf-freeze.json').read_bytes() == (CAND/'qpf-freeze.json').read_bytes()
copy_relations = []
for row in af['bound_objects']:
    original = resolve(CAND, row['path'])
    if original.is_relative_to(CAND):
        copy = REV/'candidate'/original.relative_to(CAND)
        verify(copy, row, 'exact candidate snapshot member')
        assert copy.read_bytes() == original.read_bytes()
        copy_relations.append(dict(original=str(original), copy=str(copy), equal=True))
assert len(copy_relations) == 84
copy_set = sorted(str(p.relative_to(REV/'candidate')) for p in (REV/'candidate').rglob('*') if p.is_file())
author_set = sorted(str(p.relative_to(CAND)) for p in CAND.rglob('*') if p.is_file())
assert copy_set == author_set and len(copy_set) == 85

sc = read(REV/'source-object-coverage.json')
projection = read(REV/'scope-readback-projection.json')
assert projection['full_nonrecord_header'] == {k:v for k,v in sc.items() if k not in ('old_source_records','objects')}
assert len(sc['old_source_records']) == len(projection['source_records']) == 35
source_relations = []
for i, (s, p) in enumerate(zip(sc['old_source_records'], projection['source_records'])):
    expected = {k:v for k,v in s.items() if k not in ('identity','exact_preparation_copy','own_frozen_preparation_scope')}
    expected.update(full_record_pointer=f'/old_source_records/{i}',
                    own_preparation_scope_pointer=s['own_frozen_preparation_scope']['json_pointer'])
    assert p == expected
    prior = pointer(read(s['own_frozen_preparation_scope']['path']), s['own_frozen_preparation_scope']['json_pointer'])
    assert prior['identity'] == s['identity']
    assert prior['retained_copy'] == s['exact_preparation_copy']
    assert prior['category'] == s['prior_category']
    assert prior['current_whole_body_read'] == s['whole_body_read_in_preparation']
    assert prior['earlier_personal_whole_body_read'] == s['whole_body_read_personally_before_preparation']
    assert prior['roles_and_vote_scope'] == s['roles_and_vote_scope']
    a = REV/'candidate'/s['candidate_relative_path']
    verify(a, s['identity'], 'source semantic record current copy')
    verify(s['exact_preparation_copy'], s['identity'], 'source semantic record prior copy')
    assert a.read_bytes() == Path(s['exact_preparation_copy']).read_bytes()
    source_relations.append(dict(index=i+1, candidate_copy=str(a), prior_copy=s['exact_preparation_copy'],
                                 exact_projection_and_prior_scope=True))

assert len(sc['objects']) == len(projection['object_records']) == 110
for i, (obj, projected) in enumerate(zip(sc['objects'], projection['object_records'])):
    expected = {k:v for k,v in obj.items() if k not in ('identity','original_path','review_copy','author_residency','byte_check')}
    binding_path = af['bound_objects'][i]['path'] if i < 109 else 'qpf-freeze.json'
    expected.update(binding_path=binding_path, full_record_pointer=f'/objects/{i}')
    assert projected == expected
    verify(obj['original_path'], obj['identity'], 'object coverage original identity')
    if obj.get('review_copy'):
        verify(obj['review_copy'], obj['identity'], 'object coverage review copy')
        assert Path(obj['original_path']).read_bytes() == Path(obj['review_copy']).read_bytes()
    if i < 109:
        row = pointer(af, obj['candidate_binding_json_pointer'])
        assert resolve(CAND, row['path']) == Path(obj['original_path'])
        assert all(row[k] == obj['identity'][k] for k in FIELDS)

intake = read(REV/'candidate-intake.json')
assert len(intake['objects']) == 109 and len(intake['own_preparation_source_matches']) == 35
for row, bound in zip(intake['objects'], af['bound_objects']):
    assert row['author_record'] == bound
    verify(row['original_path'], row['actual'], 'review initial intake original')
    assert not row['differences']
    if row.get('review_copy'):
        assert Path(row['original_path']).read_bytes() == Path(row['review_copy']).read_bytes()
for row in intake['own_preparation_source_matches']:
    verify(row['own_preparation_copy'], row['identity'], 'intake prior copy')
    verify(row['candidate_copy'], row['identity'], 'intake current copy')
    assert Path(row['own_preparation_copy']).read_bytes() == Path(row['candidate_copy']).read_bytes()

direct = read(REV/'direct-source-verification.json')
assert len(direct['saved_GET_body_checks']) == 20
for row in direct['saved_GET_body_checks']:
    copy = REV/'candidate'/row['copy']
    actual = verify(copy, row['identity'], 'direct saved source copy')
    response = read(REV/'candidate'/row['evidence'])
    payload = response['structuredContent']
    assert not response.get('isError')
    assert payload['content'].encode('utf-8') == copy.read_bytes()
    assert payload['sha'] == row['returned_blob'] == actual['git_blob']
assert len(direct['old_direct_member_checks']) == 19
for row in direct['old_direct_member_checks']:
    freeze = Path(row['authority_freeze'])
    actual_member = member_for(freeze, row['original'])
    assert actual_member == row['actual_member']
    verify(row['original'], actual_member, 'direct old authority member')
    copy = REV/'candidate'/row['copy']
    verify(copy, row['identity'], 'direct old copy')
    assert Path(row['original']).read_bytes() == copy.read_bytes()
for row in direct['authority_identity_checks']:
    verify(row['path'], row['identity'], 'direct old authority identity')
assert len(direct['authority_identity_checks']) == 5

final = read(REV/'final-state-verification.json')
assert len(final['author_relation_records']) == 109
for i, row in enumerate(final['author_relation_records']):
    assert row['index'] == i+1
    assert row['author_binding_pointer'] == f'/bound_objects/{i}'
    assert Path(row['original_path']) == resolve(CAND, af['bound_objects'][i]['path'])
    assert row['identity_equal']
for row in final['direct_own_preparation_members']:
    verify(row['path'], row['identity'], 'review direct old preparation anchor')
    verify(row['path'], member_for(pf, row['path']), 'review anchor exact frozen member')
assert len(final['direct_own_preparation_members']) == 7

wpv = read(REV/'wpv-locator-verification.json')
verify(wpv['original_path'], wpv['identity'], 'WPV source manifest identity')
original = read(wpv['original_path'])
for row in wpv['selected_records']:
    selected = pointer(original, row['original_json_pointer'])
    assert {k:selected[k] for k in row['selected_fields']} == row['selected_fields']
assert len(wpv['selected_records']) == 14

coverage = read(REV/'formula-and-request-coverage.json')
main_path = CAND/af['main']['path']
main_lines = main_path.read_text().splitlines()
request_lines = (CAND/'complete-independent-review-request.md').read_text().splitlines()
report_lines = (REV/'complete-independent-review.md').read_text().splitlines()
tags = re.findall(r'\\tag\{(QPF[0-9]+)\}', main_path.read_text())
assert tags == af['main_tags'] == [r['tag'] for r in coverage['formulas']] and len(tags) == 33
for row in coverage['formulas']:
    assert '\\tag{'+row['tag']+'}' in main_lines[row['tag_LF']-1]
    lo, hi = row['display_LF']
    assert 1 <= lo <= row['tag_LF'] <= hi <= len(main_lines)
    lo, hi = row['review_report_LF']
    assert 1 <= lo <= hi <= len(report_lines)
    assert not row['required_change'] and not row['reviewer_repair']
next_line = 1
for row in coverage['continuous_text_blocks']:
    lo, hi = row['main_LF']
    assert lo == next_line and hi >= lo and row['complete_read']
    next_line = hi+1
assert next_line == 372 and len(coverage['continuous_text_blocks']) == 22
for index, row in enumerate(coverage['request_groups']):
    assert row['group'] == index+1
    assert row['verbatim_request'] in request_lines[row['request_LF']-1]
assert len(coverage['request_groups']) == 10

data = dict(kind='Root actual direct reception of complete QPF independent review', actor='/root',
    started_utc=started, verified_utc=datetime.now(timezone.utc).isoformat(),
    review=review_result, author=author_result, candidate_copy_relations=copy_relations,
    source_scope_relations=source_relations, exact_semantic_projection=dict(sources=35, objects=110),
    original_review_intake_relations=109, original_review_intake_source_pairs=35,
    saved_GET_body_relations=20, old_direct_members=19, old_authority_identities=5,
    selected_old_preparation_members=7, old_preparation_freeze=identity(pf),
    WPV_selected_locator_projections=14, formula_tags=tags, continuous_text_blocks=22,
    complete_original_request_groups=10, metadata_checks=checks, differences=[],
    scope='Direct bindings, exact snapshots, actual source and semantic-projection equality. No whole ancestor rerun or inferred body reading.',
    root_new_mathematical_proofs=0, root_independent_QPF_votes=0,
    received_helpers_executed_imported_sourced=0, mathematical_programs=0,
    original_problem='OPEN')
path = OUT/'review-verification.json'
assert not path.exists()
path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(dict(path=str(path), identity=identity(path), verified_utc=data['verified_utc'],
    review=[136,103], author=[109,85], exact_snapshot_members=84, source_records=35,
    semantic_objects=110, saved_GET=20, old_members=19, authorities=5, old_prep_anchors=7,
    WPV_projections=14, formulas=33, prose_blocks=22, requests=10, differences=0)))
