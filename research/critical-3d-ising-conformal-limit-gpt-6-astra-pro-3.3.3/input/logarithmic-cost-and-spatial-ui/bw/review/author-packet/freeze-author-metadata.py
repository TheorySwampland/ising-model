"""Self-authored copying, identity and read-scope ledger only; no mathematical test."""
from pathlib import Path
import hashlib
import json

B = Path('/workspace/scratch/028fc82c1e64')
O = B/'bounded-window-linear-ui-followup'
assert not (O/'freeze.json').exists()
U = B/'ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'

def identity(p, name):
    b=p.read_bytes()
    return dict(path=name,bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def save(name,data):
    p=O/name
    assert not p.exists(), p
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

source_data=json.loads((O/'source-identities.json').read_text())
for row in source_data['sources']:
    p=O/row['copy']
    got=identity(p,row['copy'])
    assert all(got[k]==row[k] for k in ('bytes','LF','CR','sha256','git_blob'))
    assert p.read_bytes()==Path(row['source']).read_bytes()

snap=json.loads((B/'near-complete-posterior-final-parent.json').read_text())
for name,filename in [
    ('SM-review','review-sparse-mask-complete-linear.md'),
    ('SA','finite-strength-smooth-record-sufficiency.md')
]:
    p=U/'work'/filename
    dest=O/'sources'/f'{name}.md'
    assert not dest.exists()
    dest.write_bytes(p.read_bytes())
    meta=identity(p,str(dest.relative_to(O)))
    matches=[e['path'] for e in snap['tree']['tree'] if e.get('sha')==meta['git_blob']]
    assert str(p.relative_to(B/'ising-model')) in matches
    source_data['sources'].append(dict(name=name,source=str(p),copy=str(dest.relative_to(O)),
                                      **{k:v for k,v in meta.items() if k!='path'},
                                      snapshot_matching_paths=matches))
source_data['source_count']=len(source_data['sources'])
# This source identity file was never frozen; the final freeze binds its completed version.
(O/'source-identities.json').write_text(json.dumps(source_data,ensure_ascii=False,indent=2)+'\n')

fresh={
    'FUI':[[1,186]], 'FUI-review':[[1,127]],
    'NQ':[[75,155]], 'NQ-review':[],
    'AE':[[55,145]], 'AE-review':[],
    'WS':[[1,155]], 'WS-review':[[1,104]],
    'LP':[[135,182]], 'LP-review':[[1,98]],
    'GW':[[1,68],[75,112],[172,205]], 'GW-review':[[1,100]],
    'UT':[[1,45]], 'SM-review':[[72,116]], 'SA':[[263,345]]
}
previous={
    'NQ':[[1,241]], 'NQ-review':[[1,138]],
    'AE':[[1,273]], 'AE-review':[[1,112]],
    'WS':[[1,210]], 'WS-review':[[1,104]],
    'GW':[[1,205]], 'GW-review':[[1,85]], 'UT':[[1,296]]
}
roles={
    'FUI':'actual projection, variance-sensitive tail lemma and centered-square composition',
    'FUI-review':'complete independent review, authored by the present BW author',
    'NQ':'actual record, supported-predictor moments and same-SQ all-strength supported-square/scalar interface',
    'NQ-review':'previous complete nonauthor review, retained',
    'AE':'finite-field entrywise DSS/FKG signed MGF mechanism',
    'AE-review':'previous complete nonauthor review, retained',
    'WS':'original Gaussian normalization and covariance calibration',
    'WS-review':'complete old spatial review, freshly reread',
    'LP':'only old LP10 checkerboard covariance gap; no plane Fourier or Riesz conclusions adopted',
    'LP-review':'selected existing finite-energy verification and nearby scope',
    'GW':'only GW4 exact all-real dilation is a new proof premise; additional read sections are context',
    'GW-review':'selected exact Gaussian dilation verification and nearby scope',
    'UT':'inherited infrared inequality and original scale-family scope; existing complete reading retained',
    'SM-review':'selected deduplication of old finite-energy mechanism, not a new premise',
    'SA':'selected compact-strength smooth-record comparison and limits for deduplication, not a new premise'
}
def lines(ranges,total):
    return {i for lo,hi in ranges for i in range(lo,min(hi,total)+1)}
readrows=[]
fresh_full=fresh_selected=retained=0
for row in source_data['sources']:
    n=row['name']; total=row['LF']
    fs=lines(fresh[n],total); old=lines(previous.get(n,[]),total); keep=old-fs
    isfull=len(fs)==total
    if isfull: fresh_full+=len(fs)
    else: fresh_selected+=len(fs)
    retained+=len(keep)
    readrows.append(dict(name=n,copy=row['copy'],LF=total,
                        fresh_ranges=[[lo,min(hi,total)] for lo,hi in fresh[n]],
                        fresh_LF=len(fs),fresh_scope='full' if isfull else 'selected' if fs else 'none',
                        retained_prior_ranges=previous.get(n,[]),retained_disjoint_LF=len(keep),
                        covered_distinct_LF=len(fs|old),adopted_scope=roles[n]))
save('source-reading-and-scope.json',{
    'sources':readrows,'source_count':len(readrows),
    'totals':dict(fresh_full_LF=fresh_full,fresh_selected_LF=fresh_selected,
                  retained_disjoint_LF=retained,covered_distinct_LF=fresh_full+fresh_selected+retained),
    'primary_reading':'No new primary web reading. Exact previously reviewed DSS finite-field interface inherited through AE/NQ; no full primary proof re-audit claimed.',
    'snapshot_scope':'LP and two ancillary exact bodies checked against existing saved head/tree; not a new GET.',
    'source_roles':'No copied source or review supplies a new independent BW vote.',
    'search_scope':'Bounded local text searches and the specified selected source passages; no whole-repository absence or priority claim.'
})
save('metadata-execution.json',{
    'metadata_successful_invocations':3,'metadata_failed_invocations':0,
    'mathematical_programs':0,'received_helpers_executed':0,
    'operations':[
        'uv run --no-project python inline: saved snapshot structure and LP byte/Git identities',
        'uv run --no-project python inline: exact source copying and saved-tree LP membership',
        'uv run --no-project python bounded-window-linear-ui-followup/freeze-author-metadata.py'
    ],
    'read_only_navigation_failures':1,
    'navigation_detail':'Assumed local .git absent; no mutation or source premise resulted.',
    'old_packets_changed':False,'repository_or_remote_mutation':False
})

# Recheck every unchanged original copied source and the already accepted FUI freezes.
for row in source_data['sources']:
    assert (O/row['copy']).read_bytes()==Path(row['source']).read_bytes()
assert identity(B/'full-target-linear-ui-followup/freeze.json','')['sha256']=='6d19ec2f35b66283280703a6fa829da0f3c4447de02457806c76234b609182b4'
assert identity(B/'full-target-linear-ui-continuation-review/freeze.json','')['sha256']=='742f5851a512fe46b61fcc2b2e51cb66878c2c4cc2101a1f116a60ab4bc0432b'
main='spatial-budget-for-full-target-predictor.md'
mainid=identity(O/main,main)
assert mainid['CR']==0
objects=[identity(p,str(p.relative_to(O))) for p in sorted(O.rglob('*')) if p.is_file()]
save('freeze.json',{
    'schema':'BW-author-freeze-v1','unit':'Ising 3.3.3','author':'/root/foundation_audit',
    'status':'AUTHOR_FROZEN_REQUIRES_COMPLETE_NONAUTHOR_REVIEW',
    'main':mainid,'bound_count':len(objects),'packet_count':len(objects)+1,
    'source_count':len(source_data['sources']),'mathematical_programs':0,
    'received_helpers_executed':0,'new_independent_review_votes':0,
    'metadata_successful_invocations':3,'objects':objects
})
print(json.dumps({'main':mainid,'freeze':identity(O/'freeze.json','freeze.json'),
                  'bound_count':len(objects),'packet_count':len(objects)+1,
                  'source_count':len(source_data['sources']),
                  'reading':dict(fresh_full=fresh_full,fresh_selected=fresh_selected,retained_disjoint=retained)},
                 ensure_ascii=False,indent=2))
