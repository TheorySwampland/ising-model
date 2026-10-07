"""Exact finite checks for work/scale-transfer.md.

Uses rational high-temperature spin weights, independent of current surgery.
Run with: uv run --no-project check/scale_transfer.py
"""

from fractions import Fraction as F
from itertools import combinations, product
import json
import random


def spin_moment(n, edge):
    total = F(0)
    raw = [F(0) for _ in range(1 << n)]
    for spin in product((-1, 1), repeat=n):
        weight = F(1)
        for a, b, t in edge:
            weight *= 1 + t * spin[a] * spin[b]
        monomial = [1] * (1 << n)
        for mask in range(1, 1 << n):
            bit = mask & -mask
            monomial[mask] = monomial[mask ^ bit] * spin[bit.bit_length() - 1]
        total += weight
        for mask, value in enumerate(monomial):
            raw[mask] += weight * value
    return [x / total for x in raw]


def g(moment, a, b):
    return moment[(1 << a) ^ (1 << b)]


def defect(moment, a, b, c, d):
    return (
        g(moment, a, b) * g(moment, c, d)
        + g(moment, a, c) * g(moment, b, d)
        + g(moment, a, d) * g(moment, b, c)
        - moment[(1 << a) ^ (1 << b) ^ (1 << c) ^ (1 << d)]
    )


def normalized(moment, point):
    a, b, c, d = point
    denominator = 2 * g(moment, a, b) * g(moment, c, d)
    return None if denominator == 0 else defect(moment, *point) / denominator


def independent_fusion_review():
    """Separate graph seed and enumeration from the fusion author's checker."""
    rng = random.Random(71043)
    count = 0
    for n in (4, 5, 6):
        for _ in range(16):
            edge = [
                (a, b, rng.choice((F(0), F(1, 7), F(2, 5), F(3, 4))))
                for a, b in combinations(range(n), 2)
            ]
            t = next(s for a, b, s in edge if (a, b) == (0, 1))
            u = next(s for a, b, s in edge if (a, b) == (2, 3))
            moment = spin_moment(n, edge)
            wick = g(moment, 0, 2) * g(moment, 1, 3) + g(moment, 0, 3) * g(moment, 1, 2)
            covariance = wick - defect(moment, 0, 1, 2, 3)
            coefficient = (1 - t * t) * (1 - u * u) / ((1 + t * t) * (1 + u * u) + 4 * t * u)
            assert 0 <= covariance <= coefficient * wick
            count += 1
    rectangle_count = 0
    for r, big_r in ((1, 2), (2, 2), (2, 3)):
        perimeter = (
            [(0, k) for k in range(r + 1)]
            + [(k, r) for k in range(1, big_r + 1)]
            + [(big_r, k) for k in range(r - 1, -1, -1)]
            + [(k, 0) for k in range(big_r - 1, 0, -1)]
        )
        n = len(perimeter)
        tau = F(1, 3)
        edge = [(j, (j + 1) % n, tau) for j in range(n)]
        a, b, c, d = [perimeter.index(x) for x in ((0, 0), (0, r), (big_r, 0), (big_r, r))]
        moment = spin_moment(n, edge)
        q = defect(moment, a, b, c, d)
        wick = g(moment, a, c) * g(moment, b, d) + g(moment, a, d) * g(moment, b, c)
        x, y = tau ** r, tau ** big_r
        assert q / wick == 8 * x * x / (1 + 6 * x * x + x ** 4)
        assert q == 8 * x * x * y * y / (1 + x * x * y * y) ** 2
        rectangle_count += 1
    return {"seed": 71043, "finite_graph_count": count, "rectangle_count": rectangle_count}


def main():
    rng = random.Random(3407)
    harnack_count = 0
    normalized_count = 0
    star_lower_count = 0
    stronger_g_failure = None
    models = []
    for n in (3, 4, 5):
        for index in range(7):
            edge = [
                (a, b, rng.choice((F(0), F(1, 5), F(1, 3), F(1, 2), F(2, 3))))
                for a, b in combinations(range(n), 2)
            ]
            models.append((n, edge))
    for n, edge in models:
        moment = spin_moment(n, edge)
        for a, y, t in edge:
            for x, new in ((a, y), (y, a)):
                for b, c, d in product(range(n), repeat=3):
                    old_q = defect(moment, x, b, c, d)
                    new_q = defect(moment, new, b, c, d)
                    assert new_q >= t * old_q
                    assert old_q >= 2 * g(moment, x, b) * g(moment, x, c) * g(moment, x, d)
                    harnack_count += 1
                    star_lower_count += 1
                    old_p = normalized(moment, (x, b, c, d))
                    new_p = normalized(moment, (new, b, c, d))
                    if old_p is not None and new_p is not None:
                        assert new_p >= t * t * old_p
                        normalized_count += 1
                    if stronger_g_failure is None and new_q < g(moment, x, new) * old_q:
                        stronger_g_failure = {
                            "n": n,
                            "edge": [(u, v, str(s)) for u, v, s in edge],
                            "old_point": [x, b, c, d],
                            "new_point": [new, b, c, d],
                            "old_q": str(old_q),
                            "new_q": str(new_q),
                            "g_xy": str(g(moment, x, new)),
                        }

    chain = []
    for length in range(1, 7):
        t = F(1, 2)
        p = t * t
        n = length + 3
        moment = spin_moment(n, [(k, k + 1, t) for k in range(n - 1)])
        point = (0, 1, length + 1, length + 2)
        physical = normalized(moment, point)
        assert physical == p ** length
        # Independent Bernoulli edge supports on the central gap in each
        # source-plus-sourceless experiment; each pair edge is forced open.
        collision = F(0)
        overlap_first = F(0)
        overlap_second = F(0)
        for left in product((0, 1), repeat=length):
            wl = p ** sum(left) * (1 - p) ** (length - sum(left))
            a = 0
            while a < length and left[a]:
                a += 1
            for right in product((0, 1), repeat=length):
                wr = p ** sum(right) * (1 - p) ** (length - sum(right))
                b = 0
                while b < length and right[length - 1 - b]:
                    b += 1
                count = max(0, a + b - length + 1)
                collision += wl * wr * (count > 0)
                overlap_first += wl * wr * count
                overlap_second += wl * wr * count * count
        expected_collision = (1 + length * (1 - p)) * p ** length
        assert collision == expected_collision
        assert overlap_first == (length + 1) * p ** length
        assert overlap_second == p ** length * (
            length + 1 + 2 * sum((length + 1 - h) * p ** h for h in range(1, length + 1))
        )
        chain.append({"gap": length, "physical": str(physical), "augmented_collision": str(collision), "ratio": str(collision / physical)})

    # Four leaf star, then add the pair edges (0,1) and (2,3).
    star_edge = [(k, 4, F(1, 4)) for k in range(4)]
    old = spin_moment(5, star_edge)
    new = spin_moment(5, star_edge + [(0, 1, F(3, 4)), (2, 3, F(3, 4))])
    point = (0, 1, 2, 3)
    assert normalized(old, point) == 1
    assert defect(new, *point) >= defect(old, *point)
    assert normalized(new, point) < normalized(old, point)

    report = {
        "status": "PASS",
        "harnack_comparisons": harnack_count,
        "normalized_comparisons": normalized_count,
        "source_star_lower_comparisons": star_lower_count,
        "chain": chain,
        "normalized_monotonicity_counterexample": {
            "spoke_tanh": "1/4", "added_pair_tanh": "3/4",
            "old_q": str(defect(old, *point)), "new_q": str(defect(new, *point)),
            "old_p": str(normalized(old, point)), "new_p": str(normalized(new, point)),
        },
        "unproved_stronger_g_candidate_failure": stronger_g_failure,
        "independent_fusion_review": independent_fusion_review(),
        "scope": "Exact finite checks only; no critical estimate or scaling-limit theorem.",
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
