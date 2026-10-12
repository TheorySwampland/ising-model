"""New reviewer-written text/identity metadata; never imports a received helper."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rce-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-cmu-positive-pool-response-route')
PREP = ROOT.parent / 'rce-review-preparation'
SEAL = ROOT / 'review-freeze.json'
NAMES = {
    'opening-contact.md', 'review_metadata.py',
    'candidate-and-source-verification.json', 'complete-independent-review.md',
    'formula-and-request-coverage.md', 'source-reading-and-scope.md',
    'object-reading-ledger.md', 'execution-and-contact.md',
    'final-readback.md', 'finalize_review.py',
}


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def inputs():
    report = read_json(ROOT / 'candidate-and-source-verification.json')
    entries = {}
    for row in report['candidate_bound_objects']:
        role = 'Author-bound object; exact reading domain in object-reading-ledger.md'
        if Path(row['path']).suffix == '.py':
            role = 'Received inert author helper; byte identity only'
        if '/post-qsr-original-pool-response-route/' in row['path']:
            role = 'Excluded CMU context authority; byte identity only'
        entries[row['path']] = {'path': row['path'], 'identity': row['identity'], 'role': role}
    for key, role in [
        ('candidate_freeze', 'Handed immutable author authority; complete current header/member reading'),
        ('own_preparation_freeze', 'Own independent pure-old preparation authority; exact reuse'),
    ]:
        row = report[key]
        entries[row['path']] = {'path': row['path'], 'identity': row['identity'], 'role': role}
    for row in report['own_preparation_evidence']:
        entries[row['path']] = {'path': row['path'], 'identity': row['identity'],
                                'role': 'Own direct frozen preparation reading evidence; precise earlier domains retained'}
    return report, [entries[key] for key in sorted(entries)]


def assess():
    report, externals = inputs()
    checks = []
    def check(label, ok):
        checks.append({'label': label, 'equal': bool(ok)})
    check('unchanged current121-check report', identity(ROOT / 'candidate-and-source-verification.json')['sha256']
          == '57b1d75626f921055ade5a93d0ac9bd3a1147345f56423ad77772dd8ac39ecf2')
    check('exact61 external current authorities and evidence', len(externals) == 61)
    for row in externals:
        check('direct external unchanged ' + row['path'], identity(row['path']) == row['identity'])
    actual_author = sorted(str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file())
    check('author exact15 resident files unchanged',
          actual_author == report['candidate_header']['resident_files_including_freeze'])
    coverage = (ROOT / 'formula-and-request-coverage.md').read_text(encoding='utf-8')
    formulas = re.findall(r'(?m)^### (RCE\d+) —', coverage)
    check('review covers23 distinct ordered formula sections',
          formulas == ['RCE' + str(n) for n in range(1, 24)])
    requests = re.findall(r'(?m)^### Request (\d+)$', coverage)
    check('review covers10 complete request sections', requests == [str(n) for n in range(1, 11)])
    original_request = (AUTHOR / 'complete-independent-review-request.md').read_text(encoding='utf-8')
    questions = re.findall(r'(?m)^\d+\. (.+)$', original_request)
    quotes = re.findall(r'(?m)^> (.+)$', coverage)
    check('all10 request texts exactly retained', quotes == questions and len(quotes) == 10)
    ranges = re.findall(r'(?m)^\| C\d+ \| (\d+)–(\d+) \|', coverage)
    lines = [n for first, last in ranges for n in range(int(first), int(last) + 1)]
    check('ten continuous ranges cover1through301 exactly', len(ranges) == 10 and lines == list(range(1, 302)))
    actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and p != SEAL}
    check('exact ten resident files before own freeze', actual == NAMES)
    for name in sorted(actual):
        ident = identity(ROOT / name)
        check('own UTF8 zeroCR finalLF ' + name, ident['CR'] == 0 and ident['final_LF'])
    result = {'checked_utc': datetime.now(timezone.utc).isoformat(), 'checks': checks,
              'check_count': len(checks), 'differences': [row for row in checks if not row['equal']]}
    return report, externals, formulas, requests, result


def freeze():
    if SEAL.exists():
        raise FileExistsError(str(SEAL))
    report, externals, formulas, requests, result = assess()
    if result['differences']:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        raise SystemExit(1)
    bound = [{'path': str(ROOT / name), 'residency': 'resident',
              'role': 'Current reviewer-authored report, ledger, readback or own metadata',
              'identity': identity(ROOT / name)} for name in sorted(NAMES)]
    bound += [dict(row, residency='external') for row in externals]
    body = {
        'kind': 'Complete independent RCE-v1 review freeze',
        'actor': '/root/selected_spin_route',
        'new_proof_author': '/root/main_frontier_audit',
        'root_role': 'Coordination only; no new proof, repair or independent vote',
        'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'verdict': 'PASS within stated scope',
        'mandatory_changes': 0, 'blockers': 0, 'unresolved_objections': 0,
        'candidate_repairs_by_reviewer': 0, 'complete_new_nonauthor_votes': 1,
        'old_source_author_roles': 'Selected authored RPF/BCR/SSG and coauthored WPV; no old source vote reused',
        'original_problem_status': 'OPEN',
        'candidate_freeze': report['candidate_freeze'],
        'preparation_freeze': report['own_preparation_freeze'],
        'main_review_path': str(ROOT / 'complete-independent-review.md'),
        'main_review_identity': identity(ROOT / 'complete-independent-review.md'),
        'coverage': {'main_LF': 301, 'formula_labels': formulas, 'complete_requests': requests,
                     'continuous_body_blocks': 10, 'all_unnumbered_arguments': True},
        'personal_source_scope': {'core_objects': 26, 'fresh_complete_in_prior_preparation': 12,
                                 'exact_personal_complete_reuse_in_preparation': 14,
                                 'current_targeted_refreshes': 'WPV85-183; BCR1-112,280-329,331-365; IRM30-76; RPC115-227; PCR49-104',
                                 'no_borrowed_actor_reading_or_deep_ancestor_replay': True},
        'execution': {'mathematical_programs': 0, 'received_helper_executions_imports_or_adaptations': 0,
                      'failed_uv_runs': 0, 'current_display_clippings': 0,
                      'recovered_rg_regex_failures': 1, 'recovered_own_prose_patch_failures': 1,
                      'candidate_old_peer_remote_writes': 0,
                      'own_metadata_source_read_before_execution': True},
        'preseal_verification': result,
        'bound_count': len(bound), 'resident_bound_count': len(NAMES),
        'external_bound_count': len(externals),
        'resident_files_including_freeze': sorted(NAMES | {'review-freeze.json'}),
        'bound_objects': bound,
        'immutable_after_handoff': True,
        'freeze_self_binding': 'Excluded to avoid a circular digest; its exact identity is returned at sealing',
    }
    with SEAL.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(body, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'freeze_path': str(SEAL), 'identity': identity(SEAL),
                      'main_identity': body['main_review_identity'],
                      'bound_count': len(bound), 'resident_files': len(NAMES) + 1,
                      'checks': result['check_count'], 'differences': result['differences']},
                     ensure_ascii=False, indent=2))


def verify_frozen():
    body = read_json(SEAL)
    checks = [{'path': row['path'], 'equal': identity(row['path']) == row['identity']}
              for row in body['bound_objects']]
    actual = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file())
    checks.append({'path': 'exact resident file set', 'equal': actual == body['resident_files_including_freeze']})
    result = {'verified_utc': datetime.now(timezone.utc).isoformat(),
              'freeze_identity': identity(SEAL), 'checks': checks,
              'check_count': len(checks), 'differences': [row for row in checks if not row['equal']]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result['differences']:
        raise SystemExit(1)


parser = argparse.ArgumentParser()
parser.add_argument('mode', choices=['check', 'freeze', 'verify-frozen'])
args = parser.parse_args()
if args.mode == 'check':
    result = assess()[-1]
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result['differences']:
        raise SystemExit(1)
elif args.mode == 'freeze':
    freeze()
else:
    verify_frozen()
