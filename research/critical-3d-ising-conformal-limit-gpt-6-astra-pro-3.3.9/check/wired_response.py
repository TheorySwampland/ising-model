"""Exact finite calibration for work/wired-response.md.

Run from this unit with:
    uv run --no-project python check/wired_response.py

All sampled Gibbs weights and tested response inequalities are rational.
The final tanh(h B) envelope is proved analytically in the note; this checker
tests its two exact DSS premises and the mixture derivative identity, rather
than approximating tanh of an irrational argument. It does not test a
three-dimensional critical scaling limit.
"""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def finite_law(n, edge, weight, ratio, pin=None):
    """Use q=e^(2J), r=e^(2h), dropping common spin-independent factors."""
    pin = {} if pin is None else pin
    z = F(0)
    moment = [F(0) for _ in range(5)]
    variable = [i for i in range(n) if i not in pin]
    for sign in product((-1, 1), repeat=len(variable)):
        spin = dict(pin)
        spin.update(zip(variable, sign))
        mass = F(1)
        for i, j, q in edge:
            if spin[i] == spin[j]:
                mass *= q
        field_exponent = sum(weight[i] for i in range(n) if spin[i] == 1)
        mass *= ratio**field_exponent
        value = sum(weight[i] * spin[i] for i in range(n))
        z += mass
        for k in range(5):
            moment[k] += mass * value**k
    return {"z": z, "moment": [x / z for x in moment]}


def source_comparator(n, edge, weight, inside):
    if any(weight[x] for x in range(n) if x not in inside):
        raise ValueError("The entire source must be inside A.")
    old = sorted(inside)
    index = {x: i for i, x in enumerate(old)}
    ghost = len(old)
    free_edge = []
    crossing = {}
    for x, y, q in edge:
        if x in inside and y in inside:
            free_edge.append((index[x], index[y], q))
        elif (x in inside) != (y in inside):
            a = index[x if x in inside else y]
            # Multiplying q adds the corresponding crossing couplings.
            crossing[a] = crossing.get(a, F(1)) * q
    wire_edge = free_edge + [(a, ghost, q) for a, q in sorted(crossing.items())]
    free_weight = [weight[x] for x in old]
    return {
        "n": ghost,
        "ghost": ghost,
        "free_edge": free_edge,
        "wire_edge": wire_edge,
        "free_weight": free_weight,
        "wire_weight": free_weight + [0],
        "crossing": crossing,
    }


def qstr(x):
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def data():
    yield ("path7", 7, [(i, i + 1) for i in range(6)],
           [0, 0, 1, 2, 1, 0, 0], {1, 2, 3, 4, 5})
    yield ("cycle8", 8, [(i, (i + 1) % 8) for i in range(8)],
           [0, 1, 0, 2, 0, 1, 0, 0], {1, 2, 3, 4, 5})
    ladder = [(2 * i, 2 * i + 1) for i in range(4)]
    ladder += [(2 * i + j, 2 * (i + 1) + j) for i in range(3) for j in range(2)]
    yield ("ladder8", 8, ladder, [0, 0, 1, 2, 0, 1, 0, 0], {2, 3, 4, 5})
    cube = [(i, i ^ (1 << b)) for i in range(8) for b in range(3)
            if i < (i ^ (1 << b))]
    yield ("cube8_face", 8, cube, [1, 2, 0, 1, 0, 0, 0, 0], {0, 1, 2, 3})
    yield ("star7_parallel_crossing", 7, [(0, i) for i in range(1, 7)],
           [0, 1, 2, 1, 0, 0, 0], {0, 1, 2, 3})


def run():
    records = []
    counts = {
        "zero_field_graph": 0,
        "positive_field_graph": 0,
        "mixture_identity": 0,
        "dss_pair": 0,
        "source_domain_rejection": 0,
    }
    for name, n, bare_edge, weight, inside in data():
        for coupling in (F(3, 2), F(2), F(3)):
            edge = [(i, j, coupling) for i, j in bare_edge]
            c = source_comparator(n, edge, weight, inside)
            free0 = finite_law(c["n"], c["free_edge"], c["free_weight"], F(1))
            actual0 = finite_law(n, edge, weight, F(1))
            wired0 = finite_law(c["n"] + 1, c["wire_edge"], c["wire_weight"], F(1))
            plus0 = finite_law(c["n"] + 1, c["wire_edge"], c["wire_weight"],
                               F(1), {c["ghost"]: 1})
            v = free0["moment"][2]
            actual_v = actual0["moment"][2]
            wired_v = wired0["moment"][2]
            boundary_mean = plus0["moment"][1]
            plus_var = plus0["moment"][2] - boundary_mean**2
            assert v > 0
            assert v <= actual_v <= wired_v <= v + boundary_mean**2
            assert wired_v == plus_var + boundary_mean**2
            assert free0["moment"][4] <= actual0["moment"][4] <= wired0["moment"][4]
            counts["zero_field_graph"] += 1
            row = {
                "name": name, "q": qstr(coupling), "v_free": qstr(v),
                "v_actual": qstr(actual_v), "v_wired": qstr(wired_v),
                "B": qstr(boundary_mean), "field": [],
            }
            for field in (F(3, 2), F(2), F(3)):
                free = finite_law(c["n"], c["free_edge"], c["free_weight"], field)
                actual = finite_law(n, edge, weight, field)
                wired = finite_law(c["n"] + 1, c["wire_edge"], c["wire_weight"], field)
                plus = finite_law(c["n"] + 1, c["wire_edge"], c["wire_weight"],
                                  field, {c["ghost"]: 1})
                minus = finite_law(c["n"] + 1, c["wire_edge"], c["wire_weight"],
                                   field, {c["ghost"]: -1})
                mf, ma, mw = (law["moment"][1] for law in (free, actual, wired))
                mp, mm = plus["moment"][1], minus["moment"][1]
                qp = (mp + mm) / 2
                ap = (mp - mm) / 2
                tanh_alpha = (plus["z"] - minus["z"]) / (plus["z"] + minus["z"])
                assert 0 <= qp <= mf
                assert 0 <= ap <= boundary_mean
                assert 0 <= tanh_alpha <= 1
                assert mw == qp + ap * tanh_alpha
                assert 0 <= mf <= ma <= mw <= mp
                assert 0 <= mw - mf <= boundary_mean * tanh_alpha
                counts["positive_field_graph"] += 1
                counts["mixture_identity"] += 1
                counts["dss_pair"] += 1
                row["field"].append({
                    "r": qstr(field), "m_free": qstr(mf), "m_actual": qstr(ma),
                    "m_wired": qstr(mw), "q_prime": qstr(qp),
                    "alpha_prime": qstr(ap), "tanh_alpha": qstr(tanh_alpha),
                })
            records.append(row)

    try:
        source_comparator(2, [(0, 1, F(2))], [1, 1], {0})
    except ValueError:
        counts["source_domain_rejection"] += 1
    else:
        raise AssertionError("An exterior source was incorrectly discarded.")

    # Exact h=0 counterexample to the discarded exterior ghost field.
    q = F(2)
    coupling_tanh = (q - 1) / (q + 1)
    assert 1 + coupling_tanh > 1
    return {
        "status": "PASS",
        "arithmetic": "exact rational physical Gibbs weights",
        "scope": "finite algebra and comparison directions; no critical amplitude",
        "counts": counts,
        "exterior_source_counterexample": {
            "q": qstr(q), "actual_local_slope": qstr(1 + coupling_tanh),
            "incorrect_zero_ghost_slope": "1",
        },
        "record": records,
    }


if __name__ == "__main__":
    result = run()
    unit = Path(__file__).resolve().parents[1]
    destination = unit / "output" / "wired-response-check.json"
    destination.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "counts": result["counts"]}))
