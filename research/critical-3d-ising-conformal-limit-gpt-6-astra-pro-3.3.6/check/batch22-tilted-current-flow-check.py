"""Exact finite convention checks for TF22, not an infinite-volume proof.

All current counts are summed in their full zero/even-positive/odd sectors.
No finite current-count cutoff or floating-point tolerance is used.
The examples are small finite graphs, not critical cubic-model counterexamples.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse
import hashlib
import json


checks = 0


def check(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


def spin_law(vertices, edges, field):
    vertices = tuple(vertices)
    rows = []
    for values in product((-1, 1), repeat=len(vertices)):
        spin = dict(zip(vertices, values))
        weight = F(1)
        for x, y, e_j in edges:
            if x in spin and y in spin:
                weight *= e_j if spin[x] == spin[y] else 1 / e_j
        for x in vertices:
            weight *= field if spin[x] == 1 else 1 / field
        rows.append((spin, weight))
    total = sum((weight for _, weight in rows), F(0))
    z = total / 2 ** len(vertices)
    mean = {
        x: sum((weight * spin[x] for spin, weight in rows), F(0)) / total
        for x in vertices
    }
    covariance = {
        (x, y): sum(
            (weight * spin[x] * spin[y] for spin, weight in rows), F(0)
        ) / total - mean[x] * mean[y]
        for x in vertices for y in vertices
    }
    total_moments = {
        k: sum(
            (weight * sum(spin.values()) ** k for spin, weight in rows), F(0)
        ) / total
        for k in (1, 2, 3)
    }
    return z, mean, covariance, total_moments


def exact_current_groups(vertices, edges, root=0):
    """Return unnormalized (first sources root^y, second sources empty) masses."""
    choices = []
    for x, y, e_j in edges:
        cosh = (e_j + 1 / e_j) / 2
        sinh = (e_j - 1 / e_j) / 2
        sectors = ((0, False, F(1)), (0, True, cosh - 1), (1, True, sinh))
        choices.append(tuple(
            (pa, pb, oa or ob, wa * wb)
            for pa, oa, wa in sectors for pb, ob, wb in sectors
        ))
    groups = defaultdict(F)
    for row in product(*choices):
        parity_a = {x: 0 for x in vertices}
        parity_b = {x: 0 for x in vertices}
        adjacency = {x: set() for x in vertices}
        weight = F(1)
        for (x, y, _), (pa, pb, opened, w) in zip(edges, row):
            parity_a[x] ^= pa
            parity_a[y] ^= pa
            parity_b[x] ^= pb
            parity_b[y] ^= pb
            weight *= w
            if opened:
                adjacency[x].add(y)
                adjacency[y].add(x)
        if not weight or any(parity_b.values()):
            continue
        sources = frozenset(x for x in vertices if parity_a[x])
        if not sources:
            endpoint = root
        elif len(sources) == 2 and root in sources:
            endpoint = next(x for x in sources if x != root)
        else:
            continue
        component = {root}
        pending = [root]
        while pending:
            x = pending.pop()
            for y in adjacency[x] - component:
                component.add(y)
                pending.append(y)
        component = frozenset(component)
        if endpoint not in component:
            raise AssertionError("Finite source parity lost an endpoint")
        groups[endpoint, component] += weight
    return dict(groups)


def run_case(name, vertices, edges, field, transitive):
    zero_z, _, zero_cov, _ = spin_law(vertices, edges, F(1))
    full_z, mean, cov, moments = spin_law(vertices, edges, field)
    groups = exact_current_groups(vertices, edges)
    holes = {}
    weights = {}
    losses = {}
    ratios = {}
    for endpoint, component in groups:
        if component not in holes:
            remaining = tuple(x for x in vertices if x not in component)
            del_z, del_mean, _, _ = spin_law(remaining, edges, field)
            del_zero_z, _, _, _ = spin_law(remaining, edges, F(1))
            holes[component] = del_mean
            ratios[component] = (del_z / full_z) / (del_zero_z / zero_z)
            losses[component] = {
                x: mean[x] - del_mean[x] for x in remaining
            }
        weights[endpoint, component] = (
            groups[endpoint, component] / zero_z**2 * ratios[component]**2
        )
    for y in vertices:
        check(
            sum((g for (endpoint, _), g in groups.items() if endpoint == y), F(0))
            / zero_z**2 == zero_cov[0, y],
            f"{name}: original zero-field source normalizer y={y}",
        )
        check(
            sum((w for (endpoint, _), w in weights.items() if endpoint == y), F(0))
            == cov[0, y],
            f"{name}: positive-field pair mass y={y}",
        )
        for z in vertices:
            v_z = 1 - mean[z]**2
            visited = sum(
                (w for (endpoint, c), w in weights.items()
                 if endpoint == y and z in c), F(0)
            )
            square = sum(
                (w * losses[c][z]**2 for (endpoint, c), w in weights.items()
                 if endpoint == y and z not in c), F(0)
            )
            check(
                visited == (cov[0, z] * cov[z, y] + square) / v_z,
                f"{name}: TF7 including repeated labels y={y}, z={z}",
            )
    for component, loss in losses.items():
        check(
            all(0 <= value <= mean[x] for x, value in loss.items()),
            f"{name}: actual nonnegative hole means C={sorted(component)}",
        )
    row = sum(weights.values(), F(0))
    check(row == sum((cov[0, y] for y in vertices), F(0)),
          f"{name}: actual positive-field endpoint row")
    if transitive:
        m = mean[0]
        v = 1 - m**2
        check(all(value == m for value in mean.values()), f"{name}: transitivity")
        volume = sum((w * len(c) for (_, c), w in weights.items()), F(0)) / row
        linear = sum(
            (w * sum(losses[c].values(), F(0)) for (_, c), w in weights.items()),
            F(0),
        ) / row
        square = sum(
            (w * sum((d*d for d in losses[c].values()), F(0))
             for (_, c), w in weights.items()), F(0),
        ) / row
        third = (moments[3] - 3 * moments[2] * moments[1]
                 + 2 * moments[1]**3) / len(vertices)
        check(v * volume == row + square, f"{name}: TF9")
        check(-third / (2 * row) == m * volume + linear, f"{name}: TF11")
        budget = linear + m * square / v
        check(-third / row - 2*m*row/v == 2*budget, f"{name}: TF12")
        check(linear <= budget <= linear/v, f"{name}: TF12 linear bounds")
    return {"name": name, "vertices": len(vertices), "edges": len(edges),
            "positive_component_atoms": len(weights), "transitive": transitive}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manuscript", type=Path,
                        default=Path(__file__).resolve().parent / "tilted-current-flow.md")
    args = parser.parse_args()
    cases = [
        run_case("triangle", range(3),
                 [(0, 1, F(2)), (1, 2, F(2)), (2, 0, F(2))],
                 F(3, 2), True),
        run_case("four_cycle", range(4),
                 [(0, 1, F(3, 2)), (1, 2, F(3, 2)),
                  (2, 3, F(3, 2)), (3, 0, F(3, 2))],
                 F(5, 4), True),
        run_case("nonuniform_path", range(3),
                 [(0, 1, F(2)), (1, 2, F(3, 2))],
                 F(4, 3), False),
    ]
    directory = Path(__file__).resolve().parent
    result = {
        "status": "PASS",
        "exact_checks": checks,
        "arithmetic": "fractions.Fraction; complete current parity sectors",
        "scope": "finite convention checks only; not the infinite-volume proof",
        "cases": cases,
        "manuscript_sha256": hashlib.sha256(
            args.manuscript.read_bytes()
        ).hexdigest(),
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
