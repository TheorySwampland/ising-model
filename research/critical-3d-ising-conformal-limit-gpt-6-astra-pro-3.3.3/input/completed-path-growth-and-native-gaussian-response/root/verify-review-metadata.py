"""Root-owned PGR reception; file identities and text/JSON relations, no math."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
R = W/'oct11-main-frontier-audit/pgr-review'
A = W/'oct11-selected-spin-route/next-actual-contact-growth-comparison/pgr-freeze.json'
P = W/'oct11-main-frontier-audit/pgr-review-preparation/preparation-freeze.json'
F = R/'review-freeze.json'
OUT = W/'oct11-root-continuation/pgr-root-intake/review-verification.json'
KEYS = ('bytes','LF','CR','final_LF','sha256','git_blob')
checks = []

def read(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def ident(p):
    p = Path(p).resolve(); b = p.read_bytes(); b.decode('utf-8')
    return dict(path=str(p), bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def require(ok, label, **detail):
    checks.append(dict(check=label, passed=bool(ok), **detail))
    if not ok:
        raise AssertionError(label)

def guard(p, d, label):
    a = ident(p)
    require(all(k in d and d[k] == a[k] for k in KEYS), label, actual=a)
    return a

def resolve(p, parent):
    q = Path(p)
    return q.resolve() if q.is_absolute() else (parent/q).resolve()

def bundle(p, count, file_count):
    d = read(p); rows = d['bound_objects']; members = {}
    require(len(rows) == count, 'direct binding count', path=str(p))
    resident = {p.name}
    for x in rows:
        q = resolve(x['path'], p.parent)
        require(str(q) not in members, 'distinct bound path', path=str(q))
        members[str(q)] = guard(q, x.get('identity', x), 'immutable direct binding')
        if q.is_relative_to(p.parent):
            resident.add(str(q.relative_to(p.parent)))
    actual = {str(q.relative_to(p.parent)) for q in p.parent.rglob('*') if q.is_file()}
    require(resident == actual and len(actual) == file_count, 'exact resident file set', path=str(p), count=len(actual))
    key = 'resident_files_including_freeze' if 'resident_files_including_freeze' in d else 'resident_files_including_this_freeze'
    declared = d[key]
    if isinstance(declared, list):
        require(set(declared) == actual, 'declared file set', path=str(p))
    else:
        require(type(declared) is int and declared == len(actual), 'declared file count', path=str(p))
    return d, members

def main():
    require(not OUT.exists(), 'new output absent')
    require(ident(F)['sha256'] == '3c33cbcd6fcaeff3c27ce2f90e5fdcd24451209feca5ae3ee77963026fdb5bfc', 'formal review freeze identity')
    ad, am = bundle(A, 94, 78)
    pd, pm = bundle(P, 70, 13)
    fd, fm = bundle(F, 133, 30)
    scope = read(R/'source-and-object-coverage.json')
    extra = {x['path'] for x in scope['immutable_preparation_evidence']}
    expected_external = set(am) | {str(A)} | extra
    actual_external = {p for p in fm if not Path(p).is_relative_to(R)}
    require(expected_external == actual_external and len(extra) == 9, 'exact author-plus-preparation external closure')
    for x in scope['immutable_preparation_evidence']:
        guard(x['path'], x['identity'], 'selected own preparation evidence')
    copies = list((R/'received-candidate').iterdir())
    require(len(copies) == 10, 'ten received top-level files')
    for p in copies:
        require(p.read_bytes() == (A.parent/p.name).read_bytes(), 'exact candidate copy', path=str(p))
    old_scope = {x['name']:x for x in read(P.parent/'source-reading-coverage.json')['source_records']}
    remap = {'current_complete_body_read_in_preparation':'current_complete_body_read',
             'complete_read_evidence_in_preparation':'current_complete_read_evidence',
             'same_person_prior_complete_body_reused':'same_person_prior_complete_body_reused',
             'reuse_record_key':'reuse_record_key','semantic_scope':'current_semantic_scope',
             'version_and_adoption_boundary':'version_and_adoption_boundary',
             'authority_locator_not_dereferenced_at_that_time':'authority_path_is_locator_only_not_dereferenced'}
    for x in scope['source_records']:
        old = old_scope[x['name']]
        guard(x['path'], x['identity'], 'source scope exact identity')
        require(x['original_locator_fields'] == old['locator_fields'], 'exact old locator projection', source=x['name'])
        require(all(x['immutable_preparation_scope'][k] == old[v] for k,v in remap.items()), 'exact old reading projection', source=x['name'])
    for x in scope['delivered_bound_objects']:
        guard(x['path'], x['identity'], 'delivered object scope identity')
        require(str(resolve(x['candidate_freeze_relative_or_absolute_path'], A.parent)) == x['path'], 'object scope path relation')
    rel = read(R/'source-relation-verification.json')
    sources = {}
    for x in rel['fresh_saved_returned_bodies_and_blobs']:
        sources[x['key']] = Path(x['source'])
        actual = guard(x['source'], x['identity'], 'saved source identity')
        guard(x['saved_wrapper'], x['wrapper_identity'], 'saved wrapper identity')
        raw = read(x['saved_wrapper'])
        require(raw['content'].encode('utf-8') == Path(x['source']).read_bytes() and raw['sha'] == actual['git_blob'], 'full saved returned body and blob', source=x['key'])
        require(all(raw[k] == x[v] for k,v in [('encoding','returned_encoding'),('sha','returned_blob'),('display_url','display_url'),('display_title','display_title')]), 'saved return fields', source=x['key'])
        if 'request' in raw:
            require(raw['request'] == x['request'], 'complete explicit saved request', source=x['key'])
        else:
            require(raw['request_fixed_ref'] == rel['fixed_ref'] == x['request']['ref'], 'saved ref without request dictionary', source=x['key'])
    for x in rel['old_authority_identities']:
        guard(x['path'], x['identity'], 'selected old authority identity')
    for x in rel['old_copy_member_relations']:
        guard(x['candidate_copy'], x['identity'], 'old source copy identity')
        require(Path(x['candidate_copy']).read_bytes() == Path(x['original_old_member']).read_bytes(), 'old copy exact bytes')
        require(x['selected_frozen_member'] in read(x['authority'])[x['authority_member_array']], 'exact selected old member')
        require(resolve(x['selected_frozen_member']['path'], Path(x['authority']).parent) == Path(x['original_old_member']), 'old member path resolution')
    for x in rel['source17_publication_relations']:
        actual = ident(sources[x['key']])
        require(all(actual[k] == x['source17_identity'][k] == x['current_copy_identity'][k] for k in x['fields_checked']), 'reported publication triple and current copy', source=x['key'])
    for x in rel['original_old_locator_relations']:
        guard(x['path'], x['identity'], 'original locator source identity')
    pre = read(R/'prefreeze-verification.json')
    require({x['path'] for x in pre['external_bound_objects']} == actual_external, 'prefreeze exact external set')
    for x in pre['external_bound_objects'] + pre['resident_inputs_before_this_result']:
        guard(x['path'], x['identity'], 'prefreeze-to-final unchanged identity')
    for x in pre['exact_copy_relations']:
        require(Path(x['original']).read_bytes() == Path(x['copy']).read_bytes(), 'prefreeze exact copy')
    cov = read(R/'formula-and-claim-coverage.json')
    main_path = A.parent/'completed-path-growth-and-native-gaussian-response.md'
    lines = main_path.read_text().splitlines()
    require(ident(main_path)['sha256'] == cov['candidate_main_sha256'], 'coverage exact candidate identity')
    for x in cov['formula_records']:
        a,b = x['candidate_LF']; segment = '\n'.join(lines[a-1:b])
        require('\\tag{'+x['tag']+'}' in segment, 'formula tag in exact declared range', tag=x['tag'])
    previous = cov['introductory_scope_LF'][1]
    for x in cov['sections']:
        a,b = x['candidate_LF']; require(a == previous+1 and b >= a, 'contiguous main section'); previous=b
    require(previous == len(lines) == 316, 'full continuous text reaches EOF')
    require(len(cov['formula_records']) == 25 and len(cov['unnumbered_claim_records']) == 28 and len(cov['request_groups']) == 10, 'complete coverage inventories')
    for x in cov['unnumbered_claim_records']:
        a,b=x['candidate_LF'];require(1 <= a <= b <= len(lines), 'valid unnumbered claim locator', claim=x['id'])
    result=dict(actor='/root', checked_utc=datetime.now(timezone.utc).isoformat(),
                method='Self-written identity/member/JSON-projection/text-inventory verification only',
                author_freeze=ident(A), preparation_freeze=ident(P), review_freeze=ident(F),
                review_main=ident(R/'complete-independent-review.md'), counts=dict(author_bindings=94,author_files=78,preparation_bindings=70,preparation_files=13,review_bindings=133,review_files=30,copies=10,source_scopes=38,old_reading_projections=38,object_scopes=94,preparation_evidence=9,saved_full_bodies_and_blobs=24,old_members=14,old_authorities=3,reported_publication_triples=7,formula_ranges=25,sections=8,claims=28,requests=10),
                checks=checks,check_count=len(checks),differences=0,
                new_primary_reads=0,received_helper_execution_import_source=0,mathematical_programs=0,
                raw_reviewer_large_JSON_full_read_claim=False,deep_ancestor_replay=False,
                prior_root_intake_own_saved_tree_and_publication_checks_reused=True,
                root_new_independent_votes=0,original_problem='OPEN')
    OUT.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(output=ident(OUT),check_count=len(checks),differences=0),ensure_ascii=False))

if __name__ == '__main__':
    main()
