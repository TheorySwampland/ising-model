"""Exact checks for a weighted thermal-response metric and growing tilt windows.

Run locally: uv run --offline python checks/check_thermal_response_metric.py
The universal theorem uses the previously proved sparse-bond theorem and CJN;
finite regression does not certify these inputs or a critical scaling limit.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path

BASELINE = '99478d5e0047ded4cc5e466462a51f6b02f2c480'
COUNTS: dict[str, int] = defaultdict(int)


def require(ok: bool, why: str) -> None:
    if not ok:
        raise AssertionError(why)


def sqrt_bounds(x: Q, precision: int = 80) -> tuple[Q, Q]:
    """Provable rational lower/upper bounds, not floating square roots."""
    require(x >= 0, 'nonnegative radicand')
    den = 1 << precision
    low = isqrt((x.numerator * den * den) // x.denominator)
    a = Q(low, den)
    b = a if a*a == x else Q(low+1, den)
    require(a*a <= x <= b*b, 'root enclosure')
    return a, b


def exponential_bounds(x: Q, order: int = 42) -> tuple[Q, Q]:
    require(x >= 0 and x < order+2, 'exponential tail condition')
    term = Q(1)
    total = term
    for n in range(1, order+1):
        term *= x/n
        total += term
    nxt = term*x/(order+1)
    return total, total+nxt/(1-x/(order+2))


def cosine_bounds(x: Q, order: int = 22) -> tuple[Q, Q]:
    val = sum(((-1)**n*x**(2*n)/factorial(2*n) for n in range(order+1)), Q(0))
    err = abs(x)**(2*order+2)/factorial(2*order+2)
    return val-err, val+err


class Model:
    """Direct finite spin law using integer high-temperature factors."""
    def __init__(self, n: int, edges, source, removed: int = 0):
        self.n, self.edges, self.source, self.removed = n, tuple(edges), tuple(source), removed
        active = [i for i in range(n) if not (removed >> i & 1)]
        rows = []
        for signs in itertools.product((-1, 1), repeat=len(active)):
            spin = [0]*n
            for i, sign in zip(active, signs):
                spin[i] = sign
            weight = 1
            for i, j, t in self.edges:
                if spin[i] and spin[j]:
                    weight *= t.denominator+t.numerator*spin[i]*spin[j]
            magnet = sum((a*b for a, b in zip(source, spin)), Q(0))
            rows.append((tuple(spin), weight, magnet))
        norm = sum(row[1] for row in rows)
        require(norm > 0, 'positive spin normalizer')
        self.rows = [(s, Q(p, norm), m) for s, p, m in rows]
        COUNTS['spin_configurations'] += len(rows)
        self.G = [[self.ex(lambda s, m, i=i, j=j: s[i]*s[j]) for j in range(n)] for i in range(n)]
        self.F = [self.ex(lambda s, m, i=i: m*s[i]) for i in range(n)]
        self.V = self.ex(lambda s, m: m*m)
        self.D = 3*self.V*self.V-self.ex(lambda s, m: m**4)
        self.responses = [self.ex(lambda s, m, i=i, j=j: m*m*s[i]*s[j])-self.V*self.G[i][j]
                          for i, j, _ in self.edges]
        require(self.D >= 0, 'fourth-Ursell sign')

    def ex(self, fn):
        return sum((p*fn(s, m) for s, p, m in self.rows), Q(0))

    def variance(self, h):
        return sum((h[i]*h[j]*self.G[i][j] for i in range(self.n) for j in range(self.n)), Q(0))

    def cf_bounds(self, h, u):
        low = high = Q(0)
        for s, p, _ in self.rows:
            x = u*sum((a*b for a, b in zip(h, s)), Q(0))
            a, b = cosine_bounds(x)
            low += p*a
            high += p*b
        return low, high


def bubble(model, endpoints):
    if not endpoints:
        return Q(0), Q(0)
    r = [model.F[i]**2 for i in endpoints]
    C = [[model.G[i][j]**2 for j in endpoints] for i in endpoints]
    B = max(map(sum, C))  # Certified rational upper bound for the actual norm.
    A = sum((x*x for x in r), Q(0))
    form = sum((r[i]*C[i][j]*r[j] for i in range(len(r)) for j in range(len(r))), Q(0))
    require(A*A <= model.V**2*form, 'replica regression inequality')
    require(form <= B*A, 'row-norm quadratic bound')
    require(A <= B*model.V**2, 'source-free envelope A <= B V^2')
    COUNTS['replica_envelope_checks'] += 3
    return B, A


def response_certificate(model, amplitudes):
    require(all(a >= 0 for a in amplitudes), 'nonnegative amplitudes')
    # a <= tanh K guarantees a <= K with no transcendental acceptance.
    require(all(a <= t for a, (_, _, t) in zip(amplitudes, model.edges)), 'admissible amplitude')
    chosen = [e for e, a in enumerate(amplitudes) if a > 0 and
              not (model.removed >> model.edges[e][0] & 1) and
              not (model.removed >> model.edges[e][1] & 1)]
    endpoints = sorted({i for e in chosen for i in model.edges[e][:2]})
    B, A = bubble(model, endpoints)
    k = max((sum((amplitudes[e] for e in chosen if i in model.edges[e][:2]), Q(0))
             for i in endpoints), default=Q(0))
    energy = sum((amplitudes[e]*max(model.F[i]**2, model.F[j]**2)*model.responses[e]
                  for e, (i, j, _) in enumerate(model.edges) if e in chosen), Q(0))
    response_sq = sum((amplitudes[e]*model.responses[e]**2 for e in chosen), Q(0))
    for e, (i, j, _) in enumerate(model.edges):
        require(0 <= model.responses[e] <= 2*model.F[i]*model.F[j], 'bond response interval')
    require(response_sq <= 2*energy, 'weighted L2 dominated by weighted response')
    gap = energy-model.D
    require(gap <= 0 or gap*gap <= 16*k*k*B*A*model.D, 'endpoint-safe sparse inversion')
    gap = response_sq-2*model.D
    require(gap <= 0 or gap*gap <= 64*k*k*B*B*model.V**2*model.D,
            'weighted thermal-gradient certificate')
    COUNTS['weighted_gradient_checks'] += 3
    return B, A, k, response_sq


def finite_loss_certificate(loss, D, V, B, k, cost):
    if cost == 0 or D == 0:
        require(loss == 0, 'zero-cost/zero-defect case')
        return
    require(k > 0 and V > 0 and B > 0, 'positive finite-loss constants')
    # lower-bound the THEORETICAL RHS to certify the exact inequality.
    for precision in (40, 80, 160, 320):
        dl, du = sqrt_bounds(D, precision)
        hl, hu = sqrt_bounds(cost, precision)
        al, au = sqrt_bounds(2*D, precision)
        bl, _ = sqrt_bounds(8*k*B*V*dl, precision)
        _, bu = sqrt_bounds(8*k*B*V*du, precision)
        lower = hl*(2*al+bl)
        upper = hu*(2*au+bu)
        if loss <= lower:
            break
        require(loss <= upper, 'finite total-loss inequality contradicted')
    else:
        raise AssertionError('could not certify radical comparison')
    witness = min(loss**2/(32*cost), loss**4/(1024*cost**2*k*k*B*B*V*V))
    require(D >= witness, 'finite response gives raw-defect lower certificate')
    COUNTS['finite_loss_certificates'] += 1
    COUNTS['finite_response_lower_certificates'] += 1


def tanh_drop_bounds(t0, t1):
    require(0 <= t1 <= t0 < 1, 'true ferromagnetic decrease')
    d = (t0-t1)/(1-t0*t1)
    # h=atanh(d); its positive series lies in [d,d/(1-d^2)].
    return d, d/(1-d*d) if d else Q(0)


def check_pair(base, low, amplitudes, signed_checks=False):
    endpoints = sorted({i for e, a in enumerate(amplitudes) if a > 0 for i in base.edges[e][:2]})
    B, _ = bubble(base, endpoints)
    k = max((sum((amplitudes[e] for e, edge in enumerate(base.edges) if i in edge[:2]), Q(0))
             for i in endpoints), default=Q(0))
    cost = Q(0)
    for e, ((i, j, t0), (_, _, t1)) in enumerate(zip(base.edges, low.edges)):
        if base.removed >> i & 1 or base.removed >> j & 1:
            continue
        _, drop_upper = tanh_drop_bounds(t0, t1)
        if drop_upper:
            require(amplitudes[e] > 0, 'all changed edges in metric')
            cost += drop_upper**2/amplitudes[e]
    loss = base.V-low.V
    require(0 <= loss and low.D <= base.D, 'GKS and raw CJN monotonicity')
    require(all(low.G[i][j] <= base.G[i][j] for i in range(base.n) for j in range(base.n)),
            'entrywise correlation ordering')
    finite_loss_certificate(loss, base.D, base.V, B, k, cost)
    COUNTS['deformed_domain_comparisons'] += 1
    if signed_checks:
        sign_vectors = list(itertools.product((-1, 1), repeat=base.n))
        for signs in sign_vectors:
            h = [a*b for a, b in zip(base.source, signs)]
            require(abs(base.variance(h)-low.variance(h)) <= loss, 'signed variance comparison')
            COUNTS['signed_variance_checks'] += 1
        for signs in sign_vectors[::max(1,len(sign_vectors)//3)]:
            h = [a*b for a, b in zip(base.source, signs)]
            for u in (Q(1,8), Q(1,4)):
                la, ua = base.cf_bounds(h, u)
                lb, ub = low.cf_bounds(h, u)
                err_upper = max(abs(la-ub), abs(ua-lb))
                exp_lower, _ = exponential_bounds(base.V*u*u/2)
                rhs_lower = u*u*loss/2 + u**4*base.D*exp_lower/8
                require(err_upper <= rhs_lower, 'full signed characteristic bound')
                COUNTS['signed_characteristic_certificates'] += 1
    return cost, loss


def models():
    q = Q
    yield 'edge', 2, [(0,1,q(1,2))], [q(1),q(1)]
    yield 'hidden_source_path', 4, [(0,1,q(1,3)),(1,2,q(1,2)),(2,3,q(2,3))], [q(2),q(0),q(0),q(1)]
    yield 'triangle', 3, [(0,1,q(1,4)),(1,2,q(1,2)),(2,0,q(2,5))], [q(1),q(2),q(1,2)]
    yield 'star', 5, [(0,i,q(1,3)) for i in range(1,5)], [q(0),q(1),q(1),q(1),q(1)]
    yield 'square', 4, [(0,1,q(1,3)),(1,2,q(1,3)),(2,3,q(1,3)),(3,0,q(1,3))], [q(1)]*4
    yield 'shared_squares', 6, [(0,1,q(1,3)),(1,2,q(1,3)),(2,3,q(1,3)),(3,0,q(1,3)),
                               (2,4,q(1,3)),(4,5,q(1,3)),(5,3,q(1,3))], [q(1)]*6
    yield 'zero_potential_component', 4, [(0,1,q(1,2)),(2,3,q(2,3))], [q(1),q(1),q(0),q(0)]
    yield 'single_site_source', 4, [(0,1,q(1,2)),(1,2,q(1,2)),(2,3,q(1,2))], [q(1),q(0),q(0),q(0)]
    yield 'zero_coupling', 4, [(0,1,q(1,3)),(1,2,q(0)),(2,3,q(1,4))], [q(1),q(2),q(1),q(0)]
    cube = [(i,i^(1<<j),q(1,3)) for i in range(8) for j in range(3) if not (i>>j&1)]
    yield 'cube', 8, cube, [q(1,8)]*8


def main():
    examples = []
    for name,n,edges,w in models():
        original = Model(n,edges,w)
        amplitudes = [t/2 for _,_,t in edges]
        B,A,k,R2 = response_certificate(original,amplitudes)
        selected_masks = [0, (1<<n)-1, 1, (1<<n)-2]
        if n <= 5:
            selected_masks = list(range(1<<n))
        else:
            selected_masks += [sum(1<<i for i in range(n) if i%2), 3, (1<<(n-1))]
        worst_loss = Q(0)
        for removed in sorted(set(selected_masks)):
            base = original if removed == 0 else Model(n,edges,w,removed)
            require(base.D <= original.D, 'deleted raw defect bound')
            response_certificate(base,amplitudes)
            for profile in range(3):
                changed = []
                for e,(i,j,t) in enumerate(edges):
                    # Complete closing, heterogeneous partial closing, no-op subset.
                    factor = Q(0) if profile == 0 else (Q(e+1,len(edges)+1) if profile == 1 else Q(e%2))
                    changed.append((i,j,t*factor))
                low = Model(n,changed,w,removed)
                current_amplitudes = [t/3 for _,_,t in changed]
                response_certificate(low,current_amplitudes)
                cost, loss = check_pair(base,low,amplitudes,signed_checks=(removed==0))
                # The same upper constants of the ORIGINAL graph work in every domain.
                finite_loss_certificate(loss,original.D,original.V,B,k,cost)
                COUNTS['original_normalized_domain_certificates'] += 1
                worst_loss = max(worst_loss,loss)
        examples.append({'model':name,'V':str(original.V),'D4':str(original.D),
                         'B_row_upper':str(B),'weighted_gradient_square':str(R2),
                         'max_tested_variance_loss':str(worst_loss)})
    # A zero endpoint potential is allowed; no potential denominator is used.
    m = Model(4,[(0,1,Q(1,2)),(2,3,Q(2,3))],[Q(1),Q(1),Q(0),Q(0)])
    require(m.F[2]==m.F[3]==m.responses[1]==0, 'zero-potential guard')
    # Signed variance order can reverse; the theorem uses an absolute-value bound.
    hi=Model(2,[(0,1,Q(1,2))],[Q(1),Q(1)])
    lo=Model(2,[(0,1,Q(0))],[Q(1),Q(1)])
    require(hi.variance([Q(1),Q(-1)]) < lo.variance([Q(1),Q(-1)]), 'signed order guard')
    # Exact rate algebra: D=n^-8, t=n gives t D^(1/4)=n^-1.
    for n in (2,3,5,10,100):
        D=Q(1,n**8); t=Q(n)
        require((t**4*D)==Q(1,n**4), 'growing-window fourth-power algebra')
        COUNTS['growing_window_algebra_checks'] += 1
    # Independent dimers: macro-source stability does not imply microscopic TV stability.
    for blocks in (1,2,3):
        model=Model(2*blocks,[(2*i,2*i+1,Q(1,2)) for i in range(blocks)],[Q(1)]*(2*blocks))
        require(model.V==3*blocks and model.D==15*blocks, 'independent dimer cumulant additivity')
        COUNTS['dimer_product_checks'] += 1
    tv_guards=[]
    for m in (2,4,8,16):
        blocks=m**8
        r=Q(1,m**3)  # exact tanh of the per-edge weakening
        low_t=(Q(1,2)-r)/(1-r/2)
        gap=Q(1,2)-low_t
        relative_loss=Q(2,3)*gap
        delta=Q(5,6*blocks)
        tv_lower=max(Q(0),1-Q(8,blocks*gap*gap))
        require(gap==3*r/(4-2*r), 'exact dimer bond-mean gap')
        require(delta>0 and relative_loss>0, 'dimer signs')
        tv_guards.append({'m':m,'dimers':blocks,'delta':str(delta),'relative_source_loss':str(relative_loss),
                          'microscopic_tv_lower':str(tv_lower)})
        COUNTS['microscopic_tv_guard_checks'] += 1
    report={'all_checks_passed':True,'baseline':BASELINE,'models':len(examples),
            'arithmetic':'Integer/Fraction spin enumeration; radical, cosine and exponential comparisons use proved rational enclosures.',
            'counts':dict(sorted(COUNTS.items())),'examples':examples,'independent_dimer_guard':tv_guards,
            'guards':{'zero_source_potential_allowed':True,'signed_variance_order_reverses':True,
                      'complete_selected_bond_closure_included':True,'source_exhaustion_included':True},
            'scope':'Finite weighted gradient, complete weakening, induced-domain and signed-probe checks. No critical response lower bound, optimal exponent or conformal limit is certified.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    out=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(out)
    print(out,end='')


if __name__=='__main__':
    main()
