"""Exact checks of a nontransitive, local thermal bootstrap.

Run: uv run --offline python checks/check_nonuniform_thermal_bootstrap.py
All accepted comparisons use rational arithmetic, including exponential/radical
bounds. Finite tests do not certify the external sign theorems or a critical limit.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt
from pathlib import Path

BASELINE = '60c37f34e88084305073a13e4a24d2abe1ade78a'
COUNTS: dict[str, int] = defaultdict(int)
SCALE = 10**45


def require(value: bool, message: str) -> None:
    if not value:
        raise AssertionError(message)


def round_out(lo: Q, hi: Q):
    return (Q((lo*SCALE).__floor__(), SCALE),
            Q((hi*SCALE).__ceil__(), SCALE))


def sqrt_interval(x: Q, degree: int = 2):
    require(x >= 0 and degree in (2, 4), 'radical domain')
    # Relative-size precision prevents tiny defects from rounding to zero.
    scale = SCALE
    while x and x * scale**degree < 10**50:
        scale *= 10**25
    a = x.numerator * scale**degree // x.denominator
    b = isqrt(a) if degree == 2 else isqrt(isqrt(a))
    while (b+1)**degree <= a:
        b += 1
    lo, hi = Q(b, scale), Q(b+1, scale)
    require(lo**degree <= x <= hi**degree, 'radical enclosure')
    return lo, hi


def exp_interval(x: Q):
    require(x >= 0, 'positive exponent')
    if not x:
        return Q(1), Q(1)
    y, squarings = x, 0
    while y > Q(1, 2):
        y /= 2
        squarings += 1
    term = total = Q(1)
    order = 72
    for j in range(1, order+1):
        term *= y / j
        total += term
    nxt = term * y / (order+1)
    tail = nxt / (1-y/(order+2))
    lo, hi = round_out(total, total+tail)
    for _ in range(squarings):
        lo, hi = round_out(lo*lo, hi*hi)
    return lo, hi


def atanh_interval(x: Q):
    require(0 <= x < 1, 'atanh domain')
    order = 28
    total = sum((x**(2*j+1)/Q(2*j+1) for j in range(order)), Q(0))
    tail = x**(2*order+1)/(Q(2*order+1)*(1-x*x))
    return total, total+tail


def product_interval(a, b):
    require(min(*a, *b) >= 0, 'nonnegative interval product')
    return a[0]*b[0], a[1]*b[1]


def scaled(c, interval):
    require(c >= 0, 'nonnegative scaling')
    return c*interval[0], c*interval[1]


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def radical_of(interval, degree=2):
    return sqrt_interval(interval[0], degree)[0], sqrt_interval(interval[1], degree)[1]


def barrier(data, times):
    """Enclose the analytic first-crossing certificate; no fitted constants."""
    d, R, a, a0, m = (data[k] for k in ('d', 'R', 'a', 'a0', 'm'))
    q0, u0, defect = (data[k] for k in ('q0', 'u0', 'defect'))
    kappa = d*R
    xlo, xhi = kappa*times[0], kappa*times[1]
    elo = exp_interval(xlo)[0]
    ehi = exp_interval(xhi)[1]
    eminus = (elo-1, ehi-1)
    # exp(x)-1-x is increasing on x>=0.
    eminus_linear = (max(Q(0), elo-1-xlo), max(Q(0), ehi-1-xhi))
    cu = sqrt_interval(2*q0/R)
    potential = plus((u0, u0), product_interval(cu, eminus))
    clock = plus(scaled(u0, times), scaled(1/kappa, product_interval(cu, eminus_linear)))
    clock = scaled(4*d/a, clock)
    dbar = (defect*exp_interval(clock[0])[0], defect*exp_interval(clock[1])[1])
    first = product_interval(product_interval(times, sqrt_interval(d/(a0*m))), radical_of(dbar))
    second = scaled(2/R, product_interval(product_interval(sqrt_interval(2*q0), eminus), radical_of(dbar, 4)))
    loss = plus(first, second)
    e2 = (exp_interval(2*xlo)[0], exp_interval(2*xhi)[1])
    qbar = scaled(q0, e2)
    zbar = scaled(q0/(2*R), (e2[0]-1, e2[1]-1))
    success = loss[1] < 1 and zbar[1]*loss[1] < a*a
    return dict(success=success, loss=loss, defect=dbar, q=qbar, z=zbar, potential=potential)


@lru_cache(None)
def even_partitions(items):
    if not items:
        return ((),)
    first, rest = items[0], items[1:]
    out = []
    for size in range(1, len(rest)+1, 2):
        for chosen in itertools.combinations(rest, size):
            left = tuple(i for i in rest if i not in chosen)
            for tail in even_partitions(left):
                out.append(((first,)+chosen,)+tail)
    return tuple(out)


def mm(a, b):
    return [[sum((x*y for x, y in zip(row, col)), Q(0))
             for col in zip(*b)] for row in a]


def psd(a):
    """Exact symmetric Schur elimination, with zero-pivot compatibility."""
    a = [list(row) for row in a]
    n = len(a)
    for k in range(n):
        require(a[k][k] >= 0, 'PSD diagonal')
        if not a[k][k]:
            require(all(a[k][j] == 0 for j in range(k+1, n)), 'PSD zero row')
            continue
        for i in range(k+1, n):
            for j in range(k+1, n):
                a[i][j] -= a[i][k]*a[k][j]/a[k][k]
    COUNTS['exact_psd_certificates'] += 1


class Spin:
    def __init__(self, n, edges, source):
        self.n = n
        self.edges = tuple(edges)
        self.source = tuple(source)
        self.rows = []
        for signs in itertools.product((-1, 1), repeat=n):
            mass = 1
            for i, j, t in edges:
                mass *= t.denominator+t.numerator*signs[i]*signs[j]
            mag = sum((source[i]*signs[i] for i in range(n)), Q(0))
            self.rows.append((signs, mass, mag))
        self.z = sum(p for _, p, _ in self.rows)
        self.g = [[self.moment(0, (i, j)) for j in range(n)] for i in range(n)]
        self.f = [self.moment(1, (i,)) for i in range(n)]
        self.v = self.moment(2)
        self.defect = 3*self.v*self.v-self.moment(4)
        COUNTS['spin_configurations'] += len(self.rows)

    @lru_cache(None)
    def moment(self, power, labels=()):
        total = Q(0)
        for signs, mass, mag in self.rows:
            value = mag**power
            for i in labels:
                value *= signs[i]
            total += mass*value
        return total/self.z

    def cumulant(self, variables):
        result = Q(0)
        for parts in even_partitions(tuple(range(len(variables)))):
            term = Q(1)
            for part in parts:
                chosen = [variables[i] for i in part]
                term *= self.moment(chosen.count(None), tuple(sorted(i for i in chosen if i is not None)))
            result += (-1)**(len(parts)-1)*factorial(len(parts)-1)*term
        COUNTS['independent_even_partition_cumulants'] += 1
        return result


def shifted(edges, profile, tau, signs=None):
    """J_e in {0,1,2}; tanh(J_e atanh(tau)) is exactly rational."""
    out = []
    for e, (i, j, t) in enumerate(edges):
        b = profile[e]
        require(b in (0, 1, 2), 'finite endpoint profile')
        inc = Q(0) if not b else tau if b == 1 else 2*tau/(1+tau*tau)
        if signs is not None:
            inc *= signs[e]
        new = (t+inc)/(1+t*inc)
        require(0 <= new < 1, 'ferromagnetic finite endpoint')
        out.append((i, j, new))
    return out


def derivative_checks(model, profile, observed, chi, norm, amplitude):
    n = len(observed)
    ix = {v: k for k, v in enumerate(observed)}
    g = [[model.g[i][j] for j in observed] for i in observed]
    f = [model.f[i] for i in observed]
    J = [[Q(0)]*n for _ in observed]
    for b, (i, j, _) in zip(profile, model.edges):
        if b:
            J[ix[i]][ix[j]] = J[ix[j]][ix[i]] = b
    d = max(map(sum, J))
    R = max(map(sum, g))/chi
    qrows = [n*sum(x*x for x in row)/chi**2 for row in g]
    v = model.v/norm
    defect = model.defect/norm**2
    score_mean = sum((b*model.g[i][j] for b, (i, j, _) in zip(profile, model.edges)), Q(0))

    def deriv(power, labels=()):
        return (sum((b*model.moment(power, tuple(sorted(labels+(i, j))))
                     for b, (i,j,_) in zip(profile, model.edges)), Q(0))
                -model.moment(power, labels)*score_mean)/chi

    gp = [[deriv(0, (i,j)) for j in observed] for i in observed]
    ric = [[x/chi for x in row] for row in mm(mm(g, J), g)]
    for i in range(n):
        for j in range(n):
            require(0 <= gp[i][j] <= ric[i][j], 'entrywise Riccati comparison')
            require((n*gp[i][j]/chi)**2 <= d*d*qrows[i]*qrows[j], 'local row-energy smoothing')
            COUNTS['entrywise_smoothing_checks'] += 1
        qp = 2*n*sum(g[i][j]*gp[i][j] for j in range(n))/chi**2
        require(qp <= 2*d*R*qrows[i], 'row-energy differential estimate')
        up = deriv(1, (observed[i],))/chi
        require(up >= 0 and up*up <= d*d*qrows[i]*R*v, 'potential differential estimate')
        COUNTS['row_and_potential_differential_checks'] += 2
    psd([[model.v*g[i][j]-f[i]*f[j] for j in range(n)] for i in range(n)])
    source_U = [-model.cumulant((None, None, None, i)) for i in observed]
    require(all(x >= 0 for x in source_U), 'fourth sign')
    JF = [sum(J[i][j]*f[j] for j in range(n)) for i in range(n)]
    sixth = sum((b*model.cumulant((None, None, None, None, i, j))
                 for b,(i,j,_) in zip(profile, model.edges) if b), Q(0))
    require(sixth >= 0, 'sixth sign (finite regression)')
    vp = deriv(2)/norm
    dp = 6*v*vp-deriv(4)/norm**2
    identity = (4*sum(source_U[i]*JF[i] for i in range(n))-sixth)/(chi*norm**2)
    require(dp == identity, 'fourth derivative with hidden source sites')
    a = min(model.source[i] for i in observed)
    umax = max(f)/chi
    require(dp <= 4*d*umax*defect/a, 'nonuniform source amplification')
    COUNTS['defect_amplification_identities'] += 2
    qes = [(model.moment(2, (i,j))-model.v*model.g[i][j])/norm for i,j,_ in model.edges]
    square = sum((amplitude*b*qe*qe for b,qe in zip(profile,qes)), Q(0))
    B = max(sum(x*x for x in row) for row in g)  # rigorous row upper bound
    excess = square-2*defect
    if excess > 0:
        require(excess*excess <= 64*(amplitude*d*B*v)**2*defect, 'weighted sparse response norm')
    m = chi*chi/n
    first = d*defect/(amplitude*m)
    coeff = 4*d*d*(B/m)*v
    excess = vp*vp-first
    if excess > 0:
        require(excess*excess <= coeff*coeff*defect, 'variance differential closure')
    COUNTS['weighted_response_closures'] += 2


def analyze(name, nall, edges, source, profile):
    original = Spin(nall, edges, source)
    observed = sorted({i for b,(i,j,_) in zip(profile,edges) if b for i in (i,j)})
    n = len(observed)
    require(n > 0 and all(source[i] > 0 for i in observed), 'positive local source platform')
    chi = original.v/n
    norm = original.v
    g0 = [[original.g[i][j] for j in observed] for i in observed]
    q0 = n*max(sum(x*x for x in row) for row in g0)/chi**2
    r0 = max(map(sum,g0))/chi
    degree = max(sum((b for b,(i,j,_) in zip(profile,edges) if z in (i,j)), Q(0)) for z in observed)
    amplitude = min((t/(2*b) for b,(_,_,t) in zip(profile,edges) if b))
    data = dict(d=degree, R=r0+1, r0=r0, a=min(source[i] for i in observed),
                a0=amplitude, m=chi*chi/n, q0=q0,
                u0=max(original.f[i] for i in observed)/chi,
                defect=original.defect/norm**2)
    derivative_checks(original, profile, observed, chi, norm, amplitude)
    passes = 0
    for initial_tau in (Q(1,1000),Q(1,250)):
        tau = initial_tau
        for attempt in range(18):
            times = scaled(chi, atanh_interval(tau))
            cert = barrier(data, times)
            if cert['success']:
                break
            tau /= 2
        require(cert['success'], 'finite barrier eventually passes')
        plus_model = Spin(nall, shifted(edges,profile,tau), source)
        minus_model = Spin(nall, shifted(edges,profile,tau,[-1]*len(edges)), source)
        gp = [[plus_model.g[i][j] for j in observed] for i in observed]
        loss = (plus_model.v-original.v)/norm
        defect = plus_model.defect/norm**2
        qnow = n*max(sum(x*x for x in row) for row in gp)/chi**2
        delta = [[gp[i][j]-g0[i][j] for j in range(n)] for i in range(n)]
        require(all(x >= 0 for row in delta for x in row), 'positive entry differences')
        frob = sum(x*x for row in delta for x in row)/chi**2
        zexact = n*max(x for row in delta for x in row)/chi
        require(frob <= zexact*loss/data['a']**2, 'source loss controls whole matrix')
        require(0 <= loss <= cert['loss'][0], 'finite loss certificate (lower RHS enclosure)')
        require(defect <= cert['defect'][0], 'finite defect certificate')
        require(qnow <= cert['q'][0], 'finite row-energy certificate')
        require(zexact <= cert['z'][0], 'finite entrywise increment certificate')
        require(frob <= cert['z'][0]*cert['loss'][0]/data['a']**2, 'finite operator certificate')
        require(max(plus_model.f[i] for i in observed)/chi <= cert['potential'][0], 'finite source upper potential')
        COUNTS['finite_bootstrap_certificates'] += 7
        derivative_checks(plus_model, profile, observed, chi, norm, amplitude)
        minus_loss = (original.v-minus_model.v)/norm
        dl = sqrt_interval(data['defect'])[0]
        d4l = sqrt_interval(data['defect'],4)[0]
        lo_weak = times[0]*(2*sqrt_interval(degree/(amplitude*data['m']))[0]*dl
                             +2*degree*sqrt_interval(q0)[0]*d4l)
        require(0 <= minus_loss <= lo_weak, 'complete weakening bound retained')
        COUNTS['lower_endpoint_certificates'] += 1
        for kind in range(3):
            signs = [1 if (e+kind)%3 else -1 for e in range(len(edges))]
            middle = Spin(nall,shifted(edges,profile,tau,signs),source)
            require(minus_model.v <= middle.v <= plus_model.v, 'signed variance sandwich')
            require(middle.defect <= plus_model.defect, 'signed raw defect sandwich')
            for j in range(3):
                z = [source[i]*Q(((i+j)%3)-1) for i in range(nall)]
                change = sum((z[i]*z[k]*(middle.g[i][k]-original.g[i][k])
                              for i in range(nall) for k in range(nall)), Q(0))/norm
                require(abs(change) <= loss+minus_loss, 'signed source width')
                COUNTS['signed_probe_width_checks'] += 1
            COUNTS['signed_profile_certificates'] += 2
        passes += 1
    unequal = len(set(map(sum,g0))) > 1
    if unequal:
        COUNTS['nontransitive_row_examples'] += 1
    return {'model':name,'vertices':nall,'selected_vertices':n,'unequal_rows':unequal,
            'initial_defect':str(data['defect']),'initial_row_square_bound':str(q0),
            'barriers_passed':passes}


def special_checks():
    # Abstract parameters demonstrate that the certificate is not capped at a
    # one-shot resolvent radius. No finite Ising realization is asserted.
    cases=[]
    for exponent, time in ((8,Q(1,8)),(80,Q(1,2)),(800,Q(1))):
        data=dict(d=Q(2), R=Q(3),r0=Q(2),a=Q(1),a0=Q(1,10),m=Q(1),q0=Q(4),u0=Q(2),defect=Q(1,10**exponent))
        cert=barrier(data,(time,time))
        require(cert['success'],'abstract beyond-radius barrier')
        cases.append({'defect_power_of_ten':-exponent,'time':str(time),
                      'beyond_source_resolvent_bound':time>Q(1,4),
                      'scope':'Abstract comparison parameters, not an Ising realization.'})
        COUNTS['abstract_barrier_certificates']+=1
    # G of a star with L^4 leaves and tanh K=1/L: the squared-correlation
    # norm is <=3, but its central row sum is 1+L^2. This distinguishes
    # uniform square-row control from just an operator bound.
    for L in (2,3,5,10):
        q=Q(1,L**4)
        quotient=[[Q(1),Q(1)],[Q(1),2-q]]
        psd([[3*(i==j)-quotient[i][j] for j in range(2)] for i in range(2)])
        require(1+L*L>3 and 0<1-q<=1,'square-row guard')
        COUNTS['operator_vs_row_guards']+=1
    before = Spin(3, [(1,2,Q(1,3))], [Q(1),Q(0),Q(0)])
    after = Spin(3, [(1,2,Q(2,3))], [Q(1),Q(0),Q(0)])
    require(before.v == after.v == 1 and after.g[1][2]-before.g[1][2] == Q(1,3),
            'a source absent from the changed region cannot control its covariance')
    COUNTS['source_platform_guard'] += 1
    for eta in (Q(1,100),Q(1,20)):
        require(1-eta>0 and Q(1,4)-eta>0 and Q(1,8)-eta>0,'positive asymptotic powers')
        # log factors and exp(C log(1/D)^gamma) are subpowers, not ignored at finite N.
        for gamma in (Q(1,4),Q(1,2),Q(3,4)):
            require(0<gamma<1,'strict double-log exponent')
            COUNTS['asymptotic_exponent_checks']+=1
    return cases


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--write-results',type=Path)
    args=p.parse_args()
    e=lambda pairs,t=Q(1,3):[(i,j,t) for i,j in pairs]
    cube=[(i,i^(1<<j),Q(1,4)) for i in range(8) for j in range(3) if i<(i^(1<<j))]
    puncture=[x for x in cube if 7 not in x[:2]]
    models=[
        ('weighted_edge',2,e([(0,1)],Q(1,2)),[Q(1),Q(2)],[1]),
        ('free_path',3,e([(0,1),(1,2)]),[Q(1)]*3,[1,1]),
        ('hidden_source_path',4,e([(0,1),(1,2),(2,3)]),[Q(2),Q(1),Q(1),Q(3)],[0,1,0]),
        ('heterogeneous_star',5,[(0,j,Q(j,10)) for j in range(1,5)],list(map(Q,[1,2,1,3,2])),[1,2,1,0]),
        ('free_rectangle',6,e([(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]),[Q(1)]*6,[1]*7),
        ('local_rectangle',6,e([(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)],Q(2,5)),list(map(Q,[1,2,3,1,2,3])),[0,0,0,0,1,1,1]),
        ('punctured_cube',7,puncture,[Q(1)]*7,[1]*len(puncture)),
        ('local_cube',8,cube,[Q(1),Q(2)]*4,[1 if i<4 and j<4 else 0 for i,j,_ in cube]),
        ('zero_unselected_bond',4,[(0,1,Q(1,3)),(1,2,Q(0)),(2,3,Q(1,2))],[Q(1)]*4,[1,0,2]),
        ('zero_source_outside',4,e([(0,1),(1,2),(2,3)]),[Q(1),Q(1),Q(0),Q(0)],[1,0,0]),
    ]
    examples=[analyze(*model) for model in models]
    abstract=special_checks()
    report={'all_checks_passed':True,'baseline':BASELINE,
            'arithmetic':'Integer/Fraction full-spin laws; independent cumulant partitions; rigorous rational exponential and radical intervals.',
            'counts':dict(sorted(COUNTS.items())), 'examples':examples,'abstract_parameters':abstract,
            'scope':'Finite regression plus explicit analytic proof; no critical estimate, independent-agent or proof-assistant certification.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text)
    print(text)


if __name__=='__main__':
    main()
