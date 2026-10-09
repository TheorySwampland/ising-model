"""Reviewer-written identity metadata only. Archived scripts are never executed."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil
import sys

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=Path(__file__).resolve().parent
INPUTS=(
 ('author-packet',BASE/'infinite-deletion-current-followup','c18cf9a131b9352ae49819a3c9954e4f4273b2184e67f42248597205884ef220',17),
 ('independent-source-preparation',BASE/'infinite-deletion-current-review/source-preparation','96694964288ae3b33092bf09782181e6c7f313e3d286766ae64db749e9bbc18b',17),
)

def ident(path):
    raw=path.read_bytes()
    return dict(bytes=len(raw),LF=raw.count(b'\n'),CR=raw.count(b'\r'),
        sha256=hashlib.sha256(raw).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest())

def dump(name,obj):
    (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

mode=sys.argv[1]
assert mode in ('prepare','freeze')
assert not (OUT/'freeze.json').exists()
checks=[]
for label,root,pin,total in INPUTS:
    assert ident(root/'freeze.json')['sha256']==pin,label
    entries=json.loads((root/'freeze.json').read_text())['objects']
    files={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert files=={x['path'] for x in entries}|{'freeze.json'} and len(files)==total,label
    for entry in entries:
        for key,value in ident(root/entry['path']).items():
            assert entry[key]==value,(label,entry['path'],key)
    records=[]
    for rel in sorted(files):
        original=root/rel
        archived=OUT/label/rel
        if mode=='prepare':
            assert not archived.exists()
            archived.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(original,archived)
        assert original.read_bytes()==archived.read_bytes(),(label,rel)
        records.append(dict(path=rel,**ident(original)))
    checks.append(dict(label=label,origin=str(root),total_files=total,bound_count=len(entries),
                       unchanged=True,exact_archive=True,objects=records))

overlaps=[]
for name in ('UC','UC-review','FE','FE-review','ID','ID-review'):
    a=OUT/'author-packet/source-preparation/sources'/f'{name}.md'
    b=OUT/'independent-source-preparation/sources'/f'{name}.md'
    assert a.read_bytes()==b.read_bytes(),name
    overlaps.append(dict(id=name,exact=True,**ident(a)))
retained=[]
for name in ('AR','AR-review','GM'):
    a=OUT/'author-packet/source-preparation/sources'/f'{name}.md'
    b=BASE/'random-infinite-deletion-continuation-review/author-packet/source-preparation/sources'/f'{name}.md'
    assert a.read_bytes()==b.read_bytes(),name
    retained.append(dict(id=name,retained_origin=str(b),exact=True,**ident(a)))

if mode=='prepare':
    dump('identity-verification.json',dict(kind='metadata only, not mathematical testing',
        created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        input_packets=checks,overlapping_source_copies=overlaps,retained_source_matches=retained,
        original_packet_files_verified=34,external_primary_cache_copied=False,
        mathematical_programs=0,received_helpers_executed=0))
    print(json.dumps(dict(operation='prepare',original_packet_files_verified=34,
                          source_overlaps=6,retained_source_matches=3,mathematical_programs=0)))
else:
    objects=[dict(path=str(p.relative_to(OUT)),**ident(p)) for p in sorted(OUT.rglob('*')) if p.is_file()]
    dump('freeze.json',dict(schema='complete-nonauthor-review-v1',unit='Ising 3.3.3',
        candidate='CK-v1 critical-current-kernels-and-iic-exterior-disintegration',
        verdict='PASS',mandatory_corrections=0,reviewer='/root/new_unit_intake',author='/root',
        created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        total_files=len(objects)+1,bound_count=len(objects),
        candidate_main_sha256='e6fe739cb60abf8bd7a0d13bc60fcb090bb72ac3343be1753c504fd300139976',
        candidate_main_git_blob='f273bec454e0d0542f28bcdbd86ccc6eacd58d4b',
        original_packet_files_reverified=34,mathematical_programs=0,received_helpers_executed=0,
        reviewer_self_written_uv_metadata_runs=2,new_ancestor_votes=0,
        external_fulltext_or_cache_copied=False,objects=objects))
    print(json.dumps(dict(operation='freeze',total_files=len(objects)+1,bound_count=len(objects),
        main=ident(OUT/'review-critical-current-kernels-and-iic-exterior-disintegration.md'),
        freeze=ident(OUT/'freeze.json'))))
