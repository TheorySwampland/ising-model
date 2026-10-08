"""Exact finite spin/partition calibration of native-witness-response NW identities.

All arithmetic is rational in tanh(edge coupling) and tanh(local field).
The component weights are reconstructed by finite subset recursion, with no
integer-current cutoff. This is an author calibration, not an independent audit.
"""
from __future__ import annotations
from fractions import Fraction as F
import hashlib, itertools, json
from pathlib import Path

def subsets(n):
    return sorted(range(1<<n),key=lambda x:(x.bit_count(),x))

def finite(n,edges,hs,b):
    z2={0:F(1)}; means={0:[F(0)]*n}; cov={0:[[F(0)]*n for _ in range(n)]}
    raw={}
    for S in subsets(n)[1:]:
        verts=[i for i in range(n) if S>>i&1]; terms=[]; factor=F(1)
        for a,c,t in edges:
            if S>>a&1 and S>>c&1:factor/=1-t*t
        for i in verts:factor/=1-hs[i]*hs[i]
        for signs in itertools.product((-1,1),repeat=len(verts)):
            spin=[0]*n
            for i,s in zip(verts,signs):spin[i]=s
            w=F(1)
            for a,c,t in edges:
                if S>>a&1 and S>>c&1:w*=1+t*spin[a]*spin[c]
            for i in verts:w*=1+hs[i]*spin[i]
            terms.append((spin,w))
        norm=sum(w for _,w in terms); z2[S]=factor*(norm/F(1<<len(verts)))**2
        mean=[sum(w*sp[i] for sp,w in terms)/norm for i in range(n)]
        means[S]=mean
        cov[S]=[[sum(w*sp[i]*sp[j] for sp,w in terms)/norm-mean[i]*mean[j] for j in range(n)] for i in range(n)]
        raw[S]=(terms,norm)
    return z2,means,cov,raw

def quadratic(b,A):return sum(b[i]*A[i][j]*b[j] for i in range(len(b)) for j in range(len(b)))

def one(n,edges,b,qs,fields):
    full=(1<<n)-1; z0,m0,g0,raw0=finite(n,edges,[F(0)]*n,b)
    W={0:F(0)}
    for S in subsets(n)[1:]:
        W[S]=z0[S]*quadratic(b,g0[S])-sum(W[T]*z0[S^T] for T in range(1,S) if T&S==T)
        assert W[S]>=0
    V=quadratic(b,g0[full]); weights={C:W[C]*z0[full^C]/z0[full] for C in W}
    assert sum(weights.values())==V
    potential=[sum(g0[full][i][j]*b[j] for j in range(n)) for i in range(n)]
    terms,norm=raw0[full]
    fourth=sum(w*sum(b[k]*sp[k] for k in range(n))**4 for sp,w in terms)/norm
    deficit=(3*V*V-fourth)/(2*V*V)
    BB={C:[[g0[full][i][j]-g0[full^C][i][j] for j in range(n)] for i in range(n)] for C in W}
    c4checks=0
    for i in range(n):
        for j in range(n):
            moment=sum(w*sum(b[k]*sp[k] for k in range(n))**2*sp[i]*sp[j] for sp,w in terms)/norm
            k4=moment-V*g0[full][i][j]-2*potential[i]*potential[j]
            assert sum(weights[C]*BB[C][i][j] for C in W)==-k4/2
            assert all(F(0)<=BB[C][i][j]<=g0[full][i][j] for C in W)
            c4checks+=1
    assert sum(weights[C]*quadratic(b,BB[C]) for C in W)==deficit*V*V
    mass2=sum(weights[C]*sum(qs[i] for i in range(n) if C>>i&1)**2 for C in W)
    hs2=sum(weights[C]*sum(qs[i]*qs[j]*BB[C][i][j]**2 for i in range(n) for j in range(n)) for C in W)
    rhs=2*sum(qs[i]*qs[j]*potential[i]*g0[full][i][j]*potential[j] for i in range(n) for j in range(n))
    assert mass2+hs2==rhs
    generator_checks=0; restricted_sign_checks=0
    for h in fields:
        zh,mh,gh,_=finite(n,edges,h,b)
        rho={C:W[C]*zh[full^C]/zh[full] for C in W}
        assert sum(rho.values())==quadratic(b,gh[full])
        for i in range(n):
            value=F(0)
            increments={}
            for C in W:
                d=(mh[full^C][i] if not C>>i&1 else F(0))-mh[full][i]
                increments[C]=rho[C]*(d*d-(1 if C>>i&1 else 0))
                value+=increments[C]
            covXi=sum(b[j]*gh[full][i][j] for j in range(n))
            assert value==-covXi*covXi
            generator_checks+=1
            for T in range(1,1<<n):
                # This finite fixture check is not a general theorem.
                assert sum(v for C,v in increments.items() if C&T)<=0
                restricted_sign_checks+=1
    return dict(vertices=n,edges=[[a,c,str(t)] for a,c,t in edges],source=list(map(str,b)),rates=list(map(str,qs)),variance=str(V),deficit=str(deficit),mass_second_numerator=str(mass2),deletion_hs_numerator=str(hs2),sum_rule_rhs=str(rhs),cumulant_entries=c4checks,generator_cases=generator_checks,finite_restricted_sign_cases=restricted_sign_checks)

def main():
    fixtures=[]
    specs=[(1,[]),(2,[(0,1,F(1,3))]),(3,[(0,1,F(1,3)),(1,2,F(1,2))]),(3,[(0,1,F(1,3)),(1,2,F(1,2)),(0,2,F(1,4))]),(4,[(0,1,F(1,3)),(1,2,F(1,3)),(2,3,F(1,3)),(3,0,F(1,3))])]
    for n,edges in specs:
        for variant in range(2):
            b=[F(i+1,n) if variant else F(1) for i in range(n)]
            qs=[F(i+1,n+1) for i in range(n)]
            fields=[[F(0)]*n,[F((-1)**i,3) for i in range(n)],[F((-1)**(i+1),2) for i in range(n)]]
            fixtures.append(one(n,edges,b,qs,fields))
    t=F(1,3); hard=2*t*t/(1+t*t); hit=2*t*t-t**4; correction=t**4*(1-t*t)/(1+t*t)
    assert hit-hard==correction==F(4,405)
    path=Path(__file__)
    out=dict(status="pass_exact_finite_calibration",scope="Analytic identities calibrated by exact finite spin sums; no critical extrapolation and no proof of the general restricted sign.",script_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),fixtures=fixtures,totals={key:sum(x[key] for x in fixtures) for key in ["cumulant_entries","generator_cases","finite_restricted_sign_cases"]},three_vertex_subtractive_term=dict(edge_tanh=str(t),hard_energy=str(hard),augmented_hit_mass=str(hit),strict_negative_correction=str(correction)))
    Path("batch15-native-witness-check.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({k:v for k,v in out.items() if k!="fixtures"},indent=2))

if __name__=="__main__":main()
