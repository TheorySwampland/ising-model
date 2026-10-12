from pathlib import Path
import base64
import hashlib
import json
from datetime import datetime, timezone

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/eiv-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-original-colored-variance-comparison')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/even-overlap-review-preparation')

def ident(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'lf': data.count(b'\n'), 'cr': data.count(b'\r'), 'final_lf': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

freeze_path = AUTHOR / 'candidate-freeze.json'
freeze_data = freeze_path.read_bytes()
assert ident(freeze_data)['sha256'] == 'f33d1f2eeb51eb16b17a3a7cd1c5163f435d358d745c5c885c317440b4eb51b6'
manifest = json.loads(freeze_data)
assert len(manifest['bound']) == 54
observed_set = sorted(str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file())
assert observed_set == sorted(manifest['complete_resident_file_set_including_freeze'])
assert len(observed_set) == 44
received_author = HERE / 'received-author'
received_external = HERE / 'received-external'
assert not received_author.exists() and not received_external.exists()
rows = []
failures = []
external_number = 0
for record in manifest['bound']:
    original = AUTHOR / record['path'] if record['scope'] == 'resident' else Path(record['path'])
    data = original.read_bytes()
    actual = ident(data)
    differences = {key: {'expected': record[key], 'actual': actual[key]} for key in ('bytes', 'lf', 'cr', 'sha256', 'git_blob') if record[key] != actual[key]}
    if differences:
        failures.append({'path': str(original), 'differences': differences})
    if record['scope'] == 'resident':
        retained = received_author / record['path']
    else:
        external_number += 1
        retained = received_external / (f'{external_number:02d}-' + original.name)
    rows.append({'author_record': record, 'original_path': str(original), 'retained_path': str(retained), 'actual': actual, 'differences': differences})
assert not failures
for row in rows:
    retained = Path(row['retained_path'])
    retained.parent.mkdir(parents=True, exist_ok=True)
    retained.write_bytes(Path(row['original_path']).read_bytes())
    assert ident(retained.read_bytes()) == row['actual']
(received_author / 'candidate-freeze.json').write_bytes(freeze_data)
source_pairs = []
saved_gets = []
for row in rows:
    record = row['author_record']
    if record['scope'] == 'resident' and record['path'].startswith('sources/'):
        source_id = Path(record['path']).stem
        family, kind = source_id.split('-')
        prep_file = PREP / 'sources' / (family.upper() + ('-review' if kind == 'review' else '') + '.md')
        prep_data = prep_file.read_bytes()
        author_data = Path(row['retained_path']).read_bytes()
        assert prep_data == author_data
        source_pairs.append({'source_id': source_id, 'author_original': row['original_path'], 'author_retained': row['retained_path'], 'own_preparation_source': str(prep_file), 'identity': ident(prep_data), 'exact_bytes_equal': True, 'reading_basis': 'Own frozen preparation exact canonical reading domain; author reading is not inherited.'})
    if record['scope'] == 'resident' and record['path'].startswith('source-get/'):
        saved = json.loads(Path(row['retained_path']).read_bytes())
        body = saved['content'].encode('utf-8') if saved['encoding'] == 'utf-8' else base64.b64decode(saved['content'], validate=True)
        source_file = received_author / 'sources' / (Path(record['path']).stem + '.md')
        assert body == source_file.read_bytes()
        assert saved['sha'] == ident(body)['git_blob']
        assert saved['ref'] == manifest['source_ref']
        saved_gets.append({'receipt_path': row['retained_path'], 'source_path': str(source_file), 'saved_receipt_fields_except_body': {k: v for k, v in saved.items() if k != 'content'}, 'decoded_identity': ident(body), 'exact_source_equal': True, 'returned_sha_matches_git_blob': True, 'reviewer_new_GET': False})
assert len(source_pairs) == 18 and len(saved_gets) == 12
prior_six = []
for row in rows:
    if row['author_record']['scope'] == 'external' and '/sources/' in row['original_path']:
        source_file = received_author / 'sources' / Path(row['original_path']).name
        assert source_file.read_bytes() == Path(row['retained_path']).read_bytes()
        prior_six.append({'external_original': row['original_path'], 'external_retained': row['retained_path'], 'resident_source': str(source_file), 'exact_bytes_equal': True})
assert len(prior_six) == 6
sui_data = (received_author / 'sources/sui-main.md').read_bytes()
sui_body = b''.join(sui_data.splitlines(keepends=True)[2:])
assert ident(sui_body)['sha256'] == '81d136da0475ebafe88b26b8bbd295252b6eba0b967bea6612b82e99d000261d'
own_freeze = PREP / 'preparation-freeze.json'
assert ident(own_freeze.read_bytes())['sha256'] == '8c11873206bef8cdc3bb9d92014ccee1bc91ae970abff1860c53bd37999eb6ec'
old_locator = PREP / 'received-old-source-locators.json'
assert old_locator.read_bytes() == (received_author / 'old-source-locators.json').read_bytes()
result = {'kind': 'EIV-v1 independent direct author packet metadata intake', 'verified_utc': datetime.now(timezone.utc).isoformat(), 'reviewer': '/root/source_response_route', 'author_freeze_original': str(freeze_path), 'author_freeze_retained': str(received_author / 'candidate-freeze.json'), 'author_freeze_identity': ident(freeze_data), 'author_bound_count': len(rows), 'author_resident_bound_count': sum(r['author_record']['scope'] == 'resident' for r in rows), 'author_external_bound_count': external_number, 'author_complete_resident_file_set': observed_set, 'retained_author_file_count': len(list(received_author.rglob('*'))) - sum(p.is_dir() for p in received_author.rglob('*')), 'retained_external_file_count': len(list(received_external.iterdir())), 'bound_verifications': rows, 'own_preparation_freeze': {'path': str(own_freeze), 'identity': ident(own_freeze.read_bytes()), 'all_66_prior_members_reverified': False}, 'same_reader_source_pairs': source_pairs, 'author_saved_get_decodes': saved_gets, 'six_author_prior_copy_equalities': prior_six, 'pure_locator_exact_preparation_equality': True, 'SUI_current_252_LF_to_historical_250_LF': {'operation': 'Byte removal of exactly first two publication-status lines; no historical GET or proof execution.', 'current': ident(sui_data), 'body_after_two_lines': ident(sui_body)}, 'source_identity_failures': failures, 'received_helper_execution_import_source': 0, 'mathematical_programs': 0, 'reviewer_new_GET': 0, 'remote_or_other_unit_writes': 0, 'review_verdict': None}
save_json(HERE / 'candidate-intake.json', result)
print(json.dumps({'verified_utc': result['verified_utc'], 'bound': len(rows), 'author_directory_files': len(observed_set), 'retained_copies_including_author_freeze': 55, 'own_preparation_source_pairs': len(source_pairs), 'decoded_author_saved_GETs': len(saved_gets), 'author_prior_six_pairs': len(prior_six), 'differences': len(failures), 'math_and_received_helper_execution': 0}))
