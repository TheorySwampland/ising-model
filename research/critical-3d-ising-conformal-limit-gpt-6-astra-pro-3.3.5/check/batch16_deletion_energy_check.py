"""Exact author calibration for original-current third occupation identities.

The edge compression follows the explicitly credited batch-15 NW review method.
No prior checker is imported or executed. All current, spin, and Gaussian Wick
calculations below use Fraction; there is no critical-model simulation.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import factorial
from pathlib import Path
import json


def spin_law(n, edges, t, mask=None):
    if mask is None:
        mask = (1 << n) - 1
    inds = [i for i in range(n) if mask & (1 << i)]
    rows = []
    for values in product((-1, 1), repeat=len(inds)):
        s = [0] * n
        for i, a in zip(inds, values):
            s[i] = a
        weight = F(1)
        for (i, j), a in zip(edges, t):
            if s[i] and s[j]:
                weight *= 1 + a * s[i] * s[j]
        rows.append((tuple(s), weight))
    total = sum(p for _, p in rows)
    return [(s, p / total) for s, p in rows], total / (2 ** len(inds))


def moment(law, fn):
    return sum(p * fn(s) for s, p in law)


def covariance(law, n):
    return [[moment(law, lambda s: s[i] * s[j]) for j in range(n)]
            for i in range(n)]


def cluster(n, edges, opened, root):
    seen = 1 << root
    while True:
        old = seen
        for (i, j), yes in zip(edges, opened):
            if yes and (seen & ((1 << i) | (1 << j))):
                seen |= (1 << i) | (1 << j)
        if seen == old:
            return seen


def ordered_current_masses(n, edges, t, z):
    # Exact sum over all integer counts after dividing each edge by cosh(J)^2.
    # First two entries are the two parities, third is full union occupancy.
    choices = [[(0, 0, 0, 1-a*a), (0, 0, 1, a*a),
                (1, 0, 1, a), (0, 1, 1, a), (1, 1, 1, a*a)] for a in t]
    masses = {(i, j): {} for i in range(n) for j in range(n)}
    tried = kept = 0
    for record in product(*choices):
        tried += 1
        p1 = p2 = 0
        weight = F(1)
        opened = []
        for (i, j), (a, b, yes, v) in zip(edges, record):
            if a:
                p1 ^= (1 << i) | (1 << j)
            if b:
                p2 ^= (1 << i) | (1 << j)
            opened.append(yes)
            weight *= v
        if p2 or not weight:
            continue
        marks = [i for i in range(n) if p1 & (1 << i)]
        if len(marks) not in (0, 2):
            continue
        kept += 1
        pairs = [(i, i) for i in range(n)] if not marks else [tuple(marks), tuple(marks[::-1])]
        for i, j in pairs:
            C = cluster(n, edges, opened, i)
            assert C & (1 << j)
            masses[i, j][C] = masses[i, j].get(C, F(0)) + weight / (z*z)
    return masses, tried, kept


def source_data(law, G, w):
    n = len(w)
    f = [sum(w[x] * G[x][i] for x in range(n)) for i in range(n)]
    values = {s: sum(w[i] * s[i] for i in range(n)) for s, _ in law}
    U = {}
    for i, j, k in product(range(n), repeat=3):
        U[i, j, k] = (f[i]*G[j][k] + f[j]*G[i][k] + f[k]*G[i][j]
                      - sum(p*values[s]*s[i]*s[j]*s[k] for s, p in law))
        assert U[i, j, k] >= 0
    return f, U, values


def mixed_masses(masses, w, v):
    result = {}
    for (i, j), law in masses.items():
        if w[i] and v[j]:
            for C, p in law.items():
                result[C] = result.get(C, F(0)) + w[i]*v[j]*p
    return result


def add(*polys):
    out = {}
    for p in polys:
        for a, v in p.items():
            out[a] = out.get(a, F(0)) + v
    return {a: v for a, v in out.items() if v}


def scale(p, a):
    return {e: a*v for e, v in p.items() if a*v}


def mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            c = tuple(i+j for i, j in zip(a, b))
            out[c] = out.get(c, F(0)) + x*y
    return {a: v for a, v in out.items() if v}


def gmean(p):
    total = F(0)
    for a, v in p.items():
        if any(i % 2 for i in a):
            continue
        for i in a:
            for j in range(1, i, 2):
                v *= j
        total += v
    return total


def density_coefficients(law, a, xvalues=None, upto=5):
    n = len(a)
    zero = (0,) * n
    out = [{} for _ in range(upto+1)]
    for s, p in law:
        if xvalues is not None:
            p *= xvalues[s]
        sig = [a[i]*s[i] for i in range(n)]
        norm = sum(x*x for x in sig)
        linear = {}
        for i, v in enumerate(sig):
            ex = [0] * n
            ex[i] = 1
            if v:
                linear[tuple(ex)] = v
        powers = [{zero: F(1)}]
        for k in range(1, upto+1):
            powers.append(mul(powers[-1], linear))
        for m in range(upto+1):
            for j in range(m//2+1):
                k = m-2*j
                out[m] = add(out[m], scale(powers[k], p*(-norm/F(2))**j/F(factorial(j)*factorial(k))))
    return out


fixtures = [
    ("single", 1, [], []),
    ("edge", 2, [(0, 1)], [F(1, 3)]),
    ("path3", 3, [(0, 1), (1, 2)], [F(1, 3), F(2, 5)]),
    ("triangle", 3, [(0, 1), (1, 2), (2, 0)], [F(1, 3), F(1, 2), F(2, 5)]),
    ("square", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [F(1, 3)]*4),
    ("star3", 4, [(0, 1), (0, 2), (0, 3)], [F(1, 4), F(1, 3), F(1, 2)]),
    ("square_diagonal", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], [F(1, 3), F(2, 5), F(1, 4), F(1, 2), F(1, 5)]),
    ("cycle5", 5, [(i, (i+1)%5) for i in range(5)], [F(1, 3)]*5),
    ("disconnected", 4, [(0, 1), (2, 3)], [F(1, 3), F(2, 5)]),
]
counts = dict(current_support_records=0, admissible_records=0, source_pairs=0,
              zero_response_pairs=0, two_visit_fixed_endpoint_entries=0,
              symmetric_three_visit_entries=0, mixed_third_identities=0,
              mixed_fourth_chain_bounds=0, original_mass_moment_bounds=0,
              gaussian_posterior_cubic_coefficients=0,
              gaussian_deleted_likelihood_cubic_coefficients=0)
results = []
for name, n, edges, t in fixtures:
    law, z = spin_law(n, edges, t)
    G = covariance(law, n)
    masses, tried, kept = ordered_current_masses(n, edges, t, z)
    counts["current_support_records"] += tried
    counts["admissible_records"] += kept
    for i, j in product(range(n), repeat=2):
        assert sum(masses[i, j].values()) == G[i][j]
    allmask = (1 << n)-1
    comps = sorted(set(C for a in masses.values() for C in a))
    Bs = {}
    deleted_laws = {}
    for C in comps:
        dl, _ = spin_law(n, edges, t, allmask ^ C)
        deleted_laws[C] = dl
        gd = covariance(dl, n)
        Bs[C] = [[G[i][j]-gd[i][j] for j in range(n)] for i in range(n)]
        assert all(F(0) <= Bs[C][i][j] <= G[i][j] for i, j in product(range(n), repeat=2))
    source_list = [[F((i % 3)+1) for i in range(n)], [F(i == 0) for i in range(n)]]
    max_m3 = F(0)
    for w in source_list:
        fx, ux, xv = source_data(law, G, w)
        lam = max(fx)
        assert lam > 0
        profiles = [[F(i == k) for i in range(n)] for k in range(n)]
        profiles += [w, [F(n-i) for i in range(n)]]
        q_default = [wi/lam for wi in w]
        qs = [[F(i+1, n+2) for i in range(n)], q_default]
        for yi, v in enumerate(profiles):
            fy, uy, yv = source_data(law, G, v)
            V = sum(v[i]*fx[i] for i in range(n))
            raw = mixed_masses(masses, w, v)
            assert sum(raw.values()) == V
            if not V:
                assert not any(raw.values())
                counts["zero_response_pairs"] += 1
                continue
            counts["source_pairs"] += 1
            prob = {C: p/V for C, p in raw.items() if p}
            if yi < n:
                root = yi
                for i, j in product(range(n), repeat=2):
                    hit = sum(p for C, p in prob.items() if C & (1 << i) and C & (1 << j))
                    square = sum(p*Bs[C][i][j]**2 for C, p in prob.items())
                    rhs = G[i][j]*(fx[i]*G[j][root]+fx[j]*G[i][root])/fx[root]
                    assert hit+square == rhs
                    counts["two_visit_fixed_endpoint_entries"] += 1
            for q in qs:
                chain = sum(q[i]*q[j]*q[k]*fx[i]*G[i][j]*G[j][k]*fy[k]
                            for i, j, k in product(range(n), repeat=3))
                uprod = sum(q[i]*q[j]*q[k]*ux[i, j, k]*uy[i, j, k]
                            for i, j, k in product(range(n), repeat=3))
                assert 0 <= uprod <= 4*chain
                counts["mixed_fourth_chain_bounds"] += 1
                lhs = m3 = F(0)
                for C, p in prob.items():
                    B = Bs[C]
                    mass = sum(q[i] for i in range(n) if C & (1 << i))
                    gamma = sum(q[i]*q[j]*B[i][j]**2 for i, j in product(range(n), repeat=2))
                    trace = sum(q[i]*q[j]*q[k]*B[i][j]*B[j][k]*G[k][i]
                                for i, j, k in product(range(n), repeat=3))
                    assert trace >= 0
                    lhs += p*(mass**3+3*mass*gamma+6*trace)
                    m3 += p*mass**3
                assert lhs == (6*chain+uprod)/V
                assert m3 <= 10*chain/V
                counts["mixed_third_identities"] += 1
                if q == q_default:
                    ms = [sum(p*sum(q[i] for i in range(n) if C & (1 << i))**r for C, p in prob.items())
                          for r in (1, 2, 3)]
                    assert ms[0] <= 1 and ms[1] <= 2 and ms[2] <= 10
                    assert chain <= V
                    counts["original_mass_moment_bounds"] += 3
                    max_m3 = max(max_m3, ms[2])
            if v == w:
                for i, j, k in product(range(n), repeat=3):
                    lhs = F(0)
                    for C, p in prob.items():
                        B = Bs[C]
                        hit = [int(bool(C & (1 << a))) for a in (i, j, k)]
                        lhs += p*(hit[0]*hit[1]*hit[2]
                            +hit[0]*B[j][k]**2+hit[1]*B[i][k]**2+hit[2]*B[i][j]**2
                            +2*(G[i][j]*B[i][k]*B[j][k]+G[i][k]*B[i][j]*B[j][k]+G[j][k]*B[i][j]*B[i][k]))
                    rhs = (2*(fx[i]*fx[j]*G[i][k]*G[j][k]+fx[i]*fx[k]*G[i][j]*G[j][k]
                              +fx[j]*fx[k]*G[i][j]*G[i][k])+ux[i, j, k]**2)/V
                    assert lhs == rhs
                    counts["symmetric_three_visit_entries"] += 1
        # Independent Gaussian polynomial calculation on the three smallest graphs.
        if n <= 3:
            a = [F(i+1, n+2) for i in range(n)]
            q = [ai*ai for ai in a]
            den = density_coefficients(law, a, upto=4)
            num = density_coefficients(law, a, xv, upto=5)
            p2, p4 = den[2], den[4]
            n1, n3, n5 = num[1], num[3], num[5]
            cubic = gmean(add(mul(n3, n3), scale(mul(n1, n5), 2),
                                scale(mul(mul(n1, n3), p2), -2),
                                mul(mul(n1, n1), add(mul(p2, p2), scale(p4, -1)))))
            chain = sum(q[i]*q[j]*q[k]*fx[i]*G[i][j]*G[j][k]*fx[k]
                        for i, j, k in product(range(n), repeat=3))
            unorm = sum(q[i]*q[j]*q[k]*ux[i, j, k]**2 for i, j, k in product(range(n), repeat=3))
            assert cubic == chain+unorm/6
            counts["gaussian_posterior_cubic_coefficients"] += 1
            for C in comps:
                alt = density_coefficients(deleted_laws[C], a, upto=4)
                d2 = add(alt[2], scale(p2, -1))
                d4 = add(alt[4], scale(p4, -1))
                second = gmean(mul(d2, d2))
                third = gmean(add(scale(mul(d2, d4), 2), scale(mul(mul(d2, d2), p2), -1)))
                B = Bs[C]
                gamma = sum(q[i]*q[j]*B[i][j]**2 for i, j in product(range(n), repeat=2))
                trace = sum(q[i]*q[j]*q[k]*B[i][j]*B[j][k]*G[k][i]
                            for i, j, k in product(range(n), repeat=3))
                assert second == gamma/2 and third == -trace
                counts["gaussian_deleted_likelihood_cubic_coefficients"] += 1
    results.append(dict(name=name, vertices=n, edges=len(edges),
                        support_records=tried, admissible_records=kept,
                        largest_default_third_moment=str(max_m3)))

result = dict(status="PASS", author="deletion_energy", execution_count=1,
              method="Exact five-category current support sums, independent spin sums, and exact Gaussian-polynomial integration; all rational.",
              counts=counts, fixtures=results,
              scope="Finite original sourced-plus-vacuum laws; physical repeated roots retained; no pure six-chain inequality or critical lower amplitude asserted.")
path = Path(__file__).with_suffix(".json")
path.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(dict(status=result["status"], counts=counts), indent=2))
