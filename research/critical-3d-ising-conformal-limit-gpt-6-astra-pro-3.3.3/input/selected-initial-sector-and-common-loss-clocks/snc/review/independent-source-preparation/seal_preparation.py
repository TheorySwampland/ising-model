from pathlib import Path
import json, hashlib, shutil

B = Path('/workspace/scratch/028fc82c1e64')
D = Path(__file__).resolve().parent
O = B / 'selected-scale-native-capture-frontier'
assert not (D / 'freeze.json').exists()
def identity(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,o):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def copy(p,q):
    q.parent.mkdir(parents=True,exist_ok=True)
    if q.exists():
        assert p.read_bytes()==q.read_bytes()
        return
    shutil.copyfile(p,q)
    assert p.read_bytes()==q.read_bytes()
def check(b,e):
    got=identity(b)
    for k in ('bytes','LF','CR','sha256','git_blob'):
        if k in e: assert got[k]==e[k],(k,got[k],e[k])
    return got

records=[]
old=json.loads((O/'source-preparation/identities-and-reading.json').read_text())
retained={'SIE':B/'own126-initial-excess-intake/sources/main.md',
 'SIE-review':B/'own126-initial-excess-intake/sources/review.md',
 'LH':B/'late-source-hit-frontier-followup/minimal-source-hit-lift-of-the-original-late-chi.md',
 'CE':B/'late-source-hit-frontier-followup/source-preparation/sources/CE.md',
 'SSW':B/'late-source-hit-frontier-followup/source-preparation/sources/SSW.md',
 'SSW-review':B/'late-source-hit-frontier-followup/source-preparation/sources/SSW-review.md',
 'PCC':B/'proper-q-root-moment-followup/sources/PCC.md',
 'PCC-review':B/'proper-q-root-moment-followup/sources/PCC-review.md'}
for e in old:
    name=e['name']; p=O/'source-preparation'/e['file']; b=p.read_bytes(); ident=check(b,e)
    original=retained.get(name,Path(e['original']))
    assert b==original.read_bytes()
    copy(p,D/'sources'/f'{name}.md')
    records.append({'name':name,'file':f'sources/{name}.md','copied_from':str(p),'independently_matched_original':str(original),'reference':e['reference'],**ident,
      'fresh_complete_LF':0 if name in retained else ident['LF'],'retained_complete_LF':ident['LF'] if name in retained else 0,
      'fresh_ranges':[] if name in retained else [[1,ident['LF']]],'retained_ranges':[[1,ident['LF']]] if name in retained else [],
      'reader':'/root/new_unit_intake','scope':'complete source body; no inherited deeper reading'} )
for p in sorted((O/'source-preparation/bindings').glob('*.json')):
    copy(p,D/'bindings'/p.name)

late=json.loads((O/'late-old-sources/identities.json').read_text())
late_names={'ns-bounded-prefix-response-comparison.md':'PQ','review-p44-bounded-response-and-common-potential.md':'P44-review','review-p45-bounded-current-event.md':'P45-review'}
for e in late:
    fname=e.get('file') or e.get('path') or e.get('name')
    fname=Path(fname).name
    if fname not in late_names: continue
    name=late_names[fname]; p=O/'late-old-sources'/fname; ident=check(p.read_bytes(),e)
    copy(p,D/'sources'/f'{name}.md')
    copy(O/'late-old-sources'/(fname+'.GET.json'),D/'acquisition'/(name+'.inherited-GET.json'))
    records.append({'name':name,'file':f'sources/{name}.md','copied_from':str(p),'reference':'2a681a4494ab5998af53f098089fd44e6938eaac',**ident,
       'fresh_complete_LF':ident['LF'],'retained_complete_LF':0,'fresh_ranges':[[1,ident['LF']]],'retained_ranges':[],
       'reader':'/root/new_unit_intake','scope':'complete main/review; reviewers deeper sources not inherited'})
assert len(records)==14
copy(O/'late-old-sources/identities.json',D/'bindings/late-identities.json')

sui=json.loads((O/'concurrent-SUI/identities.json').read_text())
for e in sui:
    name='SUI-review' if e['file'].startswith('review-') else 'SUI'
    p=O/'concurrent-SUI'/e['file']; ident=check(p.read_bytes(),e)
    copy(p,D/'sources'/f'{name}.md')
    copy(O/'concurrent-SUI'/(e['file']+'.GET.json'),D/'acquisition'/(name+'.inherited-GET.json'))
    records.append({'name':name,'file':f'sources/{name}.md','copied_from':str(p),'reference':'1c3a6cbe255be6c3823fcbd6295b958ee398ffc3','url':e['url'],**ident,
       'fresh_complete_LF':ident['LF'],'retained_complete_LF':0,'fresh_ranges':[[1,ident['LF']]],'retained_ranges':[],
       'reader':'/root/new_unit_intake','scope':'complete canonical source body; no fresh deeper source/primary audit'})

# Recover the exact newly fetched metadata body, removing no source byte.
receipt=json.loads((D/'acquisition/SUI-source-identities.GET.json').read_text())
meta_string=receipt['structuredContent']['content']
(D/'bindings/SUI-source-identities.json').write_bytes(meta_string.encode())
meta=json.loads(meta_string)
main=(D/'sources/SUI.md').read_bytes(); mp=meta['canonical_maps'][0]
prefix=mp['prefix_exact'].encode(); assert main.startswith(prefix)
raw=main[len(prefix):]; check(raw,mp['source_identity'])
assert identity(raw)['git_blob']==mp['source_blob']
(D/'bindings/SUI-author-main-recovered.md').write_bytes(raw)
assert identity((D/'sources/SUI-review.md').read_bytes())['git_blob']==meta['canonical_maps'][1]['source_blob']

sp=B/'minimal-source-hit-and-late-chi-lift-upload1-parent.json'
snap=json.loads(sp.read_text()); assert snap['head']=='1c3a6cbe255be6c3823fcbd6295b958ee398ffc3'
assert snap['commit']['tree']['sha']=='69b2aef4a8aee5a927ad111e921c33113647fbf8'
tree=snap['tree']; assert tree['truncated'] is False
entries={e['path']:e for e in tree['tree']}
paths=[m['path'] for m in meta['canonical_maps']]+[x['path'] for x in meta['four_frozen_objects']]
meta_path='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/initial-likelihood-positive-density/source-identities.json'
paths.append(meta_path)
assert entries[meta['canonical_maps'][0]['path']]['sha']==identity(main)['git_blob']
assert entries[meta['canonical_maps'][1]['path']]['sha']==identity((D/'sources/SUI-review.md').read_bytes())['git_blob']
assert entries[meta_path]['sha']==identity(meta_string.encode())['git_blob']
for e in meta['four_frozen_objects']: assert entries[e['path']]['sha']==e['blob_sha']
dump(D/'bindings/SUI-snapshot-projection.json',{'snapshot':str(sp),'snapshot_identity':identity(sp.read_bytes()),'head':snap['head'],'commit_tree':snap['commit']['tree'],'truncated':tree['truncated'],'entries':[entries[p] for p in paths],
    'read_scope':'Three retrieved/copied bodies checked; four archive leaves metadata-only except recovered main. No full repo traversal or independent commit hash claim.'})
dump(D/'bindings/SUI-canonical-map.json',{'canonical':identity(main),'prefix':identity(prefix),'recovered_author':identity(raw),'review':identity((D/'sources/SUI-review.md').read_bytes()),'method':'exact status prefix removed; raw author hash/blob matched published record','historical_review':'one independent NI review, zero required revisions; labels not identified with this thread'})

for name,p in {
 'own126-read-scope.json':B/'own126-initial-excess-intake/read-scope.json',
 'LH-retained-read-scope.json':B/'late-source-hit-frontier-followup/source-preparation/read-scope.json',
 'PCC-own-reader-intake.md':B/'proper-q-root-moment-followup/own110-intake/intake.md',
 'LH-review-v2-correction.json':B/'late-source-hit-frontier-continuation-review-v2/correction.json',
 }.items(): copy(p,D/'retained-evidence'/name)

fresh=sum(e['fresh_complete_LF'] for e in records); ret=sum(e['retained_complete_LF'] for e in records)
assert (len(records),fresh,ret)==(16,1726,2179)
dump(D/'identities.json',records)
dump(D/'read-scope.json',{'reader':'/root/new_unit_intake','candidate_access':False,'candidate_formula_received_or_supplied':False,
 'complete_source_objects':16,'fresh_complete_LF':fresh,'retained_complete_LF':ret,'total_complete_LF':fresh+ret,
 'source_scope':records,'metadata_scope':['Exact copied bindings checked for used objects only.','SUI source-identities complete returned JSON displayed and read as metadata; original embedded ancestors not freshly read.','Parent snapshot: commit/tree metadata and seven path entries projected; no fresh all-tree body reading.','Own124 intake LF1–60 selected for mapping context, not a new full reading.','LH-v2 correction full metadata read.','Other actor read-scope declarations stay attributed.'],
 'not_read':['SNC candidate, review-request and contribution ledger','FP standalone proof/ledger','SUI full archived author/reviewer metadata bodies or fresh ancestor primary paper','No unrelated sources, Forum, AGENTS2 or received-helper bodies executed'],
 'roles':['LH and RM author; earlier PR/other current-interface review roles retained','Own126 and PCC source-intake reader, not new ancestor reviewer','SUI archived NI/root roles not mapped to this thread'],
 'new_review_votes':0,'new_ancestor_votes':0})
dump(D/'execution.json',{'mathematical_programs':0,'enumerations':0,'simulations':0,'received_helpers_executed':0,
 'new_fixed_ref_GET_successes':1,'new_fixed_ref_GET_failures':0,'inherited_GET_receipts_copied':5,
 'self_written_uv_metadata_successes_including_this_seal':1,'self_written_uv_metadata_failures':1,
 'metadata_failure_detail':'Initial seal attempt stopped before freeze while resolving late identities filename: actual field name was name, not file/path. Eleven sources and six old binding copies had been written only inside this new packet. Retry verifies those exact copies; no old objects changed. One intervening patch attempt failed exact-line matching without changes, then succeeded.',
 'shell_scope':'Only rg inventory, wc and bounded sed/cat/head of authorized old sources, metadata and own retained scope. Outputs used as fresh full reading were untruncated. No candidate bodies opened.',
 'independence':'No new SNC proof or formula received, provided or reviewed before freeze. Source filename inventory alone not proof exposure.',
 'writes':'New source-preparation directory only; old source objects rechecked unchanged; no repository/remote mutations.'})
for e in records: assert (D/e['file']).read_bytes()==Path(e['copied_from']).read_bytes()
files=[{'path':str(p.relative_to(D)),**identity(p.read_bytes())} for p in sorted(D.rglob('*')) if p.is_file() and p.name!='freeze.json']
dump(D/'freeze.json',{'status':'INDEPENDENT_OLD_SOURCE_PREPARATION_BEFORE_SNC','reader':'/root/new_unit_intake','new_votes':0,'mathematical_programs':0,'received_helpers':0,'objects':files,'bound_count':len(files),'packet_count':len(files)+1})
for e in files: assert identity((D/e['path']).read_bytes())=={k:e[k] for k in identity(b'')}
print(json.dumps({'main':identity((D/'source-preparation.md').read_bytes()),'freeze':identity((D/'freeze.json').read_bytes()),'files':len(files)+1,'bound':len(files),'fresh_LF':fresh,'retained_LF':ret},indent=2))
