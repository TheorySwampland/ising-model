"""Exact finite regressions for DSS curvature and magnetic pinning budgets.

Run: uv run --offline python checks/check_field_curvature_pinning.py
The general inequalities rest on the written proof and attributed DSS theorem.
This checker uses no floating-point eigenvalues, fitted exponents, or simulation.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
import hashlib
from itertools import combinations, combinations_with_replacement, product
import json
from math import gcd, prod
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def mask(ids) -> int:
    out = 0
    for i in ids:
        out ^= 1 << i
    return out


def walsh(v: list[int]) -> list[int]:
    out = v.copy()
    step = 1
    while step < len(out):
        for i in range(0, len(out), 2*step):
            for j in range(i, i+step):
                a, b = out[j], out[j+step]
                out[j], out[j+step] = a+b, a-b
        step *= 2
    return out


def spin_table(n, edges, ts, fields=None):
    require(len(edges) == len(ts) and all(0 <= t < 1 for t in ts), 'finite ferro edges')
    fields = fields if fields is not None else [Q(0)]*n
    require(len(fields) == n and all(-1 <= r <= 1 for r in fields), 'valid field tangents')
    spins = [tuple(1-2*((a >> i) & 1) for i in range(n)) for a in range(1 << n)]
    weights = [prod(t.denominator+t.numerator*s[i]*s[j] for (i,j),t in zip(edges,ts))
               * prod(r.denominator+r.numerator*s[i] for i,r in enumerate(fields)) for s in spins]
    c = walsh(weights)
    require(c[0] == sum(weights) > 0, 'positive partition sum')
    return spins, weights, c, c[0]


def psd(matrix, label):
    """Exact Schur elimination, allowing zero pivots only with a zero row.

    Integer matrices are divided by a positive gcd after each Schur step.
    This changes no sign and limits integer growth; no tolerance is used.
    """
    a = [list(row) for row in matrix]
    require(all(len(row) == len(a) for row in a), 'square matrix')
    require(all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a))), 'symmetric matrix')
    while a:
        pivot = a[0][0]
        require(pivot >= 0, label + ': negative Schur pivot')
        if pivot == 0:
            require(all(x == 0 for x in a[0]), label + ': nonzero row at zero pivot')
            a = [row[1:] for row in a[1:]]
            COUNTS['zero_schur_rows'] += 1
            continue
        a = [[pivot*a[i][j]-a[i][0]*a[0][j] for j in range(1,len(a))]
             for i in range(1,len(a))]
        if a and all(isinstance(x, int) for row in a for x in row):
            common = 0
            for row in a:
                for x in row:
                    common = gcd(common, abs(x))
            if common > 1:
                a = [[x//common for x in row] for row in a]
        COUNTS['positive_schur_pivots'] += 1
    COUNTS[label] += 1


def cov(c, z, n):
    return [[Q(c[mask((i,j))]*z-c[1 << i]*c[1 << j],z*z) for j in range(n)] for i in range(n)]


def neg_third(c, z, b, n):
    return [[-c[mask((b,i,j))]*z*z
             +(c[1 << b]*c[mask((i,j))]+c[1 << i]*c[mask((b,j))]
               +c[1 << j]*c[mask((b,i))])*z
             -2*c[1 << b]*c[1 << i]*c[1 << j] for j in range(n)] for i in range(n)]


def fourth_slice(c, z, a, b, n):
    g = lambda i,j: c[mask((i,j))]
    return [[g(a,b)*g(i,j)+g(a,i)*g(b,j)+g(a,j)*g(b,i)-c[mask((a,b,i,j))]*z
             for j in range(n)] for i in range(n)]


def source_values(spins, w):
    return [sum(a*b for a,b in zip(w,s)) for s in spins]


def central_data(weights, values):
    z = sum(weights)
    m1,m2,m3,m4 = [Q(sum(p*x**k for p,x in zip(weights,values)),z) for k in range(1,5)]
    return m1, m2-m1*m1, -(m4-4*m1*m3-3*m2*m2+12*m1*m1*m2-6*m1**4)


def wasserstein_raw(weights_a, weights_b, values):
    za,zb = sum(weights_a),sum(weights_b)
    da,db = defaultdict(int),defaultdict(int)
    for a,b,x in zip(weights_a,weights_b,values):
        da[x] += a
        db[x] += b
    xs = sorted(set(values))
    ca=cb=0
    answer=Q(0)
    for x,y in zip(xs,xs[1:]):
        ca += da[x]
        cb += db[x]
        answer += abs(Q(ca,za)-Q(cb,zb))*(y-x)
    return answer


def add_tanh(a, b):
    require(abs(b) < 1, 'finite added field')
    return (a+b)/(1+a*b)


def tanh_multiple(t, k):
    r=Q(0)
    for _ in range(k):
        r=add_tanh(r,t)
    return r


def grid(shape):
    points=list(product(*(range(d) for d in shape)))
    edges=[(i,j) for i,j in combinations(range(len(points)),2)
           if sum(abs(x-y) for x,y in zip(points[i],points[j])) == 1]
    return len(points),edges


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=UNIT/'output/field-curvature-pinning-checks.json')
    args=parser.parse_args()
    models=[('single',1,[],[]),('independent-four',4,[],[])]
    for shape in ((2,1,1),(4,1,1),(2,2,1),(3,2,1),(2,2,2)):
        n,edges=grid(shape)
        for t in (Q(1,8),Q(1,3),Q(1,2),Q(3,4)):
            models.append((f'grid-{shape}-t-{t}',n,edges,[t]*len(edges)))
    n,edges=grid((2,2,3))
    models.append(('twelve-site-grid',n,edges,[Q(1,3)]*len(edges)))
    n,edges=grid((2,2,2))
    models.append(('inhomogeneous-cube',n,edges,[Q(0) if i%4==0 else Q(1,5) if i%4==1 else Q(2,3) for i in range(len(edges))]))
    models.append(('disconnected-pairs',4,[(0,1),(2,3)],[Q(1,2),Q(1,3)]))
    examples=[]
    for name,n,edges,ts in models:
        spins,weights,c,z=spin_table(n,edges,ts)
        require(all(c[m] == 0 for m in range(1<<n) if m.bit_count()%2), 'spin-flip symmetry')
        G=[[Q(c[mask((i,j))],z) for j in range(n)] for i in range(n)]
        slices={}
        for a,b in combinations_with_replacement(range(n),2):
            T=fourth_slice(c,z,a,b,n)
            slices[a,b]=T
            psd(T,'fourth_slice_psd')
            for i in range(n):
                require(T[a][i] == 2*c[mask((a,b))]*c[mask((a,i))], 'repeated anchor column')
                require(T[i][i] == 2*c[mask((a,i))]*c[mask((b,i))], 'repeated free leg diagonal')
                COUNTS['slice_anchor_diagonal_identities'] += 1
            # Direct expectations provide the field-line Hessian, independently of tensor contraction.
            v=[1 if i%2 == 0 else -2 for i in range(n)]
            y=source_values(spins,v)
            vy=Q(sum(p*q*q for p,q in zip(weights,y)),z)
            xa=Q(sum(p*s[a]*q for p,s,q in zip(weights,spins,y)),z)
            xb=Q(sum(p*s[b]*q for p,s,q in zip(weights,spins,y)),z)
            abyy=Q(sum(p*s[a]*s[b]*q*q for p,s,q in zip(weights,spins,y)),z)
            hessian=abyy-G[a][b]*vy-2*xa*xb
            contraction=Q(sum(v[i]*T[i][j]*v[j] for i in range(n) for j in range(n)),z*z)
            require(hessian == -contraction <= 0,'arbitrary signed field-line Hessian')
            COUNTS['direct_field_line_hessians'] += 1

        sources=[[1]*n,[(i%3)+1 for i in range(n)],
                 [int(i in (0,n-1)) for i in range(n)],[int(i==0) for i in range(n)]]
        for w in sources:
            values=source_values(spins,w)
            vn=sum(p*q*q for p,q in zip(weights,values))
            m4n=sum(p*q**4 for p,q in zip(weights,values))
            dn=3*vn*vn-m4n*z
            fn=[sum(c[mask((i,j))]*w[j] for j in range(n)) for i in range(n)]
            din=[3*vn*fn[i]-z*sum(p*s[i]*q**3 for p,s,q in zip(weights,spins,values)) for i in range(n)]
            Kn=[[vn*c[mask((i,j))]+2*fn[i]*fn[j]
                 -z*sum(p*s[i]*s[j]*q*q for p,s,q in zip(weights,spins,values)) for j in range(n)] for i in range(n)]
            psd(Kn,'source_matrix_psd')
            require(dn > 0 and dn <= 2*vn*vn,'positive defect bounded by twice variance squared')
            require(sum(w[i]*Kn[i][j]*w[j] for i in range(n) for j in range(n)) == dn,'source matrix contraction')
            for i in range(n):
                require(sum(Kn[i][j]*w[j] for j in range(n)) == din[i], 'mixed source column')
                require(Kn[i][i] == 2*fn[i]*fn[i], 'source matrix diagonal')
                require(din[i]*z >= 2*fn[i]**3,'pinned remainder sign')
                require(din[i]**2 <= 2*fn[i]**2*dn,'source PSD Cauchy bound')
                require(2*fn[i]**4 <= dn*z*z and fn[i]*din[i] <= dn*z,'hidden pin bounds')
                COUNTS['hidden_pin_cauchy_and_remainder_bounds'] += 1
                D=Q(dn,z*z);F=Q(fn[i],z);V=Q(vn,z);Di=Q(din[i],z*z)
                for r in (Q(0),Q(1,3),Q(1,2),Q(2,3),Q(3,4),Q(1),Q(-1,2)):
                    pw=[p*(r.denominator+r.numerator*s[i]) for p,s in zip(weights,spins)]
                    mean,var,Dh=central_data(pw,values)
                    sq=r*r
                    require(mean == r*F and var == V-sq*F*F,'one-site mean and variance')
                    require(Dh == D-4*sq*F*Di+6*sq*sq*F**4,'central one-site fourth cumulant')
                    lower=(1-sq)*(1-3*sq) if sq <= Q(2,3) else Q(-1,3)
                    require(lower*D <= Dh <= D and abs(Dh) <= D,'one-site universal bounds')
                    if w == [int(j==i) for j in range(n)] and sq <= Q(2,3):
                        require(Dh == lower*D,'sharp one-spin factor')
                        COUNTS['sharp_single_spin_equalities'] += 1
                    COUNTS['one_site_central_transport_cases'] += 1

            profiles=[[Q(1,3) if i%2==0 else Q(0) for i in range(n)],
                      [Q(1,2) if i%2==0 else Q(-1,3) for i in range(n)],
                      [Q(1) if i==0 else Q(-1) if i==n-1 and n>1 else Q(0) for i in range(n)]]
            for r in profiles:
                _,pw,_,_=spin_table(n,edges,ts,r)
                mean,var,_=central_data(pw,values)
                B=sum(abs(r[i])*Q(fn[i],z) for i in range(n))
                A=sum(abs(x) for x in r)
                W=wasserstein_raw(weights,pw,values)
                require(abs(mean) <= B and W <= 2*B,'mean and Wasserstein pin budget')
                require(2*B**4 <= A**4*Q(dn,z*z),'defect-controlled effective budget')
                if all(x>=0 for x in r) or all(x<=0 for x in r):
                    require(W == abs(mean) <= B,'one-sign optimal Wasserstein identity')
                    COUNTS['one_sign_wasserstein_identities'] += 1
                COUNTS['multi_site_magnetic_budgets'] += 1
                for t in (Q(-2,3),Q(-1,3),Q(0),Q(1,3),Q(2,3)):
                    shifted=[add_tanh(r[i],tanh_multiple(t,w[i])) for i in range(n)]
                    _,sw,_,_=spin_table(n,edges,ts,shifted)
                    _,var,_=central_data(sw,values)
                    require(var <= Q(vn,z),'DSS variance upper bound on tilted source line')
                    COUNTS['centered_log_mgf_curvature_checks'] += 1

        # At positive fields the third-cumulant matrix and the ordered covariance
        # difference are checked on the actual spin law, with all repetitions.
        profiles=[[Q(0)]*n,[Q(1,3)]*n,
                  [Q(1,2) if i%2==0 else Q(0) for i in range(n)],
                  [Q(1) if i==0 else Q(0) for i in range(n)]]
        for r in profiles:
            _,_,pc,pz=spin_table(n,edges,ts,r)
            C=cov(pc,pz,n)
            up=[(1+x)/2 for x in r]
            _,_,uc,uz=spin_table(n,edges,ts,up)
            U=cov(uc,uz,n)
            psd([[C[i][j]-U[i][j] for j in range(n)] for i in range(n)],'ordered_field_covariance_psd')
            for b in range(n):
                N=neg_third(pc,pz,b,n)
                psd(N,'matrix_ghs_psd')
            # A separately enumerated zero-field ghost graph verifies the Schur identity.
            if n <= 8 and all(x<1 for x in r):
                ge=edges+[(i,n) for i in range(n)]
                gt=ts+r
                _,_,gc,gz=spin_table(n+1,ge,gt)
                for b in range(n):
                    T=fourth_slice(gc,gz,n,b,n+1)
                    require(Q(gc[mask((n,b))],gz) == Q(pc[1<<b],pz),'ghost magnetization')
                    N=neg_third(pc,pz,b,n)
                    for i in range(n):
                        for j in range(n):
                            S=Q(T[i][j],gz*gz)-2*Q(pc[1<<b]*pc[1<<i]*pc[1<<j],pz**3)
                            require(S == Q(N[i][j],pz**3),'ghost Schur complement equals matrix GHS')
                            COUNTS['ghost_schur_identities'] += 1
        COUNTS['models'] += 1
        if n == 12:
            examples.append({'model':name,'spins_enumerated':1<<n,'fourth_slices':n*(n+1)//2})

    # Independently calculated two-site negative controls.
    spins,weights,c,z=spin_table(2,[(0,1)],[Q(1,2)])
    values=source_values(spins,[1,1]);_,_,D0=central_data(weights,values)
    _,one,_,_=spin_table(2,[(0,1)],[Q(1,2)],[Q(1,2),Q(0)])
    _,both,_,_=spin_table(2,[(0,1)],[Q(1,2)],[Q(1,2),Q(1,2)])
    _,_,D1=central_data(one,values);_,_,D2=central_data(both,values)
    require((D0,D1,D2)==(Q(15),Q(723,128),Q(-100,27)), 'distinct-site iteration counterexample')
    false_lower=D0*Q(3,16)**2
    require(D2 < 0 < false_lower,'multiplicative retention refuted')
    _,_,mixc,mixz=spin_table(2,[(0,1)],[Q(1,2)],[Q(1,2),Q(-1,2)])
    mixC=cov(mixc,mixz,2)
    contrast=mixC[0][0]+mixC[1][1]-2*mixC[0][1]
    require(contrast==Q(54,49)>1,'mixed-sign Loewner comparison refuted')
    _,_,Dsigned=central_data(weights,source_values(spins,[1,-1]))
    require(Dsigned==-1,'signed-source defect positivity refuted')
    flatten=[[Q(2),Q(1),Q(1,2)],[Q(1),Q(1,2),Q(1)],[Q(1,2),Q(1),Q(2)]]
    q=[1,-2,1]
    require(sum(q[i]*flatten[i][j]*q[j] for i in range(3) for j in range(3))==-1,'pair-flattening PSD refuted')
    # The bound minimization uses these exact algebraic nonnegative remainders.
    for s in [Q(k,60) for k in range(61)]:
        for u in [Q(k,40) for k in range(41)]:
            p=1-4*s*u+3*s*s*u*u
            if s<=Q(2,3):
                require(p-(1-s)*(1-3*s)==s*(1-u)*(4-3*s*(u+1))>=0,'endpoint minimization')
            else:
                require(p+Q(1,3)==3*(s*u-Q(2,3))**2>=0,'interior minimization')
            COUNTS['rational_minimization_identities'] += 1
    require((1-Q(2,3))*(1-3*Q(2,3))==Q(-1,3),'sharp global lower constant')
    report={
        'all_exact_checks_passed':True,
        'arithmetic':'Integer spin enumeration, exact rational covariance/cumulants, and Schur elimination without eigenvalue tolerances.',
        'counts':dict(sorted(COUNTS.items())),
        'examples':examples,
        'distinct_site_iteration_counterexample':{
            'edge_tanh':'1/2','field_tanh':['1/2','1/2'],'source':[1,1],
            'zero_field_D':str(D0),'one_site_D':str(D1),'two_site_D':str(D2),'false_product_lower':str(false_lower)},
        'mixed_sign_field_counterexample':{'contrast_variance_zero':'1','contrast_variance_tilted':str(contrast)},
        'negative_controls_rejected':[
            'PSD of arbitrary pair-index flattening',
            'nonnegative-source hypothesis dropped from fourth-source matrix',
            'Loewner covariance domination extended to mixed-sign fields',
            'zero-field one-site retention multiplied at two different field sites'],
        'proof_sha256':hashlib.sha256((UNIT/'work/field-curvature-and-pinning-budget.md').read_bytes()).hexdigest(),
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Only the listed finite identities, positive matrices and negative controls. The universal result uses the written proof and DSS Corollary 1.3; no critical amplitude, full-history audit, independent-agent or formal certification.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
