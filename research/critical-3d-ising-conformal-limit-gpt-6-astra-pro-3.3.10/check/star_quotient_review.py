"""Independent exact finite review of the seven-spin polar/contact quotient.

Run from any directory with `uv run --no-project python <this file>`.
Only Python's standard library is used. The analytic all-beta proof and
continuum estimates are in work/virial-transfer.md and its review; the
temperature checks here are finite witnesses, not critical asymptotics.
"""

from fractions import Fraction as Q
from itertools import permutations, product
import json
from pathlib import Path


SITES = [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0),
         (0, -1, 0), (0, 0, 1), (0, 0, -1)]
CONFIG = list(product((-1, 1), repeat=7))
NAMES = ("A0", "A1", "A2", "A3", "B0", "B1")


def basis(sig):
    d = [sig[1 + 2*i] - sig[2 + 2*i] for i in range(3)]
    s = [sig[1 + 2*i] + sig[2 + 2*i] for i in range(3)]
    p = [sig[1 + 2*i] * sig[2 + 2*i] for i in range(3)]
    ans = [[] for _ in NAMES]
    for i in range(3):
        j, k = [j for j in range(3) if j != i]
        vals = (sig[0]*d[i], sig[0]*d[i]*(p[j] + p[k]),
                sig[0]*d[i]*p[j]*p[k], sig[0]*d[i]*s[j]*s[k],
                d[i]*(s[j] + s[k]), d[i]*(s[j]*p[k] + s[k]*p[j]))
        for out, val in zip(ans, vals):
            out.append(val)
    return ans


def rank(rows):
    mat = [[Q(x) for x in row] for row in rows]
    r = 0
    for c in range(len(mat[0])):
        pivot = next((k for k in range(r, len(mat)) if mat[k][c]), None)
        if pivot is None:
            continue
        mat[r], mat[pivot] = mat[pivot], mat[r]
        v = mat[r][c]
        mat[r] = [x/v for x in mat[r]]
        for k in range(len(mat)):
            if k != r and mat[k][c]:
                v = mat[k][c]
                mat[k] = [x - v*y for x, y in zip(mat[k], mat[r])]
        r += 1
    return r


def group_review():
    char_sum = 0
    tests = 0
    for perm in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            # g e_j = signs[j] e_perm[j]; index action on the six leaves.
            site_map = [0] * 7
            for j in range(3):
                for side in (0, 1):
                    sign = (1 if side == 0 else -1) * signs[j]
                    site_map[1 + 2*j + side] = 1 + 2*perm[j] + (sign < 0)
            seen, cycles = set(), 0
            for start in range(1, 7):
                if start not in seen:
                    cycles += 1
                    cur = start
                    while cur not in seen:
                        seen.add(cur)
                        cur = site_map[cur]
            trace_vec = sum(signs[j] for j in range(3) if perm[j] == j)
            # The fixed center chooses the parity of an invariant subset.
            char_sum += trace_vec * 2**cycles
            for sig in CONFIG:
                moved = [0] * 7
                for old, new in enumerate(site_map):
                    moved[new] = sig[old]
                a, b = basis(sig), basis(moved)
                for m in range(6):
                    for j in range(3):
                        assert b[m][perm[j]] == signs[j] * a[m][j]
                        tests += 1
    multiplicity = Q(char_sum, 48)
    assert multiplicity == 6
    matrix_rank = rank([[basis(sig)[m][0] for m in range(6)] for sig in CONFIG])
    assert matrix_rank == 6
    return {"group_order": 48, "polar_multiplicity": int(multiplicity),
            "basis_rank": matrix_rank, "equivariance_checks": tests}


def mean(t, leaves):
    # h is even; t = tanh(2 beta).
    h = sum(leaves)
    if h == 0:
        return Q(0)
    v = Q(0)
    for _ in range(abs(h)//2):
        v = (v + t)/(1 + v*t)
    return v if h > 0 else -v


def projection_review():
    count = contact_count = 0
    witness = []
    for t in (Q(1, 5), Q(3, 5), Q(4, 5)):
        t4 = 2*t/(1+t*t)
        alpha, gamma = t4/8+t/4, t4/8-t/4
        assert gamma == -t**3/(4*(1+t*t)) and gamma != 0
        coeff = ((alpha, gamma), (alpha+gamma, alpha+gamma),
                 (gamma, alpha), (2*(alpha+gamma), 2*(alpha+gamma)))
        for sig in CONFIG:
            m = mean(t, sig[1:])
            vals = basis(sig)
            for c in range(4):
                for i in range(3):
                    projected = m*sig[0]*vals[c][i]
                    rhs = coeff[c][0]*vals[4][i] + coeff[c][1]*vals[5][i]
                    assert projected == rhs
                    count += 1
        for leaves in product((-1, 1), repeat=6):
            m = mean(t, leaves)
            for c in range(4):
                for i in range(3):
                    total = Q(0)
                    for center in (-1, 1):
                        vals = basis((center,) + leaves)
                        e = vals[c][i] - m*center*vals[c][i]
                        total += (1 + center*m)*e/2
                    assert total == 0
                    contact_count += 1
        witness.append({"tanh_2beta": str(t), "alpha": str(alpha), "gamma": str(gamma)})
    return {"projection_checks": count, "conditional_contact_checks": contact_count,
            "temperature_witness": witness}


def orbit_review():
    result = {}
    full_orbit_map = {}
    for name in NAMES:
        m = NAMES.index(name)
        by_orbit = {}
        for mask in range(1 << 7):
            sub = [j for j in range(7) if mask & (1 << j)]
            coefficient = Q(sum(basis(sig)[m][0] * prod(sig[j] for j in sub)
                                for sig in CONFIG), len(CONFIG))
            if not coefficient:
                continue
            coords = sorted(SITES[j] for j in sub)
            anchor = coords[0]
            key = tuple(tuple(x[k]-anchor[k] for k in range(3)) for x in coords)
            by_orbit[key] = by_orbit.get(key, Q(0)) + coefficient
        nonzero = [(key, str(v)) for key, v in by_orbit.items() if v]
        if name in ("A0", "B0"):
            assert not nonzero
        else:
            assert nonzero  # These classes survive the divergence-only quotient.
        full_orbit_map[name] = by_orbit
        result[name] = {"nonzero_translation_orbit_sum_count": len(nonzero),
                        "orbit_sum": nonzero}
    orbit_union = set().union(*(set(v) for v in full_orbit_map.values()))
    orbit_rank = rank([[full_orbit_map[name].get(key, Q(0)) for name in NAMES]
                       for key in sorted(orbit_union)])
    assert orbit_rank == 4
    result["total_quotient_rank"] = orbit_rank
    return result


def prod(xs):
    answer = 1
    for x in xs:
        answer *= x
    return answer


def main():
    report = {"status": "passed", "configuration_count": len(CONFIG),
              "group": group_review(), "DLR": projection_review(),
              "divergence_quotient": orbit_review(),
              "scope": "Exact finite algebra and three rational-temperature witnesses; no critical estimate is tested."}
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "group": report["group"],
                      "projection_checks": report["DLR"]["projection_checks"],
                      "conditional_contact_checks": report["DLR"]["conditional_contact_checks"],
                      "output": str(out)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
