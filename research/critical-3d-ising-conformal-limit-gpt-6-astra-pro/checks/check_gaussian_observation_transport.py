"""Exact finite checks for Gaussian observation transport and posterior covariance.

Run with uv run --offline python checks/check_gaussian_observation_transport.py.
Finite rational identities are checked; no finite test certifies a universal LSI.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import hashlib
import json
from math import gcd, lcm, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTS: Counter = Counter()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def eye(n: int):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def add(a, b):
    return [[x+y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def sub(a, b):
    return [[x-y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(a, t):
    return [[t*x for x in row] for row in a]


def mat(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def diag(a):
    return [[Q(x) if i == j else Q(0) for j in range(len(a))] for i, x in enumerate(a)]


def quad(a, v):
    return sum(v[i]*a[i][j]*v[j] for i in range(len(v)) for j in range(len(v)))


def inverse(a):
    n = len(a)
    aug = [[Q(x) for x in row]+e for row, e in zip(a, eye(n))]
    for i in range(n):
        j = next((j for j in range(i, n) if aug[j][i]), None)
        require(j is not None, 'singular matrix')
        aug[i], aug[j] = aug[j], aug[i]
        p = aug[i][i]
        aug[i] = [x/p for x in aug[i]]
        for j in range(n):
            if j != i:
                p = aug[j][i]
                aug[j] = [x-p*y for x, y in zip(aug[j], aug[i])]
    ans = [row[n:] for row in aug]
    require(mat(a, ans) == eye(n), 'inverse multiplication')
    COUNTS['verified_rational_inverses'] += 1
    return ans


def psd(a, label):
    n = len(a)
    require(all(len(row) == n for row in a), 'matrix shape')
    require(all(a[i][j] == a[j][i] for i in range(n) for j in range(n)), 'symmetry')
    den = lcm(*(Q(x).denominator for row in a for x in row)) if n else 1
    m = [[int(Q(x)*den) for x in row] for row in a]
    while m:
        p = m[0][0]
        require(p >= 0, label+': negative pivot')
        if not p:
            require(all(x == 0 for x in m[0]), label+': nonzero zero-pivot row')
            m = [row[1:] for row in m[1:]]
            COUNTS['zero_schur_rows'] += 1
        else:
            m = [[p*m[i][j]-m[i][0]*m[0][j] for j in range(1, len(m))]
                 for i in range(1, len(m))]
            d = 0
            for row in m:
                for x in row:
                    d = gcd(d, abs(x))
            if d > 1:
                m = [[x//d for x in row] for row in m]
            COUNTS['positive_schur_pivots'] += 1
    COUNTS[label] += 1


class Ising:
    def __init__(self, n, edges, couplings, fields=None):
        fields = [Q(0)]*n if fields is None else fields
        require(len(edges) == len(couplings) and len(fields) == n, 'input lengths')
        require(all(0 <= t < 1 for t in couplings), 'finite ferromagnetic couplings')
        require(all(-1 < h < 1 for h in fields), 'finite real fields')
        self.n = n
        self.spins = list(product((-1, 1), repeat=n))
        self.weights = [prod(t.denominator+t.numerator*s[i]*s[j]
                             for (i, j), t in zip(edges, couplings))
                        *prod(h.denominator+h.numerator*s[i] for i, h in enumerate(fields))
                        for s in self.spins]
        self.z = sum(self.weights)
        require(self.z > 0 and all(w > 0 for w in self.weights), 'positive Gibbs atoms')
        self.cache = {0: Q(1)}
        self.mean = [self.mom(i) for i in range(n)]
        self.C = [[self.mom(i, j)-self.mean[i]*self.mean[j] for j in range(n)] for i in range(n)]

    def mom(self, *indices):
        mask = 0
        for i in indices:
            mask ^= 1 << i
        if mask not in self.cache:
            self.cache[mask] = Q(sum(w*prod(s[i] for i in range(self.n) if mask >> i & 1)
                                      for s, w in zip(self.spins, self.weights)), self.z)
        return self.cache[mask]

    def expectation(self, values):
        return Q(sum(w*v for w, v in zip(self.weights, values)), self.z)


def restrict(a, I):
    return [[a[i][j] for j in I] for i in I]


def generator_mean(law, labels, I):
    """Generator with observation dZ=m dt+dI applied to a posterior mean."""
    ea = law.mom(*labels)
    total = Q(0)
    for j in I:
        cov = law.mom(*labels, j)-ea*law.mean[j]
        # Differentiating the normalized exponential quotient twice, before
        # using sigma_j^2=1, makes repeated-label constants testable.
        third = (law.mom(*labels, j, j)-ea*law.mom(j, j)
                 -2*law.mom(*labels, j)*law.mean[j]+2*ea*law.mean[j]**2)
        require(third == -2*law.mean[j]*cov, 'binary quotient second derivative')
        total += law.mean[j]*cov+third/2
        COUNTS['quotient_second_derivatives'] += 1
    require(total == 0, 'innovation generator of conditional expectation')
    return total


def model_check(name, n, edges, ts):
    base = Ising(n, edges, ts)
    sets = [list(range(n))]
    if n > 2:
        sets.append(list(range(0, n, 2)))
    fields_list = [[Q(0)]*n,
                   [Q(1, 3)]*n,
                   [Q(1, 2) if i % 2 else Q(-1, 3) for i in range(n)],
                   [Q(-2, 3) if i == 0 else Q(1, 4) if i == n-1 else Q(0) for i in range(n)]]
    noncommuting = 0
    for fields in fields_list:
        law = Ising(n, edges, ts, fields)
        require(all(0 <= law.C[i][j] <= base.C[i][j] for i in range(n) for j in range(n)),
                'DSS entrywise and FKG envelope')
        COUNTS['signed_field_envelopes'] += 1
        for I in sets:
            d = len(I)
            G, C = restrict(base.C, I), restrict(law.C, I)
            psd(C, 'posterior_covariance_psd')
            amplitudes = [[Q(1)]*d, [Q(0) if i % 3 == 0 else Q(i+1, 2) for i in range(d)]]
            for aa in amplitudes:
                A = diag(aa)
                M, K = mat(mat(A, G), A), mat(mat(A, C), A)
                row_bound = max(sum(row) for row in M)
                psd(K, 'posterior_log_hessian_psd')
                psd(sub(scale(eye(d), row_bound), K), 'row_bound_hessian_majorant')
                for rho in (Q(1), Q(1, 2), Q(0)):
                    psd(sub(scale(eye(d), row_bound*rho*rho), scale(K, rho*rho)),
                        'mehler_time_hessian_envelope')
                v = [Q((-1)**i*(i+1), 3) for i in range(d)]
                vals = [sum(aa[k]*v[k]*s[i] for k, i in enumerate(I)) for s in law.spins]
                mean = law.expectation(vals)
                variance = law.expectation([x*x for x in vals])-mean*mean
                require(variance == quad(K, v), 'direct log-likelihood directional Hessian')
                R = add(eye(d), M)
                Ri = inverse(R)
                B = sub(G, mat(mat(mat(mat(G, A), Ri), A), G))
                require(mat(mat(Ri, A), G) == mat(A, B), 'original-source predictor Woodbury identity')
                psd(B, 'schur_comparator_psd')
                COUNTS['likelihood_hessian_and_predictor_checks'] += 1
            generators = {i: generator_mean(law, (i,), I) for i in I}
            for a, i in enumerate(I):
                for b, k in enumerate(I):
                    drift = generator_mean(law, (i, k), I)-generators[i]*law.mean[k]-generators[k]*law.mean[i]
                    drift -= sum(law.C[i][j]*law.C[k][j] for j in I)
                    require(drift == -mat(C, C)[a][b], 'posterior covariance Ito drift')
                    COUNTS['posterior_covariance_drift_entries'] += 1
            for t in (Q(0), Q(1, 4), Q(2)):
                R = add(eye(d), scale(G, t))
                B = mat(G, inverse(R))
                N = sub(B, C)
                Nprime = sub(mat(C, C), mat(B, B))
                err = sub(C, B)
                lhs = add(add(mat(mat(R, Nprime), R), mat(mat(G, N), R)), mat(mat(R, N), G))
                rhs = mat(mat(R, mat(err, err)), R)
                require(lhs == rhs, 'noncommutative positive-integral derivative')
                psd(rhs, 'positive_integral_integrand')
                if mat(C, G) != mat(G, C):
                    noncommuting += 1
                COUNTS['riccati_derivative_identities'] += 1
        COUNTS['finite_field_models'] += 1
    COUNTS['noncommuting_covariance_cases'] += noncommuting
    COUNTS['models'] += 1
    return {'model': name, 'vertices': n, 'enumerated_atoms_per_field': 1 << n,
            'observed_subsets': len(sets), 'noncommuting_cases': noncommuting}


def formal_checks():
    import sympy as sp
    rho, Qs = sp.symbols('rho Q', real=True)
    require(sp.expand(-Qs/2+(1-rho*rho)*Qs/2+rho*rho*Qs/2) == 0,
            'Mehler normalization exponent')
    t, sv = sp.symbols('t sv', positive=True)
    contraction = sp.log((1+sv)/(1+sv*sp.exp(-2*t)))/2
    require(sp.simplify(sp.diff(contraction, t)-sv*sp.exp(-2*t)/(1+sv*sp.exp(-2*t))) == 0,
            'Gaussian flow factor two and direction')
    require(sp.simplify(contraction.subs(t, 0)) == 0, 'initial Gaussian flow')
    require(sp.limit(contraction, t, sp.oo) == sp.log(sv+1)/2, 'terminal Gaussian flow')
    # The pure-spin Hessian bound integrates to kappa/2, not kappa.
    kap = sp.symbols('kap', positive=True)
    require(sp.integrate(kap*sp.exp(-2*t), (t, 0, sp.oo)) == kap/2, 'integrated norm bound')
    COUNTS['formal_mehler_and_flow_identities'] += 5
    for s in (Q(1, 4), Q(1), Q(2), Q(4)):
        var = 1+s
        fourth = 3+6*s+s*s
        require(fourth-3*var*var == -2*s*s, 'non-Gaussian one-spin Gaussian output')
        require(Q(1) > 1/(1+s), 'posterior covariance need not be below comparator')
        COUNTS['exact_single_spin_gaussian_guards'] += 1
    edge = Ising(2, [(0, 1)], [Q(1, 2)], [Q(1, 2), Q(-1, 2)])
    require(edge.C == [[Q(45, 49), Q(18, 49)], [Q(18, 49), Q(45, 49)]], 'mixed field guard matrix')
    require(quad(edge.C, [Q(1), Q(-1)]) == Q(54, 49) > 1, 'false signed-field Loewner domination')
    # exp[-a^2 sigma1 sigma2] has tanh(-a^2)=-1/2 for a^2=atanh(1/2).
    weights = {(i, j): Q(1)-Q(1, 2)*i*j for i, j in product((-1, 1), repeat=2)}
    corr = sum(i*j*w for (i, j), w in weights.items())/sum(weights.values())
    require(corr == Q(-1, 2), 'dense readout has an interaction, not a pure field')
    # Gaussian Hermite energy is k times the degree-k norm. Independent input
    # coordinates do not turn a degree cutoff into a finite spatial-mode one.
    for k in range(1, 25):
        for m in range(0, k):
            require(Q(1) <= Q(k, m+1), 'Hermite degree tail constant')
            COUNTS['hermite_degree_tail_constants'] += 1
    return {'mixed_sign_covariance': [['45/49', '18/49'], ['18/49', '45/49']],
            'signed_contrast_variance': '54/49', 'zero_field_contrast_variance': '1',
            'dense_readout_zero_output_correlation': '-1/2',
            'single_spin_output_fourth_cumulant': '-2*s^2',
            'gaussian_inverse_flow_factor': 'sqrt(1+s*v)'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path)
    args = p.parse_args()
    models = []
    specifications = [('singleton', 1, []), ('independent-three', 3, []),
                      ('edge', 2, [(0, 1)]), ('path-three', 3, [(0, 1), (1, 2)]),
                      ('triangle', 3, [(0, 1), (1, 2), (0, 2)]),
                      ('star-four', 4, [(0, 1), (0, 2), (0, 3)]),
                      ('square', 4, [(0, 1), (1, 2), (2, 3), (0, 3)]),
                      ('complete-four', 4, list(combinations(range(4), 2)))]
    for name, n, edges in specifications:
        ts = [Q(1, 3) if k % 2 == 0 else Q(1, 2) for k in range(len(edges))]
        models.append(model_check(name, n, edges, ts))
    for shape in ((3, 2), (2, 2, 2)):
        pts = list(product(*(range(k) for k in shape)))
        edges = [(i, j) for i, j in combinations(range(len(pts)), 2)
                 if sum(abs(x-y) for x, y in zip(pts[i], pts[j])) == 1]
        for t in (Q(1, 4), Q(1, 2)):
            models.append(model_check(f'grid-{shape}-t-{t}', len(pts), edges, [t]*len(edges)))
    guards = formal_checks()
    require(COUNTS['noncommuting_covariance_cases'] > 0, 'must exercise noncommuting matrices')
    proof = ROOT/'work/gaussian-observation-transport.md'
    report = {
        'all_listed_checks_passed': True,
        'arithmetic': 'Integer Gibbs weights, exact rational matrices, fraction-free Schur pivots, and symbolic Gaussian calibration identities; no eigenvalue tolerances or numerical ODE proof.',
        'counts': dict(sorted(COUNTS.items())),
        'models': models,
        'negative_controls': guards,
        'rejected_inferences': [
            'Entrywise DSS replaced by C_h <= G in Loewner order at mixed-sign fields.',
            'The Gaussian-readout likelihood for a dense matrix treated as only an external field.',
            'Posterior covariance everywhere below its Gaussian Schur comparator.',
            'All-strength functional inequalities implying a Gaussian output law.',
            'The heat-flow map used in the opposite direction or without the factor one-half.'
        ],
        'proof_sha256': hashlib.sha256(proof.read_bytes()).hexdigest(),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Finite Gibbs and Gaussian-channel algebra, Hessian norm majorants, innovation covariance drift, and the noncommutative Riccati identity. Global flow, functional inequalities and critical-scale consequences rely on the written proof and declared primary inputs. No critical simulation, independent-agent review, full-history or formal certification.'
    }
    text = json.dumps(report, indent=2, ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
    else:
        print(text, end='')


if __name__ == '__main__':
    main()
