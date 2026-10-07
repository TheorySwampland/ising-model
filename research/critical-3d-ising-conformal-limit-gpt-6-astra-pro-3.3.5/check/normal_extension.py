"""Exact native-cut geometry checks for work/normal-extension.md.

Run with:
    uv run python check/normal_extension.py

No sampling experiment is used as a universal rank or regularity proof.
Only standard-library exact rational arithmetic is required.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


Vector = tuple[Fraction | int, ...]
Point = tuple[Fraction | int, Fraction | int, Fraction | int]

NORMALS: tuple[Point, ...] = (
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, 1),
    (1, 1, 0),
    (1, -1, 0),
    (1, 0, 1),
    (1, 0, -1),
    (0, 1, 1),
    (0, 1, -1),
)


def dot(a: Vector, b: Vector) -> Fraction:
    return sum((Fraction(x) * Fraction(y) for x, y in zip(a, b)), Fraction())


def rank(columns: list[Vector]) -> int:
    if not columns:
        return 0
    rows = [
        [Fraction(column[i]) for column in columns]
        for i in range(len(columns[0]))
    ]
    pivot_row = 0
    for j in range(len(columns)):
        pivot = next(
            (i for i in range(pivot_row, len(rows)) if rows[i][j]), None
        )
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][j]
        rows[pivot_row] = [x / scale for x in rows[pivot_row]]
        for i in range(pivot_row + 1, len(rows)):
            scale = rows[i][j]
            if scale:
                rows[i] = [
                    x - scale * y
                    for x, y in zip(rows[i], rows[pivot_row])
                ]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def native_cut_columns(points: tuple[Point, ...]) -> list[Vector]:
    """One orientation of each normal suffices after total translations."""
    columns: list[Vector] = []
    for coordinate in range(3):
        columns.append(
            tuple(
                int(k == coordinate)
                for _point in points
                for k in range(3)
            )
        )
    for normal in NORMALS:
        levels = [dot(normal, point) for point in points]
        ordered = sorted(set(levels))
        for threshold in ordered[:-1]:
            columns.append(
                tuple(
                    normal[k] if level > threshold else 0
                    for level in levels
                    for k in range(3)
                )
            )
    return columns


def coordinate_generic(points: tuple[Point, ...]) -> bool:
    return all(
        len({point[i] for point in points}) == len(points)
        for i in range(3)
    )


def json_point(point: Point) -> list[str]:
    return [str(Fraction(x)) for x in point]


def main() -> None:
    signs = tuple(product((-1, 1), repeat=2))
    rectangle = tuple((2 * sigma, tau, 0) for sigma, tau in signs)
    columns = native_cut_columns(rectangle)
    rectangle_rank = rank(columns)
    assert rectangle_rank == 11

    missing = tuple(
        entry
        for sigma, tau in signs
        for entry in (0, 0, sigma * tau)
    )
    assert all(dot(missing, column) == 0 for column in columns)
    assert rank(columns + [missing]) == 12

    # A concrete vector inside the rank-11 space nevertheless breaks every
    # coordinate projection tie. This checks the geometry behind Section 8.
    escape = tuple(
        entry
        for sigma, tau in signs
        for entry in (tau, sigma, sigma + 2 * tau)
    )
    assert rank(columns + [escape]) == rectangle_rank
    epsilon = Fraction(1, 10)
    escaped = tuple(
        tuple(
            Fraction(point[k]) + epsilon * escape[3 * label + k]
            for k in range(3)
        )
        for label, point in enumerate(rectangle)
    )
    assert coordinate_generic(escaped)
    assert rank(native_cut_columns(escaped)) == 12

    cube = tuple(product((-1, 1), repeat=3))
    histogram: Counter[int] = Counter()
    representative: dict[int, tuple[Point, ...]] = {}
    for sample in combinations(cube, 4):
        sample_rank = rank(native_cut_columns(sample))
        histogram[sample_rank] += 1
        representative.setdefault(sample_rank, sample)
    assert sum(histogram.values()) == 70

    # Exhaustive finite two-point check; the universal statement has a
    # separate three-normal proof in the manuscript.
    two_point_count = 0
    for displacement in product(range(-2, 3), repeat=3):
        if displacement == (0, 0, 0):
            continue
        sample = ((0, 0, 0), displacement)
        assert rank(native_cut_columns(sample)) == 6
        two_point_count += 1

    output = {
        "status": "passed",
        "arithmetic": "exact fractions; no floating point",
        "normal_count_up_to_sign": len(NORMALS),
        "rectangle": {
            "points": [json_point(point) for point in rectangle],
            "column_count_with_translations": len(columns),
            "rank": rectangle_rank,
            "ambient_dimension": 12,
            "null_covector": list(missing),
            "null_covector_annihilates_every_column": True,
            "rank_after_adding_null_covector": 12,
        },
        "escape": {
            "vector": list(escape),
            "belongs_to_rectangle_cut_span": True,
            "epsilon": str(epsilon),
            "points": [json_point(point) for point in escaped],
            "all_coordinate_projections_distinct": True,
            "rank": 12,
        },
        "cube_four_point_scan": {
            "sample_count": 70,
            "rank_histogram": dict(sorted(histogram.items())),
            "representative_per_rank": {
                str(k): [json_point(point) for point in sample]
                for k, sample in sorted(representative.items())
            },
            "scope": "all 4-element subsets of the eight cube vertices only",
        },
        "two_point_scan": {
            "sample_count": two_point_count,
            "every_rank_equals_six": True,
            "scope": "nonzero displacements in {-2,-1,0,1,2}^3 only",
        },
        "limitation": (
            "Finite checks do not establish a universal rank classification "
            "or any analytic regularity theorem."
        ),
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(
        {
            "status": output["status"],
            "rectangle_rank": rectangle_rank,
            "escaped_rank": 12,
            "cube_rank_histogram": dict(sorted(histogram.items())),
            "two_point_cases": two_point_count,
            "output": str(path),
        },
        ensure_ascii=False,
    ))


if __name__ == "__main__":
    main()
