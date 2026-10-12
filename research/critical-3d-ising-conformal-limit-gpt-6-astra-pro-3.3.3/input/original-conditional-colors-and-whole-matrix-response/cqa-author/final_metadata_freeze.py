"""New author metadata-only validation and one-time freeze; no mathematical execution."""
from pathlib import Path
import datetime
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
ROOT = BASE / 'oct12-original-surplus-variance-route'
OLD = BASE / 'oct12-p70-source-recovery'
MAIN = 'conditional-quotient-colors-and-the-original-variance-surplus.md'


def identity(data):
    return {
        'bytes': len(data), 'lf': data.count(b'\n'), 'cr': data.count(b'\r'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
    }


def read_identity(path):
    return identity(path.read_bytes())


def write_new_json(path, value):
    if path.exists():
        raise FileExistsError(str(path))
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    if (ROOT / 'candidate-freeze.json').exists() or (ROOT / 'verification.json').exists():
        raise FileExistsError('one-time output already exists')
    register = json.loads((ROOT / 'source-register.json').read_bytes())
    checks = []
    failures = []

    def check(label, actual, expected):
        ok = actual == expected
        checks.append({'check': label, 'passed': ok})
        if not ok:
            failures.append(label)

    for row in register['source_objects']:
        meta = read_identity(Path(row['local_path']))
        check('current identity ' + row['id'], meta, row['identity'])
        check('returned Git SHA ' + row['id'], meta['git_blob'], row['returned_sha'])
        if row['expected_blob']:
            check('fixed-ref leaf ' + row['id'], meta['git_blob'], row['expected_blob'])

    review_targets = {
        'p64-main.md': 'd05ab58241122a51179d89aa13b6f37ad39eafe3bb9dbc27f628db752246372b',
        'gcv-main.md': '92dbc0c1068422b86f88f540e52ef34f979054deddf0e798526b896ec59272b2',
        'bfv-main.md': 'e394f66cf222b9e40353c3b31c33a00aa93919d8fd3831e4824eec23407e25c6',
        'wpv-main.md': 'b7941fb5b97caba1e8db3112dbe66c681061b2596ce5154ea25d48678e5aa001',
        'lts-main.md': 'bee8ddc3c12f60ffd8694a0086aea150ada6cf186a690dfb2b9459ee103eed27',
        'avc-main-reviewed-body.md': 'cc4ae3857d85f2f73899bb1c0d3f52fcae1d228cc047e4160638e199e77ac213',
    }
    for name, expected in review_targets.items():
        check('actual reviewed target ' + name, read_identity(ROOT / 'sources' / name)['sha256'], expected)
    published_lines = (ROOT / 'sources' / 'avc-main.md').read_bytes().splitlines(keepends=True)
    check('AV exact publication mapping', b''.join(published_lines[:2] + published_lines[4:]),
          (ROOT / 'sources' / 'avc-main-reviewed-body.md').read_bytes())
    check('materialization input', read_identity(ROOT / 'source-capture-input.json'), register['input_identity'])
    check('immutable native checkpoint', read_identity(ROOT / 'cqa-formation-checkpoint.md')['sha256'],
          'd6ed05b487502033df23995c9bccf806d9c09a05068098611f4bafe18ddcd575')

    old_admin = {
        'source-register.json': 'c48cf31f526dd9c856229eb29917be2d6205b13dad8b365d521d30618e62b909',
        'intake-freeze.json': '548d33b72a6046566e36bd9045a0c6ad3f5313d5710aa52d4803ce15a3d25d0e',
    }
    old_admin_records = []
    for name, expected in old_admin.items():
        meta = read_identity(OLD / name)
        check('prior immutable ' + name, meta['sha256'], expected)
        old_admin_records.append({'path': str(OLD / name), 'identity': meta})
    old_register = json.loads((OLD / 'source-register.json').read_bytes())
    wanted = ['fqe-main', 'fqe-review', 'fqe-author-acceptance', 'lqe-main', 'lqe-review',
              'defect-main', 'defect-review', 'defect-review-2']
    previous = []
    for name in wanted:
        matches = [r for r in old_register['source_rows'] if r['id'] == name]
        if len(matches) != 1:
            raise ValueError('ambiguous prior row ' + name)
        row = matches[0]
        meta = read_identity(Path(row['path']))
        expected = row['identity']
        normalized = {'bytes': expected['bytes'], 'lf': expected['LF'], 'cr': expected['CR'],
                      'sha256': expected['sha256'], 'git_blob': expected['git_blob']}
        check('selected prior source ' + name, meta, normalized)
        previous.append({'id': name, 'path': row['path'], 'identity': meta,
                         'fixed_commit': row.get('fixed_commit'),
                         'repository_path': row.get('repository_path'),
                         'original_locator': row.get('original_locator'),
                         'prior_actual_complete_read': row['this_actor_complete_semantic_read'],
                         'current_scope': 'Byte-identity revalidation only; complete semantic reading belongs to the earlier same-actor frozen intake.'})
    check('complete current source LF count',
          sum(r['identity']['lf'] for r in register['source_objects'] if not r['id'].endswith('-nav')),
          3446)
    if failures:
        raise ValueError('; '.join(failures))

    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    verification = {
        'actor': '/root/p70_source_recovery', 'unit': 'Ising 3.3.3', 'verified_at_utc': now,
        'scope': 'Byte identity and literal publication mapping only; no new mathematical or independent review votes.',
        'checks': checks, 'failures': failures, 'selected_previous_sources': previous,
        'previous_administrative_bindings': old_admin_records,
        'reviewed_source_targets_sha256': review_targets,
        'main_identity': read_identity(ROOT / MAIN),
        'complete_current_body_count': 16, 'complete_current_body_lf': 3446,
        'navigation_only_body_count': 4,
    }
    write_new_json(ROOT / 'verification.json', verification)
    members = []
    for path in sorted(ROOT.rglob('*')):
        if path.is_symlink():
            raise ValueError('unexpected symlink ' + str(path))
        if path.is_file():
            members.append({'relative_path': str(path.relative_to(ROOT)), 'identity': read_identity(path)})
    freeze = {
        'actor': '/root/p70_source_recovery', 'unit': 'Ising 3.3.3',
        'stage': 'CQA-v1 author candidate requiring whole independent nonauthor review',
        'frozen_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'main': MAIN, 'main_identity': read_identity(ROOT / MAIN),
        'review_request': 'review-request.md',
        'new_independent_review_votes': 0,
        'mathematical_programs_executed': False, 'received_programs_executed': False,
        'remote_writes': False, 'prior_frozen_directories_unchanged': True,
        'listed_member_count': len(members),
        'counting_convention': 'All resident files except this candidate-freeze.json; with this freeze present the directory has listed_member_count + 1 files.',
        'members': members,
        'selected_prior_bindings': 'verification.json',
        'all_metadata_checks_passed': True,
        'original_conformal_limit_goal': 'OPEN',
    }
    write_new_json(ROOT / 'candidate-freeze.json', freeze)
    print(json.dumps({'checks': len(checks), 'failures': failures,
                      'listed_members': len(members), 'resident_with_freeze': len(members) + 1,
                      'main_identity': freeze['main_identity'],
                      'freeze_identity': read_identity(ROOT / 'candidate-freeze.json'),
                      'frozen_at_utc': freeze['frozen_at_utc']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
