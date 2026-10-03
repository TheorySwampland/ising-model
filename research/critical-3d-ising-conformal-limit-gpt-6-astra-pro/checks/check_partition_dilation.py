"""Exact checks of the partition dilation and balanced-square comparison.

Run: uv run --offline python checks/check_partition_dilation.py
Uses only the standard library and the separately checked terminal helper.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path
import check_terminal_compression as h

EDGES = [(0, 1), (1, 2), (2, 3), (3, 0)]


def product(values):
    result = Q(1)
    for x in values:
        result *= x
    return result


def square_partition(t: list[Q]):
    """Signed in general; positive precisely under the stated balance inequalities."""
    cycle = product(t)
    ans = {}
    for mask in range(16):
        k = mask.bit_count()
        if k > 2:
            continue
        inside = product(t[j] for j in range(4) if mask >> j & 1)
        outside = product(1-t[j]**2 for j in range(4) if not mask >> j & 1)
        if k == 0:
            p = outside/(1+cycle)**2
        elif k == 1:
            p = (inside**2-cycle)*outside/(1+cycle)**3
        else:
            p = (inside**2+cycle)*outside/(1+cycle)**3
        cs = h.component_labels(4, EDGES, mask)
        ans[cs] = ans.get(cs, Q(0))+p
    ans[(0, 0, 0, 0)] = (cycle*sum((a*a for a in t), Q(0))
        +sum((product(t[j] for j in range(4) if j != i)**2 for i in range(4)), Q(0)))/(1+cycle)**3
    assert sum(ans.values(), Q(0)) == 1
    balanced = all(a*a >= cycle for a in t)
    assert all(p >= 0 for p in ans.values()) == balanced
    return ans


def admissible(mask: int, cs: tuple[int, ...]) -> bool:
    parity = {}
    for i, c in enumerate(cs):
        parity[c] = parity.get(c, 0) ^ ((mask >> i) & 1)
    return not any(parity.values())


def spin_character(x, mask):
    value = 1
    for i in range(len(x)):
        if mask >> i & 1:
            value *= x[i]
    return value


def moment_table(mu):
    n = len(next(iter(mu)))
    return {a: sum((p*spin_character(x, a) for x, p in mu.items()), Q(0)) for a in range(1 << n)}


def color_atom(mu, u, v):
    """Original THREE independent replicas, enumerating the first replica."""
    return sum((p*mu[tuple(a*b for a, b in zip(x, u))]*mu[tuple(a*b for a, b in zip(x, v))]
                for x, p in mu.items()), Q(0))


def coloring_atom(parts, u, v):
    ans = Q(0)
    for cs, q in parts.items():
        colors = {}
        for i, c in enumerate(cs):
            uv = u[i], v[i]
            if c in colors and colors[c] != uv:
                break
            colors[c] = uv
        else:
            ans += q/Q(4)**len(set(cs))
    return ans


def psd_exact(matrix):
    """Rational Schur complements; zero pivots must have an exactly zero row."""
    a = [list(row) for row in matrix]
    positive_pivots = 0
    while a:
        assert all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))
        pivot = a[0][0]
        assert pivot >= 0
        if not pivot:
            assert all(x == 0 for x in a[0])
            a = [row[1:] for row in a[1:]]
        else:
            positive_pivots += 1
            a = [[a[i][j]-a[i][0]*a[0][j]/pivot for j in range(1, len(a))] for i in range(1, len(a))]
    return positive_pivots


def whole_target_kernel(mu, parts, probabilities):
    """All target functions at once on the eight-state global-sign quotient."""
    xs = [x for x in mu if x[0] == 1]
    noise = {x: 2*mu[x] for x in xs}
    p = list(probabilities)
    assert len(p) == 8 and sum(p, Q(0)) == 1 and min(p) > 0
    t = [[noise[tuple(a*b for a, b in zip(x, y))] for y in xs] for x in xs]
    py = [sum((p[i]*t[i][j] for i in range(8)), Q(0)) for j in range(8)]
    jmat = [[sum((t[i][y]*t[j][y]/py[y] for y in range(8)), Q(0)) for j in range(8)] for i in range(8)]
    kmat = [[Q(0)]*8 for _ in range(8)]
    for cs, q in parts.items():
        groups = {}
        for c in set(cs):
            group = [i for i in range(4) if cs[i] == c]
            groups[c] = [(group[0], v) for v in group[1:]]
        pairs = [pair for group in groups.values() for pair in group]
        classes = {}
        for i, x in enumerate(xs):
            classes.setdefault(tuple(x[u]*x[v] for u, v in pairs), []).append(i)
        for group in classes.values():
            mass = sum((p[i] for i in group), Q(0))
            for i in group:
                for j in group:
                    kmat[i][j] += q/mass
    difference = [[kmat[i][j]-jmat[i][j] for j in range(8)] for i in range(8)]
    assert all(sum((difference[i][j]*p[j] for j in range(8)), Q(0)) == 0 for i in range(8))
    return psd_exact(difference)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    parameters = [[Q(1, 10)]*4, [Q(1, 3)]*4, [Q(1, 2)]*4, [Q(9, 10)]*4,
                  [Q(3, 10), Q(2, 5), Q(1, 2), Q(3, 5)],
                  [Q(1, 8), Q(1, 2), Q(1, 2), Q(1, 2)],
                  [Q(0), Q(1, 3), Q(1, 2), Q(3, 4)]]
    third_checks = atom_checks = psd_checks = mask_checks = 0
    even = [a for a in range(16) if a.bit_count() % 2 == 0]
    for t in parameters:
        mu = h.ising(4, EDGES, t)
        parts = square_partition(t)
        tau = moment_table(mu)
        for a in even:
            for b in even:
                value = sum((q for cs, q in parts.items() if admissible(a, cs) and admissible(b, cs)), Q(0))
                assert value == tau[a]*tau[b]*tau[a ^ b]
                third_checks += 1
        for u in h.states(4):
            for v in h.states(4):
                assert color_atom(mu, u, v) == coloring_atom(parts, u, v)
                atom_checks += 1
        for p in ([Q(1, 8)]*8, [Q(i, 36) for i in range(1, 9)],
                  [Q(v, 51) for v in (1, 3, 17, 2, 4, 11, 8, 5)]):
            whole_target_kernel(mu, parts, p)
            psd_checks += 1
        for bits in itertools.product((False, True), repeat=4):
            S = tuple(i for i, bit in enumerate(bits) if bit)
            prior = {x: Q(i+1, 136) for i, x in enumerate(mu)}
            H = {x: Q(3*x[0]-2*x[1]*x[3]+x[0]*x[2]*x[3]) for x in mu}
            inp = h.marginal(prior, H, S)
            nt = {x: p for x, (p, f) in h.marginal(mu, H, S).items()}
            J = h.overlap_info(inp, nt)
            K = sum((q*h.parity_information(inp, S, cs) for cs, q in parts.items()), Q(0))
            assert J <= K
            mask_checks += 1
    # A weak edge makes one uniquely determined four-color partition weight negative.
    bad_t = [Q(1, 16), Q(1, 2), Q(1, 2), Q(1, 2)]
    signed_parts = square_partition(bad_t)
    bad_key = h.component_labels(4, EDGES, 1)
    assert signed_parts[bad_key] < 0
    mu = h.ising(4, EDGES, bad_t)
    for u in h.states(4):
        for v in h.states(4):
            assert color_atom(mu, u, v) == coloring_atom(signed_parts, u, v)
            atom_checks += 1
    # Glue two full four-terminal squares at one articulation; no terminal is discarded.
    es = EDGES+[(3, 4), (4, 5), (5, 6), (6, 3)]
    mu = h.ising(7, es, [Q(1, 3)]*4+[Q(1, 2)]*4)
    parts_left, parts_right = square_partition([Q(1, 3)]*4), square_partition([Q(1, 2)]*4)
    glued = {}
    for left, q in parts_left.items():
        for right, r in parts_right.items():
            pairs = []
            for cs, labels in ((left, (0, 1, 2, 3)), (right, (3, 4, 5, 6))):
                for c in set(cs):
                    group = [labels[i] for i in range(4) if cs[i] == c]
                    pairs.extend((group[0], x) for x in group[1:])
            key = h.component_labels(7, pairs, (1 << len(pairs))-1)
            glued[key] = glued.get(key, Q(0))+q*r
    assert sum(glued.values(), Q(0)) == 1
    tau = moment_table(mu)
    ev = [a for a in range(128) if a.bit_count() % 2 == 0]
    glued_moments = 0
    for i, a in enumerate(ev):
        for b in (0, a, ev[(13*i+7) % len(ev)], ev[(19*i+11) % len(ev)]):
            value = sum((q for cs, q in glued.items() if admissible(a, cs) and admissible(b, cs)), Q(0))
            assert value == tau[a]*tau[b]*tau[a ^ b]
            glued_moments += 1
    # Original three-replica color probabilities, not a product of reused moment formulas.
    xs = list(mu)
    for i in range(32):
        u, v = xs[(7*i+3) % 128], xs[(13*i+9) % 128]
        assert color_atom(mu, u, v) == coloring_atom(glued, u, v)
    S = (0, 1, 2, 3, 4, 5, 6)
    for w in ([Q(1)]*7, [Q(1), Q(-2), Q(0), Q(3), Q(1), Q(0), Q(-1)]):
        H = {x: sum((a*b for a, b in zip(w, x)), Q(0))**2 for x in mu}
        inp = h.marginal(mu, H, S)
        J = h.overlap_info(inp, mu)
        K = sum((q*h.parity_information(inp, S, cs) for cs, q in glued.items()), Q(0))
        assert J <= K
    report = {'arithmetic': 'exact Fraction enumeration and rational PSD Schur complements',
              'balanced_square_parameter_sets': len(parameters),
              'square_third_moment_identities': third_checks,
              'square_three_replica_color_atom_identities': atom_checks,
              'whole_target_space_psd_certificates': psd_checks,
              'arbitrary_prior_partial_mask_comparisons': mask_checks,
              'unbalanced_square': {'t': [str(a) for a in bad_t],
                                    'partition': list(bad_key), 'negative_weight': str(signed_parts[bad_key]),
                                    'scope': 'Rules out a positive four-color partition representation, not the CFT target.'},
              'full_two_square_gluing': {'partitions': len(glued), 'third_moment_identities': glued_moments,
                                        'three_replica_color_atoms': 32, 'full_mask_information_comparisons': 2},
              'all_checks_passed': True,
              'scope': 'Regression and finite PSD certificates; universal inequalities have a written isometric-dilation proof.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'helper_sha256': hashlib.sha256(Path(h.__file__).read_bytes()).hexdigest()}
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
