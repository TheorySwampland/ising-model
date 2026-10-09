#!/usr/bin/env python3
"""One exact original-spin check of the three-source charge decomposition.

No previous checker is imported. The model is a nine-spin free zero-field
cactus, two heterogeneous five-cycles sharing vertex 0. All computations use
fractions.Fraction; decimal values are display-only.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
import hashlib
import json


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), Q(0))


def matvec(a, v):
    return [dot(row, v) for row in a]


def inverse(a):
    n = len(a)
    rows = [list(row) + [Q(i == j) for j in range(n)] for i, row in enumerate(a)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if rows[i][k])
        rows[k], rows[pivot] = rows[pivot], rows[k]
        lead = rows[k][k]
        rows[k] = [x / lead for x in rows[k]]
        for i in range(n):
            if i != k:
                lead = rows[i][k]
                rows[i] = [x - lead * y for x, y in zip(rows[i], rows[k])]
    return [row[n:] for row in rows]


def enumerate_law(vertices, edges, weights):
    n = len(vertices)
    ix = {v: i for i, v in enumerate(vertices)}
    states = []
    for spins in product((-1, 1), repeat=n):
        mass = Q(1)
        for u, v, t in edges:
            mass *= 1 + t * spins[ix[u]] * spins[ix[v]]
        assert mass > 0
        states.append((spins, mass))
    partition = sum((mass for _, mass in states), Q(0))
    g = [[Q(0) for _ in vertices] for _ in vertices]
    f = [Q(0) for _ in vertices]
    second = fourth = Q(0)
    source_weights = [weights.get(v, Q(0)) for v in vertices]
    for spins, mass in states:
        prob = mass / partition
        x = dot(source_weights, spins)
        second += prob * x**2
        fourth += prob * x**4
        for i in range(n):
            f[i] += prob * x * spins[i]
            for j in range(n):
                g[i][j] += prob * spins[i] * spins[j]
    c = [[x*x for x in row] for row in g]
    precision = inverse(c)
    p = [x*x for x in f]
    k = (3 * second**2 - fourth) / 2
    insertion = sum((w * z**3 for w, z in zip(source_weights, f)), Q(0))
    energy = dot(p, matvec(precision, p))
    assert f == matvec(g, source_weights)
    assert second == dot(source_weights, f)
    assert all(precision[i][j] <= 0 for i in range(n) for j in range(n) if i != j)
    return dict(vertices=vertices, edges=edges, weights=source_weights,
                partition=partition, state_count=len(states),
                G=g, c=c, Q=precision, F=f, p=p,
                C=second, EX4=fourth, K=k, D0=insertion, E=energy,
                H=k-insertion, D=energy-insertion)


def charge_certificate(law):
    vertices, w, g, c, q, p = (law[key] for key in ("vertices", "weights", "G", "c", "Q", "p"))
    support = [i for i, wi in enumerate(w) if wi > 0]
    assert len(support) == 3
    pairs = []
    exact_h = exact_d = exact_slack = Q(0)
    charge_total = [w[i] * law["F"][i] for i in range(len(w))]
    for a, b in combinations(support, 2):
        gab = g[a][b]
        z = [row[a] * row[b] for row in g]
        h = matvec(q, z)
        r = [h[i] - (gab/2 if i in (a, b) else 0) for i in range(len(w))]
        assert all(ri >= 0 for ri in r)
        assert r[a] > 0 and r[b] > 0
        moments = {d: dot(r, [row[d] for row in c]) for d in support}
        for d in support:
            assert moments[d] == g[d][a]*g[d][b] - gab*(g[d][a]**2+g[d][b]**2)/2
            assert moments[d] >= 0
        scale = {d: Q(1 if d in (a, b) else 3) for d in support}
        h_piece = 2*w[a]*w[b]*sum((scale[d]*w[d]**2*moments[d] for d in support), Q(0))
        d_piece = 2*w[a]*w[b]*dot(r, p)
        slack_piece = Q(0)
        for i, ri in enumerate(r):
            bracket = sum(((scale[d]*w[d]*g[i][d]-scale[e]*w[e]*g[i][e])**2/(scale[d]*scale[e])
                           for d, e in combinations(support, 2)), Q(0))
            pointwise = Q(7,3)*sum((scale[d]*w[d]**2*g[i][d]**2 for d in support), Q(0)) - p[i]
            assert bracket == pointwise and bracket >= 0
            slack_piece += 2*w[a]*w[b]*ri*bracket
            charge_total[i] += 2*w[a]*w[b]*ri
        assert slack_piece == Q(7,3)*h_piece - d_piece
        assert slack_piece >= 0
        exact_h += h_piece
        exact_d += d_piece
        exact_slack += slack_piece
        pairs.append(dict(pair=[vertices[a],vertices[b]], correlation=gab,
                          geometric_mean_charge=h, reduced_charge=r,
                          covariance_column_moments={str(vertices[d]): moments[d] for d in support},
                          H_piece=h_piece, D_piece=d_piece, positive_slack=slack_piece))
    assert charge_total == matvec(q, p)
    assert exact_h == law["H"]
    assert exact_d == law["D"]
    assert exact_slack == Q(7,3)*law["H"]-law["D"] > 0
    return dict(support=[vertices[i] for i in support], pairs=pairs,
                H_decomposition=exact_h, D_decomposition=exact_d,
                exact_remainder=exact_slack, required_ratio=law["D"]/law["H"],
                coefficient_two_remainder=2*law["H"]-law["D"])


def encode(x):
    if isinstance(x, Q):
        return dict(numerator=str(x.numerator), denominator=str(x.denominator), decimal=float(x))
    if isinstance(x, dict):
        return {str(k): encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    return x


def main():
    left_vertices = [0, 1, 2, 3, 4]
    right_vertices = [0, 5, 6, 7, 8]
    left_t = [Q(2,3), Q(1,2), Q(3,5), Q(2,5), Q(3,4)]
    right_t = [Q(3,7), Q(4,5), Q(2,3), Q(1,3), Q(1,2)]
    def edges(vertices, ts):
        return [(vertices[i], vertices[(i+1)%len(vertices)], ts[i]) for i in range(len(vertices))]
    left_edges, right_edges = edges(left_vertices, left_t), edges(right_vertices, right_t)
    original_weights = {0: Q(1), 1: Q(2), 3: Q(1), 6: Q(3), 8: Q(2)}
    full = enumerate_law(list(range(9)), left_edges+right_edges, original_weights)
    v_left = {0: original_weights[0]+sum((original_weights.get(x,0)*full["G"][0][x] for x in right_vertices if x != 0), Q(0)),
              1: Q(2), 3: Q(1)}
    v_right = {0: original_weights[0]+sum((original_weights.get(x,0)*full["G"][0][x] for x in left_vertices if x != 0), Q(0)),
               6: Q(3), 8: Q(2)}
    left = enumerate_law(left_vertices, left_edges, v_left)
    right = enumerate_law(right_vertices, right_edges, v_right)
    for block in (left, right):
        assert block["F"] == [full["F"][i] for i in block["vertices"]]
    shared = full["F"][0]**4
    for key in ("K", "E", "D0"):
        assert full[key] == left[key]+right[key]-shared
    for key in ("H", "D"):
        assert full[key] == left[key]+right[key]
    assert v_left[0]+v_right[0] == original_weights[0]+full["F"][0]
    lc, rc = charge_certificate(left), charge_certificate(right)
    full_remainder = Q(7,3)*full["K"]-full["E"]-Q(4,3)*full["D0"]
    assert full_remainder == lc["exact_remainder"]+rc["exact_remainder"] > 0
    window = [2, 4, 5, 7]
    assert all(i not in original_weights for i in window)
    cw = [[full["c"][i][j] for j in window] for i in window]
    pw = [full["p"][i] for i in window]
    ew = dot(pw, matvec(inverse(cw), pw))
    window_remainder = Q(7,3)*full["K"]-ew-Q(4,3)*full["D0"]
    assert ew <= full["E"] and window_remainder >= full_remainder
    result = dict(
        mathematical_scope="One fixed original-law enumeration: 512 full states, 32 states on each of two isolated blocks, exact fractions throughout. No parameter scan, numerical optimization, continuum replacement, or prior checker import.",
        original_law="mu(sigma)=prod_edges(1+t_e sigma_u sigma_v)/sum_sigma prod_edges(1+t_e sigma_u sigma_v), sigma in {-1,+1}^9; finite positive J_e=atanh(t_e); free zero field.",
        full=full, actual_effective_sources=dict(left=v_left,right=v_right),
        left=left, right=right, left_certificate=lc, right_certificate=rc,
        common_articulation_subtraction=shared,
        full_remainder=full_remainder, full_required_ratio=full["D"]/full["H"],
        full_coefficient_two_remainder=2*full["H"]-full["D"],
        window=dict(vertices=window, E=ew, retained_remainder=window_remainder,
                    excludes_all_original_source_positions=True),
        all_assertions_passed=True,
        program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(encode(result), indent=2)+"\n")
    print(json.dumps(dict(output=str(target), all_assertions_passed=True,
                         full_required_ratio=float(full["D"]/full["H"]),
                         full_remainder=float(full_remainder),
                         block_required_ratios=[float(lc["required_ratio"]),float(rc["required_ratio"])],
                         coefficient_two_remainders=[float(lc["coefficient_two_remainder"]),float(rc["coefficient_two_remainder"])],
                         window_remainder=float(window_remainder)), indent=2))


if __name__ == "__main__":
    main()
