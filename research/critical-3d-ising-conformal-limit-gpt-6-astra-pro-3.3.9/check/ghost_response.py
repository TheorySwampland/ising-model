"""Exact calibration of the new single-current ghost/deletion formula.

All integer counts are summed, not truncated: each edge is represented by
0 / odd / positive-even with weights 1, sinh J, cosh J - 1.
Direct spin sums are an independent computation. Only 1 and 2 dimers are
used, to cover repeated marks and marks in different physical components.
Run with: uv run check/ghost_response.py
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

ASSERTION_COUNT = 0


def equal(left, right):
    global ASSERTION_COUNT
    assert left == right, (left, right)
    ASSERTION_COUNT += 1


def require(value):
    global ASSERTION_COUNT
    assert value
    ASSERTION_COUNT += 1


def component(root, support, edges):
    seen = 1 << root
    while True:
        enlarged = seen
        for index, (u, v, _) in enumerate(edges):
            if support & (1 << index) and seen & ((1 << u) | (1 << v)):
                enlarged |= (1 << u) | (1 << v)
        if enlarged == seen:
            return seen
        seen = enlarged


def current_group(edges):
    grouped = defaultdict(lambda: defaultdict(F))
    choices = []
    for _, _, exponential in edges:
        inverse = 1 / exponential
        choices.append((F(1), (exponential - inverse) / 2,
                        (exponential + inverse) / 2 - 1))
    for record in product(range(3), repeat=len(edges)):
        source = support = 0
        weight = F(1)
        for index, (state, (u, v, _)) in enumerate(zip(record, edges)):
            weight *= choices[index][state]
            if state:
                support |= 1 << index
            if state == 1:
                source ^= (1 << u) | (1 << v)
        if weight:
            grouped[source][support] += weight
    return {source: tuple(values.items()) for source, values in grouped.items()}


def total(record):
    return sum((weight for _, weight in record), F(0))


def run_dimers(count):
    before = ASSERTION_COUNT
    size = 2 * count
    ghost = size
    full_mask = (1 << size) - 1
    j_exp, h_exp = F(2), F(3, 2)
    physical = [(2 * i, 2 * i + 1, j_exp) for i in range(count)]
    augmented = physical + [(i, ghost, h_exp) for i in range(size)]

    @lru_cache(None)
    def spin(mask, field_exp):
        vertices = [i for i in range(size) if mask & (1 << i)]
        partition = F(0)
        first = [F(0) for _ in range(size)]
        pair = [[F(0) for _ in range(size)] for _ in range(size)]
        second = fourth = F(0)
        for signs in product((-1, 1), repeat=len(vertices)):
            sigma = dict(zip(vertices, signs))
            value = sum(signs)
            weight = field_exp ** value
            for u, v, coupling_exp in physical:
                if u in sigma and v in sigma:
                    weight *= coupling_exp ** (sigma[u] * sigma[v])
            partition += weight
            second += weight * value**2
            fourth += weight * value**4
            for u in vertices:
                first[u] += weight * sigma[u]
                for v in vertices:
                    pair[u][v] += weight * sigma[u] * sigma[v]
        return {
            "partition": partition,
            "mean": tuple(x / partition for x in first),
            "pair": tuple(tuple(x / partition for x in row) for row in pair),
            "second": second / partition,
            "fourth": fourth / partition,
        }

    @lru_cache(None)
    def deleted(mask):
        zero, field = spin(mask, F(1)), spin(mask, h_exp)
        return field["partition"] / zero["partition"], zero["second"]

    zero_spin, field_spin = spin(full_mask, F(1)), spin(full_mask, h_exp)
    L, V = deleted(full_mask)
    raw, mean = field_spin["second"], sum(field_spin["mean"])
    covariance = raw - mean**2
    D = 3 * V**2 - zero_spin["fourth"]
    zero_group = current_group(physical)
    field_group = current_group(augmented)
    Z0, Zh = total(zero_group[0]), total(field_group[0])
    equal(Zh / Z0, L)
    equal(Z0 * 2**size, zero_spin["partition"])
    equal(Zh * 2**size, field_spin["partition"])

    single_mass = full_mass = alt_mass = no_mass = F(0)
    zero_deletion_numerator = F(0)
    crossing_pair = None
    for x, y in product(range(size), repeat=2):
        source = (1 << x) ^ (1 << y)
        field_record = field_group.get(source, ())
        Zxy = total(field_record)
        equal(Zxy / Zh, field_spin["pair"][x][y])
        require(Zxy > 0)
        no_weight = sum(
            (weight for support, weight in field_record
             if not component(x, support, augmented) & (1 << ghost)), F(0)
        )
        no_mass += no_weight / Zh
        single_mass += (Zxy - no_weight) / Zh

        both_weight = additional_weight = F(0)
        for support, weight in field_record:
            single_connected = bool(component(x, support, augmented) & (1 << ghost))
            for vacuum_support, vacuum_weight in field_group[0]:
                if component(x, support | vacuum_support, augmented) & (1 << ghost):
                    term = weight * vacuum_weight
                    both_weight += term
                    if not single_connected:
                        additional_weight += term
        pair_full = both_weight / Zh**2
        equal(pair_full, field_spin["mean"][x] * field_spin["mean"][y])
        full_mass += pair_full
        alt_mass += additional_weight / Zh**2

        zero_record = zero_group.get(source, ())
        Zxy0 = total(zero_record)
        equal(Zxy0 / Z0, zero_spin["pair"][x][y])
        rhs = F(0)
        for support, weight in zero_record:
            marked = component(x, support, physical)
            residual_L, residual_V = deleted(full_mask & ~marked)
            rhs += weight * residual_L / (Z0 * L)
            zero_deletion_numerator += weight * (V - residual_V) / Z0
        equal(no_weight / Zh, rhs)
        if x // 2 != y // 2:
            equal(Zxy0, F(0))
            equal(no_weight, F(0))
            crossing_pair = (x, y)

    boundary_loss = V - no_mass
    equal(full_mass, mean**2)
    equal(full_mass, single_mass + alt_mass)
    equal(single_mass, raw - V + boundary_loss)
    equal(V - covariance, boundary_loss + alt_mass)
    require(F(0) <= raw - V <= single_mass <= mean**2)
    require(boundary_loss >= 0 and alt_mass >= 0)

    r, c, v = F(3, 5), F(4, 5), F(16, 5)
    ell, cosh_h = F(23, 18), F(13, 12)
    S1 = (v + 2 * c * (cosh_h - 1)) / ell
    equal(V, count * v)
    equal(D / V**2, F(7, 4 * count))
    equal(no_mass, count * S1)
    a1 = zero_deletion_numerator / V**2
    equal(a1, F(27, 32 * count))
    require(a1 <= D / (2 * V**2))

    if count == 1:
        equal(L, F(23, 18))
        equal(mean, F(26, 23))
        equal(raw, F(388, 115))
        equal(covariance, F(5544, 2645))
        equal(single_mass, F(88, 115))
        equal(boundary_loss, F(68, 115))
        equal(alt_mass, F(1356, 2645))
        equal(V - covariance, F(584, 529))

    return {
        "dimer_count": count,
        "assertion_count": ASSERTION_COUNT - before,
        "all_integer_counts_summed": True,
        "exp_J": str(j_exp),
        "exp_h": str(h_exp),
        "V": str(V),
        "normalized_fourth_deficit": str(D / V**2),
        "L": str(L),
        "mean": str(mean),
        "raw_second_moment": str(raw),
        "variance_in_field": str(covariance),
        "first_current_attachment_mass": str(single_mass),
        "raw_second_growth": str(raw - V),
        "first_current_pressure_loss": str(boundary_loss),
        "additional_union_attachment_mass": str(alt_mass),
        "single_cluster_variance_loss": str(a1),
        "cross_component_pair_checked": crossing_pair,
    }


def main():
    results = [run_dimers(1), run_dimers(2)]
    record = {
        "status": "PASS",
        "scope": "Exact finite integer-current and spin sums; no critical-scale claim.",
        "assertion_count": ASSERTION_COUNT,
        "case": results,
        "curie_weiss_limit": "Analytic proof only, in work/ghost-response.md Section 7.",
    }
    destination = Path(__file__).resolve().parents[1] / "output" / "ghost-response-check.json"
    destination.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "PASS", "assertion_count": ASSERTION_COUNT,
                      "output": str(destination)}))


if __name__ == "__main__":
    main()

