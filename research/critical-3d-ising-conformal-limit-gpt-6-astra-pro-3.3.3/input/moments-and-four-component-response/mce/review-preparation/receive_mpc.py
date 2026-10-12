"""Own receipt and exact-copy metadata; no mathematical execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/mce-review-preparation')
BASE = OUT.parent.parent
AUTHOR = BASE/'oct11-selected-spin-route/next-terminal-natural-observation'
MANIFEST = AUTHOR/'mpc-freeze.json'
EXPECTED = 'b5e847045fc7deebac854a9e8352cd2219c644747f5702ba22db4bbf7d4af192'

def ident(b):
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def get(p, expected):
    assert p.is_file() and not p.is_symlink(), str(p)
    b=p.read_bytes()
    m=ident(b)
    for k,v in m.items():
        if k in expected:
            assert expected[k]==v, (str(p), k)
    return b,m

raw,meta=get(MANIFEST, {'sha256':EXPECTED,'bytes':23509,'LF':581})
data=json.loads(raw)
assert data['bound_count']==52 and len(data['bound_objects'])==52
assert data['review_verdicts']==[]
assert data['status']=='author-frozen; complete independent review requested; no verdict'
assert not (OUT/'mpc-receipt.json').exists()
prefixes=[(AUTHOR,'candidate'),(BASE/'oct11-selected-spin-route','prior-selected'),
          (BASE/'oct11-source-response-route','prior-own'),
          (BASE/'oct11-main-frontier-audit','prior-audit')]
mapping=[]
for r in data['bound_objects']:
    p=Path(r['path'])
    assert p.is_absolute() and '..' not in p.parts
    b,m=get(p,r)
    for prefix,group in prefixes:
        if p.is_relative_to(prefix):
            rel=Path('received-mpc')/group/p.relative_to(prefix)
            break
    else:
        raise AssertionError('Unexpected delivered path: '+str(p))
    q=OUT/rel
    q.parent.mkdir(parents=True,exist_ok=True)
    with q.open('xb') as f:
        f.write(b)
    mapping.append({'original_path':str(p),'local_path':rel.as_posix(),
                    'category':r['category'],**m})
q=OUT/'received-mpc/candidate/mpc-freeze.json'
with q.open('xb') as f:
    f.write(raw)
prior=[]
for rel,sha in [
    ('ssg-review/review-freeze.json','e9e36b1006aa6a6c017a3aeda3151522b8505587386b7cb0169e34ad831cd76d'),
    ('cms-review/review-freeze.json','80a142932b273196f508094ad2bbf6afdc689364954cc400cc6ce552d40b845b'),
    ('tpg-review/review-freeze.json','473ac5eb3da549d9382c490585c26ee69694ca131d2673f06693617742641351'),
    ('tpg-v2-review/review-freeze.json','9b53b3dcbda3429137dc77ae10c0ed2d0128f4b347886edf9f5f41ec54cc2ddb')]:
    p=OUT.parent/rel
    b,m=get(p,{'sha256':sha})
    d=json.loads(b)
    rows=d.get('bound_files',d.get('files'))
    for r in rows:
        get(p.parent/r['path'],r)
    prior.append({'path':str(p),**m,'bound_files':len(rows),
                  'verdict':d.get('verdict',d.get('current_verdict'))})
receipt={
    'kind':'Independent old-source intake before any MCE manuscript or formula delivery',
    'received_at_utc':datetime.now(timezone.utc).isoformat(),
    'reviewer':'/root/source_response_route','new_directory_preexisting':False,
    'MPC_author':'/root/selected_spin_route',
    'MPC_manifest':{'original_path':str(MANIFEST),'local_path':q.relative_to(OUT).as_posix(),**meta},
    'MPC_bound_files':mapping,'MPC_mismatches':[],
    'MPC_review_status_at_receipt':'pending independent review; no result delivered',
    'MPC_semantic_read_before_receipt':{'manifest_LF':581,'ledger_LF':55,'request_LF':27,
                                      'author_readback_LF':13,'main_LF':0},
    'root_AGENTS_personal_reread_LF':30,
    'own_prior_review_packages_reverified':prior,
    'prior_reading_or_votes_not_inherited_from_other_actors':True,
    'MCE_body_or_formulas_received':False,'CCB_body_or_formulas_received':False,
    'MPC_new_review_vote':False,'preparation_frozen':False,
    'preparation_requires_actual_final_MPC_review_reading':True,
    'received_helpers_executed':0,'mathematical_programs':0,
    'metadata_execution':'uv run --no-project receive_mpc.py',
    'original_problem':'OPEN','publisher':'root only'}
with (OUT/'mpc-receipt.json').open('x') as f:
    f.write(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'copied_bound_files':len(mapping),'manifest':meta,'mismatches':0,
                  'prior_packages':[{'path':r['path'],'bound_files':r['bound_files']} for r in prior],
                  'received_at_utc':receipt['received_at_utc'],'MPC_review':'pending',
                  'MCE_candidate_contact':False},ensure_ascii=False,indent=2))
