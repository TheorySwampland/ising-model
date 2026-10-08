"""Exact finite checks for accepted-depth-response AG3--AG28.

No integer-current cutoff and no critical simulation.  Product Bernoulli
fibers are the exact support kernels after fixing the two parities.
The four-vertex enumeration also includes forced graphs not realized by
the particular two-source parity constraints.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib
import json


def component(n, edges, root):
    seen = {root}
    while True:
        old = len(seen)
        for x, y in edges:
            if x in seen or y in seen:
                seen.add(x)
                seen.add(y)
        if len(seen) == old:
            return frozenset(seen)


def components(n, edges):
    left = set(range(n))
    ans = []
    while left:
        c = component(n, edges, min(left))
        ans.append(c)
        left -= c
    return ans


def bit_subsets(k):
    for mask in range(1 << k):
        yield tuple(i for i in range(k) if mask >> i & 1)


def partitions(xs):
    """Each set partition once, with canonical block order."""
    if not xs:
        yield []
        return
    x, *tail = xs
    for p in partitions(tail):
        yield [(x,)] + p
        for j in range(len(p)):
            yield p[:j] + [(x,) + p[j]] + p[j + 1:]


def root_tree_gates(n, full_edges, forced, eta):
    cs = components(n, forced)
    vertex_id = {v: i for i, c in enumerate(cs) for v in c}
    root = vertex_id[0]
    gates = {}
    for x, y in full_edges:
        u, v = vertex_id[x], vertex_id[y]
        if u == v:
            continue
        key = tuple(sorted((u, v)))
        gates[key] = gates.get(key, 0) + 1
    links = tuple(gates)
    ans = []
    for ix in bit_subsets(len(links)):
        tree = [links[i] for i in ix]
        verts = {root}
        for e in tree:
            verts.update(e)
        reached = component(len(cs), tree, root)
        if reached != verts or len(tree) != len(verts) - 1:
            continue
        probability = F(1)
        originals = set()
        for u in verts:
            originals.update(cs[u])
        for e in tree:
            probability *= 1 - (1 - eta) ** gates[e]
        ans.append((frozenset(originals), probability, len(tree)))
    return cs, ans


def four_vertex():
    n = 4
    ambient = list(combinations(range(n), 2))
    eta = F(1, 2)
    # Cross-edge support probability p=1/3 gives exp(alpha)=5/4.
    aratio = F(5, 4)
    counts = {
        "connected_internal_graphs": 0,
        "graph_forced_pairs": 0,
        "positive_thinning_states": 0,
        "jensen_comparisons": 0,
        "harris_partition_comparisons": 0,
        "root_gate_trees": 0,
        "gate_capture_comparisons": 0,
        "root_tree_exponential_comparisons": 0,
        "optimized_tree_exponential_comparisons": 0,
    }
    strict_harris = 0
    strict_jensen = 0
    for edge_ix in bit_subsets(len(ambient)):
        es = [ambient[i] for i in edge_ix]
        if len(component(n, es, 0)) != n:
            continue
        counts["connected_internal_graphs"] += 1
        for force_ix in bit_subsets(len(es)):
            forced = [es[i] for i in force_ix]
            force_set = set(forced)
            free = [e for e in es if e not in force_set]
            counts["graph_forced_pairs"] += 1
            law = {}
            for chosen in bit_subsets(len(free)):
                keep = forced + [free[i] for i in chosen]
                prob = eta ** len(chosen) * (1 - eta) ** (len(free) - len(chosen))
                c = component(n, keep, 0)
                law[c] = law.get(c, F(0)) + prob
                counts["positive_thinning_states"] += 1
            assert sum(law.values()) == 1
            cs, trees = root_tree_gates(n, es, forced, eta)
            counts["root_gate_trees"] += len(trees)
            for verts, prob, _ in trees:
                capture = sum((q for c, q in law.items() if verts <= c), F(0))
                assert prob <= capture
                counts["gate_capture_comparisons"] += 1
            for port_ix in bit_subsets(n):
                ports = frozenset(port_ix)
                r_eta = sum((q * aratio ** len(ports & c) for c, q in law.items()), F(0))
                mean_count = sum((q * len(ports & c) for c, q in law.items()), F(0))
                # Jensen, with rational exponent eliminated by an exact power.
                left = aratio ** mean_count.numerator
                right = r_eta ** mean_count.denominator
                assert left <= right
                strict_jensen += left < right
                counts["jensen_comparisons"] += 1
                active = [i for i, c in enumerate(cs) if c & ports]
                for part in partitions(active):
                    product = F(1)
                    for block in part:
                        vertices = frozenset().union(*(cs[i] for i in block))
                        capture = sum((q for c, q in law.items() if vertices <= c), F(0))
                        weight = len(vertices & ports)
                        product *= 1 + capture * (aratio ** weight - 1)
                    assert product <= r_eta
                    strict_harris += product < r_eta
                    counts["harris_partition_comparisons"] += 1
                certificates = []
                for verts, prob, _ in trees:
                    bound = 1 + prob * (aratio ** len(verts & ports) - 1)
                    assert bound <= r_eta
                    # The additive tree-profit exponent is the weaker q*a^k.
                    assert max(F(1), prob * aratio ** len(verts & ports)) <= bound
                    certificates.append(bound)
                    counts["root_tree_exponential_comparisons"] += 1
                assert max(certificates) <= r_eta
                counts["optimized_tree_exponential_comparisons"] += 1
    assert strict_jensen > 0 and strict_harris > 0
    return {
        "parameter_eta": "1/2",
        "cross_edge_exp_alpha": "5/4",
        "counts": counts,
        "strict_jensen_instances": strict_jensen,
        "strict_harris_instances": strict_harris,
        "scope": "Exact conditional Bernoulli identities; no current-source or critical mixture test.",
    }


def path_selection():
    rows = []
    for p in (F(1, 5), F(1, 3), F(1, 2), F(2, 3)):
        r = p * p
        fixed = []
        for eta in (F(0), F(1, 4), F(1, 2), F(3, 4)):
            near = (1 - eta) * p / (1 - p)
            deep = eta * near
            total = p * (1 - p) * (near + deep)
            assert total == r - (eta * p) ** 2
            # alpha >= 2(1-eta) ell, checked after clearing its rational exponent.
            den = eta.denominator
            aratio = (1 - eta * p) / (1 - p)
            assert aratio ** den >= (1 - p) ** -(den - eta.numerator)
            fixed.append({"eta": str(eta), "integral": str(total), "r_eta": str((eta*p)**2)})
        adaptive = p * (1 - p) * (p / (1-p) + p / (4*(1-p)))
        assert adaptive == F(5, 4) * r and adaptive > r
        # A fixed pi=(1/2,1/2) over eta=0 and eta=1/2.
        mixed = F(1, 2) * r + F(1, 2) * F(3, 4) * r
        assert mixed == r - F(1, 2)*(p/2)**2
        # Selected raw score is paid by pi; all omitted terms are nonnegative.
        selected_discounted = adaptive / 2
        assert selected_discounted <= mixed
        rows.append({
            "p": str(p), "physical_r": str(r), "fixed_eta": fixed,
            "posthoc_integral": str(adaptive), "posthoc_ratio": "5/4",
            "prior_mixture_integral": str(mixed),
            "selected_prior_discounted_integral": str(selected_discounted),
        })
    return {"rows": rows, "scope": "Legal empty-parity, two-repeat-root, two-edge current fibers."}


def parallel_chains():
    rows = []
    for n in (4, 16, 64, 256, 1024):
        m = max(8, (4*n-1).bit_length())
        if m % 2:
            m += 1
        fail = F(1, 2) ** m
        capture = (1 - fail) ** n
        fine = F(m, m+1) ** n
        assert n*fail <= F(1, 4)
        assert capture >= 1-n*fail >= F(3, 4)
        assert fine <= capture
        rows.append({
            "gates": n, "parallel_edges": m,
            "union_bound_capture_lower": str(1-n*fail),
            "exact_capture_float_for_display": float(capture),
            "exact_fine_capacity_float_for_display": float(fine),
            "comparisons": "rational exact; floats are display only",
        })
    # Explicit Manhattan embedding with one parity-even source in each color.
    fixtures = []
    for n, m in ((2, 8), (3, 10)):
        h = m//2 - 2
        perim = {(y,z) for y in range(h+1) for z in range(3)
                 if y in (0,h) or z in (0,2)}
        assert len(perim) == m
        vertices = {(x,y,z) for x in range(n+1) for y,z in perim}
        kroot = (n+1,0,0)
        edges = {tuple(sorted((u,v))) for u,v in combinations(vertices | {kroot}, 2)
                 if sum(abs(a-b) for a,b in zip(u,v)) == 1}
        support = set()
        odd = set()
        for u,v in edges:
            if kroot in (u,v):
                continue
            support.add((u,v))
            if u[0] == v[0]:
                odd.add((u,v))
        degrees = {v:0 for v in vertices}
        for u,v in odd:
            degrees[u] += 1
            degrees[v] += 1
        assert all(d == 2 for d in degrees.values())
        assert len(odd) == (n+1)*m
        assert len(support)-len(odd) == n*m
        cross = [e for e in edges if kroot in e]
        assert len(cross) == 1 and cross[0] not in support
        fixtures.append({
            "n": n, "m": m, "L_vertices": len(vertices), "O_edges": len(odd),
            "occupied_double_even_rungs": n*m, "closed_K_L_contacts": len(cross),
            "first_parity_boundary": [], "second_parity_boundary": [],
            "counts": "first color 1 on cycles, 2 on rungs; second color 0; all other box edges 0",
        })
    return {"series_rows": rows, "cubic_fixtures": fixtures,
            "scope": "Supported finite configurations; no uniform original-probability claim."}


def main():
    script = Path(__file__).resolve()
    result = {
        "status": "PASS",
        "check": "accepted-depth-response AG3--AG28",
        "four_vertex": four_vertex(),
        "two_edge_posthoc_selection": path_selection(),
        "parallel_gate_chains": parallel_chains(),
        "arithmetic": "Fraction/integer exact; no mathematical conclusion uses display floats.",
        "limitations": [
            "No critical simulation.",
            "No re-execution of earlier NR original-source W^2 enumerations.",
            "No test of a susceptibility-scale averaged remainder.",
            "No substitute for the analytic proof or a nonauthor review.",
        ],
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
    }
    dest = script.with_name("batch15-accepted-depth-check.json")
    dest.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "result": str(dest),
                      "counts": result["four_vertex"]["counts"],
                      "script_sha256": result["script_sha256"]}, indent=2))


if __name__ == "__main__":
    main()
