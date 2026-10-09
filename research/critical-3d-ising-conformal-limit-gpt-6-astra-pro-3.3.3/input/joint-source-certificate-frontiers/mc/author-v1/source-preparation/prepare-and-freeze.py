from pathlib import Path
import hashlib,json

base=Path('/workspace/scratch/028fc82c1e64')
dest=Path(__file__).resolve().parent
spec=[
('SC.md','second-source-certificate-followup/source-preparation/sources/SC.md','fcf04419260fdcad58981fad486e15c3a304f71fb57ced78e2de116444517801',229),
('SC-review.md','second-source-certificate-followup/source-preparation/sources/SC-review.md','323a0780b025003e95fa491f32a41c942f48929b3d01a311bcb4105a98f46205',116),
('CS.md','second-source-certificate-followup/original-second-source-certificates-and-logarithmic-tails.md','5fdc894bbf27ac82e905ee8b157bbd9296a9783f44b00953c8e2014146e41545',153),
('CS-review.md','second-source-certificate-continuation-review/review-original-second-source-certificates-and-logarithmic-tails.md','8896db810cf085a5104eb82e3a771cf1c821748013a70bb9a45bae023e6074d2',99),
('RSO.md','second-source-certificate-continuation-review/independent-source-preparation/sources/RSO.md','d1cb70134f0debfcd3e0938a2ec52850ded91ea90d999ddb1f7d6772324a0b36',211),
('RSO-review.md','second-source-certificate-continuation-review/independent-source-preparation/sources/RSO-review.md','4863c0ed498b667d7b775eaeeb426ae57303eb251ab84830cf365deb2372f23d',120),
('RM-v2.md','second-source-certificate-continuation-review/independent-source-preparation/sources/RM-v2.md','152a10a98c0687b4d6c574cc85c0c031ebe3b23e2df31206dd8c6a5977007b92',267),
('RM-review.md','second-source-certificate-continuation-review/independent-source-preparation/sources/RM-review.md','ab3632aea9930ee06e36fe0acf2be6696e03246937e3e5193c5e9c5cbaed60ce',126)]
def ident(p):
 b=p.read_bytes()
 return {'path':str(p.relative_to(dest)),'bytes':len(b),'lf':b.count(b'\n'),'cr':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
(dest/'sources').mkdir(exist_ok=True)
records=[]
for name,src,sha,lf in spec:
 p=base/src;b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==sha and b.count(b'\n')==lf
 out=dest/'sources'/name
 assert not out.exists()
 out.write_bytes(b)
 r=ident(out);r.update(original=str(p),reading='fresh complete body',new_review_tickets=0)
 records.append(r)
manifest={'sources':records,'fresh_complete_mathematical_source_lf':sum(x[3] for x in spec),'mathematical_programs':0,'received_helpers':0,'selfwritten_uv_metadata_invocations':1,'fresh_remote_or_primary_retrievals':0,'roles':{'researcher':'RM author; CS old independent reviewer; current new-research author only','root':'question and coordination, no new proof step'}}
(dest/'identities-and-reading.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
bound=[ident(p) for p in sorted(dest.rglob('*')) if p.is_file() and p.name!='freeze.json']
(dest/'freeze.json').write_text(json.dumps({'format':'exact-byte-freeze-v1','bound_count':len(bound),'objects':bound},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'file_count':len(bound)+1,'bound_count':len(bound),'main':ident(dest/'source-preparation.md'),'freeze':ident(dest/'freeze.json'),'fresh_complete_lf':1321,'math_runs':0},ensure_ascii=False,indent=2))
