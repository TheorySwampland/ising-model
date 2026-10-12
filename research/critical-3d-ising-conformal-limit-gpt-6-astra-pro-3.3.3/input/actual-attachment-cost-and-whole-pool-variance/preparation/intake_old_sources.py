"""Self-authored metadata reception of only the parent's 18 explicit old locators."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib

HERE=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review-preparation')
locators=json.loads((HERE/'old-source-preparation-locators.json').read_bytes())
def identity(b):
    b.decode('utf-8')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
assert not (HERE/'sources').exists()
assert not (HERE/'evidence').exists()
(HERE/'sources').mkdir()
(HERE/'evidence').mkdir()
rows=[]
errors=[]
for field,subdir in [('mathematical_objects','sources'),('instruction_and_identity_objects','evidence')]:
    for i,obj in enumerate(locators[field],1):
        original=Path(obj['absolute_path'])
        b=original.read_bytes()
        actual=identity(b)
        expected={k:obj[k] for k in ['bytes','LF','sha256','git_blob']}
        match=all(actual[k]==v for k,v in expected.items())
        if not match:
            errors.append({'path':str(original),'expected':expected,'actual':actual})
        target=HERE/subdir/(f'{i:02d}-'+original.name)
        target.write_bytes(b)
        assert target.read_bytes()==b
        rows.append(dict(id=f'{subdir}-{i:02d}',original_locator=obj,
                         local_copy=str(target),identity=actual,expected_identity_matches=match,
                         first_current_reception='Explicitly handed old existing local object; not an own fresh GitHub GET.',
                         actual_reading_at_intake='Bytes/identity only except root-agents30 already fully read directly; later source-scope records complete mathematics.',
                         source_role_or_vote_inherited=False))

own=HERE.parent
reuse_candidates=[
 ('PPD_main',own/'ppd-review/received/genuine-padding-pool-mass-and-response-certificate-decay.md',
  'eb13635412e7194c5d1d54364a6fbca56bdd77b300900bb41cc97b85dc6626d1',
  'Own earlier complete PPD mathematical independent review target; 296LF.'),
 ('PPD_own_review',own/'ppd-review/complete-independent-review.md',
  '5c52c1cca49f39895d3eb5f5d04ea7d9e24fc878ceda582d95b816cdb4a607ad',
  'Own previously authored, fully read and frozen PPD report; 197LF, original scoped one review vote.'),
 ('WPV_context_main',own/'eiv-review/received-external/09-whole-pool-response-and-colored-fk-variance.md',
  'b7941fb5b97caba1e8db3112dbe66c681061b2596ce5154ea25d48678e5aa001',
  'Own entire393LF WPV mathematics read as formally delivered EIV context; not a WPV independent review.'),
 ('prior_peer_audit_freeze',own/'current-peer-frontier-audit/audit-freeze.json',
  'ea0270bc8777cd1442c000db41693025c44d26dcad01e49d13315681f41d71ad',
  'Own immediately prior complete audit freeze; A1–A3 own unreviewed combination proof disclosed. No peer votes.'),
]
reuse=[]
for aid,path,expected,scope in reuse_candidates:
    actual=identity(path.read_bytes())
    good=actual['sha256']==expected
    if not good:
        errors.append({'kind':'personal_reuse_identity','id':aid,'expected':expected,'actual':actual})
    reuse.append(dict(id=aid,path=str(path),identity=actual,matches_expected=good,actual_personal_prior_scope=scope,
                      current_reading='Identity for own earlier complete reading; not a new complete reread.' ))

metadata_headers=[]
for r in rows:
    if r['id'] in ['evidence-02','evidence-03','evidence-04']:
        data=json.loads(Path(r['local_copy']).read_bytes())
        metadata_headers.append({'id':r['id'],'top_level_type':type(data).__name__,
                                 'top_level_keys':list(data) if isinstance(data,dict) else None,
                                 'len':len(data)})
out=dict(kind='Actual ACW old-source intake before candidate contact',
         completed_utc=datetime.now(timezone.utc).isoformat(),own_UV_metadata_ordinal=2,
         records=rows,mathematical_object_count=14,instruction_identity_count=4,
         personal_reuse_identity_checks=reuse,metadata_top_level_schema=metadata_headers,
         candidate_contact=False,failures=errors,mathematical_programs=0,received_helper_execution=0,
         peer_remote_old_object_writes=0,
         actual_full_reading_plan='New full current reading for first ten mathematical objects and WPV review; exact personal reuse permitted for WPV main and own PPD main/review, with directed current scope to be recorded.')
with (HERE/'old-source-intake.json').open('x',encoding='utf-8') as f:
    f.write(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(completed_utc=out['completed_utc'],objects=[{'id':r['id'],'copy':r['local_copy'],**r['identity']} for r in rows],
                      personal_reuse=[{'id':r['id'],'identity':r['identity'],'matches_expected':r['matches_expected']} for r in reuse],
                      metadata_headers=metadata_headers,failures=errors),ensure_ascii=False))
if errors:
    raise SystemExit(2)
