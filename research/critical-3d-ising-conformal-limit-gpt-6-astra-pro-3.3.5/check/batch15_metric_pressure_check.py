"""Author calibration: finite ORIGINAL free-cube Gibbs laws, not critical estimates."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import log, exp, tanh, cosh
import json
from pathlib import Path

verts=list(product(range(2),repeat=3))
edges=[]
for i,x in enumerate(verts):
    for axis in range(3):
        y=list(x);y[axis]+=1
        if tuple(y) in verts: edges.append((i,verts.index(tuple(y)),axis))
even=[i for i,x in enumerate(verts) if sum(x)%2==0]
odd=[i for i in range(8) if i not in even]
states=list(product((-1,1),repeat=8))
weights=[Q(2)**(sum(s[i]*s[j] for i,j,k in edges)//2) for s in states]
Z=sum(weights)
p=[w/Z for w in weights]
params=[(-1.2,.7),(0.,1.1),(.8,-.9),(1.3,1.3)]
tol=3e-11
counts={"rational_states":0,"rational_fibers":0,"rational_variance_towers":0,
        "numeric_mixed_laws":0,"numeric_conditional_laplace":0,
        "numeric_conditional_derivatives":0,"walsh_patterns":0}
largest_error=0.
def close(a,b):
    global largest_error
    err=abs(a-b); largest_error=max(largest_error,err)
    assert err<tol,(a,b,err)
def normalized(a):
    z=sum(a);return [v/z for v in a],z
def tm(H):
    r=Q(2)**H;return (r-1)/(r+1)
cube_results=[]
for u in [(1,-1,0),(1,1,-2),(2,-3,1)]:
    b=[Q(u[k],7) for i,j,k in edges]
    rows=[]
    for s in states:
        F=sum(be*s[i]*s[j] for be,(i,j,k) in zip(b,edges))
        H={x:sum(s[j] if i==x else s[i] for i,j,k in edges if x in (i,j)) for x in even}
        B={x:sum(be*(s[j] if i==x else s[i]) for be,(i,j,k) in zip(b,edges) if x in (i,j)) for x in even}
        m={x:tm(H[x]) for x in even}
        M=sum(m[x]*B[x] for x in even)
        V=sum((1-m[x]**2)*B[x]**2 for x in even)
        rows.append(dict(F=F,M=M,I=F-M,V=V,H=H,B=B,m=m))
        counts["rational_states"]+=1
    for name in ["F","M","I"]:
        assert sum(pi*r[name] for pi,r in zip(p,rows))==0
    groups={}
    for i,s in enumerate(states): groups.setdefault(tuple(s[j] for j in odd),[]).append(i)
    for inds in groups.values():
        mass=sum(p[i] for i in inds)
        q={i:p[i]/mass for i in inds}
        r=rows[inds[0]]
        assert all(rows[i]["M"]==r["M"] and rows[i]["V"]==r["V"] for i in inds)
        for i in inds:
            pp=Q(1)
            for x in even: pp*= (1+states[i][x]*r["m"][x])/2
            assert q[i]==pp
        assert sum(q[i]*rows[i]["I"] for i in inds)==0
        assert sum(q[i]*rows[i]["I"]**2 for i in inds)==r["V"]
        counts["rational_fibers"]+=1
        for t,lam in params:
            A={i:float(q[i])*exp(lam*float(rows[i]["I"])) for i in inds}
            mg=sum(A.values())
            K=sum(log(cosh(log(2)/2*r["H"][x]+lam*float(r["B"][x])))
                  -log(cosh(log(2)/2*r["H"][x]))
                  -lam*float(r["m"][x]*r["B"][x]) for x in even)
            close(log(mg),K)
            remainder=abs(K-lam**2*float(r["V"])/2)
            bound=abs(lam)**3/3*sum(abs(float(r["B"][x]))**3 for x in even)
            assert remainder<=bound+tol
            means=[float(r["B"][x])*(tanh(log(2)/2*r["H"][x]+lam*float(r["B"][x]))-float(r["m"][x])) for x in even]
            J=sum(means)
            W=sum(float(r["B"][x])**2/cosh(log(2)/2*r["H"][x]+lam*float(r["B"][x]))**2 for x in even)
            jm=sum(A[i]*float(rows[i]["I"]) for i in inds)/mg
            vm=sum(A[i]*(float(rows[i]["I"])-jm)**2 for i in inds)/mg
            close(J,jm);close(W,vm)
            counts["numeric_conditional_laplace"]+=1
            counts["numeric_conditional_derivatives"]+=2
    varF=sum(pi*r["F"]**2 for pi,r in zip(p,rows))
    varM=sum(pi*r["M"]**2 for pi,r in zip(p,rows))
    EV=sum(pi*r["V"] for pi,r in zip(p,rows))
    assert varF==EV+varM
    counts["rational_variance_towers"]+=1
    numeric=[]
    for t,lam in params:
        qt,z0=normalized([float(pi)*exp(t*float(r["M"])) for pi,r in zip(p,rows)])
        pt,z1=normalized([float(pi)*exp(t*float(r["M"])+lam*float(r["I"])) for pi,r in zip(p,rows)])
        delta=log(z1/z0)
        L=[exp(lam*float(r["I"])-delta) for r in rows]
        for a,bb,ll in zip(pt,qt,L):close(a,bb*ll)
        KLf=sum(a*log(a/bb) for a,bb in zip(pt,qt))
        KLr=sum(bb*log(bb/a) for a,bb in zip(pt,qt))
        close(KLr,delta)
        close(KLf,lam*sum(a*float(r["I"]) for a,r in zip(pt,rows))-delta)
        tvodd=0.
        for inds in groups.values():
            r=rows[inds[0]]
            pm=sum(pt[i] for i in inds);qm=sum(qt[i] for i in inds)
            K=sum(log(cosh(log(2)/2*r["H"][x]+lam*float(r["B"][x])))
                  -log(cosh(log(2)/2*r["H"][x]))
                  -lam*float(r["m"][x]*r["B"][x]) for x in even)
            close(pm,qm*exp(K-delta))
            tvodd+=abs(pm-qm)/2
        # Actual finite-law tower for F under the MIXED law.
        Ef=sum(a*float(r["F"]) for a,r in zip(pt,rows))
        varf=sum(a*(float(r["F"])-Ef)**2 for a,r in zip(pt,rows))
        ew=0.; ey=0.; ey2=0.
        for inds in groups.values():
            mass=sum(pt[i] for i in inds);r=rows[inds[0]]
            J=sum(float(r["B"][x])*(tanh(log(2)/2*r["H"][x]+lam*float(r["B"][x]))-float(r["m"][x])) for x in even)
            W=sum(float(r["B"][x])**2/cosh(log(2)/2*r["H"][x]+lam*float(r["B"][x]))**2 for x in even)
            y=float(r["M"])+J
            ew+=mass*W;ey+=mass*y;ey2+=mass*y*y
        close(varf,ew+ey2-ey*ey)
        numeric.append(dict(t=t,lam=lam,delta=delta,KL_forward=KLf,KL_reverse=KLr,
                            TV_odd=tvodd,TV_full=sum(abs(a-bb) for a,bb in zip(pt,qt))/2))
        counts["numeric_mixed_laws"]+=1
    cube_results.append(dict(u=u,var_F=str(varF),var_M=str(varM),EV=str(EV),numeric=numeric))

# Exact Walsh coefficient audit at beta=log(z)/2, all signs and zero-sum patterns.
walsh=[]
for z in [2,3,5]:
    A=(Q(z)**2-1)/(Q(z)**2+1);B=(Q(z)**4-1)/(Q(z)**4+1)
    g2=(2*A+B)/8;g4=(B-2*A)/8
    patterns=[]
    for i in range(1,6):
        c=[Q(0)]*6;c[0]=1;c[i]=-1;patterns.append(c)
    patterns += [[Q(1),Q(1),Q(-1),Q(-1),Q(0),Q(0)],
                 [Q(5),Q(-1),Q(-1),Q(-1),Q(-1),Q(-1)],
                 [Q(1),Q(1),Q(1),Q(1),Q(-2),Q(-2)]]
    for c in patterns:
        co={}
        for k in range(7):
            for J in combinations(range(6),k):
                v=Q(0)
                for s in product((-1,1),repeat=6):
                    zz=Q(z)**sum(s)
                    m=(zz-1)/(zz+1)
                    prodJ=1
                    for j in J:prodJ*=s[j]
                    v+=m*sum(cj*sj for cj,sj in zip(c,s))*prodJ/64
                co[J]=v
                expected=(g2 if k==2 else g4 if k==4 else Q(0))*sum(c[j] for j in J)
                assert v==expected,(z,c,J,v,expected)
        norm=sum(abs(v) for v in co.values())
        pair=sum(abs(c[i]+c[j]) for i,j in combinations(range(6),2))
        assert norm==A*pair/2
        assert pair<=4*sum(abs(v) for v in c)
        if all(c[2*i]==c[2*i+1] for i in range(3)):
            assert norm==3*A*sum(abs(v) for v in c)/2
        counts["walsh_patterns"]+=1
    walsh.append(dict(z=z,A=str(A),gamma2=str(g2),gamma4=str(g4)))
out=dict(status="PASS",scope="Finite original free cube and six-symbol algebra only; no critical numerical estimate.",
         beta="log(2)/2",states=256,odd_records=16,counts=counts,float_tolerance=tol,
         max_float_identity_error=largest_error,cube_results=cube_results,walsh=walsh,
         limits="No infinite-volume self-averaging or Gaussian limit is numerically asserted; these use the manuscript DLR proof.")
outpath=Path(__file__).with_name("batch15-metric-pressure-check.json")
outpath.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:out[k] for k in ["status","counts","max_float_identity_error"]},indent=2))
