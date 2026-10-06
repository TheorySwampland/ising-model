"""Exact finite checks for native parity saturation, using rational spin sums.

Run: uv run --offline python checks/check_native_parity_saturation.py
No truncated currents, numerical tolerances, network access or third-party packages.
The tests do not establish any growing-scale critical estimate.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path


def need(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def submasks(mask: int):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


def components(n: int, edges: list[tuple[int, int]], occupied: int) -> tuple[int, ...]:
    parent = list(range(n))
    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for j, (a, b) in enumerate(edges):
        if occupied >> j & 1:
            parent[root(a)] = root(b)
    groups: dict[int, int] = defaultdict(int)
    for a in range(n):
        groups[root(a)] |= 1 << a
    return tuple(sorted(groups.values()))


def sat(blocks: tuple[int, ...], selected: int) -> int:
    out = 0
    for block in blocks:
        if block & selected:
            out |= block
    return out


def spin_moments(n, edges, t, w, deleted=0):
    vertices = [a for a in range(n) if not deleted >> a & 1]
    z = v = fourth = F(0)
    for values in itertools.product((-1, 1), repeat=len(vertices)):
        sigma = dict(zip(vertices, values))
        weight = F(1)
        for j, (a, b) in enumerate(edges):
            if a in sigma and b in sigma:
                weight *= 1 + t[j] * sigma[a] * sigma[b]
        magnetization = sum((w[a] * sigma[a] for a in vertices), F(0))
        z += weight
        v += weight * magnetization**2
        fourth += weight * magnetization**4
    return v / z, fourth / z


def parity_laws(n, edges, t, w, v):
    rows = []
    even_z = F(0)
    for mask in range(1 << len(edges)):
        boundary = 0
        weight = F(1)
        for j, (a, b) in enumerate(edges):
            if mask >> j & 1:
                boundary ^= (1 << a) | (1 << b)
                weight *= t[j]
        blocks = components(n, edges, mask)
        rows.append((boundary, weight, blocks))
        if not boundary:
            even_z += weight
    even = [(weight / even_z, blocks) for boundary, weight, blocks in rows if not boundary]
    native: dict[int, F] = defaultdict(F)
    for boundary, weight, blocks in rows:
        if not boundary:
            for a in range(n):
                # The marked vertex survives cancellation of repeated sources.
                native[next(b for b in blocks if b >> a & 1)] += w[a]**2 * weight
        elif boundary.bit_count() == 2:
            a, b = [a for a in range(n) if boundary >> a & 1]
            native[next(c for c in blocks if c >> a & 1)] += 2 * w[a] * w[b] * weight
    native = {c: mass / (even_z * v) for c, mass in native.items() if mass}
    need(sum(native.values()) == 1, 'native source normalization')
    need(sum(mass for mass, _ in even) == 1, 'even normalization')
    return even, native


def check_model(name, n, edges, t, w):
    v, fourth = spin_moments(n, edges, t, w)
    need(v > 0, 'nonzero source variance')
    delta = (3 * v**2 - fourth) / (2 * v**2)
    need(0 < delta <= 1, 'finite fourth defect range')
    even, native = parity_laws(n, edges, t, w, v)
    all_vertices = (1 << n) - 1
    loss = [(v - spin_moments(n, edges, t, w, deleted)[0]) / v
            for deleted in range(1 << n)]
    need(all(0 <= value <= 1 for value in loss), 'deletion loss range')
    averaged = [sum((mass * loss[sat(blocks, a)] for mass, blocks in even), F(0))
                for a in range(1 << n)]
    for a in range(1 << n):
        hit = sum((mass for c, mass in native.items() if c & a), F(0))
        need(averaged[a] == hit, f'{name}: vacancy/coverage identity at {a}')

    differences = 0
    for base in range(1 << n):
        for marks in submasks(all_vertices ^ base):
            if not marks:
                continue
            alternating = sum(((-1)**(sub.bit_count()+1) * averaged[base | sub]
                               for sub in submasks(marks)), F(0))
            target = sum((mass for c, mass in native.items()
                          if not c & base and c & marks == marks), F(0))
            need(alternating == target >= 0, f'{name}: complete alternation')
            differences += 1

    r = {c: sum((mass for d, mass in native.items() if c & d), F(0)) for c in native}
    theta = sum((native[c] * r[c] for c in native), F(0))
    need(F(2, 3) * delta <= theta <= delta, f'{name}: native pairing bracket')
    second = sum((native[c] * r[c]**2 for c in native), F(0))
    union_law = {0: F(1)}
    levels = []
    for k in range(1, 5):
        following: dict[int, F] = defaultdict(F)
        for a, probability in union_law.items():
            for c, mass in native.items():
                following[a | c] += probability * mass
        union_law = dict(following)
        direct = sum((mass * averaged[a] for a, mass in union_law.items()), F(0))
        transform = sum((native[c] * (1 - (1-r[c])**k) for c in native), F(0))
        need(direct == transform, f'{name}: shared-background union identity k={k}')
        need(theta <= direct <= 1 - (1-theta)**k <= 1 - (1-delta)**k <= k*delta,
             f'{name}: original-defect budget k={k}')
        lower = k*theta**2 / (theta + (k-1)*second)
        need(lower <= direct, f'{name}: heterogeneity bound k={k}')
        levels.append(str(direct))
    return {
        'name': name, 'vertices': n, 'edges': len(edges), 'variance': str(v),
        'delta': str(delta), 'native_intersection': str(theta),
        'deterministic_sets': 1 << n, 'complete_alternation_checks': differences,
        'iid_union_levels': levels,
    }, (loss, averaged, even, native)


def run():
    models = [
        ('isolated', 1, [], [], [F(1)]),
        ('edge', 2, [(0,1)], [F(1,2)], [F(1), F(1)]),
        ('path_weighted', 4, [(0,1),(1,2),(2,3)], [F(1,3),F(1,2),F(2,3)], [F(1),F(0),F(2),F(1)]),
        ('square_opposite', 4, [(0,1),(1,2),(2,3),(3,0)], [F(1,2)]*4, [F(1),F(0),F(1),F(0)]),
        ('square_weighted', 4, [(0,1),(1,2),(2,3),(3,0)], [F(1,3),F(1,2),F(2,3),F(1,4)], [F(1),F(2),F(1,2),F(0)]),
        ('two_cycles', 5, [(0,1),(1,2),(2,3),(3,0),(1,4),(4,3)], [F(1,2)]*6, [F(1),F(0),F(2),F(0),F(1)]),
        ('disconnected_zero_edge', 4, [(0,1),(1,2),(2,3)], [F(1,2),F(0),F(1,3)], [F(1),F(1),F(2),F(0)]),
    ]
    results = []
    controls = {}
    for model in models:
        row, auxiliary = check_model(*model)
        results.append(row)
        if model[0] == 'square_opposite':
            loss, averaged, even, native = auxiliary
            a, b = 1 << 1, 1 << 3
            raw_gap = loss[a] + loss[b] - loss[a | b]
            averaged_gap = averaged[a] + averaged[b] - averaged[a | b]
            need(raw_gap == -F(1,50), 'raw submodularity counterexample')
            need(averaged_gap == F(1,25), 'restored averaged submodularity')
            actual = naive = F(0)
            for mass, blocks in even:
                chosen = a if len(blocks) == 1 else 0
                actual += mass * loss[sat(blocks, chosen)]
                naive += mass * sum((p for c,p in native.items() if c & chosen), F(0))
            need(actual != naive, 'reject even-background-adaptive choice')
            controls = {'raw_submodularity_gap': str(raw_gap),
                        'saturated_submodularity_gap': str(averaged_gap),
                        'adaptive_actual_loss': str(actual), 'adaptive_naive_hit': str(naive)}
    return {
        'result': 'passed', 'arithmetic': 'fractions.Fraction; exhaustive untruncated parity and spin sums',
        'models': results, 'negative_controls': controls,
        'total_deterministic_sets': sum(r['deterministic_sets'] for r in results),
        'total_complete_alternation_checks': sum(r['complete_alternation_checks'] for r in results),
        'total_iid_union_levels': sum(len(r['iid_union_levels']) for r in results),
        'limits': 'Finite regressions only. No proof-assistant, independent-agent, full-unit consistency or critical scaling certification.'
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    result = run()
    result['checker_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    rendered = json.dumps(result, indent=2) + '\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(rendered)
    print(rendered, end='')
