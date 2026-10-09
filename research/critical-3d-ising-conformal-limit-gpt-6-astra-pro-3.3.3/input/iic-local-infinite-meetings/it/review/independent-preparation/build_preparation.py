from pathlib import Path
import hashlib,json,re

base=Path('/workspace/scratch/028fc82c1e64')
out=base/'iic-topology-interface-review/source-preparation'
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
specs=[
 ('CK','infinite-deletion-current-followup/critical-current-kernels-and-iic-exterior-disintegration.md','infinite-deletion-current-followup/freeze.json',[[1,215]],[]),
 ('CK-review','infinite-deletion-current-continuation-review/review-critical-current-kernels-and-iic-exterior-disintegration.md','infinite-deletion-current-continuation-review/freeze.json',[[1,97]],[]),
 ('DV','deleted-domain-vacuum-followup/boundary-pinning-and-deleted-domain-vacuum-finiteness.md','deleted-domain-vacuum-followup/freeze.json',[[1,155]],[]),
 ('DV-review','deleted-domain-vacuum-continuation-review/review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md','deleted-domain-vacuum-continuation-review/freeze.json',[[1,91]],[]),
 ('EH','iic-exterior-history-followup/actual-iic-interior-conditioning-and-component-histories.md','iic-exterior-history-followup/freeze.json',[[1,150]],[]),
 ('EH-review','iic-exterior-history-continuation-review/review-actual-iic-interior-conditioning-and-component-histories.md','iic-exterior-history-continuation-review/freeze.json',[[1,95]],[]),
 ('BI','iic-intersection-bubble-followup/independent-iic-intersections-and-bubble-growth.md','iic-intersection-bubble-followup/freeze.json',[[1,34],[170,224]],[[35,169]]),
 ('BI-review','iic-intersection-bubble-continuation-review/review-independent-iic-intersections-and-bubble-growth.md','iic-intersection-bubble-continuation-review/freeze.json',[],[[1,102]])]
records=[]
for key,path,fr,fresh,retained in specs:
 src=base/path; f=base/fr; meta=json.loads(f.read_text())
 rel=str(src.relative_to(f.parent))
 entries=[x for x in meta['objects'] if x.get('path')==rel]
 assert len(entries)==1,(key,rel)
 pin=ident(src)
 assert entries[0]['sha256']==pin['sha256'] and entries[0]['git_blob']==pin['git_blob'],key
 dst=out/'sources'/f'{key}.md'
 assert not dst.exists()
 dst.write_bytes(src.read_bytes()); assert ident(dst)==pin
 records.append(dict(key=key,source=str(src),copy=str(dst.relative_to(out)),fresh_ranges=fresh,retained_ranges=retained,**pin,freeze_binding=dict(path=str(f),**ident(f),member=entries[0])))
(out/'identities-and-reading.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
cache=base/'iic-topology-primary-cache/panis-v2-open.json'
raw=json.loads(cache.read_text())
text='\n'.join(x.get('text','') for x in raw.get('content',[]) if x.get('type')=='text')
lines=[]
for ln in text.splitlines():
 m=re.match(r'L(\d+):',ln)
 if m and (258<=int(m[1])<=315 or 332<=int(m[1])<=389):lines.append(ln)
assert len(lines)==116,len(lines)
selected=('\n'.join(lines)+'\n').encode()
primary=dict(url='https://arxiv.org/html/2406.15243v2',version='v2',request=dict(open_lineno=311,response_length='long'),returned_renderer_range=[248,412],adopted_renderer_ranges=[[258,315],[332,389]],adopted_lines=116,web_calls=1,images_inspected=0,full_paper_read=False,external_cache=dict(path=str(cache),**ident(cache)),selected_text_sha256=hashlib.sha256(selected).hexdigest(),selected_text_bytes=len(selected),external_text_in_packet=False)
(out/'primary-scope.json').write_text(json.dumps(primary,ensure_ascii=False,indent=2)+'\n')
objs=[dict(path=str(p.relative_to(out)),**ident(p)) for p in sorted(out.rglob('*')) if p.is_file() and p.name!='freeze.json']
freeze=dict(kind='independent old-source preparation only; candidate not read or received',reader='transport_review',mathematical_programs=0,received_helpers=0,new_review_tickets=0,self_written_uv_metadata_successes=1,objects=objs)
(out/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(files=len(objs)+1,main=ident(out/'source-preparation.md'),freeze=ident(out/'freeze.json')),indent=2))
