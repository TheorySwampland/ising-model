"""Finite Ising exploration of time-resolved response covariance.

Run with uv. The eventual certificates use rational arithmetic; exploratory
spectral searches are explicitly distinguished from proofs.
"""
from itertools import product, combinations
from fractions import Fraction
from pathlib import Path
import json
import argparse
from math import comb
import numpy as np


def model(n, edges, couplings):
    states = np.array(list(product((-1, 1), repeat=n)), dtype=float)
    size = len(states)
    flips = np.array([[k ^ (1 << (n-1-i)) for i in range(n)] for k in range(size)])
    logw = np.zeros(size)
    for (i, j), coupling in zip(edges, couplings):
        logw += coupling*states[:, i]*states[:, j]
    raw = np.exp(logw-logw.max())
    mu = raw/raw.sum()
    rates = raw[flips]/(raw[:, None]+raw[flips])
    neg_l = np.zeros((size, size))
    for k in range(size):
        neg_l[k, k] = rates[k].sum()
        neg_l[k, flips[k]] = -rates[k]
    sqrt_mu = np.sqrt(mu)
    symmetric = sqrt_mu[:, None]*neg_l/sqrt_mu[None, :]
    eigenvalues, vectors = np.linalg.eigh(symmetric)
    return states, mu, rates, flips, eigenvalues, vectors, sqrt_mu


def source_covariances(data, source, times):
    states, mu, rates, flips, lam, vectors, sqrt_mu = data
    a = np.asarray(source, dtype=float)
    spin_sum = states@a
    variance = mu@(spin_sum**2)
    cubic = (spin_sum**3-3*variance*spin_sum+2*(states@(a**3)))/3
    coefficients = (vectors.T@(sqrt_mu*cubic))*(vectors.T@(sqrt_mu*spin_sum))*lam/variance**2
    covariance = coefficients@np.exp(-lam[:, None]*times[None, :])
    # An independent t=0 formula fixes the convention and normalization.
    r0 = (2*rates)@(a*a)
    direct0 = mu@(r0*spin_sum**2)/variance**2-(mu@r0)/variance
    assert abs(covariance[0]-direct0) < 2e-10
    return covariance, coefficients


def search():
    rng = np.random.default_rng(337003)
    graphs = {
        "three_leaf_star": (4, [(0,1),(0,2),(0,3)]),
        "square_with_leaf": (5, [(0,1),(1,2),(2,3),(3,0),(0,4)]),
        "ladder_2_by_3": (6, [(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]),
        "four_leaf_star": (5, [(0,1),(0,2),(0,3),(0,4)]),
        "complete_four": (4, list(combinations(range(4),2))),
    }
    times = np.r_[0., np.geomspace(1e-4, 100, 100)]
    maximum = (-float('inf'), None)
    checked = 0
    for name, (n, edges) in graphs.items():
        samples = [np.full(len(edges), b) for b in (.05,.15,.3,.6,1.,2.)]
        samples += [np.exp(rng.uniform(-3,1.2,len(edges))) for _ in range(60)]
        for couplings in samples:
            data = model(n, edges, couplings)
            sources = [np.ones(n)]
            sources += [np.array([float(i in subset) for i in range(n)])
                        for k in range(2,n+1) for subset in combinations(range(n),k)]
            sources += [np.exp(rng.uniform(-5,3,n)) for _ in range(80)]
            for a in sources:
                covariance, coefficients = source_covariances(data, a, times)
                checked += 1
                where = int(np.argmax(covariance))
                value = float(covariance[where])
                if value > maximum[0]:
                    record = dict(graph=name,n=n,edges=edges,couplings=couplings.tolist(),
                                  source=a.tolist(),time=float(times[where]),covariance=value)
                    maximum = (value, record)
                if value > 1e-8:
                    return dict(checked_sources=checked,witness=maximum[1])
    return dict(checked_sources=checked,no_witness_above=1e-8,largest=maximum[1])


def rational_model(n, edges, activities):
    """Activities are exp(2 J_e), all at least one."""
    F = Fraction
    states = list(product((-1, 1), repeat=n))
    size = len(states)
    flips = [[k ^ (1 << (n-1-i)) for i in range(n)] for k in range(size)]
    raw = []
    for s in states:
        weight = F(1)
        for (i, j), activity in zip(edges, activities):
            if s[i] == s[j]:
                weight *= activity
        raw.append(weight)
    z = sum(raw)
    mu = [weight/z for weight in raw]
    rates = [[raw[flips[k][i]]/(raw[k]+raw[flips[k][i]])
              for i in range(n)] for k in range(size)]
    return states, mu, rates, flips


def generator(data, f):
    states, mu, rates, flips = data
    return [sum(rates[k][i]*(f[flips[k][i]]-f[k]) for i in range(len(states[0])))
            for k in range(len(states))]


def response(data, weights, f):
    states, mu, rates, flips = data
    return [sum(weights[i]*rates[k][i]*states[k][i]*(f[k]-f[flips[k][i]])
                for i in range(len(weights))) for k in range(len(states))]


def source_data(data, weights):
    states, mu, rates, flips = data
    spin_sum = [sum(w*s for w, s in zip(weights, sigma)) for sigma in states]
    variance = sum(p*s*s for p, s in zip(mu, spin_sum))
    return spin_sum, variance


def raw_functional(data, weights, f):
    _, mu, _, _ = data
    spin_sum, variance = source_data(data, weights)
    r = response(data, weights, f)
    return sum(p*x*(s*s-variance) for p, x, s in zip(mu, r, spin_sum))


def verify_functional_on_all_observables(data, weights):
    states, mu, _, _ = data
    s, v = source_data(data, weights)
    h = [Fraction(x**3, 3)-v*x+Fraction(2, 3)*sum(w**3*y for w, y in zip(weights, sigma))
         for x, sigma in zip(s, states)]
    for point in range(len(states)):
        f = [Fraction(k == point) for k in range(len(states))]
        minus_lf = [-x for x in generator(data, f)]
        assert raw_functional(data, weights, f) == sum(p*x*y for p, x, y in zip(mu, h, minus_lf))
    return len(states)


def exact_taylor(name, n, edges, order):
    data = rational_model(n, edges, [Fraction(3)]*len(edges))
    weights = [Fraction(1)]*n
    s, variance = source_data(data, weights)
    f = s
    values = []
    for k in range(order+1):
        values.append(raw_functional(data, weights, f)/variance**2)
        f = generator(data, f)
    verified = verify_functional_on_all_observables(data, weights)
    return data, dict(name=name, vertices=n, edges=edges, tanh_beta="1/2",
                     critical_coupling_claim=False, raw_source_weights=[1]*n,
                     raw_variance=str(variance), normalized_covariance_derivatives=[str(x) for x in values],
                     all_observable_functional_checks=verified)


def star_binomial_certificate():
    theta = Fraction(1, 2)
    tanh_multiple = lambda k: (Fraction(3)**k-1)/(Fraction(3)**k+1)
    influence = lambda k: (tanh_multiple(k+1)-tanh_multiple(k-1))/2
    rows = []
    covariance0 = covariance1 = Fraction(0)
    for plus in range(5):
        k = 2*plus-4
        probability = Fraction(comb(4, plus)*3**plus, 4**4)
        r0 = 5-theta*k-tanh_multiple(k)
        r1 = ((4*theta-1)*(1-tanh_multiple(k))-4+theta*k
              +plus*(1-theta)*influence(k-1)
              +(4-plus)*(1+theta)*influence(k+1))
        covariance0 += probability*r0*((1+k)**2-12)/144
        covariance1 += probability*r1*((1+k)**2-12)/144
        rows.append(dict(K=k, probability=str(probability), raw_R0=str(r0),
                         raw_Rprime0=str(r1), raw_source_square=(1+k)**2))
    assert covariance0 == Fraction(-1493, 19680)
    assert covariance1 == Fraction(-109, 19680)
    return dict(independent_binomial_rows=rows, C0=str(covariance0), Cprime0=str(covariance1))


def cone_certificates():
    out = []
    for n in (3, 4):
        edges = [(i, i+1) for i in range(n-1)]
        data = rational_model(n, edges, [Fraction(11, 9)]*len(edges))
        states, mu, rates, flips = data
        weights = [Fraction(1)]*n
        spin_sum, variance = source_data(data, weights)
        if n == 3:
            f = [Fraction(sum(s)+s[0]*s[1]*s[2], 4) for s in states]
        else:
            f = [Fraction(4*sum(s)+s[0]*s[1]*s[2]-2*s[0]*s[1]*s[3]) for s in states]
        assert all(f[len(states)-1-k] == -f[k] for k in range(len(states)))
        min_gradient = min(Fraction(states[k][i], 2)*(f[k]-f[flips[k][i]])
                           for k in range(len(states)) for i in range(n))
        assert min_gradient >= 0
        value = raw_functional(data, weights, f)
        record = dict(vertices=n, edges=edges, tanh_beta="1/10", raw_variance=str(variance),
                      minimum_half_gradient=str(min_gradient), raw_Lambda_F=str(value),
                      actual_semigroup_orbit_counterexample=False)
        if n == 3:
            assert value == Fraction(6280263, 5050000) > 0
            record['F'] = '(sigma0+sigma1+sigma2+sigma0*sigma1*sigma2)/4'
        else:
            updated = [f[k]+rates[k][3]*(f[flips[k][3]]-f[k]) for k in range(len(states))]
            updated_value = raw_functional(data, weights, updated)
            assert value == Fraction(-1579200183, 126250000) < 0
            assert updated_value == Fraction(14972661, 63125000) > 0
            record.update(F='4*sum(sigma)+sigma0*sigma1*sigma2-2*sigma0*sigma1*sigma3',
                          updated_site=3, raw_Lambda_E3_F=str(updated_value))
        out.append(record)
    return out


def two_source_certificate(data):
    _, mu, _, _ = data
    weights = [Fraction(1), Fraction(2), Fraction(0), Fraction(0), Fraction(0)]
    f, variance = source_data(data, weights)
    coefficient = sum(w*w for w in weights)-variance
    rows = []
    for order in range(4):
        mean_response = sum(p*r for p, r in zip(mu, response(data, weights, f)))
        actual = raw_functional(data, weights, f)
        assert actual == coefficient*mean_response
        rows.append(dict(order=order, raw_covariance_derivative=str(actual),
                         raw_mean_response_derivative=str(mean_response)))
        f = generator(data, f)
    return dict(graph='four-leaf star', raw_source_weights=[1,2,0,0,0],
                raw_variance=str(variance), raw_proportionality_coefficient=str(coefficient), checks=rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--search', action='store_true', help='Repeat the explicitly non-proof exploratory sample.')
    args = parser.parse_args()
    target = Path(__file__).with_suffix('.json')
    old = json.loads(target.read_text()) if target.exists() else {}
    exploration = search() if args.search else old.get('exploration', old if 'checked_sources' in old else None)
    _, path = exact_taylor('three-site induced cubic path', 3, [(0,1),(1,2)], 3)
    star_data, star = exact_taylor('four-leaf induced cubic star', 5, [(0,1),(0,2),(0,3),(0,4)], 1)
    assert path['normalized_covariance_derivatives'][3] == '-27/3025'
    assert star['normalized_covariance_derivatives'][1] == '-109/19680'
    out = dict(scope='Exact finite Ising identities and scoped cone/Taylor counterexamples; no counterexample to the actual all-time sign conjecture.',
               exact_taylor=[path, star], star_independent_binomial=star_binomial_certificate(),
               two_source=two_source_certificate(star_data), cone_obstructions=cone_certificates())
    if exploration is not None:
        out['exploration'] = exploration
        out['exploration_repetition'] = 'Run with --search to reproduce; default preserves the completed search instead of repeating it.'
    target.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(dict(output=str(target), exact_status='passed',
                          path_Cthird=path['normalized_covariance_derivatives'][3],
                          star_Cprime=star['normalized_covariance_derivatives'][1],
                          actual_all_time_sign='unresolved')))


if __name__ == '__main__':
    main()
