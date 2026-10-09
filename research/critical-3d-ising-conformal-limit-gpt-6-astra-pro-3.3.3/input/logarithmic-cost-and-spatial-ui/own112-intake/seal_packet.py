"""Freeze this read-only intake. Metadata only; no mathematical program."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
BASE=Path(__file__).resolve().parent
def identity(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
assert not (BASE/'freeze.json').exists(),'Do not overwrite an existing freeze.'
comparisons=json.loads((BASE/'comparison-identities.json').read_text())['sources']
fresh=sum(b-a+1 for s in comparisons for a,b in s['fresh_selected_LF'])
retained=sum(b-a+1 for s in comparisons for a,b in s['retained_disjoint_LF'])
assert fresh==441 and retained==276
full=[{'key':key,'local':'sources/'+key+'.md','fresh_complete_LF':[[1,n]],'LF':n}
      for key,n in [('SWQ',327),('SWQ-review',153),('report',152),('audit',15)]]
dump(BASE/'read-scope.json',{
    'reader':'/root/new_unit_intake','task':'SWQ112 bounded readonly intake',
    'fresh_complete_sources':full,'fresh_complete_LF':647,
    'comparison_sources':comparisons,'fresh_selected_comparison_LF':fresh,
    'retained_disjoint_comparison_LF':retained,
    'explicit_unread_ranges':{'NC':[[96,207]],'FUI-review':[[36,105]]},
    'metadata_scope':['six actual immutable GETs; full byte identity',
       'four embedded raw objects; full byte identity, metadata semantic fields bounded',
       'two exact canonical LF3-4 navigation maps','source-ledger keys and role/comparison fields',
       'comparison source freezes; exact object identity, not semantic read of every member'],
    'roles':{'intake':'existing AE reviewer and FUI author; no SWQ proof/review contribution',
       'SWQ_author':'coordinating /root as named in the parallel stream original',
       'SWQ_reviewer':'/root/review_native_initial_cost; IFP author and previous UT/WTC reviewer',
       'FUI_author':'/root/new_unit_intake','FUI_reviewer':'/root/foundation_audit; prior NQ/AE author and NC coauthor'},
    'new_independent_review_votes':0,'mathematical_programs':0,
    'metadata_python_invocations':4,'immutable_file_GETs':6,
    'received_helpers_run':0,'Forum_accesses':0,'external_messages':0,
    'repository_or_remote_mutations':0,
    'warnings':['No all-strength unsigned-to-signed unsupported-target extension is proved by this intake.',
                'The complete full-target random-square obligation is only budgetedly paid by FUI.',
                'Fixed-R all-real estimates do not extend the specified SQ asymptotic quantifiers.',
                'Raw/canonical duplicates and copied full files do not inflate reading counts.']})
objects=[]
for p in sorted(BASE.rglob('*')):
    if p.is_file():objects.append({'path':str(p.relative_to(BASE)),**identity(p.read_bytes())})
freeze={'schema':'SWQ112-readonly-intake-freeze-v1','unit':'Ising 3.3.3',
        'agent':'/root/new_unit_intake','frozen_at':datetime.now(timezone.utc).isoformat(),
        'fixed_ref':'03cb5fa5c338000087be87598de93e48d2e1eb98',
        'true_tree':'c067ffa50e0be40de616cbb4850a408c672e2563',
        'status':'bounded source intake; zero new theorem or review vote',
        'bound_count':len(objects),'objects':objects}
dump(BASE/'freeze.json',freeze)
for r in objects:
    assert identity((BASE/r['path']).read_bytes())=={k:v for k,v in r.items() if k!='path'}
print(json.dumps({'files':len(objects)+1,'bound':len(objects),
    'main':identity((BASE/'intake.md').read_bytes()),
    'freeze':identity((BASE/'freeze.json').read_bytes()),
    'fresh_full_LF':647,'fresh_selected_LF':441,'retained_disjoint_LF':276,
    'GETs':6,'metadata_python_invocations':4,'mathematical_programs':0,
    'all_bound_readback_exact':True},ensure_ascii=False,indent=2))
