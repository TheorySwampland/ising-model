"""Batch 004: exact pulse/chord algebra and a certified two-time FKG failure.

Run using uv. The default never repeats the stopped exploratory scans. Their
scope and seed are retained in the output, separately from the certificates.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import json

from time_response import rational_model, generator, source_data


def average(mu, f):
    return sum(p*x for p, x in zip(mu, f))


def chord_mean(x, y, k):
    if x == y:
        return x**k
    return (x**(k+1)-y**(k+1))/((k+1)*(x-y))


def chord_certificate(n, edges, activities, weights):
    data = rational_model(n, edges, activities)
    states, mu, rates, flips = data
    s, variance = source_data(data, weights)
    f = s
    count = 0
    rows = []
    for order in range(4):
        minus_lf = [-x for x in generator(data, f)]
        for k in (0, 2, 4, 6):
            lhs = F(0)
            for point, sigma in enumerate(states):
                for i, weight in enumerate(weights):
                    flip = flips[point][i]
                    density = weight*rates[point][i]*sigma[i]*(f[point]-f[flip])
                    lhs += mu[point]*density*chord_mean(s[point], s[flip], k)
            rhs = average(mu, [x*y**(k+1)/(k+1) for x, y in zip(minus_lf, s)])
            assert lhs == rhs
            rows.append(dict(generator_order=order, chord_power=k, exact_raw_value=str(lhs)))
            count += 1
        f = generator(data, f)

    # The endpoint/chord square difference is 2 a_i^2/3 after averaging
    # the two reversible endpoints. This is pointwise, not a sampled mean.
    endpoint_checks = 0
    for point, sigma in enumerate(states):
        for i, weight in enumerate(weights):
            flip = flips[point][i]
            difference = (s[point]**2+s[flip]**2)/2-chord_mean(s[point], s[flip], 2)
            assert difference == 2*weight**2/3
            assert mu[point]*rates[point][i] == mu[flip]*rates[flip][i]
            endpoint_checks += 1
    return dict(vertices=n, edges=edges, activities=[str(x) for x in activities],
                raw_weights=[str(x) for x in weights], raw_variance=str(variance),
                exact_chord_checks=count, reversible_endpoint_checks=endpoint_checks,
                rows=rows)


def exponential_entry_polynomial(data, old, new, time, order):
    states, _, _, _ = data
    f = [F(s == new) for s in states]
    old_index = states.index(old)
    result = F(0)
    for k in range(order+1):
        result += time**k*f[old_index]/factorial(k)
        f = generator(data, f)
    return result


def fkg_certificate():
    edges = [(0, 1), (0, 2)]
    data = rational_model(3, edges, [F(3), F(3)])
    states, mu, rates, flips = data
    time, order = F(1, 100), 4
    # ||L||_{infinity -> infinity} <= 2 |V| = 6. Since exp(6/100)<2,
    # the exponential-series tail has the following rational upper bound.
    matrix_error = 2*(6*time)**(order+1)/factorial(order+1)
    rows = []
    interval = {}
    leading = {}
    for u, v in product((-1, 1), repeat=2):
        old, new = (1, u, v), (-1, u, v)
        old_index = states.index(old)
        leading[(u, v)] = mu[old_index]*rates[old_index][0]
        polynomial = mu[old_index]*exponential_entry_polynomial(data, old, new, time, order)
        error = mu[old_index]*matrix_error
        low, high = polynomial-error, polynomial+error
        assert low > 0
        interval[(u, v)] = (low, high)
        rows.append(dict(leaves=[u, v], leading_coefficient=str(leading[(u, v)]),
                         taylor_joint_probability=str(polynomial), error_bound=str(error),
                         lower_bound=str(low), upper_bound=str(high)))
    leading_determinant = leading[(1,1)]*leading[(-1,-1)]-leading[(1,-1)]*leading[(-1,1)]
    assert leading_determinant == F(-9, 6400)
    upper_determinant = interval[(1,1)][1]*interval[(-1,-1)][1]-interval[(1,-1)][0]*interval[(-1,1)][0]
    lower_determinant = interval[(1,1)][0]*interval[(-1,-1)][0]-interval[(1,-1)][1]*interval[(-1,1)][1]
    assert upper_determinant < 0
    return dict(graph='three-site induced cubic path with center 0', edges=edges,
                tanh_beta='1/2', critical_coupling_claim=False, time=str(time),
                taylor_order=order, generator_norm_bound=6,
                matrix_tail_bound=str(matrix_error), leading_determinant=str(leading_determinant),
                determinant_interval=[str(lower_determinant), str(upper_determinant)],
                determinant_interval_decimal=[float(lower_determinant),float(upper_determinant)],
                lattice_condition_fails=True, actual_C_positive_claim=False, rows=rows)


def stopped_exploration():
    return dict(
        proof_status='Exploratory floating point evidence only; no general sign theorem.',
        repeat_by_default=False, seed=337004,
        mixed_four_point=dict(
            object='cum(sigma_i(0), sigma_j(0), sigma_k(0), sigma_l(t))',
            graphs=['star3','star4','star5','double_star','cube'],
            graph_definition='Stars centered at 0; double_star edges 01,02,03,14,15; binary cube edges at Hamming distance one.',
            triples='all combinations with replacement, with every future vertex',
            couplings='five homogeneous samples .1,.3,.6,1.2,2.4; then exp(uniform(-4,1.5)) independently per edge, twenty samples per graph except five on cube',
            time='0 followed by geomspace(.001,100,80)',
            coupling_instances=110, tensor_time_values=2654775,
            no_positive_witness_above=1e-7,
            largest_float=3.259133938000753e-31),
        prescribed_update_word=dict(
            object='same mixed cumulant after a prescribed heat-bath update word',
            graphs='same as mixed_four_point',
            couplings='five same homogeneous samples, then thirty random samples per non-cube graph and five on cube; same per-edge distribution',
            word='ten independent words of fifty independent uniform vertex choices per coupling instance; test after every prefix',
            coupling_instances=150, tensor_prefix_values=21022500,
            no_positive_witness_above=1e-7,
            largest_float=-4.284975427126053e-18),
        conditional_variance=dict(
            object='Cov(1-m_i^2, sigma_j sigma_k), all i and j<k',
            graphs=['cube','complete5','complete6','octahedron','ladder_2_by_6'],
            couplings='200 instances per graph, exp(uniform(-5,2)) independently per edge',
            tested_values=249200, no_positive_witness_above=1e-8,
            largest_float=2.7755575615628914e-15),
        stopping_reason='No analytic closure obtained. Stop scans and retain only the finite-pulse theorem and the exact two-time lattice obstruction.'
    )


def main():
    certificate = [
        chord_certificate(3, [(0,1),(0,2)], [F(3),F(3)], [F(1),F(2),F(3)]),
        chord_certificate(5, [(0,i) for i in range(1,5)], [F(3)]*4,
                          [F(1),F(2),F(0),F(3),F(1)]),
    ]
    result = dict(unit='Ising 3.3.7', batch='004',
                  model_boundary='Finite exact checks support identities; no scaling or non-Gaussian lower bound is inferred.',
                  chord_certificate=certificate, fkg_certificate=fkg_certificate(),
                  stopped_exploration=stopped_exploration())
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(exact_chord_checks=sum(x['exact_chord_checks'] for x in certificate),
                          reversible_endpoint_checks=sum(x['reversible_endpoint_checks'] for x in certificate),
                          fkg_determinant_interval=result['fkg_certificate']['determinant_interval_decimal'],
                          old_search_repeated=False, output=str(output))))


if __name__ == '__main__':
    main()
