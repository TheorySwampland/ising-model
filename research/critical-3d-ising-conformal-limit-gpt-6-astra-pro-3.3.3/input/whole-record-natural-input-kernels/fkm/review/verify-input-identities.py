from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
def h(p):
 b=p.read_bytes();return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
checks=[]
for key,folder,expected in [('author','fixed-mark-natural-kernel-followup','999c43b7cbf92158c93628a539b4978dff0f3fb96c748b3bf267a106a4ae20ab'),('independent-preparation','fixed-mark-natural-kernel-review/source-preparation','8d71cecb947a21b49f2ba8c4d738034a4e1583fbd405350cbcdd07d683d0b558')]:
 src=BASE/folder; freeze=src/'freeze.json';assert h(freeze)['sha256']==expected
 f=json.loads(freeze.read_text()); entries=f['objects']; allfiles=sorted(p for p in src.rglob('*') if p.is_file())
 assert len(allfiles)==len(entries)+1
 for row in entries:
  got=h(src/row['path']);assert all(got[k]==row[k] for k in ('bytes','LF','CR','sha256','git_blob')),(key,row['path'])
 for p in allfiles:
  dst=ROOT/'archive'/key/p.relative_to(src);dst.parent.mkdir(parents=True,exist_ok=True);assert not dst.exists();dst.write_bytes(p.read_bytes())
 checks.append({'key':key,'source':str(src),'files':len(allfiles),'bound':len(entries),'freeze':h(freeze),'all_bound_identities_match':True,'copies_match':True})
out=ROOT/'initial-identity-check.json';assert not out.exists();out.write_text(json.dumps({'checks':checks,'metadata_only':True,'mathematical_programs':0,'received_helpers_executed':0},indent=2)+'\n')
print(json.dumps(checks,indent=2))
