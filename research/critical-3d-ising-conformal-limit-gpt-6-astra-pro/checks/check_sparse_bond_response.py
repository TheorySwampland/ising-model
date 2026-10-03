"""Exact regression for source-adapted bond dilution and harmonic-cut escape.

Run with uv run --offline python checks/check_sparse_bond_response.py.
The analytic result uses the attributed CJN monotonicity theorem, not these tests.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
import hashlib
import itertools
import json
from math import comb
from pathlib import Path

BASELINE = '8f945715910d29656dbd33a5b10218582fdba9b7'
COUNTS: dict[str, int] = defaultdict(int)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def quadratic(v, matrix):
    return sum((v[i] * matrix[i][j] * v[j]
                for i in range(len(v)) for j in range(len(v))), Q(0))


def spin_model(n, edges, weights, removed=0):
    """Full-support integer spin weights, with exact independently deleted graphs."""
    active = [i for i in range(n) if not (removed >> i & 1)]
    rows = []
    for signs in itertools.product((-1, 1), repeat=len(active)):
        s = [0] * n
        for i, sign in zip(active, signs):
            s[i] = sign
        mass = 1
        for i, j, t in edges:
            if s[i] and s[j]:
                mass *= t.denominator + t.numerator * s[i] * s[j]
        magnet = sum((weights[i] * s[i] for i in range(n)), Q(0))
        rows.append((tuple(s), mass, magnet))
    norm = sum(mass for _, mass, _ in rows)
    require(norm > 0, 'positive partition sum')
    COUNTS['spin_configurations'] += len(rows)

    def ex(fn):
        return sum((Q(mass, norm) * fn(s, magnet) for s, mass, magnet in rows), Q(0))

    g = [[ex(lambda s, m, i=i, j=j: s[i] * s[j]) for j in range(n)] for i in range(n)]
    f = [ex(lambda s, m, i=i: m * s[i]) for i in range(n)]
    v = ex(lambda s, m: m * m)
    defect = 3 * v * v - ex(lambda s, m: m**4)
    return ex, g, f, v, defect


def source_law(n, edges, weights, g, variance):
    """Untruncated doubled-current support/parity sum; independent of spin tables."""
    totals = defaultdict(int)
    marked = defaultdict(Q)
    for labels in itertools.product(range(3), repeat=len(edges)):
        parent = list(range(n))

        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        mass = 1
        boundary = 0
        for kind, (i, j, t) in zip(labels, edges):
            a, b = t.numerator, t.denominator
            mass *= (b*b-a*a, 2*a*a, 2*a*b)[kind]
            if kind:
                parent[root(i)] = root(j)
            if kind == 2:
                boundary ^= (1 << i) | (1 << j)
        if not mass:
            continue
        components = defaultdict(int)
        for i in range(n):
            components[root(i)] |= 1 << i
        mass *= 2**len(components)
        totals[boundary] += mass
        if boundary == 0:
            for i in range(n):
                marked[components[root(i)]] += mass * weights[i]**2
        elif boundary.bit_count() == 2:
            i, j = [i for i in range(n) if boundary >> i & 1]
            require(root(i) == root(j), 'two odd sources in the same component')
            marked[components[root(i)]] += 2 * mass * weights[i] * weights[j]
        COUNTS['current_support_parity_states'] += 1
    z = totals[0]
    for i in range(n):
        for j in range(n):
            require(Q(totals[(1 << i) ^ (1 << j)], z) == g[i][j], 'current/spin normalization')
            COUNTS['current_spin_normalizers'] += 1
    law = {s: p / (z * variance) for s, p in marked.items() if p}
    require(sum(law.values()) == 1, 'source law mass')
    return law


def analyze(name, n, edges, weights):
    ex, g, f, v, defect = spin_model(n, edges, weights)
    law = source_law(n, edges, weights, g, v)
    m = len(edges)
    endpoint_masks = [(1 << i) | (1 << j) for i, j, _ in edges]
    hit = [sum((mass for s, mass in law.items() if s & mask), Q(0)) for mask in endpoint_masks]
    hit2 = [[sum((mass for s, mass in law.items()
                  if s & endpoint_masks[e] and s & endpoint_masks[t]), Q(0))
             for t in range(m)] for e in range(m)]
    for i in range(n):
        probability = sum((mass for s, mass in law.items() if s >> i & 1), Q(0))
        require(probability == f[i]**2/v, 'one visit identity')
        COUNTS['one_visit_identities'] += 1
    loss = Q(0)
    for s, mass in law.items():
        _, _, _, vs, _ = spin_model(n, edges, weights, removed=s)
        loss += mass * (v-vs)
    require(loss == defect/(2*v), 'physical mean deletion loss')
    COUNTS['source_deletion_identities'] += 1

    qe = [ex(lambda s, x, i=i, j=j: x*x*s[i]*s[j])-v*g[i][j] for i, j, _ in edges]
    P = [[Q(0)]*m for _ in range(m)]
    R = [[Q(0)]*m for _ in range(m)]
    for e, (i, j, _) in enumerate(edges):
        require(0 <= qe[e] <= 2*f[i]*f[j], 'source energy covariance bound')
        require(v*hit[e] >= max(f[i]**2, f[j]**2), 'incident hit lower bound')
        COUNTS['first_response_checks'] += 1
        for t, (k, l, _) in enumerate(edges):
            P[e][t] = (f[i]*f[k]*g[j][l] + f[i]*f[l]*g[j][k]
                       + f[j]*f[k]*g[i][l] + f[j]*f[l]*g[i][k])
            R[e][t] = sum((f[a]*g[a][b]*f[b] for a in (i,j) for b in (k,l)), Q(0))
            # Independent triple-cumulant expansion in the original spin law.
            be = g[i][j]; bt = g[k][l]
            e_me = ex(lambda s, x: x*x*s[i]*s[j])
            e_mt = ex(lambda s, x: x*x*s[k]*s[l])
            e_et = ex(lambda s, x: s[i]*s[j]*s[k]*s[l])
            hessian = (ex(lambda s, x: x*x*s[i]*s[j]*s[k]*s[l])
                       -e_me*bt-e_mt*be-v*e_et+2*v*be*bt)
            dfi = ex(lambda s, x: x*s[i]*s[k]*s[l])-f[i]*bt
            dfj = ex(lambda s, x: x*s[j]*s[k]*s[l])-f[j]*bt
            derivative_u4 = hessian-2*(dfi*f[j]+f[i]*dfj)
            require(derivative_u4 <= 0, 'CJN derivative sign (finite regression only)')
            require(hessian <= 2*P[e][t], 'four-chain Hessian upper bound')
            if e == t:
                require(hessian == -2*be*qe[e] <= 0, 'same-edge Hessian cancellation')
            require(v*hit2[e][t] <= 2*R[e][t], 'two incident hits upper bound')
            COUNTS['hessian_and_hit_checks'] += 1

    onsite = 2*sum(weights[i]**2*f[i]**2 for i in range(n))
    require(0 <= onsite <= defect, 'isolated source contribution')
    # a_e=tanh(K_e)/2 is rational and <= K_e.  Also test proper edge subsets.
    profiles = [[t/Q(2) for _, _, t in edges]]
    if m > 1:
        profiles.append([t/Q(3) if e%2 == 0 else Q(0) for e,(_,_,t) in enumerate(edges)])
    examples = []
    for amplitudes in profiles:
        observed = sorted({i for e,(i,j,_) in enumerate(edges) if amplitudes[e]>0 for i in (i,j)})
        if not observed:
            continue
        A = sum(f[i]**4 for i in observed)
        c = [[g[i][j]**2 for j in observed] for i in observed]
        # Exact nonnegative symmetric row-sum upper bound, never a rounded eigenvalue.
        B = max(map(sum, c))
        degree = [sum(amplitudes[e] for e,(i,j,_) in enumerate(edges) if x in (i,j)) for x in observed]
        kappa = max(degree)
        rho = [f[i]**2 for i in observed]
        matrix = [[sum(amplitudes[e] for e,(a,b,_) in enumerate(edges)
                       if {i,j} == {a,b}) if i != j else Q(0)
                   for j in observed] for i in observed]
        kr = [sum(matrix[i][j]*rho[j] for j in range(len(observed))) for i in range(len(observed))]
        dr = [degree[i]*rho[i] for i in range(len(observed))]
        require(quadratic(dr,c) <= B*kappa*kappa*A, 'row weighted bubble bound')
        require(quadratic(kr,c) <= B*kappa*kappa*A, 'adjacency weighted bubble bound')
        cross = sum(amplitudes[e]*amplitudes[t]*P[e][t]*R[e][t]
                    for e in range(m) for t in range(m) if e != t)
        require(cross <= 4*kappa*kappa*B*A, 'compressed response diagram')
        COUNTS['diagram_compression_checks'] += 3
        linear = [amplitudes[e]*max(f[i]**2,f[j]**2)*qe[e]
                  for e,(i,j,_) in enumerate(edges)]
        cost = [[4*amplitudes[e]*amplitudes[t]*P[e][t]*R[e][t] if e!=t else Q(0)
                 for t in range(m)] for e in range(m)]
        energy = sum(linear)
        require(energy <= 2*kappa*A, 'response efficiency bound')

        def bound(probs):
            return onsite+2*sum(probs[e]*linear[e] for e in range(m))-sum(
                probs[e]*probs[t]*cost[e][t] for e in range(m) for t in range(m))

        probability_profiles = [[p]*m for p in (Q(0),Q(1,100),Q(1,8),Q(1,2),Q(1))]
        probability_profiles.append([Q(e+1,m+1) for e in range(m)])
        denominator = 16*kappa*kappa*B*A
        optimizer = min(Q(1),energy/denominator) if denominator else Q(0)
        probability_profiles.append([optimizer]*m)
        for probs in probability_profiles:
            sharp = (onsite+2*v*sum(probs[e]*amplitudes[e]*hit[e]*qe[e] for e in range(m))
                     -2*v*sum(probs[e]*probs[t]*amplitudes[e]*amplitudes[t]*hit2[e][t]*P[e][t]
                              for e in range(m) for t in range(m) if e!=t))
            require(defect >= sharp >= bound(probs), 'geometry-aware and original-correlation minorants')
            if len(set(probs)) <= 1:
                p = probs[0] if probs else Q(0)
                coarse = onsite+2*p*energy-16*p*p*kappa*kappa*B*A
                require(bound(probs) >= coarse, 'uniform scalar minorant')
            COUNTS['full_probability_minorants'] += 1

        # Conditional-expectation rounding is exact for the multi-affine certificate.
        probs = [optimizer]*m
        start_bound = bound(probs)
        for e in range(m):
            before = bound(probs)
            coefficient = 2*linear[e]-2*sum(cost[e][t]*probs[t] for t in range(m))
            probs[e] = Q(int(coefficient >= 0))
            require(bound(probs) >= before, 'deterministic coordinate rounding')
            COUNTS['rounding_steps'] += 1
        require(defect >= bound(probs) >= start_bound, 'rounded certificate')
        best = max((bound(bits) for bits in itertools.product((Q(0),Q(1)),repeat=m)), default=onsite)
        require(best >= bound(probs), 'exhaustive vertex bound')
        COUNTS['enumerated_probability_vertices'] += 2**m
        examples.append({'observed_vertices':observed, 'row_bound_B':str(B), 'kappa':str(kappa),
                         'bond_response':str(energy), 'onsite':str(onsite),
                         'uniform_probability':str(optimizer),
                         'scalar_lower':str(onsite+2*optimizer*energy-denominator*optimizer**2),
                         'rounded_lower':str(bound(probs)), 'best_vertex_lower':str(best)})

    # Fully discrete attenuation: tanh(g_e)=t_e/2, so g_e>=t_e/2.
    # Exact endpoint losses dominate the displayed rational-amplitude minorants.
    amp = [t/Q(2) for _,_,t in edges]
    weak_variances = {}
    for mask in range(1<<m):
        weak = []
        for e,(i,j,t) in enumerate(edges):
            a = amp[e]
            weak.append((i,j,(t-a)/(1-t*a) if mask>>e&1 else t))
        _, _, _, val, _ = spin_model(n,weak,weights)
        weak_variances[mask] = val
    for s in law:
        incident = sum(1<<e for e,mask in enumerate(endpoint_masks) if s&mask)
        sub = incident
        while True:
            beta = sum(amp[e]*qe[e] for e in range(m) if sub>>e&1)
            beta -= sum(amp[e]*amp[t]*P[e][t] for e in range(m) for t in range(m)
                        if e!=t and sub>>e&1 and sub>>t&1)
            require(v-weak_variances[sub] >= beta, 'exact finite attenuation lower comparison')
            COUNTS['finite_attenuation_checks'] += 1
            if sub==0:break
            sub=(sub-1)&incident
    return {'model':name,'variance':str(v),'raw_fourth_defect':str(defect),'profiles':examples}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    models=[
        ('isolated',1,[],[2]),
        ('edge',2,[(0,1,Q(1,2))],[1,1]),
        ('single_source_edge',2,[(0,1,Q(3,4))],[0,1]),
        ('path_hidden',3,[(0,1,Q(1,2)),(1,2,Q(1,3))],[1,0,2]),
        ('triangle',3,[(0,1,Q(1,3)),(1,2,Q(1,2)),(2,0,Q(1,4))],[1,2,1]),
        ('star',4,[(0,i,Q(1,2)) for i in (1,2,3)],[1,1,2,1]),
        ('square',4,[(i,j,Q(1,3)) for i,j in ((0,1),(1,2),(2,3),(3,0))],[1]*4),
        ('square_leaf',5,[(i,j,Q(1,3)) for i,j in ((0,1),(1,2),(2,3),(3,0),(3,4))],[1,0,1,2,1]),
        ('shared_squares',6,[(i,j,Q(1,3)) for i,j in ((0,1),(1,2),(2,3),(3,0),(2,4),(4,5),(5,3))],[1,1,0,1,2,1]),
        ('disconnected_zero',4,[(0,1,Q(1,2)),(1,2,Q(0)),(2,3,Q(1,3))],[1,1,2,0]),
    ]
    examples=[analyze(*model) for model in models]
    # A growing parallel interface: every fixed cut-order contribution vanishes.
    cut_escape=[]
    for size in (1,2,4,16,64,256):
        p=Q(1,9)
        orders=[Q(comb(size,k))*p**k*(1-p)**(size-k) for k in range(size+1)]
        require(sum(orders)==1, 'binomial support mass')
        require(sum(orders[1:])==1-(1-p)**size, 'all-order harmonic contact')
        q=Q(1,3)
        captured=q*sum(orders[k]*(Q(k,size*size+k)+(Q(size*size,size*size+k) if k<=2 else Q(0))) for k in range(1,size+1))
        gate_connection=q*(1-orders[0])
        require(captured <= q/Q(size)+q*sum(orders[1:3]), 'gated fixed-cut escape bound')
        fixed_metric_mass=q*sum(orders[k]*(Q(k,1+k)+(Q(1,1+k) if k<=2 else Q(0))) for k in range(1,size+1))
        require(0 <= captured <= gate_connection and 0 <= fixed_metric_mass <= gate_connection, 'valid cut truncations')
        cut_escape.append({'parallel_edges':size,'connection':str(1-orders[0]),
                           'first_two_orders':str(sum(orders[1:3])),
                           'parallel_rearranged_first_lower':str((size*p/(1-p))/(1+size*p/(1-p))),
                           'gate_connection':str(gate_connection),
                           'gate_small_metric_captured':str(captured),
                           'gate_small_metric_lower':str(captured/(1-gate_connection+captured)),
                           'gate_unit_metric_captured':str(fixed_metric_mass)})
        COUNTS['gate_metric_checks']+=2
        COUNTS['parallel_interface_identities']+=2
    require(examples[2]['profiles'][0]['bond_response']=='0', 'single-site zero response guard')
    require(examples[2]['profiles'][0]['onsite']==examples[2]['raw_fourth_defect'], 'single-site exact onsite term')
    require(examples[0]['raw_fourth_defect']=='32', 'isolated fourth defect')
    guards={'single_site_source_has_zero_bond_response':True,
            'independent_spins_have_exact_onsite_defect':True,
            'thermal_and_channel_probabilities_are_distinct':True}
    report={'baseline':BASELINE,'arithmetic':'Exact integer/Fraction spin, current, Hessian, diagram and finite-attenuation comparisons.',
            'models':len(models),'counts':dict(sorted(COUNTS.items())),
            'examples':examples,'parallel_interface':cut_escape,'guards':guards,
            'all_checks_passed':True,
            'scope':'Finite regressions support the written source-localized dilution proof. CJN is an attributed primary input. No lower bound on critical bond response or conformal limit is certified.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    data=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(data)
    print(data)


if __name__=='__main__':
    main()
