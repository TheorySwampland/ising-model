"""Independent exact RP-half transfer for the frozen ES counterexample.

Uses direct Hamming-distance dense cross-plane sums and four layers on one
side of the reflection plane.  The full two-end numerators are weighted
squares of conditional half sums, rather than an eight-step end-to-end
transfer.  It does not overwrite the author's program or certificate.
"""

from functools import reduce
from fractions import Fraction
from math import gcd
from pathlib import Path
import hashlib
import json


def run():
    coordinates = [(y, z) for y in range(3) for z in range(3)]
    index = {site: i for i, site in enumerate(coordinates)}
    planar_edges = [
        (i, j)
        for i, a in enumerate(coordinates)
        for j, b in enumerate(coordinates)
        if i < j and sum(abs(x - y) for x, y in zip(a, b)) == 1
    ]
    assert len(planar_edges) == 12
    states = [[2 * ((s >> i) & 1) - 1 for i in range(9)] for s in range(512)]
    weights = [5 ** sum(v[i] == v[j] for i, j in planar_edges) for v in states]
    values = []
    for v in states:
        spin = v[index[(1, 1)]]
        angular = v[index[(0, 1)]] + v[index[(2, 1)]] - v[index[(1, 0)]] - v[index[(1, 2)]]
        values.append((1, spin, angular, spin * angular))

    # V(s,t) is calculated directly from the nine individual cross edges.
    powers = [5 ** k for k in range(10)]
    cross = [[powers[9 - (s ^ t).bit_count()] for s in range(512)] for t in range(512)]
    rows = [[weights[s] * values[s][i] for s in range(512)] for i in range(4)]
    for layer in range(1, 5):
        transformed = [
            [sum(v * a for v, a in zip(cross[t], row)) for t in range(512)]
            for row in rows
        ]
        # The central plane weight is used only once when gluing the halves.
        rows = [
            [a if layer == 4 else weights[t] * a for t, a in enumerate(row)]
            for row in transformed
        ]

    totals = [sum(w * a * a for w, a in zip(weights, row)) for row in rows]
    z, ns, na, nx = totals
    mixed = sum(w * a * b for w, a, b in zip(weights, rows[1], rows[2]))
    mean = sum(w * a * b for w, a, b in zip(weights, rows[0], rows[3]))
    assert mixed == mean == 0
    assert min(totals) > 0
    common = reduce(gcd, totals)
    zr, sr, ar, xr = [a // common for a in totals]
    diff = xr * zr - sr * ar
    assert diff > 0

    author_dir = Path(__file__).resolve().parent
    original = json.loads((author_dir / 'wick_reflection_certificate.json').read_text())
    checks = {
        'common_integer_factor': str(common),
        'reduced_Z': str(zr),
        'reduced_spin_numerator': str(sr),
        'reduced_angular_numerator': str(ar),
        'reduced_bond_numerator': str(xr),
        'positive_difference_numerator': str(diff),
        'actual_reflection_norm_squared': str(Fraction(xr, zr)),
        'gaussian_wick_reflection_norm_squared': str(Fraction(sr * ar, zr * zr)),
    }
    for key, value in checks.items():
        assert original[key] == value, key
    hashes = {}
    for name in ['exact_wick_reflection.py', 'wick_reflection_certificate.json']:
        hashes[name] = hashlib.sha256((author_dir / name).read_bytes()).hexdigest()
    main_path = author_dir.parents[1] / 'work/even-sector-spectral-certificate.md'
    hashes['../../work/even-sector-spectral-certificate.md'] = hashlib.sha256(main_path.read_bytes()).hexdigest()
    return {
        'method': 'Four-step direct-Hamming half transfer, then positive central-plane gluing',
        'vertices': 9 * len(states[0]),
        'edges': 9 * len(planar_edges) + 8 * 9,
        'independent_mixed_zero': mixed,
        'independent_mean_zero': mean,
        'all_eight_exact_quantities_match_author': True,
        **checks,
        'input_sha256': hashes,
    }


if __name__ == '__main__':
    result = run()
    output = Path(__file__).with_name('independent_half_transfer_certificate.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
