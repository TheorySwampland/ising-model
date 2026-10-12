"""Self-written exact-byte join to this actor's prior frozen reading evidence only."""
import datetime
import hashlib
import json
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit')
P = BASE/'pcr-review-preparation'
FIELDS = ('bytes','LF','CR','final_LF','sha256','git_blob')


def identity(path):
    b=Path(path).read_bytes(); b.decode('utf-8')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())


anchors = {
    'pgr':('pgr-review/review-freeze.json','pgr-review/source-and-object-coverage.json'),
    'fcc':('fcc-review/review-freeze.json','fcc-review/source-reading-and-scope.md'),
    'rpf':('rpf-review/review-freeze.json','rpf-review/source-reading-and-scope.md'),
    'wpv':('wpv-review/review-freeze.json','wpv-review/source-reading-and-scope.md'),
    'acw':('acw-review-author-acceptance/acceptance-freeze.json','acw-review-author-acceptance/reading-and-execution.md'),
}
maps={}; anchor_records=[]
for key,(freeze_name,scope_name) in anchors.items():
    freeze=BASE/freeze_name; scope=BASE/scope_name
    data=json.loads(freeze.read_text())
    array=next(k for k in ('bound_objects','bound_files','files') if k in data)
    rows=[]
    for row in data[array]:
        file=Path(row['path'])
        if not file.is_absolute(): file=freeze.parent/file
        value=row['identity'] if 'identity' in row else {k:row[k] for k in FIELDS}
        rows.append((file.resolve(),value,row))
    scope_value=identity(scope)
    assert any(path==scope.resolve() and value==scope_value for path,value,_ in rows)
    maps[key]=rows
    anchor_records.append(dict(key=key,freeze_path=str(freeze),freeze_identity=identity(freeze),
                               member_array=array,scope_path=str(scope),scope_identity=scope_value,
                               current_scope='Raw freeze identity, exact relevant member rows and same-person scope-file binding; no entire old package replay',
                               deep_old_binding_set_rechecked=False))

locator=json.loads((P/'received-old-source-locators.json').read_text())
records=[]
for row in locator['objects']:
    label=row['label']
    if label.startswith('QPF '): continue
    if label.startswith('FCC'): key='fcc'
    elif label.startswith('RPF'): key='rpf'
    elif label.startswith('WPV'): key='wpv'
    elif label.startswith('ACW'): key='acw'
    else:key='pgr'
    candidates=[x for x in maps[key] if x[1]['sha256']==row['sha256']]
    assert candidates, label
    previous_path,expected,binding=candidates[0]
    current=identity(row['path']); old=identity(previous_path)
    assert current==old==expected=={k:row[k] for k in FIELDS}
    role=('Sole author of ACW main; complete personal review140 reception and author acceptance, no independent ACW vote'
          if key=='acw' else
          'Same actor complete nonauthor reviewer of this earlier main/review'
          if key in ('fcc','rpf','wpv') else
          'Same actor prior complete source reading explicitly recorded in frozen PGR preparation and full review')
    records.append(dict(label=label,offered_path=row['path'],identity=current,
                        own_previous_exact_path=str(previous_path),own_freeze=str(BASE/anchors[key][0]),
                        own_scope_file=str(BASE/anchors[key][1]),exact_prior_binding=binding,
                        own_actual_role=role,same_person_previous_complete_body_read=True,
                        current_new_full_body_reread=False,other_actor_reading_inherited=False,
                        new_ancestor_review_votes=0,byte_or_relation_differences={}))
assert len(records)==16
result=dict(actor='/root/main_frontier_audit',verified_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            kind='Exact same-person old full-reading join for PCR source preparation',
            reuse_records=records,own_anchor_records=anchor_records,
            personally_complete_reused_objects=16,own_freeze_identities=5,own_scope_file_bindings=5,
            new_QPF_complete_body_objects_separately_recorded=3,
            identity_differences=0,member_differences=0,deep_ancestor_replay=False,
            other_actor_reading_or_checks_inherited=False,new_PCR_review_votes=0,
            PCR_new_main_formulas_request_formation_freeze_read=False,received_helpers_executed_imported_sourced=0,
            mathematical_programs=0,old_frozen_remote_peer_writes=0)
with (P/'own-reuse-verification.json').open('x') as handle:
    handle.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('reuse_records','own_anchor_records')},ensure_ascii=False))
for row in records:print(json.dumps({k:v for k,v in row.items() if k!='exact_prior_binding'},ensure_ascii=False))
for row in anchor_records: print(json.dumps(row,ensure_ascii=False))
