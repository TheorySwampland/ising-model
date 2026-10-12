"""Root-authored LTS review reception: bytes, members and text locators only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
R = W / 'oct11-selected-spin-route/lts-review'
A = W / 'oct11-main-frontier-audit/next-actual-geometry-variance-gap/lts-freeze.json'
P = W / 'oct11-selected-spin-route/lts-review-preparation/preparation-freeze.json'
F = R / 'review-freeze.json'
OUT = W / 'oct11-root-continuation/lts-root-intake/review-verification.json'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def read(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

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

def guarded(p, declared, label):
    actual = identity(p)
    require(all(k in declared and actual[k] == declared[k] for k in KEYS),
            label, actual=actual)
    return actual

def resolve(p, base):
    p = Path(p)
    return p.resolve() if p.is_absolute() else (Path(base)/p).resolve()

def records(d):
    if 'bound_objects' in d:
        return d['bound_objects']
    if 'bound_files' in d:
        return d['bound_files']
    return d['files']

def bundle(p, expected_count, expected_files):
    d = read(p)
    rows = records(d)
    require(len(rows) == expected_count, 'bundle binding count', path=str(p))
    members = {}
    resident = {p.name}
    for i, row in enumerate(rows):
        q = resolve(row['path'], p.parent)
        require(str(q) not in members, 'unique direct binding', path=str(q))
        members[str(q)] = guarded(q, row, 'direct frozen binding')
        if q.is_relative_to(p.parent):
            resident.add(str(q.relative_to(p.parent)))
    actual = {str(q.relative_to(p.parent)) for q in p.parent.rglob('*') if q.is_file()}
    require(actual == resident and len(actual) == expected_files, 'exact resident file set',
            path=str(p), file_count=len(actual))
    if 'resident_files_including_freeze' in d:
        require(set(d['resident_files_including_freeze']) == actual, 'declared resident set', path=str(p))
    return d, members

def member_guard(g):
    authority = Path(g['authority']['path'])
    guarded(authority, g['authority'], 'selected old authority identity')
    rows = records(read(authority))
    wanted = g['member']
    require(wanted in rows, 'exact selected original member', authority=str(authority), member=wanted)
    q = resolve(wanted['path'], authority.parent)
    guarded(q, wanted, 'selected old member bytes')
    guarded(q, g['actual'], 'reported selected old actual identity')

def pointer(d, p):
    for part in p.strip('/').split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        d = d[int(part)] if isinstance(d, list) else d[part]
    return d

def main():
    require(not OUT.exists(), 'new root verification output absent')
    require(identity(F)['sha256'] == '837379a449f94a9931d5ec2fa4435c57cb47a76214e84707c7702e59781f7548', 'formal review freeze identity')
    ad, am = bundle(A, 40, 16)
    pd, pm = bundle(P, 39, 11)
    fd, fm = bundle(F, 91, 30)
    external = {str(resolve(x['path'], F.parent)) for x in fd['bound_objects'] if x['residency'] == 'external'}
    require(external == set(am) | set(pm) | {str(A), str(P)}, 'exact direct external closure')
    main_path = A.parent / 'local-thermal-scores-and-the-original-colored-variance-gap.md'
    for x in (R/'candidate').iterdir():
        require(x.read_bytes() == (A.parent/x.name).read_bytes(), 'exact candidate copy', path=str(x))
    intake = read(R/'metadata/candidate-intake.json')
    for key, freeze, declared in [('author_bundle', A, ad), ('own_preparation_bundle', P, pd)]:
        block = intake[key]
        guarded(freeze, block['freeze'], 'intake anchor')
        require(len(block['records']) == len(declared['bound_objects']), 'intake record count', key=key)
        for i, x in enumerate(block['records']):
            require(x['declared'] == declared['bound_objects'][i], 'intake original record', key=key, index=i)
            guarded(resolve(x['declared']['path'], freeze.parent), x['actual'], 'intake actual record')
    for x in intake['candidate_copies']:
        require(Path(x['original']).read_bytes() == Path(x['copy']).read_bytes(), 'intake exact copy')
        guarded(x['copy'], x['identity'], 'intake copy identity')
    ledger = read(R/'candidate/source-identity-and-reuse.json')
    for x in intake['source_relations']:
        old = pointer(ledger, x['author_record_pointer'])
        guarded(x['path'], x['identity'], 'source actual identity')
        guarded(x['path'], x['prepared_identity'], 'source prepared identity')
        require(x['path'] == old['absolute_path'] and x['author_adoption_scope'] == old['current_adoption_scope'], 'source adoption projection', source_label=x['label'])
        member_guard(x['member'])
    for x in intake['old_aliases']:
        require(Path(x['alias']).read_bytes() == Path(x['canonical']).read_bytes(), 'old alias exact bytes')
    for x in intake['selected_author_reading_evidence']:
        member_guard(x)
    history = read(R/'metadata/source-history-verification.json')
    for x in history['author_old_reading_projection_records']:
        if x.get('prior_projection') is not None:
            old = pointer(read(x['evidence']), x['exact_old_record_pointer'])
            require(all(old[k] == v for k, v in x['prior_projection'].items()), 'exact old reading projection', index=x['index'])
    member_guard(history['ACW_pause_exact_member'])
    main_lines = main_path.read_text().splitlines()
    request_lines = (A.parent/'complete-independent-review-request.md').read_text().splitlines()
    cov = read(R/'formula-and-request-coverage.json')
    notes = read(R/'review-coverage-notes.json')
    for x in cov['formulas']:
        a, b = x['display_LF']
        require('\n'.join(main_lines[a-1:b]) == x['exact_display'], 'exact formula text', tag=x['tag'])
        require(x['reviewer_analytic_check'] == notes['formula_notes'][x['tag']], 'formula note projection', tag=x['tag'])
    previous = 0
    for x in cov['continuous_main_sections']:
        a, b = x['main_LF']
        require(a == previous+1 and main_lines[a-1] == x['heading'], 'continuous full-text section', section=x['section'])
        previous = b
    require(previous == len(main_lines) == 275, 'full continuous coverage reaches EOF')
    for x in cov['request_groups']:
        line = request_lines[x['request_LF']-1]
        require(x['verbatim_request'] in line, 'verbatim whole request', group=x['group'])
    for x in read(R/'source-and-object-scope.json')['records']:
        guarded(x['original_path'], x['identity'], 'object scope actual identity')
        if x.get('review_copy'):
            require(Path(x['original_path']).read_bytes() == Path(x['review_copy']).read_bytes(), 'object scope copy')
    for x in read(R/'metadata/final-verification.json')['new_review_text_bindings']:
        guarded(x['path'], x, 'review final-text binding')
    result = dict(checked_utc=datetime.now(timezone.utc).isoformat(), actor='/root',
                  method='Root self-written UTF-8 byte/member/JSON-projection/text-location checks only',
                  author_freeze=identity(A), preparation_freeze=identity(P), review_freeze=identity(F),
                  review_main=identity(R/'complete-independent-review.md'),
                  counts=dict(author_bindings=40, preparation_bindings=39, review_bindings=91,
                              author_files=16, preparation_files=11, review_files=30,
                              candidate_copies=16, sources=16, formulas=29, continuous_sections=9,
                              unnumbered_topics=17, request_groups=10, object_scope_records=41),
                  checks=checks, check_count=len(checks), differences=0,
                  received_helper_execution_import_source=0, mathematical_programs=0,
                  raw_reviewer_intake_full_semantic_read_claim=False,
                  old_deep_packages_rerun=False, root_new_independent_votes=0, original_problem='OPEN')
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(output=identity(OUT), checks=len(checks), differences=0), ensure_ascii=False))

if __name__ == '__main__':
    main()
