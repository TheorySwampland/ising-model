"""Selfwritten metadata only: bind old sources and freeze this new preparation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
ROOT = BASE / 'oct12-posterior-old-source-preparation'
OLD = BASE / 'oct11-main-frontier-audit/rpf-review-preparation'
EXPECTED = {
    'NFK-main': (24570, 246, 'b7a36b0298973e506109f713916371de92c1c5aa0b42c89562cec3726d371adc'),
    'NFK-review': (19627, 108, 'd04b87d2ca1a93935af4a92370b4c38223e0df22b127a81868801930357d2b3d'),
    'CCS-main': (16496, 289, '24da9c6e407f2de5de428c34322a5eda527beb3ccbc50b7560e47d560530b5fa'),
    'CCS-review': (12860, 195, '7acd6c48218182ec0858988331e23551b28b2b896f832f281ca6cd527683f694'),
    'CFK-main': (26387, 350, '7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5'),
    'CFK-review': (21413, 211, '8db585f5980d558452b09cb87a3e4a6ac4044bb3dcd4ee67d4eae4a963b87f64'),
}
OLD_FREEZE_SHA = 'edaa10f4b23540192a1d6827608b1ae543a0442c735762e48fcb0b8ea6ddf32c'
CHECKS = []


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(data):
    data.decode('utf-8')
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
    }


def same(label, actual, expected):
    ok = actual == expected
    CHECKS.append({'label': label, 'equal': ok})
    if not ok:
        raise ValueError(label + ': actual=' + repr(actual) + ', expected=' + repr(expected))


def get(relative):
    p = ROOT / relative
    if not p.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError('Outside new directory')
    return p


def write_new(relative, value):
    p = get(relative)
    if p.exists():
        raise FileExistsError(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(value)


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def collect():
    remote = json.loads(get('remote-retrieval.json').read_bytes())
    same('fixed ref', remote['ref'], '10ca00b79a25321da9d5e850f9a72963e11e7dde')
    same('successful request count', len(remote['requests']), 27)
    same('each request successful', all(not r['isError'] for r in remote['requests']), True)
    same('fixed commit binding', remote['fixed_commit']['sha'], remote['ref'])
    same('received complete file count', len(remote['file_outputs']), 17)
    bodies = {}
    objects = []
    for row in remote['file_outputs']:
        data = get(row['path']).read_bytes()
        ident = identity(data)
        same(row['id'] + ' actual local blob / returned remote blob', ident['git_blob'], row['returned_blob_sha'])
        bodies[row['id']] = data
        objects.append({'id': row['id'], 'path': row['path'], **ident})
    old_freeze_bytes = (OLD / 'freeze.json').read_bytes()
    old_freeze_id = identity(old_freeze_bytes)
    same('old preparation freeze SHA256', old_freeze_id['sha256'], OLD_FREEZE_SHA)
    old_manifest = json.loads(old_freeze_bytes)
    same('old preparation has zero votes', old_manifest['new_review_votes'], 0)
    old_members = {r['path']: r for r in old_manifest['bound_files']}
    old_bindings = []
    for label, (size, lf, sha) in EXPECTED.items():
        rel = 'sources/' + label + '.md'
        data = (OLD / rel).read_bytes()
        ident = identity(data)
        same(label + ' old copy / fixed remote body', data, bodies[label])
        for key, expected in [('bytes', size), ('LF', lf), ('sha256', sha)]:
            same(label + ' parent expected ' + key, ident[key], expected)
        for key in ['bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob']:
            same(label + ' old freeze member ' + key, ident[key], old_members[rel][key])
        old_bindings.append({'id': label, 'path': str(OLD / rel), **ident})
    write_new('received/old-preparation-freeze.json', old_freeze_bytes)
    ledger = json.loads(bodies['NFK-source-identities'])
    raw_map = {'NFK122_main': 'NFK-author-main', 'NFK122_metadata': 'NFK-author-metadata',
               'NFK123_review': 'NFK-review', 'NFK123_review_metadata': 'NFK-review-freeze'}
    for row in ledger['raw_objects']:
        ident = identity(bodies[raw_map[row['key']]])
        for key in ['bytes', 'LF', 'sha256']:
            same(row['key'] + ' ledger ' + key, ident[key], row[key])
        same(row['key'] + ' ledger blob', ident['git_blob'], row['blob_sha'])
    prefix = ledger['canonical_maps'][0]['prefix_exact'].encode('utf-8')
    same('NFK wrapper exactly first four LF', prefix.count(b'\n'), 4)
    same('NFK canonical exact wrapper plus entire frozen author', bodies['NFK-main'], prefix + bodies['NFK-author-main'])
    nfk_meta = json.loads(bodies['NFK-author-metadata'])
    nfk_review_freeze = json.loads(bodies['NFK-review-freeze'])
    nfk_author = identity(bodies['NFK-author-main'])
    for key in ['bytes', 'LF', 'CR', 'sha256']:
        same('NFK author metadata main ' + key, nfk_author[key], nfk_meta['main_identity'][key])
    same('NFK author metadata main blob', nfk_author['git_blob'], nfk_meta['main_identity']['blob_sha'])
    for index, label in enumerate(['NFK-author-main', 'NFK-author-metadata']):
        ident = identity(bodies[label])
        row = nfk_review_freeze['author_objects'][index]
        for key in ['bytes', 'LF', 'sha256']:
            same(label + ' original review binding ' + key, ident[key], row[key])
        same(label + ' original review blob', ident['git_blob'], row['blob_sha'])
    review_id = identity(bodies['NFK-review'])
    for key in ['bytes', 'LF', 'sha256']:
        same('NFK review original freeze ' + key, review_id[key], nfk_review_freeze['review'][key])
    same('NFK review original freeze blob', review_id['git_blob'], nfk_review_freeze['review']['blob_sha'])
    response = ledger['review_contract']['author_response']
    same('NFK recorded author response review identity', response['review_blob'], review_id['git_blob'])
    same('NFK recorded author response metadata identity', response['metadata_blob'], identity(bodies['NFK-review-freeze'])['git_blob'])
    for label, hashes in {
        'CCS-review': ['a1d15e6c02a2f31510faed7fb99dfea3c56128474d6e61db4ae168070ec686a6', EXPECTED['CCS-main'][2]],
        'CFK-review': ['f07c7588d1ccbe406f55b2fb0fbfa843893a781aa7dd17529d2123e1ba88575e', 'a89b1aab211de69e305dfc4da78c51737ed21282bfbdc97db8680c940d5ab23c', EXPECTED['CFK-main'][2]],
    }.items():
        for sha in hashes:
            same(label + ' actually contains reported hash ' + sha, sha.encode('ascii') in bodies[label], True)
    result = {
        'kind': 'Actual direct source identities; zero mathematical or review vote', 'actor': '/root/p70_source_recovery',
        'checked_utc': now(), 'fixed_ref': remote['ref'], 'objects': objects,
        'old_preparation_freeze': {'original_path': str(OLD / 'freeze.json'), 'copy': 'received/old-preparation-freeze.json', **old_freeze_id},
        'old_source_bindings': old_bindings, 'NFK_exact_publication_prefix': identity(prefix),
        'unclosed': ['No independently authored original NFK acceptance carrier located; ledger records an attributed historical author response.',
                     'CCS earlier mathematical-freeze body and original-author acceptance not located.',
                     'CFK earlier two mathematical-freeze bodies and original-author acceptance not located.'],
        'limits': 'Reported pre-review hashes and attributed acceptance records are not silently upgraded to directly read original carriers.',
        'check_count': len(CHECKS), 'differences': 0, 'checks': CHECKS,
    }
    write_new('source-identities.json', json_bytes(result))
    print(json.dumps({'phase': 'collect', 'checks': len(CHECKS), 'differences': 0, 'identity': identity(get('source-identities.json').read_bytes()), 'utc': result['checked_utc']}))


def seal():
    prior = json.loads(get('source-identities.json').read_bytes())
    for row in prior['objects']:
        same('still frozen source ' + row['id'], identity(get(row['path']).read_bytes()), {k: row[k] for k in ['bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob']})
    for row in prior['old_source_bindings']:
        same('old source still unchanged ' + row['id'], identity(Path(row['path']).read_bytes()), {k: row[k] for k in ['bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob']})
    same('old preparation still unchanged', identity((OLD / 'freeze.json').read_bytes())['sha256'], OLD_FREEZE_SHA)
    same('old preparation copy exact', get('received/old-preparation-freeze.json').read_bytes(), (OLD / 'freeze.json').read_bytes())
    rows = []
    for p in sorted(ROOT.rglob('*')):
        if p.is_symlink():
            raise ValueError('Unexpected symlink')
        if p.is_file():
            if p.name == 'preparation-freeze.json':
                raise FileExistsError(p)
            rows.append({'path': str(p.relative_to(ROOT)), **identity(p.read_bytes())})
    result = {'kind': 'Frozen pure old-source preparation', 'actor': '/root/p70_source_recovery',
              'frozen_utc': now(), 'original_goal': 'OPEN', 'new_mathematics': 0, 'new_source_or_candidate_votes': 0,
              'new_candidate_contact': False, 'old_backend_shutdown': 'UNKNOWN',
              'received_code_execution': False, 'mathematical_programs': 0, 'remote_writes': 0,
              'members_excluding_this_freeze': len(rows), 'actual_file_count_including_this_freeze': len(rows) + 1,
              'final_direct_checks': len(CHECKS), 'differences': 0, 'checks': CHECKS, 'files': rows}
    write_new('preparation-freeze.json', json_bytes(result))
    print(json.dumps({'phase': 'seal', 'checks': len(CHECKS), 'differences': 0,
                      'members': len(rows), 'files_including_freeze': len(rows) + 1,
                      'freeze': identity(get('preparation-freeze.json').read_bytes()), 'frozen_utc': result['frozen_utc']}))


if __name__ == '__main__':
    if sys.argv[1:] == ['collect']:
        collect()
    elif sys.argv[1:] == ['seal']:
        seal()
    else:
        raise SystemExit('Use collect or seal')
