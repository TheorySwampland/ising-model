"""Independent DE review: exact partitions and Gaussian-filter generator.

No author or old checker is imported or executed.  Connected two-current
weights are recovered by the root-component partition recurrence, independently
of the author's five edge-category support summation.  Posterior coefficients
are calculated by the raw-moment filtering generator, not Hermite density jets.
Every mathematical comparison uses Fraction.  This is finite calibration.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json


def domain(n, edges, mask):
    inds = [i for i in range(n) if (mask >> i) & 1]
    rows = []
    for signs in product((-1, 1), repeat=len(inds)):
        spin = [0] * n
        for i, sign in zip(inds, signs):
            spin[i] = sign
        weight = Q(1)
        for i, j, a in edges:
            if spin[i] and spin[j]:
                weight *= 1 + a * spin[i] * spin[j]
        rows.append((spin, weight))
    z = sum(p for _, p in rows)
    moments = {}
    for A in range(1 << n):
        value = Q(0)
        for spin, weight in rows:
            term = weight
            for i in range(n):
                if (A >> i) & 1:
                    term *= spin[i]
            value += term
        moments[A] = value / z
    z2 = (z / (1 << len(inds))) ** 2
    for i, j, a in edges:
        if (mask >> i) & 1 and (mask >> j) & 1:
            z2 /= 1 - a * a
    G = [[moments[(1 << i) ^ (1 << j)]
          if ((mask >> i) & 1 and (mask >> j) & 1) else Q(0)
          for j in range(n)] for i in range(n)]
    return z2, G, moments


def current_by_partitions(n, domains):
    W = {}
    for C in sorted(range(1, 1 << n), key=int.bit_count):
        z2, G, _ = domains[C]
        for x in range(n):
            for y in range(n):
                if not ((C >> x) & 1 and (C >> y) & 1):
                    continue
                subtotal = Q(0)
                D = (C - 1) & C
                while D:
                    if (D >> x) & 1 and (D >> y) & 1:
                        subtotal += W[D, x, y] * domains[C ^ D][0]
                    D = (D - 1) & C
                W[C, x, y] = z2 * G[x][y] - subtotal
                assert W[C, x, y] >= 0
    whole = (1 << n) - 1
    raw = {(x, y): {} for x in range(n) for y in range(n)}
    for (C, x, y), value in W.items():
        mass = value * domains[whole ^ C][0] / domains[whole][0]
        if mass:
            raw[x, y][C] = mass
    for (x, y), masses in raw.items():
        assert sum(masses.values()) == domains[whole][1][x][y]
    return raw


def source(n, G, moments, w):
    f = [sum(w[x] * G[x][i] for x in range(n)) for i in range(n)]
    U = {}
    for i, j, k in product(range(n), repeat=3):
        mixed4 = sum(w[x] * moments[(1 << x) ^ (1 << i)
                                   ^ (1 << j) ^ (1 << k)] for x in range(n))
        U[i, j, k] = f[i] * G[j][k] + f[j] * G[i][k] + f[k] * G[i][j] - mixed4
    return f, U


def add_term(poly, factors, coefficient):
    if coefficient:
        key = tuple(sorted(x for x in factors if x))
        poly[key] = poly.get(key, Q(0)) + coefficient


def generator(poly, q):
    out = {}
    for factors, coefficient in poly.items():
        for r in range(len(factors)):
            for s in range(r + 1, len(factors)):
                rest = factors[:r] + factors[r + 1:s] + factors[s + 1:]
                a, b = factors[r], factors[s]
                for i, rate in enumerate(q):
                    bit = 1 << i
                    c = coefficient * rate
                    add_term(out, rest + (a ^ bit, b ^ bit), c)
                    add_term(out, rest + (a ^ bit, b, bit), -c)
                    add_term(out, rest + (a, b ^ bit, bit), -c)
                    add_term(out, rest + (a, b, bit, bit), c)
    return {k: v for k, v in out.items() if v}


def evaluate(poly, moments):
    value = Q(0)
    for factors, coefficient in poly.items():
        for A in factors:
            coefficient *= moments[A]
        value += coefficient
    return value


fixtures = [
    ("isolated_root", 1, []),
    ("asymmetric_edge", 2, [(0, 1, Q(3, 7))]),
    ("heterogeneous_triangle", 3, [(0, 1, Q(2, 7)), (1, 2, Q(3, 8)), (0, 2, Q(1, 5))]),
    ("complete_four", 4, [(0, 1, Q(1, 4)), (0, 2, Q(2, 5)), (0, 3, Q(1, 3)),
                         (1, 2, Q(2, 7)), (1, 3, Q(3, 8)), (2, 3, Q(1, 6))]),
    ("two_edges_and_isolated", 5, [(0, 1, Q(2, 5)), (2, 3, Q(3, 7))]),
]
counts = dict(induced_domains=0, ordered_endpoint_normalizers=0,
              mixed_original_laws=0, zero_response_laws=0,
              mixed_mass_identities=0, fixed_root_two_visit_entries=0,
              symmetric_three_visit_entries=0, chain_bounds=0,
              profile_moment_bounds=0, filtering_coefficients=0)
rows = []
for name, n, edges in fixtures:
    allmask = (1 << n) - 1
    domains = {C: domain(n, edges, C) for C in range(1 << n)}
    counts["induced_domains"] += len(domains)
    _, G, moments = domains[allmask]
    raw = current_by_partitions(n, domains)
    counts["ordered_endpoint_normalizers"] += n*n
    B = {C: [[G[i][j] - domains[allmask ^ C][1][i][j]
              for j in range(n)] for i in range(n)]
         for C in range(1, 1 << n)}
    for C, b in B.items():
        assert all(0 <= b[i][j] <= G[i][j] for i, j in product(range(n), repeat=2))
        assert all(b[i][i] == ((C >> i) & 1) for i in range(n))
    source_list = [[Q(2*i+1, i+1) for i in range(n)],
                   [Q(i == 0) for i in range(n)]]
    largest_m3 = Q(0)
    for w in source_list:
        fx, ux = source(n, G, moments, w)
        profiles = [[Q(i == k) for i in range(n)] for k in range(n)] + [w]
        for index, v in enumerate(profiles):
            fy, uy = source(n, G, moments, v)
            V = sum(w[i] * fy[i] for i in range(n))
            masses = {}
            for (x, y), data in raw.items():
                for C, mass in data.items():
                    masses[C] = masses.get(C, Q(0)) + w[x] * v[y] * mass
            assert sum(masses.values()) == V
            if not V:
                counts["zero_response_laws"] += 1
                assert all(not mass for mass in masses.values())
                continue
            law = {C: mass / V for C, mass in masses.items() if mass}
            counts["mixed_original_laws"] += 1
            if index < n:
                for i, j in product(range(n), repeat=2):
                    lhs = sum(p * (((C >> i) & 1)*((C >> j) & 1) + B[C][i][j]**2)
                              for C, p in law.items())
                    rhs = G[i][j] * (fx[i]*G[j][index] + fx[j]*G[i][index]) / fx[index]
                    assert lhs == rhs
                    counts["fixed_root_two_visit_entries"] += 1
            for query_index, q in enumerate(([Q(i+1, 2*n+1) for i in range(n)],
                                              [wi / max(fx) for wi in w])):
                phi1 = sum(q[i]*fx[i]*fy[i] for i in range(n))
                phi2 = sum(q[i]*q[j]*fx[i]*G[i][j]*fy[j] for i, j in product(range(n), repeat=2))
                phi3 = sum(q[i]*q[j]*q[k]*fx[i]*G[i][j]*G[j][k]*fy[k]
                           for i, j, k in product(range(n), repeat=3))
                energy = sum(q[i]*q[j]*q[k]*ux[i,j,k]*uy[i,j,k]
                             for i, j, k in product(range(n), repeat=3))
                assert 0 <= energy <= 4*phi3
                counts["chain_bounds"] += 1
                mass_moments = [Q(0), Q(0), Q(0)]
                pair_total = triple_total = Q(0)
                for C, p in law.items():
                    m = sum(q[i] for i in range(n) if (C >> i) & 1)
                    gamma = sum(q[i]*q[j]*B[C][i][j]**2 for i, j in product(range(n), repeat=2))
                    trace = sum(q[i]*q[j]*q[k]*B[C][i][j]*B[C][j][k]*G[k][i]
                                for i, j, k in product(range(n), repeat=3))
                    assert trace >= 0
                    for r in range(3):
                        mass_moments[r] += p*m**(r+1)
                    pair_total += p*(m*m+gamma)
                    triple_total += p*(m**3+3*m*gamma+6*trace)
                assert mass_moments[0] == phi1/V
                assert pair_total == 2*phi2/V
                assert triple_total == (6*phi3+energy)/V
                counts["mixed_mass_identities"] += 3
                if query_index == 1:
                    assert phi3 <= V
                    assert all(value <= bound for value, bound in zip(mass_moments, (1, 2, 10)))
                    counts["profile_moment_bounds"] += 3
                    largest_m3 = max(largest_m3, mass_moments[2])
                if n <= 3:
                    poly = {}
                    for i, j in product(range(n), repeat=2):
                        add_term(poly, (1 << i, 1 << j), w[i]*v[j])
                    expected = (phi1, -2*phi2, 6*phi3+energy)
                    for target in expected:
                        poly = generator(poly, q)
                        assert evaluate(poly, moments) == target
                        counts["filtering_coefficients"] += 1
            if index == n:
                for i, j, k in product(range(n), repeat=3):
                    lhs = Q(0)
                    for C, p in law.items():
                        a, b, c = ((C >> ell) & 1 for ell in (i, j, k))
                        bc = B[C]
                        lhs += p*(a*b*c+a*bc[j][k]**2+b*bc[i][k]**2+c*bc[i][j]**2
                                  +2*(G[i][j]*bc[i][k]*bc[j][k]
                                      +G[i][k]*bc[i][j]*bc[j][k]
                                      +G[j][k]*bc[i][j]*bc[i][k]))
                    rhs = (2*(fx[i]*fx[j]*G[i][k]*G[j][k]
                              +fx[i]*fx[k]*G[i][j]*G[j][k]
                              +fx[j]*fx[k]*G[i][j]*G[i][k])+ux[i,j,k]**2)/V
                    assert lhs == rhs
                    counts["symmetric_three_visit_entries"] += 1
    rows.append(dict(name=name, vertices=n, edges=len(edges),
                     largest_profile_third_moment=str(largest_m3)))

result = dict(status="PASS", reviewer="native_gain", execution_count=1,
              method="Exact spin-partition connected-component recurrence and raw-moment Gaussian-filter generator; no current support enumeration or density/Hermite jets.",
              counts=counts, fixtures=rows,
              independence="New implementation. No author/old program import, execution, or result regeneration.",
              scope="Finite original sourced-plus-vacuum law, including repeated/isolated physical roots and zero response. No critical-scale or positive-amplitude experiment.")
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(dict(status=result["status"], counts=counts), indent=2))
