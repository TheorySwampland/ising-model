"""Self-written UTF-8/source identity and freeze metadata only. No mathematics."""
from pathlib import Path
import datetime
import hashlib
import json
import re
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route')
OUT = BASE / 'next-four-component-pool'
FCC = BASE / 'next-augmentation-pool-observation'
MPC_REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/mpc-review')


def identity(path):
    data = path.read_bytes()
    return {
        'path': str(path), 'bytes': len(data), 'LF': data.count(b'\n'),
        'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def write_new(path, data):
    with path.open('x') as handle:
        handle.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def check_fields(path, expected):
    actual = identity(path)
    errors = [key for key in actual if key != 'path' and key in expected and actual[key] != expected[key]]
    if errors:
        raise RuntimeError((str(path), errors))
    return actual


def check_manifest(path, key):
    data = json.loads(path.read_text())
    for item in data[key]:
        member = Path(item['path'])
        if not member.is_absolute():
            member = path.parent / member
        check_fields(member, item)
    return {'manifest': identity(path), 'bound_count': len(data[key]), 'mismatches': 0}


def prepare():
    keep = {
        'root-agents.md', 'own-problem.md', 'gm-main.md', 'gm-review.md',
        'swq-main.md', 'swq-review.md', 'scpp-main.md', 'scpp-review.md',
        'sg-main.md', 'sg-review.md', 'cfk-main.md', 'cfk-review.md',
        'nfk-main.md', 'nfk-review.md', 'npf-main.md', 'npf-review.md',
        'lh-main.md', 'lh-review.md', 'ssg-main.md', 'ssg-roles.md',
        'cms-main.md', 'ssg-review.md', 'cms-review.md', 'mpc-main.md',
        'mpc-roles.md', 'mpc-review-request.md', 'mpc-source-manifest.json',
        'mpc-author-freeze.json',
    }
    old = json.loads((FCC / 'fcc-source-manifest.json').read_text())
    records = []
    for item in old['sources']:
        name = Path(item['copied_path']).name
        if name not in keep:
            continue
        origin = Path(item['original_local_path'])
        check_fields(origin, item['identity'])
        dest = OUT / 'sources' / name
        with dest.open('xb') as handle:
            handle.write(origin.read_bytes())
        check_fields(dest, identity(origin))
        scope = 'Retained personal full read at the exact earlier phase stated in the PPD ledger.'
        if name in {'gm-main.md', 'gm-review.md', 'npf-main.md', 'npf-review.md'}:
            scope = 'Personally fully reread in this PPD phase; exact ranges and prior reading separately recorded in the PPD ledger.'
        elif name.endswith('.json'):
            scope = 'Exact old source/identity manifest, not a new complete reading of every nested member.'
        records.append({
            'copied_path': str(dest.relative_to(OUT)),
            'original_local_path': str(origin), 'identity': identity(dest),
            'actual_reading_scope': scope,
            'earlier_scope_record': item.get('actual_reading_scope'),
            **{key: item[key] for key in ['repository_path', 'repository_ref'] if key in item},
        })
    if len(records) != len(keep):
        raise RuntimeError(('missing named old source', len(records), len(keep)))

    additions = [
        ('mpc-review.md', MPC_REVIEW / 'complete-independent-review.md', 'Full actual review LF1-298 read in this phase.'),
        ('mpc-review-execution.md', MPC_REVIEW / 'contact-and-execution.md', 'Full actual 60 LF read in this phase.'),
        ('mpc-review-source-scope.md', MPC_REVIEW / 'source-reading-and-scope.md', 'Full actual 100 LF read in this phase.'),
        ('mpc-review-freeze.json', MPC_REVIEW / 'review-freeze.json', 'All 67 original bound objects independently verified; this copied manifest does not relocate its whole nested packet.'),
        ('fcc-main.md', FCC / 'augmentation-certificate-decay-and-four-component-pool-response.md', 'Personally complete author read of all 301 LF at the immutable FCC freeze; its full theorem remains a separate author source.'),
        ('fcc-roles.md', FCC / 'fcc-source-reading-and-contributions.md', 'Personally full 49 LF read; its count/locator prose clarification is separately bound.'),
        ('fcc-review-request.md', FCC / 'fcc-complete-independent-review-request.md', 'Personally full 25 LF author request; no FCC review verdict inherited.'),
        ('fcc-author-freeze.json', FCC / 'fcc-freeze.json', 'All 41 original bound objects independently verified; copied identity manifest is not every nested packet.'),
        ('selected-source-clarification.md', BASE / 'fcc-source-clarification/selected-source-clarification.md', 'Personally authored and fully read 23 LF before its own separate freeze.'),
        ('selected-source-clarification-freeze.json', BASE / 'fcc-source-clarification/clarification-freeze.json', 'Exact separate clarification freeze, 2 original objects verified.'),
    ]
    for name, origin, scope in additions:
        dest = OUT / 'sources' / name
        with dest.open('xb') as handle:
            handle.write(origin.read_bytes())
        check_fields(dest, identity(origin))
        records.append({'copied_path': str(dest.relative_to(OUT)), 'original_local_path': str(origin), 'identity': identity(dest), 'actual_reading_scope': scope, 'source_kind': 'current exact immutable author/review source'})

    acquisition = json.loads((OUT / 'sp-acquisition.json').read_text())
    for item in acquisition['sources']:
        path = Path(item['path'])
        check_fields(path, item)
        records.append({'copied_path': str(path.relative_to(OUT)), 'original_fixed_url': item['url'], 'identity': identity(path), 'repository_ref': item['ref'], 'fixed_whole_GET_url': item['url'], 'actual_reading_scope': 'Entire SP main 278 LF or complete P21 review 239 LF personally read in this phase, after this exact acquisition.'})

    checks = [
        check_manifest(BASE / 'next-terminal-natural-observation/mpc-freeze.json', 'bound_objects'),
        check_manifest(FCC / 'fcc-freeze.json', 'bound_files'),
        check_manifest(MPC_REVIEW / 'review-freeze.json', 'files'),
        check_manifest(BASE / 'fcc-source-clarification/clarification-freeze.json', 'bound_objects'),
    ]
    write_new(OUT / 'ppd-source-manifest.json', {
        'candidate': 'PPD-v1', 'author': '/root/selected_spin_route',
        'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'source_count': len(records), 'independent_PPD_verdicts': [],
        'source_subset_not_all_nested_packets': True,
        'new_remote_GETs': 2, 'GET_failures': 0, 'GET_retries': 0,
        'mathematical_programs': False, 'received_helpers': False,
        'sources': records,
    })
    write_new(OUT / 'ppd-prior-integrity.json', {'checks': checks, 'source_copy_pairs': len(records), 'mismatches': 0})
    print(json.dumps({'prepared_sources': len(records), 'prior_checks': [{'count': c['bound_count'], 'mismatches': 0} for c in checks]}))


def seal():
    manifest = json.loads((OUT / 'ppd-source-manifest.json').read_text())
    for item in manifest['sources']:
        check_fields(OUT / item['copied_path'], item['identity'])
    main = OUT / 'genuine-padding-pool-mass-and-response-certificate-decay.md'
    tags = re.findall(r'\\tag\{PPD(\d+)\}', main.read_text())
    if tags != [str(number) for number in range(1, 28)]:
        raise RuntimeError(('unexpected document tags', tags))
    required = ['ppd-source-reading-and-contributions.md', 'ppd-complete-independent-review-request.md', 'ppd-author-readback.md']
    if not all((OUT / name).is_file() for name in required):
        raise RuntimeError('missing required author prose')
    bound = [identity(path) for path in sorted(OUT.rglob('*')) if path.is_file() and path.name != 'ppd-freeze.json']
    write_new(OUT / 'ppd-freeze.json', {
        'candidate': 'PPD-v1', 'author': '/root/selected_spin_route',
        'frozen_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'main': identity(main), 'main_formula_tags': tags,
        'complete_review_request_groups': 10, 'independent_review_verdicts': [],
        'root_MCE_received_or_read': False, 'received_helpers_executed': False,
        'mathematical_programs': False, 'root_only_publication': True,
        'original_problem': 'OPEN', 'bound_objects': bound,
    })
    for item in bound:
        check_fields(Path(item['path']), item)
    print(json.dumps({'main': identity(main), 'freeze': identity(OUT / 'ppd-freeze.json'), 'bound_count': len(bound), 'mismatches': 0}))


if sys.argv[1:] == ['prepare']:
    prepare()
elif sys.argv[1:] == ['seal']:
    seal()
else:
    raise SystemExit('Use prepare once, then seal once after actual full prose readback.')
