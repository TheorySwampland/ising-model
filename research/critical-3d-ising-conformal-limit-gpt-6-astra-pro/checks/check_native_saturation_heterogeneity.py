#!/usr/bin/env python3
"""Exact checks for native-saturation-heterogeneity.md.

Run: uv run --offline python checks/check_native_saturation_heterogeneity.py
Only --write-results writes a report. No critical-lattice simulation is performed.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def need(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def path_moments(m: int, t: F) -> tuple[F, F]:
    """Independent spin-sum oracle; rational tangent gives integer Gibbs weights."""
    z = second = fourth = 0
    for spins in product((-1, 1), repeat=m):
        weight = 1
        for i in range(m - 1):
            weight *= t.denominator + t.numerator * spins[i] * spins[i + 1]
        source = sum(spins)
        z += weight
        second += weight * source**2
        fourth += weight * source**4
    return F(second, z), F(fourth, z)


def path_variance(m: int, t: F) -> F:
    return F(m) + 2 * sum((m - d) * t**d for d in range(1, m))


def remaining_variance(m: int, deleted: int, t: F) -> F:
    total = F(0)
    length = 0
    for i in range(m + 1):
        if i == m or deleted >> i & 1:
            total += path_variance(length, t)
            length = 0
        else:
            length += 1
    return total


def check_model(m: int) -> tuple[dict, int, int]:
    t = 1 - F(1, m**3)
    dust = m**3
    v, fourth = path_moments(m, t)
    need(v == path_variance(m, t), 'spin and correlation variance oracles')
    need(F(1) - F(1, m**2) <= v / m**2 <= 1, 'uniform alignment variance bound')
    need(((1 + t) / 2)**(m - 1) <= fourth / m**4 <= 1, 'alignment fourth moment')
    delta_path = (3 * v**2 - fourth) / (2 * v**2)
    total_v = dust + v
    p = v / total_v
    delta = (dust + delta_path * v**2) / total_v**2
    # These are original ordered source-pair weights; repeated marks remain.
    intervals: list[tuple[int, F, F]] = []
    prefix_checks = 0
    for a in range(m):
        for b in range(a, m):
            mask = ((1 << (b - a + 1)) - 1) << a
            mass = (1 if a == b else 2) * t**(b - a) / v
            hit = 1 - (path_variance(a, t) + path_variance(m - b - 1, t)) / v
            intervals.append((mask, mass, hit))
    need(sum(mass for _, mass, _ in intervals) == 1, 'conditional native normalization')
    for mask, _, hit in intervals:
        direct = sum(mass for other, mass, _ in intervals if mask & other)
        need(hit == direct, 'direct intersection and prefix formula')
        need(hit == 1 - remaining_variance(m, mask, t) / v, 'forest vacancy identity')
        prefix_checks += 1
    theta_path = sum(mass * hit for _, mass, hit in intervals)
    second_path = sum(mass * hit**2 for _, mass, hit in intervals)
    theta = F(dust, 1) / total_v**2 + p**2 * theta_path
    q2 = F(dust, 1) / total_v**3 + p**3 * second_path
    need(F(2, 3) * delta_path <= theta_path <= delta_path, 'path pairing bracket')
    need(F(2, 3) * delta <= theta <= delta, 'full pairing bracket')
    need(theta**2 <= q2 <= theta, 'query-profile moment bounds')
    # Independently track deleted path sites and the number of distinct deleted dust sites.
    # On a forest the sourceless parity background is empty, so saturation is identity.
    states = {(0, 0): F(1)}
    levels = []
    for k in range(1, 4):
        next_states: dict[tuple[int, int], F] = defaultdict(F)
        for (deleted, count), probability in states.items():
            next_states[deleted, count] += probability * count / total_v
            next_states[deleted, count + 1] += probability * (dust - count) / total_v
            for mask, mass, _ in intervals:
                next_states[deleted | mask, count] += probability * p * mass
        states = dict(next_states)
        need(sum(states.values()) == 1, 'iid seed transition normalization')
        deletion = sum(probability * (count + v - remaining_variance(m, deleted, t)) / total_v
                       for (deleted, count), probability in states.items())
        transform = F(dust, 1) / total_v * (1 - (1 - 1 / total_v)**k)
        transform += p * sum(mass * (1 - (1 - p * hit)**k) for _, mass, hit in intervals)
        need(deletion == transform, 'direct deletion versus query-profile transform')
        need(theta <= deletion <= 1 - (1 - theta)**k <= k * delta, 'inherited budget')
        need(deletion <= p + F(k, 1) / total_v, 'rare-path/dust upper bound')
        levels.append(str(deletion))
    return {
        'path_vertices': m, 'dust_vertices': dust, 'tanh_K': str(t),
        'variance': str(total_v), 'delta': str(delta), 'theta': str(theta),
        'path_theta': str(theta_path), 'path_query_second_moment': str(second_path),
        'iid_union_levels': len(levels),
    }, prefix_checks, len(levels)


def polynomial_integrals() -> list[str]:
    # R(x,y)=2y-y^2-x^2, with density 2 on 0<=x<=y<=1.
    base = {(0, 1): F(2), (0, 2): F(-1), (2, 0): F(-1)}
    poly = {(0, 0): F(1)}
    values = []
    for degree, expected in enumerate((F(2, 3), F(22, 45), F(8, 21)), 1):
        expanded: dict[tuple[int, int], F] = defaultdict(F)
        for (a, b), c in poly.items():
            for (d, e), f in base.items():
                expanded[a + d, b + e] += c * f
        poly = dict(expanded)
        integral = sum(c * F(2, (a + 1) * (a + b + 2)) for (a, b), c in poly.items())
        need(integral == expected, f'limiting query moment {degree}')
        values.append(str(integral))
    return values


def run() -> dict:
    rows = []
    intervals = levels = 0
    for m in range(2, 8):
        row, ni, nl = check_model(m)
        rows.append(row)
        intervals += ni
        levels += nl
    return {
        'result': 'PASS', 'arithmetic': 'integer Gibbs weights and fractions.Fraction',
        'models': rows, 'interval_identities': intervals, 'iid_union_levels': levels,
        'limiting_query_moments': polynomial_integrals(),
        'scope': 'Exact finite path-plus-dust identities and polynomial integrals. All-size asymptotics and the Laplace approximation are established by the written proof, not extrapolated from tests.',
        'critical_model_estimate_computed': False,
        'independent_agent_review': False, 'proof_assistant_certification': False,
        'repository_consistency_check': 'not performed; full checkout unavailable',
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    text = json.dumps(run(), ensure_ascii=False, indent=2) + '\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text, encoding='utf-8')
    print(text, end='')


if __name__ == '__main__':
    main()
