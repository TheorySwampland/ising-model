"""Exact finite calibration of the batch-14 simultaneous parity stopping law.

This enumerates complete high-temperature parity fields and exact independent
even-support decorations, not truncated integer currents. The theorem is proved
in the manuscript; none of these finite checks supplies a critical lower bound.
Run with: uv run python <this-file>
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
import json


def components(n, edges, mask):
    p = list(range(n))

    def root(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    for j, (u, v) in enumerate(edges):
        if mask >> j & 1:
            p[root(v)] = root(u)
    return tuple(root(x) for x in range(n))


def boundary(edges, mask):
    ans = 0
    for j, (u, v) in enumerate(edges):
        if mask >> j & 1:
            ans ^= (1 << u) ^ (1 << v)
    return ans


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            return
        sub = (sub - 1) & mask


def stop(n, edges, marks, z1, z2):
    a, b, c, d = marks
    q1 = (1 << a) ^ (1 << b)
    q2 = (1 << c) ^ (1 << d)
    f = 0
    while q1 | q2:
        v = ((q1 | q2) & -(q1 | q2)).bit_length() - 1
        candidates = [j for j, e in enumerate(edges) if v in e and not f >> j & 1]
        assert candidates
        j = candidates[0]
        f |= 1 << j
        u, v = edges[j]
        bit_boundary = (1 << u) ^ (1 << v)
        if z1 >> j & 1:
            q1 ^= bit_boundary
        if z2 >> j & 1:
            q2 ^= bit_boundary
    r1, r2 = z1 & f, z2 & f
    assert boundary(edges, z1 & ~f) == 0
    assert boundary(edges, z2 & ~f) == 0
    core_comp = components(n, edges, r1 | r2)
    assert core_comp[a] == core_comp[b]
    assert core_comp[c] == core_comp[d]
    marked_roots = {core_comp[x] for x in marks}
    assert len(marked_roots) <= 2
    core = {x for x in range(n) if core_comp[x] in marked_roots}
    for j, (u, v) in enumerate(edges):
        if (r1 | r2) >> j & 1:
            assert core_comp[u] in marked_roots
        if f >> j & 1:
            assert u in core or v in core
    return f, r1, r2


def graph_parities(edges):
    by_boundary = defaultdict(list)
    for z in range(1 << len(edges)):
        by_boundary[boundary(edges, z)].append(z)
    return by_boundary


def exhaustive_fibers():
    all_edges = list(combinations(range(4), 2))
    counts = dict(graphs=0, physical_tuples=0, parity_pair_records=0,
                  stopping_atoms=0, empty_query_atoms=0)
    for environment in range(1 << len(all_edges)):
        edges = [e for j, e in enumerate(all_edges) if environment >> j & 1]
        m = len(edges)
        full = (1 << m) - 1
        parities = graph_parities(edges)
        vacuum_cache = {}
        counts["graphs"] += 1
        for marks in product(range(4), repeat=4):
            a, b, c, d = marks
            left = parities[(1 << a) ^ (1 << b)]
            right = parities[(1 << c) ^ (1 << d)]
            if not left or not right:
                continue
            counts["physical_tuples"] += 1
            mass, cardinality = defaultdict(int), defaultdict(int)
            for z1, z2 in product(left, right):
                record = stop(4, edges, marks, z1, z2)
                mass[record] += 3 ** (2 * m - z1.bit_count() - z2.bit_count())
                cardinality[record] += 1
                counts["parity_pair_records"] += 1
            for (f, r1, r2), value in mass.items():
                h = full ^ f
                if h not in vacuum_cache:
                    vac = [z for z in submasks(h) if boundary(edges, z) == 0]
                    mh = h.bit_count()
                    scaled_z = sum(3 ** (mh - z.bit_count()) for z in vac)
                    vacuum_cache[h] = len(vac), scaled_z
                nv, zh = vacuum_cache[h]
                assert cardinality[(f, r1, r2)] == nv * nv
                expected = zh * zh * 3 ** (2 * f.bit_count() - r1.bit_count() - r2.bit_count())
                assert value == expected
                counts["stopping_atoms"] += 1
                counts["empty_query_atoms"] += (f == 0)
    return counts


def bernoulli_masks(mask, p=Q(1, 9)):
    total = mask.bit_count()
    for z in submasks(mask):
        k = z.bit_count()
        yield z, p ** k * (1 - p) ** (total - k)


def parity_weight(z):
    return Q(1, 3 ** z.bit_count())


def spin_data(n, edges, weights):
    den = Q(0)
    second = fourth = Q(0)
    covariance = [[Q(0) for _ in range(n)] for _ in range(n)]
    for spins in product((-1, 1), repeat=n):
        weight = Q(1)
        for u, v in edges:
            weight *= 1 + Q(1, 3) * spins[u] * spins[v]
        x = sum(weights[i] * spins[i] for i in range(n))
        den += weight
        second += weight * x * x
        fourth += weight * x ** 4
        for i, j in product(range(n), repeat=2):
            covariance[i][j] += weight * spins[i] * spins[j]
    variance = second / den
    deficit = (3 * variance * variance - fourth / den) / (2 * variance * variance)
    return variance, deficit, [[x / den for x in row] for row in covariance]


def vacuum_distribution(n, edges, h):
    parities = [z for z in submasks(h) if boundary(edges, z) == 0]
    z0 = sum((parity_weight(z) for z in parities), Q(0))
    distribution = defaultdict(Q)
    for z1, z2 in product(parities, repeat=2):
        base = z1 | z2
        weight = parity_weight(z1) * parity_weight(z2) / (z0 * z0)
        for padding, probability in bernoulli_masks(h & ~base):
            distribution[components(n, edges, base | padding)] += weight * probability
    assert sum(distribution.values()) == 1
    return z0, distribution


def solve(matrix, vector):
    size = len(vector)
    augmented = [list(matrix[i]) + [vector[i]] for i in range(size)]
    for col in range(size):
        pivot = next(i for i in range(col, size) if augmented[i][col])
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        scale = augmented[col][col]
        augmented[col] = [x / scale for x in augmented[col]]
        for i in range(size):
            if i != col:
                scale = augmented[i][col]
                augmented[i] = [x - scale * y for x, y in zip(augmented[i], augmented[col])]
    return [row[-1] for row in augmented]


def check_ports(n, edges, covariance, distribution, weights):
    cases = 0
    for labels in product((0, 1, 2), repeat=n):
        a0 = [i for i in range(n) if labels[i] == 1]
        b0 = [i for i in range(n) if labels[i] == 2]
        if not a0 or not b0:
            continue
        qa = []
        matrix = [[covariance[i][j] for j in a0] for i in a0]
        for t in b0:
            vector = [covariance[i][t] for i in a0]
            coeff = solve(matrix, vector)
            qa.append(sum((x * y for x, y in zip(vector, coeff)), Q(0)))
        qg = sum((weights[t] * q for t, q in zip(b0, qa)), Q(0))
        sg = sum((weights[t] * covariance[s][t] ** 2 for s in a0 for t in b0), Q(0))
        # Weighted Schur bounds Lambda_g from above; using this larger value
        # gives an exact rational, deliberately weaker certificate.
        schur = max(sum((weights[u] * covariance[t][u] for u in b0), Q(0)) for t in b0)
        mu = em2 = hit = Q(0)
        for comp, probability in distribution.items():
            roots = {comp[s] for s in a0}
            mass = sum(weights[t] for t in b0 if comp[t] in roots)
            mu += probability * mass
            em2 += probability * mass * mass
            hit += probability * (mass > 0)
        assert qg <= mu <= sg
        assert em2 <= sg * mu + 2 * schur * sg
        if sg:
            assert qg * qg / (sg * (qg + 2 * schur)) <= hit
        else:
            assert qg == mu == hit == 0
        assert max(covariance[s][t] ** 2 for s in a0 for t in b0) <= hit
        cases += 1
    return cases


def physical_calibration(n, edges, weights, name):
    m = len(edges)
    full = (1 << m) - 1
    parities = graph_parities(edges)
    variance, spin_deficit, covariance = spin_data(n, edges, weights)
    vacuum_cache = {h: vacuum_distribution(n, edges, h) for h in range(1 << m)}
    z0 = vacuum_cache[full][0]
    normalizer = variance * variance * z0 * z0
    raw_total = raw_hit = kernel_hit = Q(0)
    parity_pairs = atoms = padding_branches = 0
    for marks in product(range(n), repeat=4):
        a, b, c, d = marks
        source_weight = weights[a] * weights[b] * weights[c] * weights[d]
        atom_mass, atom_hit = defaultdict(Q), defaultdict(Q)
        for z1, z2 in product(parities[(1 << a) ^ (1 << b)],
                              parities[(1 << c) ^ (1 << d)]):
            record = stop(n, edges, marks, z1, z2)
            raw_weight = source_weight * parity_weight(z1) * parity_weight(z2)
            raw_total += raw_weight
            atom_mass[record] += raw_weight
            conditional_hit = Q(0)
            for padding, probability in bernoulli_masks(full & ~(z1 | z2)):
                comp = components(n, edges, z1 | z2 | padding)
                conditional_hit += probability * (comp[a] == comp[c])
            atom_hit[record] += raw_weight * conditional_hit
            raw_hit += raw_weight * conditional_hit
            parity_pairs += 1
        for (f, r1, r2), mass in atom_mass.items():
            h = full ^ f
            zh, residual_distribution = vacuum_cache[h]
            expected_mass = source_weight * parity_weight(r1) * parity_weight(r2) * zh * zh
            assert expected_mass == mass
            conditional_hit = Q(0)
            for padding, probability in bernoulli_masks(f & ~(r1 | r2)):
                comp_b = components(n, edges, r1 | r2 | padding)
                tminus = {i for i in range(n) if comp_b[i] == comp_b[a]}
                tplus = {i for i in range(n) if comp_b[i] == comp_b[c]}
                if tminus & tplus:
                    local_hit = Q(1)
                else:
                    local_hit = Q(0)
                    for comp_h, probability_h in residual_distribution.items():
                        roots_minus = {comp_h[i] for i in tminus}
                        roots_plus = {comp_h[i] for i in tplus}
                        local_hit += probability_h * bool(roots_minus & roots_plus)
                conditional_hit += probability * local_hit
                padding_branches += 1
            assert mass * conditional_hit == atom_hit[(f, r1, r2)]
            kernel_hit += mass * conditional_hit
            atoms += 1
    assert raw_total == normalizer
    assert raw_hit == kernel_hit
    assert raw_hit / normalizer == spin_deficit
    port_cases = check_ports(n, edges, covariance, vacuum_cache[full][1], weights)
    return dict(name=name, vertices=n, edges=len(edges), source_weights=weights,
                variance=str(variance), physical_delta=str(spin_deficit),
                parity_pairs=parity_pairs, stopping_atoms=atoms,
                queried_padding_branches=padding_branches, port_cases=port_cases)


def main():
    fibers = exhaustive_fibers()
    examples = [
        physical_calibration(3, [(0, 1), (0, 2), (1, 2)], [1, 2, 3], "triangle"),
        physical_calibration(4, [(0, 1), (1, 2), (2, 3)], [1, 2, 3, 4], "path4"),
        physical_calibration(4, [(0, 1), (0, 3), (1, 2), (2, 3)], [1, 2, 3, 4], "cycle4"),
    ]
    # Positive-probability failure of separate stopping on the triangle:
    edges = [(0, 1), (0, 2), (1, 2)]
    marks = (0, 1, 2, 2)
    assert boundary(edges, 1) == 3 and boundary(edges, 7) == 0
    assert boundary(edges, 7 & ~1) == 3
    shared = stop(3, edges, marks, 1, 7)
    assert shared[0] == 7
    # The same missing source is realizable on an induced cubic plaquette.
    square_edges = [(0, 1), (0, 3), (1, 2), (2, 3)]
    embedding = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
    actual_edges = [(i, j) for i, j in combinations(range(4), 2)
                    if sum(abs(x - y) for x, y in zip(embedding[i], embedding[j])) == 1]
    assert actual_edges == square_edges
    assert boundary(square_edges, 15) == 0
    assert boundary(square_edges, 15 & ~1) == 3
    shared_square = stop(4, square_edges, marks, 1, 15)
    assert shared_square[0] == 15
    print(json.dumps(dict(status="PASS", parameter="tanh J = 1/3, padding p = 1/9",
                          exhaustive_fibers=fibers, physical_examples=examples,
                          separate_stopping_triangle=dict(shared_queries=3,
                                                         naive_residual_boundary=[0, 1]),
                          separate_stopping_cubic_plaquette=dict(shared_queries=4,
                                                               naive_residual_boundary=[0, 1],
                                                               induced_embedding=embedding),
                          scope="Exact finite parity/support sums; no integer-current truncation and no critical estimate."),
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
