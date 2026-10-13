"""Selfwritten finite source-byte intake and freeze; no mathematical execution."""
from pathlib import Path
import datetime
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct12-adaptive-comparison-old-source-preparation'
FORBIDDEN = ('AGENTS2', 'oct12-post-apq-adaptive-response-route',
             'oct12-original-first-power-mixed-cost-route')


def checked(path):
    p = Path(path)
    if not p.is_absolute():
        p = BASE / p
    if any(part in str(p) for part in FORBIDDEN) or p.is_symlink():
        raise ValueError('Forbidden source path')
    return p


def identity_bytes(data):
    return {'bytes': len(data), 'lf': data.count(b'\n'),
            'cr': data.count(b'\r'), 'final_lf': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode()
                                     + b'\0' + data).hexdigest()}


def identity(path):
    p = checked(path)
    return {'path': str(p), **identity_bytes(p.read_bytes())}


def save(name, payload):
    p = OUT / name
    if p.exists():
        raise FileExistsError(str(p))
    p.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    return identity(p)


def receive(copy):
    spec = json.loads((OUT / 'source-spec.json').read_text())
    records = []
    for s in spec['sources']:
        p = checked(s['path'])
        actual = identity(p)
        differences = {k: {'expected': v, 'actual': actual[k]}
                       for k, v in s['expected'].items() if actual[k] != v}
        record = {'id': s['id'], 'role': s['role'], 'actual': actual,
                  'expected': s['expected'], 'differences': differences}
        if s.get('retained'):
            dest = OUT / s['retained']
            if not dest.is_relative_to(OUT) or dest.is_symlink():
                raise ValueError('Destination outside new directory')
            if copy and not differences and not dest.exists():
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(p.read_bytes())
            if not dest.exists() or dest.read_bytes() != p.read_bytes():
                record['copy_difference'] = True
            else:
                record['retained_actual'] = identity(dest)
        records.append(record)
    failures = [r for r in records if r['differences'] or r.get('copy_difference')]
    if failures:
        print(json.dumps({'failures': failures}, ensure_ascii=False, indent=2))
        raise SystemExit(1)
    by_id = {r['id']: r for r in records}
    pairs = []
    for m, r in spec['main_review_pairs']:
        proof = by_id[m]['actual']
        review = checked(by_id[r]['actual']['path']).read_text()
        ok = proof['sha256'] in review and proof['git_blob'] in review
        pairs.append({'main': m, 'review': r, 'literal_sha_and_blob_present': ok})
        if not ok:
            raise ValueError('Main/review identity literal missing')
    ns = checked(by_id['NS14-main']['actual']['path']).read_bytes()[:27278]
    ns_v1 = identity_bytes(ns)
    if (ns_v1['lf'] != 258 or ns_v1['sha256'] !=
            '7fd27d1bd1dac3b4625a741e66e1cff93cad331de5bfbd07eee6d8a4cc4448c0'
            or ns_v1['git_blob'] != '346dc16ba49c2c8a154d7bed9c3c35ac383d192b'):
        raise ValueError('NS14 declared unchanged prefix differs')
    return {'actor': '/root/p70_source_recovery',
            'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'scope': 'Finite actual file/JSON/hash identity; not proof or reading certification.',
            'records': records, 'objects': len(records), 'differences': [],
            'main_review_identity_presence': pairs, 'NS14_v1_prefix': ns_v1}


phase = sys.argv[1]
if phase == 'receive':
    result = receive(True)
    print(json.dumps({'phase': phase, 'objects': result['objects'], 'differences': 0,
                      'saved': save('source-identities.json', result)}, indent=2))
elif phase == 'freeze':
    old = json.loads((OUT / 'source-identities.json').read_text())
    current = receive(False)
    if old['records'] != current['records']:
        raise ValueError('Source identities changed since reception')
    members = [identity(p) for p in sorted(OUT.rglob('*')) if p.is_file()]
    if any(Path(x['path']).name == 'preparation-freeze.json' for x in members):
        raise FileExistsError('Freeze already present')
    payload = {'actor': '/root/p70_source_recovery', 'stage': 'Old-source preparation only',
               'frozen_utc': current['created_utc'], 'new_math': 0, 'new_review_votes': 0,
               'members': members, 'member_count': len(members),
               'resident_files_with_freeze': len(members) + 1,
               'source_recheck': current, 'source_difference_count': 0,
               'execution': 'Selfwritten fully read metadata only; received helpers inert.',
               'self_identity': 'Printed after saving; no self-hash cycle.'}
    print(json.dumps({'phase': phase, 'objects': current['objects'], 'differences': 0,
                      'member_count': len(members),
                      'saved': save('preparation-freeze.json', payload)}, indent=2))
else:
    raise ValueError('Unknown metadata phase')
