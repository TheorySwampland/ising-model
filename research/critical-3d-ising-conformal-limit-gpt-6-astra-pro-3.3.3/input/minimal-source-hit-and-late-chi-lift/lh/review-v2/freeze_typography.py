from pathlib import Path
import hashlib, json

BASE=Path('/workspace/scratch/028fc82c1e64')
OLD=BASE/'late-source-hit-frontier-continuation-review'
OUT=BASE/'late-source-hit-frontier-continuation-review-v2'
NAME='review-minimal-source-hit-lift-of-the-original-late-chi.md'
def ident(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
assert ident(OLD/'freeze.json')['sha256']=='7bfb4860f010ed9b4dd3adee1be986763120d3d513ec29e084c6922e9a737845'
rows=json.loads((OLD/'freeze.json').read_text())['objects']
for row in rows:
    got=ident(OLD/row['path'])
    for key in ('bytes','LF','CR','sha256','git_blob'):
        assert row[key]==got[key]
raw=(OLD/NAME).read_bytes()
before=b'\\zeta_{F+e}^{,2}'
after=b'\\zeta_{F+e}^{2}'
assert raw.count(before)==1
fixed=raw.replace(before,after)
assert len(raw)-len(fixed)==1
assert not (OUT/NAME).exists()
(OUT/NAME).write_bytes(fixed)
correction={
    'type':'review-only typography correction after v1 freeze/readback, before handoff',
    'verdict':'PASS','mandatory_author_corrections':0,
    'old_packet':str(OLD),'old_packet_freeze':ident(OLD/'freeze.json'),
    'old_review':ident(OLD/NAME),'new_review':ident(OUT/NAME),
    'mapping':{'old_hex':before.hex(),'new_hex':after.hex(),'occurrences':1,'byte_delta':-1},
    'explanation':'Review writer JS string escape dropped a spacing backslash, leaving a stray comma in exponent. Corrected zeta square only. No author file, mathematical assertion, or old review byte changed.',
    'execution':'One additional self-written uv metadata/byte-mapping success; first review freeze one, total two. Zero mathematical programs/helpers.',
    'archive_rule':'Preserve full v1 packet and this separate v2 packet; v1 execution count describes its original freeze stage.',
}
(OUT/'correction.json').write_text(json.dumps(correction,ensure_ascii=False,indent=2)+'\n')
assert (OLD/NAME).read_bytes()==raw
objects=[{'path':str(p.relative_to(OUT)),**ident(p)} for p in sorted(OUT.rglob('*')) if p.is_file()]
(OUT/'freeze.json').write_text(json.dumps({'reviewer':'transport_review','verdict':'PASS','mandatory_corrections':0,
    'new_review_votes':1,'same_review_as_v1':True,'new_ancestor_votes':0,'objects':objects},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'review':ident(OUT/NAME),'freeze':ident(OUT/'freeze.json')},indent=2))
