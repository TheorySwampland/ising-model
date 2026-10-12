from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
OWN = ROOT / 'oct12-all-real-matrix-wmj-source-preparation'
AUTHOR = ROOT / 'oct12-query-restoration-positive-floor'
REVIEW = ROOT / 'oct12-whole-matrix-complete-review'
PRIOR = ROOT / 'oct12-all-real-matrix-review-preparation'
FIELDS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')


def identity(path):
    data = path.read_bytes()
    return {
        'bytes': len(data),
        'lf': data.count(b'\n'),
        'cr': data.count(b'\r'),
        'final_lf': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def finite_member(base, relative):
    candidate = (base / relative).resolve()
    if not candidate.is_relative_to(base.resolve()):
        raise ValueError('member escapes its delivered packet')
    if not candidate.is_file():
        raise ValueError('member is not a regular file')
    return candidate


def receive():
    rows = []
    defects = []

    def check(path, expected, declaration):
        actual = identity(path)
        differences = {key: {'declared': value, 'actual': actual[key]}
                       for key, value in expected.items() if actual[key] != value}
        row = {'path': str(path), 'identity': actual,
               'checked_against': declaration, 'differences': differences}
        rows.append(row)
        if differences:
            defects.append(row)

    packets = [
        (AUTHOR, 'wmj-freeze.json', 19126, 545,
         'ae344e44656f3d416536705d634d2e7d255c76affe6325c4d6f22ff269c50a82', 15),
        (REVIEW, 'review-freeze.json', 33369, 923,
         '11bfe716f2be03ba87b018c32d06b0bd5f56daad31412acd4eec2d3d107cc239', 41),
    ]
    for base, filename, size, lines, digest, count in packets:
        freeze = base / filename
        check(freeze, {'bytes': size, 'lf': lines, 'sha256': digest},
              'formal root delivery; author size/LF also complete review snapshot declaration')
        manifest = json.loads(freeze.read_text())
        members = manifest['members']
        if len(members) != count:
            raise ValueError('unexpected member count')
        seen = set()
        for member in members:
            relative = member['path']
            if base == AUTHOR:
                relative = str(Path(relative).relative_to(AUTHOR.name))
            path = finite_member(base, relative)
            if path in seen:
                raise ValueError('duplicate member')
            seen.add(path)
            check(path, {key: member[key] for key in FIELDS}, str(freeze))

    prior_freeze = PRIOR / 'preparation-freeze.json'
    check(prior_freeze, {
        'bytes': 9519, 'lf': 278, 'cr': 0, 'final_lf': True,
        'sha256': 'b89635ddd9917cde69ea01514a76871a58c0bf141333a029ccced3410755cc52',
        'git_blob': '4135897b10db09e21de0a6e212edd5aa69ee47b6',
    }, 'same-actor preceding frozen source preparation handoff')
    prior = json.loads(prior_freeze.read_text())
    wanted = [PRIOR / 'old-source-contracts.md', PRIOR / 'source-reading-and-role-ledger.json',
              ROOT / 'oct12-peer336-wd-root-source-intake/source-main.md',
              ROOT / 'oct12-peer336-wd-root-source-intake/source-review.md']
    bound = {item['path']: item['identity'] for item in prior['bound_objects']}
    keys = {'bytes': 'bytes', 'lf': 'LF', 'cr': 'CR', 'final_lf': 'final_LF',
            'sha256': 'sha256', 'git_blob': 'git_blob'}
    for path in wanted:
        expected = {key: bound[str(path)][previous] for key, previous in keys.items()}
        check(path, expected, str(prior_freeze))

    report = {
        'packet': 'WMJ second pure source preparation: direct frozen source reception',
        'actor': '/root/blc_adoption_recovery',
        'checked_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Finite identities only; member hashing is not semantic body reading; no ancestor review replay.',
        'author_acceptance': 'NOT DELIVERED; no live acceptance path accessed',
        'new_application': 'NOT ACCESSED',
        'rows': rows,
        'check_count': len(rows),
        'difference_count': len(defects),
    }
    output = OWN / 'direct-frozen-source-reception.json'
    if output.exists():
        raise FileExistsError('do not overwrite a reception result')
    encoded = json.dumps({key: value for key, value in report.items() if key != 'rows'},
                         ensure_ascii=False, indent=2)
    encoded = encoded[:-2] + ',\n  "rows": [\n'
    encoded += ',\n'.join('    ' + json.dumps(row, ensure_ascii=False) for row in rows)
    encoded += '\n  ]\n}\n'
    output.write_text(encoded)
    print(json.dumps({'report': str(output), 'check_count': len(rows),
                      'difference_count': len(defects), 'identity': identity(output)}))
    if defects:
        raise SystemExit(1)


if __name__ == '__main__':
    receive()
