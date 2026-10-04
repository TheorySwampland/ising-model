"""Exact finite regressions and explicitly floating Gaussian diagnostics.

Run: uv run --offline python checks/check_logarithmic_chain_insertions.py
This does not certify the analytic operator theorem or an Ising scaling limit.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
import itertools
import math
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def hafnian(matrix: tuple[tuple[Q, ...], ...]):
    n = len(matrix)
    require(all(len(row) == n for row in matrix), 'nonsquare matrix')
    require(all(matrix[i][j] == matrix[j][i] >= 0 for i in range(n) for j in range(n)),
            'weights must be nonnegative and symmetric')

    @lru_cache(None)
    def h(mask: int) -> Q:
        if mask == 0:
            return Q(1)
        require(mask.bit_count() % 2 == 0, 'odd subset')
        bit = mask & -mask
        i = bit.bit_length() - 1
        rest = mask ^ bit
        answer = Q(0)
        choices = rest
        while choices:
            other = choices & -choices
            j = other.bit_length() - 1
            answer += matrix[i][j] * h(rest ^ other)
            choices ^= other
        return answer
    return h


def brute_matchings(matrix: tuple[tuple[Q, ...], ...], indices: tuple[int, ...]) -> Q:
    """Separate list recursion, used only in the smaller exact comparisons."""
    if not indices:
        return Q(1)
    i, *rest = indices
    total = Q(0)
    for k, j in enumerate(rest):
        total += matrix[i][j] * brute_matchings(matrix, tuple(rest[:k] + rest[k + 1:]))
    return total


def chain(n: int, power: int) -> tuple[tuple[Q, ...], ...]:
    return tuple(tuple(Q(0) if i == j else Q(1, abs(i-j)**power)
                       for j in range(n)) for i in range(n))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).resolve().parents[1] / 'output/logarithmic-chain-insertion-checks.json')
    args = parser.parse_args()
    exact = {'full_chain_hafnians': 0, 'even_subsets': 0,
             'independent_matching_comparisons': 0, 'endpoint_bounds': 0,
             'heat_matrix_entries': 0, 'soft_band_identities': 0, 'fock_sector_bounds': 0}
    examples = []
    for power in (1, 2, 3):
        for n in range(2, 15, 2):
            matrix = chain(n, power)
            h = hafnian(matrix)
            full = (1 << n) - 1
            row = max(map(sum, matrix))
            value = h(full)
            require(value <= row ** (n // 2), 'full row-hafnian bound')
            exact['full_chain_hafnians'] += 1
            if n <= 10:
                require(value == brute_matchings(matrix, tuple(range(n))), 'two hafnian implementations disagree')
                exact['independent_matching_comparisons'] += 1
            # Include nonconsecutive and collision-free even subsets, not only the whole chain.
            for mask in range(1, 1 << n):
                if mask.bit_count() % 2 or (n > 10 and mask % 127 != 0):
                    continue
                ids = [i for i in range(n) if mask & (1 << i)]
                subset_row = max(sum(matrix[i][j] for j in ids) for i in ids)
                require(h(mask) <= subset_row ** (len(ids) // 2), 'subset row bound')
                exact['even_subsets'] += 1
            if power == 1:
                harmonic = sum((Q(1, k) for k in range(1, n)), Q(0))
                require(sum(matrix[0]) == harmonic, 'edge row must retain the harmonic tail')
                examples.append({'chain_vertices': n, 'hafnian': str(value),
                                 'maximum_row': str(row), 'edge_harmonic_row': str(harmonic)})

    for power in (1, 2):
        for n in range(2, 13, 2):
            # The first n indices are the chain, and the last two are exterior endpoints.
            positions = tuple(range(n)) + (-2, n + 2)
            matrix = tuple(tuple(Q(0) if i == j else Q(1, abs(positions[i]-positions[j])**power)
                                 for j in range(n+2)) for i in range(n+2))
            h = hafnian(matrix)
            core = tuple(tuple(matrix[i][j] for j in range(n)) for i in range(n))
            khat = max(Q(1), max(map(sum, core)))
            w = max(matrix[e][i] for e in (n, n+1) for i in range(n))
            bound = (matrix[n][n+1] + n*n*w*w) * khat**(n//2)
            require(h((1 << (n+2))-1) <= bound, 'two-endpoint bound')
            exact['endpoint_bounds'] += 1

    max_coherent_error = 0.0
    floating_cases = 0
    for b in (Q(1, 4), Q(1, 2), Q(3, 4), Q(19, 20)):
        q = b*b
        # Divide out the common sqrt(n+1): B phi B versus a*(b) Gamma(q)+adjoint.
        for n in range(64):
            require(b**n * b**(n+1) == b*q**n, 'independent heat matrix forms')
            exact['heat_matrix_entries'] += 1
        for z in (0.3, 0.8, 1.3, 2.0):
            size = 100
            coeff = [math.exp(-z*z/2)]
            for n in range(1, size):
                coeff.append(coeff[-1] * z/math.sqrt(n))
            direct = sum(2*coeff[n]*coeff[n+1]*math.sqrt(n+1)*float(b)**(2*n+1)
                         for n in range(size-1))
            predicted = 2*float(b)*z*math.exp(-(1-float(q))*z*z)
            error = abs(direct-predicted)
            require(error < 5e-12, 'coherent finite-matrix diagnostic')
            max_coherent_error = max(max_coherent_error, error)
            floating_cases += 1

    soft = []
    for bands in (1, 2, 4, 8, 16, 32, 64):
        # A fixed countable soft-mode model: q_j=1-2^-j, |v_t,j|^2=2^-j.
        qv = [Q(1)-Q(1, 2**j) for j in range(1, bands+1)]
        weights = [Q(1, 2**j) for j in range(1, bands+1)]
        ell = sum((a/(1-q) for a, q in zip(weights, qv)), Q(0))
        displacement_norm2 = sum((a/(1-q)**2 for a, q in zip(weights, qv)), Q(0))/(2*ell)
        exponent = sum((a/(1-q) for a, q in zip(weights, qv)), Q(0))/(2*ell)
        linear_square = ell/2
        require(ell == bands and exponent == Q(1, 2), 'soft-mode normalization')
        require(4*linear_square == 2*bands and displacement_norm2 > 0, 'coherent growth mechanism')
        exact['soft_band_identities'] += 1
        soft.append({'bands': bands, 'L': str(ell), 'coherent_exponent': str(exponent),
                     'squared_expectation_times_e': str(4*linear_square),
                     'coherent_displacement_norm_squared': str(displacement_norm2)})

    for size in range(1, 7):
        for qs in itertools.product((Q(1, 4), Q(1, 2), Q(3, 4), Q(1)), repeat=size):
            exactly_one = sum(((1-qs[i]**2)*math.prod(qs[j]**2 for j in range(size) if i != j)
                               for i in range(size)), Q(0))
            require(0 <= exactly_one <= 1, 'Fock one-failure bound')
            exact['fock_sector_bounds'] += 1

    small = sum(chain(4, 1)[0])
    large = sum(chain(16, 1)[0])
    require(large > small, 'negative control: frozen short-chain row should fail')
    wrong_exponent_rejected = abs(2*0.75*1.3*math.exp(-(1-0.75**2)*1.3**2)
                                  -2*0.75*1.3*math.exp(-0.75**2*1.3**2)) > 1e-3
    require(wrong_exponent_rejected, 'negative control: lost coherent normalization')

    report = {
        'all_checks_passed': True,
        'exact_rational_checks': exact,
        'coulomb_chain_examples': examples,
        'soft_mode_witnesses': soft,
        'floating_diagnostics': {'coherent_cases': floating_cases,
                                 'truncation_dimension': 100,
                                 'absolute_tolerance': 5e-12,
                                 'maximum_absolute_error': max_coherent_error},
        'negative_controls_rejected': ['frozen short-chain row used for longer Coulomb chain',
                                       'wrong coherent normalization exponent'],
        'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Finite rational pairing/heat identities and labelled floating diagnostics only. The general analytic theorem rests on the written proof; no original Ising obligation, all-history audit, independent-agent review or formal certification is claimed.'
    }
    text = json.dumps(report, indent=2, sort_keys=True) + '\n'
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
