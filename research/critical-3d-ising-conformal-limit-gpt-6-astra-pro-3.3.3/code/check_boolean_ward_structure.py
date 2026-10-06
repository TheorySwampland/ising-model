"""Exact finite checks for the normalized contact score and Boolean Ward algebra.

Uses Fraction only. The star check takes exp(beta)=2. The four-cycle check
tests every Walsh basis function, hence every function on that spin space.
These finite checks do not verify any scaling-limit or white-noise theorem.
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import json
from pathlib import Path


def monomial(spins, subset):
    out = 1
    for j in subset:
        out *= spins[j]
    return out


def translate_key(points):
    points = sorted(points)
    origin = points[0]
    return tuple(tuple(x[k] - origin[k] for k in range(3)) for x in points)


def check_star():
    coords = [(0, 0, 0), (1, 0, 0), (-1, 0, 0),
              (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    index = {x: j for j, x in enumerate(coords)}
    states = list(product((-1, 1), repeat=7))
    subsets = [tuple(j for j in range(7) if mask >> j & 1)
               for mask in range(128)]
    c, s = Q(17, 8), Q(15, 8)
    coeff = c * c * s * s / 2
    values = [[] for _ in range(3)]
    conditional_checks = 0
    for sigma in states:
        h = sum(sigma[1:])
        ratio = Q(2) ** (-2 * sigma[0] * h)
        r = sigma[0] * (1 + ratio) / 2
        for i in range(3):
            p, m = 1 + 2 * i, 2 + 2 * i
            transverse = [j for j in range(1, 7) if j not in (p, m)]
            value = r * (sigma[p] - sigma[m])
            prod_value = Q(1)
            for j in transverse:
                prod_value *= c - s * sigma[0] * sigma[j]
            simplified = sigma[0] * (sigma[p] - sigma[m]) * (1 + prod_value) / 2
            assert value == simplified
            expanded = Q(0)
            for k in range(5):
                ek = sum(monomial(sigma, a) for a in combinations(transverse, k))
                expanded += (Q(1, 2) * sigma[0] * (sigma[p] - sigma[m])
                             * c ** (4 - k) * (-s * sigma[0]) ** k * ek)
            expanded += Q(1, 2) * sigma[0] * (sigma[p] - sigma[m])
            assert value == expanded
            values[i].append(value)
    for neighbors in product((-1, 1), repeat=6):
        h = sum(neighbors)
        weights = [Q(2) ** (-h), Q(2) ** h]
        z = sum(weights)
        er = ers = Q(0)
        for center, weight in zip((-1, 1), weights):
            r = center * (1 + Q(2) ** (-2 * center * h)) / 2
            er += weight * r / z
            ers += weight * r * center / z
        assert er == 0 and ers == 1
        conditional_checks += 1
    polynomials = []
    degree_counts = []
    for i in range(3):
        poly = {}
        for a in subsets:
            v = sum(value * monomial(sigma, a)
                    for value, sigma in zip(values[i], states)) / 128
            if v:
                poly[frozenset(coords[j] for j in a)] = v
        polynomials.append(poly)
        degree_counts.append(dict(sorted(Counter(map(len, poly)).items())))
        orbit_coeffs = defaultdict(Q)
        for support, v in poly.items():
            orbit_coeffs[translate_key(support)] += v
        for signs in product((-1, 1), repeat=3):
            support = frozenset([(0, 0, 0)] + [
                tuple(signs[k] if j == k else 0 for j in range(3))
                for k in range(3)])
            key = translate_key(support)
            assert poly[support] == coeff * signs[i]
            assert orbit_coeffs[key] == coeff * signs[i]
            assert sum(translate_key(a) == key for a in poly) == 1
        omitted_plus = frozenset(coords[j] for j in range(7) if j != 1 + 2 * i)
        assert poly[omitted_plus] == -(s ** 4) / 2
    polar_checks = 0
    for perm in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            def transform(x):
                y = [0, 0, 0]
                for j in range(3):
                    y[perm[j]] = signs[j] * x[j]
                return tuple(y)
            for i in range(3):
                moved = {frozenset(transform(x) for x in a): v
                         for a, v in polynomials[i].items()}
                target = {a: signs[i] * v for a, v in polynomials[perm[i]].items()}
                assert moved == target
                polar_checks += 1
    return {
        "spin_configurations": len(states),
        "conditional_center_identities": conditional_checks,
        "polar_component_checks": polar_checks,
        "nonzero_walsh_coefficients_by_degree": degree_counts,
        "protected_tetrahedral_coefficient": str(coeff),
        "protected_omitted_neighbor_coefficient": str(-(s ** 4) / 2),
        "all_star_orbit_coefficients_verified": True,
    }


def mm(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]


def check_commutator():
    n = 4
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    a = [[Q(0) for _ in range(n)] for _ in range(n)]
    b = [[Q(0) for _ in range(n)] for _ in range(n)]
    for i, d in enumerate((Q(1, 3), Q(-1, 5), Q(2, 7), Q(-2, 9))):
        a[i][i] = d
        b[i][i] = Q(i - 2, i + 3)
    for k, (i, j) in enumerate(edges):
        a[i][j], a[j][i] = Q(k + 1, k + 2), -Q(k + 1, k + 2)
        b[i][j], b[j][i] = Q(2 * k - 3, k + 4), -Q(2 * k - 3, k + 4)
    ba, ab = mm(b, a), mm(a, b)
    c = [[ba[i][j] - ab[i][j] for j in range(n)] for i in range(n)]
    states = list(product((-1, 1), repeat=n))
    lookup = {sigma: k for k, sigma in enumerate(states)}
    flips = []
    for sigma in states:
        row = []
        for i in range(n):
            changed = list(sigma)
            changed[i] *= -1
            row.append(lookup[tuple(changed)])
        flips.append(row)

    def action(matrix, f):
        out = []
        for k, sigma in enumerate(states):
            value = Q(0)
            for i in range(n):
                linear = sum(matrix[i][j] * sigma[j] for j in range(n))
                derivative = (f[k] - f[flips[k][i]]) / (2 * sigma[i])
                value += linear * derivative
            out.append(value)
        return out

    def error(f):
        out = []
        for k, sigma in enumerate(states):
            av = [sum(a[i][j] * sigma[j] for j in range(n)) for i in range(n)]
            bv = [sum(b[i][j] * sigma[j] for j in range(n)) for i in range(n)]
            value = Q(0)
            for x in range(n):
                for y in range(n):
                    if x == y:
                        continue
                    xy = flips[flips[k][x]][y]
                    mixed = (f[k] - f[flips[k][x]] - f[flips[k][y]] + f[xy])
                    mixed /= 4 * sigma[x] * sigma[y]
                    value -= 2 * sigma[x] * (av[x] * b[y][x] - bv[x] * a[y][x]) * mixed
            out.append(value)
        return out

    nonzero_error = False
    for mask in range(1 << n):
        support = [i for i in range(n) if mask >> i & 1]
        f = [Q(monomial(sigma, support)) for sigma in states]
        left_a, left_b = action(a, action(b, f)), action(b, action(a, f))
        baseline, remainder = action(c, f), error(f)
        assert all(x - y == z + r for x, y, z, r in zip(left_a, left_b, baseline, remainder))
        nonzero_error |= any(remainder)

    weights = [Q(2) ** sum(sigma[i] * sigma[j] for i, j in edges) for sigma in states]
    z = sum(weights)
    probabilities = [v / z for v in weights]

    def adjoint(matrix, f):
        out = [Q(0)] * len(states)
        for k in range(len(states)):
            unit = [Q(int(j == k)) for j in range(len(states))]
            values = action(matrix, unit)
            out[k] = sum(p * h * v for p, h, v in zip(probabilities, f, values)) / probabilities[k]
        return out

    wa, wb, wc = [adjoint(matrix, [Q(1)] * len(states)) for matrix in (a, b, c)]
    left_a, left_b = adjoint(b, wa), adjoint(a, wb)
    error_score = []
    for k in range(len(states)):
        unit = [Q(int(j == k)) for j in range(len(states))]
        error_score.append(sum(p * v for p, v in zip(probabilities, error(unit))) / probabilities[k])
    assert all(x - y == z + r for x, y, z, r in zip(left_a, left_b, wc, error_score))
    assert sum(p * v for p, v in zip(probabilities, wa)) == 0
    assert sum(p * v for p, v in zip(probabilities, wb)) == 0
    assert nonzero_error
    return {
        "vertices": n,
        "spin_configurations": len(states),
        "walsh_basis_functions": 1 << n,
        "all_commutator_entries_verified": True,
        "all_adjoint_score_entries_verified": True,
        "omitting_boolean_remainder_fails": nonzero_error,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"exact_fraction_arithmetic": True,
              "star": check_star(), "commutator": check_commutator()}
    serialized = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized)
    print(serialized, end="")


if __name__ == "__main__":
    main()
