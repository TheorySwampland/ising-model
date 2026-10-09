"""Freeze exact new author packet; identity and file-structure operations only."""
from pathlib import Path
import hashlib, json

OUT=Path('/workspace/scratch/028fc82c1e64/core-tail-followup')
def ident(p):
    b=p.read_bytes()
    return {'path':str(p.relative_to(OUT)),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,obj):
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not (OUT/'freeze.json').exists(), 'Do not overwrite a frozen packet'
manifest=json.loads((OUT/'sources-and-scope.json').read_text())
for rec in manifest['objects']:
    p=OUT/rec['packet_path']; got=ident(p)
    for key in ('bytes','LF','CR','sha256','git_blob'):
        assert got[key]==rec[key], (p,key)
    original=rec['original_local_path']
    if not original.startswith('https:'):
        assert p.read_bytes()==Path(original).read_bytes(), original
for sub, records in [('own108-intake',manifest['own108_objects']),('p39-intake',manifest['p39_context_objects'])]:
    for rec in records:
        got=ident(OUT/sub/rec['packet_path'])
        for key in ('bytes','LF','CR','sha256','git_blob'):
            assert got[key]==rec[key],(sub,key)
    objects=[]
    for p in sorted((OUT/sub).rglob('*')):
        if p.is_file():
            rr=ident(p);rr['path']=str(p.relative_to(OUT/sub));objects.append(rr)
    dump(OUT/sub/'freeze.json',{'schema':'OQ-bounded-intake-freeze-v1','scope':sub,'new_review_votes':0,'mathematical_executions':0,'objects':objects})
main=OUT/'original-query-occupation-and-polynomial-core-cost.md'
assert ident(main)['CR']==0
ledger=json.loads((OUT/'author-execution-ledger.json').read_text())
ledger['final_freeze_identity_execution']={'command':'uv run --no-project python core-tail-followup/freeze_metadata.py','execution_number_for_this_script':1,'source_identity_assertions':'PASS','mathematical_checks':0}
dump(OUT/'author-execution-ledger.json',ledger)
objects=[ident(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p!=OUT/'freeze.json']
freeze={'schema':'OQ-author-freeze-v1','status':'AUTHOR_FROZEN_REQUIRES_COMPLETE_NONAUTHOR_REVIEW','unit':'Ising 3.3.3','author':'/root/transport_review',
 'main':ident(main),'object_count_excluding_this_freeze':len(objects),'mathematical_programs':0,'new_independent_review_votes':0,
 'old_objects_modified':False,'repository_or_remote_mutations':False,'objects':objects}
dump(OUT/'freeze.json',freeze)
print(json.dumps({'main':ident(main),'freeze':ident(OUT/'freeze.json'),'total_files':len(objects)+1,'bound_objects':len(objects),'math_executions':0},ensure_ascii=False))
