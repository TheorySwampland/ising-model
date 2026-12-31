from pathlib import Path
import hashlib,json
O=Path('/workspace/scratch/028fc82c1e64/sq-selected-scale-interface-followup')
assert not (O/'freeze.json').exists()
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
old=[]
for folder,pin in [('source-preparation','a399f379835091817a9f044691223d0140513c6f0881a2e6fe837a546a4a60c0'),('source-supplement','e7748dfcd489901e8516c68fd117dc3511384372d639129abf56bd02f9837559')]:
 f=O/folder/'freeze.json';assert ident(f)['sha256']==pin
 rec=json.loads(f.read_text())
 for x in rec['objects']:
  p=f.parent/x['path'];d=ident(p)
  assert all(d[k]==x[k] for k in d),str(p)
 old.append(dict(folder=folder,freeze=ident(f),bound=len(rec['objects']),unchanged=True))
(O/'source-and-scope-summary.json').write_text(json.dumps(dict(old_packets=old,fresh_old_source_unique_LF=3453,retained_disjoint_LF=827,additional_reads='Repeated SIE24-38/SUI5-9/SNC17 checks overlap earlier fresh scopes and add no distinct lines.',unread='GW521-649; primary papers named by descendants; SRP and unhanded candidates',fixed_remote_source_scope='Two exact old SD files only; no current full-tree acquisition',main='original-sq-neighborhoods-and-existing-record-scales.md'),indent=2)+'\n')
(O/'execution-ledger.json').write_text(json.dumps(dict(mathematical_programs=0,received_helpers=0,self_written_uv_metadata_successes=3,self_written_uv_metadata_failures=0,readonly_fixed_file_GET_successes=2,readonly_fixed_file_GET_failures=0,external_primary_requests=0,local_navigation_failures=['rg reported the new not-yet-created directory absent before creation','rg reported a cached original-component-riesz-capacity.md path absent; no body or identity credited'],returned_content='All source reads used complete or explicitly selected untruncated text. Patch-copied SD sources were regenerated from exact structured response content before the supplemental freeze.',repo_remote_old_packet_mutations=0,analytic_self_check='SQE1-12/prose/limits checked analytically by author; not an independent review'),indent=2)+'\n')
files=sorted(p for p in O.rglob('*') if p.is_file())
objs=[dict(path=str(p.relative_to(O)),**ident(p)) for p in files]
(O/'freeze.json').write_text(json.dumps(dict(status='SQE-v1 unreviewed author candidate',original_goal='OPEN',objects=objs),indent=2)+'\n')
print(json.dumps(dict(files=len(objs)+1,bound=len(objs),main=ident(O/'original-sq-neighborhoods-and-existing-record-scales.md'),freeze=ident(O/'freeze.json')),indent=2))
