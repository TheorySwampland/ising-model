from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
P = BASE / 'iic-infinite-component-followup'
PREP = P / 'source-preparation'

def ident(p):
    b = p.read_bytes()
    return {'bytes':len(b), 'LF':b.count(b'\n'), 'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def dump(p, obj):
    assert not p.exists(), f'refuse overwrite {p}'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

def check_freeze(directory):
    f = directory / 'freeze.json'
    data = json.loads(f.read_text())
    for o in data['objects']:
        a = ident(directory / o['path'])
        for k in ['bytes','sha256','git_blob']:
            assert a[k] == o[k], (f, o['path'], k)
        assert a['LF'] == o.get('LF',o.get('lf'))
        assert a['CR'] == o.get('CR',o.get('cr'))
    return ident(f)

assert ident(PREP/'freeze.json')['sha256']=='9f12ff4f398e8c13253ac8575fde5a5297a8cd989d580cfb5ed38d148def31d0'
prep_id = check_freeze(PREP)
old = json.loads((PREP/'source-identities-and-scope.json').read_text())
sources = []
for o in old:
    origin = Path(o['source'])
    assert ident(origin)['sha256'] == o['sha256']
    assert ident(PREP/o['copy'])['sha256'] == o['sha256']
    sf = Path(o['source_freeze_path'])
    assert ident(sf)['sha256'] == o['source_freeze_identity']['sha256']
    data = json.loads(sf.read_text())
    assert any(x['sha256']==o['sha256'] for x in data['objects'])
    sources.append({'key':o['key'],'source':str(origin),
        'packet_copy':str((PREP/o['copy']).relative_to(P)),
        'identity':ident(origin),'origin_freeze':str(sf),
        'origin_freeze_identity':ident(sf),
        'fresh_ranges':o['fresh_ranges'],'retained_ranges':o['retained_ranges'],
        'scope':'complete main/review coverage; exact fresh/retained split follows frozen preparation'})

U = BASE/'ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work'
specs = [
 ('MI',BASE/'finite-source-iic-meeting-interface/finite-source-meeting-and-iic-window-boundaries.md',
  [[1,60],[113,171]],[[61,112]],'17d4aec53833e02b97d3309cc14f58adcbd97f8567f7af15fc87acdca7c1ebd2',
  BASE/'finite-source-iic-meeting-interface/freeze.json'),
 ('MI-review',BASE/'gaussian-pair-iic-continuation-review/review-finite-source-meeting-and-iic-window-boundaries.md',
  [],[[1,130]],'31e3cf451e191c28899abe3e25da9b7eee20bc8b88e5f0debf92083edd5c73db',
  BASE/'gaussian-pair-iic-continuation-review/freeze.json'),
 ('BP',U/'boundary-parity-source-martingale.md',[[290,388]],[],None,None),
 ('BP-review',U/'review-boundary-parity-source-martingale.md',[[450,482]],[],None,None)]
for key, origin, fresh, retained, expected, sf in specs:
    i = ident(origin)
    if expected: assert i['sha256']==expected, key
    if sf:
        data=json.loads(sf.read_text())
        assert any(x['sha256']==i['sha256'] for x in data['objects'])
    dst=P/'supplementary-sources'/f'{key}.md'
    assert not dst.exists()
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_bytes(origin.read_bytes())
    assert ident(dst)==i
    sources.append({'key':key,'source':str(origin),'packet_copy':str(dst.relative_to(P)),
        'identity':i,'origin_freeze':str(sf) if sf else None,
        'origin_freeze_identity':ident(sf) if sf else None,
        'fresh_ranges':fresh,'retained_ranges':retained,
        'scope':('complete main/review coverage' if key.startswith('MI') else
                 'selected canonical local bytes; context/dedup only, not a new immutable remote retrieval or theorem premise')})

count = lambda ranges: sum(b-a+1 for a,b in ranges)
fresh = sum(count(s['fresh_ranges']) for s in sources)
retained = sum(count(s['retained_ranges']) for s in sources)
assert (fresh,retained)==(958,604),(fresh,retained)
dump(P/'source-identities-and-scope.json',{'source_count':len(sources),
    'adopted_source_LF':fresh+retained,'fresh_LF':fresh,'retained_LF':retained,
    'new_ancestor_votes':0,'sources':sources})

cache=BASE/'external-primary-cache/iic-infinite-component'
cache_names=['open','find','proof_end','full_statement','proof_setup','proof_middle']
receipts=[{'external_cache_path':str(cache/(n+'.json')),**ident(cache/(n+'.json'))} for n in cache_names]
dump(P/'primary-source-audit.json',{
    'author':'Romain Panis','arxiv':'2406.15243v2','version_date':'2025-11-27',
    'url':'https://arxiv.org/html/2406.15243v2',
    'title':'The incipient infinite cluster of the FK-Ising model in dimensions d >= 3 and the susceptibility of the high-dimensional Ising model',
    'adopted_renderer_ranges':[[50,61],[252,315],[328,389],[763,969]],
    'adopted_distinct_renderer_lines':345,'page_images_read':0,'pdf_pages_read':0,
    'theorems':['2.5 equation (2.8)','3.1 equations (3.1), (3.3)'],
    'scope':'Exact product-current definitions and theorem quantifiers; full Theorem 3.1 proof; complete Section 5 mixing proof. Proposition3.3/d=3 note only as a boundary. Deep cited prerequisites not independently re-proved or newly fully read.',
    'tool_refs':['turn267view0','turn268view0','turn268view2','turn268view3','turn269view0','turn270view0','turn271view0','turn272view0'],
    'calls':6,'all_full_receipts_outside_packet':True,'receipts':receipts,
    'no_adopted_range_from_navigation_only_return':str(cache/'proof_setup.json'),
    'copyright_boundary':'Only bibliographic identity, theorem pointers, read ranges and hashes are archived; no whole external paper, HTML, image or full tool receipt in this packet.'})

assert check_freeze(PREP)==prep_id
for s in sources:
    assert ident(Path(s['source']))==s['identity']
    assert ident(P/s['packet_copy'])==s['identity']
main=P/'unique-infinite-iic-component-and-almost-sure-intersections.md'
assert ident(main)['CR']==0
text=main.read_text()
for n in range(1,17): assert text.count('\\tag{IT'+str(n)+'}')==1
dump(P/'verification.json',{
    'author_status':'frozen candidate, requires complete nonauthor review',
    'preparation_unchanged':True,'all_old_sources_unchanged':True,
    'source_objects':12,'fresh_LF':fresh,'retained_LF':retained,
    'primary_distinct_renderer_lines':345,'primary_tool_calls':6,
    'mathematical_programs':0,'received_helpers_executed':0,
    'new_review_votes':0,'final_metadata_invocations':1,
    'prior_preparation_metadata_attempts':2,'prior_preparation_metadata_successes':1,
    'repo_writes':0,'remote_writes':0,'external_full_cache_archived':False})
files=sorted(p for p in P.rglob('*') if p.is_file())
assert len(files)==24,len(files)
freeze={'schema':'IT-v1-author-freeze','author':'foundation_audit','root_proof_contribution':False,
    'status':'requires independent complete review','new_review_votes':0,
    'bound_file_count':len(files),'total_packet_file_count':len(files)+1,
    'objects':[{'path':str(p.relative_to(P)),**ident(p)} for p in files]}
dump(P/'freeze.json',freeze)
print(json.dumps({'total_files':len(files)+1,'bound_files':len(files),
    'main':ident(main),'freeze':ident(P/'freeze.json')},ensure_ascii=False,indent=2))
