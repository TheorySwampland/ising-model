from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-fk-feedback-comparison')
MAIN = 'actual-q-prefix-feedback-and-whole-pool-localization.md'
FIELDS = ['bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob']

def ident(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def check(p, expected):
    a = ident(p)
    diff = [k for k in FIELDS if k in expected and a[k] != expected[k]]
    if diff:
        raise ValueError((str(p), diff))
    return {'path': str(p), **a, 'differences': diff}

def new_json(p, data):
    with p.open('x', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')

def old_members(f):
    d = json.loads(f.read_text())
    return next(d[k] for k in ['bound_objects', 'bound_files', 'files', 'bound'] if k in d)

def source_checks():
    d = json.loads((ROOT / 'source-identities.json').read_text())
    remote = []
    for row in d['remote_copies']:
        p = ROOT / row['copied_path']
        result = json.loads((ROOT / row['get_evidence']).read_text())['structuredContent']
        out = check(p, row)
        if p.read_bytes() != result['content'].encode('utf-8') or ident(p)['git_blob'] != result['sha']:
            raise ValueError(('remote body or returned blob', str(p)))
        out.update({'get_evidence': row['get_evidence'], 'exact_retained_body': True, 'returned_blob_matches': True})
        remote.append(out)
    old = []
    for row in d['old_copies']:
        source = Path(row['original_path'])
        freeze = Path(row['authority_freeze'])
        rows = [x for x in old_members(freeze) if (Path(x['path']) if Path(x['path']).is_absolute() else freeze.parent / x['path']).resolve() == source.resolve()]
        if len(rows) != 1:
            raise ValueError(('member count', str(source), len(rows)))
        check(source, rows[0])
        out = check(source, row)
        copied = ROOT / row['copied_path']
        check(copied, row)
        if source.read_bytes() != copied.read_bytes():
            raise ValueError(('old copied bytes', str(source)))
        out.update({'authority_freeze': str(freeze), 'copied_path': row['copied_path'], 'exact_copy': True})
        old.append(out)
    expected = {
        'next-whole-pool-colored-variance/wpv-freeze.json': '73d71693d0357960fa03fa0b7e22fd2bf360300ecd9330459413fb2a8d8752d0',
        'next-even-variance-actual-selector/gcv-freeze.json': 'f9158946ffa6c761921ca0bdaef31a95b37d03459cc162a423adf075c332ba47',
        'next-augmentation-pool-observation/fcc-freeze.json': '53636ec53ffc3f69f36a94a0dcc3fb69e4179a064afbf7c893de079918155723',
        'oct11-main-frontier-audit/fcc-review/review-freeze.json': '6d7914c52cb99a86d88768ea86bb82194520a5d32a8961341032def6f766c9b3',
        'oct11-main-frontier-audit/wpv-review/review-freeze.json': '8208b91d158c6b4dfcda71a30256821c061101a550699de257f1f3962c44cc3d'
    }
    authority = []
    for row in d['old_authority_freeze_identities']:
        p = Path(row['path'])
        keys = [k for k in expected if str(p).endswith(k)]
        if len(keys) != 1:
            raise ValueError(('authority lookup', str(p)))
        out = check(p, {'sha256': expected[keys[0]]})
        check(p, row)
        out['expected_sha_origin'] = 'Earlier author/parent-delivered frozen identity; FCC author identity also bound by the separately SHA-verified FCC review freeze.'
        authority.append(out)
    checkpoint = check(ROOT / 'pre-b17-formation.md', {'sha256': 'df073089e7fa575df6af58dc1280a0c2ed49c31149a3b575a4908d0a919356a4'})
    pf = json.loads((ROOT / 'pre-b17-formation-freeze.json').read_text())
    check(ROOT / 'pre-b17-formation.md', pf['bound'][0])
    return {'kind': 'Final direct source verification; metadata only',
            'actor': '/root/selected_spin_route', 'verified_utc': datetime.now(timezone.utc).isoformat(),
            'remote_body_checks': remote, 'old_member_and_copy_checks': old, 'old_authority_identity_checks': authority,
            'pre_B17_checkpoint': checkpoint, 'remote_count': len(remote), 'old_member_count': len(old),
            'authority_count': len(authority), 'old_full_packages_reverified': 0, 'differences': 0,
            'mathematical_programs': 0, 'received_helpers_execution_import_source': 0}

def freeze():
    verification = json.loads((ROOT / 'source-final-verification.json').read_text())
    sources = json.loads((ROOT / 'source-identities.json').read_text())
    resident = sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name != 'qpf-freeze.json')
    external = {Path(r['original_path']) for r in sources['old_copies']}
    external.update(Path(r['path']) for r in sources['old_authority_freeze_identities'])
    external.update(Path(r['locator_manifest']) for r in sources['old_copies'] if r.get('locator_manifest'))
    bound = [{'path': str(p.relative_to(ROOT)), 'residency': 'resident', **ident(p)} for p in resident]
    bound += [{'path': str(p), 'residency': 'external', **ident(p)} for p in sorted(external)]
    body = (ROOT / MAIN).read_text()
    tags = re.findall(r'\\tag\{(QPF\d+)\}', body)
    if tags != ['QPF' + str(i) for i in range(1, 34)]:
        raise ValueError(('formula tag metadata', tags))
    requests = re.findall(r'^\d+\. \*\*', (ROOT / 'complete-independent-review-request.md').read_text(), re.M)
    if len(requests) != 10:
        raise ValueError(('request group metadata', len(requests)))
    data = {'candidate': 'QPF-v1', 'unit': 'Ising 3.3.3',
            'frozen_utc': datetime.now(timezone.utc).isoformat(),
            'proof_author': '/root/selected_spin_route',
            'root_role': 'Direction, scope questions and unique publisher; no new QPF proof or independent vote',
            'independent_verdict': None, 'independent_votes': 0,
            'main': {'path': MAIN, **ident(ROOT / MAIN)}, 'main_tags': tags,
            'complete_review_request_groups': 10,
            'pre_B17_checkpoint_unchanged': True,
            'peer_RT_adopted_only_after_checkpoint': True,
            'peer_RT_method_credit': 'Ising3.3.8 audit_scale; complete final main/review and report corollary read at fixed d7713d',
            'first_peer_fixed_ref': '3ae914283f6720581d07a0b283e8fe022e4ff2f6',
            'later_RT_fixed_ref': 'd7713db95404c390b69b6c474307a1be682eceeb',
            'new_remote_body_copies': verification['remote_count'], 'exact_old_member_copies': verification['old_member_count'],
            'old_authority_identities_verified': verification['authority_count'],
            'source_differences': verification['differences'],
            'old_full_packages_reverified': 0, 'old_or_other_unit_files_modified': 0,
            'bound_count': len(bound), 'resident_bound_count': len(resident), 'external_bound_count': len(external),
            'resident_files_including_freeze': [str(p.relative_to(ROOT)) for p in resident] + ['qpf-freeze.json'],
            'bound_objects': bound,
            'mathematical_programs': 0, 'received_helpers_execution_import_source': 0,
            'remote_writes': 0, 'OV_MCE_MGC_RG_bodies_unopened': True,
            'original_problem': 'OPEN; no positive actual J floor or full conformal conclusion'}
    new_json(ROOT / 'qpf-freeze.json', data)
    print(json.dumps({'freeze': ident(ROOT / 'qpf-freeze.json'), 'main': data['main'],
                      'bound_count': len(bound), 'resident_files': len(resident) + 1,
                      'external_bound_count': len(external)}))

def verify():
    p = ROOT / 'qpf-freeze.json'
    d = json.loads(p.read_text())
    for row in d['bound_objects']:
        q = Path(row['path']) if row['residency'] == 'external' else ROOT / row['path']
        check(q, row)
    actual = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file())
    if actual != sorted(d['resident_files_including_freeze']):
        raise ValueError('resident file-set differs')
    checked = source_checks()
    print(json.dumps({'verified_utc': datetime.now(timezone.utc).isoformat(),
                      'freeze': ident(p), 'bound_count': len(d['bound_objects']),
                      'resident_files': len(actual), 'remote_copies': checked['remote_count'],
                      'old_members': checked['old_member_count'], 'old_authorities': checked['authority_count'],
                      'differences': 0, 'writes_in_verify': 0}))

mode = sys.argv[1]
if mode == 'sources':
    d = source_checks()
    new_json(ROOT / 'source-final-verification.json', d)
    print(json.dumps({'remote_copies': d['remote_count'], 'old_members': d['old_member_count'],
                      'old_authorities': d['authority_count'], 'differences': 0}))
elif mode == 'freeze':
    freeze()
elif mode == 'verify':
    verify()
else:
    raise ValueError('unknown metadata mode')
