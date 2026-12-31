from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
def h(p):
 b=p.read_bytes();return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
checks=[]
for key,folder,expected in [('author','fixed-mark-natural-kernel-followup','5a2412cfc69f139528e215a1abee052b546e7ea74cf703c5e96007fec1155870'),('independent-preparation','fixed-mark-natural-kernel-review/source-preparation','a50493961e056d9a20773618337c63c6cd12273bc5ec2fa576b3c9a84b0af255')]:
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
