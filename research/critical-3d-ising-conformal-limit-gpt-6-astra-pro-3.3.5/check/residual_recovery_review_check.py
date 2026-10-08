"""Independent RR review: exact Ising finite laws, not author replay."""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
from hashlib import sha256
import json
import math


def avg(values, weights):
    return sum(v*w for v,w in zip(values,weights))/sum(weights)


def spinprod(s, indices):
    out=1
    for j in indices:
        out*=s[j]
    return out


def tanh_field(z, H):
    power=z**H
    return (power-1)/(power+1)


def four_cycle():
    edges=[(0,1),(2,3),(0,2),(1,3)]
    signs=[1,1,-1,-1]
    spins=list(product([-1,1],repeat=4))
    rows=[]
    for z in map(F,[2,3,5]):
        energies=[sum(s[a]*s[b] for a,b in edges) for s in spins]
        weights=[z**(E//2) for E in energies]
        Z=sum(weights)
        G=[[avg([s[a]*s[b] for s in spins],weights) for b in range(4)] for a in range(4)]
        Q=[sum(c*s[a]*s[b] for c,(a,b) in zip(signs,edges)) for s in spins]
        c=(z*z+1/(z*z))/2
        var=avg([q*q for q in Q],weights)
        vg=sum(c1*c2*(G[a][c_]*G[b][d]+G[a][d]*G[b][c_])
               for c1,(a,b) in zip(signs,edges)
               for c2,(c_,d) in zip(signs,edges))
        assert Z==4*(c+3)
        assert avg(Q,weights)==0
        assert G[0][1]==(z*z-1/(z*z))/2/(c+3)
        assert G[0][3]==(c-1)/(c+3)
        assert var==16/(c+3) and vg==64/(c+3)**2
        assert var-vg==16*(c-1)/(c+3)**2>0
        for m in [-2,-1,0,1,2]:
            direct=avg([z**(m*q) for q in Q],weights)
            formula=(c+2+(z**(4*m)+z**(-4*m))/2)/(c+3)
            assert direct==formula
        rows.append(dict(z=str(z),ising_variance=str(var),gaussian_variance=str(vg),
                         variance_gap=str(var-vg)))
    return dict(couplings=3,configurations_per_coupling=16,
                exact_mgf_checks=15,results=rows)


def walsh():
    spins=list(product([-1,1],repeat=6))
    cases=0
    coefficient_checks=0
    for z in map(F,[2,3,5]):
        A=tanh_field(z,2)
        B=tanh_field(z,4)
        C=tanh_field(z,6)
        ac={1:(5*A+4*B+C)/32,3:(-3*A+C)/32,5:(5*A-4*B+C)/32}
        for size in [1,3,5]:
            for inds in combinations(range(6),size):
                actual=sum(tanh_field(z,sum(s))*spinprod(s,inds) for s in spins)/64
                assert actual==ac[size]
                coefficient_checks+=1
        for j in range(5):
            c=[F(int(i==j)-int(i==5)) for i in range(6)]
            for s in spins:
                left=tanh_field(z,sum(s))*sum(ci*si for ci,si in zip(c,s))
                right=F(0)
                for size,coef in [(2,(2*A+B)/8),(4,(B-2*A)/8)]:
                    right+=coef*sum(sum(c[i] for i in inds)*spinprod(s,inds)
                                    for inds in combinations(range(6),size))
                assert left==right
                cases+=1
        assert (B-2*A)/8<0
    return dict(exact_polynomial_cases=cases,exact_walsh_coefficients=coefficient_checks,
                coefficient_vectors="A basis of the sum-zero coefficient space, five vectors.",
                arithmetic="Fraction; beta = log(z)/2 for z=2,3,5.")


def cube_decimation():
    vertices=list(product(range(2),repeat=3))
    edges=[(i,j) for i,j in combinations(range(8),2)
           if sum(abs(a-b) for a,b in zip(vertices[i],vertices[j]))==1]
    ev=[i for i,x in enumerate(vertices) if sum(x)%2==0]
    od=[i for i in range(8) if i not in ev]
    patterns=[
        [F([1,-1,0][next(k for k in range(3) if vertices[i][k]!=vertices[j][k])]) for i,j in edges],
        [F(1 if j%2==0 else -1) for j in range(12)],
        [F(j)-F(11,2) for j in range(12)]
    ]
    spins=list(product([-1,1],repeat=8))
    z=F(2)
    weights=[z**(sum(s[i]*s[j] for i,j in edges)//2) for s in spins]
    trials=0
    towers=0
    min_margin=float("inf")
    for coeff in patterns:
        fvals=[sum(b*s[i]*s[j] for b,(i,j) in zip(coeff,edges)) for s in spins]
        assert avg(fvals,weights)==0
        groups={}
        for k,s in enumerate(spins):
            groups.setdefault(tuple(s[i] for i in od),[]).append(k)
        mvals=[None]*256
        total_cond_variance=F(0)
        for key,indices in groups.items():
            s=spins[indices[0]]
            H={x:sum(s[j if i==x else i] for i,j in edges if x in (i,j)) for x in ev}
            B={x:sum(b*s[j if i==x else i] for b,(i,j) in zip(coeff,edges) if x in (i,j)) for x in ev}
            mx={x:tanh_field(z,H[x]) for x in ev}
            predictor=sum(mx[x]*B[x] for x in ev)
            pw=[weights[k] for k in indices]
            assert avg([fvals[k] for k in indices],pw)==predictor
            variance=avg([(fvals[k]-predictor)**2 for k in indices],pw)
            assert variance==sum((1-mx[x]**2)*B[x]**2 for x in ev)
            assert sum(B[x]**2 for x in ev)<=6*sum(b*b for b in coeff)
            total_cond_variance+=sum(pw)*variance/sum(weights)
            for k in indices:
                mvals[k]=predictor
            for m in [-2,-1,0,1,2]:
                # t = 2*m*log(2); each 2*m*F and 2*m*B is integer.
                direct=avg([z**int(2*m*fvals[k]) for k in indices],pw)
                explicit=F(1)
                for x in ev:
                    shift=int(2*m*B[x])
                    explicit*=z**(-shift)*(z**(H[x]+2*shift)+1)/(z**H[x]+1)
                assert direct==explicit
                t=2*m*math.log(2)
                gap=math.log(direct.numerator)-math.log(direct.denominator)-t*float(predictor)
                upper=3*t*t*float(sum(b*b for b in coeff))
                assert gap>=-1e-10 and gap<=upper+1e-10
                if m:
                    min_margin=min(min_margin,gap,upper-gap)
                trials+=1
        assert avg(mvals,weights)==0
        assert avg([f*f for f in fvals],weights)==avg([m*m for m in mvals],weights)+total_cond_variance
        towers+=1
    return dict(graph="Free 2x2x2 cube, 8 spins and 12 nearest-neighbor edges.",
                beta="log(2)/2, a finite-model calibration, not beta_c",
                source_patterns=len(patterns),spin_configurations=256,
                exact_conditional_mgf_checks=trials,exact_variance_towers=towers,
                pressure_inequality_check="Floating log evaluation of exact rational conditional mgfs, tolerance 1e-10; proof uses convexity.",
                minimum_nonzero_parameter_margin=min_margin)


if __name__=="__main__":
    result=dict(status="PASS",reviewer="/root/accepted_geometry",
                independent_of_author_script=True,
                four_cycle=four_cycle(),six_star=walsh(),cube=cube_decimation(),
                script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                not_claimed="No critical simulation, no estimate of kappa or q_infinity, no tilted critical pressure bound, no re-run of author code.")
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
