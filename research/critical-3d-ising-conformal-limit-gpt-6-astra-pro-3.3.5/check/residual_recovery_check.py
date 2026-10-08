"""Finite calibration only; not a critical Ising pressure or spectral computation."""
from fractions import Fraction as F
from itertools import product, combinations
from math import cos, pi, log1p, sqrt, log, exp
from pathlib import Path
import json

root = Path(__file__).resolve().parent
edges = [(0,1),(2,3),(0,2),(1,3)]
signs = [1,1,-1,-1]
square = []
for r in [F(1,20),F(1,5),F(1,2),F(4,5)]:
    Z=F(0); M=F(0); M2=F(0); M4=F(0)
    G=[[F(0) for j in range(4)] for i in range(4)]
    values={}
    for sigma in product([-1,1],repeat=4):
        wt=F(1)
        for i,j in edges: wt*=1+r*sigma[i]*sigma[j]
        q=sum(s*sigma[i]*sigma[j] for s,(i,j) in zip(signs,edges))
        assert q==(sigma[0]-sigma[3])*(sigma[1]-sigma[2])
        values[q]=values.get(q,F(0))+wt
        Z+=wt; M+=wt*q; M2+=wt*q*q; M4+=wt*q**4
        for i,j in product(range(4),repeat=2): G[i][j]+=wt*sigma[i]*sigma[j]
    G=[[x/Z for x in row] for row in G]
    cb=(1+6*r*r+r**4)/(1-r*r)**2
    assert Z==16*(1+r**4)
    assert M==0
    assert G[0][1]==(r+r**3)/(1+r**4)
    assert G[0][3]==(cb-1)/(cb+3)
    assert M2/Z==16/(cb+3)
    assert M4/Z==256/(cb+3)
    dvar=G[0][0]+G[3][3]-2*G[0][3]
    cross=G[0][1]-G[0][2]-G[3][1]+G[3][2]
    assert cross==0
    gaussian_var=dvar*dvar
    assert gaussian_var==64/(cb+3)**2
    defect=M2/Z-gaussian_var
    assert defect==16*(cb-1)/(cb+3)**2 and defect>0
    square.append({'tanh_beta':str(r),'configurations':16,
                   'ising_variance':str(M2/Z),'gaussian_variance':str(gaussian_var),
                   'positive_variance_defect':str(defect),
                   'Q_distribution':{str(k):str(v/Z) for k,v in sorted(values.items())}})

def tanh_multiple(r,k):
    z=F(0)
    for _ in range(abs(k)): z=(z+r)/(1+z*r)
    return z if k>=0 else -z
walsh_cases=0; conditional_pressure_cases=0
csets=[[F(1),F(1),F(-1),F(-1),F(0),F(0)],
       [F(2),F(-1),F(3),F(-2),F(-1),F(-1)],
       [F(1,3),F(-1,3),F(2,5),F(-2,5),F(1,7),F(-1,7)]]
for r in [F(1,20),F(1,5),F(1,2),F(4,5)]:
    A=tanh_multiple(r,2); B=tanh_multiple(r,4)
    gamma2=(2*A+B)/8; gamma4=(B-2*A)/8
    assert gamma2>0 and gamma4<0
    for c in csets:
        assert sum(c)==0
        for s in product([-1,1],repeat=6):
            H=sum(s); m=tanh_multiple(r,H); field=sum(cj*sj for cj,sj in zip(c,s))
            sums={}
            for d in [2,4]:
                val=F(0)
                for J in combinations(range(6),d):
                    sp=1
                    for j in J: sp*=s[j]
                    val+=sum(c[j] for j in J)*sp
                sums[d]=val
            assert m*field==gamma2*sums[2]+gamma4*sums[4]
            walsh_cases+=1
            for t in [-0.75,-0.25,0.25,0.75]:
                b=float(field); mu=float(m)
                log_cond=log((1+mu)/2*exp(t*b)+(1-mu)/2*exp(-t*b))
                excess=log_cond-t*mu*b
                assert excess>=-1e-11
                assert excess<=0.5*t*t*b*b+1e-11
                conditional_pressure_cases+=1

# Exact periodic coefficient identity, arbitrary sampled profile and test vectors.
L=4; vertices=list(product(range(L),repeat=3)); u=[1,-1,0]
h={x:F(x[0]**2+3*x[1]-2*x[2]+1,7) for x in vertices}
def step(x,i,s=1): return tuple((x[j]+(s if j==i else 0))%L for j in range(3))
b={(x,i):F(u[i],16)*(h[x]+h[step(x,i)]) for x in vertices for i in range(3)}
d={x:sum((b[(x,i)]+b[(step(x,i,-1),i)])/2 for i in range(3)) for x in vertices}
assert sum(b.values())==0 and sum(d.values())==0
for x in vertices:
    assert d[x]==F(1,32)*sum(u[i]*(h[step(x,i)]+h[step(x,i,-1)]-2*h[x]) for i in range(3))
identity_cases=0
for k in range(1,33):
    z={x:F(((x[0]+1)*(k+2)+x[1]*x[2]*k)%13-6,3) for x in vertices}
    spin={x:1 if (((x[0]+1)*(k+2)+x[1]*x[2]*k)%7)<3 else -1 for x in vertices}
    for values,is_spin in [(z,False),(spin,True)]:
        pair=sum(be*values[x]*values[step(x,i)] for (x,i),be in b.items())
        grad=-sum(be*(values[step(x,i)]-values[x])**2 for (x,i),be in b.items())/2
        diagonal=sum(d[x]*values[x]**2 for x in vertices)
        assert pair==grad+diagonal
        if is_spin: assert diagonal==0 and pair==grad
        identity_cases+=1

# Explicit auxiliary massless Gaussian torus, not the actual critical G.
# Constant profile, u=(1,-1,0), zero Fourier mode fixed to zero.
torus=[]
for L in [4,6,8,12,16]:
    eigen=[]
    for n in product(range(L),repeat=3):
        if n==(0,0,0): eigen.append(0.0); continue
        a=[1-cos(2*pi*j/L) for j in n]
        omega=2*sum(a)
        eigen.append(-(a[0]-a[1])/omega/L**1.5)
    op=max(abs(x) for x in eigen); hs2=sum(x*x for x in eigen)
    assert abs(op*L**1.5-0.5)<1e-12
    assert hs2<=0.25+1e-12
    assert abs(sum(eigen))<1e-10
    t=2.0
    assert 2*t*op<1
    pressure=-0.5*sum(log1p(-2*t*x)+2*t*x for x in eigen)
    error=abs(pressure-t*t*hs2)
    upper=4*t**3*op*hs2/(1-2*t*op)
    assert error<=upper+1e-12
    torus.append({'L':L,'modes':L**3,'scaled_operator_norm':op*L**1.5,
                  'HS_squared':hs2,'t':t,'centered_log_mgf':pressure,
                  'quadratic_error':error,'proved_remainder_upper':upper})

out={'status':'PASS','scope':'Author calibration, not an independent proof review.',
     'square_exact_rational_cases':square,
     'six_neighbor_Walsh_exact_cases':walsh_cases,
     'mixed_pin_conditional_pressure_float_cases':conditional_pressure_cases,
     'periodic_source_identity':{'L':4,'vertices':64,'edges':192,'exact_test_vectors':identity_cases},
     'auxiliary_gaussian_torus_float_cases':torus,
     'limitations':['No critical three-dimensional Ising sampling or pressure computation.',
                    'Gaussian torus uses explicit 1/omega covariance, not actual critical G.',
                    'Fourier checks are floating point calibration; analytic bounds are proved in manuscript.',
                    'Square and source-polynomial identities use exact rational arithmetic.']}
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','square_cases':len(square),'identity_vectors':identity_cases,'gaussian_cases':len(torus),'Walsh_exact_cases':walsh_cases,'conditional_pressure_cases':conditional_pressure_cases}))
