"""Finite deterministic current-component probe, authored for this research.

No current-count truncation or Monte Carlo occurs. Current sums are resummed
through exact partition identities; float arithmetic is exploratory only.
Any strict mathematical obstruction requires separate rational reconstruction.
"""
import itertools
import json
import math
import numpy as np


def component_data(n, edges):
    full = (1 << n) - 1
    z2 = np.ones(1 << n)
    source_part = np.zeros((1 << n, n, n))
    for mask in range(1, 1 << n):
        verts = [i for i in range(n) if mask >> i & 1]
        ee = [(i, j, t) for i, j, t in edges if mask >> i & 1 and mask >> j & 1]
        raw = np.zeros((n, n))
        poly = 0.0
        spins = np.ones(n)
        for signs in itertools.product((-1, 1), repeat=len(verts)):
            spins[verts] = signs
            weight = math.prod(1 + t * spins[i] * spins[j] for i, j, t in ee)
            poly += weight
            for i in verts:
                for j in verts:
                    raw[i, j] += weight * spins[i] * spins[j]
        poly /= 2 ** len(verts)
        raw /= 2 ** len(verts)
        c2 = math.prod(1 / (1 - t * t) for _, _, t in ee)
        z2[mask] = c2 * poly * poly
        source_part[mask] = c2 * poly * raw
    connected = source_part.copy()
    for mask in range(1, full + 1):
        sub = (mask - 1) & mask
        while sub:
            connected[mask] -= connected[sub] * z2[mask ^ sub]
            sub = (sub - 1) & mask
    corr = source_part[full] / z2[full]
    # The recurrence is an unnormalized full-component factorization.
    # Entries with a missing endpoint remain zero at every step.
    return corr, connected, z2


def probe_model(n, edges, weights):
    corr, connected, z2 = component_data(n, edges)
    full = (1 << n) - 1
    out = []
    for ww in weights:
        w = np.array(ww, dtype=float)
        potential = corr @ w
        q = w / potential
        masses = np.array([sum(q[i] for i in range(n) if mask >> i & 1)
                           for mask in range(full + 1)])
        for root in range(n):
            probs = np.array([(w @ connected[mask, :, root]) * z2[full ^ mask]
                              / (potential[root] * z2[full]) for mask in range(full + 1)])
            if abs(probs.sum() - 1) > 2e-8 or probs.min() < -2e-8:
                raise ArithmeticError((edges, ww, root, probs.sum(), probs.min()))
            mean = probs @ masses
            if abs(mean - 1) > 2e-8:
                raise ArithmeticError(("mean", edges, ww, root, mean))
            record = {"n": n, "edges": edges, "w": ww, "root": root,
                      "moments": {str(p): float(probs @ masses ** p)
                                  for p in (2, 3, 4, 6, 8)},
                      "mgf": {str(lam): float(probs @ np.exp(lam * masses))
                              for lam in (0.25, 0.5, 0.75, 1.0)}}
            out.append(record)
    return out


def main():
    n = 5
    pairs = list(itertools.combinations(range(n), 2))
    weights = [[1] * n, [0.02, 1, 1, 1, 1], [1, 0.02, 0.02, 0.02, 0.02],
               [0.02, 0.1, 1, 10, 50]]
    maxima = {}
    cases = 0
    for edge_mask in range(1 << len(pairs)):
        edges = [(i, j, 0.4) for e, (i, j) in enumerate(pairs) if edge_mask >> e & 1]
        for record in probe_model(n, edges, weights):
            cases += 1
            for p, value in record["moments"].items():
                key = "m" + p
                if key not in maxima or value > maxima[key][0]:
                    maxima[key] = (value, record)
            for lam, value in record["mgf"].items():
                key = "exp" + lam
                if key not in maxima or value > maxima[key][0]:
                    maxima[key] = (value, record)
    result = {"status": "exploratory_float_only", "models": 1 << len(pairs),
              "root_source_cases": cases, "maxima": maxima}
    with open("weighted_occupation_probe_result.json", "w") as out:
        json.dump(result, out, indent=2)
        out.write("\n")
    print(json.dumps({"models": result["models"], "root_source_cases": cases,
                      "maxima": {key: value[0] for key, value in maxima.items()}}))


if __name__ == "__main__":
    main()
