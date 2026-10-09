from pathlib import Path
import hashlib, json, shutil

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'physical-spin-experiment-frontier-continuation-review'
AUTHOR = BASE / 'physical-spin-experiment-frontier-followup'
PREP = BASE / 'physical-spin-experiment-frontier-review/source-preparation'

def identity(p):
    b = p.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def verify(root, expected, count):
    f = root / 'freeze.json'
    assert identity(f)['sha256'] == expected
    data = json.loads(f.read_text())
    rows = data['objects']
    assert len(rows) == count - 1
    for row in rows:
        p = root / row['path']
        got = identity(p)
        for k in ('bytes', 'LF', 'CR', 'sha256', 'git_blob'):
            if k in row:
                assert row[k] == got[k], (str(p), k)
    actual = sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file())
    assert len(actual) == count
    assert set(actual) == {'freeze.json', *(r['path'] for r in rows)}
    return {'original':str(root), 'files':count, 'bound':len(rows), 'freeze':identity(f)}

checks = [verify(AUTHOR, '0b4ed4e6b0c604d057e1dd039150c5526fc25e959bc667a4879b3b46aa8f843a', 37),
          verify(PREP, '029cdc2ba8a46695df81f5d53f20d8bde8230621a34e53280d0261032c9e0294', 19)]
for source, dest in ((AUTHOR, OUT/'author'), (PREP, OUT/'preparation')):
    assert not dest.exists()
    shutil.copytree(source, dest)
    for p in source.rglob('*'):
        if p.is_file():
            assert p.read_bytes() == (dest/p.relative_to(source)).read_bytes()

cache = BASE/'physical-spin-experiment-review-primary-cache/primary-return-2.json'
primary = {
    'mathematical_premise':False,
    'url':'https://arxiv.org/html/2306.06220v2', 'version':'v2',
    'fresh_read_renderer_ranges':[[52,152]],
    'used_range':[79,90],
    'figures_inspected':False, 'full_paper_read':False,
    'calls':2, 'first_call':'open+find returned; combined display truncated; not persisted',
    'second_call':'fixed-version open at lineno79; full displayed range52-152; cached outside packet',
    'cache':str(cache), 'cache_identity':identity(cache),
    'author_other_primary':'2511.05748v1 not independently reopened; not a mathematical premise',
}
(OUT/'primary-reading.json').write_text(json.dumps(primary, ensure_ascii=False, indent=2)+'\n')

evidence = {
    'reviewer':'transport_review', 'verdict':'PASS', 'mandatory_corrections':0,
    'new_review_votes':1, 'new_ancestor_votes':0,
    'complete_candidate_LF':133, 'all_numbered_statements':'PSE1-PSE13',
    'request_items':10, 'candidate_proof_contribution':False,
    'preparation_frozen_before_candidate_access':True,
    'roles':'GN/PSK reviewer; AR/GM/BI/MI/LM/HR author and CO reviewer retained; foundation sole PSE author; root question/coordination only',
    'archive_checks':checks,
    'posthandoff_fresh_selected_sources':[
        {'path':'author/source-preparation/sources/NFK.md','ranges':[[1,115]]},
        {'path':'author/source-preparation/sources/WS.md','ranges':[[1,110]]},
        {'path':'author/source-preparation/sources/GN.md','ranges':[[113,170]]},
        {'path':'author/source-preparation/sources/SSW.md','ranges':[[125,185]]},
    ],
    'posthandoff_source_reread_LF':344,
    'source_scope':'Preparation retained exactly. Other source copies are identities, not claims of fresh full reading. No recursive ancestor votes.',
    'execution':{
        'mathematical_programs':0, 'received_helpers':0,
        'successful_self_written_uv_metadata_runs':1, 'failed_uv_metadata_runs':0,
        'primary_web_calls':2, 'repository_GETs':0, 'repository_remote_mutations':0,
        'read_command_failure':'One cat exit1 for three guessed nonexistent JSON ledger names; exact history/self-check paths then fully read.',
        'display_truncation':'One combined web/source display exceeded budget; only explicit standalone ranges counted. No truncated source falsely counted full.',
    },
}
for row in evidence['posthandoff_fresh_selected_sources']:
    row['identity'] = identity(OUT/row['path'])
(OUT/'evidence.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2)+'\n')

# Recheck originals at completion, independently of the archived copies.
assert verify(AUTHOR, checks[0]['freeze']['sha256'], 37) == checks[0]
assert verify(PREP, checks[1]['freeze']['sha256'], 19) == checks[1]
assert not (OUT/'freeze.json').exists()
objects = []
for p in sorted(OUT.rglob('*')):
    if p.is_file(): objects.append({'path':str(p.relative_to(OUT)), **identity(p)})
frozen = {'reviewer':'transport_review','verdict':'PASS','mandatory_corrections':0,
          'new_review_votes':1,'new_ancestor_votes':0,'objects':objects}
(OUT/'freeze.json').write_text(json.dumps(frozen, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'files':len(objects)+1,'bound':len(objects),
    'review':identity(OUT/'review-visible-domain-energy-and-source-biased-simulation.md'),
    'freeze':identity(OUT/'freeze.json')}, ensure_ascii=False, indent=2))
