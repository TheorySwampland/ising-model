"""Exact localization and free/wired partition brackets for current compensation.

Run with uv run --offline python checks/check_compensation_localization.py.
All comparisons use rational numbers. Reuses the previously audited connected-
component recursion and independently recomputes pinned spin partition sums.
No current multiplicity cutoff, critical-temperature fit or sampling is used.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json

from check_source_averaged_current_transfer import (
    induced_data, component_recurrence, direct_current_law, subsets,
)

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(ok: bool, why: str) -> None:
    if not ok:
        raise AssertionError(why)


def pinned_partition(n, edges, ts, weights, active, pins):
    """Return Z0^2, raw second moment and central variance with pins fixed +.

    Z0 divides by 2 for each unpinned spin only. This convention gives
    W(active minus S)/W(active) = [E exp(-sum incident-S K sigma sigma)]^2
    whenever S avoids the pins.
    """
    require(pins & ~active == 0, 'all pins present')
    vertices = [i for i in range(n) if active >> i & 1]
    free = [i for i in vertices if not pins >> i & 1]
    inside = [(i, j, t) for (i, j), t in zip(edges, ts)
              if active >> i & 1 and active >> j & 1]
    z = first = second = Q(0)
    for signs in product((-1, 1), repeat=len(free)):
        spin = {i: 1 for i in vertices}
        spin.update(zip(free, signs))
        mass = prod(t.denominator + t.numerator * spin[i] * spin[j]
                    for i, j, t in inside)
        m = sum(weights[i] * spin[i] for i in vertices)
        z += mass
        first += mass * m
        second += mass * m * m
        COUNTS['pinned_spin_configurations'] += 1
    W = z*z / (4**len(free) * prod(t.denominator**2-t.numerator**2
                                  for _, _, t in inside))
    raw = second/z
    return W, raw, raw-(first/z)**2


def positive_insertion_expansion(n, edges, ts, active, S):
    """Fourier coefficients of J_S after factoring out prod cosh(K_e).

    Edge subsets with even degrees in S survive the uniform S-spin sum.
    Remaining parity masks all have even cardinality and positive coefficients.
    """
    inc = [(i, j, t) for (i, j), t in zip(edges, ts)
           if active >> i & 1 and active >> j & 1 and S & ((1 << i) | (1 << j))]
    coefficients = Counter()
    for flags in product((0, 1), repeat=len(inc)):
        mask, weight = 0, Q(1)
        for flag, (i, j, t) in zip(flags, inc):
            if flag:
                mask ^= (1 << i) | (1 << j)
                weight *= t
        if not mask & S:
            require(mask.bit_count() % 2 == 0, 'insertion polynomial even')
            coefficients[mask] += weight
    require(all(x >= 0 for x in coefficients.values()), 'nonnegative insertion coefficients')
    other = [i for i in range(n) if active >> i & 1 and not S >> i & 1]
    removed = [i for i in range(n) if S >> i & 1]
    # Check the expansion at every remaining-spin configuration independently.
    for signs in product((-1, 1), repeat=len(other)):
        spin = dict(zip(other, signs))
        lhs = Q(0)
        for inner in product((-1, 1), repeat=len(removed)):
            spin.update(zip(removed, inner))
            lhs += prod(1+t*spin[i]*spin[j] for i, j, t in inc)
        lhs /= 2**len(removed)
        rhs = sum(value*prod(spin[i] for i in other if mask >> i & 1)
                  for mask, value in coefficients.items())
        require(lhs == rhs, 'exact positive insertion expansion')
        COUNTS['insertion_polynomial_evaluations'] += 1
    COUNTS['insertion_polynomials'] += 1


def check_local_ratio(n, edges, ts, weights, active, pins, removed):
    """Compute the squared local exponential expectation, with radicals factored out."""
    require(not removed & pins and not removed & ~active, 'local deletion domain')
    verts=[i for i in range(n) if active >> i & 1]
    free=[i for i in verts if not pins >> i & 1]
    inside=[(i,j,t) for (i,j),t in zip(edges,ts) if active>>i&1 and active>>j&1]
    incident=[(i,j,t) for i,j,t in inside if removed & ((1<<i)|(1<<j))]
    z=Q(0); numerator=Q(0)
    for signs in product((-1,1),repeat=len(free)):
        spin={i:1 for i in verts};spin.update(zip(free,signs))
        mass=prod(t.denominator+t.numerator*spin[i]*spin[j] for i,j,t in inside)
        z+=mass
        numerator+=mass*prod(Q(1,t.denominator+t.numerator*spin[i]*spin[j]) for i,j,t in incident)
    local_squared=(numerator/z)**2*prod(t.denominator**2-t.numerator**2 for _,_,t in incident)
    whole=pinned_partition(n,edges,ts,weights,active,pins)[0]
    deleted=pinned_partition(n,edges,ts,weights,active^removed,pins)[0]
    require(local_squared==deleted/whole, 'local exponential deletion identity')
    COUNTS['local_deletion_observable_checks']+=1


def weighted_measures(n, W, variances, b, law):
    full = (1 << n)-1
    v = variances[full]
    nu, xi = {}, {}
    for S in subsets(full):
        row = Q(0)
        for T in subsets(full ^ S):
            mass = b[S]*b[T]*W[full ^ S ^ T]/(W[full]*v*v)
            independent = law[S]*law[T]
            require(mass >= independent, 'nonnegative disjoint correction')
            nu[S, T] = mass
            xi[S, T] = mass-independent
            row += mass
            comp = full ^ S
            if variances[comp]:
                sequential = law[S]*variances[comp]/v * b[T]*W[comp^T]/(W[comp]*variances[comp])
                require(sequential == mass, 'two-stage positive weighted sampling')
                COUNTS['sequential_positive_weight_checks'] += 1
            else:
                require(mass == 0, 'zero complementary source is rejected')
            COUNTS['positive_weighted_pair_checks'] += 1
        require(row == law[S]*variances[full ^ S]/v, 'exact weighted row marginal')
        require(row <= law[S], 'row domination')
        COUNTS['row_marginal_identities'] += 1
    return nu, xi


def bracket(n, edges, ts, weights, W, variances, b, law, nu, xi, Lambda, Omega):
    full = (1 << n)-1
    boundary = 0
    for i, j in edges:
        if bool(Lambda >> i & 1) != bool(Lambda >> j & 1):
            boundary |= 1 << (i if Lambda >> i & 1 else j)
    require(not boundary & Omega and Omega & ~Lambda == 0, 'strict interior buffer')
    require(all(not weights[i] or Omega >> i & 1 for i in range(n)), 'source inside buffer')
    Wp, vp, central = pinned_partition(n, edges, ts, weights, Lambda, boundary)
    vf, vH = variances[Lambda], variances[full]
    require(0 < vf <= vH <= vp, 'raw second-moment bracket')
    inv = list(subsets(Omega))
    rlo, rhi = {}, {}
    for S in inv:
        Wps, _, _ = pinned_partition(n, edges, ts, weights, Lambda ^ S, boundary)
        rlo[S], rhi[S] = Wps/Wp, W[Lambda ^ S]/W[Lambda]
        exact = W[full ^ S]/W[full]
        require(rlo[S] <= exact <= rhi[S], 'squared deletion-ratio bracket')
        COUNTS['exterior_partition_ratio_bounds'] += 1
    plo = {S: b[S]*rlo[S]/vp for S in inv}
    phi = {S: b[S]*rhi[S]/vf for S in inv}
    for S in inv:
        require(plo[S] <= law[S] <= phi[S], 'individual cluster bracket')
    m = sum(plo.values())
    require(0 <= m <= 1, 'certified retained probability')
    escape = 1-m
    nl = nh = al = ah = dl = dh = Q(0)
    for S in inv:
        for T in inv:
            if S & T:
                al += plo[S]*plo[T]
                ah += phi[S]*phi[T]
            else:
                nl += b[S]*b[T]*rlo[S | T]/vp**2
                nh += b[S]*b[T]*rhi[S | T]/vf**2
                dl += plo[S]*plo[T]
                dh += phi[S]*phi[T]
    bounds = {
        'augmented': [al, min(Q(1), ah+1-m*m)],
        'physical': [max(Q(0), 1-nh-2*escape), min(Q(1), 1-nl)],
        'compensation': [max(Q(0), nl-dh), min(Q(1), nh-dl+2*escape)],
    }
    values = {'augmented': 1-sum(law[S]*law[T] for S,T in nu),
              'physical': 1-sum(nu.values()), 'compensation': sum(xi.values())}
    for name, value in values.items():
        lo, hi = bounds[name]
        require(0 <= lo <= value <= hi <= 1, 'full certificate '+name)
        if Lambda == full and Omega == full:
            require(lo == hi == value, 'finite full-buffer exactness '+name)
        COUNTS['exterior_uniform_interval_checks'] += 1
    COUNTS['buffer_boundary_certificates'] += 1
    return bounds, values, escape, (vp, central)


def inspect(name, n, edges, ts, weights, brute=False):
    W, variances, G, D = induced_data(n, edges, ts, weights)
    b, law = component_recurrence(n, W, variances)
    nu, xi = weighted_measures(n, W, variances, b, law)
    full = (1 << n)-1
    delta = D/(2*variances[full]**2)
    require(sum(nu.values()) == 1-delta, 'physical no-meeting mass')
    if brute:
        other, total = direct_current_law(n, edges, ts, weights)
        require(other == law and total == W[full]*variances[full], 'independent current support oracle')
        COUNTS['independent_current_oracles'] += 1
    # All buffers, whether or not they contain the entire source, test tail algebra.
    for Omega in range(1 << n):
        mass = sum(law[S] for S in subsets(Omega))
        tailnu = sum(v for (S,T),v in nu.items() if (S | T) & ~Omega)
        tailxi = sum(v for (S,T),v in xi.items() if (S | T) & ~Omega)
        require(0 <= tailxi <= tailnu <= 2*(1-mass), 'unbounded ratio weighted tail')
        COUNTS['weighted_tail_certificates'] += 1
    support = sum(1 << i for i, x in enumerate(weights) if x)
    examples = []
    for Lambda in sorted(set([full, full ^ (1 << (n-1)), full ^ (1 << 0)])):
        boundary = 0
        for i,j in edges:
            if bool(Lambda >> i & 1) != bool(Lambda >> j & 1):
                boundary |= 1 << (i if Lambda >> i & 1 else j)
        inner = Lambda & ~boundary
        if not support & ~inner and inner:
            for Omega in sorted(set([inner, support])):
                ans = bracket(n,edges,ts,weights,W,variances,b,law,nu,xi,Lambda,Omega)
                if len(examples) < 3:
                    examples.append({'inner_domain_mask':Lambda,'buffer_mask':Omega,
                                     'bounds':ans[0],'values':ans[1],'escape_upper':ans[2]})
    # Independent all-spin check of the polynomial underlying the ratio order.
    for S in sorted(set([support, 1 << (n//2)])):
        positive_insertion_expansion(n,edges,ts,full,S)
        check_local_ratio(n,edges,ts,weights,full,0,S)
        pins = full ^ S
        check_local_ratio(n,edges,ts,weights,full,pins,S)
    COUNTS['models'] += 1
    return {'name':name,'vertices':n,'delta':delta,'compensation':sum(xi.values()),'examples':examples}


def main():
    examples = []
    for t in [Q(1,4),Q(1,2),Q(3,4)]:
        examples.append(inspect('path5-'+str(t),5,[(i,i+1) for i in range(4)], [t]*4,
                                [Q(0),Q(1),Q(2),Q(1),Q(0)],True))
        examples.append(inspect('cycle6-'+str(t),6,[(i,(i+1)%6) for i in range(6)], [t]*6,
                                [Q(0),Q(0),Q(1),Q(2),Q(0),Q(0)],False))
        examples.append(inspect('star5-'+str(t),5,[(0,i) for i in range(1,5)], [t]*4,
                                [Q(0),Q(1),Q(2),Q(0),Q(0)],True))
    edges = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(1,4),(2,5)]
    examples.append(inspect('overlapping-loops',6,edges,[Q(i%3+1,5) for i in range(len(edges))],
                            [Q(0),Q(1),Q(2),Q(0),Q(0),Q(0)]))
    cube = [(i,i^(1<<j)) for i in range(8) for j in range(3) if not i>>j&1]
    examples.append(inspect('cube-eight',8,cube,[Q(1,3)]*len(cube),
                            [Q(0),Q(0),Q(0),Q(1),Q(0),Q(0),Q(0),Q(1)]))
    examples.append(inspect('independent4',4,[],[],[Q(1),Q(1),Q(1),Q(1)],True))
    # A fixed-coupling bounded-degree family has unbounded pointwise R on row pairs.
    ladder_ratios=[]
    for length in range(2,6):
        n=2*length
        edges=[(j*length+i,j*length+i+1) for j in (0,1) for i in range(length-1)]
        edges += [(i,length+i) for i in range(length)]
        for t in [Q(1,4),Q(1,2)]:
            ts=[t]*len(edges);w=[Q(1)]*n
            S=(1<<length)-1;T=S<<length;H=S|T
            WH=pinned_partition(n,edges,ts,w,H,0)[0]
            WS=pinned_partition(n,edges,ts,w,S,0)[0]
            WT=pinned_partition(n,edges,ts,w,T,0)[0]
            ratio=WH/(WS*WT);lower=(1-t*t)**(-length)
            require(ratio>=lower, 'ladder exponential pointwise ratio bound')
            ladder_ratios.append({'rungs':length,'edge_tanh':t,'ratio':ratio,'lower':lower})
            COUNTS['ladder_unbounded_ratio_checks']+=1
    # Guard: truncating the positive correction without its missing tail is unsafe.
    W,V,G,D=induced_data(3,[(0,1),(1,2)],[Q(1,2)]*2,[Q(1)]*3)
    b,p=component_recurrence(3,W,V);nu,xi=weighted_measures(3,W,V,b,p)
    A=1-sum(p[S]*p[T] for S,T in nu);delta=D/(2*V[-1]**2)
    retained=sum(v for (S,T),v in xi.items() if not (S|T)&~3)
    require(A-retained > delta, 'missing weighted-tail negative control')
    # Guard: in a plus-pinned three-path the raw second moment is not central variance.
    w=[Q(0),Q(1),Q(0)];edges=[(0,1),(1,2)];ts=[Q(1,2)]*2
    Wf,Vf,_,_=induced_data(3,edges,ts,w)
    wp,raw,central=pinned_partition(3,edges,ts,w,7,5)
    wd,_,_=pinned_partition(3,edges,ts,w,5,5)
    actual_singleton = Wf[5]/Wf[7]
    require(raw==1 and central==Q(9,25) and (wd/wp)/central>actual_singleton,
            'centered plus denominator gives a false probability lower bound')
    negative={'tail_omission':{'true_delta':delta,'augmented':A,'retained_compensation':retained,
                              'false_delta_after_tail_omission':A-retained},
              'centered_plus_denominator':{'raw_second':raw,'central_variance':central,
                                           'false_single_cluster_lower_mass':wd/wp/central,
                                           'actual_single_cluster_mass':actual_singleton}}
    report={'all_exact_checks_passed':True,'arithmetic':'Exact rational induced partitions, pinned spin sums, positive insertion polynomials and untruncated five-state current oracle.',
            'counts':dict(sorted(COUNTS.items())),'models':examples,'negative_controls':negative,
            'ladder_pointwise_ratio_checks':ladder_ratios,
            'scope':'Finite identities, interval containment, tail inequalities and regression guards. No critical radius rate, general fixed-factor comparison, independent-agent or formal certification.',
            'proof_sha256':hashlib.sha256((UNIT/'work/critical-compensation-localization.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(report,indent=2,default=str)+'\n',end='')


if __name__=='__main__':
    main()
