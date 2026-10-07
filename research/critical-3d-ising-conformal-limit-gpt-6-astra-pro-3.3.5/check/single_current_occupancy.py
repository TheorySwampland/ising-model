#!/usr/bin/env python3
"""Exact finite-graph checks of true single-current occupancy inequalities.

Run with uv run python .../check/single_current_occupancy.py.
At K=log 2, the aggregated current edge weights are rational:
  n=0: 1; even n>0: 1/4; odd n: 3/4.
Multiplying each edge weight by 4 gives an integer 3-state enumeration.
There is no multiplicity cutoff and no Monte Carlo error.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def ratio(q):
    return str(q.numerator) + "/" + str(q.denominator)


def enumerate_graph(name, vertices, edges, sources):
    m = len(edges)
    source_mask = sum(1 << v for v in sources)
    z = defaultdict(int)
    support_source = defaultdict(int)
    support_empty = defaultdict(int)
    for states in product(range(3), repeat=m):
        parity = 0
        support = 0
        weight = 1
        for i, (state, (u, v)) in enumerate(zip(states, edges)):
            weight *= (4, 1, 3)[state]
            if state:
                support |= 1 << i
            if state == 2:
                parity ^= (1 << u) | (1 << v)
        z[parity] += weight
        if parity == source_mask:
            support_source[support] += weight
        if parity == 0:
            support_empty[support] += weight
    za, z0 = z[source_mask], z[0]
    assert za and z0

    def component(support, root):
        mask = 1 << root
        while True:
            nxt = mask
            for i, (u, v) in enumerate(edges):
                if (support >> i) & 1 and mask & ((1 << u) | (1 << v)):
                    nxt |= (1 << u) | (1 << v)
            if nxt == mask:
                return mask
            mask = nxt

    clusters = {s: component(s, sources[0]) for s in support_source}
    assert all((mask >> sources[1]) & 1 for mask in clusters.values())
    h = [F(sum(w for s, w in support_source.items() if clusters[s] >> u & 1), za)
         for u in range(vertices)]
    open0 = [F(sum(w for s, w in support_empty.items() if s >> i & 1), z0)
             for i in range(m)]
    opena = [F(sum(w for s, w in support_source.items() if s >> i & 1), za)
             for i in range(m)]

    # Endpoint-local finite-energy comparison and sharp edge-response formula.
    edge_checks = []
    for i, (u, v) in enumerate(edges):
        assert h[u] >= F(1, 5) * h[v]
        assert h[v] >= F(1, 5) * h[u]
        de = (opena[i] - open0[i]) / (1 - open0[i])
        za_del = sum(w for s, w in support_source.items() if not s >> i & 1)
        z0_del = sum(w for s, w in support_empty.items() if not s >> i & 1)
        deletion = 1 - F(za_del * z0, z0_del * za)
        guv = F(z[(1 << u) | (1 << v)], z0)
        four = F(z[source_mask ^ ((1 << u) | (1 << v))], z0)
        gab = F(za, z0)
        physical = F(3, 4) / (F(5, 4) - F(3, 4) * guv) * (four / gab - guv)
        assert de == deletion == physical
        source_edge = F(sum(w for s, w in support_source.items()
                            if s >> i & 1 and clusters[s] >> u & 1), za)
        assert 0 <= de <= source_edge <= min(h[u], h[v])
        edge_checks.append({"edge": [u, v], "response": ratio(de),
                            "source_edge_open": ratio(source_edge),
                            "endpoint_min": ratio(min(h[u], h[v]))})

    # Every nonempty set disjoint from the two sources, with no size cutoff.
    nonsources = [u for u in range(vertices) if u not in sources]
    vertex_checks = 0
    tight_vertex_checks = 0
    min_vertex_slack = None
    for keep in product((0, 1), repeat=len(nonsources)):
        d = sum((1 << u) for take, u in zip(keep, nonsources) if take)
        if not d:
            continue
        incident = sum(1 << i for i, (u, v) in enumerate(edges)
                       if d & ((1 << u) | (1 << v)))
        za_del = sum(w for s, w in support_source.items() if not s & incident)
        z0_del = sum(w for s, w in support_empty.items() if not s & incident)
        response = 1 - F(za_del * z0, z0_del * za)
        hit = F(sum(w for s, w in support_source.items() if clusters[s] & d), za)
        assert 0 <= response <= hit <= 1
        slack = hit - response
        min_vertex_slack = slack if min_vertex_slack is None else min(min_vertex_slack, slack)
        vertex_checks += 1
        tight_vertex_checks += int(slack == 0)

    return {"name": name, "vertices": vertices, "edges": m,
            "aggregated_states": 3 ** m, "source_pair": list(sources),
            "G_ab": ratio(F(za, z0)), "h": list(map(ratio, h)),
            "edge_checks": edge_checks, "vertex_sets_checked": vertex_checks,
            "vertex_set_equalities": tight_vertex_checks,
            "minimum_vertex_slack": ratio(min_vertex_slack)}


def main():
    cube_edges = [(u, u ^ (1 << j)) for u in range(8) for j in range(3)
                  if u < (u ^ (1 << j))]
    graphs = [
        ("triangle", 3, [(0, 1), (1, 2), (2, 0)], (0, 1)),
        ("square_with_diagonal", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], (0, 2)),
        ("pendant_tree", 6, [(0, 1), (1, 2), (1, 3), (3, 4), (4, 5)], (0, 2)),
        ("cube", 8, cube_edges, (0, 7)),
    ]
    records = [enumerate_graph(*graph) for graph in graphs]
    # Fixed K=log 2 has p=1/5, q=9/25, h/A=(5/9)^m.
    pendant = []
    for m in range(1, 11):
        single, augmented = F(1, 5) ** m, F(9, 25) ** m
        assert single / augmented == F(5, 9) ** m
        pendant.append({"m": m, "h": ratio(single), "A": ratio(augmented),
                        "h_over_A": ratio(single / augmented)})
    report = {"status": "passed", "coupling": "K=log(2)",
              "method": "exact aggregation of even-positive/odd/zero multiplicities",
              "graphs": records, "pendant_branch": pendant,
              "limitations": "Finite checks support algebra; they do not prove a critical Z3 occupancy scale."}
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "passed", "graphs": len(records),
                      "edge_checks": sum(len(r['edge_checks']) for r in records),
                      "vertex_sets_checked": sum(r['vertex_sets_checked'] for r in records),
                      "report": str(output)}))


if __name__ == "__main__":
    main()
