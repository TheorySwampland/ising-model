"""Self-written identity/inventory metadata only; no mathematical evaluation.

Never imports or executes a received helper. All writes stay in this new stage.
"""
from pathlib import Path
import datetime
import hashlib
import json
import re
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-contact-growth-comparison')
OWN = ROOT.parent
REF = 'f1c2534a665ed02c2f17a0fa83840830832c4842'
MAIN = 'completed-path-growth-and-native-gaussian-response.md'
FREEZE = 'pgr-freeze.json'

def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def ident(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def write_new(path, value):
    if path.exists():
        raise RuntimeError('Refusing to replace existing object: ' + str(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def member_records(data):
    for key in ('bound_objects', 'bindings', 'objects'):
        if key in data and isinstance(data[key], list):
            return data[key]
    raise RuntimeError('No recognized frozen member list')

def fixed_request(got):
    if 'request' in got:
        return got['request'], 'explicit saved request fields'
    prefix = 'https://github.com/TheorySwampland/ising-model/blob/' + REF + '/'
    if got.get('request_fixed_ref') != REF or not got.get('display_url', '').startswith(prefix):
        raise RuntimeError('Unrecognized retained governance GET schema')
    return {'repository_full_name': 'TheorySwampland/ising-model', 'ref': REF,
            'path': got['display_url'][len(prefix):]}, 'saved fixed ref and returned exact display URL'

def member_identity(authority, source):
    data = json.loads(authority.read_text())
    matches = []
    for record in member_records(data):
        value = record.get('path', record.get('absolute_path'))
        if value is None:
            continue
        path = Path(value)
        if not path.is_absolute():
            path = authority.parent / path
        if path == source:
            matches.append(record)
    if not matches:
        raise RuntimeError('Missing exact old member: ' + str(source))
    actual = ident(source)
    for key, value in actual.items():
        present = [record[key] for record in matches if key in record]
        if key in ('bytes', 'sha256', 'git_blob') and not present:
            raise RuntimeError('Old member identity field absent: ' + key)
        if any(item != value for item in present):
            raise RuntimeError('Old member identity mismatch: ' + str(source) + ' / ' + key)
    return actual

REMOTE_KEYS = [
    'agents', 'own-problem', 'peer-entry', 'cpg-main', 'cpg-review',
    'relative-scout', 'relative-main', 'relative-review', 'intake-17',
    'ctr-main', 'ctr-review', 'cc-main', 'cc-review', 'cc-handoff',
    'osr-main', 'osr-review', 'osg-main', 'osg-review', 'ghsc-main',
    'ghsc-review', 'batch17-report', 'source17', 'real-main', 'real-review'
]
QPF = OWN / 'next-actual-fk-feedback-comparison'
PPD = OWN / 'next-four-component-pool'
BCR = OWN / 'next-native-conditional-source-response'
AUTHORITIES = [QPF / 'qpf-freeze.json', PPD / 'ppd-freeze.json', BCR / 'bcr-freeze.json']
OLD_SPECS = [
    ('cfk-main.md', QPF / 'sources/cfk-main.md', AUTHORITIES[0]),
    ('cfk-review.md', QPF / 'sources/cfk-review.md', AUTHORITIES[0]),
    ('ssg-main.md', QPF / 'sources/ssg-main.md', AUTHORITIES[0]),
    ('ssg-review.md', QPF / 'sources/ssg-review.md', AUTHORITIES[0]),
    ('ssg-roles.md', QPF / 'sources/ssg-roles.md', AUTHORITIES[0]),
    ('ppd-main.md', QPF / 'sources/ppd-main.md', AUTHORITIES[0]),
    ('ppd-review.md', QPF / 'sources/ppd-review.md', AUTHORITIES[0]),
    ('ppd-roles.md', QPF / 'sources/ppd-roles.md', AUTHORITIES[0]),
    ('mpc-main.md', PPD / 'sources/mpc-main.md', AUTHORITIES[1]),
    ('mpc-review.md', PPD / 'sources/mpc-review.md', AUTHORITIES[1]),
    ('sp-main.md', PPD / 'sources/SP.md', AUTHORITIES[1]),
    ('sp-review.md', PPD / 'sources/SP-review.md', AUTHORITIES[1]),
    ('irm-main.md', BCR / 'sources/irm-main.md', AUTHORITIES[2]),
    ('irm-review.md', BCR / 'sources/irm-review.md', AUTHORITIES[2])
]
PUBLICATION7 = {
    'relative-scout': '1bcc646f1da68c5429fb5d9a1cdecdcba2b6703f6f4783f72a3e626fa597cacc',
    'relative-main': '50fe140e838e000eff2c1ec5b4b31b84f4a396b8fa6d3e072d0748ce09fce861',
    'relative-review': 'cb699baffcfd7e6cbd8c97ec53a56a79e1da6036ce8a5873378cd9215ac84861',
    'cpg-main': '934521da870c934cfd7dd45b8bf7a85978e20e9018797361e18037d6c49086b3',
    'cpg-review': 'd8985f48212771da47d72144d02ff803c014e3c4b3820ef7c2d8f6bf28bd22e9',
    'intake-17': '0063250b594ab938a801d3a112fdd0c858b3a466a71140f757deddb0020e9239',
    'batch17-report': 'cbdbd24df89aa38f960e09c914ba44d74201a830461da62bc8bdd3fb3b0996db'
}

def collect():
    remote = []
    for key in REMOTE_KEYS:
        evidence = ROOT / 'get-evidence' / (key + '-get.json')
        got = json.loads(evidence.read_text())
        suffix = '.json' if key == 'source17' else '.md'
        copied = ROOT / 'sources' / (key + suffix)
        item = ident(copied)
        request, request_scope = fixed_request(got)
        if request['ref'] != REF or request['repository_full_name'] != 'TheorySwampland/ising-model':
            raise RuntimeError('Wrong fixed remote request: ' + key)
        if got['encoding'] != 'utf-8' or copied.read_bytes() != got['content'].encode('utf-8'):
            raise RuntimeError('UTF8 body mismatch: ' + key)
        if item['git_blob'] != got['sha']:
            raise RuntimeError('Returned blob mismatch: ' + key)
        remote.append({'key': key, 'path': str(copied.relative_to(ROOT)),
                       'repo_path': request['path'], 'fixed_ref': REF, 'request_scope': request_scope,
                       'get_evidence': str(evidence.relative_to(ROOT)), **item,
                       'returned_blob': got['sha'], 'body_and_blob_verified': True})
    old = []
    for name, source, authority in OLD_SPECS:
        item = member_identity(authority, source)
        destination = ROOT / 'sources' / name
        if destination.exists():
            raise RuntimeError('Old copy destination exists: ' + name)
        with destination.open('xb') as handle:
            handle.write(source.read_bytes())
        if ident(destination) != item:
            raise RuntimeError('Copy mismatch: ' + name)
        old.append({'key': name.removesuffix('.md'), 'path': str(destination.relative_to(ROOT)),
                    'original_path': str(source), 'authority_path': str(authority),
                    **item, 'exact_old_member_and_copy_verified': True})
    oldids = [{'path': str(path), **ident(path)} for path in AUTHORITIES]
    publication = []
    for key, expected in PUBLICATION7.items():
        current = next(item for item in remote if item['key'] == key)
        publication.append({'key': key, 'source17_sha256': expected,
                            'actual_sha256': current['sha256'], 'equal': expected == current['sha256']})
    write_new(ROOT / 'source-identities.json', {
        'kind': 'PGR current direct source metadata only; not a mathematical verification',
        'actor': '/root/selected_spin_route', 'created_utc': stamp(), 'fixed_ref': REF,
        'fresh_copies': remote, 'retained_old_copies': old, 'old_authority_identities': oldids,
        'publication7_comparison': publication,
        'remote_returned_body_and_blob_differences': 0, 'old_member_or_copy_differences': 0,
        'older_full_packages_reverified': 0})
    write_new(ROOT / 'old-source-locators.json', {
        'kind': 'Pure old-source locators; no PGR candidate formula, proof summary or expected verdict',
        'actor': '/root/selected_spin_route', 'fixed_ref': REF, 'created_utc': stamp(),
        'reader_requirement': 'Read each required main and its complete review in the stated identity; record your own proof/source scope and roles. No inherited primary reading or new independent votes.',
        'version_requirement': 'Keep scratch openings, later full reviews and source17/batch17 acceptance distinct. CTR, GHSC and real-response reviews name earlier identities; current published texts are read directly. Reviewer optional IR-C and intake-17 Section 7 are disclosed but not adopted by this author.',
        'sources': [{'absolute_path': str(ROOT / item['path']),
                     'repo_path': item.get('repo_path'), 'fixed_ref': item.get('fixed_ref'),
                     'original_path': item.get('original_path'), 'authority_path': item.get('authority_path'),
                     'bytes': item['bytes'], 'LF': item['LF'], 'sha256': item['sha256'],
                     'git_blob': item['git_blob']} for item in remote + old]})
    print(json.dumps({'created_utc': stamp(), 'fresh_copies': len(remote), 'old_copies': len(old),
                      'old_authorities': len(oldids), 'publication7_differences': sum(not x['equal'] for x in publication),
                      'version_identities': {key: next(x['sha256'] for x in remote if x['key'] == key)
                                             for key in ('ctr-main', 'ghsc-main', 'real-main')},
                      'source_identity': ident(ROOT / 'source-identities.json')}, ensure_ascii=False))

def verify_sources():
    data = json.loads((ROOT / 'source-identities.json').read_text())
    errors = []
    for item in data['fresh_copies']:
        path = ROOT / item['path']
        actual = ident(path)
        if any(actual[k] != item[k] for k in actual):
            errors.append(item['path'])
        got = json.loads((ROOT / item['get_evidence']).read_text())
        if path.read_bytes() != got['content'].encode('utf-8') or actual['git_blob'] != got['sha']:
            errors.append(item['get_evidence'])
    for item in data['retained_old_copies']:
        path, old = ROOT / item['path'], Path(item['original_path'])
        if path.read_bytes() != old.read_bytes() or any(ident(path)[k] != item[k] for k in ident(path)):
            errors.append(item['path'])
        member_identity(Path(item['authority_path']), old)
    for item in data['old_authority_identities']:
        if any(ident(Path(item['path']))[k] != item[k] for k in ident(Path(item['path']))):
            errors.append(item['path'])
    source17 = json.loads((ROOT / 'sources/source17.json').read_text())['frozen_publication_identities']
    prefix = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/'
    for key in PUBLICATION7:
        current = next(item for item in data['fresh_copies'] if item['key'] == key)
        declared = source17[current['repo_path'].removeprefix(prefix)]
        if any(current[field] != declared[field] for field in ('bytes', 'sha256', 'git_blob')):
            errors.append('source17 publication identity: ' + key)
        compared = next(item for item in data['publication7_comparison'] if item['key'] == key)
        if compared['source17_sha256'] != declared['sha256'] or compared['equal'] is not True:
            errors.append('source17 comparison metadata: ' + key)
    if errors:
        raise RuntimeError('Source identity differences: ' + repr(errors))
    return data

def freeze():
    data = verify_sources()
    path = ROOT / FREEZE
    if path.exists():
        raise RuntimeError('Freeze already exists')
    residents = sorted(p for p in ROOT.rglob('*') if p.is_file())
    externals = sorted(set(Path(item['original_path']) for item in data['retained_old_copies']) | set(AUTHORITIES))
    bindings = [{'path': str(p.relative_to(ROOT)), 'kind': 'resident', **ident(p)} for p in residents]
    bindings += [{'path': str(p), 'kind': 'external_exact_old_member_or_authority', **ident(p)} for p in externals]
    tags = re.findall(r'\\tag\{(PGR\d+)\}', (ROOT / MAIN).read_text())
    write_new(path, {
        'candidate': 'PGR-v1', 'unit': 'Ising 3.3.3', 'frozen_utc': stamp(),
        'proof_author': '/root/selected_spin_route',
        'root_role': 'Task direction and post-disclosure scope questions; no new PGR proof step and no independent vote',
        'independent_verdict': None, 'independent_votes': 0, 'original_problem': 'OPEN',
        'main': {'path': MAIN, **ident(ROOT / MAIN)}, 'main_tags': tags,
        'complete_review_request_groups': 10, 'new_source_fixed_ref': REF,
        'fresh_exact_remote_copies': len(data['fresh_copies']),
        'retained_exact_old_copies': len(data['retained_old_copies']),
        'old_authority_identities': len(data['old_authority_identities']),
        'sources_verified_directly_without_older_package_replay': True,
        'unread_offered_OV_MCE_MGC_RG_bodies_opened': False,
        'QPF_GCV_and_all_earlier_freezes_unchanged': True,
        'mathematical_programs': 0, 'received_helpers_run_imported_sourced': 0,
        'remote_writes': 0, 'peer_writes': 0,
        'bound_count': len(bindings), 'resident_bound_count': len(residents), 'external_bound_count': len(externals),
        'resident_files_including_freeze': [str(p.relative_to(ROOT)) for p in residents] + [FREEZE],
        'bound_objects': bindings})
    print(json.dumps({'freeze': ident(path), 'bound_count': len(bindings),
                      'resident_files_including_freeze': len(residents) + 1,
                      'main': ident(ROOT / MAIN), 'tags': tags, 'source_differences': 0}, ensure_ascii=False))

def audit():
    data = verify_sources()
    locators = json.loads((ROOT / 'old-source-locators.json').read_text())
    originals = {str(ROOT / item['path']): item for item in data['fresh_copies'] + data['retained_old_copies']}
    if set(item['absolute_path'] for item in locators['sources']) != set(originals):
        raise RuntimeError('Locator source fileset mismatch')
    for item in locators['sources']:
        expected = originals[item['absolute_path']]
        if any(item[field] != expected[field] for field in ('bytes', 'LF', 'sha256', 'git_blob')):
            raise RuntimeError('Locator identity mismatch')
    text = (ROOT / MAIN).read_text()
    tags = re.findall(r'\\tag\{(PGR\d+)\}', text)
    links = re.findall(r'\]\((sources/[^)]+)\)', text)
    if any(not (ROOT / path).is_file() for path in links):
        raise RuntimeError('Missing cited source')
    print(json.dumps({'audited_utc': stamp(), 'fresh_GET_bodies_and_blobs': len(data['fresh_copies']),
                      'old_copy_member_matches': len(data['retained_old_copies']), 'old_authority_identities': len(AUTHORITIES),
                      'source17_direct_publication_triples': len(PUBLICATION7), 'locator_members': len(originals),
                      'source_differences': 0, 'main': ident(ROOT / MAIN), 'tags': tags,
                      'request': ident(ROOT / 'complete-independent-review-request.md'),
                      'ledger': ident(ROOT / 'source-reading-and-contributions.md'),
                      'execution': ident(ROOT / 'execution-and-contact.md'),
                      'locator': ident(ROOT / 'old-source-locators.json')}, ensure_ascii=False))

def verify():
    data = json.loads((ROOT / FREEZE).read_text())
    errors = []
    for item in data['bound_objects']:
        path = Path(item['path'])
        if not path.is_absolute():
            path = ROOT / path
        actual = ident(path)
        if any(actual[k] != item[k] for k in actual):
            errors.append(str(path))
    actual_set = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()}
    if actual_set != set(data['resident_files_including_freeze']):
        errors.append('resident fileset')
    verify_sources()
    if errors:
        raise RuntimeError('Frozen differences: ' + repr(errors))
    print(json.dumps({'verified_utc': stamp(), 'bound_count': len(data['bound_objects']),
                      'resident_files': len(actual_set), 'differences': 0,
                      'freeze': ident(ROOT / FREEZE), 'mathematical_programs': 0}, ensure_ascii=False))

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'collect':
        collect()
    elif mode == 'freeze':
        freeze()
    elif mode == 'verify':
        verify()
    elif mode == 'audit':
        audit()
    else:
        raise RuntimeError('Unknown metadata-only mode')
