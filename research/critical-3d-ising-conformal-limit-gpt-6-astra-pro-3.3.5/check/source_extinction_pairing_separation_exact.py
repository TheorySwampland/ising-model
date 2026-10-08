"""Independent finite author calibration for ES6--ES10; exact rational arithmetic.

Enumerates the five analytically summed two-current edge states, retaining
physical repeated marks. It does not import a peer checker or truncate counts.
"""
from fractions import Fraction as F
from itertools import product
import json


def fixture(name, n, edges, t, w):
    m = len(edges)
    edge_masks = [(1 << a) ^ (1 << b) for a, b in edges]
    all_edges = (1 << m) - 1
    components_cache = {}

    def components(edge_set):
        if edge_set in components_cache:
            return components_cache[edge_set]
        remaining = (1 << n) - 1
        out = []
        while remaining:
            seed = remaining & -remaining
            comp = seed
            while True:
                old = comp
                for e, (a, b) in enumerate(edges):
                    if edge_set >> e & 1 and comp & edge_masks[e]:
                        comp |= edge_masks[e]
                if comp == old:
                    break
            out.append(comp)
            remaining &= ~comp
        components_cache[edge_set] = tuple(out)
        return tuple(out)

    def feasible(source, edge_set):
        return all((source & c).bit_count() % 2 == 0 for c in components(edge_set))

    def joined(a, b, edge_set):
        return any(c >> a & 1 and c >> b & 1 for c in components(edge_set))

    def stop(a, b, p1, p2):
        s1, s2, remaining = (1 << a) ^ (1 << b), 0, all_edges
        while s1 or s2:
            charged = ((s1 | s2) & -(s1 | s2)).bit_length() - 1
            e = next(e for e, (u, v) in enumerate(edges)
                     if remaining >> e & 1 and charged in (u, v))
            remaining ^= 1 << e
            if p1 >> e & 1:
                s1 ^= edge_masks[e]
            if p2 >> e & 1:
                s2 ^= edge_masks[e]
            if not feasible(s1, remaining) or not feasible(s2, remaining):
                return True, remaining
        return False, remaining

    z_cache = {}

    def z(edge_set):
        if edge_set not in z_cache:
            out = [F(0) for _ in range(1 << n)]
            for subset in range(1 << m):
                if subset & ~edge_set:
                    continue
                boundary = 0
                for e in range(m):
                    if subset >> e & 1:
                        boundary ^= edge_masks[e]
                out[boundary] += t ** subset.bit_count()
            z_cache[edge_set] = out
        return z_cache[edge_set]

    def variance(edge_set):
        zz = z(edge_set)
        return sum(w[a] * w[b] * zz[(1 << a) ^ (1 << b)] / zz[0]
                   for a, b in product(range(n), repeat=2))

    zz = z(all_edges)
    z0 = zz[0]
    v = variance(all_edges)
    fourth = sum(w[a] * w[b] * w[x] * w[y]
                 * zz[(1 << a) ^ (1 << b) ^ (1 << x) ^ (1 << y)] / z0
                 for a, b, x, y in product(range(n), repeat=4))
    delta = (3 * v * v - fourth) / (2 * v * v)
    states = []
    categories = [(0, 0, 0, 1-t*t), (0, 0, 1, t*t),
                  (1, 0, 1, t), (0, 1, 1, t), (1, 1, 1, t*t)]
    for cats in product(categories, repeat=m):
        p1 = p2 = b1 = b2 = support = 0
        weight = F(1)
        for e, (o1, o2, pos, ew) in enumerate(cats):
            weight *= ew
            if o1:
                p1 |= 1 << e
                b1 ^= edge_masks[e]
            if o2:
                p2 |= 1 << e
                b2 ^= edge_masks[e]
            if pos:
                support |= 1 << e
        if b2 == 0:
            states.append((p1, p2, b1, support, weight))

    original_mass = original_loss = F(0)
    total = {k: F(0) for k in ("Q4", "K", "E", "B", "KE", "A", "KA")}
    atoms = 0
    for p1, p2, b1, support, weight in states:
        for a, b in product(range(n), repeat=2):
            if b1 == (1 << a) ^ (1 << b):
                killed, rem = stop(a, b, p1, p2)
                assert not killed
                mass = weight * w[a] * w[b]
                original_mass += mass
                original_loss += mass * (1 - variance(rem) / v)
        for a, b, x, y in product(range(n), repeat=4):
            if b1 != (1 << a) ^ (1 << b) ^ (1 << x) ^ (1 << y):
                continue
            mass = weight * w[a] * w[b] * w[x] * w[y]
            killed, _ = stop(a, b, p1, p2)
            e = joined(a, b, support) and joined(x, y, support)
            aa = all(joined(a, k, support) for k in (b, x, y))
            e2 = joined(a, x, support) and joined(b, y, support)
            e3 = joined(a, y, support) and joined(b, x, support)
            assert int(e) + int(e2) + int(e3) == 1 + 2 * int(aa)
            assert e or killed
            assert not (killed and e) or aa
            atoms += 1
            flags = {"Q4": True, "K": killed, "E": e, "B": not e,
                     "KE": killed and e, "A": aa, "KA": killed and aa}
            for key, flag in flags.items():
                if flag:
                    total[key] += mass
    assert original_mass == v * z0 * z0
    ell = original_loss / original_mass
    scale = v * v * z0 * z0
    assert 0 <= ell <= delta
    assert total["Q4"] == (3 - 2 * delta) * scale
    assert total["K"] == (2 - 2 * delta + ell) * scale
    assert total["E"] == scale
    assert total["B"] == (2 - 2 * delta) * scale
    assert total["KE"] == ell * scale
    assert total["A"] == delta * scale
    assert total["KA"] == ell * scale
    return {"name": name, "n": n, "edges": edges, "t": str(t),
            "w": [str(x) for x in w], "compressed_states": 5**m,
            "admissible_marked_atoms": atoms, "delta": str(delta),
            "mean_query_loss": str(ell),
            "Q4_probabilities": {k: str(vv / total["Q4"])
                                 for k, vv in total.items()}, "PASS": True}


if __name__ == "__main__":
    specs = [
        ("one_vertex_repeated_marks", 1, [], F(1, 3), [F(1)]),
        ("edge", 2, [(0, 1)], F(1, 3), [F(1), F(2)]),
        ("triangle", 3, [(0, 1), (1, 2), (0, 2)], F(1, 2), [F(1), F(2), F(1)]),
        ("square", 4, [(0, 1), (1, 2), (2, 3), (0, 3)], F(1, 3), [F(1), F(2), F(1), F(1)]),
    ]
    results = [fixture(*s) for s in specs]
    print(json.dumps({"arithmetic": "Fraction; no count cutoff", "fixtures": results,
                      "all_pass": all(r["PASS"] for r in results)}, indent=2))
