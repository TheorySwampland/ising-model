from pathlib import Path
import hashlib, json

root=Path('/workspace/scratch/028fc82c1e64/iic-macroscopic-overlap-followup')
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),lf=b.count(b'\n'),cr=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
prep=root/'source-preparation'
assert ident(prep/'freeze.json')['sha256']=='ebade4c311bbce605bd670fc710c73c0ea12c83748019321efb11dbace0e24e7'
for o in json.loads((prep/'freeze.json').read_text())['objects']:
    assert ident(prep/o['path'])=={k:o[k] for k in ('bytes','lf','cr','sha256','git_blob')},o['path']
main=root/'gaussian-mixed-local-iic-meeting.md'
s=main.read_text()
assert s.count(r'\(')==s.count(r'\)')
assert s.count(r'\[')==s.count(r'\]')
assert ident(main)['cr']==0
assert all(fr'\tag{{LM{k}}}' in s for k in range(1,18))
objects=[dict(path=str(p.relative_to(root)),**ident(p)) for p in sorted(root.rglob('*')) if p.is_file() and p!=root/'freeze.json']
record=dict(version='LM-v1',author='transport_review',status='awaiting complete nonauthor review',mathematical_programs=0,received_helpers=0,new_remote_or_primary_requests=0,self_written_metadata_or_editing_successes=3,objects=objects)
assert not (root/'freeze.json').exists()
(root/'freeze.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(files=len(objects)+1,main=ident(main),freeze=ident(root/'freeze.json')),indent=2))
