#!/usr/bin/env python3
"""Exact finite checks for MF10, MF13, MF15, MF16 and MF18.
No critical parameter or infinite-volume estimate is inferred.
Run: uv run --no-project python check/metric_field_response.py
"""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from pathlib import Path
import json

spins = list(product((-1, 1), repeat=6))
index = {s: j for j, s in enumerate(spins)}
masks = list(range(64))
odd_masks = [m for m in masks if m.bit_count() % 2]

def prod(xs):
    out = F(1)
    for x in xs:
        out *= x
    return out

def char(s, mask):
    return prod(s[j] for j in range(6) if mask >> j & 1)

def permute_values(vals, perm):
    return [vals[index[tuple(s[perm[j]] for j in range(6))]] for s in spins]

def axis_perm(pi):
    return [2 * pi[i] + sign for i in range(3) for sign in (0, 1)]

cube = [axis_perm(pi) for pi in permutations(range(3))]
within = []
for bits in product((0, 1), repeat=3):
    within.append([2 * i + (sign ^ bits[i]) for i in range(3) for sign in (0, 1)])

def average(vals, group):
    transformed = [permute_values(vals, p) for p in group]
    return [sum(row[j] for row in transformed) / len(group) for j in range(64)]

def rank(columns):
    if not columns:
        return 0
    matrix = [[F(c[i]) for c in columns] for i in range(64)]
    r = 0
    for col in range(len(columns)):
        pivot = next((i for i in range(r, 64) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        d = matrix[r][col]
        matrix[r] = [x / d for x in matrix[r]]
        for i in range(r + 1, 64):
            if matrix[i][col]:
                d = matrix[i][col]
                matrix[i] = [x - d * y for x, y in zip(matrix[i], matrix[r])]
        r += 1
    return r

walsh = [[char(s, mask) for s in spins] for mask in odd_masks]
axis_invariant = [average(vals, within) for vals in walsh]
scalar = [average(vals, cube) for vals in axis_invariant]
nonscalar = [[x - y for x, y in zip(v, p)] for v, p in zip(axis_invariant, scalar)]
transpositions = []
for i, j in combinations(range(3), 2):
    pi = list(range(3))
    pi[i], pi[j] = pi[j], pi[i]
    transpositions.append(axis_perm(pi))
ranges = [[x - y for x, y in zip(v, permute_values(v, tau))]
          for v in axis_invariant for tau in transpositions]
ranks = {
    "axis_invariant_spin_odd": rank(axis_invariant),
    "cubic_scalar": rank(scalar),
    "nonscalar": rank(nonscalar),
    "transposition_ranges": rank(ranges),
}
assert ranks == {"axis_invariant_spin_odd": 13, "cubic_scalar": 4,
                 "nonscalar": 9, "transposition_ranges": 9}

rv, rw = [2, 3, 0, 1, 4, 5], [3, 2, 1, 0, 4, 5]
double_odd = []
for v in walsh:
    vr, wr = permute_values(v, rv), permute_values(v, rw)
    vwr = permute_values(vr, rw)
    double_odd.append([(a-b-c+d)/4 for a,b,c,d in zip(v,vr,wr,vwr)])
assert rank(double_odd) == 6

def fields(s):
    return [s[2*i] + s[2*i+1] for i in range(3)]

def exp_h(s, qs):
    return prod(F(q) ** (z // 2) for q, z in zip(qs, fields(s)))

def mean_from_exp(z):
    return (z*z-1)/(z*z+1)

qs0 = (4, 4, 4)  # exp(2 beta)=4; not beta_c.
qs1 = (8, 2, 4)  # finite traceless anisotropy in logarithmic couplings.
means0 = [mean_from_exp(exp_h(s, qs0)) for s in spins]
g = [(1-m*m)*(fields(s)[0]-fields(s)[1]) for s,m in zip(spins,means0)]
assert permute_values(g, rv) == [-x for x in g]
assert permute_values(g, rw) == [-x for x in g]
assert [g[index[tuple(-x for x in s)]] for s in spins] == [-x for x in g]
gtrace = [(1-m*m)*(2*fields(s)[0]-fields(s)[1]-fields(s)[2])
          for s,m in zip(spins,means0)]
assert average(gtrace, cube) == [0]*64

means1 = [mean_from_exp(exp_h(s, qs1)) for s in spins]
bar = average(means1, cube)
coeff = {mask: sum(v*char(s,mask) for s,v in zip(spins,bar))/64 for mask in masks}
assert all(coeff[m] == 0 for m in masks if m.bit_count()%2 == 0)
groups = {"S": [], "T": [], "U": [], "V": []}
for mask in odd_masks:
    degree = mask.bit_count()
    if degree == 1:
        group = "S"
    elif degree == 5:
        group = "V"
    else:
        counts = [((mask >> (2*i)) & 3).bit_count() for i in range(3)]
        group = "U" if counts == [1,1,1] else "T"
    groups[group].append(mask)
assert {k:len(v) for k,v in groups.items()} == {"S":6,"T":12,"U":8,"V":6}
scalar_coeff = {}
for name, group in groups.items():
    assert len({coeff[mask] for mask in group}) == 1
    scalar_coeff[name] = coeff[group[0]]
for s, value in zip(spins, bar):
    ss = fields(s)
    pp = [s[2*i]*s[2*i+1] for i in range(3)]
    basis = {
        "S":sum(ss),
        "T":sum(pp[i]*ss[j] for i in range(3) for j in range(3) if i != j),
        "U":prod(ss),
        "V":sum(ss[i]*prod(pp[j] for j in range(3) if j != i) for i in range(3)),
    }
    assert sum(scalar_coeff[k]*basis[k] for k in basis) == value

b = F(1,7)
contact_count = 0
pure_collision_count = 0
for s,m in zip(spins,means0):
    aa = fields(s)[0]-fields(s)[1]
    gg = (1-m*m)*aa
    probs = {z: (1+z*m)/2 for z in (-1,1)}
    for n in range(1,5):
        for pure in (False, True):
            ff = [F((2,-1,3,-2)[r], r+1) for r in range(n)]
            alpha = [F(0) if pure else F(r+1,3)+F(s[r],5) for r in range(n)]
            phi = {z:[alpha[r]+b*ff[r]*z for r in range(n)] for z in (-1,1)}
            lhs = sum(probs[z]*aa*(z-m)*prod(phi[z]) for z in (-1,1))
            rhs = F(0)
            for subset in range(1,1<<n):
                jj = [r for r in range(n) if subset >> r & 1]
                k = len(jj)
                coefficient = (-1)**(k+1)*2**(k-1)*b**k*prod(ff[r] for r in jj)
                expectation = sum(probs[z]*gg*z**(k+1)*
                                  prod(phi[z][r] for r in range(n) if r not in jj)
                                  for z in (-1,1))
                rhs += coefficient*expectation
            assert lhs == rhs
            contact_count += 1
            if pure and n%2 == 0:
                assert lhs == 0
                pure_collision_count += 1

conditional_mass_checks = 0
ratios = []
weights0 = []
for s in spins:
    z0, z1 = exp_h(s, qs0), exp_h(s, qs1)
    c0, c1 = (z0+1/z0)/2, (z1+1/z1)/2
    mass = F(0)
    for spin in (-1,1):
        p0 = z0**spin/(2*c0)
        rn = (z1/z0)**spin * c0/c1
        p1 = z1**spin/(2*c1)
        assert p0*rn == p1
        mass += p0*rn
    assert mass == 1
    conditional_mass_checks += 1
    ratios.append(c1/c0)
    weights0.append(2*c0)
assert len(set(ratios)) > 1  # physical pair interpolation does change the odd marginal.
assert sum(w/sum(weights0) for w in weights0) == 1

out = {
    "status":"PASS",
    "scope":"Exact Fraction local identities and genuine seven-vertex NN-star conditional law; no continuum or critical inference.",
    "coupling_parameters":{"exp_2beta":4,"finite_anisotropic_exp_2K":qs1},
    "invariant_space_ranks":ranks,
    "double_diagonal_odd_rank":6,
    "reflection_and_spin_flip_checks":192,
    "cubic_derivative_cancellations":64,
    "scalar_walsh_orbit_sizes":{k:len(v) for k,v in groups.items()},
    "scalar_coefficients":{k:str(v) for k,v in scalar_coeff.items()},
    "scalar_reconstructions":64,
    "overlap_contact_identities":contact_count,
    "even_pure_spin_collision_cancellations":pure_collision_count,
    "normalized_fixed_odd_kernels":conditional_mass_checks,
    "actual_pair_odd_likelihood_distinct_values":len(set(ratios)),
    "arithmetic":"Fraction exact throughout; no floating point or interval inference.",
}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(out,indent=2,ensure_ascii=False))

