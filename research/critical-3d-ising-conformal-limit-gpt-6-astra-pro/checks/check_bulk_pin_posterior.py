"""Exact finite regressions for the all-degree bulk-pin posterior proof.

Run with uv run --offline python checks/check_bulk_pin_posterior.py.
These computations do not establish a Gaussian critical subsequence.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

import sympy as sp


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def rat(q):
    return sp.Rational(q.numerator, q.denominator) if isinstance(q, F) else sp.Rational(q)


def frac(q) -> F:
    q = sp.cancel(q)
    return F(int(q.p), int(q.q))


def spin_model(n: int, edges: list[tuple[int, int, F]], weights: list[int]):
    require(len(weights) == n and all(w >= 0 for w in weights), 'positive source required')
    data = []
    for bits in range(1 << n):
        spins = tuple(1 if bits >> i & 1 else -1 for i in range(n))
        mass = 1
        for i, j, t in edges:
            require(F(0) <= t < 1, 'invalid ferromagnetic tanh')
            mass *= t.denominator + t.numerator * spins[i] * spins[j]
        m = sum(w * s for w, s in zip(weights, spins))
        data.append((bits, spins, mass, m))
    return data, sum(row[2] for row in data)


def scalar_gaussian_moment(r: int, a: F, b: F) -> F:
    """Independent bivariate Wick recursion at counts (r,r)."""
    @lru_cache(None)
    def moment(i, j):
        if i + j == 0:
            return F(1)
        if (i + j) % 2:
            return F(0)
        if i:
            answer = (i-1)*a*moment(i-2, j) if i >= 2 else F(0)
            if j:
                answer += j*b*moment(i-1, j-1)
            return answer
        return (j-1)*a*moment(0, j-2)
    return moment(r, r)


def gaussian_pairing_list(r: int, a: F, b: F) -> F:
    labels = (0,)*r+(1,)*r
    def visit(xs):
        if not xs:
            return F(1)
        return sum(((a if xs[0] == xs[j] else b) * visit(xs[1:j]+xs[j+1:])
                    for j in range(1, len(xs))), F(0))
    return visit(labels)


def inspect_model(name, n, edges, weights, obs, p, counts):
    data, z = spin_model(n, edges, weights)
    d = len(obs)
    coeff = [[F(0) for _ in range(1 << d)] for _ in range(4)]
    for a in range(1 << d):
        numer = [0]*4
        for _, spins, mass, m in data:
            sign = 1
            for j, i in enumerate(obs):
                if a >> j & 1:
                    sign *= spins[i]
            for r in range(4):
                numer[r] += mass * m**r * sign
        for r in range(4):
            coeff[r][a] = F(numer[r], z)
    v = F(sum(mass*m*m for _,_,mass,m in data), z)
    g = sp.Matrix(d, d, lambda i,j: rat(F(sum(mass*s[obs[i]]*s[obs[j]] for _,s,mass,m in data), z)))
    c = sp.Matrix([rat(coeff[1][1 << j]) for j in range(d)])
    maxrow = max(sum(frac(g[i,j]) for j in range(d)) for i in range(d))
    theta = F(3,2)
    require(theta*p*maxrow < 1, f'unsafe determinant parameters {name}')
    reference_norm = [F(0)]*4
    physical_mass = F(0)
    reference_mass = F(0)
    prediction = F(0)
    wrong_prediction = F(0)
    var_mean = F(0)
    lin_residual = F(0)
    lin = ((1-rat(p))*sp.eye(d)+rat(p)*g).inv()*c
    plin = frac(rat(p)*(c.T*lin)[0])
    records = 0
    for mask in range(1 << d):
        chosen = [j for j in range(d) if mask >> j & 1]
        k = len(chosen)
        table = {}
        for _, spins, mass, m in data:
            pattern = tuple(spins[obs[j]] for j in chosen)
            cell = table.setdefault(pattern, [0]*4)
            for r in range(4):
                cell[r] += mass*m**r
        pref = p**k*(1-p)**(d-k)/2**k
        for pattern, mom in table.items():
            zobs = [0]*d
            for j,s in zip(chosen,pattern):
                zobs[j] = s
            arr = [F(2**k*num,z) for num in mom]
            for r in range(4):
                expansion = F(0)
                for a in range(1 << d):
                    product = 1
                    for j in range(d):
                        if a >> j & 1:
                            product *= zobs[j]
                    expansion += coeff[r][a]*product
                require(arr[r] == expansion, f'likelihood expansion {name}')
                reference_norm[r] += pref*arr[r]**2
                counts['direct_marked_likelihood_equalities'] += 1
            require(arr[0] > 0, 'zero likelihood')
            require(arr[1]**2 <= arr[0]*arr[2], 'quotient bound')
            counts['inverse_likelihood_guards'] += 1
            physical = pref*arr[0]
            post_mean = F(mom[1],mom[0])
            post_var = F(mom[2],mom[0])-post_mean**2
            require(post_var >= 0, 'negative posterior variance')
            estimator = sum((frac(lin[j])*zobs[j] for j in range(d)), F(0))
            prediction += physical*post_mean**2
            wrong_prediction += pref*post_mean**2
            var_mean += physical*post_var
            lin_residual += physical*(post_mean-estimator)**2
            physical_mass += physical
            reference_mass += pref
            records += 1
    require(reference_mass == physical_mass == 1, 'normalization')
    require(var_mean+prediction == v, 'tower variance')
    require(prediction >= plin >= 0, 'linear lower prediction')
    require(lin_residual == prediction-plin, 'orthogonal projection residual')
    counts['all_transcript_tables'] += records
    counts['projection_and_tower_identities'] += 4
    for r in range(4):
        snorm = sum((p**a.bit_count()*coeff[r][a]**2 for a in range(1 << d)), F(0))
        require(snorm == reference_norm[r], 'all-degree reference isometry')
        counts['full_degree_isometries'] += 1
        tilted_total = sum(((theta*p)**a.bit_count()*coeff[r][a]**2 for a in range(1 << d)), F(0))
        for m in range(d+1):
            tail = sum((p**a.bit_count()*coeff[r][a]**2 for a in range(1 << d) if a.bit_count()>m),F(0))
            require(tail <= theta**(-m)*tilted_total, 'geometric degree tail')
            counts['geometric_tail_bounds'] += 1
    for t in (p,theta*p):
        inv = (sp.eye(d)-rat(t*t)*g*g).inv()
        det = frac((sp.eye(d)-rat(t*t)*g*g).det())
        require(det > 0, 'nonpositive determinant')
        at = v+frac(rat(t*t)*(c.T*g*inv*c)[0])
        bt = frac(rat(t)*(c.T*inv*c)[0])
        require(at <= v/(1-(t*maxrow)**2), 'marked tilted variance')
        require(at >= bt >= 0, 'bad tilted Gaussian covariance')
        for r in range(4):
            majorant = scalar_gaussian_moment(r,at,bt)
            require(majorant == gaussian_pairing_list(r,at,bt), 'independent Gaussian Wick paths')
            s = sum((t**a.bit_count()*coeff[r][a]**2 for a in range(1 << d)), F(0))
            require(s*s*det <= majorant*majorant, 'Gaussian determinant majorant')
            counts['exact_marked_determinant_bounds'] += 1
            counts['independent_gaussian_pairing_comparisons'] += 1
        counts['marked_gaussian_variance_bounds'] += 1
    counts['models'] += 1
    return {'name':name,'observed_sites':d,'source_variance':str(v),'p':str(p),
            'full_explained_variance':str(prediction),'linear_explained_variance':str(plin),
            'nonlinear_excess':str(prediction-plin),'wrong_fair_sign_average':str(wrong_prediction)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'output/bulk-pin-posterior-checks.json')
    args=parser.parse_args()
    counts=Counter()
    models=[
        ('one-spin',1,[],[1],[0],F(1,3)),
        ('edge-half',2,[(0,1,F(1,2))],[1,1],[0,1],F(1,3)),
        ('edge-hidden-source',2,[(0,1,F(1,2))],[0,2],[0],F(1,3)),
        ('edge-strong',2,[(0,1,F(7,8))],[1,2],[0,1],F(1,8)),
        ('four-chain',4,[(i,i+1,F(1,3)) for i in range(3)],[1,2,1,1],list(range(4)),F(1,8)),
        ('square',4,[(i,(i+1)%4,F(1,2)) for i in range(4)],[1,1,1,1],list(range(4)),F(1,12)),
        ('zero-and-disconnected',5,[(0,1,F(1,3)),(1,2,F(0)),(3,4,F(2,3))],[1,1,2,1,1],[0,2,4],F(1,8)),
        ('six-grid',6,[(i,j,F(1,3)) for i in range(6) for j in range(i+1,6) if abs(i//3-j//3)+abs(i%3-j%3)==1],[1,1,2,2,1,1],list(range(6)),F(1,24)),
        ('cube-hidden-source',8,[(i,j,F(1,3)) for i in range(8) for j in range(i+1,8) if (i^j).bit_count()==1],[1,0,1,0,1,1,2,1],[0,3,5,6],F(1,16)),
    ]
    examples=[inspect_model(*model,counts) for model in models]
    edge=examples[1]
    require(edge['full_explained_variance'] != edge['wrong_fair_sign_average'], 'likelihood negative control did not fail')
    require(F(edge['nonlinear_excess'])>0, 'fixed-degree/linear equality negative control did not fail')
    shell_examples=[]
    for n in (2,4,8,16,32,64):
        harmonic=sum((F(1,j) for j in range(1,n+1)),F(0))
        plane=sum((F((2*j+1)**2-(2*j-1)**2,j*j) for j in range(1,n+1)),F(0))
        require(plane==8*harmonic,'plane inverse-square shell identity')
        hsdiag=sum((F(1,j*j) for j in range(1,n+1)),F(0))
        require(hsdiag < 2,'Hilbert-Schmidt non-trace-class sequence')
        # Each dyadic block of the harmonic trace stays uniformly positive.
        block = sum((F(1,j) for j in range(n//2+1,n+1)),F(0))
        require(block >= F(1,2), 'harmonic divergence witness')
        require(8*block >= 4, 'plane shell divergence witness')
        counts['uv_and_renormalization_guards']+=4
        shell_examples.append({'n':n,'plane_shell_sum':str(plane),'harmonic_trace':str(harmonic),'square_sum':str(hsdiag)})
    # A single Gaussian mode shows the exact strict threshold, without numerical integration.
    a=sp.symbols('a',positive=True)
    lam=a/(1+a)
    require(sp.simplify((1+a)**2*(1-2*lam)-(1-a*a))==0,'Gaussian L2 determinant threshold')
    counts['gaussian_likelihood_threshold_identity']+=1
    for q in (F(1),F(3,2),F(2)):
        require(1-2*q/(1+q) <= 0, 'invalid L2 threshold accepted')
        counts['invalid_gaussian_thresholds_rejected']+=1
    proof=Path(__file__).resolve().parents[1]/'work/bulk-pin-posterior-chaos.md'
    report={'all_exact_checks_passed':True,'arithmetic':'Integer spin weights, rational posterior tables, exact rational matrix inverses/determinants, and symbolic Gaussian identity; no numerical critical simulation.',
            'counts':dict(sorted(counts.items())),'examples':examples,
            'ultraviolet_examples':shell_examples,
            'negative_controls_rejected':['fair-sign reference average substituted for the physical likelihood-weighted prediction',
                'finite linear predictor asserted equal to the full posterior at finite graph size',
                'plane Coulomb restriction assumed square integrable',
                'trace-class determinant used without quadratic renormalization',
                'non-strict or absent Gaussian likelihood L2 threshold'],
            'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'sympy_version':sp.__version__,
            'scope':'Finite likelihood, all-degree, denominator, determinant, source, and scaling guards only. The asymptotic theorem rests on the written proof and its explicit Hilbert-Schmidt/small-defect hypotheses. No Gaussian critical branch, positive critical fourth defect, full-history audit, independent-agent or formal certification.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    args.output.write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
