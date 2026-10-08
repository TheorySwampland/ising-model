"""Exact finite checks for the batch-12 accepted-domain note.

Run with uv run --offline python accepted_domain_check.py.
Only standard-library arithmetic is used. The model parameter is tanh(beta)=1/5.
The report is written next to this script. These checks do not replace the
finite FK proof and do not claim a critical scaling estimate.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import time


def parity_mask(edge_subset, edges):
    ans = 0
    while edge_subset:
        bit = edge_subset & -edge_subset
        i = bit.bit_length() - 1
        a, b = edges[i]
        ans ^= (1 << a) | (1 << b)
        edge_subset ^= bit
    return ans


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            return
        sub = (sub - 1) & mask


def graph_moment_table(n, edges):
    """All graph subsets, integer high-temperature numerators at t=1/5."""
    count = 1 << len(edges)
    parity = [parity_mask(s, edges) for s in range(count)]
    powers = [5 ** j for j in range(len(edges) + 1)]
    table = []
    for graph in range(count):
        m = graph.bit_count()
        numer = [0] * (1 << n)
        for sub in submasks(graph):
            numer[parity[sub]] += powers[m - sub.bit_count()]
        table.append(numer)
    return table


def hadamard(values):
    ans = list(values)
    stride = 1
    while stride < len(ans):
        for base in range(0, len(ans), 2 * stride):
            for i in range(base, base + stride):
                a, b = ans[i], ans[i + stride]
                ans[i], ans[i + stride] = a + b, a - b
        stride *= 2
    return ans


def check_all_five_vertex_graph_pairs():
    n = 5
    edges = list(combinations(range(n), 2))
    table = graph_moment_table(n, edges)
    pairs = [(1 << a) | (1 << b) for a, b in edges]
    even = [s for s in range(1 << n) if s.bit_count() % 2 == 0]
    result = {"graphs": len(table), "nested_graph_pairs": 0,
              "even_moment_inequalities": 0, "marginal_tv_inequalities": 0,
              "nontrivial_marginal_tv_cases": 0}
    max_tv_over_budget = F(0)
    for high, nh in enumerate(table):
        zh = nh[0]
        for low in submasks(high):
            nl, zl = table[low], table[low][0]
            difference = [nh[s] * zl - nl[s] * zh for s in range(1 << n)]
            pair_budget = sum(difference[p] for p in pairs)
            for support in even:
                local_budget = sum(difference[p] for p in pairs
                                   if p & support == p)
                assert 0 <= difference[support] <= local_budget
                result["even_moment_inequalities"] += 1
            absolute_spin_sum = sum(abs(a) for a in hadamard(difference))
            assert absolute_spin_sum <= (1 << n) * pair_budget
            if pair_budget:
                result["nontrivial_marginal_tv_cases"] += 1
                max_tv_over_budget = max(
                    max_tv_over_budget,
                    F(absolute_spin_sum, (1 << (n + 1)) * pair_budget))
            result["marginal_tv_inequalities"] += 1
            result["nested_graph_pairs"] += 1
    result["maximum_tv_over_pair_budget"] = str(max_tv_over_budget)
    return result


def all_domain_moments(n, edges, t=F(1, 5)):
    full = (1 << n) - 1
    data = {}
    edge_parity = [(1 << a) | (1 << b) for a, b in edges]
    for domain in range(1 << n):
        available = [i for i, parity in enumerate(edge_parity)
                     if parity & domain == parity]
        numer = [F(0)] * (1 << n)
        for chosen in range(1 << len(available)):
            parity = 0
            for j, i in enumerate(available):
                if chosen & (1 << j):
                    parity ^= edge_parity[i]
            numer[parity] += t ** chosen.bit_count()
        z = numer[0]
        data[domain] = (z, [a / z for a in numer])
    return data


def check_insertion_graph(n, edges):
    t = F(1, 5)
    data = all_domain_moments(n, edges, t)
    full = (1 << n) - 1
    neighbors = [0] * n
    for a, b in edges:
        neighbors[a] |= 1 << b
        neighbors[b] |= 1 << a
    local = {}
    local_count = 0
    for v in range(n):
        for domain in range(1 << n):
            if domain & (1 << v):
                continue
            neighborhood = neighbors[v] & domain
            s = sum((t ** b.bit_count()) * data[domain][1][b]
                    for b in submasks(neighborhood)
                    if b.bit_count() % 2 == 0)
            # Even subgraph polynomials cancel all single-edge cosh factors.
            assert s == data[domain | (1 << v)][0] / data[domain][0]
            local[v, domain] = s
            for deleted in submasks(domain):
                smaller = domain ^ deleted
                s_small = sum((t ** b.bit_count()) * data[smaller][1][b]
                              for b in submasks(neighborhood)
                              if b.bit_count() % 2 == 0)
                coefficient_budget = F(0)
                vertices = [a for a in range(n) if neighborhood & (1 << a)]
                for a, b in combinations(vertices, 2):
                    rest = neighborhood ^ (1 << a) ^ (1 << b)
                    coefficient = t * t * sum(
                        t ** c.bit_count() for c in submasks(rest)
                        if c.bit_count() % 2 == 0)
                    support = (1 << a) | (1 << b)
                    coefficient_budget += coefficient * (
                        data[domain][1][support] -
                        data[smaller][1][support])
                assert 0 <= s - s_small <= coefficient_budget
                local_count += 1
    telescoping_count = 0
    sharp_ratio_count = 0
    for k in range(1, full + 1):
        for l in submasks(full ^ k):
            if not l:
                continue
            ratio = F(1)
            domain = full
            for v in range(n):
                if not (k & (1 << v)):
                    continue
                domain ^= 1 << v
                before = local[v, domain]
                after = local[v, domain & ~l]
                ratio *= before / after
                assert before >= after >= 1
                sharp_ratio_count += 1
            expected = (data[full][0] * data[full ^ k ^ l][0] /
                        (data[full ^ k][0] * data[full ^ l][0]))
            assert ratio == expected
            telescoping_count += 1
    return {"vertices": n, "edges": len(edges),
            "insertion_pair_loss_inequalities": local_count,
            "ordered_pair_telescoping_identities": telescoping_count,
            "positive_exact_insertion_ratios": sharp_ratio_count}


def calibration():
    t = F(1, 5)
    a = t * t
    diamond = []
    for m in [F(0), F(1, 5), F(1, 2), F(3, 4)]:
        w = (1 + 2 * a * m + a * a) / (1 + a * m) ** 2
        loss = a * (1 - m * m) / (1 + a * m)
        diamond.append({"u_channel_tangent": str(m),
                        "W": str(w), "pair_deletion_loss": str(loss)})
    assert all(F(x["W"]) > F(y["W"])
               for x, y in zip(diamond, diamond[1:]))
    assert all(F(x["pair_deletion_loss"]) > F(y["pair_deletion_loss"])
               for x, y in zip(diamond, diamond[1:]))
    cycle = []
    for length in range(4, 65):
        # A single cycle has even-subgraph polynomial 1+t^length.
        w = 1 + t ** length
        assert w > 1
        cycle.append({"length": length, "W": str(w)})
    # The closed formula, not an exponential cycle enumeration, handles 4..64.
    return {"diamond_monotonicity": diamond,
            "long_cycle_formula_cases": len(cycle),
            "forest_identity": "W^2=(1-t^2)^(-number_of_KL_edges)",
            "cycle_formula": "W=1+t^length for separated nonempty singleton K,L"}


def main():
    start = time.monotonic()
    five = check_all_five_vertex_graph_pairs()
    graphs = {
        "star6": (7, [(0, i) for i in range(1, 7)]),
        "star6_neighbor_cycle": (
            7, [(0, i) for i in range(1, 7)] +
            [(i, i + 1) for i in range(1, 6)] + [(1, 6)]),
        "diamond": (4, [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        "cycle6": (6, [(i, (i + 1) % 6) for i in range(6)]),
    }
    insertion = {name: check_insertion_graph(n, edges)
                 for name, (n, edges) in graphs.items()}
    report = {
        "status": "PASS",
        "date": "2026-10-08",
        "model": "finite zero-field ferromagnetic Ising; tanh(beta)=1/5",
        "arithmetic": "integer and fractions.Fraction only for all assertions",
        "actor": "/root/accepted_geometry; author computational check",
        "five_vertex_nested_graph": five,
        "insertion": insertion,
        "calibration": calibration(),
        "scope": "Finite algebra and counterexample calibration only; no asymptotic or original-source four-point lower bound.",
        "elapsed_seconds": round(time.monotonic() - start, 3),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "output": str(output),
                      "elapsed_seconds": report["elapsed_seconds"],
                      "five_vertex_nested_graph": five}, ensure_ascii=False))


if __name__ == "__main__":
    main()
