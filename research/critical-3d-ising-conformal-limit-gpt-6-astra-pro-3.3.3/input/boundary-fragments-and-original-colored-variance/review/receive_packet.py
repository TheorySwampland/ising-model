"""Self-authored BFV review byte reception only; no mathematical evaluation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'oct11-source-response-route/bfv-review'
AUTHOR = BASE / 'oct11-selected-spin-route/next-boundary-pair-mass-budget'
PREP = BASE / 'oct11-source-response-route/boundary-mass-review-preparation'
FNC = BASE / 'oct11-source-response-route/fnc-review'
ROOT_INTAKE = BASE / 'oct11-root-continuation/bfv-root-intake'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
DIFF = []

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                final_LF=raw.endswith(b'\n'), sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def check(path, expected):
    found = identity(path)
    for field in FIELDS:
        if field in expected and found[field] != expected[field]:
            DIFF.append(dict(path=str(path), field=field, expected=expected[field], actual=found[field]))
    return found

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def copy_exact(original, relative):
    destination = HERE / relative
    assert HERE in destination.parents
    assert not destination.exists(), str(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(original.read_bytes())
    check(destination, identity(original))
    return dict(original_path=str(original), retained_path=relative, **identity(original))

def binding_rows(manifest):
    for key in ('bound_objects', 'bound_files'):
        if key in manifest:
            assert isinstance(manifest[key], list)
            return manifest[key]
    raise ValueError('No recognized explicit binding list')

def resolved_member(freeze_path, row):
    member = Path(row['path'])
    return member if member.is_absolute() else freeze_path.parent / member

def row_identity(row):
    return row.get('identity', row)

freeze_path = AUTHOR / 'bfv-freeze.json'
freeze = read_json(freeze_path)
check(freeze_path, dict(sha256='3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16',
                        bytes=14358, LF=479, git_blob='06d0299aa3319685809ac482ea7d5b05ebe3309f'))
assert len(freeze['bound_objects']) == 46
author_records = []
for row in freeze['bound_objects']:
    original = AUTHOR / row['path']
    assert AUTHOR in original.parents
    check(original, row)
    author_records.append(copy_exact(original, 'received-author/' + row['path']))
author_records.append(copy_exact(freeze_path, 'received-author/bfv-freeze.json'))
expected_author_set = {row['path'] for row in freeze['bound_objects']} | {'bfv-freeze.json'}
actual_author_set = {str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file()}
assert actual_author_set == expected_author_set

prep_freeze_path = PREP / 'preparation-freeze.json'
prep_freeze = read_json(prep_freeze_path)
check(prep_freeze_path, dict(sha256='92de136e671a29e5743fe40f97e2475af3221829448010e65878e1a06fa5c29f'))
for row in prep_freeze['bound_files']:
    check(PREP / row['path'], row)
assert len(prep_freeze['bound_files']) == 43
assert {str(p.relative_to(PREP)) for p in PREP.rglob('*') if p.is_file()} == {
    row['path'] for row in prep_freeze['bound_files']} | {'preparation-freeze.json'}

evidence_records = []
for filename in ('preparation.md', 'bcr-source-reading-map.md', 'execution-and-contact.md',
                 'source-scope.json', 'final-verification.json', 'final-readback.md',
                 'opening-contact.md', 'preparation-freeze.json'):
    evidence_records.append(copy_exact(PREP / filename, 'prior-preparation/' + filename))
for filename in ('final-source-object-coverage.json', 'complete-independent-review.md',
                 'source-reading-and-scope.md', 'contact-and-execution.md', 'review-freeze.json'):
    assert (FNC / filename).exists()
    evidence_records.append(copy_exact(FNC / filename, 'prior-fnc/' + filename))
fnc_freeze_path = FNC / 'review-freeze.json'
check(fnc_freeze_path, dict(sha256='2cb148225e87af2f29c88fa95740a302700146f4fd304fb7bad3f604202199b5'))
fnc_freeze = read_json(fnc_freeze_path)
own_fnc_selected_bindings = []
for item in evidence_records:
    if item['retained_path'].startswith('prior-fnc/') and item['original_path'] != str(fnc_freeze_path):
        matches = [row for row in binding_rows(fnc_freeze)
                   if resolved_member(fnc_freeze_path, row) == Path(item['original_path'])]
        assert len(matches) == 1
        check(Path(item['original_path']), row_identity(matches[0]))
        own_fnc_selected_bindings.append(item['original_path'])
for filename in ('preparation-reception.md', 'root-preparation-verification.json',
                 'candidate-reception.md', 'candidate-verification.json'):
    evidence_records.append(copy_exact(ROOT_INTAKE / filename, 'root-intake/' + filename))

own_prep_scope = read_json(PREP / 'source-scope.json')
own_fnc_scope = read_json(FNC / 'final-source-object-coverage.json')
check(PREP / 'source-scope.json', dict(sha256='140a6b52807d74394388826645cd2815841237db6143dd6cbc382e770f6269ce'))
check(FNC / 'final-source-object-coverage.json', dict(sha256='90da85e6aa6ecb73cc8b2b47b801bf17fbdd37e023041c1f5fd54983774b80fb'))
prior_lookup = {}
for registry_path, records in ((PREP / 'source-scope.json', own_prep_scope['records']),
                              (FNC / 'final-source-object-coverage.json', own_fnc_scope['records'])):
    for record in records:
        prior_lookup.setdefault(record['sha256'], []).append(dict(registry_path=str(registry_path), record=record))

old_integrity = read_json(AUTHOR / 'old-object-integrity.json')
old_freezes = []
old_manifests = {}
for old in old_integrity['records']:
    path = Path(old['freeze_path'])
    actual = check(path, old['freeze_identity'])
    old_freezes.append(dict(path=str(path), **actual,
                            author_reported_bound_count=old['bound_count'],
                            current_full_underlying_recheck=False))
    old_manifests[str(path)] = read_json(path)

source_records = []
manifest = read_json(AUTHOR / 'source-manifest.json')
assert len(manifest['records']) == 37
for source in manifest['records']:
    copied = AUTHOR / source['copied_path']
    original = Path(source['original_readonly_path'])
    actual = check(original, source['identity'])
    check(copied, actual)
    assert copied.read_bytes() == original.read_bytes()
    binding = source['checked_original_binding']
    old_path = Path(binding['freeze'])
    if original == old_path:
        assert actual == identity(old_path)
        binding_kind = 'freeze itself'
    else:
        old_manifest = old_manifests[str(old_path)]
        matches = [row for row in binding_rows(old_manifest)
                   if resolved_member(old_path, row) == original]
        assert len(matches) == 1, (str(original), len(matches))
        check(original, row_identity(matches[0]))
        binding_kind = 'explicit original member'
    check(original, binding['identity'])
    prior = prior_lookup.get(actual['sha256'], [])
    source_records.append(dict(author_copied_path=source['copied_path'],
                               original_path=str(original), **actual,
                               original_binding_freeze=str(old_path), binding_kind=binding_kind,
                               author_locator_records=source['inherited_fixed_source_locators'],
                               own_prior_registry_matches=prior,
                               current_semantic_scope_pending=True,
                               byte_check_is_not_semantic_reading=True))

assert not DIFF, DIFF
output = dict(kind='Own BFV-v1 full packet byte reception; verdict pending',
              reviewer='/root/source_response_route', checked_utc=datetime.now(timezone.utc).isoformat(),
              author_freeze=identity(freeze_path), author_bound_count=46, author_file_count=47,
              own_prep_freeze=identity(prep_freeze_path), own_prep_bound_checked=43,
              own_prep_exact_file_count=44, source_pair_count=37,
              source_original_binding_count=37, old_freeze_identity_count=len(old_freezes),
              own_fnc_review_freeze=identity(fnc_freeze_path),
              own_fnc_selected_binding_checks=own_fnc_selected_bindings,
              author_deep314_checks_not_rerun_or_inherited=True,
              author_records=author_records, evidence_records=evidence_records,
              source_records=source_records, old_freeze_identity_checks=old_freezes,
              mathematical_programs=0, received_helper_execution_import_source=0,
              old_or_candidate_writes=False, remote_writes=0, differences=DIFF,
              verdict=None, original_problem='OPEN')
destination = HERE / 'candidate-reception.json'
assert not destination.exists()
destination.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(dict(checked_utc=output['checked_utc'], author_bound=46, author_files=47,
                      prior_prep_bound=43, source_pairs=37, old_freeze_identities=len(old_freezes),
                      sources_with_personal_prior_matches=sum(bool(r['own_prior_registry_matches']) for r in source_records),
                      retained_evidence=len(evidence_records), differences=len(DIFF))))
