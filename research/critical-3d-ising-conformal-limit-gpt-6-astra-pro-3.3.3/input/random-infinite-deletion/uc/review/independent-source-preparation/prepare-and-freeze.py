"""Current preparer's own text-identity and scope packaging. No mathematics or received helper."""
from pathlib import Path
import hashlib,json,re
from datetime import datetime,timezone
B=Path('/workspace/scratch/028fc82c1e64')
P=B/'random-infinite-deletion-review/source-preparation'

def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def writejson(rel,v):
    p=P/rel;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

origins=[
('GM','iic-root-mass-followup/gaussian-root-mass-in-the-original-current-iic.md','iic-root-mass-followup/freeze.json','gaussian-root-mass-in-the-original-current-iic.md'),
('GM-review','iic-root-mass-continuation-review/review-gaussian-root-mass-in-the-original-current-iic.md','iic-root-mass-continuation-review/freeze.json','review-gaussian-root-mass-in-the-original-current-iic.md'),
('FE','iic-root-mass-review/source-preparation/sources/FE.md','iic-root-mass-review/source-preparation/freeze.json','sources/FE.md'),
('FE-review','iic-root-mass-review/source-preparation/sources/FE-review.md','iic-root-mass-review/source-preparation/freeze.json','sources/FE-review.md'),
('ID','iic-root-mass-review/source-preparation/sources/ID.md','iic-root-mass-review/source-preparation/freeze.json','sources/ID.md'),
('ID-review','iic-root-mass-review/source-preparation/sources/ID-review.md','iic-root-mass-review/source-preparation/freeze.json','sources/ID-review.md'),
]
records=[];oldbind={}
for key,origin,fr,boundpath in origins:
    b=(B/origin).read_bytes();identity=ident(b)
    f=json.loads((B/fr).read_text()); rec=next(x for x in f['objects'] if x['path']==boundpath)
    for k in identity: assert identity[k]==rec[k],(key,k)
    p=P/'sources'/f'{key}.md';p.parent.mkdir(exist_ok=True);p.write_bytes(b)
    binding_name={'iic-root-mass-followup/freeze.json':'GM-author-freeze.json','iic-root-mass-continuation-review/freeze.json':'GM-review-freeze.json','iic-root-mass-review/source-preparation/freeze.json':'GM-independent-source-preparation-freeze.json'}[fr]
    q=P/'bindings'/binding_name;q.parent.mkdir(exist_ok=True);q.write_bytes((B/fr).read_bytes())
    oldbind[fr]=ident((B/fr).read_bytes())
    records.append(dict(id=key,path=str(p.relative_to(P)),origin=str(B/origin),identity=identity,binding=dict(path='bindings/'+binding_name,bound_path=boundpath,exact=True),fresh_remote_GET=False))

ref='e5d4fee2e087527010ddbf5d87b80e27eb09c2a1';tree='b8a25d19c4517d5c41c16fbe36fac89e18dcacb9'
commit=json.loads(json.loads((P/'acquisition/old-commit.json').read_text())['structuredContent']['content'])
assert commit['sha']==ref and commit['tree']['sha']==tree
for key,fn in [('MC','source-martingale-deletion-coupling.md'),('MC-self-review','review-fk-deletion-transport.md'),('FT','random-deleted-field-transport.md')]:
    receipt=json.loads((P/f'acquisition/{key}.json').read_text());assert not receipt.get('isError')
    s=receipt['structuredContent'];b=s['content'].encode('utf-8');identity=ident(b);assert identity['git_blob']==s['sha']
    (P/f'sources/{key}.md').write_bytes(b)
    records.append(dict(id=key,path=f'sources/{key}.md',identity=identity,repository_path='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/'+fn,fixed_ref=ref,true_commit_tree=tree,acquisition=f'acquisition/{key}.json',fresh_remote_GET=True,full_tree_GET=False))

oldmeta=json.loads((B/'iic-root-mass-review/source-preparation/source-identities.json').read_text())
writejson('bindings/FE-ID-retained-binding-projection.json',dict(origin=str(B/'iic-root-mass-review/source-preparation/source-identities.json'),origin_identity=ident((B/'iic-root-mass-review/source-preparation/source-identities.json').read_bytes()),sources=[x for x in oldmeta['sources'] if x['key'] in ['FE','FE-review','ID','ID-review']],semantic_scope='Exact prior provenance rows only, not a renewed full ancestor audit'))

scope=json.loads((P/'read-scope.json').read_text())
assert sum(x['LF'] for x in scope['fresh_full_repo'])==1465
byid={x['id']:x for x in records}
for x in scope['fresh_full_repo']:assert byid[x['id']]['identity']['LF']==x['LF']

cache=B/'random-infinite-deletion-primary-read-cache'
line_maps={'ADS-v3':{},'FV-Ising':{}};hashes=[]
for file in sorted(cache.glob('*.json')):
    raw=file.read_bytes();obj=json.loads(raw);hashes.append(dict(cache_basename=file.name,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),identity_kind='actual returned JSON renderer/search response, not PDF bytes; external response excluded from publication packet'))
    for c in obj.get('content',[]):
        if c.get('type')!='text':continue
        for block in c['text'].split('\n--------------------------------------------------------------------------------\n'):
            first=block.split('\n',1)[0]
            k='ADS-v3' if 'https://arxiv.org/pdf/1311.1937' in first else ('FV-Ising' if 'https://www.unige.ch/~velenik/smbook/Ising_Model.pdf' in first else None)
            if not k:continue
            for line in block.splitlines():
                m=re.match(r'^L(\d+)(?:@P[^:]+)?: (.*)$',line)
                if m:line_maps[k].setdefault(int(m.group(1)),m.group(2))
prim=[]
for x in scope['primary_selected']:
    indexes=[i for a,b in x['ranges'] for i in range(a,b+1)]
    missing=[i for i in indexes if i not in line_maps[x['id']]]
    assert not missing,(x['id'],missing)
    payload='\n'.join(f'L{i}: '+line_maps[x['id']][i] for i in indexes)+'\n'
    assert len(indexes)==x['selected_renderer_lines']
    prim.append(dict(**x,selected_renderer_utf8_sha256=hashlib.sha256(payload.encode('utf-8')).hexdigest(),hash_definition='UTF-8 of selected rendered lines normalized to L<number>: <actual returned line text>, joined with LF and final LF; no external body stored in packet',original_PDF_bytes_obtained=False,original_PDF_sha256=None,full_paper_read=False,visual_inspection=False))
assert sum(x['selected_renderer_lines'] for x in prim)==684
writejson('primary-scope-and-hashes.json',dict(sources=prim,receipt_hashes=hashes,cache_directory_excluded_from_publication=str(cache),external_paper_fulltext_or_images_in_packet=False,queries=[dict(engine='system2',q='Aizenman Duminil-Copin Sidoravicius continuity spontaneous magnetization Ising model critical point uniqueness 2015 pdf'),dict(engine='system2',q='Friedli Velenik Ising model monotonicity boundary conditions uniqueness plus minus general graph ferromagnetic pdf'),dict(engine='system1',q='site.ihes.fr duminil 1311.1937 magnetization critical unique Gibbs state')],search_scope='Only official ADS versioned paper and official author-hosted FV chapter used for mathematics; unrelated search results not adopted'))
writejson('source-identities.json',dict(status='old source preparation, candidate not accessed',sources=records,existing_binding_files=oldbind,remote_operations=dict(successful_file_GET=3,file_404=1,successful_commit_GET=1),fresh_full_repo_LF=1465,primary_selected_renderer_lines=684,primary_bodies_excluded=True,ancestor_review_votes=0,mathematical_programs=0,received_helpers=0))

for x in records:
    assert ident((P/x['path']).read_bytes())==x['identity']
    if 'origin' in x:assert (P/x['path']).read_bytes()==Path(x['origin']).read_bytes()
for f,i in oldbind.items():assert ident((B/f).read_bytes())==i
files=sorted(x for x in P.rglob('*') if x.is_file() and x.name!='freeze.json')
v=dict(schema='independent-old-source-preparation-v1',status='frozen before successor candidate access',unit='Ising 3.3.3',preparer='/root/new_unit_intake',created_utc=datetime.now(timezone.utc).isoformat(),bound_count=len(files),total_files=len(files)+1,fresh_full_repo_LF=1465,primary_selected_renderer_lines=684,new_ancestor_review_votes=0,candidate_access=False,candidate_proof_contribution=False,mathematical_programs=0,received_helpers_executed=0,self_written_uv_metadata_successes=1,external_fulltext_or_images_copied=False,objects=[dict(path=str(x.relative_to(P)),**ident(x.read_bytes())) for x in files])
writejson('freeze.json',v)
print(json.dumps(dict(directory=str(P),files=v['total_files'],bound=v['bound_count'],main=ident((P/'source-preparation.md').read_bytes()),freeze=ident((P/'freeze.json').read_bytes()),repo_full_LF=1465,primary_selected_lines=684,source_count=len(records),mathematical_programs=0,uv_metadata_successes=1),ensure_ascii=False,indent=2))
