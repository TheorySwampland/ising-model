"""Independent MT review calibration; no author check code imported.

Finite free 3x2x2 Ising graph, beta=log(3)/2. This is not beta_c.
All 4096 original spin words are enumerated. The rational stage uses
unnormalized weight 3**(number of aligned edges), not conditional formulas
as its definition. The nonzero, signed source is an edge-weight fixture;
the finite cuboid does not claim the infinite model's cubic centering.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
import json
import math
import numpy as np

BASE = Path("/workspace/scratch/1b6c58997101")
out_path = BASE / "batch15-metric-pressure-review-check.json"
pts = list(product(range(3), range(2), range(2)))
index = {x: i for i, x in enumerate(pts)}
even = [i for i, x in enumerate(pts) if sum(x) % 2 == 0]
odd = [i for i, x in enumerate(pts) if sum(x) % 2 == 1]
edges = []
u = [2, -3, 1]
profile = [Q(1, 1 + 4*x*x + 3*y*y + 2*z*z) for x, y, z in pts]
for i, x in enumerate(pts):
    for d in range(3):
        y = list(x)
        y[d] += 1
        if tuple(y) in index:
            j = index[tuple(y)]
            edges.append((i, j, Q(u[d], 46)*(profile[i]+profile[j])))
neighbors = {i: [] for i in range(len(pts))}
for i, j, b in edges:
    neighbors[i].append((j, b))
    neighbors[j].append((i, b))
words = list(product((-1, 1), repeat=len(pts)))
weights = [3 ** sum(s[i] == s[j] for i, j, _ in edges) for s in words]
sources = [sum((b*s[i]*s[j] for i, j, b in edges), Q(0)) for s in words]
fibers = {}
for row, s in enumerate(words):
    fibers.setdefault(tuple(s[j] for j in odd), []).append(row)

exact_checks = 0
fiber_data = {}
M = [Q(0)] * len(words)
V = [Q(0)] * len(words)
for key, rows in fibers.items():
    s = words[rows[0]]
    z = sum(weights[r] for r in rows)
    direct_m = sum((weights[r]*sources[r] for r in rows), Q(0))/z
    direct_v = sum((weights[r]*sources[r]**2 for r in rows), Q(0))/z-direct_m**2
    Bs, ms, Hs = [], [], []
    for i in even:
        H = sum(s[j] for j, b in neighbors[i])
        m = Q(3**abs(H)-1, 3**abs(H)+1) * (1 if H >= 0 else -1)
        B = sum((b*s[j] for j, b in neighbors[i]), Q(0))
        Hs.append(H)
        ms.append(m)
        Bs.append(B)
    formula_m = sum((m*B for m, B in zip(ms, Bs)), Q(0))
    formula_v = sum(((1-m*m)*B*B for m, B in zip(ms, Bs)), Q(0))
    assert direct_m == formula_m
    assert direct_v == formula_v
    exact_checks += 2
    for r in rows:
        M[r], V[r] = direct_m, direct_v
        assert sources[r]-M[r] == sum((B*(words[r][i]-m)
                                      for i, B, m in zip(even, Bs, ms)), Q(0))
        exact_checks += 1
    fiber_data[key] = (rows, z, Hs, ms, Bs)
total_w = sum(weights)
mean_f = sum((w*f for w, f in zip(weights, sources)), Q(0))/total_w
var_f = sum((w*(f-mean_f)**2 for w, f in zip(weights, sources)), Q(0))/total_w
mean_v = sum((w*v for w, v in zip(weights, V)), Q(0))/total_w
var_m = sum((w*(m-mean_f)**2 for w, m in zip(weights, M)), Q(0))/total_w
assert var_f == mean_v+var_m
exact_checks += 1

# Direct Walsh transform, with rational tanh(beta*integer) at the same beta.
coeff_fixtures = [
    list(map(Q, [1, 3, -2, 4, -1, -5])),
    list(map(Q, [2, 2, -3, -3, 1, 1])),
    [Q(1,2), Q(-1,2), Q(0), Q(0), Q(0), Q(0)],
    list(map(Q, [0, 5, 0, -2, -1, -2])),
]
sixwords = list(product((-1, 1), repeat=6))
subsets = [J for k in range(7) for J in combinations(range(6), k)]
A, Bfour = Q(4, 5), Q(40, 41)
alpha, beta4 = (2*A+Bfour)/8, (Bfour-2*A)/8
walsh_checks = 0
norm_checks = 0
for c in coeff_fixtures:
    vals = []
    for s in sixwords:
        H = sum(s)
        m = Q(3**abs(H)-1, 3**abs(H)+1) * (1 if H >= 0 else -1)
        vals.append(m*sum((a*z for a, z in zip(c, s)), Q(0)))
    actual = []
    for J in subsets:
        got = sum((v*math.prod(s[j] for j in J) for s, v in zip(sixwords, vals)), Q(0))/64
        predicted = (alpha if len(J) == 2 else beta4 if len(J) == 4 else Q(0)) * sum((c[j] for j in J), Q(0))
        assert got == predicted
        actual.append(got)
        walsh_checks += 1
    pair_norm = sum((abs(c[i]+c[j]) for i, j in combinations(range(6), 2)), Q(0))
    actual_norm = sum(map(abs, actual), Q(0))
    assert actual_norm == A*pair_norm/2
    assert pair_norm <= 4*sum(map(abs, c), Q(0))
    norm_checks += 2
assert alpha != abs(beta4)

# Numerical stages start from the complete rational original law.
base_p = np.array(weights, dtype=float) / total_w
F = np.array([float(f) for f in sources])
Mf = np.array([float(m) for m in M])
Vf = np.array([float(v) for v in V])
I = F-Mf
bet = math.log(3)/2
errors = {}
counts = {}
def check(name, got, expected, tolerance=2e-11):
    err = float(np.max(np.abs(np.asarray(got)-np.asarray(expected))))
    errors[name] = max(errors.get(name, 0.0), err)
    counts[name] = counts.get(name, 0)+1
    assert err <= tolerance, (name, err)
def tilt(t, lam):
    raw = base_p*np.exp(t*Mf+lam*I)
    z = float(raw.sum())
    return raw/z, math.log(z)
def logcosh(x):
    return np.logaddexp(x, -x)-math.log(2)
parameter_pairs = [(-.8, .35), (.6, -.7), (.4, .4), (-.65, -.65), (.25, 0)]
for t, lam in parameter_pairs:
    law, pressure = tilt(t, lam)
    for rows, z, Hs, ms, Bs in fiber_data.values():
        rows = np.array(rows)
        actual_cond = law[rows]/law[rows].sum()
        original_cond = base_p[rows]/base_p[rows].sum()
        H = np.array(Hs, dtype=float)
        m = np.array([float(v) for v in ms])
        B = np.array([float(v) for v in Bs])
        K = float(np.sum(logcosh(bet*H+lam*B)-logcosh(bet*H)-lam*m*B))
        check("conditional_K", math.log(float(original_cond@np.exp(lam*I[rows]))), K)
        J = float(np.sum(B*(np.tanh(bet*H+lam*B)-m)))
        W = float(np.sum(B*B/np.cosh(bet*H+lam*B)**2))
        check("conditional_J", actual_cond@I[rows], J)
        check("conditional_W", actual_cond@(I[rows]-J)**2, W)
        for s in [-.3, .9]:
            Kplus = float(np.sum(logcosh(bet*H+(lam+s)*B)-logcosh(bet*H)-(lam+s)*m*B))
            check("mixed_conditional_mgf", actual_cond@np.exp(s*I[rows]), math.exp(Kplus-K))
    q, qm_pressure = tilt(t, 0)
    delta = pressure-qm_pressure
    check("pressure_delta", math.exp(delta), q@np.exp(lam*I))

# The finite DLR restriction keeps every star whose odd-neighbor support hits
# the chosen two-site box, including stars centered outside that box.
box = {index[(0, 0, 0)], index[(1, 0, 0)]}
outside = [i for i in range(len(pts)) if i not in box]
outside_fibers = {}
for row, s in enumerate(words):
    outside_fibers.setdefault(tuple(s[i] for i in outside), []).append(row)
crossing_star_centers = [i for i in even if any(j in box for j, b in neighbors[i])]
for t, lam in parameter_pairs[:2]:
    law, _ = tilt(t, lam)
    local_u = []
    for s in words:
        edge_u = sum(float(b)*s[i]*s[j] for i, j, b in edges if i in box or j in box)
        star_u = sum(math.tanh(bet*sum(s[j] for j, b in neighbors[i])) *
                     sum(float(b)*s[j] for j, b in neighbors[i])
                     for i in crossing_star_centers)
        local_u.append(lam*edge_u+(t-lam)*star_u)
    local_u = np.array(local_u)
    for rows in outside_fibers.values():
        rows = np.array(rows)
        actual_cond = law[rows]/law[rows].sum()
        raw = base_p[rows]*np.exp(local_u[rows])
        check("cross_boundary_DLR", actual_cond, raw/raw.sum())

for t in [-.65, .85]:
    p, log_p = tilt(t, t)
    q, log_q = tilt(t, 0)
    delta = log_p-log_q
    likelihood = p/q
    check("full_likelihood", likelihood, np.exp(t*I-delta))
    for key, (rows, z, Hs, ms, Bs) in fiber_data.items():
        H = np.array(Hs, dtype=float)
        m = np.array([float(v) for v in ms])
        B = np.array([float(v) for v in Bs])
        Kt = float(np.sum(logcosh(bet*H+t*B)-logcosh(bet*H)-t*m*B))
        check("odd_likelihood", p[rows].sum()/q[rows].sum(), math.exp(Kt-delta))
    for power in [-1., .5, 2., 3.]:
        _, lp_power = tilt(t, power*t)
        check("likelihood_p_moment", q@likelihood**power, math.exp(lp_power-log_q-power*delta))
    check("KL_Q_P", q@np.log(q/p), delta)
    check("KL_P_Q", p@np.log(p/q), t*(p@I)-delta)
    conditional_w = np.zeros(len(words))
    conditional_j = np.zeros(len(words))
    for rows, z, Hs, ms, Bs in fiber_data.values():
        H = np.array(Hs, dtype=float)
        m = np.array([float(v) for v in ms])
        B = np.array([float(v) for v in Bs])
        conditional_j[rows] = np.sum(B*(np.tanh(bet*H+t*B)-m))
        conditional_w[rows] = np.sum(B*B/np.cosh(bet*H+t*B)**2)
    direct_var = p@(F-p@F)**2
    predicted_var = p@conditional_w+p@(Mf+conditional_j-p@(Mf+conditional_j))**2
    check("full_tilt_variance_tower", direct_var, predicted_var)

result = {
    "status": "PASS",
    "independence": "New nonauthor implementation. No author script or saved computed tables read or imported.",
    "model": {"graph": "free 3x2x2 induced cuboid in Z^3", "vertices": len(pts),
              "edges": len(edges), "states": len(words), "odd_fibers": len(fibers),
              "beta": "log(3)/2; not beta_c", "real_scale": "No asymptotic scale is numerically claimed.",
              "source": "signed rational edge fixture; not asserted centered in this finite noncubic box"},
    "exact_rational": {"conditional_and_tower_checks": exact_checks,
                       "walsh_coefficient_checks": walsh_checks,
                       "walsh_norm_checks": norm_checks,
                       "alpha": str(alpha), "beta4": str(beta4),
                       "correction": "Only complementary linear sums have equal absolute value; actual Walsh coefficients do not."},
    "floating": {"parameter_pairs": parameter_pairs, "checks_by_identity": counts,
                 "max_absolute_error_by_identity": errors, "tolerance": 2e-11,
                 "certified_interval": False},
    "cross_boundary_check": {"box": [pts[i] for i in sorted(box)], "outside_fibers": len(outside_fibers),
                             "included_star_centers": [pts[i] for i in crossing_star_centers],
                             "crossing_stars_centered_outside_box": [pts[i] for i in crossing_star_centers if i not in box]},
    "limits": ["No finite-size or critical-limit numerical claim.",
               "Finite enumeration does not prove DLR stability, pressure convergence, or UI.",
               "No predictor pressure bound, stress exponential tails, or non-Gaussian/conformal conclusion."]
}
out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
print(json.dumps({"status": result["status"], "exact": result["exact_rational"],
                  "floating_counts": counts, "max_float_error": max(errors.values()),
                  "output": str(out_path)}, ensure_ascii=False))
