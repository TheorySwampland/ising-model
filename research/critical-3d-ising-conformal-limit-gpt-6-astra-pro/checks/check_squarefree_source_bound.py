"""Exact finite checks for the complete square-free source bound.

Run with uv run --offline python checks/check_squarefree_source_bound.py.
All universal and asymptotic conclusions require the accompanying written proof.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path


def signs(n):
    return itertools.product((-1, 1), repeat=n)


def submasks(mask):
    s = mask
    while True:
        yield s
        if s == 0:
            break
        s = (s - 1) & mask


def monomial(x, mask):
    value = 1
    for i, xi in enumerate(x):
        if mask >> i & 1:
            value *= xi
    return value


def prod(xs):
    result = Q(1)
    for x in xs:
        result *= x
    return result


def add(table, x, p, h):
    p0, h0 = table.get(x, (Q(0), Q(0)))
    table[x] = (p0 + p, h0 + h)


def moments(table):
    n = len(next(iter(table)))
    return ([sum((p * monomial(x, a) for x, (p, h) in table.items()), Q(0)) for a in range(1 << n)],
            [sum((h * monomial(x, a) for x, (p, h) in table.items()), Q(0)) for a in range(1 << n)])


def mixed_cumulants(m, d):
    assert m[0] == 1 and d[0] == 0
    gamma = [Q(0)] * len(m)
    for a in sorted(range(1, len(m)), key=int.bit_count):
        gamma[a] = d[a] - sum((gamma[b] * m[a ^ b] for b in submasks(a) if b not in (0, a)), Q(0))
    return gamma


def partitions(labels):
    if not labels:
        yield []
        return
    first, *rest = labels
    for part in partitions(rest):
        yield [[first]] + part
        for j in range(len(part)):
            yield part[:j] + [[first] + part[j]] + part[j + 1:]


def cumulant_by_partitions(mask, m, d):
    labels = [-1] + [i for i in range(len(m).bit_length() - 1) if mask >> i & 1]
    result = Q(0)
    for part in partitions(labels):
        value = Q((-1) ** (len(part) - 1) * math.factorial(len(part) - 1))
        for block in part:
            a = sum(1 << i for i in block if i >= 0)
            value *= d[a] if -1 in block else m[a]
        result += value
    return result


def bsc(table, theta):
    answer = {}
    for x, (p, h) in table.items():
        for y in signs(len(theta)):
            k = prod((1 + t * xi * yi) / 2 for t, xi, yi in zip(theta, x, y))
            add(answer, y, p * k, h * k)
    return answer


def information(table):
    mean = sum((h for p, h in table.values()), Q(0))
    return sum((h * h / p for p, h in table.values() if p), Q(0)) - mean * mean


def psd(matrix):
    a = [list(row) for row in matrix]
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        if any(a[i][i] == 0 and any(a[i]) for i in range(len(a))):
            return False
        k = next((i for i in range(len(a)) if a[i][i]), None)
        if k is None:
            return True
        rem = [i for i in range(len(a)) if i != k]
        a = [[a[i][j] - a[i][k] * a[k][j] / a[k][k] for j in rem] for i in rem]
    return True


def solve(a, b):
    a = [list(row) + [bi] for row, bi in zip(a, b)]
    for j in range(len(b)):
        k = next(k for k in range(j, len(b)) if a[k][j])
        a[k], a[j] = a[j], a[k]
        z = a[j][j]
        a[j] = [x / z for x in a[j]]
        for i in range(len(b)):
            if i != j:
                z = a[i][j]
                a[i] = [x - z * y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def majorant(table, theta):
    m, d = moments(table)
    gamma = mixed_cumulants(m, d)
    q = [t * t for t in theta]
    value = sum((gamma[a] ** 2 * prod(q[i] / (1 - q[i]) for i in range(len(q)) if a >> i & 1)
                 for a in range(1, len(m))), Q(0))
    return value, gamma


def check_table(table, theta, check_gram=True):
    n = len(theta)
    m, d = moments(table)
    gamma = mixed_cumulants(m, d)
    for a in range(1, 1 << n):
        assert gamma[a] == cumulant_by_partitions(a, m, d)
    out = bsc(table, theta)
    bound, _ = majorant(table, theta)
    assert 0 <= information(out) <= bound
    mu, bu = moments(out)
    th = [prod(theta[i] for i in range(n) if a >> i & 1) for a in range(1 << n)]
    assert mu == [th[a] * m[a] for a in range(1 << n)]
    assert bu == [th[a] * d[a] for a in range(1 << n)]
    fam = list(range(1, 1 << n))
    W = [[th[a ^ t] * m[a ^ t] if (t & a) == t else Q(0) for a in fam] for t in fam]
    b = [th[t] * gamma[t] for t in fam]
    assert [sum((b[i] * W[i][j] for i in range(len(fam))), Q(0)) for j in range(len(fam))] == bu[1:]
    if check_gram:
        v = [prod(1 - theta[i] ** 2 for i in range(n) if t >> i & 1) for t in fam]
        gram = [[mu[a ^ b] - mu[a] * mu[b] for b in fam] for a in fam]
        lower = [[sum((v[k] * W[k][i] * W[k][j] for k in range(len(fam))), Q(0))
                  for j in range(len(fam))] for i in range(len(fam))]
        assert psd([[gram[i][j] - lower[i][j] for j in range(len(fam))] for i in range(len(fam))])
        coef = solve(gram, bu[1:])
        assert sum((x * y for x, y in zip(bu[1:], coef)), Q(0)) == information(out)
    return (1 << n) - 1, information(out), bound


def spin_atoms(n, edges, weights):
    rows = []
    for x in signs(n):
        p = prod(1 + t * x[i] * x[j] for i, j, t in edges)
        M = sum((w * xi for w, xi in zip(weights, x)), Q(0))
        rows.append((x, p, M))
    z = sum((p for x, p, M in rows), Q(0))
    return [(x, p / z, M) for x, p, M in rows]


def replica_tables(atoms, observed):
    V = sum((p * M * M for x, p, M in atoms), Q(0))
    even, odd = {}, {}
    for x, p, M in atoms:
        for z, r, M2 in atoms:
            y = tuple(x[i] * z[i] for i in observed)
            add(even, y, p * r, p * r * (M * M - V))
            add(odd, y, p * r, p * r * M * M2)
    return even, odd


def cases():
    return [
        (1, [], [Q(1)], [0]),
        (2, [(0, 1, Q(1, 2))], [Q(1), Q(1)], [0, 1]),
        (3, [(0, 1, Q(1, 3)), (1, 2, Q(2, 3))], [Q(1), Q(2), Q(0)], [0, 1, 2]),
        (4, [(0, j, Q(1, 2)) for j in (1, 2, 3)], [Q(1), Q(1), Q(0), Q(0)], [1, 2, 3]),
        (4, [(i, j, Q(1, 3)) for i, j in [(0, 1), (1, 2), (2, 3), (3, 0)]], [Q(1)] * 4, [0, 1, 2, 3]),
        (6, [(i, j, Q(1, 3)) for i, j in [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 5), (5, 3)]],
         [Q(1), Q(0), Q(2), Q(0), Q(1), Q(0)], [0, 2, 3, 5]),
        (4, [(0, 1, Q(1, 2)), (2, 3, Q(2, 3))], [Q(1), Q(1), Q(0), Q(0)], [0, 1, 2, 3]),
        (5, [(0, 1, Q(0)), (1, 2, Q(1, 2)), (2, 3, Q(1, 3)), (3, 4, Q(2, 3))],
         [Q(2), Q(1), Q(0), Q(1), Q(0)], [0, 1, 2, 3, 4]),
    ]


def rademacher_cumulants(n):
    kappa = [Q(0)] * (n + 1)
    for j in range(2, n + 1, 2):
        kappa[j] = 1 - sum((Q(math.comb(j - 1, k - 1)) * kappa[k] for k in range(2, j, 2)), Q(0))
    return kappa


def star_input(m, t):
    b, d = t * t, 2 * t * (1 - t * t)
    table = {}
    for z in signs(m):
        p = prod((1 + b * zi) / 2 for zi in z)
        H = d * (z[0] - b) / (1 - b * b)
        for root in (-1, 1):
            add(table, tuple(root * zi for zi in z), p / 2, p * H / 2)
    return table


def star_count_information(m, t, theta):
    b, d = t * t, 2 * t * (1 - t * t)
    answer = Q(0)
    for k in range(m):
        mult = math.comb(m - 1, k)
        plus = ((1 + theta * b) / 2) ** k * ((1 - theta * b) / 2) ** (m - 1 - k)
        minus = ((1 - theta * b) / 2) ** k * ((1 + theta * b) / 2) ** (m - 1 - k)
        for y in (-1, 1):
            p = Q(mult, 4) * ((1 + theta * b * y) * plus + (1 - theta * b * y) * minus)
            mass = Q(mult, 4) * d * theta * y * (plus - minus)
            answer += mass * mass / p
    return answer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    counted = 0
    examples = []
    for n, edges, w, observed in cases():
        table, _ = replica_tables(spin_atoms(n, edges, w), observed)
        for mode in (0, 1):
            theta = [Q(1, 3) if mode == 0 else (Q(0), Q(1, 2), Q(2, 3))[i % 3] for i in range(len(observed))]
            c, info, bound = check_table(table, theta)
            counted += c
            examples.append({'n_observed': len(observed), 'information': str(info), 'majorant': str(bound)})
    # Deliberately biased non-Ising priors with signed, not necessarily even, targets.
    for n in range(1, 5):
        atoms = list(signs(n))
        weights = [Q(1 + (i * 7) % 11) for i in range(len(atoms))]
        z = sum(weights)
        target = [Q((i * 5) % 13 - 6) for i in range(len(atoms))]
        mean = sum((p * h for p, h in zip(weights, target)), Q(0)) / z
        table = {x: (p / z, p * (h - mean) / z) for x, p, h in zip(atoms, weights, target)}
        c, _, _ = check_table(table, [Q(1, 3)] * n)
        counted += c
    # Independent spectators must cancel in the mixed cumulants and in actual information.
    spectator_values = []
    for m in (1, 2, 3):
        n = 2 * m
        table, _ = replica_tables(spin_atoms(n, [(2*j, 2*j+1, Q(1, 2)) for j in range(m)],
                                           [Q(1), Q(1)] + [Q(0)] * (n - 2)), list(range(n)))
        bound, gamma = majorant(table, [Q(1, 3)] * n)
        assert all(value == 0 for a, value in enumerate(gamma) if a & ~3)
        spectator_values.append((information(bsc(table, [Q(1, 3)] * n)), bound))
    assert spectator_values[0] == spectator_values[1] == spectator_values[2]
    star_checks = 0
    for m in range(2, 6):
        table = star_input(m, Q(1, 2))
        direct, _ = replica_tables(spin_atoms(m + 1, [(0, i, Q(1, 2)) for i in range(1, m + 1)],
                                            [Q(1), Q(1)] + [Q(0)] * (m - 1)), list(range(1, m + 1)))
        assert direct == table
        _, gamma = majorant(table, [Q(1, 3)] * m)
        rad = rademacher_cumulants(m)
        for mask in range(1, 1 << m):
            k = mask.bit_count()
            wanted = Q(3, 4) * Q(1, 4) ** (k - 1) * rad[k] if mask & 1 else Q(0)
            assert gamma[mask] == wanted
            star_checks += 1
        assert star_count_information(m, Q(1, 2), Q(1, 3)) == information(bsc(table, [Q(1, 3)] * m))
    big_star = []
    for k in (2, 3, 4):
        m, theta = 16*k*k-15, Q(1, 2*k)
        q, b, d = theta*theta, Q(1, 4), Q(3, 4)
        B = 1 + (m-1)*b*b
        assert q*B == Q(1, 4)
        ell = m-1
        gamma = d*b**(ell-1)*rademacher_cumulants(ell)[ell]
        one_term = (q/(1-q))**ell*gamma*gamma
        info = star_count_information(m, Q(1, 2), theta)
        upper = d*d*q*q*(m-1)*b*b/(1-q*b*b)
        assert 0 <= info <= upper
        if k == 4:
            assert one_term > 10**50 and upper < Q(1, 400)
        big_star.append({'leaves': m, 'q': str(q), 'qB': str(q*B), 'subset_size': ell,
                         'one_term_exceeds_10_pow_50': one_term > 10**50,
                         'information_upper': str(upper),
                         'information_between_millionths': [int(info*10**6), int(info*10**6)+1]})
    report = {
        'arithmetic': 'fractions.Fraction; original spin-pair tables and independent subset/noise calculations',
        'ising_model_channel_cases': len(examples), 'non_Ising_cases': 4,
        'partition_vs_triangular_cumulant_checks': counted,
        'complete_Gram_PSD_and_inverse_checks': len(examples)+4,
        'spectator_components_checked': 3,
        'spectator_information': str(spectator_values[0][0]), 'spectator_majorant': str(spectator_values[0][1]),
        'small_star_replica_and_count_identities': 4, 'distinct_star_cumulant_checks': star_checks,
        'large_star_certificates': big_star,
        'examples': examples, 'all_checks_passed': True,
        'scope': 'Finite exact regression tests; all-size proofs and failure of uniform cumulant summation are in the note. No critical Ising limit or full information bound is certified.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2) + '\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
