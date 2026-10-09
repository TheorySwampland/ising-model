"""Exact checks for Ising 3.3.7, batch 009, Lee--Yang quadratic-tilt flow.

No previous checker or exploratory search is executed. The historical exploratory
program is retained as data, with its original output, for reproducibility.
All checks performed by main() use the Python standard library and exact Fractions.
"""

from __future__ import annotations
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path
import platform
import traceback

EXPLORATORY_PROGRAM = """import itertools, math, random, json, pathlib, datetime
rng=random.Random(337009)
records=[]
found=None
for n in [3,4,5,6,7,8]:
 sps=list(itertools.product([-1,1],repeat=n))
 for trial in range(1500):
  b=[10**rng.uniform(-2,2) for _ in range(n)]
  edges=[(i,j,10**rng.uniform(-3,1)) for i in range(n) for j in range(i+1,n) if rng.random()<0.5]
  energy=[sum(k*s[i]*s[j] for i,j,k in edges) for s in sps]
  em=max(energy); wt=[math.exp(e-em) for e in energy]; zn=sum(wt)
  vals=[sum(w*x for w,x in zip(b,s)) for s in sps]
  v=sum(w*x*x for w,x in zip(wt,vals))/zn
  moments=[sum(w*(x/math.sqrt(v))**r for w,x in zip(wt,vals))/zn for r in [2,4,6]]
  f=2*moments[1]**2-moments[2]-moments[1]
  if f < -1e-7:
   found={'n':n,'trial':trial,'b':b,'edges':edges,'moments':moments,'f':f}
   break
 if found: break
 records.append({'n':n,'trials':1500})
out={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'purpose':'Exploratory rank-one tilt derivative; float witness only, not proof','seed':337009,'completed':records,'found':found}
pathlib.Path('/tmp/ising337-ly009-rankone-explore.json').write_text(json.dumps(out,indent=2)+'\\n')
print(json.dumps(out,indent=2))
"""

EXPLORATORY_OUTPUT = {
    "at": "2026-10-09T10:35:21.863424+00:00",
    "purpose": "Exploratory rank-one tilt derivative; float witness only, not proof",
    "seed": 337009,
    "completed": [{"n": n, "trials": 1500} for n in [3, 4, 5, 6, 7, 8]],
    "found": None,
}

CHECKS: list[str] = []


def require(condition, label):
    if not condition:
        raise AssertionError(label)
    CHECKS.append(label)


# Multivariate rational polynomials, four variables.
def poly(x):
    if isinstance(x, dict):
        return x
    return {} if not x else {(0, 0, 0, 0): F(x)}


def add(*args):
    out = defaultdict(F)
    for p in args:
        for k, v in poly(p).items():
            out[k] += v
    return {k: v for k, v in out.items() if v}


def neg(p):
    return {k: -v for k, v in poly(p).items()}


def sub(p, q):
    return add(p, neg(q))


def mul(*args):
    out = poly(1)
    for p in args:
        new = defaultdict(F)
        for k, v in out.items():
            for ell, w in poly(p).items():
                new[tuple(a + b for a, b in zip(k, ell))] += v * w
        out = {k: v for k, v in new.items() if v}
    return out


def power(p, n):
    out = poly(1)
    for _ in range(n):
        out = mul(out, p)
    return out


def variable(i):
    k = [0] * 4
    k[i] = 1
    return {tuple(k): F(1)}


def derivative(p, i):
    out = {}
    for k, v in p.items():
        if k[i]:
            new = list(k)
            new[i] -= 1
            out[tuple(new)] = v * k[i]
    return out


def polynomial_checks():
    a, r, tau, u = [variable(i) for i in range(4)]
    b = add(1, mul(F(-5, 2), r), mul(F(3, 2), power(r, 2)))
    c = sub(1, mul(F(3, 2), power(r, 2)))
    bp = derivative(b, 1)
    require(sub(sub(b, mul(r, bp)), c) == {}, "b-r*b'=c, polynomial identity")

    numerator = mul(a, r)
    denominator = sub(a, mul(b, tau))
    numerator_dot = add(mul(r, sub(b, c)), mul(a, u))
    a_denominator_dot = sub(
        mul(a, sub(b, c)),
        mul(bp, tau, add(mul(r, b), mul(a, u))),
    )
    cleared = sub(
        mul(a, numerator_dot, denominator),
        mul(numerator, a_denominator_dot),
    )
    expected = mul(power(a, 2), sub(a, mul(c, tau)), u)
    require(sub(cleared, expected) == {}, "LYS20 cleared derivative, polynomial identity")

    v, m4, m6 = [variable(i) for i in range(3)]
    k4 = sub(m4, mul(3, power(v, 2)))
    k6 = add(m6, mul(-15, m4, v), mul(30, power(v, 3)))
    v_dot = mul(F(1, 2), sub(m4, power(v, 2)))
    m4_dot = mul(F(1, 2), sub(m6, mul(m4, v)))
    k4_dot_raw = sub(m4_dot, mul(6, v, v_dot))
    k4_dot_cumulant = add(mul(F(1, 2), k6), mul(4, v, k4))
    require(sub(k4_dot_raw, k4_dot_cumulant) == {}, "LYS13 kappa4 flow, polynomial identity")

    deficit_numerator = sub(mul(3, power(v, 2)), m4)
    raw_cleared = add(
        power(m4, 2),
        mul(F(-1, 2), v, m6),
        mul(F(-1, 2), m4, power(v, 2)),
    )
    spectrum_cleared = add(
        mul(2, power(v, 2), deficit_numerator),
        power(deficit_numerator, 2),
        mul(F(-1, 2), v, k6),
    )
    require(sub(raw_cleared, spectrum_cleared) == {}, "LYS14 D flow, polynomial identity")
    return {"polynomial_identities": 4}


def finite_law(n, edges, source):
    weights = []
    for signs in itertools.product([-1, 1], repeat=n):
        weight = F(1)
        for i, j, t in edges:
            weight *= 1 + t * signs[i] * signs[j]
        value = sum((b * s for b, s in zip(source, signs)), F(0))
        weights.append((value, weight))
    z = sum((w for _, w in weights), F(0))
    law = defaultdict(F)
    for x, w in weights:
        law[x] += w / z
    return dict(law), len(weights)


def moment(law, k):
    return sum((w * x**k for x, w in law.items()), F(0))


def finite_ising_checks():
    cube_vertices = list(itertools.product([0, 1], repeat=3))
    cube_edges = [
        (i, j)
        for i in range(8)
        for j in range(i + 1, 8)
        if sum(abs(a - b) for a, b in zip(cube_vertices[i], cube_vertices[j])) == 1
    ]
    graphs = [
        ("one_spin", 1, []),
        ("one_edge", 2, [(0, 1)]),
        ("path_three", 3, [(0, 1), (1, 2)]),
        ("square", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("cube", 8, cube_edges),
    ]
    rows = []
    atoms = 0
    for name, n, pairs in graphs:
        edges = [(i, j, F(k % 3 + 1, 5)) for k, (i, j) in enumerate(pairs)]
        for source_name, source in [
            ("uniform", [F(1)] * n),
            ("inhomogeneous_positive", [F(i + 1, n) for i in range(n)]),
        ]:
            law, count = finite_law(n, edges, source)
            atoms += count
            v, m4, m6 = [moment(law, k) for k in [2, 4, 6]]
            require(moment(law, 1) == 0 and v > 0, f"{name}/{source_name}: symmetry and variance")
            n4, n6 = m4 / v**2, m6 / v**3
            d = 3 - n4
            p2 = d / 3
            p3 = (n6 - 15 * n4 + 30) / 30
            require(0 < d <= 2, f"{name}/{source_name}: actual deficit range")
            require(p3 >= p2**2, f"{name}/{source_name}: lower power-sum bound")
            require(p3 >= 0 and p3**2 <= p2**3, f"{name}/{source_name}: upper power-sum bound")

            # d/ds of normalized E_s X^4/(E_s X^2)^2 at s=0,
            # computed from raw normalized sixth/fourth moments.
            d_dot_raw = n4**2 - F(1, 2) * n6 - F(1, 2) * n4
            d_dot_spectrum = 2 * d + d**2 - 15 * p3
            require(d_dot_raw == d_dot_spectrum, f"{name}/{source_name}: independent moment flow")
            rows.append(
                {
                    "graph": name,
                    "vertices": n,
                    "source": source_name,
                    "raw_variance": str(v),
                    "D0": str(d),
                    "P3": str(p3),
                    "D_prime_0": str(d_dot_raw),
                }
            )
    return {"finite_models": len(rows), "spin_atoms_enumerated": atoms, "rows": rows}


def gaussian_even_moment(variance, k):
    if k == 0:
        return F(1)
    assert k % 2 == 0
    factorial = 1
    for j in range(1, k, 2):
        factorial *= j
    return factorial * variance ** (k // 2)


def one_factor_checks():
    rows = []
    for p in [F(1, 10), F(1, 4), F(1, 2), F(2, 3)]:
        g = 1 - p
        density_const = 1 - p / (2 * g)
        density_quad = p / (2 * g**2)
        for s in [F(0), F(1, 7), F(1, 2), F(3, 4), F(1)]:
            a = 1 - s * g
            c = a + p * s / 2
            gaussian = g / a
            atom = p / (a * c)
            normalization = density_const + density_quad * gaussian
            require(density_const >= 0 and a > 0 and normalization > 0, f"one factor {p}/{s}: actual density")
            raw_moments = {
                k: (
                    density_const * gaussian_even_moment(gaussian, k)
                    + density_quad * gaussian_even_moment(gaussian, k + 2)
                )
                / normalization
                for k in [2, 4, 6]
            }
            require(raw_moments[2] == gaussian + atom, f"one factor {p}/{s}: variance by integration")
            require(raw_moments[4] == 3 * gaussian**2 + 6 * atom * gaussian, f"one factor {p}/{s}: fourth by integration")
            require(raw_moments[6] == 15 * gaussian**3 + 45 * atom * gaussian**2, f"one factor {p}/{s}: sixth by integration")

            v = raw_moments[2]
            r = atom / v
            d = 3 - raw_moments[4] / v**2
            b0 = (1 - p) * (1 - 3 * p / 2)
            require(r == p / (1 - s * b0), f"one factor {p}/{s}: exact zero ratio")
            require(d == 3 * p**2 / (1 - s * b0)**2, f"one factor {p}/{s}: lower-bound equality")
            r_dot_direct = p * b0 / (1 - s * b0)**2
            r_dot_flow = v * r * (1 - r) * (1 - 3 * r / 2)
            require(r_dot_direct == r_dot_flow, f"one factor {p}/{s}: saturated flow")

            atom_dot = atom * (g / a + (g - p / 2) / c)
            v_dot_direct = gaussian**2 + atom_dot
            require(v_dot_direct == v**2 * (1 - d / 2), f"one factor {p}/{s}: variance flow")
            if s == 1:
                require(d == 12 / (5 - 3 * p)**2 and d >= F(12, 25), f"one factor {p}: exact endpoint")
            if p == F(2, 3):
                require(d == F(4, 3), f"one factor 2/3/{s}: exact barrier")
            rows.append({"p": str(p), "s": str(s), "variance": str(v), "r": str(r), "D": str(d)})
    return {"one_factor_states": len(rows), "rows": rows}


def signed_scope_check():
    law, atoms = finite_law(2, [(0, 1, F(1, 2))], [F(1), F(-1)])
    target = {F(-2): F(1, 8), F(0): F(3, 4), F(2): F(1, 8)}
    require(law == target, "signed edge: full exact source law")
    require(moment(law, 2) == 1 and moment(law, 4) == 4, "signed edge: D=-1")
    return {"spin_atoms_enumerated": atoms, "D": "-1", "law": {str(k): str(v) for k, v in sorted(law.items())}}


def main():
    script = Path(__file__).resolve()
    destination = script.with_suffix(".json")
    started = datetime.now(timezone.utc).isoformat()
    result = {
        "unit": "Ising 3.3.7",
        "batch": "009",
        "purpose": "Exact finite algebra for LYS1-LYS31; no critical-limit numerical claim",
        "python": platform.python_version(),
        "started_utc": started,
        "checker_bytes": len(script.read_bytes()),
        "checker_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "historical_exploration": {
            "run_count": 1,
            "rerun_by_this_checker": False,
            "source_text": EXPLORATORY_PROGRAM,
            "source_bytes": len(EXPLORATORY_PROGRAM.encode()),
            "source_sha256": hashlib.sha256(EXPLORATORY_PROGRAM.encode()).hexdigest(),
            "original_output": EXPLORATORY_OUTPUT,
            "scope": "9000 floating-point finite models, n=3..8; absence of a derivative below -1e-7 proves no general monotonicity",
        },
    }
    try:
        result["polynomial"] = polynomial_checks()
        result["finite_ising"] = finite_ising_checks()
        result["one_factor"] = one_factor_checks()
        result["signed_scope"] = signed_scope_check()
        result["status"] = "PASS"
    except Exception:
        result["status"] = "FAIL"
        result["exception"] = traceback.format_exc()
        raise
    finally:
        result["completed_utc"] = datetime.now(timezone.utc).isoformat()
        result["exact_assertions_passed"] = len(CHECKS)
        result["assertion_labels"] = CHECKS
        destination.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        print(json.dumps({
            "status": result["status"],
            "exact_assertions_passed": len(CHECKS),
            "result": str(destination),
            "checker_sha256": result["checker_sha256"],
            "completed_utc": result["completed_utc"],
        }, indent=2))


if __name__ == "__main__":
    main()

