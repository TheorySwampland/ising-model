"""Root-authored FFB exact-byte source copy and freeze; no mathematics."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-root-continuation/fresh-full-baseline'


def ident(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def new_bytes(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as handle:
        handle.write(data)


def new_json(path, value):
    new_bytes(path, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())


SOURCES = [
 ('oct11-selected-spin-route/sources/work/terminal-full-pool-contact-and-prediction.md',
  'sources/npf/terminal-full-pool-contact-and-prediction.md',
  '6bd74cfdea820388ae47e4822346a0d948c1b13e556978dd0e6e6955fa3ff23f', 136,
  'Complete old main; fixed10ca NPF5 separate loss budget, no padding factor.'),
 ('oct11-selected-spin-route/sources/work/review-terminal-full-pool-contact-and-prediction.md',
  'sources/npf/review-terminal-full-pool-contact-and-prediction.md',
  '756f7c5944f4c235a54f58d426ab51eaea380d30fcbf323edae4eafc2b6d23f1', 67,
  'Complete old review; not an additional ancestor vote.'),
 ('oct11-selected-spin-route/selected-physical-spins-and-gaussian-observations.md',
  'sources/ssg/selected-physical-spins-and-gaussian-observations.md',
  '0185ae2de1b1912e6e31cd94478f29e953dbf7882b41208f8f99ba2182b8474a', 421,
  'Complete current SSG main; original full-source and full-channel inputs.'),
 ('oct11-source-response-route/ssg-review/complete-independent-review.md',
  'sources/ssg/complete-independent-review.md',
  '3b92cd170dcd642d126bf001fb3acae5c2e4d08d86e67019bb0a1c12975c1088', 261,
  'Complete current SSG nonauthor review; earlier actual root full reading.'),
 ('oct11-selected-spin-route/contribution-and-execution-ledger.md',
  'sources/ssg/contribution-and-execution-ledger.md',
  '860840f6d4bfbdf1d9c6d4a661465392cd31640702d352a4bc070f8c00791bba', 36,
  'Complete SSG author roles, earlier actual root full reading.'),
 ('oct11-selected-spin-route/post-preparation-source-disclosure.md',
  'sources/ssg/post-preparation-source-disclosure.md',
  '7c520298dc11964d05d5818497a11ef71afbd6eb18493cab5744bd611cd1ab5a', 50,
  'Complete SSG later-source disclosure, earlier actual root full reading.'),
]


def main():
    if (OUT / 'candidate-freeze.json').exists():
        raise RuntimeError('Already frozen; never overwrite')
    target = OUT / 'full-gaussian-baseline-of-the-fresh-terminal-reference.md'
    if ident(target)['sha256'] != 'd1fde780a561743f2c339763a9b0be85d046fd9ebed34d0777693cdf74bbfea1':
        raise RuntimeError('Main differs from complete author reading')
    checked = []
    for relative, destination, expected, read_lf, role in SOURCES:
        source = BASE / relative
        if source.is_symlink() or not source.resolve().is_relative_to(BASE.resolve()):
            raise RuntimeError('Unsafe source path')
        actual = ident(source)
        if actual['sha256'] != expected or actual['LF'] != read_lf:
            raise RuntimeError('Exact named source differs: ' + relative)
        checked.append((source, destination, actual, role))
    rows = []
    for source, destination, actual, role in checked:
        copied = OUT / destination
        new_bytes(copied, source.read_bytes())
        if ident(copied) != actual:
            raise RuntimeError('Copied source differs')
        rows.append({'path': destination, 'source': str(source), 'actual_root_reading': 'Full body',
                     'role': role, **actual})
    new_json(OUT / 'source-manifest.json', {
        'unit': 'Ising 3.3.3', 'candidate': 'FFB-v1',
        'old_NPF_fixed_ref': '10ca00b79a25321da9d5e850f9a72963e11e7dde',
        'current_SSG_publication': '79dfcf8843d8d1345d60f5653e709226ab219dbc',
        'copied_sources': rows, 'source_copy_mismatches': 0,
        'third_party_primary_copies': 0, 'recursive_ancestor_review_claimed': False,
        'mathematical_programs': 0, 'received_helpers_executed': 0})
    new_json(OUT / 'author-self-check.json', {
        'main': {'path': target.name, **ident(target)},
        'main_full_author_read_LF': 163, 'truncation': False,
        'analytic_check': 'FFB1–13 and all unnumbered arguments; original normalization, hidden beta, conditional fresh moments, dose and zero cases.',
        'current_author': 'root', 'developing_joint_TPG_coauthors': ['root', 'selected_spin_route'],
        'current_independent_verdict': None, 'mathematical_programs': 0,
        'original_problem': 'OPEN'})
    bound = []
    for path in sorted(OUT.rglob('*')):
        if path.is_file():
            if path.is_symlink():
                raise RuntimeError('Symlink in packet')
            bound.append({'path': path.relative_to(OUT).as_posix(), **ident(path)})
    freeze = {'unit': 'Ising 3.3.3', 'candidate': 'FFB-v1',
              'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
              'author': 'root', 'current_independent_verdict': None,
              'original_problem': 'OPEN', 'files': bound}
    new_json(OUT / 'candidate-freeze.json', freeze)
    print(json.dumps({'freeze': ident(OUT / 'candidate-freeze.json'),
                      'bound_files': len(bound), 'main': ident(target), 'mismatches': 0}))


if __name__ == '__main__':
    main()
