"""Exact finite stencil checks for auxiliary-ward.md; not a scaling test."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def shift(x, j, s):
    y = list(x)
    y[j] += s
    return tuple(y)


def derivative(f, x, j):
    return (f(shift(x, j, 1)) - f(shift(x, j, -1))) / 2


def kernel(f, x):
    return 7 * f(x) + sum(f(shift(x, j, s)) for j in range(3) for s in (-1, 1))


def rotation(f, x, i, j):
    return x[i] * derivative(f, x, j) - x[j] * derivative(f, x, i)


def main():
    # This tests a finite basis of compactly supported sequences, evaluating
    # every point reachable by either composition of the finite stencils.
    source = list(product(range(-1, 2), repeat=3))
    output = list(product(range(-3, 4), repeat=3))
    count = 0
    for y in source:
        f = lambda x, y=y: F(int(x == y))
        bf = lambda x: kernel(f, x)
        for i in range(3):
            for j in range(i + 1, 3):
                mf = lambda x, i=i, j=j: rotation(f, x, i, j)
                for x in output:
                    assert rotation(bf, x, i, j) == kernel(mf, x)
                    count += 1

    # phi_x = k_x * log(2)/2; tanh(phi_x) is exactly rational.
    k = [0, 1, 2, 0]
    tanh = [F(2**n - 1, 2**n + 1) for n in k]
    potential_defect_over_L = sum(tanh[x] * F(k[(x + 1) % 4] - k[(x - 1) % 4], 2) for x in range(4))
    assert potential_defect_over_L == F(1, 30)
    report = {
        "scope": "exact finite stencil and nonlinear configuration; no continuum inference",
        "kernel": "B=7I+A, a=1, beta=1",
        "basis_function_count": len(source),
        "rotation_component_count": 3,
        "matrix_element_assertion_count": count,
        "commutator_status": "all exact assertions passed",
        "periodic_line_configuration_over_L": k,
        "L": "log(2)/2",
        "sum_tanh_phi_D_phi_over_L": str(potential_defect_over_L),
        "W_translation_over_L": str(-potential_defect_over_L),
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
