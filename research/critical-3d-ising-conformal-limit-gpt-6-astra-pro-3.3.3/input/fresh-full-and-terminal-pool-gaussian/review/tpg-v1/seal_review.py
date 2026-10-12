"""Own TPG metadata/identity/coverage sealer; no mathematics or received helper execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/tpg-review')
AGENT = OUT.parent
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route')
SOURCE = AUTHOR/'next-native-comparison'
PREP = AGENT/'fresh-gaussian-review-preparation'
FFB_AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/fresh-full-baseline')
for name in ['final-integrity.json', 'review-freeze.json']:
    assert not (OUT/name).exists(), 'Never overwrite frozen output: '+name

def identity(data):
    return {
        'bytes':len(data), 'LF':data.count(b'\n'), 'CR':data.count(b'\r'),
        'sha256':hashlib.sha256(data).hexdigest(),
        'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    }

def check(path, expected):
    assert path.is_file() and not path.is_symlink(), str(path)
    actual = identity(path.read_bytes())
    for key, value in actual.items():
        if key in expected:
            assert expected[key] == value, (str(path),key,expected[key],value)
    if 'sha' in expected:
        assert expected['sha'] == actual['git_blob'], str(path)
    return actual

def rows_of(data):
    return data['files'] if 'files' in data else data['bound_files']

def check_package(path, expected, base=None):
    found = check(path,expected)
    data = json.loads(path.read_text())
    rows = rows_of(data)
    root = base or path.parent
    assert len({r['path'] for r in rows}) == len(rows), str(path)
    for row in rows:
        rel = Path(row['path'])
        assert not rel.is_absolute() and '..' not in rel.parts, row['path']
        check(root/rel,row)
    return {'path':str(path), **found, 'unchanged_bound_files':len(rows)}

def new_json(name, data):
    with (OUT/name).open('x') as handle:
        handle.write(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

candidate_expected = {
    'bytes':51922,'LF':1304,'CR':0,
    'sha256':'63b894da36d746e8d6fee4589d86957e8a43ab823ee51ae43bdac33ff580c8d2',
    'git_blob':'db10e0e70ec9c4e69f1d47c2e0575736df722f48'
}
candidate_checked = check_package(SOURCE/'tpg-freeze.json',candidate_expected)
received_checked = check_package(OUT/'received/tpg-freeze.json',candidate_expected)
candidate = json.loads((OUT/'received/tpg-freeze.json').read_text())
rows = candidate['bound_files']
assert candidate_checked['unchanged_bound_files'] == received_checked['unchanged_bound_files'] == 38
assert sum(row['LF'] for row in rows) == 7888
assert candidate['review_verdicts'] == []
for row in rows:
    assert (SOURCE/row['path']).read_bytes() == (OUT/'received'/row['path']).read_bytes()
receipt = json.loads((OUT/'initial-receipt.json').read_text())
assert receipt['TPG_verdict'] is None
assert not receipt['TPG_body_read_at_receipt']
assert not receipt['QAC_body_or_review_read_at_receipt']
assert receipt['candidate_bound_files'] == 38

prep_expected = {'sha256':'59ed36055d0f0bf13361e1ed20e77d477c0347f7d19eac921948c95bdc697278'}
prep_checked = check_package(PREP/'preparation-freeze.json',prep_expected)
assert prep_checked['unchanged_bound_files'] == 15
prior = json.loads((PREP/'prior-freezes-verified.json').read_text())
preserved = []
for row in prior['prior_packages']:
    base = AGENT if row['label']=='MSB_author_candidate' else None
    found = check_package(Path(row['path']),row,base)
    assert found['unchanged_bound_files'] == row['unchanged_bound_files']
    preserved.append({'label':row['label'],**found})
preserved.append({'label':'fresh_Gaussian_old_source_preparation',**prep_checked})
ffb_own = check_package(AGENT/'ffb-review/review-freeze.json',
                       {'sha256':'0795809f95576b460351b2ec520e7d9bef9f24ec7f0a6571f92595f578493789'})
assert ffb_own['unchanged_bound_files'] == 21
preserved.append({'label':'FFB_complete_nonauthor_review',**ffb_own})
assert len(preserved) == 10

ffb_expected = {
    'bytes':3466,'LF':106,'CR':0,
    'sha256':'555dd8643458c01cf8d030c91035a7ea63fe7e80a8a938516c0a8a9d9a2c4520',
    'git_blob':'8a3b1feef5e3c9c1d3fec05186553cef8efed9cc'
}
ffb_original = check_package(FFB_AUTHOR/'candidate-freeze.json',ffb_expected)
ffb_embedded = check_package(OUT/'received/current-author-ffb/candidate-freeze.json',ffb_expected)
assert ffb_original['unchanged_bound_files'] == ffb_embedded['unchanged_bound_files'] == 12
ffb_own_received = AGENT/'ffb-review/received'
ffb_copy_paths = [r['path'].removeprefix('current-author-ffb/') for r in rows
                  if r['path'].startswith('current-author-ffb/')]
assert len(ffb_copy_paths) == 13
for rel in ffb_copy_paths:
    assert (OUT/'received/current-author-ffb'/rel).read_bytes() == (ffb_own_received/rel).read_bytes()
    assert (OUT/'received/current-author-ffb'/rel).read_bytes() == (FFB_AUTHOR/rel).read_bytes()

author_prep_path = AUTHOR/'preparation-freeze.json'
author_prep_found = check(author_prep_path, {
    'sha256':'5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630',
    'bytes':15548,'LF':287,'CR':0,'git_blob':'8f9915cfed38d6eec9cb3531b2fee0b346f3f2c2'
})
author_prep = json.loads(author_prep_path.read_text())
for row in author_prep['sources']:
    check(AUTHOR/'sources'/row['path'],row)
assert len(author_prep['sources']) == 22
for key, rel in [('preparation','preparation.md'),('acquisition','source-acquisition.json'),
                 ('metadata_program','freeze_preparation.py')]:
    check(AUTHOR/rel,author_prep[key])
author_prep_preservation = {
    'path':str(author_prep_path), **author_prep_found,
    'unchanged_source_files':22,'unchanged_metadata_files':3
}

qac = json.loads((OUT/'qac-source-intake.json').read_text())
qac_packages = []
for entry in qac['packages']:
    result = check_package(Path(entry['manifest']),entry)
    assert result['unchanged_bound_files'] == entry['bound_files_verified']
    qac_packages.append({'label':entry['label'],**result})
assert [r['unchanged_bound_files'] for r in qac_packages] == [5,17]
for row in qac['copies']:
    check(OUT/row['path'],row)
assert len(qac['copies']) == 11
qac_author_copy = check_package(OUT/'post-preparation-sources/qac-author/qac-freeze.json',
                              qac['packages'][0])
assert qac_author_copy['unchanged_bound_files'] == 5
check(OUT/'post-preparation-sources/qac-review/qac-review-freeze.json',qac['packages'][1])

reuse = json.loads((OUT/'source-reuse.json').read_text())
leaf = json.loads((OUT/'source-cache-leaf-evidence.json').read_text())
assert leaf['fixed_ref'] == '4629abec4329d61616b606f8f42e7eaa2b36010b'
assert leaf['root_tree'] == 'b979c6dc5bb3f5b9808848994663fe0e830577f8'
assert len(leaf['sources']) == len(reuse['candidate_fixed_sources']) == 13
assert not leaf['mismatches'] and leaf['new_TPG_repository_GETs'] == 0
for row in leaf['sources']:
    actual = check(OUT/row['candidate_path'],row)
    assert actual['git_blob'] == row['leaf']['sha']
    assert actual['bytes'] == row['leaf']['size']
    assert row['leaf']['type'] == 'blob'
for row in reuse['candidate_fixed_sources']:
    actual = check(OUT/row['candidate_path'],row)
    for old in row['prior_exact_copies']:
        assert check(Path(old['path']),actual) == actual
assert len([r for r in reuse['candidate_fixed_sources'] if not r['prior_exact_copies']]) == 1

coverage = json.loads((OUT/'coverage.json').read_text())
assert coverage['verdict'] == 'REVISE — provenance only'
assert coverage['mandatory_corrections'] == coverage['packet_approval_blockers'] == 1
assert coverage['mathematical_corrections'] == coverage['mathematical_blockers'] == 0
assert [r['id'] for r in coverage['requests']] == list(range(1,11))
assert all(r['complete'] for r in coverage['requests'])
assert [r['result'] for r in coverage['requests']] == ['pass']*9+['revise_provenance_R1']
assert [r['id'] for r in coverage['formulas']] == ['TPG'+str(i) for i in range(1,28)]
assert all(r['proof_checked'] and r['result']=='pass within stated domain' for r in coverage['formulas'])
assert {(r['path'],r['LF'],r['sha256']) for r in coverage['packet_reading']} == {
    (r['path'],r['LF'],r['sha256']) for r in rows}
assert all(r['complete_content_covered'] and not r['helper_executed'] for r in coverage['packet_reading'])
assert [n for s in coverage['main_scope'] for n in range(s['LF'][0],s['LF'][1]+1)] == list(range(1,372))
assert len(coverage['QAC_post_preparation']['reading']) == 11
assert all(r['complete_content_read'] for r in coverage['QAC_post_preparation']['reading'])
main = OUT/'received'/coverage['candidate']['path']
main_found = check(main,coverage['candidate'])
main_lines = main.read_text().splitlines()
tags = [(n,re.search(r'\\tag\{(TPG\d+)\}',line).group(1))
        for n,line in enumerate(main_lines,1) if re.search(r'\\tag\{(TPG\d+)\}',line)]
assert tags == [(r['tag_LF'],r['id']) for r in coverage['formulas']]
assert [n for n,line in enumerate(main_lines,1) if line.startswith('## ')] == [
    scope['LF'][0] for scope in coverage['main_scope'][1:]]

finding = coverage['findings'][0]
assert len(coverage['findings']) == 1 and finding['id'] == 'R1'
assert not finding['mathematical_correction']
assert not finding['author_correction_received_at_review']
for location in finding['locations']:
    check(OUT/'received'/location['path'],{'sha256':location['sha256']})
controlling_role = check(OUT/finding['controlling_source']['path'],finding['controlling_source'])
assert 'SSG/QAC, coauthored' in main_lines[365]
ledger_lines = (OUT/'received/tpg-source-reading-and-contributions.md').read_text().splitlines()
assert 'current coauthor manuscript' in ledger_lines[54]

review_expected = {
    'bytes':38605,'LF':230,'CR':0,
    'sha256':'a10fa878fd4b1a1bbd4e8bc52f2c5aeda11ed3cfccd2955b05c83446c8bb7161',
    'git_blob':'53bad42539a46f92b64d418fb0aa6bfeb1f66537'
}
review_found = check(OUT/'complete-independent-review.md',review_expected)
assert 'REVISE, provenance only' in (OUT/'complete-independent-review.md').read_text()
assert 'Bayes quotient, whose denominator is strictly positive' in (OUT/'complete-independent-review.md').read_text()
primary = json.loads((OUT/'primary-reading.json').read_text())
assert primary['Newman']['no_primary_assets_in_review_package']
assert not (AGENT/'tpg-primary-reading-temporary').exists()
for path in OUT.rglob('*'):
    if path.is_file():
        assert path.suffix in {'.md','.json','.py'}, str(path)
        assert not path.is_symlink(), str(path)

now = datetime.now(timezone.utc).isoformat()
integrity = {
    'kind':'TPG complete independent review final byte/coverage gate',
    'reviewer':'/root/source_response_route','checked_at_utc':now,
    'candidate':candidate_checked,'received_candidate':received_checked,
    'candidate_main':main_found,'complete_review':review_found,
    'candidate_bound_files':38,'candidate_bound_LF':7888,'candidate_manifest_LF':1304,
    'preserved_prior_packages':preserved,
    'additional_FFB_author_package':ffb_original,
    'FFB_own_previous_full_reading_exact_copy_count':13,
    'additional_selected_spin_original_preparation':author_prep_preservation,
    'new_QAC_source_packages_unchanged':qac_packages,
    'QAC_copied_source_objects':11,'current_fixed_repository_sources':13,
    'SSG_controlling_role_source':controlling_role,
    'full_numbered_formulas':27,'complete_request_groups':10,
    'all_unnumbered_proofs_limits_and_zero_cases_checked':True,
    'verdict':'REVISE — provenance only','mandatory_corrections':1,
    'mathematical_corrections':0,'mathematical_blockers':0,'packet_approval_blockers':1,
    'correction_id':'R1','correction_locations':2,'author_correction_received':False,
    'received_helpers_executed':0,'mathematical_programs':0,'new_repository_GETs':0,
    'new_primary_source':'Newman printed pages1-3 only; own DSS primary preparation reused',
    'primary_fulltext_assets_in_packet':0,'temporary_primary_assets_remaining':0,
    'author_candidate_mutations':0,'old_frozen_object_mutations':0,'repository_mutations':0,
    'metadata_execution':'uv run --no-project seal_review.py',
    'original_problem':'OPEN','new_ancestor_votes':0
}
new_json('final-integrity.json',integrity)
bound = []
for path in sorted(OUT.rglob('*')):
    if path.is_file():
        assert not path.is_symlink()
        bound.append({'path':path.relative_to(OUT).as_posix(),**identity(path.read_bytes())})
freeze = {
    'kind':'TPG-v1 complete independent nonauthor review freeze','frozen_at_utc':now,
    'reviewer':'/root/source_response_route','authors':['/root/selected_spin_route','/root'],
    'candidate_main_sha256':main_found['sha256'],
    'candidate_manifest_sha256':candidate_expected['sha256'],
    'own_preparation_sha256':prep_expected['sha256'],
    'own_prior_FFB_review_freeze_sha256':ffb_own['sha256'],
    'verdict':'REVISE — provenance only','mandatory_corrections':1,
    'mathematical_corrections':0,'mathematical_blockers':0,'packet_approval_blockers':1,
    'correction_id':'R1','locations':2,'author_correction_received':False,
    'complete_main_LF_read':371,'numbered_formulas_checked':27,'complete_request_groups':10,
    'all_unnumbered_proofs_checked':True,'current_proof_contribution_from_reviewer':False,
    'new_ancestor_votes':0,'received_helpers_executed':0,'mathematical_programs':0,
    'primary_fulltext_assets':0,'publication_policy':'Root only; no old bytes altered',
    'original_problem':'OPEN','bound_files':bound
}
new_json('review-freeze.json',freeze)
print(json.dumps({
    'review':review_found,'freeze':identity((OUT/'review-freeze.json').read_bytes()),
    'bound_files':len(bound),'candidate_files':38,'preserved_prior_packages':len(preserved),
    'additional_author_preparation_objects':25,'additional_QAC_packages':[5,17],
    'candidate_and_source_mismatches':0,'verdict':freeze['verdict'],
    'mandatory_corrections':1,'mathematical_corrections':0,'mathematical_blockers':0,
    'packet_approval_blockers':1,'frozen_at_utc':now
},ensure_ascii=False,indent=2))

