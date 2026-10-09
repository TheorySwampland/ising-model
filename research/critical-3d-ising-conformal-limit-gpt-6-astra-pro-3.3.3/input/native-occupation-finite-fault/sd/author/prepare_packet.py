from pathlib import Path
import hashlib, json, shutil, sys
BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = Path(__file__).resolve().parent
def identity(p):
    b = p.read_bytes()
    return {'bytes':len(b), 'LF':b.count(b'\n'), 'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(name, data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
if (HERE/'freeze.json').exists():
    raise SystemExit('Frozen packet: no mutation permitted by this helper.')
if '--freeze' in sys.argv:
    objs=[{'path':str(p.relative_to(HERE)),**identity(p)}
          for p in sorted(HERE.rglob('*')) if p.is_file()]
    dump('freeze.json', {'unit':'Ising 3.3.3','label':'SD author v1',
        'author':'/root/new_unit_intake','date_UTC':'2026-10-09',
        'main':'spatial-deweighting-of-native-core-information.md',
        'status':'author frozen; requires complete separate nonauthor review',
        'mathematical_program_runs':0,'received_helpers_executed':0,
        'new_independent_review_votes':0,'bound_count':len(objs),
        'packet_count_including_freeze':len(objs)+1,'objects':objs,
        'limits':'Original normalized NS Q, complete original Gaussian, all real R>=R0. Origin deweighting only; core penalty and likelihood-prefix cap remain.'})
    print(json.dumps({'freeze':identity(HERE/'freeze.json'),'bound':len(objs),
                      'files':len(objs)+1,'main':identity(HERE/'spatial-deweighting-of-native-core-information.md')},indent=2))
    raise SystemExit
(HERE/'sources').mkdir(exist_ok=True)
(HERE/'provenance').mkdir(exist_ok=True)
maps={
'DG.md':'finite-deletion-geometry-followup/linear-finite-deletion-and-core-kl.md',
'DG-review.md':'finite-deletion-geometry-review/review-linear-finite-deletion-and-core-kl.md',
'CO.md':'finite-deletion-geometry-followup/sources/CO.md',
'CO-review.md':'finite-deletion-geometry-followup/sources/CO-review.md',
'WS.md':'finite-deletion-geometry-followup/sources/WS.md',
'WS-review.md':'finite-deletion-geometry-followup/sources/WS-review.md',
'GW.md':'raw-gaussian-positive-time-interface/sources/growing-scale-defect-propagation.md',
'GW-review.md':'raw-gaussian-positive-time-interface/sources/review-growing-scale-defect-propagation.md'}
for name,rel in maps.items():
    shutil.copyfile(BASE/rel,HERE/'sources'/name)
for tag,rel in [('DG-author-freeze.json','finite-deletion-geometry-followup/freeze.json'),
                ('DG-review-freeze.json','finite-deletion-geometry-review/freeze.json')]:
    shutil.copyfile(BASE/rel,HERE/'provenance'/tag)
checks=[]
for rel in ['finite-deletion-geometry-followup/freeze.json','finite-deletion-geometry-review/freeze.json']:
    p=BASE/rel; d=json.loads(p.read_text())
    for obj in d['objects']:
        ip=identity(p.parent/obj['path'])
        for k in ['bytes','LF','CR','sha256','git_blob']:
            if k in obj: assert ip[k]==obj[k], (rel,obj['path'],k,ip[k],obj[k])
    checks.append({'freeze_path':rel,'freeze_identity':identity(p),'bound_objects_verified':len(d['objects'])})
snapshot_path=BASE/'ck-payment-initial-parent.json'
snap=json.loads(snapshot_path.read_text())
assert snap['commit']['tree']['sha']=='5a8b6d9376fe6e0ec936f057ae774ae08b990cb9'
assert not snap['tree']['truncated']
entries={x['path']:x for x in snap['tree']['tree']}
U='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/'
P='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/'
remote={'CT.md':U+'component-containment-and-reflected-hilbert-tails.md',
        'CT-review.md':U+'review-component-containment-and-reflected-hilbert-tails.md',
        'GW.md':P+'growing-scale-defect-propagation.md',
        'GW-review.md':P+'review-growing-scale-defect-propagation.md'}
bindings=[]
for name,path in remote.items():
    p=HERE/'sources'/name; ip=identity(p); entry=entries[path]
    assert entry['sha']==ip['git_blob'] and entry['size']==ip['bytes']
    bindings.append({'packet_path':'sources/'+name,'repository_path':path,'tree_entry':entry,**ip,
                     'new_fetch':name.startswith('CT')})
dump('provenance/pinned-source-bindings.json', {
    'commit':'a2987e7758971981e5e54d410fc81885e17b1cd6',
    'true_tree':snap['commit']['tree']['sha'],
    'snapshot_local_path':str(snapshot_path),'snapshot_identity':identity(snapshot_path),
    'tree_entry_count':len(entries),'tree_truncated':False,
    'scope':'Reused previously fetched complete root snapshot, checked exact selected entries. No new complete-tree API read.',
    'new_raw_GitHub_GETs':2,'bindings':bindings})
rows=[]
fresh={'DG.md':201,'DG-review.md':139,'GW.md':1018,'GW-review.md':189,'CT.md':243,'CT-review.md':296}
retained={'CO.md':236,'CO-review.md':138,'WS.md':210,'WS-review.md':104}
uses={
'DG.md':'DG13-18: linear-deletion local secant, source-square loss and marked Gaussian first moments. Complete original scopes retained.',
'DG-review.md':'Complete final nonauthor PASS by root, zero mandatory corrections. Status and input verification only; no new vote.',
'CO.md':'CO8-9 pathwise and general deterministic f occupation, original reference normalization and limits; additional marked factor reconstructed here.',
'CO-review.md':'Complete retained nonauthor review; no new ancestor vote.',
'WS.md':'WS4-5 original Gaussian maximum and variance comparisons, used through the reviewed DG marked-moment calculation.',
'WS-review.md':'Complete retained review; no new ancestor vote.',
'CT.md':'CT2-4 all-real critical sliding and Gaussian normalization. Other component and plane conclusions context only.',
'CT-review.md':'Complete review and its precise primary reading scope, not inherited as fresh primary-paper reading.',
'GW.md':'GW4b-4c all-real lambda sliding and uniform shifted Gaussian sum. Later propagation and scalar examples not premises.',
'GW-review.md':'Complete final review of GW including the lambda-sliding reconstruction; no new ancestor vote.'}
for name in sorted(fresh|retained):
    ip=identity(HERE/'sources'/name)
    expected=(fresh|retained)[name]
    assert ip['LF']==expected
    row={'path':'sources/'+name,**ip,'use':uses[name],
         'textual_scope':'fresh complete' if name in fresh else 'retained complete at exact identity',
         'complete_LF':expected}
    if name=='CO.md':
        row['additional_fresh_selected_ranges']=[[80,190]]
        row['additional_fresh_unique_LF']=111
    if name in maps:row['copied_from_local']=str(BASE/maps[name])
    if name in remote:row['fixed_repository_path']=remote[name]
    rows.append(row)
dump('sources-and-scope.json', {
    'unit':'Ising 3.3.3','author':'/root/new_unit_intake','date_UTC':'2026-10-09',
    'fresh_complete_source_LF':sum(fresh.values()),
    'retained_complete_source_LF_before_selected_reread':sum(retained.values()),
    'additional_CO_selected_reread_LF':111,
    'fresh_unique_source_LF_including_CO_selected':sum(fresh.values())+111,
    'retained_only_source_LF':sum(retained.values())-111,
    'total_distinct_source_LF':sum(fresh.values())+sum(retained.values()),
    'source_objects':rows,
    'roles':{'SD_author':'/root/new_unit_intake',
       'SD_root_role':'Question and source/navigation coordination, then received independently derived formulas; no SD proof contribution.',
       'reviewer_requirement':'Separate complete nonauthor review required for SD.',
       'ancestor_roles':'SD author is CP/HC author and UG reviewer; CO, DG, GW, CT and their reviewers retain their own credit. Zero new ancestor votes.',
       'DG_status_order':'Initial SD derivation announcement recorded DG pending. Its actual completed PASS review was then read in full and its freeze identity verified before SD freeze.'},
    'reading_limits':'No fresh full primary-paper audit. CT/GW primary input retained through exact adopted manuscripts and reviews. No whole-repository priority search. No JPA, TIP or posterior theorem premise.',
    'metadata_display_scope':'One accidental display of the large RG acquisition JSON was truncated; no mathematical or metadata reading credit is assigned to its hidden/truncated content. DG review was subsequently read standalone in full. Sources above were individually read to their stated ranges.'})
dump('identity-verification.json', {'verified_ancestor_freezes':checks,
    'selected_snapshot_bindings':'provenance/pinned-source-bindings.json',
    'source_copy_count':len(rows),'new_CT_raw_retrieval_count':2,
    'mathematical_program_runs':0,'received_helpers_executed':0,
    'verification_type':'Byte lengths, LF/CR, SHA256 and Git blob identity only; not mathematical evidence.'})
print(json.dumps({'prepared_source_objects':len(rows),'verified_ancestor_freezes':checks,
                  'fresh_complete_source_LF':sum(fresh.values()),'fresh_unique_including_CO':sum(fresh.values())+111,
                  'retained_only_LF':sum(retained.values())-111},indent=2))
