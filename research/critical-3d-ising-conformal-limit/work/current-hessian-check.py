"""Reproduce the finite-graph check in current-hessian-bound.md.

Run from the repository root with:
    uv run --no-project python research/critical-3d-ising-conformal-limit/work/current-hessian-check.py

This is the original 2026-09-29 stdin checker, with formatting and explanatory
comments added. The seed, graph sampling, target pairs, edge pairs, and integer
comparison are unchanged. Every present edge has tanh(K) = 1/2: its Boltzmann
factor is proportional to 2 + sigma_a sigma_b. Absent edges have zero coupling.
All moments therefore have an integer numerator and common denominator Z.
The Hessian and its eight-chain upper bound are compared after multiplying
by Z**3; only the reported diagnostic ratio uses floating-point arithmetic.

Expected result: 93,705 exact inequalities pass. This finite check supplements
the proof; it does not prove the arbitrary-graph statement.
"""

from itertools import combinations, product
from random import Random


rng = Random(622)
n = 6
pairs = list(combinations(range(n), 2))
count = 0
worst = None

for trial in range(100):
    edges = [e for e in pairs if rng.random() < 0.5]
    if not edges:
        continue

    moments = [0] * (1 << n)
    for spins in product((-1, 1), repeat=n):
        weight = 1
        for a, b in edges:
            weight *= 2 + spins[a] * spins[b]
        for mask in range(1 << n):
            sign = 1
            for j in range(n):
                if mask >> j & 1:
                    sign *= spins[j]
            moments[mask] += weight * sign
    Z = moments[0]

    def sm(*vertices):
        """Return the spin-product numerator, cancelling repeated labels."""
        mask = 0
        for vertex in vertices:
            mask ^= 1 << vertex
        return moments[mask]

    for x, y in pairs:
        A = (1 << x) ^ (1 << y)
        for a, b in edges:
            B = (1 << a) ^ (1 << b)
            for c, d in edges:
                C = (1 << c) ^ (1 << d)
                # Z**3 times the third cumulant of sigma_xy, sigma_ab,
                # and sigma_cd, which is the mixed coupling Hessian.
                h = (
                    Z * Z * moments[A ^ B ^ C]
                    - Z * (
                        moments[A ^ B] * moments[C]
                        + moments[A ^ C] * moments[B]
                        + moments[B ^ C] * moments[A]
                    )
                    + 2 * moments[A] * moments[B] * moments[C]
                )
                # Z**3 times the eight-chain expression in equation (11).
                bound = (
                    sm(y, b) * (sm(x, c) * sm(a, d) + sm(x, d) * sm(a, c))
                    + sm(x, a) * (sm(y, c) * sm(b, d) + sm(y, d) * sm(b, c))
                    + sm(y, a) * (sm(x, c) * sm(b, d) + sm(x, d) * sm(b, c))
                    + sm(x, b) * (sm(y, c) * sm(a, d) + sm(y, d) * sm(a, c))
                )
                count += 1
                if h > bound:
                    print("FAIL", trial, edges, (x, y), (a, b), (c, d), h, bound)
                    raise SystemExit(1)
                ratio = h / bound if bound else 0
                if worst is None or ratio > worst[0]:
                    worst = (ratio, trial, (x, y), (a, b), (c, d))

print({
    "exact_checks": count,
    "result": "PASS",
    "maximum_hessian_over_bound": worst,
})
