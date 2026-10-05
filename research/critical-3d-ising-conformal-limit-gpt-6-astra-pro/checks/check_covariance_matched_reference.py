"""Exact finite checks for covariance-matched observation references.

Run: uv run --offline python checks/check_covariance_matched_reference.py
Finite series coefficients and rational matrices are tested independently.
No finite-volume Taylor remainder is declared uniform in lattice size.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations, combinations_with_replacement
from math import prod, factorial
from pathlib import Path
import hashlib
import json
import sympy as sp

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(ok: bool, why: str) -> None:
    if not ok:
        raise AssertionError(why)


def law(n, edges, ts, observed):
    """Exact spin enumeration; hidden vertices are summed, not deleted."""
    raw = {}
    for signs in product((-1, 1), repeat=n):
        weight = prod(t.denominator+t.numerator*signs[i]*signs[j]
                      for (i,j),t in zip(edges,ts))
        key = tuple(signs[i] for i in observed)
        raw[key] = raw.get(key, 0)+weight
        COUNTS['full_spin_configurations'] += 1
    normalizer = sum(raw.values())
    return [(sig,Q(weight,normalizer)) for sig,weight in sorted(raw.items())]


def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def quad(A,x):
    return sum(Q(x[i])*A[i][j]*x[j] for i in range(len(x)) for j in range(len(x)))


def powers(G,order):
    n=len(G);out=[[[Q(i==j) for j in range(n)] for i in range(n)],G]
    while len(out)<=order: out.append(mm(out[-1],G))
    return out


def exp_series(a,order):
    """Ordinary rational coefficients of exp(sum_{k>=1} a_k s^k)."""
    out=[Q(1)]+[Q(0)]*order
    for n in range(1,order+1):
        out[n]=sum(k*a[k]*out[n-k] for k in range(1,n+1))/n
    return out


def even_moment(k):
    return Q(0) if k%2 else Q(prod(range(1,k,2)))


def gaussian_mean(expr, variables):
    poly=sp.Poly(sp.expand(expr),*variables)
    total=Q(0)
    for exponents,coefficient in poly.terms():
        total+=Q(coefficient)*prod(even_moment(k) for k in exponents)
    return total


def rational_matrix(A):
    return sp.Matrix([[sp.Rational(x.numerator,x.denominator) for x in row] for row in A])


def inspect(name,n,edges,ts,observed,series=True):
    rows=law(n,edges,ts,observed);m=len(observed)
    moment={mask:sum(p*prod(sig[i] for i in range(m) if mask>>i&1) for sig,p in rows)
            for mask in range(1<<m)}
    G=[[moment[(1<<i)^(1<<j)] for j in range(m)] for i in range(m)]
    U={}
    for i,j,k,l in product(range(m),repeat=4):
        u=moment[(1<<i)^(1<<j)^(1<<k)^(1<<l)]-G[i][j]*G[k][l]-G[i][k]*G[j][l]-G[i][l]*G[j][k]
        U[i,j,k,l]=u
        require(0 <= -u <= 2*min(G[i][j]*G[k][l],G[i][k]*G[j][l],G[i][l]*G[j][k]),'all current pairings')
        require(u*u <= 4*G[i][j]*G[k][l]*G[i][k]*G[j][l],'cycle tensor bound')
        COUNTS['ordered_four_point_bounds']+=1
    norm=sum(x*x for x in U.values());gp=powers(G,5)
    trace4=sum(gp[4][i][i] for i in range(m))
    require(norm <= 4*trace4,'Schatten-four tensor norm')
    COUNTS['schatten_four_bounds']+=1
    for i,j in product(range(m),repeat=2):
        require(sum(U[i,j,k,k] for k in range(m))==-2*gp[2][i][j],'repeated-label contraction')
        COUNTS['repeated_label_contractions']+=1
    result={'model':name,'full_vertices':n,'observed_vertices':m,
            'fourth_tensor_norm_squared':str(norm),'trace_G_fourth':str(trace4),
            'matched_entropy_fourth_coefficient':str(norm/48)}
    if series:
        order=5
        pref=[Q(0)]+[Q((-1)**(k+1)*(1-2**(k-1)),k)*sum(gp[k][i][i] for i in range(m)) for k in range(1,order+1)]
        coefficients=[Q(0)]*(order+1);dropped=[Q(0)]*(order+1)
        for sig,p in rows:
            for tau,q in rows:
                z=[x+y for x,y in zip(sig,tau)]
                a=pref.copy();a[1]+=sum(x*y for x,y in zip(sig,tau))
                bad=a.copy()
                for k in range(2,order+1):a[k]-=Q((-2)**(k-2),2)*quad(gp[k-1],z)
                good_exp=exp_series(a,order);bad_exp=exp_series(bad,order)
                coefficients=[x+p*q*y for x,y in zip(coefficients,good_exp)]
                dropped=[x+p*q*y for x,y in zip(dropped,bad_exp)]
                COUNTS['independent_replica_series_pairs']+=1
        require(coefficients[:4]==[Q(1),Q(0),Q(0),Q(0)],'Gaussian covariance cancels first three coefficients')
        require(coefficients[4]==norm/24,'independent replica formula fourth coefficient')
        require(dropped[2]==sum(gp[2][i][i] for i in range(m)),'discarding quadratic counterterm restores HS cost')
        result['replica_series_through_fifth']=list(map(str,coefficients))
        COUNTS['replica_fourth_coefficient_checks']+=1
        variables=sp.symbols('z0:'+str(m));M=sp.Matrix(variables);GM=rational_matrix(G)
        polynomial=sum(sp.Rational(v.numerator,v.denominator)*prod(variables[i] for i in indices)
                       for indices,v in U.items())
        H=sp.expand((polynomial+12*(M.T*GM**2*M)[0]-6*sp.trace(GM**2))/24)
        require(gaussian_mean(H,variables)==0,'Hermite coefficient centered')
        require(gaussian_mean(H*H,variables)==norm/24,'exact Hermite squared norm')
        for i,j in product(range(m),repeat=2):
            require(gaussian_mean(H*variables[i]*variables[j],variables)==0,'Hermite quartic orthogonal to covariance changes')
            COUNTS['hermite_covariance_orthogonalities']+=1
        COUNTS['hermite_coefficient_norms']+=1
        for s in [sp.Rational(1,7),sp.Rational(1,4),sp.Rational(2,3)]:
            R=sp.eye(m)+s*GM;A=2*sp.eye(m)-R.inv();B=R*(2*R-sp.eye(m)).inv();Hmat=GM*(sp.eye(m)+2*s*GM).inv()
            require(A*B==sp.eye(m),'completed square inverse')
            require(B==sp.eye(m)-s*Hmat,'completed square counterterm')
            require(R.det()/A.det()==R.det()**2/(2*R-sp.eye(m)).det(),'determinant normalizer squared')
            COUNTS['rational_completion_checks']+=3
    COUNTS['models']+=1
    return result


def geometric_checks():
    points=[(0,0,0),(1,0,0),(0,2,0),(0,0,3),(1,1,1),(2,2,0)]
    matchings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
    for selected in combinations_with_replacement(points,4):
        dist={(i,j):max(abs(x-y) for x,y in zip(selected[i],selected[j])) for i,j in combinations(range(4),2)}
        parents=list(range(4));lengths=[]
        def root(i):
            while parents[i]!=i:i=parents[i]
            return i
        for (i,j),r in sorted(dist.items(),key=lambda x:(x[1],x[0])):
            a,b=root(i),root(j)
            if a!=b:parents[b]=a;lengths.append(r)
        require(len(lengths)==3,'spanning tree exists with repeated positions')
        require(max(dist[e]*dist[f] for e,f in matchings)>=lengths[1]*lengths[2],'four-point matching vs MST')
        COUNTS['exact_four_point_geometries']+=1
    for a in [Q(4,5),Q(1),Q(5,4),Q(7,5),Q(149,100)]:
        beta=3-a;theta=(4*a-3)/(2*a+3);cut=1/(2*a+3)
        require(8-4*beta+1==4*a-3>0,'near-diagonal exponent')
        require(cut*(4*a-3)==1+cut*(2*a-6)==theta,'balanced spatial powers')
        require(Q(4,3)*(3-a)<3,'Schatten-four Young integrability')
        COUNTS['spatial_exponent_checks']+=1
    require((4*Q(7,5)-3)/(2*Q(7,5)+3)==Q(13,29),'selected exponent')
    require(8-4*(3-Q(3,4))==-1,'endpoint logarithmic obstruction')


def scalar_checks():
    s,z=sp.symbols('s z',real=True)
    a=s*(1+s)/(1+2*s)
    logJ=sp.log(1+s)-sp.log(1+2*s)/2-s*s/(1+2*s)+sp.log(sp.cosh(a))
    jet=sp.series(logJ,s,0,7).removeO().expand()
    require(jet==s**4/6-2*s**5/3+sp.Rational(91,45)*s**6,'exact product second-moment jet')
    # Direct likelihood expansion with covariance-matched argument.
    cosh_series=sum((s*(1+s)*z*z)**k/sp.factorial(2*k) for k in range(5))
    L=sp.series(sp.sqrt(1+s)*sp.exp(-s*(z*z+1)/2)*cosh_series,s,0,5).removeO().expand()
    require(sp.expand(L.coeff(s,1))==0,'no variance mismatch coefficient')
    require(sp.expand(L.coeff(s,2))==-(z**4-6*z*z+3)/12,'independent one-spin quartic score')
    l=L-1;aff=sp.series(1+l/2-l*l/8,s,0,5).removeO().expand()
    ent=sp.series(l+l*l/2,s,0,5).removeO().expand()
    for k in range(5):
        require(gaussian_mean(aff.coeff(s,k),(z,))==({0:Q(1),4:-Q(1,48)}.get(k,Q(0))),'affinity expansion')
        require(gaussian_mean(ent.coeff(s,k),(z,))==({4:Q(1,12)}.get(k,Q(0))),'entropy expansion')
        COUNTS['scalar_gaussian_integral_coefficients']+=2
    for amplitude in [Q(1,16),Q(1,8),Q(1,4),Q(1,2),Q(3,4),Q(1)]:
        S=amplitude**2;poly=sum((z+sp.Rational(amplitude.numerator,amplitude.denominator)*sign)**4 for sign in [-1,1])/2
        fourth=gaussian_mean(poly,(z,))
        require(fourth-(1+S)**2==2+4*S,'empirical variance distinguishing white noise')
        COUNTS['white_noise_test_moment_checks']+=1
    return {'log_second_moment_jet':str(jet),'affinity_fourth_coefficient':'-1/48','entropy_fourth_coefficient':'1/12',
            'sharp_full_record_scale':'m*s_m^4','separation_example':'s_m=m^(-1/3): TV to matched Gaussian -> 0, TV to white noise -> 1'}


def guard():
    G=sp.Matrix([[1,sp.Rational(1,2),sp.Rational(1,4)],[sp.Rational(1,2),1,sp.Rational(1,2)],[sp.Rational(1,4),sp.Rational(1,2),1]])
    s=sp.Rational(1,4);H=G*(sp.eye(3)+2*s*G).inv()
    require(-s*s*H[0,2]==-sp.Rational(2,407),'negative new same-replica bond')
    require(s*s*H[0,1]==sp.Rational(1,74),'original positive edges stay positive')
    return {'base_graph':'three-spin path, tanh K=1/2','s':'1/4',
            'H':[[str(x) for x in row] for row in H.tolist()],
            'new_endpoint_bond':'-2/407','positive_path_bond_shift':'-1/74',
            'consequence':'The auxiliary replica weight is frustrated. DSS signed-field theorems do not apply to its signed bonds.'}


def main():
    graphs=[('single',1,[],[0]),('independent-four',4,[],list(range(4))),
            ('edge',2,[(0,1)],[0,1]),('path-three',3,[(0,1),(1,2)],[0,1,2]),
            ('triangle',3,[(0,1),(1,2),(0,2)],list(range(3))),
            ('square',4,[(0,1),(1,2),(2,3),(3,0)],list(range(4))),
            ('diamond',4,[(0,1),(0,2),(1,2),(1,3),(2,3)],list(range(4))),
            ('hidden-star',5,[(0,i) for i in range(1,5)],[1,2,3]),
            ('hidden-path',5,[(i,i+1) for i in range(4)],[0,2,4])]
    examples=[]
    for j,(name,n,edges,obs) in enumerate(graphs):
        ts=[Q(1,2) if j%2==0 else Q(1+(i%3),5) for i in range(len(edges))]
        examples.append(inspect(name,n,edges,ts,obs))
    edges=[(i,j) for i,j in combinations(range(8),2) if (i^j).bit_count()==1]
    examples.append(inspect('cube-full-fourth-tensor-only',8,edges,[Q(1,4)]*len(edges),list(range(8)),False))
    geometric_checks();scalar=scalar_checks();negative=guard()
    proof=UNIT/'work/covariance-matched-observation-reference.md'
    report={'all_exact_checks_passed':True,
            'arithmetic':'Integer Gibbs sums, exact rational replica-series coefficients, Hermite moments, matrices and MST geometry. No floating sign or quadrature.',
            'counts':dict(sorted(COUNTS.items())),'examples':examples,'scalar_product_calibration':scalar,'signed_replica_guard':negative,
            'scope':'Finite coefficient and algebra checks. Fixed-volume Taylor expansion is not a uniform critical remainder. Product-family total-variation thresholds and selected-lattice estimates rest on the written proofs. No positive critical defect, full posterior theorem, independent-agent or formal certification.',
            'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args()
    text=json.dumps(report,indent=2)+'\n'
    if args.output:args.output.write_text(text)
    else:print(text,end='')
if __name__=='__main__':main()
