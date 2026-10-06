"""Exact finite and algebraic regressions for the endpoint Gaussian alternative.

Run: uv run --offline python checks/check_endpoint_tightness_gaussian.py --output <path>
No critical simulation, floating sign, numerical Gamma evaluation or current cutoff.
The all-scale critical and distribution-space conclusions require the written proof.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
from itertools import combinations, combinations_with_replacement, product
import json
from math import comb, factorial
from pathlib import Path
from typing import Sequence


def need(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def double_factorial(n: int) -> int:
    out = 1
    while n > 0:
        out *= n
        n -= 2
    return out


def spin_law(n: int, edges: Sequence[tuple[int, int, Q]]) -> list[tuple[tuple[int, ...], Q]]:
    """Independent direct spin oracle, using exact high-temperature Gibbs factors."""
    rows = []
    partition = Q(0)
    for sigma in product((-1, 1), repeat=n):
        mass = Q(1)
        for a, b, t in edges:
            need(0 <= a < n and 0 <= b < n and a != b, 'invalid graph edge')
            need(0 <= t < 1, 'finite nonnegative Ising coupling required')
            mass *= 1 + t * sigma[a] * sigma[b]
        rows.append((sigma, mass))
        partition += mass
    need(partition > 0, 'positive partition')
    return [(sigma, mass / partition) for sigma, mass in rows]


def mean(rows, function) -> Q:
    return sum((mass * function(sigma) for sigma, mass in rows), Q(0))


def source(sigma, weights) -> Q:
    return sum((a * s for a, s in zip(weights, sigma)), Q(0))


def product_values(values) -> Q:
    value = Q(1)
    for term in values:
        value *= term
    return value


def check_model(name: str, n: int, edges, weights) -> dict:
    rows = spin_law(n, edges)
    weights = tuple(map(Q, weights))
    need(len(weights) == n and min(weights) >= 0 and max(weights) > 0, 'positive envelope')
    h = lambda s: source(s, weights)
    moments = {j: mean(rows, lambda s, j=j: h(s)**j) for j in range(13)}
    v = moments[2]
    defect = 3 * v**2 - moments[4]
    need(v > 0 and defect >= 0, name + ': variance/defect')
    pz = mean(rows, lambda s: Q(2*h(s)**2 >= v))
    need(pz >= Q(1, 12), name + ': Paley--Zygmund')
    for k in range(1, 7):
        need(moments[2*k] <= double_factorial(2*k-1)*v**k, name + ': positive Wick')
        need(moments[2*k-1] == 0, name + ': spin flip')

    @lru_cache(None)
    def coordinate_moment(labels: tuple[int, ...]) -> Q:
        odd = tuple(i for i, number in Counter(labels).items() if number % 2)
        return mean(rows, lambda s: Q(product_values(s[i] for i in odd)))

    @lru_cache(None)
    def coordinate_wick(labels: tuple[int, ...]) -> Q:
        if not labels:
            return Q(1)
        if len(labels) % 2:
            return Q(0)
        a = labels[0]
        return sum((coordinate_moment(tuple(sorted((a, labels[j])))) *
                    coordinate_wick(labels[1:j] + labels[j+1:])
                    for j in range(1, len(labels))), Q(0))

    # Check the labelled form, not only its same-source contraction.
    labelled_checks = 0
    for degree in (4, 6):
        for labels in combinations_with_replacement(range(n), degree):
            delta = coordinate_wick(labels) - coordinate_moment(labels)
            need(delta >= 0, name + ': ordinary labelled Wick domination')
            labelled_checks += 1

    # Signed probes with a common actual positive envelope, including zero coordinates.
    patterns = [(1,)*n, tuple((-1)**i for i in range(n)),
                tuple(1 if i % 3 else -1 for i in range(n)),
                tuple(0 if i % 2 else 1 for i in range(n))]
    probes = [tuple(w*s for w, s in zip(weights, signs)) for signs in patterns]
    values = [tuple(source(sigma, probe) for probe in probes) for sigma, _ in rows]
    probabilities = [probability for _, probability in rows]
    covariance = [[sum((p*row[i]*row[j] for p, row in zip(probabilities, values)), Q(0))
                   for j in range(len(probes))] for i in range(len(probes))]

    @lru_cache(None)
    def probe_wick(labels: tuple[int, ...]) -> Q:
        if not labels:
            return Q(1)
        if len(labels) % 2:
            return Q(0)
        return sum((covariance[labels[0]][labels[j]] *
                    probe_wick(labels[1:j] + labels[j+1:])
                    for j in range(1, len(labels))), Q(0))

    mixed_checks = 0
    for k in range(2, 6):
        rhs = comb(2*k, 4)*double_factorial(2*k-5)*defect*v**(k-2)
        labels_all = list(combinations_with_replacement(range(len(probes)), 2*k))
        labels_used = labels_all if k <= 3 else labels_all[::max(1,len(labels_all)//48)]
        for labels in labels_used:
            actual = sum((p * product_values(row[i] for i in labels)
                          for p, row in zip(probabilities, values)), Q(0))
            need(abs(probe_wick(labels)-actual) <= rhs, name + ': signed envelope Wick error')
            mixed_checks += 1
    need(Q(comb(4, 4), factorial(4)) == Q(1, 24), 'entire-series coefficient')
    return {'model': name, 'vertices': n, 'edges': len(edges), 'spin_states': len(rows),
            'envelope_variance': str(v), 'envelope_fourth_defect': str(defect),
            'paley_zygmund_probability': str(pz), 'labelled_checks': labelled_checks,
            'signed_mixed_checks': mixed_checks}


def algebra_checks() -> dict:
    # Exact resummation of the repaired Lee--Yang/Wick source coefficient.
    for k in range(2, 81):
        need(Q(comb(2*k, 4)*double_factorial(2*k-5), factorial(2*k)) ==
             Q(1, 24*2**(k-2)*factorial(k-2)),
             'wrong entire-transform coefficient')

    # No numerical square roots are needed for these DCP denominator estimates.
    shell_checks = 0
    for n in range(1, 401):
        sphere = (2*n+1)**3 - (2*n-1)**3
        need(sphere == 24*n*n+2, 'sphere cardinality')
        # sphere/(n+1)^(3/2) <= 26 sqrt(n), squared with nonnegative terms.
        need(sphere**2 <= 26**2 * n * (n+1)**3, 'susceptibility shell upper bound')
        # (k+2)/(k+1)^(3/2) <= 2/sqrt(k+1).
        need((n+2)**2 <= 4*(n+1)**2, 'weighted axial sum bound')
        need((2*(n//3)+1)**3 * 27 >= n**3, 'axial MMS floor volume')
        # 4 sqrt(4n+1) <= 9 sqrt(n); chi_(4n) <= 216 K n^(3/2).
        need(16*(4*n+1) <= 81*n, 'DCP second denominator term')
        shell_checks += 5
    need(216+9 == 225, 'DCP denominator constant')
    d, p, alpha = Q(3), Q(3,2), Q(1,2)
    source_variance_power = 2*d-p
    tree_power = d+4*(d-p)
    near_pair_power = d+2*(d-p)+d*alpha
    need(source_variance_power == Q(9,2), 'endpoint variance power')
    need(tree_power - 2*source_variance_power == 0, 'marginal tree normalization')
    need(near_pair_power - 2*source_variance_power == Q(-3,2), 'collision decay')
    for m in range(4, 21):
        need(m>d and d-4*p<0 and Q(3,2)-m<0, 'polynomial source summability')
    # The mass integral in the covariance guard has exponent 1/2+i and r^(-3/2-i).
    need(-1-Q(1,2) == -p, 'spectral mixture power')
    return {'exponential_coefficient_identities': 79, 'integer_shell_and_floor_checks': shell_checks,
            'DCP_denominator_multiplier': 225, 'polynomial_envelopes_checked': 17,
            'variance_power': str(source_variance_power), 'normalized_tree_power': '0',
            'normalized_collision_power': '-3/2',
            'scope': 'Only exact finite algebra; no critical correlation data or exponent fit.'}


def spectral_gram_checks() -> dict:
    # Finite rational Laplace mixtures verify the RP Gram mechanism of (22).
    mixtures = [((Q(1), Q(1,2)),),
                ((Q(2,3), Q(1,3)), (Q(5,7), Q(3,4))),
                ((Q(1,5), Q(1,4)), (Q(2), Q(1,2)), (Q(7,6), Q(4,5)))]
    times = (1, 2, 4, 7)
    checked = 0
    for mixture in mixtures:
        gram = [[sum((weight*decay**(s+t) for weight, decay in mixture), Q(0))
                 for t in times] for s in times]
        for vector in product((Q(-1), Q(0), Q(1), Q(2)), repeat=len(times)):
            lhs = sum((vector[i]*gram[i][j]*vector[j]
                       for i in range(len(times)) for j in range(len(times))), Q(0))
            rhs = sum((weight*sum((a*decay**t for a, t in zip(vector, times)), Q(0))**2
                       for weight, decay in mixture), Q(0))
            need(lhs == rhs >= 0, 'positive Laplace mixture reflection form')
            checked += 1
    return {'rational_positive_mixtures': len(mixtures), 'reflection_quadratic_forms': checked,
            'scope': 'Tests the finite Gram identity, not the continuum Gamma integral or Ising covariance uniqueness.'}


def lee_yang_algebra() -> dict:
    """Check the polynomial coefficient lemma, without treating polynomials as laws."""
    profiles = [(Q(1,2),), (Q(1,3), Q(2,5)),
                (Q(1,7), Q(1,9), Q(2,11)), (Q(0), Q(1,2), Q(1,2))]
    checked = 0
    for parameters in profiles:
        coefficients = [Q(1)]
        for r in parameters:
            following = [Q(0)]*(len(coefficients)+1)
            for j, c in enumerate(coefficients):
                following[j] += c
                following[j+1] += r*c
            coefficients = following
        total = sum(parameters, Q(0))
        squared = sum((r*r for r in parameters), Q(0))
        for k in range(13):
            gaussian = total**k / factorial(k)
            actual = coefficients[k] if k < len(coefficients) else Q(0)
            bound = Q(0) if k < 2 else squared*total**(k-2)/(2*factorial(k-2))
            need(0 <= gaussian-actual <= bound, 'finite Lee--Yang coefficient telescoping')
            checked += 1
    return {'positive_parameter_profiles': len(profiles), 'coefficient_checks': checked,
            'scope': 'Formal product inequalities, not a critical distribution or a zero approximation.'}


def failed_literal_import() -> dict:
    """Preserve the originally failing test; do not replace its RHS by the repair."""
    n = 10
    repeated_left = Q(double_factorial(n-1)-1)
    repeated_right = Q(3,2)*comb(n,4)*2
    need(repeated_left == 944 and repeated_right == 630 and repeated_left > repeated_right,
         'the literal tenth-order countercheck was lost')
    t = Q(255,256)
    @lru_cache(None)
    def moment(labels):
        labels = tuple(sorted(labels))
        if len(labels) % 2:
            return Q(0)
        return t**sum(labels[j+1]-labels[j] for j in range(0,len(labels),2))
    @lru_cache(None)
    def wick(labels):
        if not labels:
            return Q(1)
        return sum((t**abs(labels[0]-labels[j])*wick(labels[1:j]+labels[j+1:])
                    for j in range(1,len(labels))), Q(0))
    labels = tuple(range(n))
    lhs = wick(labels)-moment(labels)
    rhs = Q(0)
    for selected in combinations(labels,4):
        rest = tuple(j for j in labels if j not in selected)
        rhs += Q(3,2)*moment(rest)*(wick(selected)-moment(selected))
    elementary_lower = Q(199139,256)
    need(lhs >= elementary_lower > 630 >= rhs, 'distinct-source finite path countercheck')
    return {'repeated_single_spin': {'degree': 10, 'left': str(repeated_left),
                                     'literal_upper': str(repeated_right)},
            'distinct_ten_vertex_path': {'tangent': str(t), 'left': str(lhs),
                                         'literal_upper': str(rhs),
                                         'elementary_left_lower_bound': str(elementary_lower),
                                         'elementary_right_upper_bound': 630},
            'scope': 'Refutes the literal arbitrary-finite-graph/repeated-label input, not ADC main Gaussianity.'}


def rejected_controls() -> list[str]:
    out = []
    rows = spin_law(2, [(0, 1, Q(1,2))])
    signed = lambda s: Q(s[0]-s[1])
    v = mean(rows, lambda s: signed(s)**2)
    d4 = 3*v**2 - mean(rows, lambda s: signed(s)**4)
    need(d4 == -1, 'signed-source guard must have negative fourth deficit')
    out.append('apply nonnegative fourth-defect sign to a signed source')
    # The actual fourth Taylor deficit of a fair spin is 2/24, larger than 2/32.
    need(Q(2, factorial(4)) > Q(2, 32), 'too-small transform coefficient control')
    out.append('replace the universal entire-transform coefficient by 1/32')
    # A bounded positive oscillating sequence obeys envelope bounds without converging.
    ratios = [Q(1) if n % 2 == 0 else Q(3,2) for n in range(12)]
    need(min(ratios)>0 and max(ratios)<2 and ratios[0] != ratios[1], 'nonconvergence algebra guard')
    out.append('infer a limit from bounded two-sided ratios alone (synthetic sequence, not Ising)')
    return out


def run() -> dict:
    edge = lambda a,b,t=Q(1,2): (a,b,t)
    cube_edges = [edge(a,b,Q(1,3)) for a in range(8) for b in range(a+1,8)
                  if (a ^ b) in (1,2,4)]
    models = [
        ('isolated', 1, [], [1]),
        ('independent_3', 3, [], [1,2,1]),
        ('edge', 2, [edge(0,1)], [1,1]),
        ('weighted_path', 4, [edge(0,1,Q(1,3)),edge(1,2),edge(2,3,Q(2,3))], [1,0,2,1]),
        ('square', 4, [edge(0,1),edge(1,2),edge(2,3),edge(3,0)], [1,2,1,1]),
        ('star_hidden', 5, [edge(0,j) for j in range(1,5)], [0,1,1,1,1]),
        ('zero_disconnected', 4, [edge(0,1),edge(1,2,Q(0)),edge(2,3,Q(1,3))], [1,1,1,2]),
        ('cubic_cell', 8, cube_edges, [1,1,1,1,1,1,1,1]),
    ]
    results = [check_model(*model) for model in models]
    return {'research_date': '2026-10-06',
            'scope': 'Finite exact and algebraic checks only; the conditional critical theorem has a written proof dependency.',
            'models': results, 'algebra': algebra_checks(), 'spectral': spectral_gram_checks(),
            'lee_yang_coefficient_algebra': lee_yang_algebra(),
            'failed_literal_all_order_import': failed_literal_import(),
            'totals': {key: sum(row[key] for row in results)
                       for key in ('spin_states','labelled_checks','signed_mixed_checks')},
            'rejected_controls': rejected_controls(),
            'proof_boundaries': ['All-scale envelope is an additional hypothesis, not measured data',
                                 'Single-test tightness is over all integer scales, not a selected sequence',
                                 'Gaussian approximation uses the actual scale-dependent covariance',
                                 'The continuum drift example is not an Ising example',
                                 'No original CFT obligation is completed'],
            'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    output = json.dumps(run(), indent=2) + '\n'
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output)
    print(output, end='')


if __name__ == '__main__':
    main()
