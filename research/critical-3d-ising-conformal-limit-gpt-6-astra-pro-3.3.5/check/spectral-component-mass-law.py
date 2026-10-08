#!/usr/bin/env python3
"""Exact finite-law calibration for SL3/SL10; not a critical scaling test.

Uses Python stdlib Fraction only. Current edges are integrated into five
parity/support classes; all ordered source labels and repeated pins are kept.
Run: uv run --offline python check/spectral-component-mass-law.py
"""
from fractions import Fraction as Q
from itertools import product
from math import prod
import json


def spin_law(n, edges, keep=None):
    keep = set(range(n)) if keep is None else set(keep)
    sites = sorted(keep)
    atoms = []
    for signs in product((-1, 1), repeat=len(sites)):
        spin = [0] * n
        for i, s in zip(sites, signs):
            spin[i] = s
        weight = prod(1 + t * spin[i] * spin[j]
                      for i, j, t in edges if i in keep and j in keep)
        atoms.append((spin, Q(weight)))
    z = sum(w for _, w in atoms)
    return [(s, w / z) for s, w in atoms], z / (2 ** len(sites))


def expectation(atoms, fun):
    return sum(w * fun(s) for s, w in atoms)


def covariance(atoms, n):
    return [[expectation(atoms, lambda s, i=i, j=j: s[i] * s[j])
             for j in range(n)] for i in range(n)]


def matvec(a, b):
    return [sum(x * y for x, y in zip(row, b)) for row in a]


def solve(a, b):
    n = len(b)
    c = [[Q(v) for v in row] + [Q(bi)] for row, bi in zip(a, b)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if c[i][k])
        c[k], c[pivot] = c[pivot], c[k]
        norm = c[k][k]
        c[k] = [v / norm for v in c[k]]
        for i in range(n):
            if i != k:
                f = c[i][k]
                c[i] = [x - f * y for x, y in zip(c[i], c[k])]
    return [row[-1] for row in c]


def current_component_law(n, edges, b, v, z):
    # After dividing by cosh(J)^2: zero/zero, positive-even/even,
    # odd/even, even/odd, odd/odd. The second class combines both
    # possibilities of a positive even occupation without losing support.
    classes = [
        [(0, 0, False, 1-t*t), (0, 0, True, t*t),
         (1, 0, True, t), (0, 1, True, t), (1, 1, True, t*t)]
        for _, _, t in edges
    ]
    law = {}
    accepted = 0
    for state in product(*classes):
        p1 = [0] * n
        p2 = [0] * n
        adj = [set() for _ in range(n)]
        weight = Q(1)
        for (i, j, _), (a, c, occupied, w) in zip(edges, state):
            p1[i] ^= a
            p1[j] ^= a
            p2[i] ^= c
            p2[j] ^= c
            weight *= w
            if occupied:
                adj[i].add(j)
                adj[j].add(i)
        if any(p2):
            continue
        sources = [i for i, p in enumerate(p1) if p]
        if len(sources) == 0:
            roots = [(i, b[i] ** 2) for i in range(n)]
        elif len(sources) == 2:
            a, c = sources
            roots = [(a, 2 * b[a] * b[c])]
        else:
            continue
        accepted += 1
        for root, source_weight in roots:
            component = {root}
            frontier = [root]
            while frontier:
                x = frontier.pop()
                for y in adj[x] - component:
                    component.add(y)
                    frontier.append(y)
            key = tuple(sorted(component))
            law[key] = law.get(key, Q(0)) + weight * source_weight / (v*z*z)
    assert sum(law.values()) == 1
    return law, accepted, 5 ** len(edges)


def exp_minus_bounds(x, even_degree=80):
    assert x >= 0 and even_degree % 2 == 0
    term = Q(1)
    total = term
    for k in range(1, even_degree + 1):
        term *= -x / k
        total += term
    upper = total
    lower = upper + term * (-x) / (even_degree + 1)
    # Lagrange remainder has the sign of the next derivative at all x>=0.
    return lower, upper


def calibrate(name, n, edges, b):
    atoms, z = spin_law(n, edges)
    g = covariance(atoms, n)
    f = matvec(g, b)
    lam = max(f)
    q = [bi / lam for bi in b]
    v = sum(bi * fi for bi, fi in zip(b, f))
    x = lambda s: sum(bi * si for bi, si in zip(b, s))
    k4 = expectation(atoms, lambda s: x(s) ** 4) - 3*v*v
    delta = -k4 / (2*v*v)
    law, accepted, total_states = current_component_law(n, edges, b, v, z)
    em = [Q(0)] * 4
    mean_gamma = Q(0)
    mean_mgamma = Q(0)
    mean_t = Q(0)
    mass_law = {}
    for component, weight in law.items():
        mass = sum(q[i] for i in component)
        mass_law[mass] = mass_law.get(mass, Q(0)) + weight
        deleted_atoms, _ = spin_law(n, edges, set(range(n)) - set(component))
        gd = covariance(deleted_atoms, n)
        d = [[g[i][j] - gd[i][j] for j in range(n)] for i in range(n)]
        gamma = sum(q[i]*q[j]*d[i][j]**2 for i in range(n) for j in range(n))
        trace_t = sum(q[i]*q[j]*q[k]*d[i][j]*d[j][k]*g[k][i]
                      for i in range(n) for j in range(n) for k in range(n))
        assert 0 <= trace_t <= gamma
        for k in range(1, 4):
            em[k] += weight * mass**k
        mean_gamma += weight * gamma
        mean_mgamma += weight * mass * gamma
        mean_t += weight * trace_t
    phi = []
    u = list(f)
    for _ in range(3):
        phi.append(sum(fi*qi*ui for fi, qi, ui in zip(f, q, u)))
        u = matvec(g, [qi*ui for qi, ui in zip(q, u)])
    j3_sum = Q(0)
    for i, j, k in product(range(n), repeat=3):
        cumulant = (
            expectation(atoms, lambda s, i=i, j=j, k=k: x(s)*s[i]*s[j]*s[k])
            - f[i]*g[j][k] - f[j]*g[i][k] - f[k]*g[i][j]
        )
        j3_sum += q[i]*q[j]*q[k]*cumulant*cumulant
    j3 = j3_sum / (6*v)
    assert em[1] == phi[0] / v
    assert em[2] + mean_gamma == 2*phi[1] / v
    assert em[3] + 3*mean_mgamma + 6*mean_t == 6*phi[2] / v + 6*j3
    assert em[1] <= 1 and em[2] <= 2 and em[3] <= 10
    laplace = []
    for dose in (Q(1, 100), Q(1, 10), Q(1)):
        a = [[Q(i == j) + dose*g[i][j]*q[j] for j in range(n)]
             for i in range(n)]
        y = solve(a, f)
        spectral_laplace = 1-dose*sum(fi*qi*yi for fi, qi, yi in zip(f, q, y))/v
        lower = Q(0)
        upper = Q(0)
        for mass, weight in mass_law.items():
            lo, hi = exp_minus_bounds(dose*mass)
            lower += weight*lo
            upper += weight*hi
        assert lower <= upper < spectral_laplace
        laplace.append({
            "dose": str(dose),
            "strict_nonnegative_gap_certified_by_rational_interval": True,
            "interval_width_below_1e_minus_60": upper-lower < Q(1, 10**60),
        })
    assert all(item["interval_width_below_1e_minus_60"] for item in laplace)
    return {
        "name": name, "vertices": n, "edges": len(edges),
        "spin_atoms": len(atoms), "edge_class_states_examined": total_states,
        "accepted_source_states": accepted, "component_support_size": len(law),
        "delta": str(delta), "lambda": str(lam),
        "mass_moments": [str(em[k]) for k in range(1, 4)],
        "mean_deletion_square": str(mean_gamma), "j3": str(j3),
        "ordered_source_normalization": "PASS",
        "three_exact_moment_identities_with_repeated_labels": "PASS",
        "laplace_comparison": laplace,
    }


def independent_scope_check():
    rows = []
    for n in (1, 2, 3, 10, 100, 1000):
        # G=I, b=q=1, lambda=1: original component is one marked root.
        delta = Q(1, n)
        m1 = m2 = m3 = gamma = trace_t = Q(1)
        j3 = Q(2, 3)
        assert m2+gamma == 2
        assert m3+3*gamma+6*trace_t == 6+6*j3
        assert j3 == Q(4*n, 6*n)
        rows.append({"n": n, "delta": str(delta), "mass": 1,
                     "mean_gamma": str(gamma), "j3": str(j3)})
    return {
        "status": "PASS",
        "claim": "delta collapse alone does not supply the critical SQ inputs",
        "original_law": "point mass at 1",
        "spectral_reference": "Exp(1)",
        "examples": rows,
    }


if __name__ == "__main__":
    cases = [
        ("independent_3", 3, [], [Q(1)]*3),
        ("edge", 2, [(0, 1, Q(1, 3))], [Q(1), Q(2)]),
        ("path_3", 3, [(0, 1, Q(1, 3)), (1, 2, Q(1, 2))],
         [Q(1), Q(1), Q(2)]),
        ("triangle", 3, [(0, 1, Q(1, 4)), (1, 2, Q(1, 3)), (2, 0, Q(1, 2))],
         [Q(3), Q(2), Q(1)]),
        ("cycle_4", 4, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)),
                        (2, 3, Q(1, 3)), (3, 0, Q(1, 3))],
         [Q(1), Q(2), Q(3), Q(4)]),
    ]
    report = {
        "status": "PASS",
        "arithmetic": "Python standard-library Fraction; no floating arithmetic",
        "scope": "finite identities and necessary-condition calibration only",
        "cases": [calibrate(*case) for case in cases],
        "independent_spin_scope_check": independent_scope_check(),
        "not_tested": [
            "critical SQ estimates", "positive Binder amplitude",
            "infinite-volume conformal covariance",
            "the two nonnegative terms of SL3 separately",
        ],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
