"""Exact bridge response and rooted Gram transport checks.

Run: uv run --offline python checks/check_bridge_gram_transfer.py
The current oracle analytically sums every multiplicity. No floating arithmetic
or exploratory search output is used in this report.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json
import sympy as sp
from check_source_averaged_current_transfer import induced_data, component_recurrence, direct_current_law

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def collision(mu, nu):
    """Bilinear DIRECT intersection; subset zeta transform counts disjointness."""
    n = len(mu).bit_length()-1
    below = list(nu)
    for bit in range(n):
        for mask in range(1 << n):
            if mask >> bit & 1:
                below[mask] += below[mask ^ (1 << bit)]
    full = (1 << n)-1
    return sum(mu)*sum(nu)-sum(p*below[full ^ s] for s,p in enumerate(mu))


def data(n, edges, ts, w, oracle=False):
    W,V,G,D = induced_data(n, edges, ts, w)
    _, law = component_recurrence(n,W,V)
    mu = [V[-1]*p for p in law]
    N = collision(mu,mu)
    if oracle:
        other,Z = direct_current_law(n,edges,ts,w)
        require(other == law and Z == W[-1]*V[-1], 'independent current law/normalizer')
        COUNTS['independent_current_oracles'] += 1
    COUNTS['finite_source_models'] += 1
    return {'F':D-N,'D':D,'v':V[-1],'A':N/V[-1]**2,'G':G,'mu':mu}


def root_profile(n, edges, ts, w, r):
    base = data(n,edges,ts,w)
    e = [Q(int(i==r)) for i in range(n)]
    rho = data(n,edges,ts,e)['mu']
    wp = [a+b for a,b in zip(w,e)]
    plus = data(n,edges,ts,wp)
    eta = [(z-a-b)/2 for z,a,b in zip(plus['mu'],base['mu'],rho)]
    require(all(x>=0 for x in eta),'positive mixed source measure')
    m = sum(w[i]*base['G'][i][r] for i in range(n))
    require(sum(eta)==m,'mixed source total mass')
    require(sum(p for s,p in enumerate(base['mu']) if s>>r&1)==m*m,'root visit mass')
    # Third root-inserted spin moment, independent of the current recurrence.
    z = m3 = Q(0)
    for signs in product((-1,1),repeat=n):
        wt = prod(t.denominator+t.numerator*signs[a]*signs[b] for (a,b),t in zip(edges,ts))
        M = sum(a*b for a,b in zip(w,signs))
        z += wt; m3 += wt*M**3*signs[r]
    T = 3*base['v']*m-m3/z
    j,k = collision(base['mu'],eta),collision(base['mu'],rho)
    f1,f2 = 4*(T-j),8*m*m-2*k
    C,U = f2-3*m*m,f1-m**3
    Delta = 4*m*U-C*C
    for h in [Q(1,3),Q(2)]:
        ww = w[:]; ww[r] += h
        actual = data(n,edges,ts,ww)
        require(actual['F']==base['F']+f1*h+f2*h*h+4*m*h**3+h**4,'full root polynomial')
        COUNTS['root_polynomial_equalities'] += 1
    return dict(base, m=m, f1=f1, f2=f2, C=C, U=U, Delta=Delta, j=j, k=k, T=T)


def bridge_value(p,q,t):
    a,b=p['m'],q['m']
    return (p['F']+q['F']+t*(b*p['f1']+a*q['f1'])
            +t*t*(a*a*q['f2']+b*b*p['f2']-8*a*a*b*b)+2*t**4*a*a*b*b)


def gram_fields(p):
    return [p['m'],p['U'],p['C'],p['Delta']]


def symbolic_checks():
    a,b,t,C,D,U,V,z,m,h = sp.symbols('a b t C D U V z m h',positive=True)
    d1=4*a*U-C*C; d2=4*b*V-D*D
    raw=t*(b*(a**3+U)+a*(b**3+V))+t*t*(a*a*(3*b*b+D)+b*b*(3*a*a+C)-8*a*a*b*b)+2*t**4*a*a*b*b
    sos=t*b/(4*a)*((C+2*t*a*b)**2+d1)+t*a/(4*b)*((D+2*t*a*b)**2+d2)+t*(1-t*t)*a*b*((a-b)**2+2*(1-t)*a*b)
    require(sp.expand(raw-sos)==0,'bridge sum of squares')
    m1=m+h; C1=C+6*m*h+3*h*h; U1=U+(2*C+3*m*m)*h+9*m*h*h+3*h**3
    rhs=(m+h)/m*(4*m*U-C*C)+h/m*(C-2*m*m+m*h)**2+h*(h+m)*(3*h*h+8*m*h+8*m*m)
    require(sp.expand(4*m1*U1-C1*C1-rhs)==0,'root-load Gram transport')
    m1=t*m; C1=t*t*(C-2*(1-t*t)*m*m); U1=t*(U+(1-t*t)*m**3)
    rhs=t*t*(4*m*U-C*C+(1-t*t)*(C+2*t*t*m*m)**2+4*(1-t*t)**2*m**4)
    require(sp.expand(4*m1*U1-C1*C1-rhs)==0,'root-move Gram transport')
    # Both coefficient profiles are formal cone elements, NOT physical models.
    q=10-20*t+8*t**3
    require(q.subs(t,sp.Rational(3,4))==-sp.Rational(13,8),'cone does not imply monotonicity')
    require(4*2*(-2)-(-2)**2==-20,'cone not closed under root identification')
    COUNTS['symbolic_identities'] += 5


def run():
    symbolic_checks()
    blocks=[
      ('single',1,[],[],[Q(2)],0),
      ('edge',2,[(0,1)],[Q(1,2)],[Q(1),Q(2)],0),
      ('path-hidden',3,[(0,1),(1,2)],[Q(1,3),Q(2,3)],[Q(1),Q(0),Q(2)],0),
      ('triangle',3,[(0,1),(1,2),(2,0)],[Q(1,2),Q(1,3),Q(1,4)],[Q(1),Q(3),Q(2)],0),
      ('disconnected-root',2,[],[],[Q(0),Q(1)],0),
    ]
    profiles=[]
    for _,n,ed,ts,w,r in blocks:
        p=root_profile(n,ed,ts,w,r)
        # These finite checks do not extend the Gram condition to all graphs.
        require(p['U']>=0 and p['Delta']>=0,'specified profile is Gram admissible')
        profiles.append(p)
    rows=[]
    for ii,jj in [(0,0),(0,1),(1,1),(1,2),(1,3),(2,3),(3,3),(4,1)]:
        name,n,ed,ts,w,r=blocks[ii]; nam2,nn,ee,tt,ww,rr=blocks[jj]
        p,q=profiles[ii],profiles[jj]
        for t in [Q(0),Q(1,4),Q(2,3)]:
            edges=ed+[(a+n,b+n) for a,b in ee]+[(r,rr+n)]
            actual=data(n+nn,edges,ts+tt+[t],w+ww,
                        oracle=(t==Q(1,4) and len(edges)<=5))
            expected=bridge_value(p,q,t)
            require(actual['F']==expected,'all-loop bridge formula')
            a,b=p['m'],q['m']
            require(actual['v']==p['v']+q['v']+2*t*a*b,'new variance normalization')
            require(actual['F']-p['F']-q['F']>=2*t*(1-t)**2*(1+t)*a*a*b*b,'positive bridge margin')
            N=p['D']-p['F']+q['D']-q['F']+4*t*(b*p['j']+a*q['j'])+2*t*t*(a*a*q['k']+b*b*p['k'])+(4*t*t-2*t**4)*a*a*b*b
            require(N==actual['D']-actual['F'],'complete collision sector allocation')
            COUNTS['complete_bridge_equalities']+=1
            rows.append({'components':[name,nam2],'t':str(t),'increment':str(expected-p['F']-q['F'])})
        vertex=rr+n;keep=[i for i in range(n+nn) if i!=vertex];mp={i:k for k,i in enumerate(keep)};mp[vertex]=mp[r]
        ew=[Q(0)]*(n+nn-1)
        for i,z in enumerate(w+ww):ew[mp[i]]+=z
        ee0=ed+[(a+n,b+n) for a,b in ee]
        merged=data(n+nn-1,[(mp[a],mp[b]) for a,b in ee0],ts+tt,ew)
        require(merged['F']==bridge_value(p,q,Q(1)), 'locked bridge independently merged graph')
        COUNTS['locked_bridge_limits']+=1
    for args,p in zip(blocks,profiles):
        name,n,ed,ts,w,r=args
        for h in [Q(0),Q(1,2),Q(3)]:
            m,C,U=p['m'],p['C'],p['U']
            newm=m+h;newC=C+6*m*h+3*h*h;newU=U+(2*C+3*m*m)*h+9*m*h*h+3*h**3
            require(newU>=0 and 4*newm*newU-newC*newC>=0,'actual load cone')
            COUNTS['root_load_cone_checks']+=1
        for t in [Q(0),Q(1,3),Q(3,4)]:
            moved=root_profile(n+1,ed+[(r,n)],ts+[t],w+[Q(0)],n)
            m,C,U=p['m'],p['C'],p['U']
            require(moved['F']==p['F'],'source-free leaf margin invariant')
            require(moved['m']==t*m and moved['C']==t*t*(C-2*(1-t*t)*m*m)
                    and moved['U']==t*(U+(1-t*t)*m**3),'all root transport fields')
            require(moved['U']>=0 and moved['Delta']>=0,'actual moved cone')
            COUNTS['root_transport_equalities']+=1
    path_rows=[]
    for ts,weights in [([Q(1,2)]*3,[Q(1),Q(1)]),
                       ([Q(1,3),Q(2,3),Q(3,4)],[Q(2),Q(3,7)]),
                       ([Q(1,2),Q(1,4)],[Q(0),Q(2)])]:
        # The variable edge precedes the fixed path. Graph remains a genuine tree.
        b=prod(ts);S0=sum(1-t*t for t in ts);u,v=weights
        co=[u**4+v**4,4*b*u*v*(u*u+v*v),2*u*u*v*v*b*b*(2-S0),Q(0),2*u*u*v*v*b*b]
        der=[co[1],2*co[2],Q(0),4*co[4]]
        for x in [Q(0),Q(1,7),Q(1,2),Q(4,5)]:
            allts=[x]+ts;n=len(allts)+1;ed=[(i,i+1) for i in range(n-1)];w=[u]+[Q(0)]*(n-2)+[v]
            actual=data(n,ed,allts,w,oracle=x==Q(1,7))
            require(actual['F']==sum(c*x**i for i,c in enumerate(co)),'physical path polynomial')
            require(sum(c*x**i for i,c in enumerate(der))>=0,'specified derivative guard')
            COUNTS['physical_path_values']+=1
        path_rows.append({'fixed_t':list(map(str,ts)),'source':list(map(str,weights)),
                          'margin_ascending':list(map(str,co)), 'derivative_ascending':list(map(str,der))})
    require(path_rows[0]['derivative_ascending']==['1','-1/64','0','1/8'],'physical negative monomial coefficient')
    # Algebraic profiles delimit the exact strength of the proved hypothesis.
    p={'m':Q(1),'f1':Q(5),'f2':Q(-1),'F':Q(1),'C':Q(-4),'U':Q(4),'Delta':Q(0)}
    require(bridge_value(p,p,Q(3,4))-2==Q(321,128),'formal positive increment despite negative derivative')
    proof=UNIT/'work/bridge-gram-transfer.md'
    return {'all_exact_checks_passed':True,
      'arithmetic':'Rational spin moments, full source-current component measures, independent all-multiplicity oracle, exact symbolic square identities.',
      'counts':dict(sorted(COUNTS.items())), 'bridges':rows, 'path_polynomials':path_rows,
      'profile_values':[{'name':b[0],'m_U_C_Delta':list(map(str,gram_fields(p)))} for b,p in zip(blocks,profiles)],
      'formal_not_physical_guard':{'m':'1','f1':'5','f2':'-1','bridge_derivative_at_3_4':'-13/8','identified_gram_determinant':'-20'},
      'scope':'Exact arbitrary-component bridge identity; positive increment requires the stated rooted Gram matrices. Path two-source monotonicity is proved analytically, not from finite values. The separate inherited cube checker supplies the cube application. No general graph sign or critical CFT claim.',
      'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
