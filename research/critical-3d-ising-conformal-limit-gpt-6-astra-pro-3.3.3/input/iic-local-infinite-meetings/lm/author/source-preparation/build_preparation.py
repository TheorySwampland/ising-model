from pathlib import Path
import hashlib, json

base=Path('/workspace/scratch/028fc82c1e64')
out=base/'iic-macroscopic-overlap-followup/source-preparation'
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),lf=b.count(b'\n'),cr=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
items=[
 ('MI','finite-source-iic-meeting-interface/finite-source-meeting-and-iic-window-boundaries.md','fresh complete 1–171; merged-display truncation repaired by separate 86–171'),
 ('MI-review','gaussian-pair-iic-continuation-review/review-finite-source-meeting-and-iic-window-boundaries.md','fresh complete 1–130'),
 ('BI','iic-intersection-bubble-followup/independent-iic-intersections-and-bubble-growth.md','fresh complete 1–224; also prior author'),
 ('BI-review','iic-intersection-bubble-continuation-review/review-independent-iic-intersections-and-bubble-growth.md','fresh complete 1–102'),
 ('AR','averaged-current-return-followup/short-source-switching-and-gaussian-return.md','fresh complete 1–197; 165–197 additionally reread; prior author'),
 ('AR-review','averaged-current-return-review/review-short-source-switching-and-gaussian-return.md','retained complete 1–116 as recorded in MI source preparation; not fresh'),
 ('CT','averaged-current-return-followup/sources/CT.md','fresh selected 1–135; prior complete retained'),
 ('CT-review','averaged-current-return-followup/sources/CT-review.md','retained complete 1–296 as recorded in MI source preparation; not fresh'),
 ('GW','averaged-current-return-followup/sources/GW.md','fresh selected 70–150; no whole-1018-LF fresh claim'),
 ('GW-review','averaged-current-return-followup/sources/GW-review.md','retained complete 1–189 from earlier AR/BI source preparation; not fresh'),
 ('H','iic-intersection-bubble-followup/source-preparation/sources/H.md','fresh selected 1–190; only H2/Hardy context, not new proof premise'),
 ('SCC','averaged-transport-application/sources/source-cluster-collision.md','fresh complete; ancestry/deduplication and its explicit finite all-source law only; no new review or checker replay')]
rows=[]
for key,src,scope in items:
    p=base/src
    dst=out/'sources'/f'{key}.md'
    assert not dst.exists(), dst
    dst.write_bytes(p.read_bytes())
    assert dst.read_bytes()==p.read_bytes()
    rows.append(dict(key=key,source_path=str(p),copy=str(dst.relative_to(out)),actual_scope=scope,**ident(dst)))
(out/'source-identities.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
objects=[dict(path=str(p.relative_to(out)),**ident(p)) for p in sorted(out.rglob('*')) if p.is_file() and p.name!='freeze.json']
freeze=dict(kind='bounded author source preparation, not independent review',author='transport_review',mathematical_programs=0,received_helpers=0,new_primary_requests=0,self_written_metadata_successes=1,objects=objects)
(out/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(files=len(objects)+1,main=ident(out/'source-preparation.md'),freeze=ident(out/'freeze.json')),ensure_ascii=False,indent=2))
