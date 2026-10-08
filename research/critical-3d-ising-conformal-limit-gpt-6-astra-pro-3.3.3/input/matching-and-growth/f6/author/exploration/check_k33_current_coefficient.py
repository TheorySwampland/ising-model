"""One exact three-current coefficient probe, not an Ising graph sweep.

Fixed total multigraph: K_{3,3}, all nine edge multiplicities one.
This computes the coefficient of its monomial in normalized-current Z^3 U6
and in each fixed-matching residual 2 D Z^3 - U6 Z^3. A negative coefficient
would only obstruct coefficientwise domination, not the physical inequality.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json


def matchings(vertices):
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for j in vertices[1:]:
        rest = tuple(v for v in vertices if v not in (first, j))
        for tail in matchings(rest):
            yield tuple(sorted(((1 << first) | (1 << j),) + tail))


def labels(mask):
    return [i for i in range(6) if mask & (1 << i)]


def main():
    edges = [(i, j) for i in range(3) for j in range(3, 6)]
    partitions = Counter()
    invalid = 0
    for coloring in product(range(3), repeat=len(edges)):
        boundary = [0, 0, 0]
        for (i, j), color in zip(edges, coloring):
            boundary[color] ^= (1 << i) | (1 << j)
        if any(boundary[i] & boundary[j] for i in range(3) for j in range(i)):
            invalid += 1
            continue
        assert boundary[0] | boundary[1] | boundary[2] == 63
        partitions[tuple(sorted(x for x in boundary if x))] += 1
    A_total = partitions[(63,)]
    assert A_total % 3 == 0
    A = A_total // 3
    B = {}
    for partition, count in partitions.items():
        if len(partition) == 2:
            assert sorted(x.bit_count() for x in partition) == [2, 4]
            assert count % 6 == 0
            pair = next(x for x in partition if x.bit_count() == 2)
            B[pair] = count // 6
    all_matchings = tuple(matchings(tuple(range(6))))
    assert len(all_matchings) == len(set(all_matchings)) == 15
    C = {}
    for matching in all_matchings:
        assert partitions[matching] % 6 == 0
        C[matching] = partitions[matching] // 6
    R = A - sum(B.values()) + 2 * sum(C.values())
    references = []
    for reference in all_matchings:
        avoiding = [m for m in all_matchings if set(m).isdisjoint(reference)]
        assert len(avoiding) == 8
        D = sum(C[m] for m in avoiding)
        references.append({"reference_matching": [labels(x) for x in reference],
                           "fixed_boundary_pair_count": C[reference],
                           "avoidance_count": D,
                           "coefficient_2D_minus_U6": 2 * D - R})
    report = {
        "scope": "One fixed K3,3 total-current monomial; not a model sweep or proof of F6",
        "vertices": 6, "edges": edges, "edge_multiplicities": [1] * 9,
        "colorings_enumerated": 3 ** 9,
        "valid_disjoint_boundary_colorings": sum(partitions.values()),
        "invalid_overlapping_boundary_colorings": invalid,
        "all_source_one_current_coefficient_A": A,
        "sum_pair_four_source_coefficients_B": sum(B.values()),
        "sum_three_pair_coefficients_C": sum(C.values()),
        "sixth_cumulant_coefficient_R": R,
        "reference_matchings": references,
        "minimum_residual_coefficient": min(r["coefficient_2D_minus_U6"] for r in references),
        "interpretation": "The signs apply only to this total-current monomial. Neither positive nor negative coefficients settle the physical Ising fixed-matching inequality."
    }
    assert sum(partitions.values()) + invalid == 3 ** 9
    target = Path(__file__).with_name("k33-current-coefficient-report.json")
    target.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ("colorings_enumerated", "sixth_cumulant_coefficient_R", "minimum_residual_coefficient")}))


if __name__ == "__main__":
    main()
