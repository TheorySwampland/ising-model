from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json


def bits(mask, n):
    return [i for i in range(n) if mask >> i & 1]


def boundary(mask, edges):
    out = 0
    for i, (a, b) in enumerate(edges):
        if mask >> i & 1:
            out ^= (1 << a) | (1 << b)
    return out


def parity_sector(source, edges, t):
    answer = []
    for mask in range(1 << len(edges)):
        if boundary(mask, edges) == source:
            weight = F(1)
            for i in bits(mask, len(edges)):
                weight *= t[i]
            answer.append((mask, weight))
    return answer


def law(source0, source1, edges, t):
    s0, s1 = parity_sector(source0, edges, t), parity_sector(source1, edges, t)
    normalizer = sum(w for _, w in s0) * sum(w for _, w in s1)
    for p0, w0 in s0:
        for p1, w1 in s1:
            forced = p0 | p1
            optional = [i for i in range(len(edges)) if not (forced >> i & 1)]
            for hit in product((False, True), repeat=len(optional)):
                support, weight = forced, w0 * w1 / normalizer
                for i, present in zip(optional, hit):
                    weight *= t[i] ** 2 if present else 1 - t[i] ** 2
                    if present:
                        support |= 1 << i
                yield support, p0, weight


def cluster(root, support, edges):
    seen = {root}
    while True:
        nxt = set(seen)
        for i, (a, b) in enumerate(edges):
            if support >> i & 1 and (a in seen or b in seen):
                nxt.update((a, b))
        if nxt == seen:
            return seen
        seen = nxt


def correlation(source, edges, t):
    return sum(w for _, w in parity_sector(source, edges, t)) / sum(w for _, w in parity_sector(0, edges, t))


def fixture(name, t, ports):
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    u, v = 0, 1
    source = 1 << u
    for p in ports:
        source ^= 1 << p
    pair = (1 << u) | (1 << v)
    g = correlation(pair, edges, t)
    mean_k = mean_score = mean_score_k = mean_m = p_i = mean_k_i = F(0)
    mass = F(0)
    component_mass = {}
    for support, parity0, weight in law(0, source, edges, t):
        mass += weight
        cu, cv = cluster(u, support, edges), cluster(v, support, edges)
        k = sum(p in cu for p in ports)
        m = sum(p in cv for p in ports) if u not in cv else 0
        score = 1 / t[0] if parity0 & 1 else t[0]
        event = int(v in cu)
        mean_k += weight * k
        mean_score += weight * score
        mean_score_k += weight * score * k
        mean_m += weight * m
        p_i += weight * event
        mean_k_i += weight * k * event
        for j, p in enumerate(ports):
            cp = frozenset(cluster(p, support, edges))
            component_mass[j, cp] = component_mass.get((j, cp), F(0)) + weight
    assert mass == 1 and mean_score == g
    augmented_k = F(0)
    augmented_mass = F(0)
    for support, _, weight in law(pair, source, edges, t):
        augmented_mass += weight
        cu = cluster(u, support, edges)
        assert v in cu
        augmented_k += weight * sum(p in cu for p in ports)
    assert augmented_mass == 1
    gamma = F(0)
    for (_, component), weight in component_mass.items():
        if u in component or v in component:
            continue
        kept = [i for i, (a, b) in enumerate(edges) if a not in component and b not in component]
        small_edges = [edges[i] for i in kept]
        small_t = [t[i] for i in kept]
        deleted_g = correlation(pair, small_edges, small_t)
        assert 0 <= deleted_g <= g
        gamma += weight * (1 - deleted_g / g)
    alpha = augmented_k - mean_k
    vacuum_covariance = mean_score_k - mean_score * mean_k
    rooted_covariance = mean_k_i - mean_k * p_i
    assert alpha == mean_m + gamma
    assert vacuum_covariance == g * alpha - t[0] * mean_m
    assert vacuum_covariance == (g - t[0]) * mean_m + g * gamma >= 0
    if name.startswith("negative_cycle"):
        assert rooted_covariance == F(-95150, 5774409)
    return {
        "name": name,
        "ports": ports,
        "t": list(map(str, t)),
        "g": str(g),
        "mean_K": str(mean_k),
        "mean_nonroot_neighbor_count": str(mean_m),
        "deletion_gain": str(gamma),
        "augmentation_gain": str(alpha),
        "vacuum_parity_covariance": str(vacuum_covariance),
        "rooted_connection_covariance": str(rooted_covariance),
    }


def main():
    negative = [F(1, 2), F(1, 2), F(1, 10), F(1, 2), F(1, 10)]
    records = [
        fixture("negative_cycle", negative, [2, 3, 4]),
        fixture("negative_cycle_repeated_root_labels", negative, [0, 0, 2, 3, 4]),
        fixture("uniform_cycle", [F(3, 5)] * 5, [2, 3, 4]),
    ]
    result = {
        "scope": "Three fixed five-cycle fixtures; complete integer currents integrated by parity weights and exact positive-even support probabilities; no current-count cutoff, random search, critical simulation, or infinite-volume test.",
        "status": "passed",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "records": records,
    }
    target = Path("batch12-source-vacuum-parity-check-report.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "fixture_count": len(records), "report": str(target)}, indent=2))


if __name__ == "__main__":
    main()
