"""Own106/107 provenance only; no received helper or mathematical program."""
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
BASE=HERE.parent
def ident(path):
    b=path.read_bytes()
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def put(path,b):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists(): assert path.read_bytes()==b,str(path)
    else: path.write_bytes(b)
def js(path,obj): put(path,(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode())

acq=json.loads((HERE/'acquisition.json').read_text())
binding=json.loads((HERE/'snapshot-binding.json').read_text())
commit=json.loads(acq['commit_response']['structuredContent']['content'])
assert commit['sha']==acq['ref']==binding['head']=='9d7a97e419f894315d7f5bdb63cc441cda47dfc8'
assert commit['tree']['sha']==acq['true_tree']==binding['tree_sha']=='9658c00a29cbe8fb988defb3e9c86efb1c2a1e2e'
assert binding['tree_truncated'] is False
prefix='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/'
leaves={e['path']:e for e in binding['selected_leaves']}
canonical=[]
rawrows=[]
for row in acq['files']:
    p=HERE/'sources'/row['path']; assert p.read_bytes()==row['content'].encode()
    got=ident(p); assert got['git_blob']==row['sha']==leaves[prefix+row['path']]['sha']
    canonical.append(dict(path=str(p.relative_to(HERE)),repository_path=prefix+row['path'],
                          ref=acq['ref'],true_tree=acq['true_tree'],**got))
    if row['path'].endswith('frozen-manuscripts.json'):
        archive=json.loads(row['content']); group=Path(row['path']).parent.name
        for item in archive['raw_objects']:
            rp=HERE/'raw'/group/item['logical_file'];assert rp.read_bytes()==item['content'].encode()
            ri=ident(rp)
            assert all(ri[k]==item[k] for k in ['bytes','LF','sha256'])
            assert ri['git_blob']==item['blob_sha']
            rawrows.append(dict(path=str(rp.relative_to(HERE)),group=item['group'],role=item['role'],**ri))
assert len(canonical)==12 and len(rawrows)==12

mapping=[]
names={
 'IFP':('innovation-flow-poincare-and-centered-source-variance.md','all-strength-tail-intake','IFP106'),
 'WTC':('source-tail-posterior-tensors-in-partial-windows.md','all-strength-tail-intake','WTC106'),
 'SOC':('spin-operator-ceiling-for-direct-allocation-certificates.md','spin-operator-ceiling-intake','SOC107')}
for group,(name,archive,stem) in names.items():
    for role,filename in [('main',name),('review','review-'+name)]:
        cp=HERE/'sources/work'/filename;rp=HERE/'raw'/archive/(stem+'_'+role)
        lines=cp.read_bytes().splitlines(keepends=True)
        assert lines[1].startswith(b'Publication navigation:') and lines[2]==b'\n'
        restored=b''.join(lines[:1]+lines[3:])
        assert restored==rp.read_bytes(),filename
        mapping.append(dict(group=group,role=role,canonical=str(cp.relative_to(HERE)),
                            raw=str(rp.relative_to(HERE)),removed_canonical_LF=[2,3],
                            full_bytes_equal_after_only_two_navigation_lines_removed=True,
                            all_mathematical_text_preserved=True,
                            canonical_identity=ident(cp),raw_identity=ident(rp)))

comparison=[]
specs=[
 ('AH.md','posterior-hessian-continuation/all-strength-raw-hessian-via-innovations.md','477b8c99a1fd291dcf8ce47311d298c621587ac685204bcb4b134bfce04e231e'),
 ('AH-review.md','posterior-hessian-continuation-review/review-all-strength-raw-hessian-via-innovations.md','17d1319623eb1c9c2302475b8b2c3fcb1cca3737cdd4edd491dc9bdd8b073e7b'),
 ('PAT.md','all-strength-even-followup/sources/PAT.md','2bcef9e5eb2b63e111bb9baa602de86ac69db05c0c228ab5c81aa9ea6a9fc535'),
 ('PAT-review.md','all-strength-even-followup/sources/PAT-review.md','bbf0a0690e3534f1b88ce795af2a633c10c83ca46e0198e185c3a1856bdec969'),
 ('AE.md','all-strength-even-followup/all-strength-even-quadratic-prediction.md','d4d13349a6a5b51f2ac2a12702a672446cd151fa2db4f7cd2aa6cee8341b06be'),
 ('AE-review.md','all-strength-even-continuation-review/review-all-strength-even-quadratic-prediction.md','dddd80d2614a90219da5d62e37c4214c783556d3f705d1d1aab8daedeb967baf'),
 ('BS.md','all-strength-even-followup/sources/BS.md','46e11e401897919fad37aa85278dd2a5a3ce6534b5f1419b3f26249e8998ba3b')]
for name,origin,sha in specs:
    p=BASE/origin;assert ident(p)['sha256']==sha
    dst=HERE/'comparison'/name;put(dst,p.read_bytes())
    comparison.append(dict(path=str(dst.relative_to(HERE)),historical_origin=str(p),**ident(dst),
                           retained_complete_read=True,
                           fresh_selected_LF=([[1,90],[120,257]] if name=='AH.md' else []),
                           note=('Own just-completed reviewer report; not an additional AE vote.' if name=='AE-review.md' else 'Historical exact comparison text; no new ancestor review.')))

js(HERE/'source-identities.json',dict(unit='Ising 3.3.3',ref=acq['ref'],true_tree=acq['true_tree'],
    actual_GETs=acq['actual_GETs'],actual_GET_count=13,fresh_tree_GET_count=0,
    tree_provenance='Root supplied complete untruncated posterior-strength-preparation-parent.json; commit independently GET and matched commit.tree.sha.',
    sources=canonical,raw_archive_objects=rawrows,canonical_raw_mapping=mapping,comparison_sources=comparison,
    code_execution_boundary='Archived root_helper_source is data only and was never executed. All hashing uses reviewer-written Python hashlib through uv run.',
    new_independent_review_votes=0,mathematical_program_runs=0,remote_mutations=0))

mainreads=[dict(path=e['path'],ranges_inclusive=[[1,e['LF']]],read='fresh_complete_semantic')
           for e in canonical if not e['path'].endswith('.json')]
assert sum(x['ranges_inclusive'][0][1] for x in mainreads)==1324
assert sum(e['LF'] for e in canonical if '/work/' in e['path'])==904
js(HERE/'read-scope.json',dict(
    reader='new_unit_intake',task='bounded own106/107 intake, not new complete independent review',
    fresh_canonical_complete=mainreads,fresh_canonical_LF=1324,
    mathematical_main_and_review_LF=904,report_and_audit_LF=420,
    fresh_comparison_selected={'comparison/AH.md':[[1,90],[120,257]]},fresh_comparison_selected_LF=228,
    total_fresh_distinct_semantic_LF=1552,
    retained_comparison_full=[dict(path=x['path'],LF=x['LF']) for x in comparison],
    archive_scope={'complete_bytes_obtained_and_verified':True,'all_raw_object_identity_checks':12,
                   'math_body_read_via_exact_canonical_mapping':6,
                   'raw_author_and_review_metadata_semantic_complete_reads':0,
                   'archive_outer_roles_and_chronology_read':True,
                   'received_helper_executions':0},
    not_claimed=['own108 mathematical proof reading','fresh whole PS/CB/GA or CM ancestors',
                 'historical fixed-patch/single-pin card firsthand whole reading',
                 'new external DSS or infrared primary reading','any new nonauthor review vote'],
    mathematical_program_runs=0,
    notes=['A full hash does not mean a semantic full read.','No author or other reviewer reading is inherited.','Only preselected fixed-ref files were GET; later main advancement is not ruled out.']))

files=[dict(path=str(p.relative_to(HERE)),**ident(p)) for p in sorted(HERE.rglob('*'))
       if p.is_file() and p!=HERE/'freeze.json']
js(HERE/'freeze.json',dict(unit='Ising 3.3.3',date_utc='2026-10-09',
    status='FROZEN_BOUNDED_READONLY_INTAKE',main='intake.md',ref=acq['ref'],true_tree=acq['true_tree'],
    new_independent_review_votes=0,mathematical_program_runs=0,remote_mutations=0,
    bound_files=len(files),total_files_including_freeze=len(files)+1,objects=files))
for row in files: assert ident(HERE/row['path'])=={k:row[k] for k in ident(HERE/row['path'])}
assert {str(p.relative_to(HERE)) for p in HERE.rglob('*') if p.is_file()}=={x['path'] for x in files}|{'freeze.json'}
print(json.dumps(dict(status='VERIFIED_METADATA_ONLY',files=len(files)+1,bound=len(files),
    intake=ident(HERE/'intake.md'),freeze=ident(HERE/'freeze.json'),canonical_raw_mappings=len(mapping),
    actual_GETs=13,fresh_semantic_LF=1552,mathematical_program_runs=0,new_reviews=0),indent=2))
