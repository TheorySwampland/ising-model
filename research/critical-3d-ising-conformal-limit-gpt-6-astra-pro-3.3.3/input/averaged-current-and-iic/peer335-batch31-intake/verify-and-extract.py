"""Metadata only: exact GET/tree/byte identities and bounded semantic extraction."""
from pathlib import Path
import json, hashlib

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
REF = '601aac3804579cd5739063b1ae66197deb2ac26f'
TREE = 'cc1c453cd96365d09a5db6885e413c944f98df72'
PREFIX = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/'

def identity(b):
    return dict(bytes=len(b), lf=b.count(b'\n'), cr=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

snapshot = json.loads((BASE/'log-spatial-budgets-cas-parent-1.json').read_bytes())
assert snapshot['head'] == REF == snapshot['commit']['sha']
assert snapshot['commit']['tree']['sha'] == TREE
assert snapshot['tree']['truncated'] is False
tree = {r['path']: r for r in snapshot['tree']['tree']}
rows=[]
for file in sorted((ROOT/'responses').glob('*.json')):
    record=json.loads(file.read_bytes())
    assert record['ref']==REF
    data=record['result']['structuredContent']
    suffix='.json' if record['name'] in ('source','audit') else '.md'
    dest=ROOT/'sources'/(record['name']+suffix)
    b=dest.read_bytes()
    assert b==data['content'].encode('utf-8'), (record['name'],len(b),len(data['content'].encode('utf-8')),repr(b[-20:]),repr(data['content'].encode('utf-8')[-20:]))
    ident=identity(b)
    t=tree[record['path']]
    assert ident['git_blob']==t['sha']==data['sha']
    assert ident['bytes']==t['size']
    rows.append(dict(key=record['name'],local=str(dest.relative_to(ROOT)),repo_path=record['path'],
                     fixed_ref=REF,true_tree=TREE,tree_entry=t,identity=ident,
                     response=str(file.relative_to(ROOT))))
assert len(rows)==8
a=json.loads((ROOT/'sources/audit.json').read_bytes())
s=json.loads((ROOT/'sources/source.json').read_bytes())
declared={PREFIX+r['path']:r for r in s['source_binding_graph']['direct_bound_objects']}
for r in rows:
    if r['repo_path'] in declared:
        d=declared[r['repo_path']]
        assert all(d[k]==r['identity'][k] for k in ('bytes','lf','sha256','git_blob'))
for key,decl in [('source',a['bound_source']),('report-review',a['bound_report_review'])]:
    r=next(r for r in rows if r['key']==key)
    assert all(decl[k]==r['identity'][k] for k in ('bytes','lf','sha256','git_blob'))
cache=s['frozen_author_cache_mapping']
for d in cache:
    r=next(r for r in rows if r['repo_path']==PREFIX+d['destination'])
    assert all(d[k]==r['identity'][k] for k in ('bytes','lf','sha256','git_blob'))

excerpts=[]
def add(origin,pointer,value):
    excerpts.append(dict(source=origin,json_pointer=pointer,value=value))
for k,v in a.items():
    if k in ('protected_old_non_navigation_identities','relative_link_records'):
        continue
    if k=='report_review_source':
        add('audit.json','/'+k,{x:y for x,y in v.items() if x!='record'})
        for sub in ['schema','unit','natural_batch','phase','created_utc','reviewer','report_author',
                    'verdict','mandatory_corrections','acyclic_binding','fresh_reading',
                    'source_fidelity_verdicts','publication_boundary','execution','final_verdict']:
            add('audit.json','/'+k+'/record/'+sub,v['record'][sub])
    else:
        add('audit.json','/'+k,v)
for k in ['schema_version','unit','batch','frozen_utc','repository','owned_prefix','original_goal_solved',
          'batch_scope','source_binding_graph','ownership_and_publication','frozen_author_cache_mapping',
          'frozen_relative_link_mappings','publication_number_mapping','report_section_extraction_convention',
          'role_boundary','direct_prior_own_sources','primary_source_scope','model_and_quantifier_boundaries',
          'root_reading','execution']:
    add('source.json','/'+k,s[k])
add('source.json','/mathematical_records/record_index',s['mathematical_records']['record_index'])
for comparison,v in s['peer_window_comparisons'].items():
    if isinstance(v,dict):
        for k,val in v.items():
            if isinstance(val,str): add('source.json','/peer_window_comparisons/'+comparison+'/'+k,val)
    else: add('source.json','/peer_window_comparisons/'+comparison,v)

retained_paths=[
 'full-target-linear-ui-followup/full-target-predictor-fourth-moment-budget.md',
 'bounded-window-linear-ui-followup/spatial-budget-for-full-target-predictor.md',
 'regression-sign-and-relative-mgf-followup/regression-sign-and-relative-mgf-checkpoint.md',
 'signed-source-extension-followup-v2/signed-source-omission-and-quadratic-prediction.md'
]
retained=[]
for rel in retained_paths:
    p=BASE/rel
    if p.exists(): retained.append(dict(path=rel,identity=identity(p.read_bytes()),scope='retained prior reading; metadata recheck only'))

manifest=dict(schema=1,task='bounded peer335 batch31 intake',fixed_ref=REF,true_tree=TREE,
              snapshot_path='log-spatial-budgets-cas-parent-1.json',snapshot_identity=identity((BASE/'log-spatial-budgets-cas-parent-1.json').read_bytes()),
              full_tree_truncated=False,actual_fixed_ref_GETs=8,sources=rows,
              raw_mapping_scope='Four canonical main/review files match embedded frozen cache identities; separate historical scratch copies were not fetched.',
              frozen_author_cache_mapping=cache,retained_comparison_identities=retained,
              metadata_checked_arrays=dict(protected_identity_count=len(a['protected_old_non_navigation_identities']),
                                           relative_link_record_count=len(a['relative_link_records'])),
              mathematical_programs=0,ancestor_review_votes=0)
(ROOT/'source-identities.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(ROOT/'semantic-excerpts.json').write_text(json.dumps(excerpts,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(verdict='PASS identities',GETs=len(rows),all_eight_tree_and_response_equal=True,
                     canonical_raw_declared_identity_matches=len(cache),excerpts=len(excerpts),
                     mathematical_programs=0,retained_paths_found=len(retained)),ensure_ascii=False))
