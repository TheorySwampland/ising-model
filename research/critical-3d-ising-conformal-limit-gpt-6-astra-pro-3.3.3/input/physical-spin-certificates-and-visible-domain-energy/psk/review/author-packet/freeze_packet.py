from pathlib import Path
import hashlib,json

base=Path('/workspace/scratch/028fc82c1e64');root=Path(__file__).parent
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
prep=root/'source-preparation'
assert ident(prep/'freeze.json')['sha256']=='e5bdace7f448044b79682a3273ff8518ec3d46986dedb2b3b2bf9e16c8bd9ec6'
for row in json.loads((prep/'freeze.json').read_text())['objects']:
    got=ident(prep/row['path']);assert all(got[k]==row[k] for k in got),row['path']
assert len([p for p in prep.rglob('*') if p.is_file()])==28
for row in json.loads((prep/'source-identities.json').read_text())['sources']:
    assert ident(Path(row['original']))['sha256']==row['sha256'],row['key']
anc=base/'averaged-transport-application/sources/source-cluster-collision.md'
pin=ident(anc);assert pin['sha256']=='fc82269109b330b5b5397cbc8716d38c8ce81160a3db650a066e125abeb6f628'
(root/'ancillary-reading.json').write_text(json.dumps(dict(path=str(anc),fresh=[[1,100]],adopted_as_premise=False,reason='examined and abandoned unnecessary current-connection route; main uses physical conditional-sign identity',**pin),indent=2)+'\n')
main=root/'physical-spin-parity-and-whole-record-approximation.md';txt=main.read_text()
assert ident(main)['CR']==0
for i in range(1,15):assert txt.count('\\tag{PSK'+str(i)+'}')==1,i
assert not (root/'freeze.json').exists()
objects=[dict(path=str(p.relative_to(root)),**ident(p)) for p in sorted(root.rglob('*')) if p.is_file()]
(root/'freeze.json').write_text(json.dumps(dict(status='PSK-v1 author frozen, awaiting complete nonauthor review',unit='Ising 3.3.3',original_problem='OPEN',math_programs=0,received_helpers=0,new_GETs=0,metadata_runs=2,metadata_failures=0,navigation_failures=1,fresh_source_LF=318,retained_source_LF=2801,new_review_votes=0,bound_count=len(objects),total_files=len(objects)+1,objects=objects),indent=2)+'\n')
print(json.dumps(dict(main=ident(main),freeze=ident(root/'freeze.json'),bound_count=len(objects),total_files=len(objects)+1,old_preparation_unchanged=True)))
