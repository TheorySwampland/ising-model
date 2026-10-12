"""Root-authored ACM byte copy and freeze; no mathematical computation."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-root-continuation/antic'


def ident(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as handle:
        handle.write(data)


def json_new(path, value):
    write_new(path, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())


groups = [
    ('oct11-source-response-route', 'candidate/candidate-freeze.json',
     'ba0d522c7389bee910c657de8f697c1a00e92eb82f25f4cf03bf91f620858238', 'sources/msb-author',
     ['candidate/minimum-lift-source-budget-and-response-denominator.md', 'candidate/contribution-and-execution.md'],
     'Complete current mathematical source and its author roles; root full main reading 528 LF.'),
    ('oct11-main-frontier-audit/msb-review', 'review-freeze.json',
     '124ea4dbd710abcceea004c8b64d5659272c05f2d9b574da35b36fb16f652a3f', 'sources/msb-review', ['complete-independent-review.md'],
     'Complete current MSB nonauthor review, root actual full reading 276 LF; no new ancestor vote.'),
    ('oct11-selected-spin-route', 'candidate-freeze.json',
     '4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa', 'sources/ssg-author',
     ['selected-physical-spins-and-gaussian-observations.md', 'contribution-and-execution-ledger.md', 'post-preparation-source-disclosure.md'],
     'Exact current SSG source and roles; root full main reading 421 LF.'),
    ('oct11-source-response-route/ssg-review', 'review-freeze.json',
     'e9e36b1006aa6a6c017a3aeda3151522b8505587386b7cb0169e34ad831cd76d', 'sources/ssg-review',
     ['complete-independent-review.md'], 'Complete current SSG review; root actual full reading 261 LF.'),
    ('oct11-selected-spin-route/next-selected-moment', 'cms-freeze.json',
     'c3bca6df4a40f6b659123d8dea4921503a2633c237ecd11ac41de848f3500711', 'sources/cms-context',
     ['component-square-and-ordinary-bubble.md', 'old-sources/original-input-retention-on-sq-corridors.md', 'old-sources/review-original-input-retention-on-sq-corridors.md'],
     'CMS main is unused context; fixed 10ca IRM main/review are actual premises read fully by root, 198+95 LF.'),
    ('oct11-selected-spin-route/next-selected-moment/next-quantitative-small-ball', 'qac-freeze.json',
     'a4061d41947759f12c3702c35935831610282cad8db339228aa0b7823a84ec8b', 'companion-qac', None,
     'All five author-frozen QAC files plus its native freeze; root full main/request/roles reading, coauthor source without review vote.'),
]


def main():
    if (OUT / 'candidate-freeze.json').exists():
        raise RuntimeError('ACM packet is already frozen; do not overwrite')
    main_path = OUT / 'selected-moment-anti-concentration-and-gaussian-response.md'
    if ident(main_path)['sha256'] != '0d79591776326344b5ce20e6b9b15d29995c79d84b65c28f0bf1e833895cf974':
        raise RuntimeError('Final author main identity drift')
    manifest = []
    native_checks = []
    for relative, freeze_name, freeze_sha, destination, chosen, role in groups:
        directory = BASE / relative
        frozen_path = directory / freeze_name
        fid = ident(frozen_path)
        if fid['sha256'] != freeze_sha:
            raise RuntimeError('Native freeze identity differs: ' + str(frozen_path))
        native = json.loads(frozen_path.read_text())
        rows = native.get('files', native.get('bound_files'))
        if not isinstance(rows, list):
            raise RuntimeError('Unsupported native manifest')
        by_path = {}
        for row in rows:
            name = row.get('path', row.get('relative_path'))
            path = directory / name
            if path.is_symlink() or not path.resolve().is_relative_to(directory.resolve()):
                raise RuntimeError('Unsafe source path')
            actual = ident(path)
            if not any(k in row for k in ('sha256', 'git_blob')):
                raise RuntimeError('Source row has no digest')
            if any(row[k] != actual[k] for k in actual if k in row):
                raise RuntimeError('Native bound bytes differ: ' + name)
            by_path[name] = actual
        native_checks.append({'directory': relative, 'freeze': freeze_name, **fid,
                              'verified_bound_files': len(rows), 'mismatches': 0})
        names = list(by_path) if chosen is None else chosen
        for name in names:
            if name not in by_path:
                raise RuntimeError('Requested source not frozen: ' + name)
            source, target = directory / name, OUT / destination / name
            write_new(target, source.read_bytes())
            actual = ident(target)
            if actual != by_path[name]:
                raise RuntimeError('Copy differs')
            manifest.append({'path': target.relative_to(OUT).as_posix(), 'source': str(source),
                             'native_freeze_sha256': fid['sha256'], 'role': role, **actual})
        if chosen is None:
            target = OUT / destination / freeze_name
            write_new(target, frozen_path.read_bytes())
            manifest.append({'path': target.relative_to(OUT).as_posix(), 'source': str(frozen_path),
                             'role': 'Whole quantitative companion native freeze, not a verdict.', **ident(target)})
    json_new(OUT / 'source-manifest.json', {'fixed_old_ref': '10ca00b79a25321da9d5e850f9a72963e11e7dde',
        'primary_pdf_or_images_copied': False, 'mathematical_program': False,
        'native_checks': native_checks, 'copied_files': manifest,
        'reading_scope': 'The contribution record distinguishes complete semantic reading from identity-only copied metadata/helper files.'})
    json_new(OUT / 'author-self-check.json', {'current_main': {'path': main_path.name, **ident(main_path)},
        'full_author_read': 'Root displayed the complete 244 LF, then checked the single R>=1 sentence inserted before freeze; QAC main/request/provenance and fixed IRM main/review also read fully.',
        'coauthors': ['root', 'selected_spin_route'], 'nonauthor_votes': 0,
        'mathematical_check': 'Analytic arguments only, no mathematical program or numerical evidence.',
        'metadata_only': True, 'source_copy_mismatches': 0, 'original_problem': 'OPEN'})
    file_rows = []
    for path in sorted(OUT.rglob('*')):
        if path.is_file():
            if path.is_symlink():
                raise RuntimeError('Symlink in packet')
            file_rows.append({'path': path.relative_to(OUT).as_posix(), **ident(path)})
    frozen = {'unit': 'Ising 3.3.3', 'candidate': 'ACM-v1',
        'frozen_at': datetime.now(timezone.utc).isoformat(),
        'authors': ['root', 'selected_spin_route'], 'current_independent_verdict': None,
        'original_problem': 'OPEN', 'mathematical_execution': False,
        'native_immutable_group_checks': native_checks, 'files': file_rows}
    json_new(OUT / 'candidate-freeze.json', frozen)
    print(json.dumps({'freeze': ident(OUT / 'candidate-freeze.json'), 'bound_files': len(file_rows),
                      'main': ident(main_path), 'native_checked': native_checks, 'mismatches': 0}))


if __name__ == '__main__':
    main()
