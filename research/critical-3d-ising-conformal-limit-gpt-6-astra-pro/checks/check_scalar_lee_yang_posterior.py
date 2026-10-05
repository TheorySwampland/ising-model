"""Exact checks for the one-smear full-posterior calibration.

Run: uv run --offline python checks/check_scalar_lee_yang_posterior.py
The contour, inverse-density and tail arguments are written proofs, not finite tests.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod
from pathlib import Path
import hashlib
import json
import sympy as sp

UNIT = Path(__file__).resolve().parents[1]
COUNT: Counter[str] = Counter()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def gm(k: int) -> int:
    if k % 2:
        return 0
    return factorial(k) // (2**(k//2)*factorial(k//2))


def inverse(a: list[list[Q]]) -> list[list[Q]]:
    n = len(a)
    b = [[Q(x) for x in row] + [Q(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for i in range(n):
        # Symmetric positive definite moment matrices have positive pivots.
        pivot = b[i][i]
        require(pivot > 0, 'nonpositive exact Gram pivot')
        COUNT['positive_gram_pivots'] += 1
        b[i] = [x/pivot for x in b[i]]
        for j in range(n):
            if j != i:
                c = b[j][i]
                b[j] = [x-c*y for x,y in zip(b[j], b[i])]
    ans = [row[n:] for row in b]
    require(all(sum(a[i][k]*ans[k][j] for k in range(n)) == Q(i == j)
                for i in range(n) for j in range(n)), 'inverse identity')
    return ans


def source_moments(n: int, edges: list[tuple[int, int]], ts: list[Q],
                   source: list[int], order: int = 18) -> list[Q]:
    require(len(edges) == len(ts) and len(source) == n, 'model lengths')
    require(all(0 <= t < 1 for t in ts), 'finite nonnegative coupling')
    require(all(w >= 0 for w in source) and any(source), 'positive source domain')
    atoms: Counter[int] = Counter()
    for sigma in product((-1, 1), repeat=n):
        weight = prod(t.denominator + t.numerator*sigma[i]*sigma[j]
                      for (i,j),t in zip(edges,ts))
        atoms[sum(w*s for w,s in zip(source,sigma))] += weight
    z = sum(atoms.values())
    require(all(atoms[x] == atoms[-x] for x in atoms), 'spin flip')
    raw = [Q(sum(weight*x**k for x,weight in atoms.items()), z)
           for k in range(order+1)]
    v = raw[2]
    return [raw[k]/v**(k//2) if k%2 == 0 else Q(0) for k in range(order+1)]


def binomial_moments(n: int, order: int = 18) -> list[Q]:
    # Independent integer spin sum, normalized only in even moments.
    return [Q(sum(comb(n,j)*(2*j-n)**k for j in range(n+1)), 2**n*n**(k//2))
            if k%2 == 0 else Q(0) for k in range(order+1)]


def output_moments(m: list[Q], s: Q, order: int = 18) -> list[Q]:
    return [sum(Q(comb(k,j))*s**(j//2)*m[j]*gm(k-j)
                for j in range(0,k+1,2)) if k%2 == 0 else Q(0)
            for k in range(order+1)]


def projection(m: list[Q], s: Q, degree: int) -> Q:
    powers = list(range(1,degree+1,2))
    ym = output_moments(m,s)
    mat = [[ym[i+j] for j in powers] for i in powers]
    # Cov(X,Y^k)=sqrt(s)*b_k; no irrational arithmetic is needed.
    b = [sum(Q(comb(k,j))*s**((j-1)//2)*m[j+1]*gm(k-j)
             for j in range(1,k+1,2)) for k in powers]
    inv = inverse(mat)
    value = s*sum(b[i]*inv[i][j]*b[j] for i in range(len(b)) for j in range(len(b)))
    require(0 <= value <= 1, 'projection outside variance interval')
    COUNT['complete_scalar_polynomial_projections'] += 1
    return value - s/(1+s)


def check_moments(name: str, m: list[Q], examples: list[dict]) -> None:
    delta = (3-m[4])/2
    k6 = m[6]-15*m[4]+30
    require(0 < delta <= 1 and 0 <= k6, 'Lee-Yang cumulant signs')
    require(k6*k6 <= Q(800,3)*delta**3, 'zero-product sixth bound')
    require(all(m[k] <= gm(k) for k in range(0,19,2)), 'Wick envelope')
    COUNT['variance_normalized_positive_sources'] += 1
    for s in (Q(1,4),Q(1),Q(3,2),Q(3)):
        r=s/(1+s); nu=1-r
        den=6-18*delta*r*r+r**3*k6-4*delta**2*r**4
        exact=4*delta**2*nu**2*r**3/den
        gains=[projection(m,s,k) for k in (1,3,5,7,9)]
        require(gains[0] == 0 and gains[1] == exact, 'independent cubic formula')
        require(all(a <= b for a,b in zip(gains,gains[1:])), 'nested polynomial gains')
        require(exact >= Q(4,15)*delta**2*nu**2*r**3, 'global cubic lower coefficient')
        # Independent direct moments for the orthogonal cubic.
        ym=output_moments(m,s)
        require(ym[6]-ym[4]**2/ym[2] == (1+s)**3*den, 'cubic Schur denominator')
        COUNT['exact_cubic_formulas'] += 1
        COUNT['nested_degree_nine_comparisons'] += 1
        if len(examples) < 8 and s == Q(3,2):
            examples.append({'source':name,'delta':str(delta),'kappa6':str(k6),
                             'signal_s':str(s),'cubic_gain':str(gains[1]),
                             'quintic_minus_cubic':str(gains[2]-gains[1]),
                             'cubic_over_leading':str(gains[1]/(Q(2,3)*nu**2*r**3*delta**2))})


def symbolic_checks() -> dict:
    z=sp.symbols('z', real=True)
    r,e=sp.symbols('r e', real=True)
    H={j:sp.hermite_prob(j,z) for j in range(9)}
    def gauss(poly):
        return sum(coef*gm(power[0]) for power,coef in sp.Poly(sp.expand(poly),z).terms())
    require(gauss(H[3]*H[5]) == 0, 'critical Hermite cross cancellation')
    require(gauss(H[3]**2) == 6 and gauss(H[5]**2) == 120, 'Hermite norms')
    require(sp.diff(H[4],z) == 4*H[3] and sp.diff(H[6],z) == 6*H[5], 'score derivatives')
    COUNT['symbolic_hermite_identities'] += 5
    # X=sqrt(1-e)G+sqrt(e)sigma. Cumulants of standardized W.
    k={2:sp.Integer(1),4:-2*r**2*e**2,6:16*r**3*e**3,
       8:-272*r**4*e**4,10:7936*r**5*e**5}
    moments={0:sp.Integer(1)}
    for n in range(1,11):
        moments[n]=sp.expand(sum(comb(n-1,j-1)*k.get(j,0)*moments[n-j]
                                 for j in range(1,n+1)))
    def E(poly):
        return sp.expand(sum(coef*moments[p[0]] for p,coef in sp.Poly(sp.expand(poly),z).terms()))
    c3=E(z*H[3]); c5=E(z*H[5])
    g33=sp.expand(E(H[3]**2)-c3*c3)
    g35=sp.expand(E(H[3]*H[5])-c3*c5)
    g55=sp.expand(E(H[5]**2)-c5*c5)
    require(g33.subs(e,0)==6 and g35.subs(e,0)==0 and g55.subs(e,0)==120,'Gaussian Gram limit')
    require(sp.expand(g35).coeff(e,0)==0 and sp.expand(g35).coeff(e,1)==0,'cross starts at e^2')
    lead=sp.factor(r*(16*(1-r)*r**2)**2/sp.Integer(120))
    require(sp.simplify(lead-sp.Rational(32,15)*(1-r)**2*r**5)==0, 'sharp quintic coefficient')
    COUNT['symbolic_sharpness_gram_checks'] += 3
    s=sp.symbols('s', positive=True)
    c=sp.Rational(2,3)*s**3/(1+s)**5
    require(sp.factor(sp.diff(c,s)) == -sp.Rational(2,3)*s**2*(2*s-3)/(s+1)**6, 'strength derivative')
    require(c.subs(s,sp.Rational(3,2))==sp.Rational(72,3125),'strength maximum')
    COUNT['fixed_strength_optimizer_checks'] += 2
    # Finite positive zero arrays are used only for algebra, not asserted probability laws.
    for n in range(1,21):
        aa=[Q(j,n*(n+1)*4) for j in range(1,n+1)]
        d=6*sum(a*a for a in aa); k6=240*sum(a**3 for a in aa)
        require(k6*k6<=Q(800,3)*d**3,'finite zero-power inequality')
        require(sum(a**4 for a in aa) <= (d/6)**2,'logarithmic eighth remainder scale')
        COUNT['finite_zero_power_inequalities'] += 2
    return {'sharp_beyond_cubic_coefficient':'(32/15) r^5 (1-r)^2',
            'fixed_window_optimum_s':'3/2','fixed_window_leading_maximum':'72/3125'}


def guards() -> dict:
    m=[Q(1)]+[Q(0) if k%2 else Q(3**(k//2-1)) for k in range(1,19)]
    require(m[2]==1 and m[4]==3 and m[6]-15*m[4]+30==-6,'fourth matching guard')
    require(all(m[k] <= gm(k) for k in range(0,19,2)),'guard finite Wick moments')
    g3=projection(m,Q(1),3);g5=projection(m,Q(1),5)
    require(g3==0 and g5>0,'non-LY fifth signal')
    COUNT['non_lee_yang_countercontrols'] += 1
    for root in (1,2,3,4):
        n=root*root
        grid=[Q(2*j-n,root) for j in range(n+1)]
        for x in grid:
            for k in range(-40,41):
                shift=Q(k,8*root)
                out=min(grid,key=lambda y:(abs(y-x-shift),y))
                if abs(shift)<Q(1,root): require(out==x,'rounding exact window')
                else: require(abs(out-x)<=2*abs(shift),'rounding tail error')
                COUNT['exact_lattice_rounding_checks'] += 1
    return {'non_LY_fourth_matching':{'variance':'1','fourth_moment':'3','kappa6':'-6',
              's':'1','cubic_gain':str(g3),'quintic_gain':str(g5),
              'law':'P(0)=2/3, P(+sqrt(3))=P(-sqrt(3))=1/6'},
            'diverging_strength_guard':'For independent normalized sums, delta=1/n and s=n log(n): complete excess ~1/(n log(n)), not O(delta^2). This asymptotic rests on the written Gaussian-tail rounding argument.'}


def main() -> None:
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    examples=[]
    cube=list(product(range(2),repeat=3))
    cube_edges=[(i,j) for i,j in combinations(range(8),2)
                if sum(abs(a-b) for a,b in zip(cube[i],cube[j]))==1]
    models=[('single',1,[],[]),('independent-three',3,[],[]),
            ('edge',2,[(0,1)],[Q(1,2)]),
            ('path-three',3,[(0,1),(1,2)],[Q(1,2)]*2),
            ('star-four',4,[(0,j) for j in range(1,4)],[Q(1,3)]*3),
            ('square',4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,2)]*4),
            ('triangle',3,[(0,1),(1,2),(0,2)],[Q(1,4),Q(1,2),Q(3,4)]),
            ('cube',8,cube_edges,[Q(1,3)]*12),
            ('complete-five',5,list(combinations(range(5),2)),[Q(1,8)]*10)]
    for name,n,edges,ts in models:
        COUNT['finite_Ising_models'] += 1
        for tag,w in [('uniform',[1]*n),('inhomogeneous',[1+(i%3) for i in range(n)]),
                      ('hidden_vertices',[int(i%2==0) for i in range(n)])]:
            check_moments(name+'/'+tag,source_moments(n,edges,ts,w),examples)
    asymptotic_examples=[]
    for n in (4,16,64,256):
        m=binomial_moments(n)
        require((3-m[4])/2==Q(1,n),'independent delta normalization')
        g3=projection(m,Q(3,2),3);g5=projection(m,Q(3,2),5)
        lead=Q(72,3125*n*n)
        asymptotic_examples.append({'n':n,'delta':str(Q(1,n)),
                                   'cubic_over_leading':str(g3/lead),
                                   'quintic_minus_cubic':str(g5-g3)})
        COUNT['binomial_calibrations'] += 1
    sym=symbolic_checks();counter=guards()
    proof=UNIT/'work/scalar-lee-yang-posterior-calibration.md'
    report={'all_exact_checks_passed':True,
        'arithmetic':'Integer spin weights, exact rational Gaussian moments/Gram elimination, and symbolic Hermite and sharpness identities. No floating sign or quadrature in this report.',
        'counts':dict(sorted(COUNT.items())), 'examples':examples,
        'binomial_projection_calibration':asymptotic_examples, 'symbolic_results':sym,
        'negative_controls':counter,
        'scope':'Finite algebra, moment and polynomial-projection checks only. The all-measurable posterior asymptotic, uniform error constants and high-signal tail limit rest on the written analytic proof. No critical lower defect, full spatial posterior, independent-agent or formal certification.',
        'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    data=json.dumps(report,indent=2,ensure_ascii=False)+'\n'
    if args.output:args.output.write_text(data)
    else:print(data,end='')

if __name__=='__main__':main()
