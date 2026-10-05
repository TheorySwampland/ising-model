"""Exact finite checks for colored-FK boundary control and overlap saturation.

Run: uv run --offline python checks/check_overlap_buffer_saturation.py
No simulation, floating signs, fitted critical parameter or infinite-volume test.
The infinite-volume conclusion is proved in the accompanying note.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from pathlib import Path
import hashlib
import json

from check_adaptive_overlap_defect import Model, induced, submasks

UNIT = Path(__file__).resolve().parents[1]
COUNTS: Counter[str] = Counter()


def need(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def components(n: int, edges: tuple, mask: int):
    roots = list(range(n))
    def root(x):
        while roots[x] != x:
            x = roots[x]
        return x
    for e, (i, j, _) in enumerate(edges):
        if mask >> e & 1:
            ri, rj = root(i), root(j)
            roots[ri] = rj
    blocks = defaultdict(int)
    for i in range(n):
        blocks[root(i)] |= 1 << i
    parts = tuple(sorted(blocks.values()))
    lookup = [next(S for S in parts if S >> i & 1) for i in range(n)]
    return parts, lookup


def colored_fk(h: Model):
    """Sum the joint eta/bond law using integer edge weights, colors integrated."""
    joint = []
    weights = [0]*h.size
    fnum = [0]*h.size; knum = [0]*h.size; cross = [0]*h.size
    pair = [[0]*h.n for _ in range(h.n)]
    for eta in range(h.size):
        active = sum(1 << e for e, (i, j, _) in enumerate(h.edges)
                     if (eta >> i & 1) == (eta >> j & 1))
        for bonds in submasks(active):
            parts, lookup = components(h.n, h.edges, bonds)
            mass = 1 << len(parts)
            for e, (_, _, t) in enumerate(h.edges):
                a, b = t.numerator, t.denominator
                mass *= (4*a*b if bonds >> e & 1 else
                         (b-a)**2 if active >> e & 1 else b*b-a*a)
            if not mass:
                continue
            plus = minus = 0
            for S in parts:
                ws = sum(h.w[i] for i in range(h.n) if S >> i & 1)
                if S & eta:
                    minus += ws*ws
                else:
                    plus += ws*ws
            weights[eta] += mass
            fnum[eta] += mass*plus; knum[eta] += mass*minus
            cross[eta] += mass*plus*minus
            for i in range(h.n):
                for j in range(h.n):
                    if lookup[i] == lookup[j]:
                        pair[i][j] += mass
            joint.append((eta, bonds, lookup, mass))
    need(sum(weights) == h.Z*h.Z, 'exact double-spin partition normalizer')
    for eta in range(h.size):
        f, k = h.means(h.full, eta)
        need(weights[eta] == h.P[eta], 'independent replica versus colored-FK overlap mass')
        need(Q(fnum[eta], weights[eta]) == f and Q(knum[eta], weights[eta]) == k,
             'conditional domain second moments')
        need(Q(cross[eta], weights[eta]) == f*k, 'conditional two-color factorization')
        COUNTS['color_conditional_identities'] += 4
    for i in range(h.n):
        for j in range(h.n):
            need(Q(pair[i][j], h.Z*h.Z) == Q(h.gnum[(1 << i) ^ (1 << j)], h.Z),
                 'colored-FK connectivity equals original spin correlation')
            COUNTS['connectivity_identities'] += 1
    COUNTS['integer_colored_bond_states'] += len(joint)
    return joint


def plus_magnetizations(h: Model, U: int):
    sites = [i for i in range(h.n) if U >> i & 1]
    nums = dict.fromkeys(sites, 0); Z = 0
    for signs in product((-1, 1), repeat=len(sites)):
        sigma = dict(zip(sites, signs))
        mass = prod(t.denominator+t.numerator*sigma.get(i, 1)*sigma.get(j, 1)
                    for i, j, t in h.edges if (U >> i & 1) or (U >> j & 1))
        Z += mass
        for i in sites:
            nums[i] += mass*sigma[i]
    return {i: Q(x, Z) for i, x in nums.items()}



def colored_wired_magnetizations(h: Model, U: int, active: int):
    """Doubled-coupling active domain with active exterior spins fixed plus."""
    sites = [i for i in range(h.n) if (U & active) >> i & 1]
    nums = dict.fromkeys(sites, 0); Z = 0
    for signs in product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sites, signs)); mass = 1
        for i, j, t in h.edges:
            if (active >> i & 1) and (active >> j & 1) and ((U >> i & 1) or (U >> j & 1)):
                a, b = t.numerator, t.denominator
                mass *= b*b+a*a+2*a*b*spin.get(i, 1)*spin.get(j, 1)
        Z += mass
        for i in sites:
            nums[i] += mass*spin[i]
    return {i: Q(x, Z) for i, x in nums.items()}


def local_reference(h: Model, U: int, eta: int, support: int):
    sites = [i for i in range(h.n) if U >> i & 1]
    targets = [i for i in range(h.n) if support >> i & 1]
    masses = defaultdict(int)
    for signs in product((-1, 1), repeat=len(sites)):
        sigma = dict(zip(sites, signs)); mass = 1
        for i, j, t in h.edges:
            if (U >> i & 1) and (U >> j & 1) and ((eta >> i & 1) == (eta >> j & 1)):
                a, b = t.numerator, t.denominator
                mass *= b*b+a*a+2*a*b*sigma[i]*sigma[j]
        key = tuple(sigma[i] for i in targets) + tuple(sigma[i]*(1-2*(eta >> i & 1)) for i in targets)
        masses[key] += mass
    total = sum(masses.values())
    return {k: Q(v, total) for k, v in masses.items()}


def actual_joint(h: Model, U: int, support: int):
    targets = [i for i in range(h.n) if support >> i & 1]
    out = defaultdict(int)
    for s in range(h.size):
        left = tuple(1-2*(s >> i & 1) for i in targets)
        for t in range(h.size):
            right = tuple(1-2*(t >> i & 1) for i in targets)
            out[((s ^ t) & U, left+right)] += h.W[s]*h.W[t]
    return out


def check_buffer(h: Model, joint: list, U: int, do_tv: bool = True):
    support = sum(1 << i for i, w in enumerate(h.w) if w)
    need(support & ~U == 0, 'source support retained in buffer')
    outside = h.full ^ U; W = sum(h.w)
    mp = plus_magnetizations(h, U)
    plus_esc = dict.fromkeys(mp, 0); minus_esc = dict.fromkeys(mp, 0)
    for eta, _, lookup, mass in joint:
        for i in mp:
            if lookup[i] & outside:
                (minus_esc if eta >> i & 1 else plus_esc)[i] += mass
    for i in mp:
        need(Q(plus_esc[i], h.Z*h.Z) <= mp[i], 'plus colored escape <= original plus magnetization')
        need(Q(minus_esc[i], h.Z*h.Z) <= mp[i], 'minus colored escape <= original plus magnetization')
        COUNTS['finite_escape_inequalities'] += 2
    if h.n <= 5:
        wired = [dict.fromkeys(mp, Q(0)) for _ in range(2)]
        for eta in range(h.size):
            probability = Q(h.P[eta], h.Z*h.Z)
            for color, active in enumerate((h.full ^ eta, eta)):
                for i, m in colored_wired_magnetizations(h, U, active).items():
                    wired[color][i] += probability*m
        for color in range(2):
            for i in mp:
                need(wired[color][i] <= mp[i], 'averaged doubled-domain wired magnetization bound')
                COUNTS['averaged_color_wired_bounds'] += 1
    loss_plus = loss_minus = Q(0)
    for eta in range(h.size):
        probability = Q(h.P[eta], h.Z*h.Z)
        f, k = h.means(h.full, eta)
        _, fu = induced(h.n, h.edges, h.w, U & (h.full ^ eta), doubled=True)
        _, ku = induced(h.n, h.edges, h.w, U & eta, doubled=True)
        need(f >= fu and k >= ku, 'free domain monotone source second moments')
        loss_plus += probability*(f-fu); loss_minus += probability*(k-ku)
        COUNTS['domain_second_moment_comparisons'] += 2
    boundary = sum(h.w[i]*mp[i] for i in mp)
    need(loss_plus <= W*boundary and loss_minus <= W*boundary, 'averaged source weighted boundary error')
    error = h.delta - h.certs[U]
    bound = 8*W**3*boundary/(h.v*h.v)
    need(0 <= error <= bound, 'certificate remainder boundary estimate')
    need(error <= 1, 'physical normalized defect cap')
    COUNTS['certificate_remainder_bounds'] += 1
    tv = None
    if do_tv:
        actual = actual_joint(h, U, support)
        reference = {}
        for etaU, (mass, _, _) in h.tabs[U].items():
            law = local_reference(h, U, etaU, support)
            for key, p in law.items():
                reference[etaU, key] = mass*p
        tv = sum(abs(Q(actual.get(key, 0))-reference.get(key, 0))
                 for key in set(actual)|set(reference))/(2*h.Z*h.Z)
        need(tv <= 2*sum(mp[i] for i in mp if support >> i & 1), 'full local posterior average TV bound')
        COUNTS['complete_local_posterior_tv_bounds'] += 1
    return {'model': h.name, 'buffer': U, 'delta': str(h.delta), 'certificate': str(h.certs[U]),
            'remainder': str(error), 'boundary_bound': str(bound), 'average_tv': str(tv)}


def plus_tilt_ratios():
    """Check the monotone insertion ratios used in the two-color comparison."""
    n = 4; edges = ((0,1,Q(1,3)), (1,2,Q(1,2)), (2,3,Q(1,4)), (3,0,Q(1,3)))
    for u, v in combinations(range(n), 2):
        for d in (Q(1,5), Q(1,2)):
            vals = []
            for S in range(1 << n):
                if not ((S >> u & 1) and (S >> v & 1)):
                    vals.append(Q(1)); continue
                w = tuple(int(i == u)+int(i == v) for i in range(n))
                _, var = induced(n, edges, w, S, doubled=True)
                g = (var-2)/2
                vals.append((1+d*d+2*d*g)/(1-d*d))
            for S in range(1 << n):
                for T in range(1 << n):
                    if S & ~T == 0:
                        need(vals[S] <= vals[T], 'positive plus-only bond tilt is increasing in agreement set')
                        COUNTS['plus_sector_tilt_comparisons'] += 1


def run():
    cases = [
        Model('independent3',3,(),(1,2,1)),
        Model('edge',2,((0,1,Q(1,2)),),(1,0)),
        Model('path4',4,tuple((i,i+1,Q(1,3)) for i in range(3)),(0,1,1,0)),
        Model('cycle4',4,((0,1,Q(1,3)),(1,2,Q(1,2)),(2,3,Q(1,4)),(3,0,Q(1,2))),(1,0,2,0)),
        Model('star5',5,tuple((0,i,Q(1,2)) for i in range(1,5)),(0,1,1,1,1)),
        Model('hidden_loop5',5,((0,1,Q(1,2)),(1,2,Q(1,3)),(2,0,Q(1,4)),(2,3,Q(2,5)),(3,4,Q(1,3)),(4,0,Q(1,4))),(1,0,1,0,1)),
        Model('disconnected5',5,((0,1,Q(1,3)),(2,3,Q(1,2))),(1,0,1,0,1)),
        Model('parallel4',4,((0,1,Q(1,3)),(0,1,Q(1,2)),(1,2,Q(1,4)),(2,3,Q(1,3))),(1,1,0,0)),
        Model('cycle8_buffer',8,tuple((i,(i+1)%8,Q(1,8)) for i in range(8)),(1,1,1,0,0,0,0,0)),
        Model('subdivided_star9',9,tuple((0,i,Q(1,32)) for i in range(1,5))+tuple((i,i+4,Q(1,32)) for i in range(1,5)),(0,0,0,0,0,1,1,1,1)),
    ]
    rows = []
    for h in cases:
        COUNTS['finite_models'] += 1
        joint = colored_fk(h)
        support = sum(1 << i for i,w in enumerate(h.w) if w)
        if h.n <= 5:
            buffers = [U for U in range(h.size) if support & ~U == 0]
        elif h.n == 8:
            buffers = [support, 0b11011111, h.full]
        else:
            buffers = [support, h.full ^ 1, h.full]
        for U in buffers:
            rows.append(check_buffer(h,joint,U, do_tv=True))
    plus_tilt_ratios()
    need(any(Q(r['remainder']) > 0 for r in rows), 'nonzero finite residual examples retained')
    need(all(Q(r['remainder']) == 0 for r in rows if r['buffer'] == (1 << next(h.n for h in cases if h.name == r['model']))-1),
         'finite full observation saturation')
    return {'all_exact_checks_passed':True,
            'arithmetic':'Integer colored-FK states, independent replica sums, rational induced Ising and plus-boundary calculations. No numerical critical or infinite-volume verification.',
            'counts':dict(sorted(COUNTS.items())), 'examples':rows,
            'scope':'Finite boundary domination, exact posterior/certificate comparisons and monotone plus-sector reweighting. Critical disintegration and saturation use the written proof and ADS zero magnetization.',
            'proof_sha256':hashlib.sha256((UNIT/'work/overlap-buffer-saturation.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == '__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
