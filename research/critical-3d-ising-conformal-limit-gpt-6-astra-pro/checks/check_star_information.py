"""Exact finite checks; these supplement, and do not replace, the written proof.

Run from the unit: uv run --offline python checks/check_star_information.py
Use --write-results output/star-information-checks.json to save the report.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import random
from fractions import Fraction as Q
from pathlib import Path
from typing import Iterable

SignVector = tuple[int, ...]
Table = dict[SignVector, tuple[Q, Q]]  # probability and probability times target


def signs(n: int) -> Iterable[SignVector]:
    return itertools.product((-1, 1), repeat=n)


def add(table: Table, key: SignVector, probability: Q, target_mass: Q) -> None:
    p, h = table.get(key, (Q(0), Q(0)))
    table[key] = p + probability, h + target_mass


def prediction_variance(table: Table, selected: tuple[int, ...]) -> Q:
    reduced: Table = {}
    for state, (p, h) in table.items():
        add(reduced, tuple(state[i] for i in selected), p, h)
    mean = sum((h for p, h in table.values()), Q(0))
    answer = sum((h * h / p for p, h in reduced.values() if p), Q(0)) - mean**2
    assert answer >= 0
    return answer


def masks(observed: tuple[int, ...]) -> Iterable[tuple[int, ...]]:
    for bits in itertools.product((0, 1), repeat=len(observed)):
        yield tuple(i for i, bit in zip(observed, bits) if bit)


def reveal_information(table: Table, observed: tuple[int, ...], probability: Q) -> Q:
    return sum((probability**len(s) * (1 - probability)**(len(observed) - len(s))
                * prediction_variance(table, s) for s in masks(observed)), Q(0))


def direct_star(t: tuple[Q, ...], w: tuple[Q, ...]) -> Table:
    """Enumerate BOTH full spin configurations; no overlap-polynomial formula."""
    assert len(w) == len(t) + 1
    atoms = []
    for sigma in signs(len(w)):
        p = Q(1, 2)
        for j, coupling in enumerate(t, 1):
            p *= (1 + coupling * sigma[0] * sigma[j]) / 2
        h = sum((wi * si for wi, si in zip(w, sigma)), Q(0))**2
        atoms.append((sigma, p, h))
    assert sum((p for _, p, _ in atoms), Q(0)) == 1
    answer: Table = {}
    for sigma, p, h in atoms:
        for sigma2, p2, _ in atoms:
            rho = tuple(a * b for a, b in zip(sigma, sigma2))
            add(answer, rho, p * p2, p * p2 * h)
    return answer


def compressed_star(t: tuple[Q, ...], w: tuple[Q, ...]) -> Table:
    """Independent edge overlaps and the claimed degree-two conditional polynomial."""
    b = tuple(x*x for x in t)
    mean = w[0]**2 + sum((x*x for x in w[1:]), Q(0))
    mean += 2*w[0]*sum((wi*ti for wi, ti in zip(w[1:], t)), Q(0))
    mean += sum((2*w[i+1]*w[j+1]*t[i]*t[j]
                 for i in range(len(t)) for j in range(i+1, len(t))), Q(0))
    a = tuple(2*w[i+1]*t[i]/(1+b[i])
              * (w[0] + sum((w[j+1]*t[j] for j in range(len(t)) if j != i), Q(0)))
              for i in range(len(t)))
    answer: Table = {}
    for z in signs(len(t)):
        p = Q(1)
        for bi, zi in zip(b, z):
            p *= (1+bi*zi)/2
        h = mean + sum((ai*(zi-bi) for ai, zi, bi in zip(a, z, b)), Q(0))
        h += sum((2*w[i+1]*w[j+1]*t[i]*t[j]/((1+b[i])*(1+b[j]))
                  * (z[i]-b[i])*(z[j]-b[j])
                  for i in range(len(t)) for j in range(i+1, len(t))), Q(0))
        for r in (-1, 1):
            add(answer, (r,) + tuple(r*zi for zi in z), p/2, p*h/2)
    return answer


def normalizations(t: tuple[Q, ...], w: tuple[Q, ...], observed: tuple[int, ...]) -> tuple[Q, Q]:
    def g(i: int, j: int) -> Q:
        if i == j:
            return Q(1)
        if i == 0:
            return t[j-1]
        if j == 0:
            return t[i-1]
        return t[i-1]*t[j-1]
    if not observed:
        return Q(0), Q(0)
    bubble = max(sum((g(i, j)**2 for j in observed), Q(0)) for i in observed)
    response = sum((sum((w[j]*g(i, j) for j in range(len(w))), Q(0))**4
                    for i in observed), Q(0))/4
    return bubble, response


def hidden_linear(b: tuple[Q, ...], a: tuple[Q, ...]) -> tuple[Q, Q]:
    table: Table = {}
    for z in signs(len(b)):
        p = Q(1)
        for bi, zi in zip(b, z):
            p *= (1+bi*zi)/2
        h = sum((ai*(zi-bi) for ai, zi, bi in zip(a, z, b)), Q(0))
        for r in (-1, 1):
            add(table, tuple(r*zi for zi in z), p/2, p*h/2)
    information = prediction_variance(table, tuple(range(len(b))))
    bound = 8*sum((ai*ai*(1-bi*bi)*sum((bj*bj for j, bj in enumerate(b) if j != i), Q(0))
                   for i, (ai, bi) in enumerate(zip(a, b))), Q(0))
    return information, bound


def channel_check(rng: random.Random, n: int) -> tuple[Q, Q]:
    states = list(signs(n))
    masses = [rng.randrange(1, 15) for _ in states]
    normalizer = sum(masses)
    targets = [Q(rng.randrange(-7, 8), 3) for _ in states]
    theta = tuple(Q(rng.randrange(0, 10), 10) for _ in range(n))
    inputs = {x: (Q(m, normalizer), Q(m, normalizer)*h)
              for x, m, h in zip(states, masses, targets)}
    outputs: Table = {}
    for x, (px, hx) in inputs.items():
        for y in states:
            kernel = Q(1)
            for xi, yi, th in zip(x, y, theta):
                kernel *= (1+th*xi*yi)/2
            add(outputs, y, px*kernel, hx*kernel)
    noisy = prediction_variance(outputs, tuple(range(n)))
    erased = Q(0)
    for selected in masks(tuple(range(n))):
        mask_probability = Q(1)
        for i, th in enumerate(theta):
            mask_probability *= th*th if i in selected else 1-th*th
        erased += mask_probability*prediction_variance(inputs, selected)
    assert noisy <= erased
    return noisy, erased


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    rng = random.Random(20261002)
    choices = (Q(0), Q(1, 100), Q(1, 3), Q(1, 2), Q(3, 4), Q(99, 100))
    linear_cases = [((Q(99, 100), Q(1, 100), Q(0)), (Q(2), Q(-3), Q(1))),
                    ((Q(0), Q(0)), (Q(1), Q(-1))),
                    ((Q(99, 100),), (Q(7),))]
    for n in range(1, 7):
        for _ in range(16):
            linear_cases.append((tuple(rng.choice(choices) for _ in range(n)),
                                 tuple(Q(rng.randrange(-5, 6), 3) for _ in range(n))))
    maximum_linear_ratio = Q(0)
    for b, a in linear_cases:
        value, bound = hidden_linear(b, a)
        assert value <= bound, (b, a, value, bound)
        if bound:
            maximum_linear_ratio = max(maximum_linear_ratio, value/bound)

    star_cases = [
        ((), (Q(1),)),
        ((Q(0), Q(1, 2), Q(99, 100)), (Q(1), Q(0), Q(2), Q(1, 3))),
        ((Q(1, 2),)*3, (Q(0), Q(1), Q(1), Q(1))),
        ((Q(99, 100),)*3, (Q(2), Q(1), Q(3), Q(4))),
        ((Q(1, 100),)*4, (Q(0), Q(1), Q(2), Q(3), Q(4))),
        ((Q(99, 100), Q(1, 100), Q(1, 3), Q(3, 4)), (Q(1), Q(3), Q(0), Q(2), Q(5))),
        ((Q(0),)*3, (Q(2), Q(1), Q(3), Q(4))),
        ((Q(1, 2), Q(3, 4)), (Q(0), Q(0), Q(0))),
    ]
    for n in (1, 2, 3, 4):
        for _ in range(2):
            star_cases.append((tuple(rng.choice(choices) for _ in range(n)),
                               tuple(Q(rng.randrange(0, 6), 3) for _ in range(n+1))))
    checks = 0
    maximum_star_ratio = Q(0)
    sample = None
    for case_number, (t, w) in enumerate(star_cases):
        direct = direct_star(t, w)
        compressed = compressed_star(t, w)
        assert direct == compressed, ('conditional polynomial', t, w)
        observed_sets = list(masks(tuple(range(len(w)))))
        for observed in observed_sets:
            bubble, response = normalizations(t, w, observed)
            # Every zero/singleton pin set must carry zero even information.
            for selected in masks(observed):
                if len(selected) <= 1:
                    assert prediction_variance(direct, selected) == 0
            for probability in (Q(0), Q(1, 1000), Q(1, 5), Q(4, 5), Q(1)):
                value = reveal_information(direct, observed, probability)
                bound = 32*probability**2*bubble*response
                assert value <= bound, (t, w, observed, probability, value, bound)
                checks += 1
                if bound:
                    maximum_star_ratio = max(maximum_star_ratio, value/bound)
                if case_number == 2 and observed == (1, 2, 3) and probability == Q(1, 5):
                    sample = dict(t=[str(x) for x in t], w=[str(x) for x in w],
                                  D=list(observed), s=str(probability), J=str(value),
                                  bubble=str(bubble), response=str(response), bound=str(bound))
    for n in (1, 2, 3):
        for _ in range(8):
            channel_check(rng, n)
    # An explicit guard against giving away the unobserved central overlap sign.
    direct = direct_star((Q(1, 2),), (Q(1), Q(1)))
    hidden_single = prediction_variance(direct, (1,))
    revealed_root_and_leaf = prediction_variance(direct, (0, 1))
    assert hidden_single == 0 and revealed_root_and_leaf > 0
    report = {
        'arithmetic': 'fractions.Fraction; exact enumeration, not Monte Carlo',
        'seed': 20261002,
        'linear_lemma_cases': len(linear_cases),
        'star_models': len(star_cases),
        'star_inequality_checks': checks,
        'bsc_to_erasure_checks': 24,
        'maximum_linear_lhs_over_rhs': str(maximum_linear_ratio),
        'maximum_star_lhs_over_rhs': str(maximum_star_ratio),
        'branched_sample': sample,
        'hidden_sign_guard': {'one_leaf_information': str(hidden_single),
                              'root_and_leaf_information': str(revealed_root_and_leaf)},
        'all_checks_passed': True,
        'scope': 'Finite exact regression checks only; the universal theorem rests on the written proof.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2, ensure_ascii=False) + '\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
