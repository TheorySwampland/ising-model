"""Root-written PCR old-preparation reception: exact direct metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-main-frontier-audit/pcr-review-preparation'
F = D/'preparation-freeze.json'
R = W/'oct11-root-continuation/pcr-root-intake'
OUT = R/'preparation-verification.json'
K = ('bytes','LF','CR','final_LF','sha256','git_blob')
checks = []

def read(p):
    return json.loads(Path(p).read_bytes())

def identity(p):
    p = Path(p).resolve()
    b = p.read_bytes()
    b.decode('utf-8')
    return dict(path=str(p), bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def require(ok, label, **detail):
    checks.append(dict(check=label, passed=bool(ok), **detail))
    if not ok:
        raise AssertionError(label)

def guard(p, declared, label):
    got = identity(p)
    declared = declared.get('identity', declared)
    require(all(k in declared and got[k] == declared[k] for k in K), label, actual=got)
    return got

def resolve(base, p):
    p = Path(p)
    return p.resolve() if p.is_absolute() else (base/p).resolve()

def records(d):
    return next(d[k] for k in ('bound_objects','bound_files','files') if isinstance(d.get(k),list))

def main():
    require(not OUT.exists(), 'new root verification output absent')
    require(identity(F)['sha256'] == '586ceeebf2d114c89e63cad56c19d4451ee2c699b63163e75bd990c0e46e953a', 'formally delivered preparation freeze')
    require(identity(R/'candidate-verification.json')['sha256'] == '934a7588af5cbc8f4cd9a28f8700bcf36c7eff5b1f35f922759ea048f46c7188', 'root prior actual candidate verification unchanged')
    fd = read(F)
    rows = fd['bound_objects']
    require(len(rows) == 71, 'preparation binding count')
    resident = {F.name}
    paths = set()
    for row in rows:
        p = Path(row['path']).resolve()
        require(str(p) not in paths, 'unique direct binding', path=str(p))
        paths.add(str(p))
        guard(p,row,'all direct frozen bytes')
        if p.is_relative_to(D):
            resident.add(str(p.relative_to(D)))
    actual = {str(p.relative_to(D)) for p in D.rglob('*') if p.is_file()}
    require(actual == resident == set(fd['resident_files_including_freeze']) and len(actual) == 20, 'exact resident file set')
    locator = D/'received-old-source-locators.json'
    offered = W/'oct11-source-response-route/qpf-geometric-response-route/old-source-locators.json'
    require(locator.read_bytes() == offered.read_bytes(), 'exact offered pure old locator')
    intake = read(D/'source-intake-verification.json')
    coverage = read(D/'source-reading-coverage.json')
    reuse = read(D/'own-reuse-verification.json')
    require(len(intake['source_records']) == len(coverage['records']) == 19, '19 source and semantic records')
    for x in intake['authority_records']:
        guard(x['path'],x['identity'],'old offered authority identity')
    for x,y in zip(intake['source_records'],coverage['records']):
        guard(x['path'],x['identity'],'actual old source identity')
        require(x['path'] == y['path'] and x['identity'] == y['identity'] and x['copy'] == y['exact_copy'], 'source coverage identity and copy projection', label_as_received=x['label'])
        authority = Path(x['old_direct_authority'])
        require(x['selected_original_binding'] in read(authority)[x['authority_member_array']], 'exact selected old member', authority=str(authority))
        member = x['selected_original_binding']
        require(resolve(authority.parent,member['path']) == Path(x['path']).resolve(), 'selected old member path')
        if x['copy']:
            require(Path(x['copy']).read_bytes() == Path(x['path']).read_bytes(), 'exact new QPF copy')
    require(len(reuse['reuse_records']) == 16 and len(reuse['own_anchor_records']) == 5, 'own evidence counts')
    for x in reuse['reuse_records']:
        guard(x['offered_path'],x['identity'],'own reuse offered bytes')
        guard(x['own_previous_exact_path'],x['identity'],'own previous complete body exact bytes')
        require(x['exact_prior_binding'] in records(read(x['own_freeze'])), 'own previous exact member')
        match = [y for y in coverage['records'] if y['path'] == x['offered_path']]
        require(len(match) == 1 and match[0]['prior_same_person_exact_reading_join'] == x, 'embedded own reading join exact')
    for x in reuse['own_anchor_records']:
        guard(x['freeze_path'],x['freeze_identity'],'own old freeze identity')
        guard(x['scope_path'],x['scope_identity'],'own old semantic scope identity')
        authority = Path(x['freeze_path'])
        match = [y for y in read(authority)[x['member_array']] if resolve(authority.parent,y['path']) == Path(x['scope_path']).resolve()]
        require(len(match) == 1, 'own scope unique exact member')
        guard(x['scope_path'],match[0],'own scope member bytes')
    pre = read(D/'prefreeze-verification.json')
    expected_external = [{k:v for k,v in x.items() if k != 'residency'} for x in rows if x['residency'] == 'external']
    require(pre['external_objects'] == expected_external and len(expected_external) == 52, 'exact final external projection')
    for x in pre['current_file_snapshot']:
        guard(x['path'],x['identity'],'actual precheck current snapshot')
    pause = read(D/'pause-for-lts-author-response.json')
    for x in pause['all_current_files_before_this_pause']:
        guard(x['path'],x['identity'],'actual unchanged pre-pause file')
    resume = read(D/'resume-after-lts-author-response.json')
    for key in ('prior_pause','completed_LTS_acceptance_freeze'):
        guard(resume[key]['path'],resume[key]['identity'],'actual pause or LTS response anchor')
    result = dict(actor='/root', checked_utc=datetime.now(timezone.utc).isoformat(),
                  method='Self-written direct bytes/member/JSON-projection checks; no mathematical or received helper execution',
                  preparation_freeze=identity(F), counts=dict(bindings=71,resident_files=20,external=52,
                  sources=19,new_exact_QPF_copies=3,old_offered_authorities=3,own_body_joins=16,own_freeze_scope_pairs=5,
                  precheck_snapshot=17,paused_files=11), check_count=len(checks), differences=0, checks=checks,
                  semantic_scope='All preparation prose and all 19 current coverage fields read; unchanged embedded prior joins checked exactly, not a new raw1140LF claim',
                  old_ancestor_collections_replayed=False, other_actor_reading_or_checks_inherited=False,
                  mathematical_programs=0,received_helper_execution_import_source=0,new_independent_review_votes=0,
                  candidate_proof_contribution=0,original_problem='OPEN')
    with OUT.open('x',encoding='utf-8') as f:
        f.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(dict(output=identity(OUT),checks=len(checks),differences=0)))

if __name__ == '__main__':
    main()
