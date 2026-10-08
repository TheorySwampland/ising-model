"""Check the current research registry and regenerate its navigation.

Run with uv run --offline python checks/check_research_consistency.py [--write].
This validates declared dependencies, materialized links and pinned source bytes;
it does not prove mathematics or discover undeclared mathematical premises.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
from urllib.parse import unquote, urlsplit

UNIT = Path(__file__).resolve().parents[1]
REPOSITORY = UNIT.parents[1]
PLAN = 'input/research-plan.json'
GOOD = {'rechecked', 'repaired', 'retained', 'dependency_repaired'}
CLAIM_STATES = GOOD | {'conditional', 'historical_not_reaudited'}
SOURCE_STATES = {'established_input', 'proof_gap', 'refuted_auxiliary'}
CACHE_NAMES = {'.git', '.venv', '__pycache__', '.cache', '.pytest_cache', '.mypy_cache', '.ruff_cache'}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def relative(path: str) -> bool:
    return (isinstance(path, str) and bool(path) and not PurePosixPath(path).is_absolute()
            and '\\' not in path and posixpath.normpath(path) == path)


def repository_file(path: str) -> bool:
    resolved = (UNIT / path).resolve()
    return resolved.is_relative_to(REPOSITORY) and resolved.is_file()


def external_references(value) -> set[str]:
    """Derive predecessor locators from registry content, never an old inventory."""
    if isinstance(value, str):
        return {value} if value.startswith('../') and relative(value) else set()
    if isinstance(value, dict):
        return set().union(*(external_references(v) for v in value.values()))
    if isinstance(value, list):
        return set().union(*(external_references(v) for v in value))
    return set()


def validate(plan: dict, available: set[str], external: set[str]) -> dict:
    require(plan.get('schema_version') == 3, 'expected research plan schema 3')
    obligations, sources, claims = (plan[key] for key in ('obligations', 'sources', 'claims'))
    ids = [row['id'] for row in obligations + sources + claims]
    require(len(ids) == len(set(ids)), 'duplicate identifier')
    for row in obligations:
        require(row['status'] in {'open', 'proved', 'refuted'}, 'unknown obligation state')
        require(bool(row['gap']), 'obligation needs gap/evidence')
    for row in sources:
        require(row['status'] in SOURCE_STATES, 'unknown source state')
        require(bool(row['evidence']), 'source needs evidence locator')
    for row in claims:
        require(row['status'] in CLAIM_STATES, 'unknown claim state')
        require(bool(row['proofs']), 'claim needs proof locator')
    for key in ('active', 'next', 'challenger', 'parked'):
        require(bool(plan['current_route'][key].strip()), f'empty current route: {key}')

    nodes = {row['id']: row for row in sources + claims}
    closure: dict[str, set[str]] = {}
    visiting: set[str] = set()

    def ancestors(name: str) -> set[str]:
        require(name in nodes, f'unknown dependency: {name}')
        require(name not in visiting, f'dependency cycle at {name}')
        if name in closure:
            return closure[name]
        visiting.add(name)
        found: set[str] = set()
        for dependency in nodes[name].get('requires', []):
            found.add(dependency)
            found.update(ancestors(dependency))
        visiting.remove(name)
        closure[name] = found
        return found

    flagged = {row['id'] for row in sources if row['status'] != 'established_input'}
    uncertified = flagged | {row['id'] for row in claims if row['status'] not in GOOD}
    for name in nodes:
        ancestors(name)
    for row in claims:
        if row['status'] in GOOD:
            require(not closure[row['id']] & uncertified,
                    f"unsafe promotion: {row['id']} depends on {sorted(closure[row['id']] & uncertified)}")
    locators = [plan[key] for key in ('authoritative_problem', 'audit', 'source_record', 'recovery_manifest')]
    locators += [path for row in sources for path in row['evidence']]
    locators += [path for row in claims for path in row['proofs']]
    require(bool(plan['records']), 'missing current proof map')
    for row in plan['records']:
        locators += [row['proof'], row['source']]
        require(bool(row['scope'].strip()), 'current record needs scope qualification')
        require(row['evidence_status'].startswith((
            'published written derivation;', 'written derivation prepared for publication;'
        )), 'implicit new certification')
    supplement = plan['claim_supplement']
    require(bool(supplement['scope'].strip()), 'supplement needs an explicit scope')
    supplemental = supplement['claims'] + supplement['sources']
    supplemental_ids = [row['id'] for row in supplemental]
    require(len(supplemental_ids) == len(set(supplemental_ids)), 'duplicate supplemental identifier')
    require(not set(supplemental_ids) & set(ids), 'supplement duplicates audited identifier')
    unresolved = supplement['unresolved_dependencies']
    require(len(unresolved) == len(set(unresolved)), 'duplicate unresolved supplemental dependency')
    require(not set(unresolved) & (set(ids) | set(supplemental_ids)), 'resolved dependency listed as unresolved')
    combined = dict(nodes, **{row['id']: row for row in supplemental})
    supplemental_visiting, supplemental_done = set(), set()

    def visit_supplement(name):
        require(name not in supplemental_visiting, f'supplemental dependency cycle at {name}')
        if name in supplemental_done or name in unresolved:
            return
        require(name in combined, f'unknown supplemental dependency: {name}')
        supplemental_visiting.add(name)
        for dependency in combined[name].get('requires', []):
            visit_supplement(dependency)
        supplemental_visiting.remove(name)
        supplemental_done.add(name)

    for row in supplement['claims']:
        require(row['status'] in CLAIM_STATES, 'unknown supplemental claim state')
        require(bool(row['proofs']), 'supplemental claim needs proof locator')
        locators += row['proofs']
    for row in supplement['sources']:
        require(row['status'] in SOURCE_STATES, 'unknown supplemental source state')
        require(bool(row['evidence']), 'supplemental source needs evidence locator')
        locators += row['evidence']
    for row in supplemental:
        require(set(row.get('targets', [])) <= {item['id'] for item in obligations}, 'unknown supplemental target')
        visit_supplement(row['id'])
    for path in locators:
        require(relative(path), f'noncanonical locator: {path}')
        require(path in (external if path.startswith('../') else available), f'missing locator: {path}')
    return {
        'obligations': len(obligations), 'sources': len(sources), 'claims': len(claims),
        'current_records': len(plan['records']), 'declared_path_references': len(locators),
        'supplemental_claims': len(supplement['claims']), 'supplemental_sources': len(supplement['sources']),
        'unresolved_supplemental_dependencies': unresolved,
        'declared_dependency_edges': sum(len(row.get('requires', [])) for row in sources + claims),
        'claims_requiring_flagged_source': sorted(row['id'] for row in claims if closure[row['id']] & flagged),
    }


def rejection_tests(plan: dict, available: set[str], external: set[str]) -> list[str]:
    tests = []

    def reject(label, mutation, expected_message=None):
        bad = copy.deepcopy(plan)
        mutation(bad)
        try:
            validate(bad, available, external)
        except (ValueError, KeyError) as error:
            if expected_message is not None and str(error) != expected_message:
                raise AssertionError(f"wrong negative-control rejection: {label}: {error}") from error
            tests.append(label)
        else:
            raise AssertionError(f'negative control was accepted: {label}')

    def claim(p, name):
        return next(row for row in p['claims'] if row['id'] == name)

    def forbidden_cjn_dependency(p, target):
        # Restore the missing premise in this synthetic case. The real fourth
        # order graph now has an independent proof and must not be falsified.
        # Isolate one promoted target so rejection cannot come from a bystander.
        for row in p['claims']:
            row['status'] = 'conditional'
        claim(p, 'RAW_MONOTONICITY')['requires'] = ['CJN7']
        if target == 'SIGNED_WINDOWS':
            claim(p, target)['requires'] = ['RAW_MONOTONICITY']
        claim(p, target)['status'] = 'retained'

    reject('direct promotion through CJN7',
           lambda p: forbidden_cjn_dependency(p, 'RAW_MONOTONICITY'),
           "unsafe promotion: RAW_MONOTONICITY depends on ['CJN7']")
    reject('transitive promotion through raw monotonicity',
           lambda p: forbidden_cjn_dependency(p, 'SIGNED_WINDOWS'),
           "unsafe promotion: SIGNED_WINDOWS depends on ['CJN7', 'RAW_MONOTONICITY']")
    reject('dependency cycle', lambda p: claim(p, 'CURRENT_HESSIAN').update(requires=['SPARSE_BOUND']))
    reject('unknown dependency', lambda p: claim(p, 'SPARSE_BOUND').update(requires=['MISSING_PROOF']))
    reject('missing proof path', lambda p: claim(p, 'SPARSE_BOUND').update(proofs=['work/missing-proof.md']))
    reject('duplicate identifier', lambda p: p['claims'].append(copy.deepcopy(p['claims'][0])))
    reject('empty active route', lambda p: p['current_route'].update(active=''))
    reject('empty challenger', lambda p: p['current_route'].update(challenger=''))
    reject('missing current proof', lambda p: p['records'][0].update(proof='work/missing-proof.md'))
    reject('unqualified current record', lambda p: p['records'][0].update(scope=''))
    reject('unknown supplemental dependency', lambda p: p['claim_supplement']['claims'][0].update(requires=['MISSING_PROOF']))
    reject('duplicate supplemental identifier', lambda p: p['claim_supplement']['claims'][0].update(id=p['claims'][0]['id']))
    reject('supplemental dependency cycle', lambda p: p['claim_supplement']['claims'][0].update(requires=[p['claim_supplement']['claims'][0]['id']]))
    return tests


def blob(data: bytes) -> str:
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def check_current_sources(plan: dict, available: set[str]) -> dict:
    references = pins = 0
    for row in plan['records']:
        record = json.loads((UNIT / row['source']).read_text())
        for item in record.get('internal_inputs', []):
            if not isinstance(item, dict) or 'path' not in item:
                continue
            path = item['path']
            require(relative(path) and repository_file(path), f'missing/unsafe current source dependency: {path}')
            require(path.startswith('../') or path in available, f'missing current source dependency: {path}')
            references += 1
            if item.get('git_blob'):
                require(blob((UNIT / path).read_bytes()) == item['git_blob'], f'current source dependency hash differs: {path}')
                pins += 1
    return {'records_read': len(plan['records']), 'dependency_paths_checked': references, 'blob_pins_checked': pins}


def render_status(plan: dict) -> str:
    lines = ['# Current research status', '',
             f"Generated from [research-plan.json](../{PLAN}); reviewed {plan['review_date']}.", '',
             plan['purpose'], '',
             '[Research entry](../ENTRY.md) | [Artifact catalogue](../CATALOG.md) | [Pending source recovery](../input/recovery/README.md)', '',
             '## Original obligation', '', '| ID | Requirement | State | Remaining gap |', '|---|---|---|---|']
    for row in plan['obligations']:
        lines.append(f"| {row['id']} | {row['goal']} | {row['status']} | {row['gap']} |")
    lines += ['', '## Source warning', '']
    lines += ['* ' + warning for warning in plan['warnings']]
    lines += ['', '## Current route', '']
    for key in ('active', 'next', 'challenger', 'parked'):
        lines += [f"**{key.capitalize()}:** {plan['current_route'][key]}", '']
    lines += ['## Current proof map', '']
    for row in plan['records']:
        lines += [f"### {row['title']}", '', row['scope'], '',
                  f"[Proof](../{row['proof']}) | [Source record](../{row['source']}). {row['evidence_status']}", '']
    lines += ['## Verification scope', '',
              'The [research registry](../input/research-plan.json) holds the detailed claim graph and source qualifications. The [recovery guide](../input/recovery/README.md) describes pending source bytes and their restrictions.', '',
              'Supplemental claim declarations are retained in the registry and await integration into the audited dependency graph; their inherited labels are not new certification.', '',
              plan['verification_scope'], '']
    return '\n'.join(lines)


def category(path: str) -> str:
    if path.startswith('work/review-'):
        return 'Proof review'
    if path.startswith('work/') and 'ledger' in PurePosixPath(path).name:
        return 'Research ledger'
    if path.startswith('work/'):
        return 'Derivation and working note'
    if path.startswith('checks/'):
        return 'Executable check'
    if path.startswith('input/sources/'):
        return 'Source record'
    if path.startswith('input/recovery/'):
        return 'Pending recovery'
    if path.startswith('input/'):
        return 'Input and decision registry'
    if path.startswith('output/'):
        return 'Result and check report'
    return 'Research entry'


def render_catalogue(paths: set[str], external: set[str]) -> str:
    lines = ['# Artifact catalogue', '',
             f'Generated from the actual unit tree: {len(paths)} files. Inclusion indicates availability, not proof certification.', '',
             '[Research entry](ENTRY.md) | [Current status](output/status.md) | [Research registry](input/research-plan.json)', '',
             'Pending bundle members are described in the [recovery guide](input/recovery/README.md); they are not installed proof bodies.', '']
    groups: dict[str, list[str]] = {}
    for path in sorted(paths):
        groups.setdefault(category(path), []).append(path)
    for group, files in sorted(groups.items()):
        lines += [f'## {group} ({len(files)})', '']
        lines += [f'* [{path}]({path})' for path in files]
        lines.append('')
    if external:
        lines += ['## Referenced predecessor record', '', 'Read-only source material outside this unit.', '']
        lines += [f'* [{path}]({path})' for path in sorted(external)]
        lines.append('')
    return '\n'.join(lines)


def validate_links(relative_file: str, text: str) -> int:
    count = 0
    # Reference definitions are checked as well as inline Markdown links.
    targets = re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', text)
    targets += re.findall(r'^\s{0,3}\[[^\]\n]+\]:\s*(\S+)', text, re.MULTILINE)
    for target in targets:
        target = target.strip().split(' "', 1)[0].strip('<>')
        parsed = urlsplit(target)
        if not parsed.path or parsed.scheme or parsed.netloc:
            continue
        destination = posixpath.normpath(posixpath.join(posixpath.dirname(relative_file), unquote(parsed.path)))
        resolved = (UNIT / destination).resolve()
        require(resolved.is_relative_to(REPOSITORY) and resolved.exists(),
                f'broken/unsafe link in {relative_file}: {target} -> {destination}')
        count += 1
    return count


def check_recovery(plan: dict) -> dict:
    spec = importlib.util.spec_from_file_location('ising_source_recovery', UNIT / 'checks/restore_handoff_sources.py')
    require(spec is not None and spec.loader is not None, 'cannot load recovery verifier')
    recovery = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(recovery)
    manifest = json.loads((UNIT / plan['recovery_manifest']).read_text())
    verified = recovery.checked_bundle(manifest)
    return {'groups': len(verified), 'members': sum(map(len, verified.values()))}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate status and catalogue; does not promote claims.')
    parser.add_argument('--write-results', type=Path, help='Optional JSON report destination (prefer outside the unit).')
    args = parser.parse_args()
    plan = json.loads((UNIT / PLAN).read_text())
    paths = {p.relative_to(UNIT).as_posix() for p in UNIT.rglob('*') if p.is_file()
             and not CACHE_NAMES.intersection(p.relative_to(UNIT).parts)
             and p.name != '.DS_Store' and p.suffix != '.pyc'}
    require(all(repository_file(path) for path in paths), 'unit contains file symlink outside repository')
    if args.write:
        paths.update({'output/status.md', 'CATALOG.md'})
    external = external_references(plan)
    require(all(repository_file(path) for path in external), 'missing/unsafe predecessor reference')
    stats = validate(plan, paths, external)
    negative = rejection_tests(plan, paths, external)
    current_sources = check_current_sources(plan, paths)
    recovery = check_recovery(plan)
    # Include an optional in-unit report before rendering, so a later check has
    # the same actual-file catalogue. No permanent report is otherwise written.
    report_path = args.write_results.resolve() if args.write_results else None
    if report_path and report_path.is_relative_to(UNIT):
        require(report_path.suffix == '.json', 'in-unit report must be JSON')
        paths.add(report_path.relative_to(UNIT).as_posix())
    rendered = {'output/status.md': render_status(plan), 'CATALOG.md': render_catalogue(paths, external)}
    for path, text in rendered.items():
        if args.write:
            (UNIT / path).write_text(text)
        else:
            require((UNIT / path).is_file() and (UNIT / path).read_text() == text,
                    f'generated file drift: {path}; run --write and review')
    links = docs = 0
    for path in sorted(paths):
        if path.endswith('.md'):
            # An explicitly requested report is checked through its in-memory
            # result until it is written after all validation succeeds.
            source = (UNIT / path).read_text()
            if path == 'CATALOG.md' and report_path and report_path.is_relative_to(UNIT) and not report_path.exists():
                source = '\n'.join(line for line in source.splitlines()
                                   if f']({report_path.relative_to(UNIT).as_posix()})' not in line)
            links += validate_links(path, source)
            docs += 1
    report = {
        'passed': True, 'mode': 'full_checkout', 'indexed_files': len(paths),
        'materialized_markdown_files_checked': docs, 'local_markdown_links_checked': links,
        'registry': stats, 'negative_controls': negative,
        'current_source': current_sources, 'verified_recovery': recovery,
        'scope': 'Declared metadata, materialized links, source pins and exact recovery bytes only. No analytic-proof certification or completeness of declared dependencies is claimed.',
    }
    text = json.dumps(report, indent=2, sort_keys=True) + '\n'
    if report_path:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        print(f'CONSISTENCY FAILURE: {exc}', file=sys.stderr)
        raise SystemExit(1)
