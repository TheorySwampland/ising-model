from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
R=Path('/workspace/scratch/028fc82c1e64');D=R/'selected-sector-retained-mask-continuation-review'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def encoded(o):return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode()
assert not (D/'freeze.json').exists()
verification=json.loads((D/'original-object-verification.json').read_bytes())
for pkg in verification['packets']:
    src=R/pkg['source'];dst=D/pkg['target'];names={'freeze.json'}
    assert ident((src/'freeze.json').read_bytes())==pkg['freeze']
    assert (src/'freeze.json').read_bytes()==(dst/'freeze.json').read_bytes()
    for x in pkg['objects_verified']:
        name=x['path'];names.add(name);b=(src/name).read_bytes()
        assert ident(b)=={k:x[k] for k in ident(b)} and b==(dst/name).read_bytes()
    assert names=={str(p.relative_to(src)) for p in src.rglob('*') if p.is_file()}
    assert names=={str(p.relative_to(dst)) for p in dst.rglob('*') if p.is_file()}
scope=json.loads((D/'read-scope-and-roles.json').read_bytes());scope['complete_candidate_reading']['full_author_v2_execution']=True
scope['complete_review_readback']={'ranges':[[1,95],[96,200]],'all_actual_lines_covered':True,'display_truncations':0}
(D/'read-scope-and-roles.json').write_bytes(encoded(scope))
ex=json.loads((D/'execution.json').read_bytes());assert ex['reviewer_self_written_uv_metadata_success']==1
ex.update(stage2_completed_at=datetime.now(timezone.utc).isoformat(),reviewer_self_written_uv_metadata_success=2,review_freeze_status='PASS-v2; one v1 attribution mandatory resolved; mathematical corrections zero; one continuing complete review',stage2='Recheck all 65 exact originals and archived bodies after full review readback; bind final complete review and seal once')
(D/'execution.json').write_bytes(encoded(ex))
(D/'seal_review.py').write_bytes(Path(__file__).read_bytes())
objects=[dict(path=str(p.relative_to(D)),**ident(p.read_bytes())) for p in sorted(D.rglob('*')) if p.is_file()]
assert len(objects)==72,len(objects)
(D/'freeze.json').write_bytes(encoded({'status':'complete nonauthor PASS for SRP-v2; one attribution correction resolved, zero mathematical corrections, zero outstanding, one review vote','bound_count':len(objects),'packet_count':len(objects)+1,'objects':objects}))
name='review-selected-scale-high-correlation-and-retained-prefixes.md'
print(json.dumps({'path':str(D),'files':len(objects)+1,'bound':len(objects),'main':ident((D/name).read_bytes()),'freeze':ident((D/'freeze.json').read_bytes()),'originals_unchanged':65,'new_review_votes':1,'new_ancestor_votes':0,'mathematical_programs':0}))
