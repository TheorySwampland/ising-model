from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64')
O=B/'iic-infinite-component-followup/source-preparation'
specs=[
 ('CK','infinite-deletion-current-followup/critical-current-kernels-and-iic-exterior-disintegration.md',[[97,215]],[[1,96]]),
 ('CK-review','infinite-deletion-current-continuation-review/review-critical-current-kernels-and-iic-exterior-disintegration.md',[[1,97]],[]),
 ('DV','deleted-domain-vacuum-followup/boundary-pinning-and-deleted-domain-vacuum-finiteness.md',[[1,155]],[]),
 ('DV-review','deleted-domain-vacuum-continuation-review/review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md',[[1,91]],[]),
 ('EH','iic-exterior-history-followup/actual-iic-interior-conditioning-and-component-histories.md',[[1,150]],[]),
 ('EH-review','iic-exterior-history-continuation-review/review-actual-iic-interior-conditioning-and-component-histories.md',[[1,95]],[]),
 ('BI','iic-intersection-bubble-followup/independent-iic-intersections-and-bubble-growth.md',[],[[1,224]]),
 ('BI-review','iic-intersection-bubble-continuation-review/review-independent-iic-intersections-and-bubble-growth.md',[],[[1,102]])]
def ident(d):
 return dict(bytes=len(d),lf=d.count(b'\n'),cr=d.count(b'\r'),sha256=hashlib.sha256(d).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest())
def put(p,d):
 p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists(): assert p.read_bytes()==d
 else:p.write_bytes(d)
def jout(p,v):put(p,(json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
assert not (O/'freeze.json').exists()
rows=[]
for key,relative,fresh,retained in specs:
 src=B/relative; d=src.read_bytes(); info=ident(d)
 fp=src.parent/'freeze.json'; fd=fp.read_bytes(); fm=json.loads(fd)
 matches=[row for row in fm['objects'] if row['path']==src.name]
 assert len(matches)==1,(key,src)
 for name,value in info.items():
  field=name if name in matches[0] else name.upper()
  assert matches[0][field]==value,(key,name)
 assert sum(hi-lo+1 for lo,hi in fresh+retained)==info['lf']
 put(O/'sources'/f'{key}.md',d)
 rows.append(dict(key=key,source=str(src),copy=f'sources/{key}.md',fresh_ranges=fresh,retained_ranges=retained,
                  source_freeze_path=str(fp),source_freeze_identity=ident(fd),**info))
assert sum(sum(b-a+1 for a,b in r['fresh_ranges']) for r in rows)==707
assert sum(sum(b-a+1 for a,b in r['retained_ranges']) for r in rows)==422
jout(O/'source-identities-and-scope.json',rows)
jout(O/'verification.json',dict(source_objects=8,source_lf=1129,fresh_lf=707,retained_lf=422,
 all_original_freeze_bindings_match=True,new_review_votes=0,mathematical_programs=0,
 received_helpers=0,self_written_uv_metadata_attempts=2,self_written_uv_metadata_successes=1,
 metadata_failure='First invocation stopped at CK source identity: its freeze uses uppercase LF/CR; no old object changed and no source copy completed. The schema reader was corrected before freezing.',
 new_external_requests=0,old_objects_unchanged=True))
objs=[dict(path=str(p.relative_to(O)),**ident(p.read_bytes())) for p in sorted(O.rglob('*')) if p.is_file()]
jout(O/'freeze.json',dict(packet='Actual IIC infinite-component and tail author source preparation',date='2026-10-09 UTC',author='foundation_audit',new_review_votes=0,objects=objs))
print(json.dumps(dict(files=len(objs)+1,bound=len(objs),main=ident((O/'source-preparation.md').read_bytes()),freeze=ident((O/'freeze.json').read_bytes())),indent=2))
