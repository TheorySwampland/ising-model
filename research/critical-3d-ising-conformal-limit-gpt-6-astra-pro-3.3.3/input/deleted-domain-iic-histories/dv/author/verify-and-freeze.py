from pathlib import Path
import hashlib,json,datetime
B=Path('/workspace/scratch/028fc82c1e64')
P=B/'deleted-domain-vacuum-followup'
def ident(p):
 b=p.read_bytes()
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
prep=P/'source-preparation'
assert ident(prep/'freeze.json')['sha256']=='73e68f0a1cf6ce2b66d2de49c709ec5e6025906fbeb66128524642712a1bb229'
for r in json.loads((prep/'freeze.json').read_text())['objects']:
 for k,v in ident(prep/r['path']).items(): assert r[k]==v,(r['path'],k)
cache=B/'external-primary-cache/deleted-domain-vacuum'
rows=[{'cache_path':str(q),'kind':'complete web tool response, not original PDF binary',**ident(q)} for q in sorted(cache.glob('*.json'))]
assert len(rows)==6
(P/'external-cache-identities.json').write_text(json.dumps({'package_external':True,'objects':rows,'primary_scope_file':'primary-reading-scope.md','whole_paper_cache_copied_to_packet':False},indent=2)+'\n')
main=P/'boundary-pinning-and-deleted-domain-vacuum-finiteness.md'
assert ident(main)['CR']==0
objects=[{'path':str(q.relative_to(P)),**ident(q)} for q in sorted(P.rglob('*')) if q.is_file() and q!=P/'freeze.json']
out={'unit':'Ising 3.3.3','version':'DV-v1','author':'foundation_audit','status':'awaiting complete independent review','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'math_programs':0,'received_helpers':0,'self_written_uv_metadata_runs':2,'bound_count':len(objects),'total_files':len(objects)+1,'original_prep_files_reverified':15,'objects':objects}
(P/'freeze.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'main':ident(main),'freeze':ident(P/'freeze.json'),'total_files':len(objects)+1,'bound_count':len(objects)},indent=2))
