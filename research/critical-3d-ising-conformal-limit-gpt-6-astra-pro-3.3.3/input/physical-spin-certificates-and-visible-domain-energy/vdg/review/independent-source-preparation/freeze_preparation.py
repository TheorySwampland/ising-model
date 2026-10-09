from pathlib import Path
import hashlib, json, shutil

B=Path('/workspace/scratch/028fc82c1e64')
OUT=B/'visible-double-spin-geometry-review/source-preparation'
def ident(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
checks=[]
for stem,sha,n in [
 ('physical-spin-experiment-frontier-followup','0b4ed4e6b0c604d057e1dd039150c5526fc25e959bc667a4879b3b46aa8f843a',37),
 ('physical-spin-experiment-frontier-continuation-review','fb4b08a48206a0df74009f10a72f2d43ebeef18530d8db7d09d6455001c8d9a5',61),
 ('physical-spin-natural-kernel-followup','76a165360f7c42d79e4946db906ad2ca27c50582f4b56aeb84ade25c9a1dfbe4',35),
 ('physical-spin-natural-kernel-continuation-review','c4313c48a4579a857718f117be2df2507a4a3d7b7051b4829eaeb95340abcc8a',68)]:
    root=B/stem
    f=root/'freeze.json'
    assert ident(f)['sha256']==sha
    data=json.loads(f.read_text())
    rows=data.get('objects',data.get('files'))
    assert len(rows)==n-1
    for row in rows:
        got=ident(root/row['path'])
        for k in ('bytes','LF','CR','sha256','git_blob'):
            if k in row: assert row[k]==got[k],(str(root),row['path'],k)
    checks.append({'original':str(root),'files':n,'freeze':ident(f)})
(OUT/'sources').mkdir()
(OUT/'bindings').mkdir()
for i,row in enumerate(checks):
    shutil.copyfile(Path(row['original'])/'freeze.json',OUT/'bindings'/f'{i}-freeze.json')
PSE=B/'physical-spin-experiment-frontier-followup'
spec=[
 ('PSE',PSE/'visible-domain-energy-and-source-biased-simulation.md',[[15,62]]),
 ('PSE-review',B/'physical-spin-experiment-frontier-continuation-review/review-visible-domain-energy-and-source-biased-simulation.md',[]),
 ('NFK',PSE/'source-preparation/sources/NFK.md',[[63,105]]),
 ('NFK-review',PSE/'source-preparation/sources/NFK-review.md',[[50,83]]),
 ('PSK',B/'physical-spin-natural-kernel-followup/physical-spin-parity-and-whole-record-approximation.md',[[15,64]]),
 ('PSK-review',B/'physical-spin-natural-kernel-continuation-review/review-physical-spin-parity-and-whole-record-approximation.md',[]),
]
sources=[]
for key,p,ranges in spec:
    dst=OUT/'sources'/f'{key}.md'
    shutil.copyfile(p,dst)
    assert p.read_bytes()==dst.read_bytes()
    sources.append({'key':key,'original':str(p),'copy':str(dst.relative_to(OUT)),**ident(p),
                    'fresh_reread_ranges':ranges,'retained':'All remaining lines from actual previous complete reading; no author reading inherited'})
assert sum(r['LF'] for r in sources)==764
assert sum(z-y+1 for r in sources for y,z in r['fresh_reread_ranges'])==175
cache=B/'visible-double-spin-geometry-review-primary-cache/return-1.json'
primary={'url':'https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf',
 'title':'Density and Uniqueness in Percolation','authors':'Burton, Keane','version':'Commun.Math.Phys.121(1989),501-505 original scan',
 'rendered_text_read':[[0,166]],'mathematical_scope':[[75,117]],'visual_inspection':False,
 'OCR_limit':'Some displayed formulas lose glyphs; only readable finite-energy definition/Theorem2/proof scope used.',
 'cache':str(cache),'cache_identity':ident(cache),'external_complete_return_in_packet':False,
 'calls':1,'failures':0,
 'retained_primary':'2306.06220v2 renderer52-152 personally read in earlier PSE review; no new call',
 'not_read':['2511.05748v1','2609.01362v1']}
(OUT/'primary-reading.json').write_text(json.dumps(primary,ensure_ascii=False,indent=2)+'\n')
ledger={'reader':'transport_review','candidate_seen':False,'candidate_proof_contribution':False,
 'PSE_v2':'Author handoff notice received; body/diff/request not read before this freeze.',
 'sources':sources,'archive_checks':checks,'fresh_reread_LF':175,'retained_disjoint_LF':589,
 'execution':{'mathematics_programs':0,'received_helpers':0,'repo_GETs':0,'primary_calls':1,
              'successful_self_written_uv_metadata_runs':1,'failed_metadata_runs':0,'new_review_votes':0,'repo_remote_mutations':0}}
(OUT/'source-identities.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
assert not (OUT/'freeze.json').exists()
objects=[{'path':str(p.relative_to(OUT)),**ident(p)} for p in sorted(OUT.rglob('*')) if p.is_file()]
(OUT/'freeze.json').write_text(json.dumps({'reader':'transport_review','stage':'independent old-source preparation before candidate access',
 'new_review_votes':0,'objects':objects},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'main':ident(OUT/'source-preparation.md'),'freeze':ident(OUT/'freeze.json')},indent=2))
