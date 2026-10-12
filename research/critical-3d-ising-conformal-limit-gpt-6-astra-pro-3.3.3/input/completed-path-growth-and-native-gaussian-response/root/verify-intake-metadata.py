"""Root-authored PGR reception: byte, JSON, path and textual-index checks only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'oct11-root-continuation/pgr-root-intake'
CAND = ROOT / 'oct11-selected-spin-route/next-actual-contact-growth-comparison'
PREP = ROOT / 'oct11-main-frontier-audit/pgr-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
identities = {}
checks = []

def read(path):
    return json.loads(Path(path).read_bytes().decode('utf-8'))

def identity(path):
    path = Path(path)
    b = path.read_bytes()
    b.decode('utf-8')
    d = dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
             final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
             git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
    old = identities.setdefault(str(path), d)
    assert old == d, ('changed during intake', str(path))
    return d

def verify(path, expected, label):
    actual = identity(path)
    e = expected.get('identity', expected)
    compared = [k for k in FIELDS if k in e]
    assert 'sha256' in compared and 'git_blob' in compared, (label, 'missing hash')
    assert all(actual[k] == e[k] for k in compared), (label, str(path), actual, e)
    checks.append(dict(label=label, path=str(path), compared_fields=compared, matches=True))
    return actual

def resolve(base, raw):
    p = Path(raw)
    return p if p.is_absolute() else base / p

def members(data):
    for key in ('bound_objects', 'bound_files', 'files'):
        if isinstance(data.get(key), list):
            return data[key]
    raise KeyError('No observed direct-member collection')

def member_for(freeze, path):
    freeze = Path(freeze)
    rows = [r for r in members(read(freeze)) if resolve(freeze.parent, r['path']) == Path(path)]
    assert len(rows) == 1, (str(freeze), str(path), len(rows))
    return rows[0]

def guard(row, label):
    path = Path(row['member_path'])
    verify(path, member_for(row['freeze'], path), label + ' exact old member')
    if 'identity' in row:
        verify(path, row['identity'], label + ' stated identity')

def package(freeze, sha, count, file_count):
    fid = identity(freeze)
    assert fid['sha256'] == sha
    rows = members(read(freeze))
    assert len(rows) == count
    resident = []
    for i, row in enumerate(rows):
        path = resolve(freeze.parent, row['path'])
        verify(path, row, f'{freeze.name} direct {i}')
        if path.is_relative_to(freeze.parent):
            resident.append(str(path))
    actual = sorted(str(p) for p in freeze.parent.rglob('*') if p.is_file())
    assert actual == sorted(resident + [str(freeze)]) and len(actual) == file_count
    return dict(path=str(freeze), identity=fid, bound_objects=count,
                resident_bound=len(resident), external_bound=count-len(resident),
                resident_files_including_freeze=file_count, all_matches=True)

started = datetime.now(timezone.utc).isoformat()
candidate = package(CAND/'pgr-freeze.json',
    '97817cd16de3edf165f212c67aae173dd346caf89830a2cb7b10440abba51107', 94, 78)
preparation = package(PREP/'preparation-freeze.json',
    '2185f3b30a89c902cfa1bbece8ea94741ee7186214110799d38903135621e167', 70, 13)
cf, pf = read(CAND/'pgr-freeze.json'), read(PREP/'preparation-freeze.json')
verify(CAND/cf['main']['path'], cf['main'], 'candidate main')
assert (PREP/'received-old-source-locators.json').read_bytes() == (CAND/'old-source-locators.json').read_bytes()
locator = read(CAND/'old-source-locators.json')
coverage = read(PREP/'source-reading-coverage.json')
intake = read(PREP/'source-intake.json')
reuse = read(PREP/'reuse-and-identity-verification.json')
assert len(locator['sources']) == len(coverage['source_records']) == len(intake['sources']) == 38
by_path = {s['path']:s for s in intake['sources']}
source_relations = []
for loc, cov in zip(locator['sources'], coverage['source_records']):
    path = Path(loc['absolute_path'])
    assert cov['path'] == str(path) and cov['locator_fields'] == loc
    verify(path, loc, 'locator source')
    verify(path, cov['identity'], 'coverage source')
    verify(path, by_path[str(path)]['actual_identity'], 'intake source')
    assert cov['complete_scope_available_to_this_same_actor'] is True
    assert cov['current_complete_body_read'] != cov['same_person_prior_complete_body_reused']
    if cov['same_person_prior_complete_body_reused']:
        rr = reuse['reuse_records'][cov['reuse_record_key']]
        assert path.read_bytes() == Path(rr['exact_prior_alias']).read_bytes()
    source_relations.append(dict(path=str(path), exact_locator_and_intake=True,
        current_complete_body_read=cov['current_complete_body_read'],
        same_person_prior_complete_body_reused=cov['same_person_prior_complete_body_reused']))
current = [s for s in coverage['source_records'] if s['current_complete_body_read']]
old = [s for s in coverage['source_records'] if s['same_person_prior_complete_body_reused']]
assert len(current) == 24 and len(old) == 14
assert sum(s['identity']['LF'] for s in current) == 5702
assert sum(s['identity']['LF'] for s in old) == 3282

assert len(reuse['old_freeze_identity_guards']) == 3
for row in reuse['old_freeze_identity_guards']:
    verify(row['path'], row['identity'], 'preparer old freeze identity')
assert len(reuse['current_evidence_objects']) == 2
for row in reuse['current_evidence_objects']:
    verify(row['path'], row['identity'], 'preparer selected reading evidence')
    guard(row['member_guard'], 'preparer reading evidence')
assert len(reuse['reuse_records']) == 14
old_scope_relations = []
for name, rr in reuse['reuse_records'].items():
    alias = Path(rr['exact_prior_alias'])
    guard(rr['member_guard'], name)
    assert identity(alias)['LF'] == rr['same_person_prior_complete_LF']
    evidence = read(rr['reading_evidence_path'])
    if 'reading_evidence_label' in rr:
        rows = [s for s in evidence['source_records'] if s['label'] == rr['reading_evidence_label']]
        assert len(rows) == 1
        s = rows[0]
        assert rr['historical_reading_record'] == s['same_actor_prior_reading_record']
        assert rr['prior_complete_scope'] == s['current_adoption_scope']
        assert rr['inherited_fixed_locators'] == s['inherited_fixed_repository_locators']
        assert rr['same_person_prior_complete_LF'] == s['same_actor_prior_complete_LF']
    elif 'reading_evidence_record' in rr:
        rows = [s for s in evidence['source_records'] if s['record'] == rr['reading_evidence_record']]
        assert len(rows) == 1
        s = rows[0]
        assert rr['historical_reading_record'] == s['same_person_prior_evidence']
        assert rr['prior_complete_scope'] == s['current_semantic_scope']
        assert rr['inherited_fixed_locators'] == s['inherited_fixed_locators']
        verify(alias, s['identity'], 'WPV historical alias')
    else:
        assert rr['historical_reading_record'] == {k:evidence[k] for k in ('reviewer','candidate_author','semantic_readback')}
        assert evidence['reviewer'] == '/root/main_frontier_audit'
        assert evidence['candidate_author'] == '/root/selected_spin_route'
        assert rr['reading_evidence_fields'] == ['candidate_main','semantic_readback','reviewer','candidate_author']
    old_scope_relations.append(dict(name=name, exact_prior_alias=str(alias),
        direct_old_member_and_literal_historical_projection=True))

si = read(CAND/'source-identities.json')
assert len(si['fresh_copies']) == 24 and len(si['retained_old_copies']) == 14
for row in si['old_authority_identities']:
    verify(row['path'], row, 'candidate old authority identity')
assert len(si['old_authority_identities']) == 3
get_relations = []
for row in si['fresh_copies']:
    path = CAND/row['path']
    actual = verify(path, row, 'candidate fixed GET copy')
    saved = read(CAND/row['get_evidence'])
    assert saved['content'].encode('utf-8') == path.read_bytes()
    assert saved['sha'] == row['returned_blob'] == actual['git_blob']
    assert saved['encoding'] == 'utf-8'
    if 'request' in saved:
        assert saved['request']['ref'] == row['fixed_ref']
        assert saved['request']['path'] == row['repo_path']
    else:
        assert saved['request_fixed_ref'] == row['fixed_ref']
    assert '/blob/'+row['fixed_ref']+'/'+row['repo_path'] in saved['display_url']
    get_relations.append(dict(path=str(path), evidence=row['get_evidence'],
        complete_saved_UTF8_body_and_returned_blob_match=True))
for row in si['retained_old_copies']:
    path = CAND/row['path']
    verify(path, row, 'candidate old source copy')
    verify(row['original_path'], member_for(row['authority_path'], row['original_path']), 'candidate exact old member')
    assert path.read_bytes() == Path(row['original_path']).read_bytes()
publication = read(CAND/'sources/source17.json')['frozen_publication_identities']
assert len(publication) == len(reuse['source17_publication_member_guards']) == len(si['publication7_comparison']) == 7
for row in reuse['source17_publication_member_guards']:
    verify(row['delivered_path'], publication[row['repo_path']], 'source17 exact seven publication members')
for row in si['publication7_comparison']:
    source = next(s for s in si['fresh_copies'] if s['key'] == row['key'])
    assert identity(CAND/source['path'])['sha256'] == row['source17_sha256'] == row['actual_sha256']
    assert row['equal'] is True

pre = read(PREP/'prefreeze-verification.json')
verify(PREP/'prefreeze-verification.json', pf['prefreeze_verification_identity'], 'preparation prefreeze identity')
assert len(pre['resident_baselines']) == 11 and len(pre['external_guarded_paths']) == 58
for row in pre['resident_baselines']:
    verify(row['path'], row['identity'], 'preparation baseline')
external = sorted(str(resolve(PREP,r['path'])) for r in pf['bound_objects'] if not resolve(PREP,r['path']).is_relative_to(PREP))
assert external == sorted(pre['external_guarded_paths'])
main = (CAND/cf['main']['path']).read_text()
tags = re.findall(r'\\tag\{(PGR\d+)\}', main)
assert tags == cf['main_tags'] and len(tags) == 25
request = (CAND/'complete-independent-review-request.md').read_text()
groups = re.findall(r'^(\d+)\. (.*)$', request, re.M)
assert [int(i) for i, _ in groups] == list(range(1,11))
result = dict(kind='Root PGR candidate and preparation metadata reception; no mathematical verification',
    actor='/root', started_utc=started, completed_utc=datetime.now(timezone.utc).isoformat(),
    candidate=candidate, preparation=preparation, identities=identities, checks=checks,
    source_relations=source_relations, old_scope_relations=old_scope_relations,
    saved_GET_relations=get_relations, textual_tags=tags, complete_request_groups=groups,
    difference_count=0, current_source_bodies_read_by_root_inferred_from_hashes=False,
    current_complete_preparer_read_scope_objects=24, prior_complete_preparer_scope_objects=14,
    whole_ancestor_payload_sets_reexecuted=0, mathematical_programs=0,
    received_helper_execute_import_source=0, independent_PGR_votes=0, original_problem='OPEN')
output = OUT/'intake-verification.json'
output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(output=str(output), identity=identity(output), candidate=candidate,
    preparation=preparation, unique_paths=len(identities), checks=len(checks), differences=0), ensure_ascii=False))
