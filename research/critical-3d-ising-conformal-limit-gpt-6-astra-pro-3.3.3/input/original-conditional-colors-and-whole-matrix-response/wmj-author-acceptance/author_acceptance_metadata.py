"""Own text identity checker for author reception; never evaluates mathematics."""

from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct12-whole-matrix-author-acceptance'
REVIEW = BASE / 'oct12-whole-matrix-complete-review'
AUTHOR = BASE / 'oct12-query-restoration-positive-floor'
KEYS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')


def now():
    return datetime.now(timezone.utc).isoformat()


def local(name):
    result = (BASE / name).resolve()
    result.relative_to(BASE)
    if not result.is_file():
        raise ValueError('Expected an existing file: ' + name)
    return result


def identity(path):
    data = path.read_bytes()
    data.decode('utf-8', errors='strict')
    return dict(bytes=len(data), lf=data.count(b'\n'), cr=data.count(b'\r'),
                final_lf=data.endswith(b'\n'),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode('ascii')
                                      + b'\0' + data).hexdigest())


def document(path):
    return json.loads(path.read_text(encoding='utf-8'))


def file_set(folder):
    return sorted(str(p.relative_to(BASE)) for p in folder.rglob('*') if p.is_file())


def save(name, obj):
    with (OUT / name).open('x', encoding='utf-8') as stream:
        json.dump(obj, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


def receive():
    measured = {}
    groups = {}

    def check(group, name, expected):
        path = local(name)
        actual = identity(path)
        wanted = {key: expected[key] for key in KEYS}
        if actual != wanted:
            raise ValueError(json.dumps(dict(group=group, path=name,
                                            expected=wanted, actual=actual)))
        if name in measured and measured[name] != actual:
            raise ValueError('Object changed during reception: ' + name)
        measured[name] = actual
        groups[group] = groups.get(group, 0) + 1

    pins = [
        ('oct12-whole-matrix-complete-review/complete-independent-review.md',
         23655, 212, '4ec77503186ad66fe4dbec229be6fd3d4927b971cd15eb0be932fb071d18b5a3',
         'bb5e9be2a819cb56f63634bb0826f2471b16e3c8'),
        ('oct12-whole-matrix-complete-review/review-freeze.json',
         33369, 923, '11bfe716f2be03ba87b018c32d06b0bd5f56daad31412acd4eec2d3d107cc239',
         '76d85d1bbad711da5ef2d60a32d5408ec0f386c5'),
        ('oct12-query-restoration-positive-floor/actual-entry-positivity-and-whole-matrix-original-coefficient.md',
         24031, 251, '433d1f90fd610ec9032fae3a1bfcb0d5e175044159e2bdab82f6455db57ce671',
         '9b8b5a20579c91c1f3a5c185a54f480007437bef'),
        ('oct12-query-restoration-positive-floor/wmj-freeze.json',
         19126, 545, 'ae344e44656f3d416536705d634d2e7d255c76affe6325c4d6f22ff269c50a82',
         '7e14ad3203472d7fe5f3f265095ec26b96dca2b3'),
    ]
    for name, size, lines, sha, blob in pins:
        check('four delivered anchors', name,
              dict(bytes=size, lf=lines, cr=0, final_lf=True, sha256=sha, git_blob=blob))

    review = document(REVIEW / 'review-freeze.json')
    author = document(AUTHOR / 'wmj-freeze.json')
    intake = document(REVIEW / 'intake-identities.json')
    support = document(REVIEW / 'support-bindings.json')
    if len(review['members']) != 41 or len(author['members']) != 15:
        raise ValueError('Unexpected declared member count')
    for row in review['members']:
        check('review members', str((REVIEW / row['path']).relative_to(BASE)), row)
    for row in author['members']:
        check('unchanged author members', row['path'], row)
    for row in intake['snapshot_register']:
        check('review snapshots and originals', row['original'], row)
        check('review snapshots and originals', row['snapshot'], row)
    for row in intake['source_register']:
        check('review source register', row['path'], row)
    for row in support['external_bindings']:
        check('review external bindings', row['path'], row)
    for row in author['source_rechecks']:
        check('original author source declarations', row['expected']['path'], row['expected'])
        check('original author source declarations', row['actual']['path'], row['actual'])

    sets = []
    for folder, rows, freeze_name in ((REVIEW, review['members'], 'review-freeze.json'),
                                      (AUTHOR, author['members'], 'wmj-freeze.json')):
        expected = [str((folder / row['path']).relative_to(BASE)) if folder == REVIEW
                    else row['path'] for row in rows]
        expected.append(str((folder / freeze_name).relative_to(BASE)))
        actual = file_set(folder)
        if sorted(expected) != actual:
            raise ValueError('Changed complete file set: ' + str(folder))
        sets.append(dict(folder=str(folder.relative_to(BASE)), files=actual))
    groups['complete file sets'] = len(sets)
    result = dict(packet='WMJ actual author reception identities',
                  author='/root/positive_response_recovery', formed_utc=now(),
                  scope='Metadata only; no mathematical validation or received-code execution.',
                  groups=groups, check_count=sum(groups.values()), difference_count=0,
                  distinct_binding_count=len(measured), file_sets=sets,
                  bindings=[dict(path=name, **row) for name, row in sorted(measured.items())])
    save('reception-identities.json', result)
    print(json.dumps({key: result[key] for key in
                      ('formed_utc', 'groups', 'check_count', 'difference_count',
                       'distinct_binding_count')}, ensure_ascii=False))


def seal():
    old = document(OUT / 'reception-identities.json')
    for row in old['bindings']:
        if identity(local(row['path'])) != {key: row[key] for key in KEYS}:
            raise ValueError('Binding changed after reception: ' + row['path'])
    for row in old['file_sets']:
        if file_set(BASE / row['folder']) != row['files']:
            raise ValueError('A protected file set changed')
    if (OUT / 'author-acceptance-freeze.json').exists():
        raise ValueError('Already frozen')
    members = []
    for path in sorted(OUT.rglob('*')):
        if path.is_file():
            actual = identity(path)
            if actual['cr'] or not actual['final_lf']:
                raise ValueError('Expected CR-free final-LF text: ' + str(path))
            members.append(dict(path=str(path.relative_to(OUT)), **actual))
    result = dict(packet='WMJ-v1 actual author acceptance',
                  author='/root/positive_response_recovery', unit='Ising 3.3.3',
                  frozen_utc=now(), disposition='Accept unchanged within reviewed scope',
                  new_independent_votes=0, new_mathematical_programs=0,
                  received_helpers_executed=0, remote_mutations=0,
                  original_positive_floor='OPEN', original_problem='OPEN',
                  rechecked_bindings=len(old['bindings']), rechecked_file_sets=len(old['file_sets']),
                  difference_count=0, members=members,
                  member_count=len(members), resident_files_including_freeze=len(members)+1)
    save('author-acceptance-freeze.json', result)
    print(json.dumps(dict(frozen_utc=result['frozen_utc'], member_count=len(members),
                         bindings=len(old['bindings']), file_sets=len(old['file_sets']),
                         differences=0, freeze=identity(OUT / 'author-acceptance-freeze.json'))))


if len(sys.argv) != 2 or sys.argv[1] not in ('receive', 'seal'):
    raise SystemExit('Use receive or seal for text metadata only')
if sys.argv[1] == 'receive':
    receive()
else:
    seal()
