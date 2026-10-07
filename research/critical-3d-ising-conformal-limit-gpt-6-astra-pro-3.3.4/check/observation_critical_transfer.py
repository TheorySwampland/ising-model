"""Exact finite checks for observation-critical-transfer.md (OC).

The weighted Schur checks use rational square kernels, including zeros and
a non-PSD kernel. Gaussian polynomials are expanded independently in spins
and independent noise and compared with the full cumulant Gram formulas.
These finite checks do not establish any critical non-Gaussian amplitude.
"""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement, permutations
from math import prod, isqrt, factorial
from pathlib import Path
import json

ASSERTIONS = 0

def check(v):
    global ASSERTIONS
    ASSERTIONS += 1
    assert v

def fsqrt(x):
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    assert a * a == x.numerator and b * b == x.denominator
    return F(a, b)

def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F())

def solve(A, b):
    n = len(b)
    a = [list(A[i]) + [b[i]] for i in range(n)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        d = a[j][j]
        a[j] = [v/d for v in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                d = a[i][j]
                a[i] = [u-d*v for u, v in zip(a[i], a[j])]
    return [a[i][-1] for i in range(n)]

def psd(A):
    a = [list(row) for row in A]
    n = len(a)
    for j in range(n):
        d = a[j][j]
        if d < 0:
            return False
        if not d:
            if any(a[i][j] for i in range(j+1, n)):
                return False
            continue
        for i in range(j+1, n):
            for k in range(i, n):
                a[k][i] -= a[i][j]*a[k][j]/d
                a[i][k] = a[k][i]
    return True

def schur_checks():
    mu = [F(1,9), F(4,9), F(4,9)]
    kernels = [
        [[F(1),F(1,4),F(1,9)],[F(1,4),F(4,9),F(1,16)],[F(1,9),F(1,16),F(1,4)]],
        [[F(1),F(),F()],[F(),F(4),F()],[F(),F(),F(9)]],
        [[F(),F(1,4),F()],[F(1,4),F(),F(1,9)],[F(),F(1,9),F()]],
        [[F(i*i*j*j,81) for j in (1,2,3)] for i in (1,2,3)],
    ]
    triples = list(product(range(3), repeat=3))
    masses = [prod(mu[i] for i in t) for t in triples]
    reps = {
        2: [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)],
        4: [(0,1),(1,3),(3,2),(2,4),(4,5),(5,0)],
        6: [(0,3),(3,1),(1,4),(4,2),(2,5),(5,0)],
    }
    out = []
    for number, k in enumerate(kernels):
        R = max(sum(mu[j]*k[i][j] for j in range(3)) for i in range(3))
        q = [min(k[a][b], k[a][c], k[b][c]) for a,b,c in triples]
        M = [[min(k[x][a]*k[b][c], k[x][b]*k[a][c], k[x][c]*k[a][b])
              for a,b,c in triples] for x in range(3)]
        for x in range(3):
            check(sum(M[x][j]*q[j]*masses[j] for j in range(27)) <= R**3)
        for j in range(27):
            check(sum(mu[x]*M[x][j] for x in range(3)) <= R*q[j])
        for cross, edges in reps.items():
            if cross == 2:
                p = [fsqrt(k[a][b]*k[b][c]) for a,b,c in triples]
                q6 = p
            elif cross == 4:
                p = [fsqrt(k[a][b]) for a,b,c in triples]
                q6 = [fsqrt(k[b][c]) for a,b,c in triples]
            else:
                p = q6 = [F(1)]*27
            L = []
            for x in triples:
                row = []
                for y in triples:
                    lab = x+y
                    row.append(prod(fsqrt(k[lab[a]][lab[b]]) for a,b in edges))
                L.append(row)
            for i in range(27):
                check(sum(L[i][j]*q6[j]*masses[j] for j in range(27)) <= R**3*p[i])
            for j in range(27):
                check(sum(L[i][j]*p[i]*masses[i] for i in range(27)) <= R**3*q6[j])
        out.append({"kernel":number, "row_bound":str(R), "six_cycle_crossings":[2,4,6],
                    "four_point_rows":3, "four_point_columns":27})
    return out

def polyadd(*polys):
    d = {}
    for p in polys:
        for k,c in p.items():
            d[k] = d.get(k,F())+c
    return {k:c for k,c in d.items() if c}

def polymul(p, q):
    d = {}
    for (s,n),a in p.items():
        for (t,m),b in q.items():
            key = (s^t, tuple(x+y for x,y in zip(n,m)))
            d[key] = d.get(key,F())+a*b
    return {k:c for k,c in d.items() if c}

def scale(p, c):
    return {k:v*c for k,v in p.items() if v*c}

def gaussian_gram_checks():
    graphs = [
        ("star",4,[(0,1,F(1,3)),(0,2,F(1,3)),(0,3,F(1,3))],{0:F(1)}),
        ("path",4,[(0,1,F(1,4)),(1,2,F(1,3)),(2,3,F(1,5))],{0:F(1),2:F(1,3)}),
        ("independent",4,[],{1:F(1),2:F(-1,2),3:F(1,3)}),
    ]
    obs=[1,2,3]
    triples=list(combinations_with_replacement(range(3),3))
    zero=(0,0,0)
    outcomes=[]
    for name, nspin, edges, wx in graphs:
        law=[]
        for s in product((-1,1),repeat=nspin):
            weight=prod((F(1)+t*s[i]*s[j] for i,j,t in edges),start=F(1))
            law.append((s,weight))
        Z=sum(w for s,w in law)
        mom={}
        for mask in range(1<<nspin):
            mom[mask]=sum(w*prod(s[i] for i in range(nspin) if mask>>i&1)
                          for s,w in law)/Z
        def sm(labels):
            mask=0
            for i in labels: mask^=1<<i
            return mom[mask]
        def tm(labels):
            return F(1,2)**len(labels)*sm([obs[i] for i in labels])
        def xm(labels):
            return sum(w*F(1,2)**len(labels)*sm([i]+[obs[j] for j in labels])
                       for i,w in wx.items())
        def u4(labels):
            i,j,k,l=labels
            return tm(labels)-tm([i,j])*tm([k,l])-tm([i,k])*tm([j,l])-tm([i,l])*tm([j,k])
        def matchings(labels):
            if not labels:
                yield []
                return
            a=labels[0]
            for j in range(1,len(labels)):
                b=labels[j]
                for rest in matchings(labels[1:j]+labels[j+1:]):
                    yield [(a,b)]+rest
        def u6(labels):
            value=tm(labels)
            for a in range(6):
                for b in range(a+1,6):
                    rest=[labels[i] for i in range(6) if i not in (a,b)]
                    value-=tm([labels[a],labels[b]])*tm(rest)
            value+=2*sum(prod(tm([labels[a],labels[b]]) for a,b in mat)
                           for mat in matchings(list(range(6))))
            return value
        C=[[tm([i,j]) for j in range(3)] for i in range(3)]
        v=[xm([i]) for i in range(3)]
        d=[xm(list(t))-sum(xm([t[j]])*C[t[(j+1)%3]][t[(j+2)%3]]
                           for j in range(3)) for t in triples]
        leading=sum(F(1,prod(factorial(t.count(i)) for i in range(3)))*x*x
                    for t,x in zip(triples,d))
        X={(1<<i,zero):w for i,w in wx.items()}
        for alpha in (F(1,4),F(1,9),F(1,16)):
            def expected(p):
                value=F()
                for (mask,powers),c in p.items():
                    g=F(1)
                    for n in powers:
                        if n%2: g=F();break
                        g*=prod(range(1,n,2))*alpha**(n//2)
                    value+=c*mom[mask]*g
                return value
            A=[]
            for i in range(3):
                noise=tuple(1 if j==i else 0 for j in range(3))
                A.append({(1<<obs[i],zero):alpha/2,(0,noise):F(1)})
            V=[[alpha*(i==j)+alpha*alpha*C[i][j] for j in range(3)] for i in range(3)]
            zeta=[]
            for i,j,k in triples:
                zeta.append(polyadd(polymul(polymul(A[i],A[j]),A[k]),
                            scale(A[k],-V[i][j]),scale(A[j],-V[i][k]),scale(A[i],-V[j][k])))
            features=A+zeta
            Gram=[[expected(polymul(p,q)) for q in features] for p in features]
            source=[expected(polymul(X,p)) for p in features]
            for i in range(3):
                check(source[i]==alpha*v[i])
                for j in range(3):check(Gram[i][j]==V[i][j])
                for j,t in enumerate(triples):
                    check(Gram[i][3+j]==alpha**4*u4([i]+list(t)))
            for j,t in enumerate(triples):
                if source[3+j]!=alpha**3*d[j]:
                    raise AssertionError((name,alpha,t,source[3+j],alpha**3*d[j],d))
                check(source[3+j]==alpha**3*d[j])
                for k,u in enumerate(triples):
                    predicted=sum(prod(V[t[i]][u[p[i]]] for i in range(3))
                                  for p in permutations(range(3)))
                    predicted+=alpha**4*sum(V[t[i]][u[jj]]*u4(
                        [t[l] for l in range(3) if l!=i]+
                        [u[l] for l in range(3) if l!=jj])
                        for i in range(3) for jj in range(3))
                    predicted+=alpha**6*u6(list(t)+list(u))
                    check(Gram[3+j][3+k]==predicted)
            M=[alpha]*3+[alpha**3*prod(factorial(t.count(i)) for i in range(3)) for t in triples]
            check(psd([[Gram[i][j]-(M[i] if i==j else 0) for j in range(13)] for i in range(13)]))
            lin=solve(V,source[:3])
            schur=[[Gram[3+i][3+j]-dot([Gram[k][3+i] for k in range(3)],
                      solve(V,[Gram[k][3+j] for k in range(3)]))
                    for j in range(10)] for i in range(10)]
            residual=[source[3+j]-dot([Gram[k][3+j] for k in range(3)],lin) for j in range(10)]
            gain=dot(source,solve(Gram,source))-dot(source[:3],lin)
            check(gain==dot(residual,solve(schur,residual)))
            check(gain>=0)
            check(psd([[schur[i][j]-(M[3+i] if i==j else 0) for j in range(10)] for i in range(10)]))
            outcomes.append({"graph":name,"alpha":str(alpha),"complete_cubic_gain":str(gain),
                             "gain_divided_by_alpha_cubed":str(gain/alpha**3),
                             "one_sixth_full_source_tensor_norm_squared":str(leading)})
    return outcomes

def star_check():
    r=F(1,3); L=1+2*r*r
    mass=24*r**6/L**3
    check(mass==F(24,1331))
    records=[]
    for n in (1,4,16,64):
        # Squared cumulant per ordered distinct triple avoids square roots.
        one=4*r**6/(n*L**3)
        check(n*6*one==mass)
        records.append({"stars":n,"target_fourth_deficit":str(F(2,n)),
                        "distinct_source_tensor_mass":str(mass)})
    return records

result={"status":"PASS","scope":"finite exact algebra; no critical amplitude test",
        "weighted_cycle_schur":schur_checks(),
        "full_gaussian_cubic_gram":gaussian_gram_checks(),
        "independent_star_obstruction":star_check()}
result["exact_assertions"]=ASSERTIONS
target=Path(__file__).with_name("observation-critical-transfer-result.json")
target.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"status":result["status"],"exact_assertions":ASSERTIONS,
                  "weighted_kernels":len(result["weighted_cycle_schur"]),
                  "full_gram_records":len(result["full_gaussian_cubic_gram"]),
                  "star_sizes":len(result["independent_star_obstruction"])}))

