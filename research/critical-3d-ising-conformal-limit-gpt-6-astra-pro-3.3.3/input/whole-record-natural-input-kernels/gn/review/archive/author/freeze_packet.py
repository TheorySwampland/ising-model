from pathlib import Path
import hashlib,json

root=Path(__file__).parent
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
prep=root/'source-preparation'
assert ident(prep/'freeze.json')['sha256']=='ca4bfca84d448010cf1b3eba5a190e2b951114efbf8152eaa959240ed4091d4c'
pf=json.loads((prep/'freeze.json').read_text())
for row in pf['objects']:
    got=ident(prep/row['path'])
    assert all(got[k]==row[k] for k in got),row['path']
assert len([p for p in prep.rglob('*') if p.is_file()])==30
for row in json.loads((prep/'source-identities.json').read_text())['sources']:
    assert ident(Path(row['original']))['sha256']==row['sha256'],row['key']
main=root/'general-mark-overlap-and-gaussian-record-approximation.md'
assert ident(main)['CR']==0
txt=main.read_text()
for i in range(1,20):
    assert txt.count('\\tag{GN'+str(i)+'}')==1,i
assert not (root/'freeze.json').exists()
objects=[dict(path=str(p.relative_to(root)),**ident(p)) for p in sorted(root.rglob('*')) if p.is_file()]
freeze=dict(status='GN-v1 author freeze; awaiting complete independent nonauthor review',unit='Ising 3.3.3',original_problem='OPEN',mathematics_programs=0,received_helper_executions=0,metadata_runs=2,metadata_failures=0,new_remote_gets=0,new_review_votes=0,fresh_source_LF=924,retained_source_LF=1862,bound_count=len(objects),total_files=len(objects)+1,objects=objects)
(root/'freeze.json').write_text(json.dumps(freeze,indent=2)+'\n')
print(json.dumps(dict(main=ident(main),freeze=ident(root/'freeze.json'),bound_count=len(objects),total_files=len(objects)+1,old_preparation_unchanged=True)))
