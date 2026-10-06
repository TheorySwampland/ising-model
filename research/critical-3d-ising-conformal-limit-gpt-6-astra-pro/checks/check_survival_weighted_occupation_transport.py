"""Exact regressions for survival-weighted native-hole occupation transport.

Run with uv run --offline python checks/check_survival_weighted_occupation_transport.py.
The imported finite spin/current oracle is pinned in the source record. Integer
current multiplicities are summed in three exact classes; there is no cutoff.
No critical asymptotic claim is certified by finite enumeration.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
import math
from pathlib import Path
from check_defect_controlled_hole_neutrality import Model, require, product, tv


def mm(a, b):
    return [[sum((x*y for x, y in zip(row, col)), F(0))
             for col in zip(*b)] for row in a]


def mv(a, v):
    return [sum((x*y for x, y in zip(row, v)), F(0)) for row in a]


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def conv(a, b, n):
    return [sum((a[j]*b[k-j] for j in range(k+1)), F(0)) for k in range(n+1)]


def source_polynomial(w, degree):
    coeff = {0: F(1)}
    for _ in range(degree):
        new = defaultdict(F)
        for mask, mass in coeff.items():
            for i, wi in enumerate(w):
                new[mask ^ (1 << i)] += mass*wi
        coeff = dict(new)
    return coeff


def native_holes(m):
    out = defaultdict(F)
    for a, b, n, _, mass in m.sourced(m.all, m.w):
        odd = sum(1 << j for j, c in enumerate(n) if c == 2)
        s = m.component(odd, a, m.all)
        require(s >> b & 1, 'both native marks')
        out[s] += mass
    return dict(out)


def covariance_data(m, h):
    g = [[m.covariance(m.all, i, j) for j in range(m.n)] for i in range(m.n)]
    f = mv(g, m.w)
    v = dot(m.w, f)
    b = sum((h[i]*h[j]*g[i][j]**2 for i in range(m.n) for j in range(m.n)), F(0))
    a = sum((h[i]*f[i]**2 for i in range(m.n)), F(0))/v
    require(a*a <= b, 'source potential at most square-root bubble')
    return g, f, v, a, b


def determinant_coefficients(g, f, h, v, order):
    # Compute coefficients in y=t^2 without square roots of h.
    n = len(h)
    gh = [[g[i][j]*h[j] for j in range(n)] for i in range(n)]
    identity = [[F(i == j) for j in range(n)] for i in range(n)]
    powers = [identity]
    for _ in range(2*order+2):
        powers.append(mm(powers[-1], gh))
    alpha = [dot([h[i]*f[i] for i in range(n)], mv(powers[2*k], f))/v
             for k in range(order+1)]
    beta = [dot([h[i]*f[i] for i in range(n)], mv(powers[2*k+1], f))/v
            for k in range(order+1)]
    logs = [F(0)] + [sum((powers[2*k][i][i] for i in range(n)), F(0))/(2*k)
                       for k in range(1, order+1)]
    det = [F(1)]
    for k in range(1, order+1):
        det.append(sum((j*logs[j]*det[k-j] for j in range(1, k+1)), F(0))/k)
    f2 = conv(alpha, det, order)
    var = [F(1)] + beta[:order]
    f4 = [3*x for x in conv(f2, var, order)]
    return f2, f4


def gaussian_source_moment(g, f, v, h, degree):
    n = len(h)
    c = [row+[f[i]] for i, row in enumerate(g)] + [f+[v]]
    @lru_cache(None)
    def wick(labels):
        if not labels:
            return F(1)
        root = labels[0]
        return sum((c[root][labels[j]]*wick(tuple(sorted(labels[1:j]+labels[j+1:])))
                    for j in range(1, len(labels))), F(0))
    out = F(0)
    for labels in itertools.combinations_with_replacement(range(n), degree):
        multiplicity = math.factorial(degree)
        for x in set(labels):
            multiplicity //= math.factorial(labels.count(x))
        out += multiplicity*product(h[x] for x in labels)*wick(tuple(sorted((n,n,n)+labels)))*wick(tuple(sorted((n,)+labels)))
    return out/v**2


def direct_spin_source_moment(m, h, degree):
    out = F(0)
    for sigma, ps in m.spin(m.all)[0]:
        sw = dot(m.w, sigma)
        for tau, pt in m.spin(m.all)[0]:
            tw = dot(m.w, tau)
            x = sum((hi*si*ti for hi, si, ti in zip(h, sigma, tau)), F(0))
            out += ps*pt*sw**3*tw*x**degree
    return out/m.variance(m.all,m.w)**2


def all_four_source_and_reconstruction(m, h):
    v = m.variance(m.all, m.w)
    z = m.zcur(m.all)
    cube = source_polynomial(m.w, 3)
    raw_mass = F(0)
    moments = {k:F(0) for k in (1,3,5)}
    signed = {k:F(0) for k in (1,3,5)}
    reconstructed = defaultdict(F)
    states = 0
    @lru_cache(None)
    def geometry(support, root):
        comps, unseen = [], m.all
        while unseen:
            x = (unseen & -unseen).bit_length()-1
            c = m.component(support,x,m.all)
            comps.append(c)
            unseen ^= c
        masses = [sum((h[i] for i in range(m.n) if c >> i & 1),F(0)) for c in comps]
        r = next(i for i,c in enumerate(comps) if c >> root & 1)
        zr = masses[r]
        s2 = sum((a*a for i,a in enumerate(masses) if i != r),F(0))
        s4 = sum((a**4 for i,a in enumerate(masses) if i != r),F(0))
        return zr, {1:zr, 3:zr**3+3*zr*s2,
                    5:zr**5+10*zr**3*s2+5*zr*(3*s2*s2-2*s4)}
    for n, bd, ns, nw in m.currents(m.all):
        if bd.bit_count() % 2:
            continue
        candidates = []
        odd = sum(1 << j for j,c in enumerate(n) if c == 2)
        unseen = m.all
        while unseen:
            a0 = (unseen & -unseen).bit_length()-1
            s = m.component(odd,a0,m.all)
            unseen ^= s
            ab = bd & s
            if ab == 0:
                left = sum((m.w[i]**2 for i in range(m.n) if s >> i & 1),F(0))
            elif ab.bit_count() == 2:
                ij = [i for i in range(m.n) if ab >> i & 1]
                left = 2*m.w[ij[0]]*m.w[ij[1]]
            else:
                continue
            if not left:
                continue
            d = m.all ^ s
            nd = m.restriction(n,d)
            for c in range(m.n):
                for e in range(m.n):
                    if d >> c & 1 and d >> e & 1 and (bd & d) == ((1 << c) ^ (1 << e)):
                        weight = left*m.w[c]*m.w[e]
                        if weight:
                            candidates.append((s,c,e,nd,weight))
        for state2, ms, p2 in m.empty(m.all):
            base = nw*p2/(z*v*v)
            for root, wr in enumerate(m.w):
                factor = wr*cube.get(bd ^ (1 << root),F(0))
                if not factor:
                    continue
                states += 1
                weight = base*factor
                zr, sm = geometry(ns|ms,root)
                raw_mass += weight
                for k in moments:
                    moments[k] += weight*zr**k
                    signed[k] += weight*sm[k]
            for s,c,e,nd,weight in candidates:
                comp = m.component(m.support(nd)|ms,c,m.all)
                record = (s,c,e,comp,m.restriction(nd,comp),m.restriction(state2,comp))
                reconstructed[record] += base*weight
    m4 = sum((p*dot(m.w,sigma)**4 for sigma,p in m.spin(m.all)[0]),F(0))
    require(raw_mass == m4/v**2, 'four-source raw total mass')
    return moments, signed, dict(reconstructed), states


def physical_nonmeeting_law(m):
    out = defaultdict(F)
    count = 0
    for a,b,n,ns,np in m.sourced(m.all,m.w):
        odd = sum(1 << j for j,c in enumerate(n) if c == 2)
        s = m.component(odd,a,m.all)
        for c,d,j,js,jp in m.sourced(m.all,m.w):
            count += 1
            if m.component(ns|js,a,m.all) >> c & 1:
                continue
            k = m.component(ns|js,c,m.all)
            # On nonmeeting, swapping the two entire internal currents in K
            # preserves the hole and support and matches the free sourced record.
            record = (s,c,d,k,m.restriction(j,k),m.restriction(n,k))
            out[record] += np*jp
    return dict(out),count


def run_model(name,n,edges,ts,ss,w,h):
    w,h=tuple(map(F,w)),tuple(map(F,h))
    m=Model(name,n,edges,ts,ss,w,w)
    g,f,v,a,b=covariance_data(m,h)
    q=native_holes(m)
    mixed,fresh=defaultdict(F),defaultdict(F)
    bar_loss=F(0)
    unweighted_active=F(0)
    for s,p in q.items():
        d=m.all ^ s
        vd=m.variance(d,w)
        bar_loss += p*(1-vd/v)
        if not vd:
            continue
        unweighted_active += p
        for record, mass in m.full_law(d,m.all).items():
            mixed[(s,)+record] += p*(vd/v)*mass
        for record, mass in m.full_law(d,d).items():
            fresh[(s,)+record] += p*(vd/v)*mass
    mixed,fresh=dict(mixed),dict(fresh)
    four,sign,reconstructed,states=all_four_source_and_reconstruction(m,h)
    require(mixed == reconstructed, 'surviving variance reconstructs exact four-source submeasure')
    require(sum(mixed.values(),F(0)) == 1-bar_loss, 'survival mass')
    e=tv(mixed,fresh)
    m4=sum((p*dot(w,sigma)**4 for sigma,p in m.spin(m.all)[0]),F(0))
    delta=(3*v*v-m4)/(2*v*v)
    require(e <= delta-bar_loss, 'weighted mismatch budget')
    nc,nc_count=physical_nonmeeting_law(m)
    require(sum(nc.values(),F(0)) == 1-delta, 'physical nonmeeting total mass')
    missing_even=F(0)
    for record,pf in fresh.items():
        s,_,_,k,_,_=record
        d=m.all ^ s
        ratio=(m.zcur(m.all ^ k)/m.zcur(m.all))/(m.zcur(d ^ k)/m.zcur(d))
        cross=product(m.s[j] for j,(i,l) in enumerate(m.edges)
                      if (k >> i & 1 and s >> l & 1) or (k >> l & 1 and s >> i & 1))
        require(nc.get(record,F(0)) == pf*ratio*cross, 'physical nonmeeting complete-record density')
        require(nc.get(record,F(0)) <= pf, 'physical nonmeeting is a positive submeasure')
        missing_even += pf*ratio*(1-cross)
    require(not (nc.keys()-fresh.keys()), 'nonmeeting record support')
    coeff2,coeff4=determinant_coefficients(g,f,h,v,2)
    rows=[]
    for k in (1,3,5):
        direct=direct_spin_source_moment(m,h,k)
        gaussian=gaussian_source_moment(g,f,v,h,k)
        require(sign[k] == direct, 'four-source component sign/current/spin identity')
        require(four[k] <= direct <= gaussian, 'rooted mass and ordinary Wick bound')
        require(gaussian == math.factorial(k)*coeff4[(k-1)//2], 'rooted determinant-resolvent coefficient')
        zm=sum((p*sum(h[x] for x in range(n) if r[3] >> x & 1)**k for r,p in mixed.items()),F(0))
        za=sum((p*sum(h[x] for x in range(n) if r[3] >> x & 1)**k for r,p in fresh.items()),F(0))
        require(zm <= four[k], 'mixed mass dominated by four-source extension')
        require(za <= math.factorial(k)*coeff2[(k-1)//2], 'free weighted occupation bound')
        # Algebraic trace-budget majorant, exact for every retained coefficient.
        j=(k-1)//2
        rising=product(F(5,2)+i for i in range(j))/math.factorial(j)
        require(coeff4[j] <= 3*a*b**j*rising, 'four-source scalar bubble majorant')
        rows.append({'degree':k,'mixed':str(zm),'fresh':str(za),'four_source':str(four[k]),
                     'component_sign':str(sign[k]),'gaussian':str(gaussian)})
    # The derivative constants use only rational inequalities after squaring.
    require(F(6)**2*F(4,3)**7 < 18**2, 'four-source exponential derivative constant')
    require(F(3,2)**2*F(4,3)**5 < 4**2, 'two-source exponential derivative constant')
    # Deleted potential identity and deterministic source-weighted loss estimate.
    az=sum((p*sum(w[x]*sum(w[y]*m.covariance(m.all^s,x,y) for y in range(n))**2
                  for x in range(n))/v for s,p in q.items()),F(0))
    full_a=sum(w[x]*f[x]**2 for x in range(n))/v
    require(0 <= full_a-az <= 2*max(f)*bar_loss, 'source weighted deleted-potential capture')
    return {'name':name,'variance':str(v),'bubble':str(b),'source_potential':str(a),
            'delta':str(delta),'loss':str(bar_loss),'weighted_record_tv':str(e),
            'four_source_states':states,'raw_reconstruction_records':len(reconstructed),'physical_pair_states':nc_count,
            'nonmeeting_density_records':len(fresh),'omit_even_crossing_mass_error':str(missing_even),
            'omit_survival_mass_error':str(unweighted_active-(1-bar_loss)), 'moments':rows}


def run():
    t,s=F(3,5),F(4,5)
    models=[
      ('single_cemetery',1,[],[],[],[1],[2]),
      ('zero_observation',2,[(0,1)],[t],[s],[1,1],[0,0]),
      ('edge',2,[(0,1)],[t],[s],[1,1],[1,2]),
      ('nonuniform_path',3,[(0,1),(1,2)],[t,F(5,13)],[s,F(12,13)],[1,2,1],[2,0,1]),
      ('square_hidden',4,[(0,1),(1,2),(2,3),(3,0)],[t]*4,[s]*4,[1,0,1,0],[0,1,1,2]),
      ('square_full',4,[(0,1),(1,2),(2,3),(3,0)],[t]*4,[s]*4,[1,1,1,1],[1,1,1,1]),
      ('observation_disjoint_from_source',4,[(0,1),(2,3)],[t,t],[s,s],[1,1,0,0],[0,0,2,3]),
      ('zero_and_disconnected',4,[(0,1),(1,2),(2,3)],[t,F(0),F(5,13)],[s,F(1),F(12,13)],[1,1,2,0],[1,2,1,1]),
    ]
    rows=[run_model(*args) for args in models]
    require(any(F(r['omit_survival_mass_error']) > 0 for r in rows), 'missing survival weight rejected')
    require(any(F(r['omit_even_crossing_mass_error']) > 0 for r in rows), 'missing even crossings rejected')
    return {'scope':'finite exact source reconstruction and all-order-majorant low-degree regressions; no critical extrapolation',
       'models':rows,'totals':{k:sum(r[k] for r in rows) for k in ('four_source_states','raw_reconstruction_records','physical_pair_states','nonmeeting_density_records')},
       'guards':['repeated marks','native odd rather than full hole','surviving source variance retained',
                 'three exact current classes','no arbitrary-root moment claim','no Gaussian spin assumption'],
       'base_checker_sha256':hashlib.sha256(Path(__file__).with_name('check_defect_controlled_hole_neutrality.py').read_bytes()).hexdigest(),
       'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    text=json.dumps(run(),indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    else:
        print(text,end='')
