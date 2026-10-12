"""Final review freeze, independently written here; metadata only, no received imports."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-review')
COPY=HERE/'candidate'
PREP=HERE.parent/'qpf-review-preparation'
DEST=HERE/'review-freeze.json'
FIELDS=('bytes','LF','CR','final_LF','sha256','git_blob')
assert not DEST.exists()

def ident(path):
    b=path.read_bytes()
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

intake=json.loads((HERE/'candidate-intake.json').read_text())
objects=json.loads((HERE/'source-object-coverage.json').read_text())
formulas=json.loads((HERE/'formula-and-request-coverage.json').read_text())
projection=json.loads((HERE/'scope-readback-projection.json').read_text())
lastcheck=json.loads((HERE/'final-state-verification.json').read_text())
assert len(formulas['formulas'])==33 and len(formulas['request_groups'])==10
assert len(formulas['continuous_text_blocks'])==22
assert len(objects['objects'])==110 and len(objects['old_source_records'])==35
assert len(projection['source_records'])==35 and len(projection['object_records'])==110
assert ident(HERE/'source-object-coverage.json')=={k:lastcheck['source_coverage'][k] for k in FIELDS}
assert 'PASS within the manuscript' in (HERE/'complete-independent-review.md').read_text()
assert ident(HERE/'complete-independent-review.md')['LF']==185
assert 'three recovered display clips' in (HERE/'final-readback.md').read_text()

author_freeze_path=Path(intake['freeze']['path'])
author_freeze=json.loads(author_freeze_path.read_text())
assert ident(author_freeze_path)=={k:intake['freeze'][k] for k in FIELDS}
assert author_freeze_path.read_bytes()==(COPY/'qpf-freeze.json').read_bytes()
for row in intake['objects']:
    assert ident(Path(row['original_path']))==row['actual']
    if row['author_record']['residency']=='resident':
        assert Path(row['review_copy']).read_bytes()==Path(row['original_path']).read_bytes()
actual_author_set=sorted(str(p.relative_to(author_freeze_path.parent)) for p in author_freeze_path.parent.rglob('*') if p.is_file())
actual_copy_set=sorted(str(p.relative_to(COPY)) for p in COPY.rglob('*') if p.is_file())
assert actual_author_set==actual_copy_set==sorted(author_freeze['resident_files_including_freeze'])
assert len(actual_copy_set)==85

coverage_by_copy={r['review_copy']:r for r in objects['objects'] if r['review_copy']}
coverage_by_original={r['original_path']:r for r in objects['objects']}
bindings=[]
residents=sorted(p for p in HERE.rglob('*') if p.is_file())
for path in residents:
    if str(path) in coverage_by_copy:
        r=coverage_by_copy[str(path)]
        scope='Exact author snapshot; actual semantic scope in source-object-coverage.json /objects/'+str(r['index']-1)
        kind='retained-QPF-author-object'
    elif path.suffix=='.py':
        scope='Self-written metadata code only; execution and text-authorship scope in execution-and-contact.md and final-readback.md.'
        kind='reviewer-written-metadata-helper'
    elif path.name=='candidate-intake.json':
        scope='Direct metadata record; semantic readback by exact identity equalities and all object records, not a new raw 3106-LF display.'
        kind='reviewer-intake-metadata'
    elif path.name=='source-object-coverage.json':
        scope='All 35 source and 110 object semantic records read through exact full projection; repeated identity/path fields independently equal.'
        kind='reviewer-complete-object-scope'
    else:
        scope='Reviewer complete text or metadata; actual full ranges and any recovery in final-readback.md.'
        kind='reviewer-record'
    bindings.append(dict(path=str(path),residency='resident',kind=kind,**ident(path),semantic_scope=scope))

external=[Path(r['original_path']) for r in intake['objects'] if r['author_record']['residency']=='external']
external.append(author_freeze_path)
prep_names=['preparation.md','reading-notes.md','execution-and-contact.md','final-readback.md',
            'source-scope.json','prior-reading-projection.json','identity-verification.json','preparation-freeze.json']
external.extend(PREP/name for name in prep_names)
assert len(external)==len(set(external))==34
for path in sorted(external):
    if path.parent==PREP:
        scope='Exact earlier personal preparation anchor; complete reading occurred at its recorded stage. Only direct identity/member rechecks here.'
        kind='own-frozen-preparation-anchor'
    elif str(path)==str(author_freeze_path):
        scope='Complete author freeze read and pinned; its 84 resident members are retained exactly and its 25 external members bound here.'
        kind='original-QPF-freeze'
    else:
        r=coverage_by_original[str(path)]
        scope='Original external source object; bounded actual scope in source-object-coverage.json /objects/'+str(r['index']-1)
        kind='original-QPF-external-source'
    bindings.append(dict(path=str(path),residency='external',kind=kind,**ident(path),semantic_scope=scope))
assert len({r['path'] for r in bindings})==len(bindings)
for row in bindings:
    assert ident(Path(row['path']))=={k:row[k] for k in FIELDS}

frozen_utc=datetime.now(timezone.utc).isoformat()
manifest=dict(
    candidate='QPF-v1',kind='Complete independent nonauthor QPF review freeze',reviewer='/root/source_response_route',
    frozen_utc=frozen_utc,proof_author='/root/selected_spin_route',
    root_role='Direction, reception and unique publisher; no QPF proof or independent vote',
    verdict='PASS within stated scope',new_independent_QPF_votes=1,
    required_changes=0,blockers=0,unresolved_mathematical_objections=0,reviewer_repairs=0,
    nonblocking_notes=['N1: immediate FCC source credit retains its own earlier MPC ancestry; no requested change.'],
    original_problem='OPEN',author_acceptance_at_freeze='Not yet received',root_review_reception_at_freeze='Not yet performed or claimed',
    main_review=dict(path=str(HERE/'complete-independent-review.md'),**ident(HERE/'complete-independent-review.md')),
    reviewed_candidate_main=dict(path=str(COPY/'actual-q-prefix-feedback-and-whole-pool-localization.md'),
                                 **ident(COPY/'actual-q-prefix-feedback-and-whole-pool-localization.md')),
    reviewed_candidate_freeze=dict(path=str(author_freeze_path),**ident(author_freeze_path)),
    coverage=dict(main_LF=371,formula_tags=33,continuous_text_blocks=22,complete_request_groups=10,
                  candidate_objects_including_freeze=110,own_prior_source_records=35),
    source_check_scope=dict(saved_author_GET_bodies=20,old_direct_source_members=19,old_authority_identities=5,
                            relevant_tree_source_matches=20,selected_WPV_locator_records=14,
                            own_source_matches=35,whole_ancestor_packages_reverified=0),
    final_author_rechecks=dict(bound_objects=109,resident_original_copy_relations=84,resident_file_sets=85,differences=0),
    execution=dict(current_self_written_UV_metadata_ordinal=5,prior_completed_review_UV_invocations=4,
                   failed_UV_executions_before_freeze=0,mathematical_programs=0,received_helper_execution_import_source=0,
                   review_display_clips=3,fully_recovered_review_display_clips=3,
                   navigation_glob_mistakes=1,new_GETs=0,remote_writes=0,old_frozen_object_modifications=0),
    readback_scope='Final report, complete formulas/requests, exact 35-source/110-object semantic projection and every actual scope/execution record read. No raw whole reading or deep check is inferred from hashing.',
    own_preparation_freeze=dict(path=str(PREP/'preparation-freeze.json'),**ident(PREP/'preparation-freeze.json')),
    resident_bound_count=len(residents),external_bound_count=len(external),bound_object_count=len(bindings),
    resident_files_including_this_freeze=len(residents)+1,
    resident_relative_paths_including_freeze=sorted([str(p.relative_to(HERE)) for p in residents]+['review-freeze.json']),
    postwrite_check_policy='After writing, this self-written command reloads and independently recomputes every bound identity and the exact file set; its success and freeze identity are reported only by the actual tool output.',
    bound_objects=bindings)
with DEST.open('x',encoding='utf-8') as f:
    json.dump(manifest,f,ensure_ascii=False,indent=2)
    f.write('\n')
loaded=json.loads(DEST.read_text())
for row in loaded['bound_objects']:
    assert ident(Path(row['path']))=={k:row[k] for k in FIELDS}
current_files=sorted(str(p.relative_to(HERE)) for p in HERE.rglob('*') if p.is_file())
assert current_files==loaded['resident_relative_paths_including_freeze']
print(json.dumps(dict(frozen_utc=frozen_utc,freeze=dict(path=str(DEST),**ident(DEST)),
                      report=dict(path=str(HERE/'complete-independent-review.md'),**ident(HERE/'complete-independent-review.md')),
                      resident_bound=len(residents),external_bound=len(external),bound_count=len(bindings),
                      resident_files_including_freeze=len(current_files),postwrite_bound_rechecks=len(bindings),
                      postwrite_set_equal=True,differences=0,successful_review_UV_metadata_executions=5,
                      mathematical_programs=0,received_helper_execution_import_source=0,
                      verdict='PASS within stated scope',original_problem='OPEN'),ensure_ascii=False))
