"""Exact recursive certificates for actual pair-Ising sources on free trees.

This supplements tree-even-mode-probe.py. The all-integer/rational checks compare
centered regular-leaf recurrences with the generic subtree merge recursion. The
latter was separately calibrated against direct original-spin/replica sums.
Decimal large-depth output is exploratory evaluation, not interval arithmetic.
"""
from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json


def load_generic():
    path = Path(__file__).with_name("tree-even-mode-probe.py")
    spec = spec_from_file_location("tree_even_generic", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def centered_leaf(one):
    zero = one - one
    return {"r": one, "C": one, "H": one, "U": 2*one,
            "K": 2*one, "L": zero, "V": zero}


def centered_step(old, b, t):
    r, C, H, U, K, L, V = (old[k] for k in ("r", "C", "H", "U", "K", "L", "V"))
    p = (1 + t*t) / 2
    v = t*t / p
    D = v*H - t*t*r*r
    return {
        "r": b*t*r,
        "C": b*C + b*(b-1)*t*t*r*r,
        "H": b*v*H + b*(b-1)*t*t*r*r,
        "U": b*t*U + 2*b*(b*b-1)*t**3*r**3,
        "K": b*K + 4*b*(b-1)*t*t*r*U
             + 2*b*(b-1)*(b*b+b-3)*t**4*r**4,
        "L": b*t*L + 2*b*(b-1)*t*r*D,
        "V": b*V + 4*b*(b-1)*t*t*r*L
             + 4*b*(b-1)**2*t*t*r*r*D + 2*b*(b-1)*D*D,
    }


def compare_to_generic(s, raw):
    assert s["r"] == raw["r"] == raw["spin"][1]
    assert s["C"] == raw["m"] == raw["spin"][2]
    assert s["H"] == raw["r2"]
    assert s["U"] == 3*s["r"]*s["C"] - raw["spin"][3]
    assert s["K"] == 3*s["C"]**2 - raw["spin"][4]
    assert s["L"] == raw["u"] - s["C"]*s["r"]
    assert s["V"] == raw["m2"] - s["C"]**2


def normalized(s):
    delta = s["K"] / (2*s["C"]**2)
    even = s["V"] / s["C"]**2
    return {"delta": delta, "even_variance": even,
            "source_variance": delta + 2*even,
            "ratio": 1 + 4*s["V"]/s["K"]}


def rational_record(s):
    return {key: str(value) for key, value in s.items()}


def exact_comparisons(generic):
    cases = [(2, Fraction(3, 5), 8), (3, Fraction(2, 5), 4), (5, Fraction(1, 4), 3)]
    out = []
    binary = []
    for b, t, max_depth in cases:
        s = centered_leaf(Fraction(1))
        raw = generic.leaf(Fraction(1), Fraction(1))
        compare_to_generic(s, raw)
        for depth in range(1, max_depth+1):
            s = centered_step(s, b, t)
            nxt = generic.leaf(Fraction(0), Fraction(1))
            for _ in range(b):
                nxt = generic.merge(nxt, raw, t)
            raw = nxt
            compare_to_generic(s, raw)
            if b == 2:
                row = normalized(s)
                binary.append({"depth": depth, "vertices": 2**(depth+1)-1,
                               "leaves": 2**depth, **rational_record(row),
                               "three_V_minus_K": str(3*s["V"] - s["K"])})
                if depth <= 5:
                    assert row["ratio"] < Fraction(7, 3)
                if depth == 6:
                    assert row["ratio"] == Fraction(
                        51751429856444685400925536120241,
                        22113085611404703300185221755527)
                    assert 3*s["V"] - s["K"] == Fraction(
                        473794856449160295915577417762816,
                        34726991488323271274566650390625)
                    assert row["ratio"] > Fraction(7, 3)
        out.append({"branch": b, "t": str(t), "depths_checked": max_depth,
                    "all_seven_centered_moments_match_generic": True})
    return out, binary


def supercritical_constants(b, t):
    p = (1 + t*t)/2
    lam = b*t
    assert lam**4 > b and lam > 1 and b*p > 1
    d = b*t*t*(1-p)/(b*p-1)
    u = 2*(b*b-1)*t*t/(lam*lam-1)
    ell = 2*(b-1)*d/(lam*lam-1)
    numerator_K = (4*b*(b-1)*t*t*u
                   + 2*b*(b-1)*(b*b+b-3)*t**4)
    numerator_V = (4*b*(b-1)*t*t*ell
                   + 4*b*(b-1)**2*t*t*d + 2*b*(b-1)*d*d)
    return {"d": d, "u": u, "ell": ell,
            "k": numerator_K/(lam**4-b), "v": numerator_V/(lam**4-b),
            "ratio": 1 + 4*numerator_V/numerator_K}


def targeted_depths():
    one = Decimal(1)
    t = Decimal(3)/5
    s = centered_leaf(one)
    limit = supercritical_constants(2, t)
    depths = {6, 12, 24, 48, 96, 192, 384}
    out = []
    for depth in range(1, max(depths)+1):
        s = centered_step(s, 2, t)
        if depth in depths:
            row = normalized(s)
            out.append({"branch": 2, "t": "3/5", "profile": "leaf",
                        "depth": depth, "vertices": str(2**(depth+1)-1),
                        "leaves": str(2**depth),
                        **rational_record(row),
                        "ratio_minus_proved_limit": str(row["ratio"]-limit["ratio"])})
    return out


def main():
    generic = load_generic()
    comparisons, binary = exact_comparisons(generic)
    constants = supercritical_constants(2, Fraction(3, 5))
    assert constants["ratio"] == Fraction(108509, 26973)
    assert constants["ratio"] > 4
    with localcontext() as ctx:
        ctx.prec = 100
        deep = targeted_depths()
    result = {
        "scope": "actual finite free pair-Ising trees; leaf weights one, interior weights zero",
        "geometric_limit": "bounded degree does not assert unit-edge cubic-lattice embedding",
        "exact_generic_crosschecks": comparisons,
        "binary_exact_depths": binary,
        "fixed_t_supercritical_constants": rational_record(constants),
        "decimal_precision": 100,
        "targeted_large_depth_evaluation": deep,
        "numeric_status": "Decimal output corroborates formulas; exact recurrences and rational inequalities supply certificates",
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"output": str(path), "all_exact_assertions_pass": True,
                      "first_binary_depth_above_seven_thirds": 6,
                      "proved_fixed_t_limit": str(constants["ratio"]),
                      "last_targeted_ratio": deep[-1]["ratio"]}))


if __name__ == "__main__":
    main()

