"""Diagnostic only: root-a path-hitting and zero-field B-entry curvature.

This does not prove a finite graph inequality or an actual output average.
The imported earlier script is read-only; Python bytecode writes are disabled.
Run exclusively with uv run.
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import math
from pathlib import Path
import sys
from fractions import Fraction

sys.dont_write_bytecode = True
import numpy as np

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "actual_average_research" / "mass_curl_cycle_probe.py"
spec = importlib.util.spec_from_file_location("readonly_finite_model", PREVIOUS)
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)


def paths_in_tree(n, edges, root_deleted):
    adjacent = {j: [] for j in range(n) if j != root_deleted}
    for a, b in edges:
        if root_deleted not in (a, b):
            adjacent[a].append(b)
            adjacent[b].append(a)
    paths = []
    for j in adjacent:
        for k in adjacent:
            if k < j:
                continue
            queue = [(j, (j,))]
            while queue:
                v, path = queue.pop(0)
                if v == k:
                    paths.append((j, k, path))
                    break
                queue.extend((u, path + (u,)) for u in adjacent[v] if u not in path)
    return paths


def positive_theta_current(n, edges, root):
    """TMC8 enumerated as positive exact Q(sqrt(5)) coefficients at J0.

    Edge states are absent, positive even, or odd in the total current.
    sinh(2J0)=sqrt(5)/2 and cosh(2J0)-1=1/2. No subtraction
    or numerical zeroing is used to reconstruct a connected weight.
    """
    coefficients = [[Fraction(0) for _ in range(1 << n)] for _ in range(n)]
    parity_classes = [None] * n
    for state in itertools.product(range(3), repeat=len(edges)):
        vertices = 1 << root
        odd_boundary = 0
        occupied = []
        odd_count = 0
        for label, (a, b) in zip(state, edges):
            if label:
                vertices |= (1 << a) | (1 << b)
                occupied.append((a, b))
            if label == 2:
                odd_boundary ^= (1 << a) | (1 << b)
                odd_count += 1
        if odd_boundary == 0:
            x = root
        elif odd_boundary.bit_count() == 2 and odd_boundary & (1 << root):
            x = (odd_boundary ^ (1 << root)).bit_length() - 1
        else:
            continue
        reached = 1 << root
        while True:
            old = reached
            for a, b in occupied:
                if reached & ((1 << a) | (1 << b)):
                    reached |= (1 << a) | (1 << b)
            if old == reached:
                break
        if reached != vertices:
            continue
        parity = odd_count % 2
        assert parity_classes[x] is None or parity_classes[x] == parity
        parity_classes[x] = parity
        coefficients[x][vertices] += Fraction(
            5 ** (odd_count // 2), 2 ** (vertices.bit_count() + len(occupied) - 1)
        )
    numeric = np.array([
        [float(v) * math.sqrt(5) ** parity_classes[x] for v in row]
        for x, row in enumerate(coefficients)
    ])
    return numeric, coefficients, parity_classes


class CurvatureProbe:
    def __init__(self, model, edges, root):
        self.model = model
        self.root = root
        self.paths = paths_in_tree(model.n, edges, root)
        self.hitting = np.array([
            [bool(C & sum(1 << j for j in path)) for _, _, path in self.paths]
            for C in model.masks
        ], dtype=float)
        # A constant mark and every path-hitting mark, including singletons.
        self.marks = np.column_stack((np.ones(model.full + 1), self.hitting))
        self.labels = ["constant"] + [list(path) for _, _, path in self.paths]
        self.current, self.exact_current_coefficients, self.current_parity_classes = positive_theta_current(model.n, edges, root)
        self.recursion_current_max_error = float(np.max(np.abs(self.current - model.W[:, :, root].T)))
        assert self.exact_current_coefficients[root][model.full] == Fraction(1381, 65536)
        assert self.exact_current_coefficients[root][(1 << 8) - 1] == Fraction(321, 16384)
        self.spins = np.concatenate([model.sigma[D] for D in model.masks])
        self.weight = np.concatenate([
            model.prior[D] * model.Z[D] for D in model.masks
        ])
        lengths = np.array([len(model.sigma[D]) for D in model.masks])
        self.starts = np.cumsum(np.r_[0, lengths[:-1]])
        self.exterior = model.full ^ np.array(model.masks)
        self.in_component = np.array([
            [bool(C & (1 << i)) for C in model.masks] for i in range(model.n)
        ])
        self.minimum = {"hitting": None, "B_entry": None}
        root_masks = (np.array(model.masks) & (1 << root)) != 0
        self.deletion_formula_error = max(
            float(np.max(np.abs(
                model.G[model.full][j, k]
                - model.G[model.full ^ (1 << root)][j, k]
                + model.G[model.full ^ (1 << root)][j, k] * self.hitting[root_masks, p]
                - model.B[root_masks, j, k] / (model.sqrtq[j] * model.sqrtq[k])
            )))
            for p, (j, k, _) in enumerate(self.paths)
        )
        theta = 1 / math.sqrt(5)
        self.Bmarks = np.column_stack([
            (0.0 if j == k else model.G[model.full][j, k] - theta ** (len(path) - 1))
            + theta ** (len(path) - 1) * self.hitting[:, p]
            for p, (j, k, path) in enumerate(self.paths)
        ])
        assert np.min(self.Bmarks) >= 0

    def bases(self, h):
        # Exact analytic expression evaluated in floating point. Direct positive
        # half-partition sums avoid subtracting near-saturated magnetizations.
        e = self.weight * np.exp(self.spins @ h)
        Z = np.add.reduceat(e, self.starts)
        plus = np.stack([
            np.add.reduceat(e * (self.spins[:, i] == 1), self.starts)
            for i in range(self.model.n)
        ])
        minus = np.stack([
            np.add.reduceat(e * (self.spins[:, i] == -1), self.starts)
            for i in range(self.model.n)
        ])
        fullplus = plus[:, self.model.full, None]
        fullminus = minus[:, self.model.full, None]
        negative = -0.25 * (plus[:, self.exterior] / fullplus - minus[:, self.exterior] / fullminus) ** 2
        positive = Z[self.exterior][None, :] ** 2 / (4 * fullplus * fullminus)
        return np.where(self.in_component, positive, negative)

    def record(self, h, case):
        bases = self.bases(h)
        for family, marks in (("hitting", self.marks), ("B_entry", self.Bmarks)):
            curvature = np.einsum("ic,xc,cp->ixp", bases, self.current, marks)
            unsigned = np.einsum("ic,xc,cp->ixp", np.abs(bases), self.current, marks)
            relative = np.divide(curvature, unsigned, out=np.ones_like(curvature), where=unsigned > 1e-280)
            loc = np.unravel_index(np.argmin(relative), relative.shape)
            i, x, p = (int(j) for j in loc)
            value = float(relative[loc])
            old = self.minimum[family]
            if old is None or value < old["relative_curvature"]:
                label = self.labels[p] if family == "hitting" else list(self.paths[p][:2])
                self.minimum[family] = {
                    "family": family, "case": case, "field": h.tolist(),
                    "update": i, "source_endpoint": x, "root": self.root,
                    "mark": label, "relative_curvature": value,
                    "unnormalized_curvature": float(curvature[loc]),
                    "unsigned_sum": float(unsigned[loc]),
                    "diagnostic_only": True,
                }


def main():
    edges = [(j, (j + 1) % 8) for j in range(8)] + [(0, 8), (4, 8)]
    J0 = math.asinh(0.5)
    model = previous.FiniteModel(previous.graph(9, edges, J0), np.ones(9))
    probe = CurvatureProbe(model, edges, 0)
    rng = np.random.default_rng(20261012)
    fields = [("zero", np.zeros(9)), ("TMC_H0", np.r_[np.full(8, 3 * J0 + math.log(8)), 0])]
    for amplitude in (0.25, 1.0, 2.5, 5.0):
        fields.extend((f"random_{amplitude}_{j}", rng.normal(0, amplitude, 9)) for j in range(64))
    for j, (name, h) in enumerate(fields):
        probe.record(h, name)
        if j % 64 == 0:
            print(json.dumps({"processed": j + 1, "minimum": probe.minimum}), flush=True)
    report = {
        "status": "Floating-point diagnostics only; no finite theorem or actual-average sign is proved.",
        "graph": {"vertices": 9, "edges": edges, "coupling": J0, "root": 0},
        "source_channels": "Every original endpoint x with fixed root a, repeated endpoint retained",
        "field_count": len(fields), "path_count": len(probe.paths),
        "deletion_formula_max_float_error": probe.deletion_formula_error,
        "positive_current_vs_subtractive_recursion_max_error": probe.recursion_current_max_error,
        "minimum": probe.minimum,
    }
    (HERE / "theta_hitting_diagnostic.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
