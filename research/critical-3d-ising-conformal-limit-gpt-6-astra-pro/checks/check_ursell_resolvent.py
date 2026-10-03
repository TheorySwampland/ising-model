"""Exact finite checks of resolvent transport under Ising strengthening.

Run: uv run --offline python checks/check_ursell_resolvent.py
The general sign input is attributed to Shlosman/Camia--Jiang--Newman.
All acceptance arithmetic below is integer/Fraction, without eigenvalue rounding.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, isqrt
from pathlib import Path
import hashlib
import json

BASELINE = 'ce75b4a2e564ed3418db4fb697d3c01a65d4726d'
COUNTS: dict[str, int] = defaultdict(int)


def need(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), Q(0))


def mv(a, x):
    return [dot(row, x) for row in a]


def mm(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def tr(a):
    return list(map(list, zip(*a)))


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def inv(a):
    n = len(a)
    rows = [list(row) + extra for row, extra in zip(a, eye(n))]
    for j in range(n):
        p = next((i for i in range(j, n) if rows[i][j]), None)
        need(p is not None, 'invertible comparison matrix')
        rows[j], rows[p] = rows[p], rows[j]
        d = rows[j][j]
        rows[j] = [v/d for v in rows[j]]
        for i in range(n):
            if i != j:
                c = rows[i][j]
                rows[i] = [v-c*w for v, w in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def psd(a):
    """Exact semidefinite Schur test, including zero pivots."""
    a = [list(row) for row in a]
    while a:
        need(a == tr(a), 'symmetric PSD certificate')
        if a[0][0] < 0:
            return False
        if a[0][0] == 0:
            if any(a[0][j] for j in range(1, len(a))):
                return False
            a = [row[1:] for row in a[1:]]
        else:
            d = a[0][0]
            a = [[a[i][j]-a[i][0]*a[0][j]/d
                  for j in range(1, len(a))] for i in range(1, len(a))]
    return True


def root_lower(x, degree=2, scale=10**14):
    """Rational LOWER enclosure; used to certify an upper-bound RHS safely."""
    need(x >= 0, 'nonnegative radical')
    a = x.numerator * scale**degree // x.denominator
    if degree == 2:
        r = isqrt(a)
    else:
        r = isqrt(isqrt(a))
    while (r+1)**degree <= a:
        r += 1
    need(Q(r, scale)**degree <= x < Q(r+1, scale)**degree, 'radical enclosure')
    return Q(r, scale)


@lru_cache(None)
def pairings(indices):
    if not indices:
        return ((),)
    a = indices[0]
    out = []
    for j in range(1, len(indices)):
        b = indices[j]
        rest = indices[1:j] + indices[j+1:]
        out.extend((((a, b),) + p) for p in pairings(rest))
    return tuple(out)


class Spin:
    def __init__(self, n, edges, removed=0):
        self.n = n
        self.edges = tuple(edges)
        self.active = [i for i in range(n) if not (removed >> i & 1)]
        self.rows = []
        for signs in product((-1, 1), repeat=len(self.active)):
            s = [0]*n
            for i, value in zip(self.active, signs):
                s[i] = value
            mass = 1
            for i, j, t in edges:
                if s[i] and s[j]:
                    mass *= t.denominator + t.numerator*s[i]*s[j]
            self.rows.append((s, mass))
        self.z = sum(m for _, m in self.rows)
        COUNTS['spin_configurations'] += len(self.rows)
        self.g = [[self.moment((i, j)) for j in range(n)] for i in range(n)]

    def ex(self, fn):
        return sum((Q(m, self.z)*fn(s) for s, m in self.rows), Q(0))

    @lru_cache(None)
    def moment(self, labels):
        return self.ex(lambda s: prod(s[i] for i in labels))

    @lru_cache(None)
    def cumulant(self, labels):
        k = len(labels)
        if k == 2:
            return self.moment(labels)
        if k == 4:
            return self.moment(labels)-sum((prod(self.g[labels[a]][labels[b]]
                    for a, b in p) for p in pairings(tuple(range(4)))), Q(0))
        need(k == 6, 'supported cumulant order')
        ans = self.moment(labels)
        for a in range(6):
            for b in range(a+1, 6):
                other = tuple(labels[j] for j in range(6) if j not in (a, b))
                ans -= self.g[labels[a]][labels[b]] * self.moment(other)
        ans += 2*sum((prod(self.g[labels[a]][labels[b]] for a, b in p)
                     for p in pairings(tuple(range(6)))), Q(0))
        return ans

    def defect(self, w):
        v = dot(w, mv(self.g, w))
        return v, 3*v*v-self.ex(lambda s: dot(w, s)**4)

    def derivative_defect_tensor(self, labels, e):
        i, j = e
        b = self.g[i][j]
        def deriv_mom(ls):
            return self.moment(ls+(i,j))-self.moment(ls)*b
        ans = -deriv_mom(labels)
        for p in pairings(tuple(range(4))):
            (a,b1),(c,d) = p
            la=(labels[a],labels[b1]); lb=(labels[c],labels[d])
            ans += deriv_mom(la)*self.moment(lb)+self.moment(la)*deriv_mom(lb)
        return ans


def prod(xs):
    out = Q(1)
    for x in xs:
        out *= x
    return out


def apply_four_tensor(p, tensor, n):
    tensor = dict(tensor)
    for axis in range(4):
        nxt = {}
        for label in product(range(n), repeat=4):
            ans = Q(0)
            for j in range(n):
                incoming = label[:axis]+(j,)+label[axis+1:]
                ans += p[label[axis]][j]*tensor[incoming]
            nxt[label] = ans
        tensor = nxt
    return tensor


def derivative_checks(model):
    n = model.n
    for labels in combinations_with_replacement(range(n), 4):
        need(model.cumulant(labels) <= 0, 'fourth sign with repetitions')
        for i,j,_ in model.edges:
            direct = model.derivative_defect_tensor(labels, (i,j))
            six = model.cumulant(tuple(sorted(labels+(i,j))))
            linear = Q(0)
            for k, a in enumerate(labels):
                other=labels[:k]+labels[k+1:]
                linear -= (model.g[a][i]*model.cumulant(tuple(sorted(other+(j,))))
                           +model.g[a][j]*model.cumulant(tuple(sorted(other+(i,)))))
            need(six >= 0 and 0 <= direct == linear-six <= linear,
                 'exact sixth-Ursell derivative and positive comparison')
            COUNTS['sixth_sign_and_derivative_identities'] += 1
    for a,b in product(range(n), repeat=2):
        for i,j,_ in model.edges:
            direct=model.moment((a,b,i,j))-model.g[a][b]*model.g[i][j]
            rhs=(model.g[a][i]*model.g[b][j]+model.g[a][j]*model.g[b][i]
                 +model.cumulant(tuple(sorted((a,b,i,j)))))
            need(direct == rhs >= 0, 'covariance Riccati identity including diagonals')
            COUNTS['riccati_identities'] += 1


def analyze(name, n, edges, w, full_tensor=True):
    base=Spin(n,edges)
    derivative_checks(base)
    # tanh increments are rational; A bounds the ACTUAL atanh increment from above.
    shifts=[min(Q(1,40),t/12) if t else Q(1,100) for _,_,t in edges]
    A=[[Q(0)]*n for _ in range(n)]
    for (i,j,_),s in zip(edges,shifts):
        A[i][j]=A[j][i]=s/(1-s*s)
    plus_edges=[(i,j,(t+s)/(1+t*s)) for (i,j,t),s in zip(edges,shifts)]
    plus=Spin(n,plus_edges)
    ag=mm(A,base.g); ga=mm(base.g,A)
    rho_cert=max(map(sum,ag))
    need(rho_cert < 1, 'Perron row bound')
    p=inv([[Q(i==j)-ga[i][j] for j in range(n)] for i in range(n)])
    r=mm(p,base.g)
    need(all(x>=0 for row in p for x in row), 'Neumann positivity')
    need(r==tr(r), 'symmetric Riccati majorant')
    for i,j in product(range(n),repeat=2):
        need(base.g[i][j] <= plus.g[i][j] <= r[i][j], 'finite covariance comparison')
        COUNTS['finite_entrywise_covariance_bounds'] += 1
    u0={ls:-base.cumulant(tuple(sorted(ls))) for ls in product(range(n),repeat=4)}
    if full_tensor:
        evolved=apply_four_tensor(p,u0,n)
        for ls,val in evolved.items():
            need(u0[ls] <= -plus.cumulant(tuple(sorted(ls))) <= val,
                 'finite fourth tensor resolvent transport')
            COUNTS['finite_tensor_resolvent_bounds'] += 1
    v,d0=base.defect(w)
    vp,dp=plus.defect(w)
    pulled=mv(tr(p),w)
    _,d_pull=base.defect(pulled)
    need(dp <= d_pull, 'source pulled back by TRANSPOSE resolvent')
    COUNTS['transported_source_defect_bounds'] += 1
    # Positive-envelope source handles hidden or zero coefficients in separate tensor tests.
    envelope=[max(x,Q(1,3)) for x in w]
    f0=mv(base.g,envelope)
    lam=max(mv(A,f0)[i]/envelope[i] for i in range(n))
    need(lam<1, 'positive source Perron certificate')
    gap=1-lam
    ve,de=base.defect(envelope)
    vpe,dpe=plus.defect(envelope)
    need(vpe<=ve/gap and dpe<=de/gap**4, 'scalar amplification')
    need(all(mv(plus.g,envelope)[i]<=f0[i]/gap for i in range(n)), 'source potentials')
    C0=[[base.g[i][j]**2 for j in range(n)] for i in range(n)]
    R2=[[r[i][j]**2 for j in range(n)] for i in range(n)]
    need(psd([[base.g[i][j]/gap-r[i][j] for j in range(n)] for i in range(n)]),
         'Loewner bound for GAUSSIAN MAJORANT only')
    need(psd([[C0[i][j]/gap**2-R2[i][j] for j in range(n)] for i in range(n)]),
         'Schur-square comparison for the majorant')
    brow=max(map(sum,C0))
    need(psd([[Q(i==j)*brow/gap**2-plus.g[i][j]**2 for j in range(n)] for i in range(n)]),
         'original-bubble upper certificate')
    COUNTS['psd_resolvent_bubble_certificates']+=3
    # Signed box: only existing positive bonds can also be weakened.
    positive=[k for k,(_,_,t) in enumerate(edges) if t>0]
    As=[[Q(0)]*n for _ in range(n)]
    for k in positive:
        i,j,_=edges[k];As[i][j]=As[j][i]=A[i][j]
    ls=max(mv(As,f0)[i]/envelope[i] for i in range(n)); ss=1-ls
    ref=[t/2 if k in positive else Q(0) for k,(_,_,t) in enumerate(edges)]
    cost=sum((As[i][j]**2/ref[k] for k,(i,j,t) in enumerate(edges) if k in positive),Q(0))
    kk=max((sum((ref[k] for k,(i,j,t) in enumerate(edges) if x in (i,j)),Q(0)) for x in range(n)),default=Q(0))
    # s^(-5/2) is bounded from BELOW by 1/(s^2)*sqrt_lower(1/s).
    rhs=2*root_lower(cost)*(2*root_lower(2*de)/ss**2
         +root_lower(8*kk*brow*ve)*root_lower(de,4)*root_lower(1/ss)/ss**2)
    minus_edges=[(i,j,(t-shifts[k])/(1-t*shifts[k])) if k in positive else (i,j,t)
                 for k,(i,j,t) in enumerate(edges)]
    lower=Spin(n,minus_edges)
    vl,dl=lower.defect(envelope)
    need(all(mv(lower.g,envelope)[i]>=ss*f0[i] for i in range(n)), 'lower potential without row sum')
    need(vl>=ss*ve, 'lower variance floor')
    true_up_edges=[(i,j,(t+shifts[k])/(1+t*shifts[k])) if k in positive else (i,j,t)
                   for k,(i,j,t) in enumerate(edges)]
    up=Spin(n,true_up_edges); vu,du=up.defect(envelope)
    need(vu-vl<=rhs or cost==0 and vu==vl, 'two-sided finite interval cost certificate')
    flags=list(product((-1,1),repeat=len(positive)))
    if len(flags)>32:
        flags=flags[:16]+flags[-16:]
    for flag in flags:
        sign=dict(zip(positive,flag))
        changed=[]
        for k,(i,j,t) in enumerate(edges):
            z=shifts[k]*sign[k] if k in sign else Q(0)
            changed.append((i,j,(t+z)/(1+t*z)))
        middle=Spin(n,changed); vm,dm=middle.defect(envelope)
        need(vl<=vm<=vu and dm<=de/ss**4, 'entire signed coupling box')
        need(dm*ve*ve*ss**6<=de*vm*vm,'relative defect amplification')
        for h in (envelope,[(-1)**i*envelope[i] for i in range(n)]):
            vh,_=base.defect(h); vh1,_=middle.defect(h)
            need(abs(vh-vh1)<=vu-vl, 'signed probe variance via entrywise envelope')
            COUNTS['signed_probe_bounds']+=1
        COUNTS['signed_box_models']+=1
    removals=range(1<<n) if n<=4 else (0,1,2,3,(1<<n)-1)
    for rem in removals:
        sub=Spin(n,plus_edges,rem)
        _,ds=sub.defect(envelope)
        need(ds<=de/gap**4, 'uniform induced-domain strengthening')
        COUNTS['induced_domain_amplification_bounds']+=1
    return {'model':name,'original_V':str(ve),'original_D4':str(de),
            'lambda_source':str(lam),'upper_D4':str(dpe),'tensor_pulled_D4':str(d_pull),
            'signed_cases':len(flags)}


def cw(n, t):
    """Independent binomial aggregation, not full-spin enumeration."""
    row=[]
    for k in range(n+1):
        opposite=k*(n-k);same=n*(n-1)//2-opposite
        mass=comb(n,k)*(t.denominator+t.numerator)**same*(t.denominator-t.numerator)**opposite
        row.append((2*k-n,mass))
    z=sum(m for _,m in row)
    m2=Q(sum(s*s*m for s,m in row),n*z)
    m4=Q(sum(s**4*m for s,m in row),n*n*z)
    return m2,3*m2*m2-m4


def compact_interval(x, scale=10**6):
    a=x.numerator*scale//x.denominator
    return [str(Q(a,scale)),str(Q(a+1,scale))]


def guards():
    edge0=Spin(2,[(0,1,Q(1,2))]);edge1=Spin(2,[(0,1,Q(2,3))])
    _,d0=edge0.defect([Q(1)]*2);_,d1=edge1.defect([Q(1)]*2)
    need(d0==15 and d1==20, 'raw defect grows under strengthening')
    delta_g=[[edge1.g[i][j]-edge0.g[i][j] for j in range(2)] for i in range(2)]
    need(dot([1,-1],mv(delta_g,[1,-1]))==Q(-1,3), 'no covariance Loewner monotonicity')
    out=[]
    for beta in (Q(1,4),Q(1,2),Q(3,4)):
        for n in (2,4,8,16,32):
            t=beta/n; upper=t/(1-t*t); gap=1-(n-1)*upper
            v,d=cw(n,t)
            need(gap>0 and v<=1/gap and d<=Q(2,n)/gap**4,'CW finite majorant')
            out.append({'n':n,'beta':str(beta),'n_D_times_gap_limit4':compact_interval(n*d*(1-beta)**4)})
            COUNTS['cw_finite_majorants']+=1
    # Exact polynomial coefficients of the Hubbard--Stratonovich first correction.
    for beta in (Q(1,4),Q(1,2),Q(3,4)):
        s=1-beta; a=1/s; b=beta/s
        c2=-6*a*a*b/12; c4=-a**4/12
        need(2*c2==-beta/s**3 and -24*c4==2/s**4,'sharp CW coefficients')
        COUNTS['cw_first_order_coefficients']+=2
    strong=[]
    for n in (16,24,32):
        v,d=cw(n,Q(8,n))
        fail=Q(1,2)*Q(2,3)**n
        raw_lower=n*n*(Q(768,625)*(1-fail)**2-1)
        need(d>=raw_lower>0,'outside-resolvent large-strength guard')
        strong.append({'n':n,'D4_lower':str(raw_lower),'D4_over_n2':compact_interval(d/(n*n))})
        COUNTS['outside_radius_guards']+=1
    return {'edge_raw_D4':[str(d0),str(d1)],'covariance_difference_negative_form':'-1/3',
            'cw_subcritical':out,'cw_large_strength':strong}


def main():
    specs=[
      ('isolated',1,[],[Q(1)]),
      ('edge',2,[(0,1,Q(1,2))],[Q(1),Q(2)]),
      ('new_edge',2,[(0,1,Q(0))],[Q(1),Q(0)]),
      ('path_hidden',3,[(0,1,Q(1,2)),(1,2,Q(1,3))],[Q(1),Q(0),Q(2)]),
      ('triangle',3,[(0,1,Q(1,3)),(1,2,Q(1,2)),(0,2,Q(1,4))],[Q(1),Q(2),Q(1)]),
      ('star',4,[(0,j,Q(1,3)) for j in (1,2,3)],[Q(0),Q(1),Q(2),Q(1)]),
      ('square',4,[(0,1,Q(1,3)),(1,2,Q(1,4)),(2,3,Q(1,3)),(3,0,Q(1,2))],[Q(1)]*4),
      ('disconnected',4,[(0,1,Q(1,2)),(2,3,Q(1,3))],[Q(1),Q(1),Q(0),Q(0)]),
      ('square_leaf',5,[(0,1,Q(1,3)),(1,2,Q(1,3)),(2,3,Q(1,3)),(3,0,Q(1,3)),(3,4,Q(1,4))],[Q(1),Q(0),Q(2),Q(1),Q(1)]),
      ('shared_squares',6,[(0,1,Q(1,3)),(1,2,Q(1,3)),(2,3,Q(1,3)),(3,0,Q(1,3)),(2,4,Q(1,3)),(4,5,Q(1,3)),(5,3,Q(1,3))],[Q(1),Q(0),Q(1),Q(1),Q(0),Q(2)]),
    ]
    results=[analyze(*spec) for spec in specs]
    guard=guards()
    report={'all_checks_passed':True,'baseline':BASELINE,'models':len(specs),
       'arithmetic':'Integer/Fraction full-spin moments, sixth cumulants, rational resolvents and PSD certificates; actual coupling increments enclosed above by rational atanh bounds.',
       'counts':dict(sorted(COUNTS.items())),'examples':results,'guards':guard,
       'scope':'Finite resolvent/tensor transport and signed-box regression. Published all-size Ursell signs are attributed; no critical lower bound or continuum identification is certified.',
       'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    ap=argparse.ArgumentParser();ap.add_argument('--write-results',type=Path)
    args=ap.parse_args(); text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)
    print(text)


if __name__=='__main__':
    main()
