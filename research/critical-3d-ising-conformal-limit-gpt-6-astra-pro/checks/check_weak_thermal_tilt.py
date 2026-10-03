"""Exact finite checks of weak thermal tilts and exponential energy bounds.

Run with uv run --offline python checks/check_weak_thermal_tilt.py.
All acceptance calculations use Fraction, including rigorous exponential intervals.
The limit-independence theorem rests on its proof, not on these finite tests.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

BASELINE = '7dcbbf1f09d93149a63ffbd3be8290d8d58a7df4'
RESTORATION = 'f04a86071daa41ea6300e8e66b72d6439d16d6f1'
COUNTS: dict[str, int] = defaultdict(int)


def require(value: bool, message: str) -> None:
    if not value:
        raise AssertionError(message)


def product(values):
    out = Q(1)
    for value in values:
        out *= value
    return out


def matmul(a, b):
    return [[sum((x*y for x, y in zip(row, col)), Q(0))
             for col in zip(*b)] for row in a]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), Q(0))


def det(a):
    rows = [row[:] for row in a]
    result = Q(1)
    for j in range(len(rows)):
        index = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if index is None:
            return Q(0)
        if index != j:
            rows[index], rows[j] = rows[j], rows[index]
            result = -result
        pivot = rows[j][j]
        result *= pivot
        for i in range(j+1, len(rows)):
            ratio = rows[i][j]/pivot
            for k in range(j+1, len(rows)):
                rows[i][k] -= ratio*rows[j][k]
    return result


def sqrt_upper(x):
    require(x >= 0, 'nonnegative square-root argument')
    if not x:
        return Q(0)
    q = Q(math.isqrt(x.numerator*x.denominator), x.denominator)
    if q*q < x:
        q += Q(1, x.denominator)
    require(q*q >= x, 'rational upper square-root certificate')
    return q


def imul(a, b):
    vals = [x*y for x in a for y in b]
    return min(vals), max(vals)


def iadd(a, b):
    return a[0]+b[0], a[1]+b[1]


def iscale(c, a):
    return (c*a[0], c*a[1]) if c >= 0 else (c*a[1], c*a[0])


def iabs(a):
    return max(abs(a[0]), abs(a[1]))


@lru_cache(None)
def exp_interval(x, terms=30):
    """Taylor bound on |y|<=1/2, followed by exact positive interval squaring."""
    x = Q(x)
    y, squarings = x, 0
    while abs(y) > Q(1, 2):
        y /= 2
        squarings += 1
    term = total = Q(1)
    for k in range(1, terms+1):
        term *= y/k
        total += term
    # All subsequent factorials are at least (terms+1)!.
    tail = abs(y)**(terms+1)/(math.factorial(terms+1)*(1-abs(y)))
    out = max(Q(0), total-tail), total+tail
    for _ in range(squarings):
        out = out[0]**2, out[1]**2
    return out


class Spin:
    def __init__(self, n, edges, weights):
        self.n, self.edges, self.w = n, tuple(edges), tuple(weights)
        rows = []
        for spins in itertools.product((-1, 1), repeat=n):
            mass = product(t.denominator+t.numerator*spins[i]*spins[j]
                           for i, j, t in edges)
            magnet = sum((w*x for w, x in zip(weights, spins)), Q(0))
            rows.append((spins, mass, magnet))
        norm = sum((p for _, p, _ in rows), Q(0))
        self.law = tuple((s, p/norm, m) for s, p, m in rows)
        self.g = [[self.moment((i, j)) for j in range(n)] for i in range(n)]
        self.f = [self.ex(lambda s, m, i=i: m*s[i]) for i in range(n)]
        self.v = self.ex(lambda s, m: m*m)
        self.d4 = 3*self.v**2-self.ex(lambda s, m: m**4)
        self.responses = [self.ex(lambda s, m, i=i, j=j: m*m*s[i]*s[j])
                          -self.v*self.g[i][j] for i, j, _ in edges]
        require(self.d4 >= 0, 'positive-source fourth-defect sign')
        COUNTS['spin_configurations'] += len(rows)

    def ex(self, fn):
        return sum((p*fn(s, m) for s, p, m in self.law), Q(0))

    @lru_cache(None)
    def moment(self, labels):
        return self.ex(lambda s, m: product(s[i] for i in labels))


def gaussian_moments(g, j, order):
    """Quadratic-form moments from independently computed trace cumulants."""
    gj = matmul(g, j)
    power = [[Q(i == k) for k in range(len(g))] for i in range(len(g))]
    cumulants = [Q(0)]
    for k in range(1, order+1):
        power = matmul(power, gj)
        cumulants.append(2**(k-1)*math.factorial(k-1)*trace(power))
    moments = [Q(1)]
    for n in range(1, order+1):
        moments.append(sum((math.comb(n-1, k-1)*cumulants[k]*moments[n-k]
                            for k in range(1, n+1)), Q(0)))
    return moments, gj


def independent_wick_checks(model, b, chi, moments):
    g = model.g
    @lru_cache(None)
    def wick(labels):
        if not labels:
            return Q(1)
        return sum((g[labels[0]][labels[k]]*wick(labels[1:k]+labels[k+1:])
                    for k in range(1, len(labels))), Q(0))
    active = [(i, j, value/chi) for (i, j, _), value in zip(model.edges, b) if value]
    for k in range(1, 4):
        direct = Q(0)
        for sequence in itertools.product(active, repeat=k):
            labels = tuple(v for i, j, _ in sequence for v in (i, j))
            direct += product(c for _, _, c in sequence)*wick(labels)
            COUNTS['independent_wick_terms'] += 1
        require(direct == moments[k], 'Wick pairing versus trace-cumulant recursion')
        COUNTS['independent_gaussian_moment_checks'] += 1


def energy_interval(hist, mean, s, fn=None):
    out = (Q(0), Q(0))
    for value, probability in hist.items():
        coefficient = probability if fn is None else probability*fn(value)
        out = iadd(out, iscale(coefficient, exp_interval(s*(value-mean))))
    return out


def tanh_multiple(r, k):
    value = Q(0)
    for _ in range(k):
        value = (value+r)/(1+value*r)
    return value


def profile_checks(name, model, b, chi):
    active = [e for e, value in enumerate(b) if value]
    if not active:
        return None
    require(all(model.edges[e][2] > 0 for e in active), 'selected couplings strictly positive')
    vertices = sorted({x for e in active for x in model.edges[e][:2]})
    d = max(sum(x in model.edges[e][:2] for e in active) for x in vertices)
    bmax = max(b)
    rg = max(sum(model.g[i][j] for j in vertices) for i in vertices)
    bubble = max(sum(model.g[i][j]**2 for j in vertices) for i in vertices)
    area = sum(model.f[i]**4 for i in vertices)
    fmin, fmax = min(model.f[i] for i in vertices), max(model.f[i] for i in vertices)
    require(fmin > 0, 'reference source reaches every selected endpoint')
    # tanh K <= K: this is a valid rational LOWER bound for K_e.
    klower = min(model.edges[e][2] for e in active)
    amp, kappa = klower/4, d*klower/4
    tstar = min(chi*klower/(2*bmax), chi*fmin/(2*d*bmax*rg*fmax))
    ch = 4*bmax/(amp*chi*fmin**2)*(model.d4+4*kappa*sqrt_upper(bubble*area*model.d4))

    jmat = [[Q(0)]*model.n for _ in range(model.n)]
    for (i, j, _), value in zip(model.edges, b):
        jmat[i][j] = jmat[j][i] = value/(2*chi)
    gm, gj = gaussian_moments(model.g, jmat, 8)
    h2 = trace(matmul(gj, gj))
    lup = d*bmax*rg/(2*chi)
    square_trace = sum(model.g[i][j]**2 for i in vertices for j in vertices)
    require(0 <= h2 <= d*d*bmax*bmax*square_trace/(4*chi*chi), 'noncommuting trace-square bound')
    qvalue = lambda s: sum((value*s[i]*s[j]/chi for (i, j, _), value in zip(model.edges, b)), Q(0))
    hist = defaultdict(Q)
    for s, p, _ in model.law:
        hist[qvalue(s)] += p
    mean = sum((x*p for x, p in hist.items()), Q(0))
    require(mean == gm[1], 'Gaussian and Ising energy means')
    var = sum((p*(x-mean)**2 for x, p in hist.items()), Q(0))
    require(0 <= var <= 2*h2, 'energy variance <= twice trace square')
    for k in range(9):
        raw = sum((p*x**k for x, p in hist.items()), Q(0))
        require(raw <= gm[k], 'entrywise-positive raw quadratic Wick domination')
        COUNTS['raw_energy_moment_comparisons'] += 1
    if len(active) <= 5:
        independent_wick_checks(model, b, chi, gm)
    COUNTS['trace_and_variance_bounds'] += 2

    s0 = min(Q(1, 64), tstar/4, 1/(16*(1+lup)))
    for s in (s0, 2*s0):
        require(2*s*lup < 1, 'certified Gaussian-integrability interval')
        matrix = [[Q(i == j)-2*s*gj[i][j] for j in range(model.n)] for i in range(model.n)]
        determinant = det(matrix)
        require(determinant > 0, 'positive exact Gaussian determinant')
        raw_exp = energy_interval(hist, Q(0), s)
        require(raw_exp[1]**2*determinant <= 1, 'rigorous determinant MGF upper bound')
        pos = energy_interval(hist, mean, s)
        neg = energy_interval(hist, mean, -s)
        upper_pos = exp_interval(s*s*h2/(1-2*s*lup))
        upper_neg = exp_interval(s*s*h2)
        require(pos[0] >= 1 and pos[1] <= upper_pos[0], 'positive centered subgamma bound')
        require(neg[0] >= 1 and neg[1] <= upper_neg[0], 'negative centered MGF bound')
        # Direct Laplace/scalar factorization, with ||(1/(1+x^2))''|| <= 2.
        average_phi = model.ex(lambda spin, m: 1/(1+m*m))
        mixed = (Q(0), Q(0))
        for spin, p, m in model.law:
            mixed = iadd(mixed, iscale(p*(1/(1+m*m)-average_phi),
                                      exp_interval(-s*(qvalue(spin)-mean))))
        require(iabs(mixed) <= s*ch*upper_neg[0], 'finite interval mixed Laplace/C2 bound')
        COUNTS['rigorous_exponential_inequalities'] += 5
        COUNTS['finite_mixed_transform_checks'] += 1

    # Physical shift is K_e -> K_e - b_e*atanh(r), with entirely rational tanh values.
    r = min(Q(1, 256), tstar/(8*chi*(1+tstar)))
    for r0 in (r, 2*r):
        t_low, t_high = chi*r0, chi*r0/(1-r0*r0)
        require(t_high <= tstar, 'whole finite shift lies in the proved interval')
        reductions = [tanh_multiple(r0, int(value)) for value in b]
        edges = [(i, j, (old-reduce)/(1-old*reduce))
                 for (i, j, old), reduce in zip(model.edges, reductions)]
        require(all(t >= 0 for i, j, t in edges), 'shift remains ferromagnetic')
        changed = Spin(model.n, edges, model.w)
        masses = [(spin, p*product(1-reductions[e]*spin[i]*spin[j]
                                 for e, (i, j, _) in enumerate(model.edges)))
                  for spin, p, _ in model.law]
        norm = sum((p for _, p in masses), Q(0))
        require({s: p/norm for s, p in masses} == {s:p for s,p,_ in changed.law},
                'full Gibbs reweighting equals the independently built changed spin law')
        COUNTS['full_gibbs_reweighting_checks'] += 1
        require(0 <= changed.d4 <= model.d4, 'raw positive-source defect monotonicity')
        dv = model.v-changed.v
        require(0 <= dv <= t_low*ch, 'finite variance interval bound (stronger lower-time test)')
        for i in vertices:
            require(changed.f[i] >= fmin/2, 'potential floor throughout safe shift')
            require(model.f[i]-changed.f[i] <= t_low*d*bmax*rg*fmax/chi,
                    'integrated source-potential derivative bound')
            for j in vertices:
                require(0 <= changed.g[i][j] <= model.g[i][j], 'entrywise correlation decrease')
                COUNTS['deformed_correlation_checks'] += 1
        scalar = lambda s,m: 1/(1+(m-Q(1,3))**2)
        require(abs(model.ex(scalar)-changed.ex(scalar)) <= dv, 'full bounded C2 comparison')
        for flags in range(1 << min(model.n, 5)):
            signs = [Q(-1 if (flags >> (i % 5)) & 1 else 1) for i in range(model.n)]
            coeff = [a*w for a,w in zip(signs, model.w)]
            def square(s,m):
                return sum((a*x for a,x in zip(coeff,s)),Q(0))**2
            require(abs(model.ex(square)-changed.ex(square)) <= dv, 'dominated signed variance change')
            COUNTS['signed_probe_variance_checks'] += 1
        # At the changed coupling, independently evaluate the response inversion.
        response = sum(amp*max(changed.f[i]**2,changed.f[j]**2)*changed.responses[e]
                       for e,(i,j,_) in enumerate(edges) if e in active)
        bchange = max(sum(changed.g[i][j]**2 for j in vertices) for i in vertices)
        achange = sum(changed.f[i]**4 for i in vertices)
        require(response <= changed.d4+4*kappa*sqrt_upper(bchange*achange*changed.d4),
                'endpoint-safe sparse-response inversion at actual deformed model')
        require(sum(b[e]*changed.responses[e]/chi for e in active) <= ch,
                'entire-path thermal derivative majorant at sampled endpoints')
        var_deformed = changed.ex(lambda spin,m:(qvalue(spin))**2)-changed.ex(lambda spin,m:qvalue(spin))**2
        require(0 <= var_deformed <= 2*h2, 'negative log-MGF curvature under true weakening')
        COUNTS['finite_thermal_interval_checks'] += 6
    COUNTS['profiles'] += 1
    return {'model':name, 'profile':list(map(str,b)), 'H2':str(h2),
            'variance':str(var), 't_star':str(tstar), 'D4':str(model.d4)}


def algebra_guards():
    # The global one-sided quadratic constraint is checked at its exact maximizer.
    for d in (Q(0),Q(1,10),Q(1),Q(10)):
        for t in (Q(1,100),Q(1),Q(10)):
            for e in (Q(0),Q(1,10),Q(1),Q(10),Q(100)):
                p = min(Q(1),e/(16*t))
                if d >= 2*p*e-16*t*p*p:
                    require(e <= d+4*sqrt_upper(t*d),'endpoint-safe quadratic inversion')
                    COUNTS['endpoint_inversion_algebra_checks'] += 1
    # Exact repeated-index counterexample to applying positive-coefficient domination to signed J.
    g = [[Q(1),Q(1,2)],[Q(1,2),Q(1)]]
    gm,_ = gaussian_moments(g,[[Q(0),Q(-1,2)],[Q(-1,2),Q(0)]],3)
    require(Q(-1,2) > gm[3] == Q(-21,4), 'signed raw moment ordering is false')
    # E=ZX has zero conditional mean but is not independent of X.
    rows=[(Q(x),Q(z*x),Q(1,8)) for x in (-2,-1,1,2) for z in (-1,1)]
    for x in (-2,-1,1,2):
        require(sum(p*y for a,y,p in rows if a==x)==0,'zero conditional mean guard')
    e2=sum(p*y*y for x,y,p in rows);x2=sum(p*x*x for x,y,p in rows)
    gap=sum(p*y*y*x*x for x,y,p in rows)-e2*x2
    require(gap==Q(9,4),'nonzero conditional second-moment dependence')
    for n in range(2,13):
        odd=math.prod(range(1,2*n-4,2))
        require(Q(3,2)*math.comb(2*n,4)*odd/math.factorial(2*n)
                ==Q(1,16*2**(n-2)*math.factorial(n-2)), 'indexed Wick-deficit Taylor coefficient')
        COUNTS['wick_deficit_coefficient_checks'] += 1
    # Check exponential enclosure itself against exact structural identities.
    for x in (Q(-2),Q(-1,3),Q(0),Q(1,7),Q(3,2)):
        a,b=exp_interval(x),exp_interval(-x)
        interval=imul(a,b)
        require(interval[0] <= 1 <= interval[1], 'opposite exponential interval consistency')
        COUNTS['exponential_interval_consistency_checks'] += 1
    return {'signed_Ising_third_moment':'-1/2','signed_Gaussian_third_moment':str(gm[3]),
            'zero_conditional_mean_nonindependence_covariance':str(gap)}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    models=[
        ('edge',2,[(0,1,Q(1,2))],[Q(1),Q(1)]),
        ('single_source',3,[(0,1,Q(1,2)),(1,2,Q(2,3))],[Q(1),Q(0),Q(0)]),
        ('path_hidden',4,[(0,1,Q(1,2)),(1,2,Q(1,3)),(2,3,Q(2,3))],[Q(1),Q(0),Q(2),Q(1,2)]),
        ('triangle',3,[(0,1,Q(1,3)),(1,2,Q(1,2)),(0,2,Q(1,4))],[Q(1),Q(2),Q(1)]),
        ('star',5,[(0,i,Q(1,3)) for i in range(1,5)],[Q(1),Q(2),Q(0),Q(1,2),Q(1)]),
        ('square',4,[(0,1,Q(1,3)),(1,2,Q(1,3)),(2,3,Q(1,3)),(3,0,Q(1,3))],[Q(1)]*4),
        ('square_leaf',5,[(0,1,Q(1,2)),(1,2,Q(1,2)),(2,3,Q(1,2)),(3,0,Q(1,2)),(0,4,Q(1,2))],[Q(1),Q(0),Q(2),Q(1),Q(1)]),
        ('zero_edge',4,[(0,1,Q(0)),(1,2,Q(1,3)),(2,3,Q(1,2))],[Q(1),Q(2),Q(0),Q(1)]),
        ('independent_edges',4,[(0,1,Q(1,2)),(2,3,Q(1,3))],[Q(1),Q(1),Q(1),Q(2)]),
        ('cube',8,[(i,i^(1<<j),Q(1,3)) for i in range(8) for j in range(3) if i<i^(1<<j)],[Q(1)]*8)
    ]
    examples=[]
    for name,n,edges,w in models:
        model=Spin(n,edges,w)
        profiles=[[Q(int(t>0)) for i,j,t in edges],
                  [Q(1+e%2) if t>0 and e%3!=1 else Q(0) for e,(i,j,t) in enumerate(edges)]]
        for b in profiles:
            result=profile_checks(name,model,b,Q(3))
            if result is not None:
                examples.append(result)
    guards=algebra_guards()
    report={'all_checks_passed':True,'baseline':BASELINE,'restored_commit':RESTORATION,
            'counts':dict(sorted(COUNTS.items())),'models':len(models),'examples':examples,'guards':guards,
            'arithmetic':'Integer/Fraction, exact Gaussian trace recursion and Wick contractions, rigorous rational exponential intervals; no floating spectral acceptance.',
            'scope':'Finite regression of the interval, Gibbs-tilt and energy bounds. Limit independence uses the written proof and explicit scaling premises; no critical limit is certified.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
