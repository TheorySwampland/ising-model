"""Finite checks for spectral-cutoff-rotation.md, not an infinite-dimensional proof.

Run: uv run --offline python checks/check_spectral_cutoff_rotation.py
Optional: --write-results output/spectral-cutoff-rotation-checks.json
SymPy is used only for independently differentiated symbolic identities. Every
numeric diagnostic is labelled separately from exact rational/symbolic checks.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path

import sympy as sp
import mpmath as mp


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def hafnian(a: list[list[F]]) -> F:
    """Subset recursion; independent of the row-bound estimate being tested."""
    @lru_cache(None)
    def rec(mask: int) -> F:
        if mask == 0:
            return F(1)
        first = mask & -mask
        i = first.bit_length() - 1
        rest = mask ^ first
        ans = F(0)
        choices = rest
        while choices:
            bit = choices & -choices
            j = bit.bit_length() - 1
            ans += a[i][j] * rec(rest ^ bit)
            choices ^= bit
        return ans
    require(len(a) % 2 == 0, 'hafnian needs even dimension')
    return rec((1 << len(a)) - 1)


def matchings(indices: tuple[int, ...]):
    if not indices:
        yield ()
        return
    i = indices[0]
    for p in range(1, len(indices)):
        j = indices[p]
        remaining = indices[1:p] + indices[p + 1:]
        for rest in matchings(remaining):
            yield ((i, j),) + rest


def chain_checks() -> dict:
    counts = {'endpoint_chain_hafnians': 0, 'independent_matching_sums': 0,
              'row_majorants': 0}
    largest = F(0)
    for kernel_name in ('coulomb', 'faster'):
        def kernel(r: F) -> F:
            return 1 / r if kernel_name == 'coulomb' else 1 / (r * (1 + r))
        for t in (F(1), F(1, 2), F(1, 4), F(1, 8)):
            for n in range(1, 6):
                special = [(F(j) + F(1, 2)) * t for j in range(-n, n)]
                row = 2 * sum((kernel(F(j) * t / 2) for j in range(1, 2*n+1)), F(0))
                # Both kernels have A0 <= 1/2 and A_infty <= 1.
                harmonic = sum((F(1, j) for j in range(1, 2*n+1)), F(0))
                coarse = 48 / t**3 + 4 * harmonic / t
                require(row <= coarse, 'rational version of (4) failed')
                counts['row_majorants'] += 1
                for k in range(3):
                    end = [n*t+F(j+1) for j in range(k)]
                    points = [-p for p in reversed(end)] + special + end
                    a = [[F(0) if i == j else kernel(abs(x-y))
                          for j, y in enumerate(points)] for i, x in enumerate(points)]
                    actual = hafnian(a)
                    choices = F((2*n+2*k)**(2*k))
                    bound = choices * (1+row)**n  # U_rho=1, rho=1.
                    require(actual <= bound, 'endpoint-decorated chain bound failed')
                    largest = max(largest, actual / bound)
                    counts['endpoint_chain_hafnians'] += 1
                    if len(points) <= 8 and t == 1:
                        direct = sum((math.prod(a[i][j] for i,j in pairing)
                                      for pairing in matchings(tuple(range(len(points))))), F(0))
                        require(direct == actual, 'independent matching enumeration disagrees')
                        counts['independent_matching_sums'] += 1
    return {**counts, 'largest_exact_ratio': str(largest)}


def matvec(a, v):
    return [sum((x*y for x, y in zip(row, v)), F(0)) for row in a]


def dot(v, w):
    return sum((x*y for x,y in zip(v,w)), F(0))


def subtract(v, w):
    return [x-y for x,y in zip(v,w)]


def diag(values):
    return [[x if i == j else F(0) for j in range(len(values))]
            for i,x in enumerate(values)]


def apply_product(a, qs, v):
    w = matvec(a, v)
    for q in reversed(qs):
        w = matvec(a, matvec(q, w))
    return w


def cutoff_checks() -> dict:
    values = [F(-5), F(-1, 2), F(2), F(7)]
    a = diag(values)
    q1 = [[F(3,4),F(1,4),F(0),F(0)], [F(1,4),F(3,4),F(0),F(0)],
          [F(0),F(0),F(2,3),F(1,3)], [F(0),F(0),F(1,3),F(2,3)]]
    q2 = [[F(3,4) if i==j else F(1,8) if (i-j)%4 in (1,3) else F(0)
           for j in range(4)] for i in range(4)]
    q3 = diag([F(1),F(1,2),F(1,3),F(1,4)])
    for q in (q1,q2,q3):
        # Symmetric, nonnegative and row sums <=1 imply ||q||_2<=1.
        require(all(q[i][j] == q[j][i] for i in range(4) for j in range(4)), 'Q not symmetric')
        require(all(x >= 0 for row in q for x in row), 'Q has negative entry')
        require(all(sum(row) <= 1 for row in q), 'Q row not contractive')
    v = [F(1,2), F(-2,3), F(1,5), F(3,7)]
    count = 0
    noncommuting = False
    for number in range(1, 6):
        qs = [ (q1,q2,q3)[j%3] for j in range(number-1)]
        true = apply_product(a, qs, v)
        for radius in (F(1),F(2),F(3),F(5),F(8)):
            cut = diag([x if abs(x)<=radius else F(0) for x in values])
            delta = [[cut[i][j]-a[i][j] for j in range(4)] for i in range(4)]
            expected = subtract(apply_product(cut, qs, v), true)
            total = [F(0)]*4
            squares = F(0)
            for i in range(number):
                # Inputs to the error have ONLY actual, untruncated factors.
                right = v[:]
                for j in range(number-2, i-1, -1):
                    right = matvec(qs[j], matvec(a, right))
                error = matvec(delta, right)
                squares += radius**(2*i) * dot(error,error)
                term = error
                for j in range(i-1,-1,-1):
                    term = matvec(cut, matvec(qs[j], term))
                total = [x+y for x,y in zip(total,term)]
            require(total == expected, 'right-to-left telescope identity failed')
            require(dot(expected,expected) <= number*squares, 'telescope norm-square bound failed')
            count += 1
    noncommuting = matvec(a,matvec(q1,v)) != matvec(q1,matvec(a,v))
    require(noncommuting, 'test accidentally used only commuting A,Q')
    return {'rational_products': count, 'noncommuting_A_Q': noncommuting}


def symbolic_checks() -> dict:
    x,y,lam,T,b = sp.symbols('x y lam T b', real=True)
    h=sp.cos(lam*x)*sp.sinh(lam*(T-y))/sp.sinh(lam*T)
    require(sp.simplify(sp.diff(h,x,2)+sp.diff(h,y,2)) == 0, 'rectangle minorant not harmonic')
    require(sp.simplify(h.subs(y,T)) == 0, 'top value not zero')
    require(sp.simplify(h.subs(x,sp.pi/(2*lam))) == 0, 'side value not zero')
    require(sp.simplify(h.subs(y,0)-sp.cos(lam*x)) == 0, 'bottom value wrong')
    # Independent rotation/reflection algebra with a nonzero real angle.
    alpha, beta = sp.symbols('alpha beta', real=True)
    u = alpha+sp.I*beta
    def rot(z):
        return sp.Matrix([[sp.cos(z),-sp.sin(z)],[sp.sin(z),sp.cos(z)]])
    reflection=sp.diag(-1,1)
    gram=reflection*sp.conjugate(rot(-sp.conjugate(u)))-rot(u)*reflection
    require(all(sp.simplify(z.expand(complex=True)) == 0 for z in gram), 'polarized reflection identity failed')
    r=rot(sp.I*beta)
    require(all(sp.simplify(z) == 0 for z in r.T*r-sp.eye(2)), 'complex rotation not orthogonal')
    require(sp.simplify(sp.cosh(b)-sp.sinh(b)-sp.exp(-b)) == 0, 'round margin formula failed for b>=0')
    wrong=reflection*sp.conjugate(rot(sp.conjugate(u)))-rot(u)*reflection
    require(any(sp.simplify(z.subs({alpha:sp.pi/6,beta:0})) != 0 for z in wrong), 'wrong left-angle control not detected')
    # Exact factorization of the harmonic lower-bound ratio, before rounding.
    L,T0 = sp.symbols('L T0', positive=True)
    identity = sp.sinh(L)/sp.sinh(L*T0) - (1-sp.exp(-2*L))*sp.exp(-L*(T0-1))/(1-sp.exp(-2*L*T0))
    require(sp.simplify(identity.rewrite(sp.exp)) == 0, 'harmonic ratio factorization failed')
    return {'symbolic_identities': 8, 'sympy_version': sp.__version__}


def exact_rotation_cases() -> int:
    # Rational cos/sin(alpha), rational exp(beta), hence exact complex rotations.
    count=0
    I=sp.I
    for c,s in ((F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(1),F(0))):
        for eb in (F(1),F(2),F(5),F(1,3)):
            ch=(eb+1/eb)/2; sh=(eb-1/eb)/2
            co=sp.Rational(c.numerator,c.denominator)*sp.Rational(ch.numerator,ch.denominator)-I*sp.Rational(s.numerator,s.denominator)*sp.Rational(sh.numerator,sh.denominator)
            si=sp.Rational(s.numerator,s.denominator)*sp.Rational(ch.numerator,ch.denominator)+I*sp.Rational(c.numerator,c.denominator)*sp.Rational(sh.numerator,sh.denominator)
            r=sp.Matrix([[co,-si],[si,co]])
            for p in (sp.Matrix([2,1]),sp.Matrix([3,-2]),sp.Matrix([1,4])):
                z=r*p
                require(sp.expand((z.T*z)[0]-(p.T*p)[0]) == 0, 'squared length changed')
                real_time=sp.Rational(c.numerator,c.denominator)*p[0]-sp.Rational(s.numerator,s.denominator)*p[1]
                if real_time>0:
                    margin=sp.re(z[0])-sp.Abs(sp.im(z[1]))
                    expected=real_time*sp.Rational(min(eb,1/eb).numerator,min(eb,1/eb).denominator)
                    require(sp.simplify(margin-expected) == 0, 'round-tube margin wrong')
                count+=1
    return count


def numerical_estimates() -> dict:
    mp.mp.dps=80
    log_thetas=[mp.mpf(x) for x in (0,1,2,5,10,20,100,1000,10000)]
    ratios=[]
    for L in log_thetas:
        total=mp.mpf(1)
        j=0
        while True:
            v=mp.mpf(4)**j
            # For v-L>200, the remaining terms are bounded analytically by
            # sum_{m>=v} m exp(-m), far below working precision.
            if v-L>200 and v-L>=mp.log(v):
                q=mp.exp(-1)
                total += mp.exp(-v)*(v/(1-q)+q/(1-q)**2)
                break
            total += v*mp.exp(-mp.exp(v-L))
            j+=1
        bound=5*(1+L)
        require(total <= bound, 'dyadic upper estimate failed')
        ratios.append(total/bound)
    min_ratio=mp.inf
    harmonic_cases=0
    relative_tolerance=mp.mpf('1e-70')
    maximum_relative_residual=mp.mpf(0)
    for a in (mp.mpf('0.1'),mp.mpf('0.3'),mp.mpf('1.0')):
        lam=mp.pi/(2*a)
        for B in (mp.mpf(0),mp.mpf(1),mp.mpf(5),mp.mpf(20),mp.mpf(100)):
            theta=mp.sinh(lam)/mp.sinh(lam*(B+1))
            lower=(1-mp.exp(-2*lam))*mp.exp(-lam*B)
            exact_ratio=1/(1-mp.exp(-2*lam*(B+1)))
            residual=abs(theta/lower-exact_ratio)
            maximum_relative_residual=max(maximum_relative_residual,residual)
            require(residual<=relative_tolerance, 'harmonic ratio numerical residual too large')
            require(theta/lower>=1-relative_tolerance, 'harmonic-measure lower bound failed beyond declared roundoff')
            min_ratio=min(min_ratio,theta/lower)
            harmonic_cases+=1
    markov_cases=0
    for k in (0,1,2,4):
        for D in (mp.mpf(1),mp.mpf('1e6')):
            for q in (256,512,1024):
                N=int(mp.floor(mp.exp(mp.mpf(q)/16)))
                require(mp.log(mp.e+N+1)<=mp.mpf(q)/8, 'Markov log bound failed')
                log_prefactor=mp.log(D)+2*k*mp.log(N+2)+mp.log(mp.mpf(q)/8)
                require(log_prefactor<=N*mp.log(2), 'fixed polynomial not absorbed at diagnostic threshold')
                require(N>=mp.exp(mp.mpf(q)/16)/2, 'Markov floor lower bound failed')
                markov_cases+=1
    return {'precision_decimal_digits':80,'dyadic_cases':len(log_thetas),
            'weighted_markov_optimizer_cases':markov_cases,
            'harmonic_relative_tolerance':str(relative_tolerance),
            'maximum_harmonic_relative_residual':str(maximum_relative_residual),
            'maximum_dyadic_to_bound_ratio':str(max(ratios)),
            'harmonic_cases':harmonic_cases,
            'minimum_theta_to_lower_ratio':str(min_ratio),
            'tail_handling':'Remaining dyadic terms upper-bounded by the integer exponential tail, not dropped.'}


def negative_controls() -> list[str]:
    # This control is intentionally scalar: heat damping alone already breaks
    # a fixed spectral cutoff, independently of noncommutation complications.
    a=F(2); q=F(1,2); radius=F(1)
    cut=lambda value: value if abs(value)<=radius else F(0)
    require(q*cut(a)*q != cut(q*a*q), 'false cutoff heat identity not rejected')
    z=sp.symbols('z')
    mode=sp.exp(4*sp.I*z)
    require(sp.simplify(mode.subs(z,z+sp.pi/2)-mode)==0 and sp.diff(mode,z)!=0,
            'nonconstant threshold-four angular mode was not preserved')
    return ['finite cutoff falsely commuted with a heat sandwich',
            'wrong plus-conjugated left endpoint (checked symbolically)',
            'nonconstant exp(4 i z) survives at the excluded exponent-four threshold']


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    require(__debug__,'do not disable debug/assertion checks')
    report={'all_listed_checks_passed':True,
            'exact_rational_chain_checks':chain_checks(),
            'exact_rational_cutoff_checks':cutoff_checks(),
            'symbolic_checks':symbolic_checks(),
            'exact_complex_rotation_cases':exact_rotation_cases(),
            'labelled_high_precision_diagnostics':numerical_estimates(),
            'negative_controls_rejected':negative_controls(),
            'scope':'Finite algebra and labelled numerical estimates only. No infinite-dimensional, lattice-limit, independent-agent or proof-assistant certification.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'proof_sha256':hashlib.sha256((Path(__file__).resolve().parents[1]/'work/spectral-cutoff-rotation.md').read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
