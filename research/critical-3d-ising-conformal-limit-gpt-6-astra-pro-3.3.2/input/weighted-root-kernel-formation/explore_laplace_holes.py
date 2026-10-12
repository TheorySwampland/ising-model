"""Exact spin enumeration motivating an analytic Laplace-hole result.

Finite nearest-neighbor graphs only; no random-current count truncation.
All output is exploratory and is not a proof. This script and its output are
retained so a candidate can be reconstructed and subsequently proved exactly.
"""

import itertools
import json
import math
from pathlib import Path

import numpy as np


def model(vertices, beta, f):
    vertices = list(vertices)
    count = len(vertices)
    spins = np.array(list(itertools.product([-1.0, 1.0], repeat=count)))
    edges = [(i, j) for i in range(count) for j in range(i)
             if sum(abs(a-b) for a, b in zip(vertices[i], vertices[j])) == 1]
    energy = sum((spins[:, i] * spins[:, j] for i, j in edges),
                 np.zeros(len(spins))) * beta
    weights = np.exp(energy - energy.max())
    weights /= weights.sum()
    field = spins @ np.array(f)
    v = float(weights @ (field ** 2))
    k4 = float(weights @ (field ** 4) - 3 * v * v)

    def log_laplace(t):
        z = energy + t * field
        return float(np.log(np.exp(z-z.max()).sum()) + z.max()
                     - np.log(np.exp(energy-energy.max()).sum()) - energy.max())

    return v, k4, log_laplace


def connected_subset(vertices, indices):
    if not indices:
        return False
    reached = {next(iter(indices))}
    todo = list(reached)
    while todo:
        i = todo.pop()
        for j in indices - reached:
            if sum(abs(a-b) for a, b in zip(vertices[i], vertices[j])) == 1:
                reached.add(j)
                todo.append(j)
    return reached == indices


def run():
    candidates = [
        ("square", list(itertools.product(range(2), range(2), [0]))),
        ("rectangle_2x3", list(itertools.product(range(2), range(3), [0]))),
        ("cube", list(itertools.product(range(2), range(2), range(2)))),
        ("rectangle_3x3", list(itertools.product(range(3), range(3), [0]))),
        ("brick_2x2x3", list(itertools.product(range(2), range(2), range(3)))),
    ]
    best = None
    tested = 0
    for name, vertices in candidates:
        n = len(vertices)
        root = 0
        holes = []
        # Every connected root-containing hole is realizable with positive
        # union-current probability, using a doubled spanning tree and empty cut.
        for size in range(1, min(4, n)):
            for extra in itertools.combinations(range(1, n), size-1):
                C = {root, *extra}
                if connected_subset(vertices, C):
                    holes.append(C)
        for beta in [0.05, 0.15, 0.22, 0.4, 0.8, 1.5, 3.0]:
            for R in [0.35, 0.6, 1.0, 2.0, 5.0, 100.0]:
                f = [math.exp(-sum(x*x for x in v)/(2*R*R)) for v in vertices]
                vH, kH, LH = model(vertices, beta, f)
                for C in holes:
                    D = [i for i in range(n) if i not in C]
                    vD, kD, LD = model([vertices[i] for i in D], beta,
                                      [f[i] for i in D])
                    delta = vH-vD
                    record = dict(graph=name, beta=beta, R=R,
                                  vertices=vertices, hole=sorted(C),
                                  f=f, delta=delta, k4_difference=kH-kD)
                    for t in [0.05, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0]:
                        violation = LH(t)-LD(t)-t*t*delta/2
                        tested += 1
                        if best is None or violation > best["violation"]:
                            best = {**record, "t": t, "violation": violation}
                        if violation > 1e-7 or kH-kD > 1e-6:
                            answer = dict(status="candidate", tested=tested,
                                          **record, t=t, violation=violation)
                            print(json.dumps(answer, indent=2), flush=True)
                            return answer
        print(json.dumps(dict(completed=name, tested=tested, best=best)),
              flush=True)
    answer = dict(status="no_candidate", tested=tested, best=best)
    print(json.dumps(answer, indent=2), flush=True)
    return answer


if __name__ == "__main__":
    result = run()
    Path(__file__).with_name("explore_laplace_holes_result.json").write_text(
        json.dumps(result, indent=2) + "\n")
