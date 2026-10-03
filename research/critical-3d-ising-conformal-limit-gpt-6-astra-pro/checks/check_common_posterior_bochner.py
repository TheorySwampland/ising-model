"""Exact common-posterior Bochner identities and finite covariance certificates.

Run with uv run --offline python checks/check_common_posterior_bochner.py.
Standard library only. No floating-point acceptance, Monte Carlo or CI compute.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path


def signs(n):
    return list(itertools.product((-1, 1), repeat=n))


def prod(values):
    out = 1
    for value in values:
        out *= value
    return out


def psd(matrix):
    """Exact symmetric Schur elimination, including zero pivots."""
    a = [list(row) for row in matrix]
    assert all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        if any(a[i][i] == 0 and any(a[i]) for i in range(len(a))):
            return False
        pivot = next((i for i in range(len(a)) if a[i][i]), None)
        if pivot is None:
            return True
        rest = [i for i in range(len(a)) if i != pivot]
        a = [[a[i][j]-a[i][pivot]*a[pivot][j]/a[pivot][pivot] for j in rest] for i in rest]
    return True


def spin_input(n, edges, observed=None):
    """Enumerate the original single replica, then independently pair replicas."""
    if observed is None:
        observed = list(range(n))
    raw = {x: prod(1+t*x[i]*x[j] for i, j, t in edges) for x in signs(n)}
    z = sum(raw.values())
    p = {x: w/z for x, w in raw.items()}
    overlap = {u: F(0) for u in signs(len(observed))}
    for x, px in p.items():
        for y, py in p.items():
            u = tuple(x[i]*y[i] for i in observed)
            overlap[u] += px*py
    return overlap


def posterior_tables(prior, theta):
    n = len(theta)
    p, means, covariance = {}, {}, {}
    for u in signs(n):
        weights = {x: px*prod((1+t*a*b)/2 for t, a, b in zip(theta, u, x))
                   for x, px in prior.items()}
        total = sum(weights.values())
        assert total > 0
        p[u] = total
        m = [sum(w*x[i] for x, w in weights.items())/total for i in range(n)]
        means[u] = m
        covariance[u] = [[sum(w*x[i]*x[j] for x, w in weights.items())/total-m[i]*m[j]
                          for j in range(n)] for i in range(n)]
    assert sum(p.values()) == 1
    return p, means, covariance


def flip(u, i):
    v = list(u)
    v[i] = -v[i]
    return tuple(v)


def char(u, mask):
    return prod(u[i] for i in range(len(u)) if mask >> i & 1)


def test_model(prior, theta, name):
    n = len(theta)
    q = [t*t for t in theta]
    p, mean, cov = posterior_tables(prior, theta)
    states = signs(n)
    family = list(range(1, 1 << n))
    features = {u: [F(char(u, s)) for s in family] for u in states}
    gradient = {u: [[F(char(u, s ^ (1 << i))) if s >> i & 1 else F(0)
                    for i in range(n)] for s in family] for u in states}
    af = {u: [sum((p[u]+p[flip(u, i)])/(4*p[u])
                   *(features[u][k]-features[flip(u, i)][k]) for i in range(n))
              for k in range(len(family))] for u in states}
    off_count = 0
    # Independent two-fiber reconstruction of the unpuncturing determinant.
    for i in range(n):
        for j in range(i+1, n):
            outside = [k for k in range(n) if k not in (i, j)]
            for z in signs(len(outside)):
                latent = {x: px*prod((1+theta[k]*a*x[k])/2 for k, a in zip(outside, z))
                          for x, px in prior.items()}
                total = sum(latent.values())
                mi = sum(w*x[i] for x, w in latent.items())/total
                mj = sum(w*x[j] for x, w in latent.items())/total
                cij = sum(w*x[i]*x[j] for x, w in latent.items())/total-mi*mj
                for ui, uj in signs(2):
                    u = [0]*n
                    for k, a in zip(outside, z):
                        u[k] = a
                    u[i], u[j] = ui, uj
                    u = tuple(u)
                    pi = p[u]/total
                    assert theta[i]*theta[j]*cij/(16*pi*pi) == (
                        theta[i]*theta[j]*cov[u][i][j]/((1-q[i])*(1-q[j])))
                    # This stronger identity includes zero channel reliability.
                    assert cov[u][i][j] == cij*(1-q[i])*(1-q[j])/(16*pi*pi)
                    off_count += 1
    # One common posterior matrix per output, without an entrywise field supremum.
    lam = max(sum(abs(theta[i]*theta[j]*cov[u][i][j]) for j in range(n))
              for u in states for i in range(n))
    rho = min((1-qi-lam)/(1-qi)**2 for qi in q)
    gram = [[F(0) for _ in family] for _ in family]
    energy = [[F(0) for _ in family] for _ in family]
    feature_mean = [sum(p[u]*features[u][k] for u in states) for k in range(len(family))]
    entries = 0
    # Verify the full bilinear identity, not merely a sample of test functions.
    for a, s in enumerate(family):
        for b in range(a, len(family)):
            t = family[b]
            lhs = sum(p[u]*af[u][a]*af[u][b] for u in states)
            noise = sum(p[u]*sum(gradient[u][a][i]*gradient[u][b][i]/(1-q[i])
                                for i in range(n)) for u in states)
            second = (s&t).bit_count()*((s&t).bit_count()-1)*sum(p[u]*char(u, s^t) for u in states)
            post = sum(p[u]*sum(theta[i]*theta[j]*cov[u][i][j]
                       *gradient[u][a][i]*gradient[u][b][j]/((1-q[i])*(1-q[j]))
                       for i in range(n) for j in range(n)) for u in states)
            assert lhs == noise + second - post
            gram[a][b] = gram[b][a] = sum(p[u]*features[u][a]*features[u][b] for u in states)-feature_mean[a]*feature_mean[b]
            energy[a][b] = energy[b][a] = sum(p[u]*sum(gradient[u][a][i]*gradient[u][b][i] for i in range(n)) for u in states)
            entries += 1
    assert rho > 0
    assert psd([[energy[i][j]-rho*gram[i][j] for j in range(len(family))] for i in range(len(family))])
    symmetric = all(prior.get(tuple(-a for a in u), F(0)) == mass for u, mass in prior.items())
    if symmetric:
        even = [k for k, s in enumerate(family) if s.bit_count() % 2 == 0]
        assert psd([[energy[i][j]-2*rho*gram[i][j] for j in even] for i in even])
    # Total covariance is checked, but is NOT used in place of a weighted bound.
    prior_mean = [sum(px*x[i] for x, px in prior.items()) for i in range(n)]
    prior_cov = [[sum(px*x[i]*x[j] for x, px in prior.items())-prior_mean[i]*prior_mean[j]
                  for j in range(n)] for i in range(n)]
    avg = [[sum(p[u]*cov[u][i][j] for u in states) for j in range(n)] for i in range(n)]
    assert psd([[prior_cov[i][j]-avg[i][j] for j in range(n)] for i in range(n)])
    return {'name': name, 'coordinates': n, 'bilinear_identity_entries': entries,
            'unpuncturing_atoms': off_count, 'weighted_posterior_norm_upper': str(lam),
            'full_gap_certificate': str(rho), 'even_gap_certificate': str(2*rho) if symmetric else None,
            'negative_posterior_entries': sum(cov[u][i][j] < 0 for u in states for i in range(n) for j in range(i))}


def fwht(values):
    out = list(values)
    step = 1
    while step < len(out):
        for start in range(0, len(out), 2*step):
            for j in range(start, start+step):
                a, b = out[j], out[j+step]
                out[j], out[j+step] = a+b, a-b
        step *= 2
    return out


def cube_certificate(t=F(1, 3), theta=F(1, 4)):
    """Integer Walsh implementation, separate from the direct small-model oracle."""
    n = 8
    edges = [(i, j) for i in range(n) for j in range(i+1, n) if (i^j).bit_count() == 1]
    raw = [prod(t.denominator+t.numerator*(1 if (((x >> i) ^ (x >> j)) & 1) == 0 else -1)
                for i, j in edges) for x in range(1 << n)]
    spin = fwht(raw)
    a, b = theta.numerator, theta.denominator
    factors = [a**s.bit_count()*b**(n-s.bit_count()) for s in range(1 << n)]
    needed = [0]+[1 << i for i in range(n)]+[(1 << i) | (1 << j) for i in range(n) for j in range(i+1, n)]
    raw_m = {m: fwht([spin[s^m]**2*factors[s] for s in range(1 << n)]) for m in needed}
    z2 = spin[0]**2
    pnum = raw_m[0]
    assert min(pnum) > 0 and sum(pnum) == (1 << n)*z2*b**n
    # Independently enumerate all 65,536 original replica pairs.
    overlap_mass = [sum(raw[x]*raw[x^z] for x in range(1 << n)) for z in range(1 << n)]
    assert fwht(overlap_mass) == [a*a for a in spin]
    direct_outputs = (0, 22, 85, 170, 255)
    for u in direct_outputs:
        weights = [overlap_mass[z]*prod(b+a*(1 if ((u^z) >> i) & 1 == 0 else -1)
                                      for i in range(n)) for z in range(1 << n)]
        for mask in needed:
            direct = sum(w*(-1 if (z&mask).bit_count()%2 else 1) for z,w in enumerate(weights))
            assert direct == raw_m[mask][u]
    q = theta**2
    max_row = F(0)
    best_u, best_i = None, None
    all_positive = True
    for u in range(1 << n):
        pn = pnum[u]
        for i in range(n):
            row = 0
            for j in range(n):
                second = pn if i == j else raw_m[(1 << i) | (1 << j)][u]
                cij_num = second*pn-raw_m[1 << i][u]*raw_m[1 << j][u]
                all_positive &= cij_num >= 0
                row += abs(cij_num)
            bound = F(row, pn*pn)
            if bound > max_row:
                max_row, best_u, best_i = bound, u, i
    assert all_positive
    lam = q*max_row
    rho = (1-q-lam)/(1-q)**2
    assert rho > F(1, 2)
    # Count even edge subgraphs directly, independently of posterior formulas.
    v = 2*t/(1+t*t)
    xi = F(0)
    for mask in range(1 << len(edges)):
        boundary = 0
        for k, (i, j) in enumerate(edges):
            if mask >> k & 1:
                boundary ^= (1 << i) | (1 << j)
        if not boundary:
            xi += v**mask.bit_count()
    assert xi > 2
    simple = F((2*rho*1000).numerator//(2*rho*1000).denominator, 1000)
    assert simple > 1 and 2*rho > simple
    return {'vertices': n, 'edges': len(edges), 'tanh_K': str(t), 'theta': str(theta), 'q': str(q),
            'posterior_outputs_checked': 1 << n, 'posterior_covariance_rows': n*(1 << n),
            'independent_replica_pairs': 1 << (2*n), 'direct_posterior_moment_checks': len(direct_outputs)*len(needed),
            'max_posterior_abs_row_sum': str(max_row), 'maximizing_output_bitmask': best_u,
            'maximizing_site': best_i, 'weighted_posterior_norm_upper': str(lam),
            'exact_even_gap_lower': str(2*rho), 'simple_even_gap_lower': str(simple),
            'global_loop_factor': str(xi), 'global_loop_bound_cannot_exceed_one': xi > 2}



def averaged_covariance_guard():
    """An exact even-function guard against using E[Cov] inside random gradients."""
    prior = spin_input(4, [(i, j, F(1, 2)) for i in range(4) for j in range(i+1, 4)])
    p, _, cov = posterior_tables(prior, [F(9, 10)]*4)
    states = signs(4)
    avg = [[sum(p[u]*cov[u][i][j] for u in states) for j in range(4)] for i in range(4)]
    # Permutation symmetry and nonnegative entries make the common row sum the norm.
    assert all(avg[i][j] >= 0 for i in range(4) for j in range(4))
    row = [sum(a) for a in avg]
    assert all(a == row[0] for a in row)
    mean_norm = row[0]
    energy = post_form = F(0)
    for u in states:
        g = [F(1, 3)*sum(u[j] for j in range(4) if j != i)-prod(u[j] for j in range(4) if j != i)
             for i in range(4)]
        energy += p[u]*sum(a*a for a in g)
        post_form += p[u]*sum(cov[u][i][j]*g[i]*g[j] for i in range(4) for j in range(4))
    excess = post_form-mean_norm*energy
    assert energy == F(7, 3) and excess > 0
    return {'graph': 'K4', 'tanh_K': '1/2', 'q': '81/100',
            'even_test': '(1/3) sum_(i<j) u_i u_j - u_0 u_1 u_2 u_3',
            'mean_posterior_covariance_norm': str(mean_norm), 'gradient_energy': str(energy),
            'gradient_weighted_posterior_form': str(post_form), 'strict_excess': str(excess),
            'scope': 'Rules out the unrestricted average-matrix substitution; not a small-noise or critical-cubic counterexample.'}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    examples = []
    for n in (1, 2, 3):
        independent = {x: prod((1+F(i+1, 2*n+3)*x[i])/2 for i in range(n)) for x in signs(n)}
        examples.append(test_model(independent, [F(1, 5)]*n, 'biased-independent-'+str(n)))
    parity = {x: F(1, 8) for x in signs(4) if prod(x) == 1}
    examples.append(test_model(parity, [F(1, 5), F(1, 4), F(1, 6), F(0)], 'non-FKG-parity'))
    frustrated = {x: F(1, 8)*(1-F(1, 3)*x[0]*x[1]+F(1, 5)*x[1]*x[2]) for x in signs(3)}
    examples.append(test_model(frustrated, [F(1, 5)]*3, 'signed-covariance-input'))
    deterministic = {(1, -1, 1): F(1)}
    examples.append(test_model(deterministic, [F(1, 3), F(2, 5), F(1, 4)], 'deterministic-input'))
    cases = [
        (2, [(0, 1, F(1, 2))], [0, 1], [F(1, 3), F(1, 4)], 'Ising-edge'),
        (4, [(0, j, F(1, 2)) for j in (1, 2, 3)], [1, 2, 3], [F(1, 3)]*3, 'hidden-star'),
        (4, [(0, 1, F(1, 3)), (1, 2, F(1, 3)), (2, 3, F(1, 3)), (3, 0, F(1, 3))], list(range(4)), [F(1, 4)]*4, 'Ising-square'),
        (6, [(i, j, F(1, 3)) for i, j in [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 5), (5, 3)]], [0, 2, 4, 5], [F(1, 5)]*4, 'shared-squares-marginal'),
    ]
    for n, edges, obs, theta, name in cases:
        examples.append(test_model(spin_input(n, edges, obs), theta, name))
    for a_num in range(1, 101):
        alpha = F(a_num, 300)
        for q_num in range(1, 21):
            q = alpha*F(q_num, 20)
            rho = (1-q-alpha)/(1-q)**2
            assert rho >= 1-alpha
    report = {
        'arithmetic': 'Exact Fraction full bilinear identities and PSD checks; integer Walsh posterior cube certificate.',
        'models': len(examples), 'bilinear_identity_entries': sum(e['bilinear_identity_entries'] for e in examples),
        'unpuncturing_atoms': sum(e['unpuncturing_atoms'] for e in examples),
        'full_gap_psd_certificates': len(examples),
        'even_gap_psd_certificates': sum(e['even_gap_certificate'] is not None for e in examples),
        'posterior_average_psd_checks': len(examples), 'forest_constant_checks': 2000,
        'examples': examples, 'cube_certificate': cube_certificate(),
        'averaged_covariance_guard': averaged_covariance_guard(),
        'all_checks_passed': True,
        'scope': 'The common-posterior identity and transfer are proved in the note. The cube check is finite and does not prove a critical-volume gap.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
