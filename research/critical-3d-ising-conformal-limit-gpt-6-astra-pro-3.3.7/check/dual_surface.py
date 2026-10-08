"""Exact finite check for the free-Ising/gauge chain-complex dictionary.

Run with uv run python check/dual_surface.py. No optional dependency is used.
The proof is in work/dual-surface.md; this check exhausts the cube and
independently computes the box/cavity boundary ranks over F_2.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


def rank_f2(columns):
    pivot = {}
    for value in columns:
        while value:
            bit = value.bit_length() - 1
            if bit not in pivot:
                pivot[bit] = value
                break
            value ^= pivot[bit]
    return len(pivot)


def box_cell(n, dimension):
    result = []
    for varied in combinations(range(3), dimension):
        varied = set(varied)
        choices = [range(n) if axis in varied else range(n + 1)
                   for axis in range(3)]
        for base in product(*choices):
            result.append(tuple((base[axis], base[axis] + (axis in varied))
                                for axis in range(3)))
    return sorted(result)


def cell_boundary(cell):
    result = []
    for axis, (lo, hi) in enumerate(cell):
        if lo != hi:
            for endpoint in (lo, hi):
                face = list(cell)
                face[axis] = (endpoint, endpoint)
                result.append(tuple(face))
    return result


def chain(n, remove_central_cube=False):
    cells = [box_cell(n, degree) for degree in range(4)]
    if remove_central_cube:
        assert n == 3
        cells[3].remove(((1, 2), (1, 2), (1, 2)))
    boundary = [None]
    for degree in range(1, 4):
        index = {cell: j for j, cell in enumerate(cells[degree - 1])}
        boundary.append([sum(1 << index[face] for face in cell_boundary(cell))
                         for cell in cells[degree]])
    for degree in (2, 3):
        for column in boundary[degree]:
            image = 0
            for bit, previous in enumerate(boundary[degree - 1]):
                if (column >> bit) & 1:
                    image ^= previous
            assert image == 0
    ranks = [0] + [rank_f2(boundary[d]) for d in range(1, 4)]
    result = {
        "cell_count": [len(c) for c in cells],
        "boundary_rank": ranks[1:],
        "b0": len(cells[0]) - ranks[1],
        "b1": len(cells[1]) - ranks[1] - ranks[2],
        "b2": len(cells[2]) - ranks[2] - ranks[3],
        "b3": len(cells[3]) - ranks[3],
        "gauge_kernel_dimension": len(cells[2]) - ranks[2],
    }
    return cells, boundary, result


def apply_f2(columns, value):
    output = 0
    for bit, column in enumerate(columns):
        if (value >> bit) & 1:
            output ^= column
    return output


def polynomial_value(poly, u):
    return sum(Fraction(coefficient) * u ** degree
               for degree, coefficient in poly.items())


def main():
    cells, boundary, cube = chain(1)
    assert cube["cell_count"] == [8, 12, 6, 1]
    assert cube["boundary_rank"] == [7, 5, 1]
    source_poly = {}
    coset_representative = {}
    even = []
    for q in range(1 << len(cells[1])):
        source = apply_f2(boundary[1], q)
        source_poly.setdefault(source, Counter())[q.bit_count()] += 1
        coset_representative.setdefault(source, q)
        if not source:
            even.append(q)
    assert len(source_poly) == 128
    assert all(sum(poly.values()) == 32 for poly in source_poly.values())
    assert source_poly[0] == Counter({0: 1, 4: 6, 6: 16, 8: 9})

    curvature_count = Counter(apply_f2(boundary[2], eta)
                              for eta in range(1 << len(cells[2])))
    assert set(curvature_count) == set(even)
    assert set(curvature_count.values()) == {2}

    # Every spin-source syndrome is exactly its twisted gauge coset.
    for source, gamma in coset_representative.items():
        gauge_poly = Counter()
        for eta in range(1 << len(cells[2])):
            q = gamma ^ apply_f2(boundary[2], eta)
            assert apply_f2(boundary[1], q) == source
            gauge_poly[q.bit_count()] += 1
        assert gauge_poly == Counter({degree: 2 * count
                                      for degree, count in source_poly[source].items()})

    origin = cells[0].index(((0, 0), (0, 0), (0, 0)))
    incident = [edge for edge, column in enumerate(boundary[1])
                if (column >> origin) & 1]
    assert len(incident) == 3
    e1, e2, e3 = incident
    first_poly = Counter()
    third_poly = Counter()
    joint_poly = Counter()
    for q in even:
        bits = [(q >> edge) & 1 for edge in incident]
        assert sum(bits) in (0, 2)
        first = bits[0] * bits[1]
        third = bits[2]
        first_poly[q.bit_count()] += first
        third_poly[q.bit_count()] += third
        joint_poly[q.bit_count()] += first * third
    first_poly = +first_poly
    third_poly = +third_poly
    joint_poly = +joint_poly
    assert first_poly == Counter({4: 1, 6: 4, 8: 3})
    assert third_poly == Counter({4: 2, 6: 8, 8: 6})
    assert not joint_poly

    # Independent spin enumeration at an exact rational HT parameter.
    u = Fraction(1, 5)
    spin_weight = []
    for s in range(1 << len(cells[0])):
        weight = Fraction(1)
        for edge_vertices in boundary[1]:
            sign = -1 if (s & edge_vertices).bit_count() & 1 else 1
            weight *= 1 + u * sign
        spin_weight.append(weight)
    z_spin_reduced = sum(spin_weight)
    z_ht = polynomial_value(source_poly[0], u)
    assert z_spin_reduced == (1 << len(cells[0])) * z_ht
    for source in range(1 << len(cells[0])):
        moment = sum(weight * (-1 if (s & source).bit_count() & 1 else 1)
                     for s, weight in enumerate(spin_weight)) / z_spin_reduced
        expected = (polynomial_value(source_poly[source], u) / z_ht
                    if source in source_poly else Fraction(0))
        assert moment == expected

    _, _, filled = chain(3)
    _, _, hollow = chain(3, remove_central_cube=True)
    assert filled["cell_count"] == [64, 144, 108, 27]
    assert hollow["cell_count"] == [64, 144, 108, 26]
    assert filled["boundary_rank"] == [63, 81, 27]
    assert hollow["boundary_rank"] == [63, 81, 26]
    assert filled["b2"] == 0 and hollow["b2"] == 1
    assert filled["gauge_kernel_dimension"] == hollow["gauge_kernel_dimension"] == 27

    a = polynomial_value(first_poly, u) / z_ht
    report = {
        "status": "exact checks passed",
        "cube": cube,
        "cycle_polynomial": dict(sorted(source_poly[0].items())),
        "increasing_event_polynomial": dict(sorted(first_poly.items())),
        "third_edge_polynomial": dict(sorted(third_poly.items())),
        "joint_event_polynomial": dict(sorted(joint_poly.items())),
        "source_syndromes_checked": len(source_poly),
        "spin_moments_checked_at_u_one_fifth": len(spin_weight),
        "curvature_multiplicity": 2,
        "negative_covariance_at_u_one_fifth": str(-2 * a * a),
        "filled_box": filled,
        "one_cell_cavity": hollow,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
