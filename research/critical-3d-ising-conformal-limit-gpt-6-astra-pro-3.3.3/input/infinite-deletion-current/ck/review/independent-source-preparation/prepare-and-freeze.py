"""Self-written old-source metadata. It performs no mathematical computation."""
from pathlib import Path
import datetime
import hashlib
import json
import re
import shutil

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = Path(__file__).resolve().parent
CACHE = BASE / 'infinite-deletion-current-primary-read-cache'
assert not (OUT / 'freeze.json').exists()

def ident(p):
    b = p.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def dump(name, obj):
    (OUT/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

def exact_copy(src, name):
    dst = OUT/name
    assert not dst.exists(), dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    assert dst.read_bytes() == src.read_bytes()
    return ident(dst)

roots = {
 'UC-author': (BASE/'random-infinite-deletion-followup', '1171d2a47960f61d8d5547658e95224e9e24379dfe84c0a6a72cfa9c0b92f763',16),
 'UC-review': (BASE/'random-infinite-deletion-continuation-review', 'e1c1473cb3ef15876c1f43d05ff74d1dc6a7e706c45f2c32119b47b316ec03c4',47),
 'old-preparation': (BASE/'random-infinite-deletion-review/source-preparation', '6698e227710ae7d5192ffe316fc1780ce47d37f155cfd980d9e612d38232db15',24)
}
validation=[]
manifests={}
for label,(root,expected,total) in roots.items():
    assert ident(root/'freeze.json')['sha256']==expected, label
    manifest=json.loads((root/'freeze.json').read_text())
    records={x['path']:x for x in manifest['objects']}
    files={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert files==set(records)|{'freeze.json'} and len(files)==total, label
    for name,record in records.items():
        for key,value in ident(root/name).items():
            assert record[key]==value,(label,name,key)
    binding='bindings/'+label+'-freeze.json'
    info=exact_copy(root/'freeze.json',binding)
    validation.append(dict(label=label,origin=str(root),original_files_verified=total,
                           bound_count=len(records),unchanged=True,binding=binding,identity=info))
    manifests[label]=records

specs=[
 ('UC','UC-author','uniform-critical-spin-kernels-and-random-infinite-deletion.md','retained complete',188),
 ('UC-review','UC-review','review-uniform-critical-spin-kernels-and-random-infinite-deletion.md','retained complete',85),
 ('FE','old-preparation','sources/FE.md','fresh complete',215),
 ('FE-review','old-preparation','sources/FE-review.md','fresh complete',139),
 ('ID','old-preparation','sources/ID.md','fresh complete',260),
 ('ID-review','old-preparation','sources/ID-review.md','fresh complete',146)
]
sources=[]
for name,label,rel,reading,lines in specs:
    src=roots[label][0]/rel
    info=exact_copy(src,'sources/'+name+'.md')
    assert info['LF']==lines
    assert info['sha256']==manifests[label][rel]['sha256']
    sources.append(dict(id=name,path='sources/'+name+'.md',origin=str(src),identity=info,
                        reading=reading,ranges=[[1,lines]],
                        binding='bindings/'+label+'-freeze.json',bound_path=rel,
                        fresh_remote_GET=False))
exact_copy(roots['old-preparation'][0]/'source-identities.json','bindings/prior-source-identities.json')
dump('source-identities.json',dict(candidate_access=False,candidate_contribution=False,
                                  sources=sources,original_packets=validation,
                                  original_files_verified=87,identity_is_math_test=False))

cache_records=[]
line_map={}
for name in ('adc-open.json','adc-find.json','adc-definitions.json'):
    path=CACHE/name
    response=json.loads(path.read_text())
    cache_records.append(dict(path=str(path),**ident(path)))
    for item in response.get('content',[]):
        if item.get('type')=='text':
            for line in item['text'].splitlines():
                match=re.match(r'^L(\d+):(?: )?(.*)$',line)
                if match:
                    line_map.setdefault(int(match[1]),line)
ranges=[[78,86],[286,341],[1404,1425]]
selected=[]
for a,b in ranges:
    for k in range(a,b+1):
        assert k in line_map, k
        selected.append(line_map[k])
selected_bytes=('\n'.join(selected)+'\n').encode()
assert len(selected)==87
dump('primary-scope-and-hashes.json',dict(
    title='Marginal triviality of the scaling limits of critical 4D Ising and phi4 models',
    authors=['Michael Aizenman','Hugo Duminil-Copin'],
    url='https://arxiv.org/html/1912.07973v4',version='v4, 17 Jun 2021',
    document_internal_date='25 January 2021',
    selected_renderer_ranges=ranges,selected_renderer_lines=87,
    used_sections=['version identity','3.1 finite integer currents and switching','3.2 normalization and fixed-source infinite-volume paragraph/footnote','A.1 finite partial monotonicity lemma and proof'],
    full_paper_read=False,PDF_visual_inspections=0,original_PDF_sha256=None,
    selected_renderer_bytes=len(selected_bytes),
    selected_renderer_sha256=hashlib.sha256(selected_bytes).hexdigest(),
    exact_tool_response_serializations=cache_records,
    hash_scope='renderer lines / actual tool-return serializations, not original paper bytes',
    primary_fulltext_or_cache_copied=False,cache_excluded_from_publication=True,
    web_calls=3,source_refs=['turn240view0','turn241view0','turn241view2','turn242view0']))

dump('read-scope.json',dict(
    status='independent old-source preparation before any successor candidate access',
    reader='/root/new_unit_intake',fresh_complete_repo_LF=760,
    retained_disjoint_complete_repo_LF=273,total_complete_repo_scope_LF=1033,
    sources=[{k:s[k] for k in ('id','reading','ranges')} for s in sources],
    primary_selected_renderer_lines=87,primary_full_papers=0,PDF_visual_inspections=0,
    candidate_access=False,candidate_proof_contribution=False,new_ancestor_votes=0,
    mathematical_programs=0,received_helpers_executed=0,fresh_remote_GET=0,
    self_written_uv_metadata_runs=1,
    repaired_truncation='Combined ADC-find/ID output truncated; ID subsequently read in complete separate 1–130 and 131–260 displays.',
    scope='Old finite-current definitions and denominators, finite-edge vs full-record limits, UC fresh-spin kernel; no new successor theorem or proof.'))

# Check the six originals a second time within this one metadata invocation.
for item in sources:
    assert Path(item['origin']).read_bytes()==(OUT/item['path']).read_bytes()
objects=[dict(path=str(p.relative_to(OUT)),**ident(p)) for p in sorted(OUT.rglob('*')) if p.is_file()]
dump('freeze.json',dict(schema='independent-old-source-preparation-v1',unit='Ising 3.3.3',
    created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    preparer='/root/new_unit_intake',candidate_access=False,candidate_contribution=False,
    new_ancestor_review_votes=0,mathematical_programs=0,received_helpers_executed=0,
    self_written_uv_metadata_runs=1,external_fulltext_or_cache_copied=False,
    total_files=len(objects)+1,bound_count=len(objects),objects=objects))
print(json.dumps(dict(total_files=len(objects)+1,bound_count=len(objects),
                     main=ident(OUT/'source-preparation.md'),freeze=ident(OUT/'freeze.json'),
                     originals_verified=87,sources_copied=6,
                     fresh_repo_LF=760,retained_repo_LF=273,primary_selected_lines=87)))
