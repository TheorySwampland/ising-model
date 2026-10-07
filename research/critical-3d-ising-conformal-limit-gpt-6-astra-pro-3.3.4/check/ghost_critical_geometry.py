"""Exact finite calibration for ghost-critical-geometry.md.

Run with uv run --no-project check/ghost_critical_geometry.py.
The original old helpers are imported, never executed as scripts or modified.
All current multiplicities are analytically summed; field exp(h) is rational
and source weights are nonnegative integers in this calibration.
"""

from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import product
import json

from augmentation_transfer import bits, component, model
from green_interaction_transfer import activity, current_record


def spin_data(mask, all_edge, source, field_base=F(1)):
    vertices = bits(mask)
    edge = [(a, b, q) for a, b, q in all_edge if a in vertices and b in vertices]
    total = F(0)
    moments = [F(0)] * 7
    for signs in product((-1, 1), repeat=len(vertices)):
        sigma = dict(zip(vertices, signs))
        wt = F(1)
        for a, b, q in edge:
            wt *= q ** (sigma[a] * sigma[b])
        value = sum((source[x] * sigma[x] for x in vertices), F(0))
        assert value.denominator == 1
        wt *= field_base ** int(value)
        total += wt
        for k in range(7):
            moments[k] += wt * value ** k
    moments = [x / total for x in moments]
    v = moments[2] - moments[1] ** 2
    return {
        "z": total / (2 ** len(vertices)),
        "mean": moments[1], "chi": v,
        "v": moments[2],
        "d": 3 * moments[2] ** 2 - moments[4],
        "k6": moments[6] - 15 * moments[4] * moments[2] + 30 * moments[2] ** 3,
    }


def verify_palm(name, n, edges, source):
    full = (1 << n) - 1
    currents = {s: model(s, edges, source) for s in range(full + 1)}
    spins = {s: spin_data(s, edges, source) for s in range(full + 1)}
    acts = {s: activity(s, edges, source) for s in range(full + 1)}
    field_records = {
        h: {s: spin_data(s, edges, source, h) for s in range(full + 1)}
        for h in (F(1), F(4, 3), F(2))
    }
    states = fields = 0
    for mask, cur in currents.items():
        v, d, k6 = spins[mask]["v"], spins[mask]["d"], spins[mask]["k6"]
        assert cur["v"] == v and cur["z"] == spins[mask]["z"]
        if not v:
            continue
        delta = d / (2 * v * v)
        ej = sum((p * (1 - currents[mask ^ k]["v"] / v)
                  for k, p in cur["q"].items()), F(0))
        ej2 = sum((p * (1 - currents[mask ^ k]["v"] / v) ** 2
                   for k, p in cur["q"].items()), F(0))
        ed = sum((p * spins[mask ^ k]["d"] for k, p in cur["q"].items()), F(0))
        a2 = a3 = q4j_raw = F(0)
        for k in range(1, full + 1):
            if k & ~mask:
                continue
            exterior = currents[mask ^ k]["z"] ** 2 / cur["z"] ** 2
            a2 += acts[k][2] * exterior
            a3 += acts[k][3] * exterior
            q4j_raw += acts[k][2] * exterior * (1 - currents[mask ^ k]["v"] / v)
        assert a2 == d / 6 > 0
        q4j = q4j_raw / a2
        assert ej == delta
        assert d - ed == d * q4j
        assert k6 == 12 * v ** 3 * ej2 + 2 * v * (d - ed)
        assert k6 == 12 * v ** 3 * ej2 + 2 * v * d * q4j
        assert k6 == 15 * v ** 3 * ej2 + F(45, 2) * a3
        assert d - ed == F(3, 2) * v * v * ej2 + F(45, 4) * a3 / v
        assert 0 <= k6 * k6 <= F(100, 3) * d ** 3
        assert ej2 * ej2 <= F(32, 27) * delta ** 3
        assert (a3 / v ** 3) ** 2 <= F(128, 243) * delta ** 3
        assert q4j * q4j <= F(50, 3) * delta
        states += 1
        for h, all_tilted in field_records.items():
            phi2 = (all_tilted[mask]["z"] / cur["z"]) ** 2
            left = all_tilted[mask]["chi"] * phi2
            right = v * sum((p * (all_tilted[mask ^ k]["z"] /
                                 currents[mask ^ k]["z"]) ** 2
                             for k, p in cur["q"].items()), F(0))
            assert left == right > 0
            rn_mass = F(0)
            for k, p in cur["q"].items():
                ratio = (all_tilted[mask ^ k]["z"] /
                         currents[mask ^ k]["z"]) ** 2 / phi2
                assert 1 / phi2 <= ratio <= 1
                rn_mass += p * v / all_tilted[mask]["chi"] * ratio
            assert rn_mass == 1
            fields += 1
    whole = spins[full]
    return {
        "graph": name, "vertices": n,
        "exp_couplings": [(a, b, str(q)) for a, b, q in edges],
        "source": list(map(str, source)),
        "positive_variance_states": states,
        "exact_field_Palm_records": fields,
        "V": str(whole["v"]), "D": str(whole["d"]),
        "kappa6": str(whole["k6"]),
    }


def bernoulli_law(prob):
    result = {}
    for state in product((0, 1), repeat=len(prob)):
        weight = F(1)
        support = 0
        for j, (bit, p) in enumerate(zip(state, prob)):
            weight *= p if bit else 1 - p
            support |= bit << j
        if weight:
            result[support] = weight
    assert sum(result.values(), F(0)) == 1
    return result


def graph_distance(a, c, edge, support, n):
    ka, kc = component(a, edge, support), component(c, edge, support)
    if ka & kc:
        return 0
    queue = deque((x, 0) for x in bits(ka))
    seen = set(bits(ka))
    adjacency = {x: [] for x in range(n)}
    for x, y, _ in edge:
        adjacency[x].append(y)
        adjacency[y].append(x)
    while queue:
        x, dist = queue.popleft()
        for y in adjacency[x]:
            if y in seen:
                continue
            if kc & (1 << y):
                return dist + 1
            seen.add(y)
            queue.append((y, dist + 1))
    return None


def verify_padding(name, n, edge):
    full = (1 << n) - 1
    _, records = current_record(full, edge)
    by_source = defaultdict(list)
    source_partition = defaultdict(F)
    for source, support, wt in records:
        by_source[source].append((support, wt))
        source_partition[source] += wt
    parity = defaultdict(list)
    for state in product((0, 1), repeat=len(edge)):
        source, odd, weight = 0, 0, F(1)
        for j, ((a, b, expk), bit) in enumerate(zip(edge, state)):
            cosh, sinh = (expk + 1 / expk) / 2, (expk - 1 / expk) / 2
            weight *= sinh if bit else cosh
            if bit:
                source ^= (1 << a) ^ (1 << b)
                odd |= 1 << j
        if weight:
            parity[source].append((odd, weight))
    for source in by_source:
        assert sum((wt for _, wt in parity[source]), F(0)) == source_partition[source]
    p = [((q - 1 / q) / (q + 1 / q)) ** 2 for _, _, q in edge]
    base_prob = [x / 2 for x in p]
    reserve_prob = [x / (2 - x) for x in p]
    assert all((1 - a) * (1 - b) == 1 - x
               for a, b, x in zip(base_prob, reserve_prob, p))
    base_layer = bernoulli_law(base_prob)
    reserve_layer = bernoulli_law(reserve_prob)
    qstar = min(reserve_prob)
    marked = [(0, x) for x in range(n)]
    marked += [((1 << a) ^ (1 << b), a) for a in range(n) for b in range(a + 1, n)]
    pairs = sorted({(s1, s2) for s1, _ in marked for s2, _ in marked})
    base_cache, full_cache = {}, {}
    for s1, s2 in pairs:
        z = source_partition[s1] * source_partition[s2]
        direct = defaultdict(F)
        for b1, w1 in by_source[s1]:
            for b2, w2 in by_source[s2]:
                direct[b1 | b2] += w1 * w2 / z
        base = defaultdict(F)
        for o1, w1 in parity[s1]:
            for o2, w2 in parity[s2]:
                for beta, wb in base_layer.items():
                    base[o1 | o2 | beta] += w1 * w2 * wb / z
        reconstructed = defaultdict(F)
        for bs, pb in base.items():
            for rs, pr in reserve_layer.items():
                reconstructed[bs | rs] += pb * pr
        assert dict(reconstructed) == dict(direct)
        assert sum(base.values(), F(0)) == 1
        base_cache[s1, s2], full_cache[s1, s2] = base, direct
    conditional_checks = strict = 0
    for s1, a in marked:
        for s2, c in marked:
            base, direct = base_cache[s1, s2], full_cache[s1, s2]
            physical = sum((wt for bs, wt in direct.items()
                            if component(a, edge, bs) & (1 << c)), F(0))
            certificate = F(0)
            for bs, weight in base.items():
                dist = graph_distance(a, c, edge, bs, n)
                lower = qstar ** dist if dist is not None else F(0)
                true = sum((pr for rs, pr in reserve_layer.items()
                            if component(a, edge, bs | rs) & (1 << c)), F(0))
                assert true >= lower
                strict += true > lower
                conditional_checks += 1
                certificate += weight * lower
            assert physical >= certificate
    return {
        "graph": name, "source_parity_pair_laws": len(pairs),
        "marked_pair_records": len(marked) ** 2,
        "conditional_adaptive_geodesic_checks": conditional_checks,
        "strict_geodesic_bounds": strict,
        "reserve_lower_probability": str(qstar),
        "scope": "Exact original union support; no temperature or source-parity change.",
    }


def main():
    graphs = [
        ("path", 4, [(0, 1, F(2)), (1, 2, F(3, 2)), (2, 3, F(5, 4))],
         list(map(F, (1, 2, 1, 3)))),
        ("triangle", 3, [(0, 1, F(2)), (1, 2, F(3, 2)), (2, 0, F(5, 4))],
         list(map(F, (1, 2, 1)))),
        ("disconnected_zero_source", 4, [(0, 1, F(2)), (2, 3, F(3, 2))],
         list(map(F, (1, 0, 2, 1)))),
        ("six_independent_spins", 6, [], [F(1)] * 6),
    ]
    palm = [verify_palm(*args) for args in graphs]
    padding = [
        verify_padding("path3", 3, [(0, 1, F(2)), (1, 2, F(3, 2))]),
        verify_padding("triangle3", 3, [(0, 1, F(2)), (1, 2, F(3, 2)), (2, 0, F(5, 4))]),
        verify_padding("cycle4", 4, [(0, 1, F(2)), (1, 2, F(3, 2)),
                                   (2, 3, F(5, 4)), (3, 0, F(4, 3))]),
    ]
    result = {
        "status": "PASS", "arithmetic": "exact rational",
        "palm_and_sixth_split": palm, "parity_and_reserved_padding": padding,
        "scope": "Finite identity and source-law calibration only. No critical geometry input.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
