"""Self-written metadata only: current preparation bindings and immutable freeze."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-preparation')
LOCATOR = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/original-positive-response-route/source-completion-after-lqp/old-source-locators.json')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
FREEZE = ROOT / 'preparation-freeze.json'
REPORT = ROOT / 'final-object-verification.json'


def identity(path):
    content = path.read_bytes()
    content.decode('utf-8')
    return {
        'bytes': len(content), 'LF': content.count(b'\n'),
        'CR': content.count(b'\r'), 'final_LF': content.endswith(b'\n'),
        'sha256': hashlib.sha256(content).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(content)).encode() + b'\0' + content).hexdigest()
    }


def read_local(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def external_objects():
    sources = read_local('source-reading-records.json')
    evidence = read_local('personal-evidence-verification.json')
    assert len(sources['sources']) == 30
    assert len(sources['additional_old_sources']) == 6
    assert len(evidence['personal_source_relations']) == 23
    assert len(evidence['personal_reading_evidence']) == 12
    assert len(evidence['authorities']) == 10
    assert len(evidence['peer_fixed_frame_members']) == 4
    result = {}

    def add(path, expected, role):
        path = Path(path)
        assert path.is_absolute() and path.is_file() and not path.is_symlink()
        assert not path.is_relative_to(ROOT)
        expected = {key: expected[key] for key in KEYS}
        key = str(path)
        if key in result:
            assert result[key]['identity'] == expected
            if role not in result[key]['roles']:
                result[key]['roles'].append(role)
        else:
            result[key] = {'path': key, 'identity': expected, 'roles': [role]}

    for row in sources['sources']:
        assert row['personal_reading_scope']['complete_personal_body_reading']
        add(row['path'], row['identity'], 'handed old object: ' + row['label'])
    for row in sources['additional_old_sources']:
        add(row['path'], row['identity'], 'additional exact personally read old body: ' + row['label'])
    for row in evidence['personal_source_relations']:
        add(row['personal_path'], row['identity'], 'exact personal counterpart: ' + row['label'])
    for row in evidence['personal_reading_evidence']:
        add(row['path'], row['identity'], 'exact personal reading evidence')
    for row in evidence['authorities']:
        add(row['path'], row['identity'], 'direct old authority identity; not whole ancestry: ' + row['label'])
    for row in evidence['peer_fixed_frame_members']:
        add(row['path'], row['identity'], 'previous actual fixed peer GET frame')
    add(LOCATOR, {
        'bytes': 27112, 'LF': 513, 'CR': 0, 'final_LF': True,
        'sha256': 'b66f86e7b29f4dc32b2122f6a4307797aa0992fabfdfd781cec07e156019c35c',
        'git_blob': '21bb17c776722f333021cff7dfdf96e5fe96ce2d'
    }, 'original handed pure-old locator')
    assert (ROOT / 'old-source-locators.json').read_bytes() == LOCATOR.read_bytes()
    return [result[key] for key in sorted(result)]


def direct_checks():
    checked = []
    for row in external_objects():
        actual = identity(Path(row['path']))
        checked.append({
            'path': row['path'], 'roles': row['roles'],
            'actual': actual, 'expected': row['identity'],
            'equal': actual == row['identity']
        })
    assert all(row['equal'] for row in checked)
    return checked


def resident_files():
    result = []
    for path in sorted(ROOT.rglob('*')):
        assert not path.is_symlink()
        if path.is_file() and path != FREEZE:
            result.append(path)
    return result


def audit():
    assert not FREEZE.exists() and not REPORT.exists()
    checks = direct_checks()
    report = {
        'actor': '/root/selected_spin_route',
        'verified_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Current direct external identities only; all semantic reading is separately authored.',
        'external_objects_checked': len(checks),
        'identity_mismatches': sum(not row['equal'] for row in checks),
        'candidate_contact': False, 'candidate_verdict': None,
        'new_votes': 0, 'whole_ancestor_audit_claimed': False,
        'checks': checks
    }
    with REPORT.open('x', encoding='utf-8') as handle:
        handle.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'report': str(REPORT), 'identity': identity(REPORT),
                      'checked': len(checks), 'mismatches': 0}))


def freeze():
    assert not FREEZE.exists()
    assert (ROOT / 'final-readback.md').is_file()
    checks = direct_checks()
    report = read_local('final-object-verification.json')
    assert report['checks'] == checks and report['identity_mismatches'] == 0
    resident = resident_files()
    external = external_objects()
    bound = [
        {'binding_kind': 'resident', 'path': str(path.relative_to(ROOT)), **identity(path)}
        for path in resident
    ] + [
        {'binding_kind': 'external', 'path': row['path'], 'roles': row['roles'], **row['identity']}
        for row in external
    ]
    manifest = {
        'actor': '/root/selected_spin_route', 'unit': 'Ising3.3.3',
        'stage': 'Independent pure-old source preparation before formal FEP full-candidate handoff',
        'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'root': str(ROOT), 'candidate_contact': False, 'candidate_verdict': None,
        'new_votes': 0, 'original_problem': 'OPEN',
        'source_scope': {'core_old_objects': 30, 'additional_exact_old_bodies': 6,
                         'personal_source_relations': 23, 'personal_reading_evidence': 12,
                         'direct_old_authority_identities': 10,
                         'new_full_fixed_body_GETs': 1,
                         'previous_actual_peer_frame_members': 4, 'peer_fixed_leaves': 6},
        'execution_scope': {'mathematical_programs': 0, 'received_helper_execution': 0,
                            'remote_writes': 0, 'peer_writes': 0, 'old_frozen_edits': 0,
                            'current_metadata_display_key_failures': 1,
                            'functions_parse_failures': 1,
                            'failure_fully_recovered': True, 'source_display_clips': 1,
                            'source_wrapper_repeat_display_clips': 1,
                            'original_mathematical_main_display_clips': 0,
                            'clipped_fields_fully_recovered': True,
                            'outer_output_clips': 0,
                            'unfrozen_prose_formatting_correction': True},
        'binding_count': len(bound), 'resident_binding_count': len(resident),
        'external_binding_count': len(external),
        'resident_file_count_including_this_manifest': len(resident) + 1,
        'resident_files': [str(path.relative_to(ROOT)) for path in resident] + [FREEZE.name],
        'self_identity_policy': 'Manifest excludes its own identity; exact identity is printed externally after creation.',
        'historical_scope': 'No old candidate, review, preparation or acceptance was changed; no whole ancestor audit is claimed.',
        'bound_objects': bound
    }
    with FREEZE.open('x', encoding='utf-8') as handle:
        handle.write(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'freeze': str(FREEZE), 'identity': identity(FREEZE),
                      'bindings': len(bound), 'resident': len(resident),
                      'external': len(external), 'files': len(resident) + 1}))


def verify():
    manifest = read_local(FREEZE.name)
    actual_set = sorted(str(path.relative_to(ROOT)) for path in ROOT.rglob('*') if path.is_file())
    expected_set = sorted(manifest['resident_files'])
    assert actual_set == expected_set
    for row in manifest['bound_objects']:
        path = ROOT / row['path'] if row['binding_kind'] == 'resident' else Path(row['path'])
        assert identity(path) == {key: row[key] for key in KEYS}, str(path)
    print(json.dumps({'verified_utc': datetime.now(timezone.utc).isoformat(),
                      'freeze_identity': identity(FREEZE),
                      'binding_checks': len(manifest['bound_objects']),
                      'exact_fileset': len(actual_set), 'mismatches': 0,
                      'writes': 0, 'candidate_contact': False}))


if __name__ == '__main__':
    mode = sys.argv[1]
    assert mode in {'audit', 'freeze', 'verify'}
    {'audit': audit, 'freeze': freeze, 'verify': verify}[mode]()
