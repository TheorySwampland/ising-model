"""Validate the declared research map and render its status/catalogue.

This is a metadata check, not a mathematical verifier. Full-checkout mode is the
normal default. A partial connector checkout must explicitly supply --snapshot.
Run with uv run --offline python checks/check_research_consistency.py [--write].
"""
from __future__ import annotations

import argparse
from collections import Counter
import copy
import hashlib
import json
import posixpath
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import unquote

UNIT = Path(__file__).resolve().parents[1]
PLAN = 'input/research-plan.json'
INVENTORY = 'input/archive-inventory-2026-10-04.json'
GENERATED = {'output/status.md', 'CATALOG.md', 'output/research-consistency-checks.json'}
GOOD = {'rechecked', 'repaired', 'retained', 'dependency_repaired'}
CLAIM_STATES = GOOD | {'conditional', 'historical_not_reaudited'}
SOURCE_STATES = {'established_input', 'proof_gap', 'refuted_auxiliary'}
ROUTE_STATES = {'active', 'next', 'challenger', 'parked', 'completed_this_batch', 'separate_open'}
LABELS = {
    'rechecked': 'Rechecked proof', 'repaired': 'Dependency repaired',
    'retained': 'Retained portion', 'dependency_repaired': 'Repaired dependency chain',
    'conditional': 'Conditional: unresolved input',
    'historical_not_reaudited': 'Historical; not reaudited',
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def relative(path: str) -> bool:
    return bool(path) and not PurePosixPath(path).is_absolute() and '\\' not in path and posixpath.normpath(path) == path


def validate(plan: dict, available: set[str], external: set[str]) -> dict:
    """Validate only declared dependencies; an omitted mathematical premise is not detected."""
    require(plan.get('schema_version') == 1, 'unsupported plan schema')
    obligations = plan['obligations']
    source_rows = plan['sources']
    claims = plan['claims']
    routes = plan['routes']
    all_ids = [row['id'] for row in obligations + source_rows + claims + routes]
    require(len(all_ids) == len(set(all_ids)), 'duplicate identifier')
    for row in obligations:
        require(row['status'] in {'open', 'proved', 'refuted'}, 'unknown obligation state')
        require(bool(row['gap']), 'obligation must record gap/evidence')
    for row in source_rows:
        require(row['status'] in SOURCE_STATES, 'unknown source state')
    for row in claims:
        require(row['status'] in CLAIM_STATES, 'unknown claim state')
        require(bool(row['proofs']), 'claim needs proof locator')
    for row in routes:
        require(row['state'] in ROUTE_STATES, 'unknown route state')
        require(bool(row['next']) and bool(row['exit']), 'route needs next task and exit/reopen criterion')
        require(set(row['targets']) <= {x['id'] for x in obligations}, 'unknown route target')
    require(sum(row['state'] == 'active' for row in routes) <= 1, 'too many active routes')
    require(sum(row['state'] == 'challenger' for row in routes) <= 1, 'too many challengers')
    require(sum(row['state'] == 'next' for row in routes) <= 1, 'ambiguous next route')

    nodes = {row['id']: row for row in source_rows + claims}
    closure: dict[str, set[str]] = {}
    visiting: set[str] = set()

    def ancestors(name: str) -> set[str]:
        require(name in nodes, f'unknown dependency: {name}')
        require(name not in visiting, f'dependency cycle at {name}')
        if name in closure:
            return closure[name]
        visiting.add(name)
        found: set[str] = set()
        for dep in nodes[name].get('requires', []):
            found.add(dep)
            found.update(ancestors(dep))
        visiting.remove(name)
        closure[name] = found
        return found

    flagged = {row['id'] for row in source_rows if row['status'] != 'established_input'}
    uncertified = flagged | {row['id'] for row in claims if row['status'] not in GOOD}
    for row in claims:
        inherited = ancestors(row['id'])
        if row['status'] in GOOD:
            require(not inherited & uncertified,
                    f"unsafe promotion: {row['id']} depends on {sorted(inherited & uncertified)}")

    locators = [plan['authoritative_problem'], plan['audit'], plan['source_record']]
    for row in source_rows:
        locators += row['evidence']
    for row in claims:
        locators += row['proofs']
    for row in routes:
        locators += row['entry']
    locators += plan['managed_files']
    for path in locators:
        require(relative(path), f'noncanonical path: {path}')
        if path.startswith('../'):
            require(path in external, f'unregistered predecessor locator: {path}')
        else:
            require(path in available, f'missing locator: {path}')
    return {
        'obligations': len(obligations), 'sources': len(source_rows), 'claims': len(claims),
        'routes': len(routes), 'declared_path_references': len(locators),
        'declared_dependency_edges': sum(len(x.get('requires', [])) for x in claims),
        'claims_requiring_flagged_source': sorted(row['id'] for row in claims if ancestors(row['id']) & flagged),
    }


def rejection_tests(plan: dict, available: set[str], external: set[str]) -> list[str]:
    tests = []

    def reject(label: str, mutation) -> None:
        bad = copy.deepcopy(plan)
        mutation(bad)
        try:
            validate(bad, available, external)
        except (ValueError, KeyError):
            tests.append(label)
        else:
            raise AssertionError(f'negative control was accepted: {label}')

    def claim(p, name):
        return next(x for x in p['claims'] if x['id'] == name)

    reject('direct promotion through CJN7', lambda p: claim(p, 'RAW_MONOTONICITY').update(status='retained'))
    reject('transitive promotion through raw monotonicity', lambda p: claim(p, 'SIGNED_WINDOWS').update(status='retained'))
    reject('dependency cycle', lambda p: claim(p, 'CURRENT_HESSIAN').update(requires=['SPARSE_BOUND']))
    reject('unknown dependency', lambda p: claim(p, 'SPARSE_BOUND').update(requires=['MISSING_PROOF']))
    reject('missing proof path', lambda p: claim(p, 'SPARSE_BOUND').update(proofs=['work/missing-proof.md']))
    reject('duplicate identifier', lambda p: p['claims'].append(copy.deepcopy(p['claims'][0])))
    reject('multiple active routes', lambda p: [r.update(state='active') for r in p['routes'][:2]])
    return tests


def status_text(plan: dict) -> str:
    out = ['# Current research status', '',
           f"Generated from [research-plan.json](../{PLAN}); reviewed {plan['review_date']}, baseline `{plan['baseline']}`.", '',
           '**Original target: unresolved.** This status is an evidence/decision overlay, not a new proof. Historical proof bodies and source records remain preserved. Old declarations importing a disputed input are superseded by the qualifications below.', '',
           '## Source alert', '',
           'CJN v2 constrained auxiliary inequality (43) has a reproduced counterexample. Its main coupling-monotonicity assertion (7) is **not refuted**, but no repaired proof was verified here. Imports of (7) are conditional. Alternating Ursell signs are a separate input and are not withdrawn.', '',
           f"Read the [reassessment](../{plan['audit']}) and [CJN-free current repair](../work/cjn-free-response-repair.md) before importing the recent thermal chain. The repaired finite sparse bound keeps constant 16; it does not establish raw-defect domination along a weakening path.", '',
           '## Original obligations', '', '| ID | Requirement | State | Remaining gap |', '|---|---|---|---|']
    for row in plan['obligations']:
        out.append(f"| {row['id']} | {row['goal']} | {row['status']} | {row['gap']} |")
    out += ['', '## Affected and reusable claims', '', plan['coverage'], '',
            '| Claim | Current scope | Dependencies | Proof locators |', '|---|---|---|---|']
    for row in plan['claims']:
        links = ', '.join(f"[{PurePosixPath(p).name}](../{p})" for p in row['proofs'])
        out.append(f"| {row['id']}: {row['title']} | {LABELS[row['status']]} | {', '.join(row['requires']) or 'none'} | {links} |")
        out.append(f"| | {row['note']} | | |")
    out += ['', '## Route decisions', '']
    for row in plan['routes']:
        links = ', '.join(f"[{PurePosixPath(p).name}](../{p})" for p in row['entry'])
        out += [f"### {row['id']} — {row['name']} ({row['state']})", '',
                f"Targets: {', '.join(row['targets'])}. Entry: {links}.", '', row['next'], '',
                f"Exit/reopen rule: {row['exit']}", '']
    out += ['## Preservation and verification', '',
            'The [catalogue](../CATALOG.md) indexes the full preserved archive; listing a file does not certify its claims. Mathematical check reports accompany the linked route proofs. Each report covers only its stated finite or algebraic tests, not every historical suite or a critical-limit theorem.', '',
            'Run `uv run --offline python checks/check_research_consistency.py` from the unit. Change the plan, then use `--write` and review the generated diff. Partial connector workspaces must explicitly use `--snapshot input/archive-inventory-2026-10-04.json`; unmaterialized history is checked only against pinned path metadata.', '',
            'The metadata checker catches declared dependency cycles, missing locators and unsafe promotion through flagged sources, and is tested on corrupted registries. It neither proves mathematics nor detects every undeclared premise. Evidence remains written derivations, explicit primary inputs, self-review and exact finite regression; no independent-agent or proof-assistant certification is asserted.', '']
    return '\n'.join(out)


def category(path: str) -> str:
    if path.startswith('work/review-'):
        return 'Archived self-reviews'
    if path.startswith('work/') and 'ledger' in PurePosixPath(path).name:
        return 'Archived research ledgers'
    if path.startswith('work/'):
        return 'Derivations, repairs and working notes'
    if path.startswith('checks/'):
        return 'Executable checks (not proof certification)'
    if path.startswith('input/sources/'):
        return 'Source records'
    if path.startswith('input/'):
        return 'Inputs, provenance and decision registry'
    if path.startswith('output/'):
        return 'Outputs and recorded checks'
    return 'Entry documents and historical continuation records'


def catalogue_text(plan: dict, inventory: dict, paths: set[str]) -> str:
    out = ['# Complete artifact catalogue', '',
           f"Generated from the pinned {inventory['baseline'][:12]} inventory plus current registered/local files. Baseline: {len(inventory['paths'])} files; indexed now: {len(paths)}.", '',
           'This is a navigation index, not a list of established theorems. Read [current status](output/status.md) and its source alerts before using a historical claim. Old paths are preserved; later papers and inherited audits can qualify an earlier proof without erasing its record.', '',
           '[Reading order](ENTRY.md) · [Decision registry](input/research-plan.json) · [Reassessment](work/reassessment-2026-10-04.md)', '']
    groups: dict[str, list[str]] = {}
    for path in sorted(paths):
        groups.setdefault(category(path), []).append(path)
    for group in sorted(groups):
        out += [f'## {group} ({len(groups[group])})', '']
        out += [f'* [{path}]({path})' for path in groups[group]]
        out += ['']
    out += ['## Referenced predecessor records (read-only)', '']
    out += [f'* [{PurePosixPath(p).name}]({p})' for p in inventory['external_paths']]
    out += ['', 'The current registry audits selected dependency chains. Unlisted mathematical dependencies and historical source claims still require human/model proof review. No automatic promotion follows from a successful checker report.', '']
    return '\n'.join(out)


def validate_links(relative_file: str, text: str, paths: set[str], external: set[str]) -> int:
    count = 0
    for target in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', text):
        target = target.strip().split(' "', 1)[0].split('#', 1)[0]
        if not target or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target):
            continue
        dest = posixpath.normpath(posixpath.join(posixpath.dirname(relative_file), unquote(target)))
        require(dest in paths or dest in external, f'broken link in {relative_file}: {target} -> {dest}')
        count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', type=Path, help='Explicit pinned-path fallback for a partial checkout only.')
    parser.add_argument('--write', action='store_true', help='Render status and catalogue before checking.')
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    require(__debug__, 'do not disable assertion/debug checking')
    plan = json.loads((UNIT / PLAN).read_text())
    inv_path = args.snapshot if args.snapshot else UNIT / INVENTORY
    inventory = json.loads(inv_path.read_text())
    require(inventory['baseline'] == plan['baseline'], 'plan/inventory baseline mismatch')
    archived = set(inventory['paths'])
    require(len(archived) == len(inventory['paths']), 'duplicate archived path')
    require(all(relative(p) and not p.startswith('../') for p in archived), 'invalid archived path')
    for key, count in inventory['counts'].items():
        actual = sum((p.split('/')[0] if '/' in p else 'root') == key for p in archived)
        require(actual == count, 'baseline category count mismatch')
    managed = set(plan['managed_files'])
    require(len(managed) == len(plan['managed_files']), 'duplicate managed path')
    require(all(relative(p) and not p.startswith('../') for p in managed), 'invalid managed path')
    external = set(inventory['external_paths'])
    local = {p.relative_to(UNIT).as_posix() for p in UNIT.rglob('*') if p.is_file()
             and '__pycache__' not in p.parts and p.suffix != '.pyc'}
    if not args.snapshot:
        require(archived <= local, f'full-checkout mode: {len(archived - local)} archived files absent; do not silently use snapshot mode')
        require(all((UNIT / p).is_file() for p in external), 'missing predecessor path in full checkout')
    must_exist = managed - GENERATED
    require(must_exist <= local, f'missing current material: {sorted(must_exist-local)}')
    paths = archived | managed | local
    stats = validate(plan, paths, external)
    negative = rejection_tests(plan, paths, external)
    rendered = {'output/status.md': status_text(plan), 'CATALOG.md': catalogue_text(plan, inventory, paths)}
    for path, text in rendered.items():
        if args.write:
            (UNIT / path).write_text(text)
        else:
            require((UNIT / path).is_file() and (UNIT / path).read_text() == text,
                    f'generated file drift: {path}; run --write and review')
    checked_links = 0
    checked_docs = 0
    # Only current managed Markdown, not unmaterialized historical document bodies.
    for path in sorted(managed):
        if path.endswith('.md'):
            checked_links += validate_links(path, (UNIT / path).read_text(), paths, external)
            checked_docs += 1
    require(archived <= paths, 'archive not covered')
    report = {
        'all_metadata_checks_passed': True, 'baseline': plan['baseline'],
        'mode': 'explicit_snapshot' if args.snapshot else 'full_checkout',
        'baseline_archive_files': len(archived), 'indexed_files': len(paths),
        'materialized_baseline_files': len(archived & local),
        'unmaterialized_baseline_files_checked_by_path_only': len(archived-local),
        'managed_markdown_bodies_checked': checked_docs,
        'local_links_checked': checked_links, 'registry': stats,
        'negative_controls_rejected': negative,
        'generated_hashes': {p: hashlib.sha256(text.encode()).hexdigest() for p, text in rendered.items()},
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Declared metadata, current managed links and generated-file consistency only. No proof verification, all-history byte audit or completeness of declared dependencies is claimed.',
    }
    text = json.dumps(report, indent=2, sort_keys=True) + '\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError) as exc:
        print(f'CONSISTENCY FAILURE: {exc}', file=sys.stderr)
        raise SystemExit(1)
