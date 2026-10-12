"""Exact finite NN witness for GG: entrywise fourth deficit is not PSD.

Run with: uv run --no-project python code/check_gaussian_gram_ladder.py
The graph has six sites, seven NN edges, free boundary, zero field,
and tanh(beta) = 1/2. It is not the infinite critical cubic lattice.
No floating point arithmetic, Monte Carlo, or old checker is used.
"""

from fractions import Fraction
from itertools import combinations, product
import json


def main():
    sites = [(x, y, 0) for x in range(2) for y in range(3)]
    edges = [
        (i, j)
        for i, j in combinations(range(6), 2)
        if sum(abs(sites[i][k] - sites[j][k]) for k in range(3)) == 1
    ]
    pairs = list(combinations(range(3), 2))
    t = Fraction(1, 2)
    parity_sums = [Fraction(0) for _ in range(64)]
    parity_counts = [[0] * 8 for _ in range(64)]
    for selected in range(1 << len(edges)):
        source_mask = 0
        for j, (u, v) in enumerate(edges):
            if selected >> j & 1:
                source_mask ^= (1 << u) | (1 << v)
        degree = selected.bit_count()
        parity_counts[source_mask][degree] += 1
        parity_sums[source_mask] += t**degree
    partition_ht = parity_sums[0]

    def correlation(*labels):
        mask = 0
        for x in labels:
            mask ^= 1 << x
        return parity_sums[mask] / partition_ht

    # A second, independent finite expansion uses integer Gibbs weights:
    # exp(2 beta) = 3, so multiply by 3 for every agreeing NN edge.
    spin_sums = [0] * 64
    partition_spin = 0
    for spins in product((-1, 1), repeat=6):
        weight = 3 ** sum(spins[u] == spins[v] for u, v in edges)
        partition_spin += weight
        for mask in range(64):
            monomial = 1
            for i in range(6):
                if mask >> i & 1:
                    monomial *= spins[i]
            spin_sums[mask] += weight * monomial
    assert all(
        parity_sums[m] / partition_ht == Fraction(spin_sums[m], partition_spin)
        for m in range(64)
    )

    c = [[correlation(u, x + 3) for x in range(3)] for u in range(3)]
    gram = []
    gaussian = []
    deficit = []
    four = []
    for u, v in pairs:
        row_k, row_g, row_d, row_f = [], [], [], []
        for x, y in pairs:
            f = correlation(u, v, x + 3, y + 3)
            k = f - correlation(u, v) * correlation(x + 3, y + 3)
            g = c[u][x] * c[v][y] + c[u][y] * c[v][x]
            row_k.append(k)
            row_g.append(g)
            row_d.append(g - k)
            row_f.append(f)
        gram.append(row_k)
        gaussian.append(row_g)
        deficit.append(row_d)
        four.append(row_f)
    witness = [1, -3, 1]
    quadratic = sum(
        witness[i] * deficit[i][j] * witness[j]
        for i in range(3)
        for j in range(3)
    )
    assert all(x >= 0 for row in deficit for x in row)
    assert quadratic == Fraction(-400, 5329)

    def matrix_text(matrix):
        return [[str(x) for x in row] for row in matrix]

    output = {
        "scope": "six-spin finite free NN ladder; no critical infinite-volume claim",
        "tanh_beta": str(t),
        "sites": sites,
        "edges": edges,
        "reflection": "(x,y,z) -> (1-x,y,z)",
        "source_pairs": pairs,
        "ht_configurations": 1 << len(edges),
        "spin_configurations": 64,
        "ht_partition_polynomial_counts": parity_counts[0],
        "ht_partition_at_t": str(partition_ht),
        "integer_spin_partition": partition_spin,
        "all_64_parity_correlations_agree": True,
        "single_spin_reflection_matrix": matrix_text(c),
        "within_left_correlations": [str(correlation(*e)) for e in pairs],
        "four_spin_reflection_matrix": matrix_text(four),
        "actual_pair_gram": matrix_text(gram),
        "gaussian_pair_gram": matrix_text(gaussian),
        "fourth_deficit_matrix": matrix_text(deficit),
        "negative_witness": witness,
        "witness_quadratic_form": str(quadratic),
    }
    print(json.dumps(output, indent=2) + "\n", end="")


if __name__ == "__main__":
    main()
