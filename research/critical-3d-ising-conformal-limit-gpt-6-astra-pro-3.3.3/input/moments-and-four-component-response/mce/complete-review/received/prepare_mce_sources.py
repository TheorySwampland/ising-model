"""Root-owned exact old-source copying and identity inventory; no mathematics."""

import hashlib
import json
from pathlib import Path

WORKSPACE = Path('/workspace/scratch/028fc82c1e64')
BASE = WORKSPACE / 'oct11-root-continuation/current-certificate-moment-extension'
UNIT = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
CQA = 'oct12-cqa-publication-v1/' + UNIT + '/work/'
MPC = 'oct11-selected-spin-route/next-terminal-natural-observation/'


def identity(data):
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def save_exact_new(path, data):
    if path.is_symlink() or not path.resolve().is_relative_to(BASE):
        raise ValueError('Unsafe destination')
    if path.exists() and path.read_bytes() != data:
        raise ValueError('Existing differing bytes: ' + str(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_bytes(data)


SOURCES = [
    ('ssg-main.md', 'oct11-selected-spin-route/selected-physical-spins-and-gaussian-observations.md', '0185ae2de1b1912e6e31cd94478f29e953dbf7882b41208f8f99ba2182b8474a', 'Actual physical marginal and old Gaussian moment/source conventions; root complete personal prior reading, not SSG proof authorship.'),
    ('ssg-review.md', 'oct11-source-response-route/ssg-review/complete-independent-review.md', '3b92cd170dcd642d126bf001fb3acae5c2e4d08d86e67019bb0a1c12975c1088', 'Root actual complete prior review reading; original reviewer scope only.'),
    ('ssg-roles.md', 'oct11-selected-spin-route/contribution-and-execution-ledger.md', '860840f6d4bfbdf1d9c6d4a661465392cd31640702d352a4bc070f8c00791bba', 'Controlling historical selected sole-authorship ledger; root coordination.'),
    ('cms-main.md', CQA + 'component-square-and-ordinary-bubble.md', 'a43f54041f3ae6dce1c558428191dee03e308fc5448477897fbebb45506367c3', 'Conditional raw-current lower square; root prior coauthor and complete reader.'),
    ('cms-review.md', CQA + 'review-component-square-and-ordinary-bubble.md', '56f5cf1684a9a3ab1e0cfc35e7759b2d7086f75e674bac5aae387470b77139ee', 'Root actual complete 207-LF review reading; scoped source adoption only.'),
    ('qac-main.md', CQA + 'quantitative-lee-yang-small-ball-and-selected-moment.md', '68476a3be63fcea85c0e18fc28e4d5d09c59c5e5934cffed9f17b6a9f982a2b2', 'Original variance-one nonnegative-coefficient scalar product; root prior coauthor and complete reader.'),
    ('qac-review.md', CQA + 'review-quantitative-lee-yang-small-ball-and-selected-moment.md', 'b2a84cf62bb66f10856a4816f9a96a10c13f1c86a40095ee200ae1242a955c15', 'Root actual complete 225-LF review reading; no new QAC vote.'),
    ('mpc-main.md', MPC + 'mixed-source-pool-prediction-and-current-certificate-decay.md', '9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7', 'Root actual complete 390-LF author-candidate reading before MCE formation; separate review status must be supplied before adoption.'),
    ('mpc-roles.md', MPC + 'mpc-source-reading-and-contributions.md', None, 'Root actual complete 55-LF source/contribution reading; selected sole proof author.'),
    ('mpc-request.md', MPC + 'mpc-complete-independent-review-request.md', None, 'Root actual complete 27-LF whole-object request reading.'),
    ('mpc-author-freeze.json', MPC + 'mpc-freeze.json', 'b5e847045fc7deebac854a9e8352cd2219c644747f5702ba22db4bbf7d4af192', 'Exact old reference manifest; full 52-object original directory separately preserved, not contained by this source subset.'),
]


def main():
    rows = []
    for name, source, expected, scope in SOURCES:
        path = WORKSPACE / source
        if path.is_symlink() or not path.resolve().is_relative_to(WORKSPACE):
            raise ValueError('Unsafe source')
        data = path.read_bytes()
        ident = identity(data)
        if expected and ident['sha256'] != expected:
            raise ValueError('Changed fixed source: ' + source)
        target = BASE / 'sources' / name
        save_exact_new(target, data)
        rows.append({'path': 'sources/' + name, 'original_path': str(path),
                     'actual_reading_and_role': scope, **ident})
    result = {'kind': 'MCE root exact old-source inventory before final MPC review intake',
              'source_count': len(rows), 'sources': rows,
              'source_subset_is_not_complete_MPC_package': True,
              'all_existing_objects_unchanged': True,
              'mathematical_program': False, 'received_helper_executed': False,
              'reviewer_new_candidate_body_or_formulas_delivered': False,
              'original_problem': 'OPEN'}
    data = (json.dumps(result, ensure_ascii=False, indent=2) + '\n').encode()
    save_exact_new(BASE / 'initial-source-inventory.json', data)
    print(json.dumps({'copied': len(rows), 'mismatches': 0,
                      'inventory': identity(data), 'review_adoption_pending': True}))


if __name__ == '__main__':
    main()
