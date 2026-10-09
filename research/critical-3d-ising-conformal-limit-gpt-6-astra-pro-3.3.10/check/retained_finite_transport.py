"""Exact finite checks for RF16--26; neither simulation nor asymptotic proof.

The graph is a 3 x 2 x 2 free-boundary NN box at beta=log(2), so every
Boltzmann weight, conditional mean and density is rational. It checks a
noninvolutive full color-preserving permutation, its odd marginal, and the
correct deformed predictor. Boundary degrees are those of this finite graph.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
import json

vertices = list(product(range(3), range(2), range(2)))
odd = [x for x in vertices if sum(x) % 2]
even = [x for x in vertices if not sum(x) % 2]
vertices = odd + even
index = {x: i for i, x in enumerate(vertices)}
edges = [(i, j) for i in range(12) for j in range(i + 1, 12)
         if sum(abs(a-b) for a, b in zip(vertices[i], vertices[j])) == 1]
neighbors = {i: [j if i == k else k for k, j in edges if i in (k, j)]
             for i in range(12)}
assert len(odd) == len(even) == 6 and len(edges) == 20
assert all((i < 6) != (j < 6) for i, j in edges)

def permutation(cycles):
    p = list(range(12))
    for c in cycles:
        for x, y in zip(c, c[1:] + c[:1]):
            p[x] = y
    assert sorted(p) == list(range(12))
    assert all((p[i] < 6) == (i < 6) for i in range(12))
    return p

pi = permutation([[0, 2, 5, 1], [3, 4], [6, 9, 11]])
tau = permutation([[0, 1, 3], [6, 7, 8, 10]])
composition = [tau[pi[i]] for i in range(12)]

def inverse(p):
    q = [0]*12
    for i, j in enumerate(p):
        q[j] = i
    return q

def active(p, s):
    out = [0]*12
    for i, j in enumerate(p):
        out[j] = s[i]
    return tuple(out)

def pull_inverse(p, s):
    return tuple(s[p[i]] for i in range(12))

def pow2(n):
    return Q(2**n) if n >= 0 else Q(1, 2**(-n))

def zfield(h):
    return pow2(h) + pow2(-h)

def mfield(h):
    return (pow2(h) - pow2(-h))/zfield(h)

def energy(s):
    return sum(s[i]*s[j] for i, j in edges)

states = list(product((-1, 1), repeat=12))
# Common factor 2^20 makes all unnormalized full weights positive integers.
weights = {s: 2**(energy(s) + len(edges)) for s in states}
partition = sum(weights.values())

def rn(p, s):
    return Q(weights[pull_inverse(p, s)], weights[s])

fields = [Q(1 + 2*x[0] - 3*x[1] + 5*x[2] + x[0]*x[2]) for x in vertices]

def phi(s):
    return sum(v*t for v, t in zip(s, fields))

full_checks = 0
nontrivial = 0
for s in states:
    r = rn(pi, s)
    assert r == pow2(energy(pull_inverse(pi, s)) - energy(s))
    assert rn(composition, s) == rn(tau, s)*rn(pi, pull_inverse(tau, s))
    assert active(inverse(pi), s) == pull_inverse(pi, s)
    full_checks += 3
    nontrivial += r != 1
assert nontrivial > 0
assert sum(weights[s]*rn(pi, s) for s in states) == partition
for degree in range(5):
    assert sum(weights[s]*rn(pi, s)*phi(s)**degree for s in states) == \
           sum(weights[s]*phi(active(pi, s))**degree for s in states)
    full_checks += 1

odd_states = list(product((-1, 1), repeat=6))
even_states = list(product((-1, 1), repeat=6))
odd_weights = {w: sum(weights[w + t] for t in even_states) for w in odd_states}

def odd_action(p, w):
    out = [0]*6
    for i in range(6):
        out[p[i]] = w[i]
    return tuple(out)

def h(e, w):
    return sum(w[y] for y in neighbors[e])

def retained_rn(p, w):
    back = tuple(w[p[i]] for i in range(6))
    return Q(odd_weights[back], odd_weights[w])

marginal_checks = 0
conditional_checks = 0
predictor_checks = 0
wrong_old_predictor_records = 0
pinv = inverse(pi)
for w in odd_states:
    z = Q(1)
    cosh_ratio = Q(1)
    back = tuple(w[pi[i]] for i in range(6))
    for e in range(6, 12):
        z *= zfield(h(e, w))
        cosh_ratio *= zfield(h(e, back))/zfield(h(e, w))
    assert odd_weights[w] == pow2(len(edges))*z
    exact_projection = sum(weights[w+t]*rn(pi, w+t) for t in even_states)/odd_weights[w]
    assert exact_projection == retained_rn(pi, w) == cosh_ratio
    assert retained_rn(composition, w) == \
           retained_rn(tau, w)*retained_rn(pi, tuple(w[tau[i]] for i in range(6)))
    marginal_checks += 3

    changed_weights = {t: weights[pull_inverse(pi, w+t)] for t in even_states}
    changed_total = sum(changed_weights.values())
    means = {u: mfield(sum(w[pi[y]] for y in neighbors[pinv[u]]))
             for u in range(6, 12)}
    for u in range(6, 12):
        assert Q(sum(changed_weights[t]*t[u-6] for t in even_states), changed_total) == means[u]
        conditional_checks += 1
    for u, v in combinations(range(6, 12), 2):
        assert Q(sum(changed_weights[t]*t[u-6]*t[v-6] for t in even_states), changed_total) == means[u]*means[v]
        conditional_checks += 1
    deformed_predictor = sum(w[y]*fields[y] for y in range(6)) + \
                         sum(means[u]*fields[u] for u in range(6, 12))
    old_predictor = sum(w[y]*fields[y] for y in range(6)) + \
                    sum(mfield(h(u, w))*fields[u] for u in range(6, 12))
    assert Q(sum(changed_weights[t]*phi(w+t) for t in even_states), changed_total) == deformed_predictor
    old_record = tuple(w[pi[i]] for i in range(6))
    assert odd_action(pi, old_record) == w
    conditional_pullback = Q(sum(weights[old_record+t]*phi(active(pi, old_record+t))
                                for t in even_states), odd_weights[old_record])
    assert conditional_pullback == deformed_predictor
    predictor_checks += 2
    wrong_old_predictor_records += old_predictor != deformed_predictor
assert wrong_old_predictor_records > 0

# A small rational doubly stochastic matrix checks only the matching routine;
# RF5--8 prove the geometry and Hall condition independently of this example.
n = 7
mix = [(1, Q(1, 2)), (2, Q(1, 3)), (4, Q(1, 6))]
matrix = [[sum(q for shift, q in mix if j == (i+shift) % n)
           for j in range(n)] for i in range(n)]
assert all(sum(row) == 1 for row in matrix)
assert all(sum(matrix[i][j] for i in range(n)) == 1 for j in range(n))
hall_subsets = 0
for size in range(1, n+1):
    for rows in combinations(range(n), size):
        cols = {j for i in rows for j in range(n) if matrix[i][j] > 0}
        assert len(cols) >= len(rows)
        hall_subsets += 1
matching = {}
def augment(i, seen):
    for j in range(n):
        if matrix[i][j] <= 0 or j in seen:
            continue
        seen.add(j)
        if j not in matching or augment(matching[j], seen):
            matching[j] = i
            return True
    return False
assert all(augment(i, set()) for i in range(n))
assert sorted(matching.values()) == list(range(n))
assert all(matrix[i][j] > 0 for j, i in matching.items())

report = {
    "status": "PASS",
    "arithmetic": "exact rational; beta=log(2)",
    "graph": "3 x 2 x 2 free-boundary NN box",
    "vertices": len(vertices), "edges": len(edges), "full_states": len(states),
    "full_rn_orientation_cocycle_and_moment_checks": full_checks,
    "nonunit_full_rn_states": nontrivial,
    "odd_marginal_cosh_cocycle_checks": marginal_checks,
    "deformed_even_conditional_first_and_second_moment_checks": conditional_checks,
    "deformed_predictor_and_pullback_checks": predictor_checks,
    "records_where_original_predictor_differs": wrong_old_predictor_records,
    "finite_hall_subsets_checked": hall_subsets,
    "scope": "finite algebra and matching routine only; no critical, geometric-overlap, continuum or density-cancellation inference"
}
Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
