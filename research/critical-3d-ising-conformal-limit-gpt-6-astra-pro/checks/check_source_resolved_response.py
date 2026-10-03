"""Exact source-resolved contrast and cubic-response checks.

Run: uv run --offline python checks/check_source_resolved_response.py
Finite checks supplement the proofs; they do not certify a critical limit.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools as it
import json
import math
from fractions import Fraction as Q
from pathlib import Path

BASELINE = '7dd0e3f6b47707ce8861f58c1bccecd9240bf347'


def prod(values):
    out = Q(1)
    for value in values:
        out *= value
    return out


def transform(values):
    values = list(values)
    step = 1
    while step < len(values):
        for start in range(0, len(values), 2*step):
            for k in range(start, start+step):
                a, b = values[k], values[k+step]
                values[k], values[k+step] = a+b, a-b
        step *= 2
    return values


def parity(mask, state):
    return -1 if (mask & state).bit_count() % 2 else 1


def model(n, edges, weights, observed):
    raw = []
    for state in range(1 << n):
        spin = [parity(1 << i, state) for i in range(n)]
        mass = prod(1+t*spin[i]*spin[j] for i, j, t in edges)
        m = sum((w*x for w, x in zip(weights, spin)), Q(0))
        raw.append((state, mass, m))
    z = sum((p for _, p, _ in raw), Q(0))
    atoms = [(x, p/z, m) for x, p, m in raw]
    moments = transform([p for _, p, _ in atoms])
    one = transform([p*m for _, p, m in atoms])
    two = transform([p*m*m for _, p, m in atoms])
    v = two[0]
    masks = [sum(1 << observed[j] for j in range(len(observed)) if s >> j & 1)
             for s in range(1 << len(observed))]
    p = [moments[s]**2 for s in masks]
    odd = [one[s]**2 for s in masks]
    even = [moments[s]*(two[s]-v*moments[s]) for s in masks]
    return atoms, moments, one, two, masks, p, odd, even, v


def convolution(a, b, degree):
    return [sum((a[i]*b[k-i] for i in range(k+1)), Q(0))
            for k in range(degree+1)]


def binary_jet(p, odd, even, n):
    """Direct formal division in reliability lambda, through lambda^6."""
    total = [Q(0)]*7
    for state in range(1 << n):
        rows = [[Q(0)]*7 for _ in range(3)]
        for mask in range(1 << n):
            k = mask.bit_count()
            if k <= 6:
                for row, data in zip(rows, (p, odd, even)):
                    row[k] += data[mask]*parity(mask, state)
        den, no, ne = rows
        inv = [Q(1)]+[Q(0)]*6
        for k in range(1, 7):
            inv[k] = -sum(den[j]*inv[k-j] for j in range(1, k+1))
        numer = [x-y for x, y in zip(convolution(no, no, 6), convolution(ne, ne, 6))]
        result = convolution(numer, inv, 6)
        total = [a+b/Q(1 << n) for a, b in zip(total, result)]
    assert all(total[k] == 0 for k in (0, 1, 3, 5))
    return [total[k] for k in (2, 4, 6)]


def poly_add(out, term, scale=Q(1)):
    for power, coefficient in term.items():
        out[power] = out.get(power, Q(0))+scale*coefficient
    return {a: b for a, b in out.items() if b}


def poly_mul(a, b):
    out = {}
    for x, c in a.items():
        for y, d in b.items():
            power = tuple(i+j for i, j in zip(x, y))
            out[power] = out.get(power, Q(0))+c*d
    return {a: b for a, b in out.items() if b}


def compositions(k, n):
    if n == 1:
        yield (k,)
    else:
        for j in range(k+1):
            for rest in compositions(k-j, n-1):
                yield (j,)+rest


def hermite(power):
    result = {(): Q(1)}
    for k in power:
        axis = {k-2*j: Q((-1)**j*math.factorial(k),
                         2**j*math.factorial(j)*math.factorial(k-2*j))
                for j in range(k//2+1)}
        result = {old+(j,): a*b for old, a in result.items() for j, b in axis.items()}
    return result


def gaussian_mean(poly):
    answer = Q(0)
    for power, coefficient in poly.items():
        if any(k % 2 for k in power):
            continue
        answer += coefficient*prod(math.factorial(k)//(2**(k//2)*math.factorial(k//2)) for k in power)
    return answer


def gaussian_jet(p, odd, even, n):
    """Independent multivariate Hermite expansion, not trace formulas."""
    rows = [[{} for _ in range(7)] for _ in range(3)]
    for k in range(7):
        for power in compositions(k, n):
            mask = sum(1 << i for i, j in enumerate(power) if j % 2)
            fac = prod(math.factorial(j) for j in power)
            he = hermite(power)
            for row, data in zip(rows, (p, odd, even)):
                row[k] = poly_add(row[k], he, data[mask]/fac)
    den, no, ne = rows
    inv = [{(0,)*n: Q(1)}]+[{} for _ in range(6)]
    for k in range(1, 7):
        for j in range(1, k+1):
            inv[k] = poly_add(inv[k], poly_mul(den[j], inv[k-j]), Q(-1))
    result = []
    for k in (2, 4, 6):
        pol = {}
        for a in range(k+1):
            for b in range(k-a+1):
                inner = poly_add(poly_mul(no[a], no[b]), poly_mul(ne[a], ne[b]), Q(-1))
                pol = poly_add(pol, poly_mul(inner, inv[k-a-b]))
        result.append(gaussian_mean(pol))
    return result


def coefficients(data, observed):
    _, moments, one, two, masks, p, odd, even, v = data
    n = len(observed)
    f = [one[1 << i] for i in observed]
    r = [x*x for x in f]
    c = [[p[(1 << i) ^ (1 << j)] for j in range(n)] for i in range(n)]
    d = [[even[(1 << i) ^ (1 << j)] for j in range(n)] for i in range(n)]
    b_upper = max(sum(row) for row in c)
    a = sum(x*x for x in r)
    gamma = {}
    for i, j, k in it.product(range(n), repeat=3):
        mask = (1 << i) ^ (1 << j) ^ (1 << k)
        gamma[i, j, k] = odd[mask]-r[i]*c[j][k]-r[j]*c[i][k]-r[k]*c[i][j]
        aa, bb, cc = f[i]*moments[(1 << observed[j]) ^ (1 << observed[k])], f[j]*moments[(1 << observed[i]) ^ (1 << observed[k])], f[k]*moments[(1 << observed[i]) ^ (1 << observed[j])]
        assert abs(gamma[i, j, k]) <= 2*(aa*bb+aa*cc+bb*cc)
    norm3 = sum(x*x for x in gamma.values())
    cr = [sum(c[i][j]*r[j] for j in range(n)) for i in range(n)]
    co_r = [cr[i]-r[i] for i in range(n)]
    d_norm = sum(x*x for row in d for x in row)
    tr_dcd = sum(d[i][j]*c[j][k]*d[k][i] for i,j,k in it.product(range(n), repeat=3))
    s = sum(2*c[i][j]*r[i]*r[j]+d[i][j]**2 for i,j in it.combinations(range(n),2))
    tb = sum(gamma[i,j,k]**2 for i,j,k in it.combinations(range(n),3))+sum(x*x for x in co_r)+tr_dcd-d_norm
    tg = Q(1,6)*norm3+sum(x*x for x in cr)+tr_dcd
    assert 0 <= s <= 3*b_upper*a
    assert 0 <= tb <= 11*b_upper*b_upper*a
    assert 0 <= tg <= 11*b_upper*b_upper*a
    assert norm3 <= 36*sum(r[i]*c[i][k]*c[k][j]*r[j] for i,j,k in it.product(range(n),repeat=3))
    assert norm3 <= 36*b_upper*b_upper*a
    assert binary_jet(p,odd,even,n) == [a,-s,tb]
    if n <= 4:
        assert gaussian_jet(p,odd,even,n) == [a,-(a+s),tg]
    return {'observed':n,'A':str(a),'B_row_upper':str(b_upper),'S_binary':str(s),'T_binary':str(tb),'T_gaussian':str(tg),'odd_source_tensor_norm_squared':str(norm3)}


def tensor_kernels(data, n, theta):
    _, moments, _, _, masks, p, _, _, _ = data
    m = len(theta)
    atten = [prod(theta[j] for j in range(m) if s >> j & 1) for s in range(1 << m)]
    probability = [x/Q(1 << m) for x in transform([a*b for a,b in zip(atten,p)])]
    assert all(x>0 for x in probability)
    pairs = list(it.combinations_with_replacement(range(n), 2))
    ap, am = {}, {}
    for i,j in pairs:
        em = [moments[s ^ (1<<i) ^ (1<<j)]*moments[s] for s in masks]
        om = [moments[s ^ (1<<i)]*moments[s ^ (1<<j)] for s in masks]
        ap[i,j] = [z/Q(1<<m) for z in transform([a*(e+o)/2 for a,e,o in zip(atten,em,om)])]
        am[i,j] = [z/Q(1<<m) for z in transform([a*(e-o)/2 for a,e,o in zip(atten,em,om)])]
    out = {}
    for i,j in pairs:
        for k,l in pairs:
            kernel = moments[(1<<i)^(1<<j)]*moments[(1<<k)^(1<<l)]-4*sum((a*b/p for a,b,p in zip(ap[i,j],am[k,l],probability)),Q(0))
            four = moments[(1<<i)^(1<<j)^(1<<k)^(1<<l)]
            defect = -four+moments[(1<<i)^(1<<j)]*moments[(1<<k)^(1<<l)]+moments[(1<<i)^(1<<k)]*moments[(1<<j)^(1<<l)]+moments[(1<<i)^(1<<l)]*moments[(1<<j)^(1<<k)]
            assert 0 <= kernel <= defect/2
            out[i,j,k,l] = kernel
    for (i,j,k,l), value in out.items():
        assert value == out[k,l,i,j]
    return out


def complete_info(p, odd, even, theta):
    n=len(theta)
    atten=[prod(theta[i] for i in range(n) if s>>i&1) for s in range(1<<n)]
    pp,oo,ee=[transform([a*b for a,b in zip(atten,row)]) for row in (p,odd,even)]
    return sum(((o*o-e*e)/z for z,o,e in zip(pp,oo,ee)),Q(0))/Q(1<<n)


def direct_replica_check(data, n, observed, theta):
    atoms, moments, _, _, masks, p, odd, even, v = data
    size = 1 << len(observed)
    pp, oo, ee = [Q(0)]*size, [Q(0)]*size, [Q(0)]*size
    for x, px, mx in atoms:
        for y, py, my in atoms:
            state = sum((((x ^ y) >> site) & 1) << k for k, site in enumerate(observed))
            pp[state] += px*py
            oo[state] += px*py*mx*my
            ee[state] += px*py*(mx*mx-v)
    assert transform(pp) == p and transform(oo) == odd and transform(ee) == even
    # A second organization conditions directly on every output.
    outp, outo, oute = [Q(0)]*size, [Q(0)]*size, [Q(0)]*size
    for u in range(size):
        for x in range(size):
            likelihood = prod((1+theta[i]*parity(1 << i, x ^ u))/2 for i in range(len(observed)))
            outp[u] += pp[x]*likelihood
            outo[u] += oo[x]*likelihood
            oute[u] += ee[x]*likelihood
    result = sum((o*o-e*e)/z for z,o,e in zip(outp,outo,oute))
    assert result == complete_info(p,odd,even,theta)
    return len(atoms)**2


def direct_pair_kernel_check(data, n, observed, theta):
    atoms = data[0]
    size = 1 << len(observed)
    pairs = list(it.combinations_with_replacement(range(n),2))
    pp = [Q(0)]*size
    ap = {pair:[Q(0)]*size for pair in pairs}
    am = {pair:[Q(0)]*size for pair in pairs}
    for x,px,_ in atoms:
        sx = [parity(1<<i,x) for i in range(n)]
        for y,py,_ in atoms:
            sy = [parity(1<<i,y) for i in range(n)]
            mask = sum((((x^y)>>i)&1)<<j for j,i in enumerate(observed))
            pp[mask] += px*py
            for i,j in pairs:
                ap[i,j][mask] += px*py*Q((sx[i]+sy[i])*(sx[j]+sy[j]),4)
                am[i,j][mask] += px*py*Q((sx[i]-sy[i])*(sx[j]-sy[j]),4)
    def transmit(mass):
        return [sum(mass[x]*prod((1+theta[i]*parity(1<<i,x^u))/2 for i in range(len(observed)))
                    for x in range(size)) for u in range(size)]
    out = transmit(pp)
    plus = {a:transmit(mass) for a,mass in ap.items()}
    minus = {a:transmit(mass) for a,mass in am.items()}
    actual = tensor_kernels(data,n,theta)
    for a in pairs:
        for b in pairs:
            covariance = sum(x*y/p for x,y,p in zip(plus[a],minus[b],out))-sum(ap[a])*sum(am[b])
            assert -4*covariance == actual[a+b]
    return len(pairs)**2


def guards():
    edge = model(2,[(0,1,Q(1,2))],[Q(1),Q(1)],[0,1])
    kernel = tensor_kernels(edge,2,[Q(1),Q(1)])
    family = [(0,0),(0,1),(1,1)]
    vector = [Q(1),Q(-4),Q(1)]
    quadratic = sum(vector[i]*vector[j]*kernel[a+b]
                    for i,a in enumerate(family) for j,b in enumerate(family))
    assert quadratic == Q(-3,2)
    edges = [(0,1,Q(2,3)),(1,2,Q(2,3)),(2,3,Q(2,3)),(3,0,Q(2,3)),(3,4,Q(2,3))]
    data = model(5,edges,[Q(0),Q(0),Q(0),Q(1),Q(0)],list(range(5)))
    sets = [{0,2},{0,2,4},{0,1,2},{0,1,2,4}]
    vals = [complete_info(*data[5:8],[Q(int(i in s)) for i in range(5)]) for s in sets]
    excess = vals[3]-vals[1]-vals[2]+vals[0]
    assert excess == Q(3286206113578937976217600000,16005188550336448541847871166757)>0
    return {'entrywise_positive_kernel_not_PSD':str(quadratic),
            'diminishing_returns_guard':{'graph':'square 0-1-2-3-0 with leaf 3-4',
             'tanh_K':'2/3','source':'sigma_3','base_pins':[0,2], 'added_pins':[1,4],
             'four_contrasts':[str(x) for x in vals],'positive_mixed_increment':str(excess)}}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    cases=[
      (1,[],[Q(2)],[0]),
      (2,[(0,1,Q(1,2))],[Q(1),Q(2)],[0,1]),
      (3,[(0,1,Q(1,3)),(1,2,Q(2,3))],[Q(1),Q(0),Q(3)],[0,1,2]),
      (4,[(0,j,Q(1,2)) for j in (1,2,3)],[Q(1),Q(2),Q(0),Q(3)],[0,1,2,3]),
      (4,[(i,j,Q(1,3)) for i,j in [(0,1),(1,2),(2,3),(3,0)]],[Q(1),Q(0),Q(2),Q(1)],[0,1,2,3]),
      (4,[(0,1,Q(1,2)),(2,3,Q(2,3))],[Q(1),Q(2),Q(0),Q(0)],[0,1,2,3]),
      (4,[(i,j,Q(1,4)) for i,j in it.combinations(range(4),2)],[Q(1),Q(2),Q(3),Q(4)],[0,2,3]),
      (6,[(i,j,Q(1,3)) for i,j in [(0,1),(1,2),(2,3),(3,0),(2,4),(4,5),(5,3)]],[Q(1),Q(0),Q(2),Q(1),Q(0),Q(3)],[0,2,3,5]),
      (5,[(0,1,Q(0)),(1,2,Q(1,2)),(2,3,Q(1,3)),(3,4,Q(2,3))],[Q(1),Q(2),Q(3),Q(0),Q(1)],[0,1,2,3,4]),
    ]
    examples=[];tensor_entries=0;jet3=0;gauss=0;contracts=0;replica_pairs=0;endpoints=0
    for n,edges,w,obs in cases:
        data=model(n,edges,w,obs)
        examples.append(coefficients(data,obs));jet3+=len(obs)**3;gauss+=len(obs)<=4
        if n<=4:
            replica_pairs += direct_replica_check(data,n,obs,[Q(1,3)]*len(obs))
        if n<=4:
            low=tensor_kernels(data,n,[Q(1,4)]*len(obs))
            high=tensor_kernels(data,n,[Q(1,2)]*len(obs))
            assert all(low[k]<=high[k] for k in low)
            tensor_entries+=len(low)
            zero=tensor_kernels(data,n,[Q(0)]*len(obs))
            assert all(value==0 for value in zero.values())
            if len(obs)==n:
                full=tensor_kernels(data,n,[Q(1)]*len(obs))
                mm=data[1]
                for (i,j,k,l), value in full.items():
                    defect = -mm[(1<<i)^(1<<j)^(1<<k)^(1<<l)]
                    defect += mm[(1<<i)^(1<<j)]*mm[(1<<k)^(1<<l)]
                    defect += mm[(1<<i)^(1<<k)]*mm[(1<<j)^(1<<l)]
                    defect += mm[(1<<i)^(1<<l)]*mm[(1<<j)^(1<<k)]
                    assert value == defect/2
                endpoints += len(full)
            for theta,kernels in [(Q(1,4),low),(Q(1,2),high)]:
                value=Q(0)
                for i,j,k,l in it.product(range(n),repeat=4):
                    pair=tuple(sorted((i,j)))+tuple(sorted((k,l)))
                    value+=w[i]*w[j]*w[k]*w[l]*kernels[pair]
                assert value==complete_info(data[5],data[6],data[7],[theta]*len(obs))
                contracts+=1
    report={'baseline':BASELINE,'arithmetic':'Exact Fraction spin moments, Walsh quotients, independent Gaussian-Hermite polynomial division; no numerical eigenvalues.',
      'models':len(cases),'ordered_odd_source_tensor_checks':jet3,'binary_cubic_jet_identities':len(cases),'gaussian_cubic_jet_identities':gauss,
      'source_pair_tensor_entries':tensor_entries,'tensor_positivity_endpoint_bounds':2*tensor_entries,'tensor_channel_monotonicity_checks':tensor_entries,
      'tensor_contraction_identities':contracts,'perfect_observation_endpoint_identities':endpoints,
      'independent_original_replica_pairs':replica_pairs,
      'direct_rotated_pair_kernel_checks':direct_pair_kernel_check(model(*cases[4]),cases[4][0],cases[4][3],[Q(1,3)]*4),
      'representative_jets':examples[:2],
      'guards':guards(),'all_checks_passed':True,
      'scope':'Uniform tensor and coefficient bounds are analytic theorems. No uniform fourth-order remainder or positive critical contrast area is certified.',
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2)+'\n';print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)


if __name__=='__main__':
    main()
