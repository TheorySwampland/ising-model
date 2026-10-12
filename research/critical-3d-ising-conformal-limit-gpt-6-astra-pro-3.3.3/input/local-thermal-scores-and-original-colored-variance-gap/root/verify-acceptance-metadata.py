"""Root-written LTS author-response byte/closure/JSON projection guard only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W / 'oct11-main-frontier-audit/lts-review-author-acceptance'
F = D / 'acceptance-freeze.json'
R = W / 'oct11-selected-spin-route/lts-review'
RF = R / 'review-freeze.json'
PAUSE = W / 'oct11-main-frontier-audit/pcr-review-preparation/pause-for-lts-author-response.json'
ROOT = W / 'oct11-root-continuation/lts-root-intake'
OUT = ROOT / 'acceptance-verification.json'
K = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def read(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def ident(p):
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

def guard(p, expected, label):
    got = ident(p)
    require(all(k in expected and got[k] == expected[k] for k in K), label, actual=got)
    return got

def packet(p, bindings, files):
    d = read(p)
    rows = d['bound_objects']
    require(len(rows) == bindings, 'binding count', path=str(p))
    members = {}
    resident = {p.name}
    for x in rows:
        q = Path(x['path']).resolve()
        require(str(q) not in members, 'unique direct member', path=str(q))
        members[str(q)] = guard(q, x, 'direct frozen member')
        if q.is_relative_to(p.parent):
            resident.add(str(q.relative_to(p.parent)))
    actual = {str(q.relative_to(p.parent)) for q in p.parent.rglob('*') if q.is_file()}
    require(actual == resident and len(actual) == files, 'complete resident set', path=str(p))
    require(set(d['resident_files_including_freeze']) == actual, 'declared resident set', path=str(p))
    return d, members

def main():
    require(not OUT.exists(), 'new verification output absent')
    require(ident(F)['sha256'] == 'da083bb0310030f8cf4317f22439b4663706e83a82ffa76adc46ae7439d6dc60', 'formal acceptance freeze')
    require(ident(RF)['sha256'] == '837379a449f94a9931d5ec2fa4435c57cb47a76214e84707c7702e59781f7548', 'formal complete review freeze')
    require(ident(ROOT/'review-verification.json')['sha256'] == '5b6b7446cbe20f2f54909d014b67fa9fb28f0982543a4282b7928212461d89d3', 'prior actual root verification unchanged')
    fd, fm = packet(F, 105, 13)
    rd, rm = packet(RF, 91, 30)
    external = {x['path']: x for x in fd['bound_objects'] if x['residency'] == 'external'}
    require(set(external) == set(rm) | {str(RF), str(PAUSE)}, 'exact 93-member acceptance external closure')
    for x in rd['bound_objects']:
        y = external[x['path']]
        require(y['original_review_role'] == x['role'], 'original review role preserved', path=x['path'])
    for key in ('main_response', 'reading_and_execution', 'actual_final_readback', 'original_review_freeze'):
        guard(fd[key]['path'], fd[key], 'acceptance declared anchor')
    require(ident(PAUSE)['sha256'] == '84cdf43790cee4b29d9306fd22f864c6d38411e9ee6bbdf8ee373c6bb63f6328', 'actual prior PCR pause immutable')
    p = read(D/'prefreeze-verification.json')
    require(p['external_binding_records'] == [x for x in fd['bound_objects'] if x['residency'] == 'external'], 'prefreeze exact external records')
    require(len(p['current_before_prefreeze_file_records']) == 10, 'prefreeze current count')
    for x in p['current_before_prefreeze_file_records']:
        guard(x['path'], x, 'prefreeze current actual bytes')
    a = read(D/'review-intake-semantic-reading.json')
    pr = read(R/'metadata/intake-reading-projection.json')
    guard(a['received_projection']['path'], a['received_projection'], 'accepted projection anchor')
    guard(a['received_raw_intake']['path'], a['received_raw_intake'], 'accepted raw intake anchor')
    skipped = {'author_bundle', 'own_preparation_bundle', 'candidate_copies', 'source_relations'}
    require(a['all_top_level_nonbundle_fields'] == {k:v for k,v in pr.items() if k not in skipped}, 'all nonbundle field projection')
    for key in ('author_bundle', 'own_preparation_bundle'):
        src = pr[key]
        dst = a['both_bundles_with_all_nonidentity_fields'][key]
        require({k:v for k,v in src.items() if k != 'records'} == {k:v for k,v in dst.items() if k != 'all_declared_nonidentity_fields_and_identity_locators'}, 'bundle header projection', bundle=key)
        rows = dst['all_declared_nonidentity_fields_and_identity_locators']
        require(len(rows) == len(src['records']), 'bundle role projection count', bundle=key)
        for i, (x,y) in enumerate(zip(src['records'], rows)):
            require({k:v for k,v in x.items() if k != 'actual_identity'} == {k:v for k,v in y.items() if k not in {'identity_sha256', 'identity_pointer_in_received_projection'}}, 'full role projection', bundle=key, index=i)
            require(y['identity_sha256'] == x['actual_identity']['sha256'] and y['identity_pointer_in_received_projection'] == f'/{key}/records/{i}/actual_identity', 'compressed identity locator', bundle=key, index=i)
    require(a['all_15_candidate_copy_records'] == pr['candidate_copies'], 'all candidate copy records exact')
    require(a['all_16_source_relation_records'] == pr['source_relations'], 'all source relation records exact')
    result = dict(actor='/root', checked_utc=datetime.now(timezone.utc).isoformat(),
                  method='Root self-written byte/file-set/closure/JSON projection checks only',
                  acceptance_freeze=ident(F), review_freeze=ident(RF), prior_root_verification=ident(ROOT/'review-verification.json'),
                  counts=dict(acceptance_bindings=105, acceptance_files=13, review_bindings=91, review_files=30,
                              acceptance_external=93, preserved_review_roles=91, prefreeze_current=10,
                              author_bundle_role_records=40, preparation_bundle_role_records=39,
                              copied_records=15, source_records=16),
                  check_count=len(checks), differences=0, checks=checks,
                  author_semantic_record_raw_2169_LF_full_read_claim=False,
                  reviewer_projection_raw_full_read_claim=False,
                  author_reported_verification_inherited=False, old_deep_archive_rerun=False,
                  mathematical_programs=0, received_helpers_executed_imported_sourced=0,
                  new_independent_review_votes=0, original_problem='OPEN')
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(output=ident(OUT), checks=len(checks), differences=0)))

if __name__ == '__main__':
    main()
