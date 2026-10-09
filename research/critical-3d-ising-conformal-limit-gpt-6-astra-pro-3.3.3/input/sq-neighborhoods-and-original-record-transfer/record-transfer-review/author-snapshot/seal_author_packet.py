from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
assert not (D/'freeze.json').exists()
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
P=D/'source-preparation'
fr=json.loads((P/'freeze.json').read_text())
assert ident(P/'freeze.json')['sha256']=='a9b69072145afbaba7a42abc408fce6859b23a138a583ac18edb780968a79542'
expected={r['path'] for r in fr['files']}|{'freeze.json'}
actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}
assert expected==actual
for r in fr['files']:
 assert all(ident(P/r['path'])[k]==r[k] for k in ('bytes','LF','CR','sha256','git_blob')),r['path']
ledger=json.loads((P/'sources-and-reading.json').read_text())
for r in ledger['sources']+ledger['bindings']:
 assert ident(Path(r['source_path']))==ident(P/r['copy_path']),r['source_path']
check=dict(candidate='IRI-v1',status='author frozen; full nonauthor review pending',source_preparation_objects=len(actual),
 unchanged_source_preparation=True,original_source_and_binding_copies_unchanged=True,
 main=ident(D/'whole-record-gaussian-scale-transfer.md'),review_request=ident(D/'review-request.md'),
 execution=dict(math_programs=0,received_helpers=0,new_GET=0,new_primary=0,author_packet_uv_metadata_success=1,author_packet_uv_metadata_failure=0,
 source_preparation_uv_metadata_success=1),new_ancestor_review_votes=0)
(D/'author-identity-check.json').write_text(json.dumps(check,ensure_ascii=False,indent=2)+'\n')
files=[dict(path=str(p.relative_to(D)),**ident(p)) for p in sorted(D.rglob('*')) if p.is_file()]
(D/'freeze.json').write_text(json.dumps(dict(candidate='IRI-v1',status='author frozen; full nonauthor review pending',bound_count=len(files),files=files),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(total_files=len(files)+1,bound=len(files),main=ident(D/'whole-record-gaussian-scale-transfer.md'),freeze=ident(D/'freeze.json')),ensure_ascii=False))
