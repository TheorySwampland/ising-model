"""Seal the bounded source-intake packet; identity-only, no mathematical test."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
assert not (BASE/'freeze.json').exists(), 'Do not overwrite a frozen intake.'
old_scope_path=ROOT/'original-q-spatial-occupation-followup/sources-and-read-scope.json'
old_scope=json.loads(old_scope_path.read_text())
old_sources={x['key']:x for x in old_scope['sources']}
(BASE/'comparison-sources').mkdir(exist_ok=True)
specs=[('HSA','original-q-spatial-occupation-followup/sources/HSA.md',[[1,163]],[[164,309]]),
       ('HSA-review','original-q-spatial-occupation-followup/sources/HSA-review.md',[],[[1,252]]),
       ('BAC','original-q-spatial-occupation-followup/sources/BAC.md',[[153,209],[266,340]],[[1,152],[210,265],[341,350]]),
       ('BAC-review','original-q-spatial-occupation-followup/sources/BAC-review.md',[],[[1,251]]),
       ('RM-v2','proper-q-root-moment-followup-v2/proper-q-root-mass-second-moment.md',[[1,75]],[[76,267]])]
rows=[]
for key,rel,fresh,retained in specs:
    original=ROOT/rel
    b=original.read_bytes()
    i=ident(b)
    if key in old_sources:
        for field in ['bytes','LF','CR','sha256','git_blob']:
            assert i[field]==old_sources[key][field]
    else:
        assert i['sha256']=='152a10a98c0687b4d6c574cc85c0c031ebe3b23e2df31206dd8c6a5977007b92'
        assert i['git_blob']=='252cbc95d8e63be2d4be6e1d1d18e6759c90f2d8'
    destination=BASE/'comparison-sources'/(key+'.md')
    destination.write_bytes(b)
    rows.append({'key':key,'local':str(destination.relative_to(BASE)),
                 'original':str(original),'identity':i,
                 'fresh_selected_LF':fresh,'retained_disjoint_LF':retained,
                 'prior_locator':old_sources.get(key,{'version':'separately frozen RM-v2; prior author scope',
                       'freeze':str(ROOT/'proper-q-root-moment-followup-v2/freeze.json')})})
(BASE/'comparison-sources/SO-source-ledger.json').write_bytes(old_scope_path.read_bytes())
dump(BASE/'comparison-identities.json',{'objects':rows,
      'old_locator_ledger':{'local':'comparison-sources/SO-source-ledger.json',
                           'original':str(old_scope_path),**ident(old_scope_path.read_bytes())},
      'note':'Existing peer/main reviews are retained scope, not new review votes.'})
acq=json.loads((BASE/'acquisition-identities.json').read_text())
snapshot=json.loads((ROOT/'space-root-moments-preparation-parent.json').read_text())
paths={r['repo_path'] for r in acq['objects']}
dump(BASE/'fixed-snapshot-bindings.json',{'head':snapshot['head'],
     'commit':snapshot['commit'], 'true_tree':snapshot['commit']['tree']['sha'],
     'full_tree_was_truncated':snapshot['tree']['truncated'],
     'selected_path_rows':[r for r in snapshot['tree']['tree'] if r['path'] in paths],
     'snapshot_acquired_by':'root; no new snapshot GET by this intake',
     'source_snapshot_identity':ident((ROOT/'space-root-moments-preparation-parent.json').read_bytes())})
full=[{'key':k,'path':'sources/'+k+'.md','fresh_full_LF':[[1,n]],'LF':n}
      for k,n in [('CGP',218),('CGP-review',143),('report',113),('audit',13)]]
fresh=sum(b-a+1 for r in rows for a,b in r['fresh_selected_LF'])
retained=sum(b-a+1 for r in rows for a,b in r['retained_disjoint_LF'])
assert fresh==370 and retained==1059
dump(BASE/'read-scope.json',{
    'reader':'/root/new_unit_intake','task':'bounded readonly CGP111 intake',
    'new_independent_review_votes':0,'fresh_complete_sources':full,
    'fresh_complete_LF':487,'fresh_selected_comparison_LF':fresh,
    'retained_disjoint_comparison_LF':retained,'comparison_objects':rows,
    'canonical_raw_dedup':'CGP and review canonical LF3-4 are only publication navigation; raw duplicates not recounted.',
    'display_truncation_repair':'Initial combined output truncated within review intro; then review LF1-78 and79-143 fully redisplayed and read.',
    'metadata_scope':['six GET objects full byte identities','six embedded historical raw byte identities',
                      'canonical-to-raw exact maps','unique raw v1-v2 changed LF142 displayed and read',
                      'source-identities keys/roles/paths and archive metadata bounded inspection'],
    'not_claimed':['whole semantic reading of historical author/reviewer metadata',
                   'new firsthand full reading of P40 OT/ST/SG, CT, OC or every PCC ancestor',
                   'inherited reading totals or review votes from CGP author/reviewer/root',
                   'mathematical testing by metadata scripts'],
    'mathematical_programs':0,'metadata_python_invocations':5,
    'immutable_file_GETs':6,'received_helpers_run':0,'Forum_accesses':0,
    'external_messages':0,'repository_or_remote_mutations':0})
bound=[]
for path in sorted(BASE.rglob('*')):
    if path.is_file():
        bound.append({'path':str(path.relative_to(BASE)),**ident(path.read_bytes())})
freeze={'schema':'readonly-intake-freeze-v1','unit':'Ising 3.3.3',
        'agent':'/root/new_unit_intake','frozen_at':datetime.now(timezone.utc).isoformat(),
        'scope':'CGP batch111 bounded intake; no new review vote or mathematical theorem',
        'fixed_ref':snapshot['head'],'true_tree':snapshot['commit']['tree']['sha'],
        'bound_count':len(bound),'objects':bound}
dump(BASE/'freeze.json',freeze)
for row in bound:
    assert ident((BASE/row['path']).read_bytes())=={k:v for k,v in row.items() if k!='path'}
print(json.dumps({'files':len(bound)+1,'bound':len(bound),
      'main':ident((BASE/'intake.md').read_bytes()),
      'freeze':ident((BASE/'freeze.json').read_bytes()),
      'mathematical_programs':0,'metadata_python_invocations':5,
      'immutable_file_GETs':6,'all_bound_readback_exact':True},ensure_ascii=False,indent=2))
