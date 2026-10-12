"""Reviewer-written readback projection and final direct metadata checks only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-review')
COPY = HERE / 'candidate'
PREP = HERE.parent / 'qpf-review-preparation'
FIELDS = ('bytes','LF','CR','final_LF','sha256','git_blob')

def ident(path):
    b=path.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def save(name,obj):
    with (HERE/name).open('x',encoding='utf-8') as f:
        json.dump(obj,f,ensure_ascii=False,indent=2)
        f.write('\n')

intake=json.loads((HERE/'candidate-intake.json').read_text())
coverage=json.loads((HERE/'source-object-coverage.json').read_text())
fcoverage=json.loads((HERE/'formula-and-request-coverage.json').read_text())
author_root=Path(intake['author_root'])
author_freeze=json.loads((COPY/'qpf-freeze.json').read_text())
assert ident(Path(intake['freeze']['path'])) == {k:intake['freeze'][k] for k in FIELDS}
assert (COPY/'qpf-freeze.json').read_bytes()==Path(intake['freeze']['path']).read_bytes()
assert len(intake['objects'])==len(author_freeze['bound_objects'])==109
assert len(coverage['objects'])==110
relations=[]
for n,(received,frozen,reviewed) in enumerate(zip(intake['objects'],author_freeze['bound_objects'],coverage['objects']),1):
    assert received['author_record']==frozen
    original=Path(received['original_path'])
    actual=ident(original)
    assert actual==received['actual']==reviewed['identity']=={k:frozen[k] for k in FIELDS}
    assert reviewed['index']==n and reviewed['original_path']==str(original)
    assert reviewed['review_copy']==received.get('review_copy')
    assert reviewed['author_residency']==frozen['residency']
    assert not received['differences']
    relation={'index':n,'author_binding_pointer':'/bound_objects/'+str(n-1),
              'original_path':str(original),'identity_equal':True}
    if frozen['residency']=='resident':
        assert Path(received['review_copy']).read_bytes()==original.read_bytes()
        relation['review_copy_equal']=True
    relations.append(relation)
assert coverage['objects'][-1]['identity']==ident(COPY/'qpf-freeze.json')
author_set=sorted(str(p.relative_to(author_root)) for p in author_root.rglob('*') if p.is_file())
copy_set=sorted(str(p.relative_to(COPY)) for p in COPY.rglob('*') if p.is_file())
assert author_set==copy_set==sorted(author_freeze['resident_files_including_freeze'])

prep_freeze_path=PREP/'preparation-freeze.json'
prep_freeze=json.loads(prep_freeze_path.read_text())
assert ident(prep_freeze_path)['sha256']=='389137f40ac50797595f16aaba6cec02de677197193a041eab9be243aaaa3260'
anchors=['preparation.md','reading-notes.md','execution-and-contact.md','final-readback.md',
         'source-scope.json','prior-reading-projection.json','identity-verification.json']
anchor_checks=[]
for name in anchors:
    path=PREP/name
    rows=[r for r in prep_freeze['bound_objects'] if r['path']==str(path)]
    assert len(rows)==1
    actual=ident(path)
    assert all(actual[k]==rows[0][k] for k in FIELDS)
    anchor_checks.append(dict(path=str(path),identity=actual,direct_old_member_equal=True))
old_scope=json.loads((PREP/'source-scope.json').read_text())
assert len(old_scope['records'])==len(coverage['old_source_records'])==35
for source,old in zip(coverage['old_source_records'],old_scope['records']):
    assert source['index']==old['index']
    assert source['identity']==old['identity']==ident(COPY/source['candidate_relative_path'])
    assert source['exact_preparation_copy']==old['retained_copy']
    assert source['own_frozen_preparation_scope']['json_pointer']=='/records/'+str(old['index']-1)
    assert source['prior_category']==old['category']
    assert source['roles_and_vote_scope']==old['roles_and_vote_scope']
    assert source['whole_body_read_in_preparation']==old['current_whole_body_read']
    assert source['whole_body_read_personally_before_preparation']==old['earlier_personal_whole_body_read']
assert all(r['reading_status_at_intake']=='identity only; semantic coverage to follow' for r in intake['objects'])
assert intake['bound_count']==109 and intake['resident_bound']==84 and intake['external_bound']==25
assert len(intake['own_preparation_source_matches'])==35
for row in intake['own_preparation_source_matches']:
    assert Path(row['own_preparation_copy']).read_bytes()==Path(row['candidate_copy']).read_bytes()
    assert ident(Path(row['candidate_copy']))==row['identity']

source_projection=[]
for source in coverage['old_source_records']:
    row={k:v for k,v in source.items() if k not in {'identity','exact_preparation_copy','own_frozen_preparation_scope'}}
    row['full_record_pointer']='/old_source_records/'+str(source['index']-1)
    row['own_preparation_scope_pointer']=source['own_frozen_preparation_scope']['json_pointer']
    source_projection.append(row)
object_projection=[]
for obj in coverage['objects']:
    row={k:v for k,v in obj.items() if k not in {'identity','original_path','review_copy','author_residency','byte_check'}}
    if obj['index']<=109:
        frozen=author_freeze['bound_objects'][obj['index']-1]
        row['binding_path']=frozen['path']
    else:
        row['binding_path']='qpf-freeze.json'
    row['full_record_pointer']='/objects/'+str(obj['index']-1)
    object_projection.append(row)
header={k:v for k,v in coverage.items() if k not in {'old_source_records','objects'}}
now=datetime.now(timezone.utc).isoformat()
projection=dict(
    recorded_utc=now, source_file='source-object-coverage.json',
    purpose='Read every nonduplicate semantic field of 35 old-source and 110 candidate-object records. Identity/path fields omitted only where exact equality to already fully read author freeze/intake/old source records is independently checked here.',
    exact_omissions=dict(
        old_source_records=['identity','exact_preparation_copy','own_frozen_preparation_scope'],
        objects=['identity','original_path','review_copy','author_residency','byte_check'],
        identity_and_path_reading='All candidate freeze bindings were previously read fully; direct-source-verification was read in full. The equality checks above bind each omitted identity/path to those original records. The constant byte-check statement is represented by zero differences.'),
    full_nonrecord_header=header,
    source_records=source_projection, object_records=object_projection,
    projection_exact=True, source_record_count=35, object_record_count=110,
    semantic_readback_completed_at_creation=False)
save('scope-readback-projection.json',projection)
save('final-state-verification.json',dict(
    checked_utc=now, checker='Reviewer-written prepare_final_readback.py via uv run --no-project python',
    execution_ordinal=4, mathematical_programs=0, received_helper_execution_import_source=0,
    source_coverage=dict(path=str(HERE/'source-object-coverage.json'),**ident(HERE/'source-object-coverage.json')),
    author_freeze=dict(path=intake['freeze']['path'],**ident(Path(intake['freeze']['path']))),
    author_bound_rechecks=len(relations),resident_original_copy_rechecks=84,
    exact_author_and_copy_file_set=85, author_relation_records=relations,
    direct_own_preparation_members=anchor_checks,
    own_preparation_freeze=dict(path=str(prep_freeze_path),**ident(prep_freeze_path)),
    own_preparation_source_relations=35, own_intake_source_copy_relations=35,
    candidate_intake_reading_scope='Its opening/header and all author-bound identity fields are covered by the full author freeze, this exact member equality, the complete direct-source report and the semantic object projection. The 3106 raw LF are not claimed as a new complete line-by-line display.',
    coverage=dict(formula_tags=len(fcoverage['formulas']),continuous_blocks=len(fcoverage['continuous_text_blocks']),
                  requests=len(fcoverage['request_groups']),all_main_LF=371),
    projection_omitted_fields_equal=True,differences=[],
    prior_records_unchanged=True,author_or_source_objects_modified=0,
    future_steps='Read all new semantic projection fields and final own records; only afterward create the review freeze. This output does not pre-record those reads or freezing success.'))
print(json.dumps(dict(checked_utc=now,execution_ordinal=4,author_bound=109,resident_copies=84,
                      resident_file_set=85,own_preparation_direct_members=7,own_preparation_sources=35,
                      intake_source_copies=35,source_projection_records=35,object_projection_records=110,
                      differences=0,mathematical_programs=0),ensure_ascii=False))
