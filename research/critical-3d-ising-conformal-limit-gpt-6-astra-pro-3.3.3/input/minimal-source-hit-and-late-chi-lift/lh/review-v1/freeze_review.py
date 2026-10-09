from pathlib import Path
import hashlib, json, shutil

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE/'late-source-hit-frontier-continuation-review'
AUTHOR = BASE/'late-source-hit-frontier-followup'
PREP = BASE/'late-source-hit-frontier-review/source-preparation'

def ident(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def verify(root,sha,n):
    f=root/'freeze.json'
    assert ident(f)['sha256']==sha
    data=json.loads(f.read_text())
    rows=data.get('objects',data.get('files'))
    assert isinstance(rows,list) and len(rows)==n-1
    for row in rows:
        got=ident(root/row['path'])
        for key in ('bytes','LF','CR','sha256','git_blob'):
            if key in row: assert row[key]==got[key],(row['path'],key)
    names={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert names=={'freeze.json',*(r['path'] for r in rows)} and len(names)==n
    return {'original':str(root),'files':n,'bound':len(rows),'freeze':ident(f)}

checks=[verify(AUTHOR,'54a900af7d0f94b591aa8e6b11b217ec579d5b8718ade8923652ca58f6f19a23',21),
        verify(PREP,'c8a71f25585a7aab6133c73b796741392d6b41d8698ec5dbd8d85ce5fa3b9e9f',22)]
for root,dest in ((AUTHOR,OUT/'author'),(PREP,OUT/'preparation')):
    assert not dest.exists()
    shutil.copytree(root,dest)
    for p in root.rglob('*'):
        if p.is_file(): assert p.read_bytes()==(dest/p.relative_to(root)).read_bytes()

sources=[]
for key,ranges in [('SG',[[1,175]]),('QP',[[175,270]]),('OC',[[65,160]])]:
    p=AUTHOR/'source-preparation/sources'/f'{key}.md'
    assert p.read_bytes()==(PREP/'sources'/f'{key}.md').read_bytes()
    sources.append({'key':key,'original':str(p),'fresh_reread_ranges':ranges,**ident(p)})
for p in (AUTHOR/'source-preparation/sources').glob('*.md'):
    assert p.read_bytes()==(PREP/'sources'/p.name).read_bytes()
evidence={
    'reviewer':'transport_review','verdict':'PASS','mandatory_corrections':0,
    'new_review_votes':1,'new_ancestor_votes':0,
    'candidate_complete_LF':209,'numbered_claims':'LH1-LH20','request_items':10,
    'candidate_prior_proof_contribution':False,
    'preparation_frozen_before_candidate_access':True,
    'roles':'new_unit_intake sole author, root question/coordination; transport prior AR/GM/BI/MI/LM/HR author and CO/GN/PSK/PSE reviewer; no ancestor votes',
    'archive_checks':checks,
    'fresh_posthandoff_source_reread_LF':367,'sources':sources,
    'retained_scope':'Independent prep eight texts2218 LF: fresh1968 plus disjoint retained250. No separate SG/CE/OC full review newly read; P47 review not recursive endorsement.',
    'execution':{'mathematical_programs':0,'received_helpers':0,'new_GETs':0,'primary_calls':0,
                 'successful_self_written_uv_metadata_runs':1,'failed_uv_metadata_runs':0,
                 'failed_read_commands':0,'display_truncations':0,'repo_remote_mutations':0},
    'author_execution_not_ours':'3 prior fixed-source GETs success, 3 self-written metadata total including prep, 0 mathematical programs',
}
(OUT/'evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
assert verify(AUTHOR,checks[0]['freeze']['sha256'],21)==checks[0]
assert verify(PREP,checks[1]['freeze']['sha256'],22)==checks[1]
assert not (OUT/'freeze.json').exists()
objects=[{'path':str(p.relative_to(OUT)),**ident(p)} for p in sorted(OUT.rglob('*')) if p.is_file()]
(OUT/'freeze.json').write_text(json.dumps({'reviewer':'transport_review','verdict':'PASS',
    'mandatory_corrections':0,'new_review_votes':1,'new_ancestor_votes':0,'objects':objects},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(objects)+1,'bound':len(objects),
    'review':ident(OUT/'review-minimal-source-hit-lift-of-the-original-late-chi.md'),
    'freeze':ident(OUT/'freeze.json')},indent=2))
