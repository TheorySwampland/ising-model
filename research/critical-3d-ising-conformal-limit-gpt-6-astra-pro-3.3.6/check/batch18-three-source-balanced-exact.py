#!/usr/bin/env python3
"""One fixed 12-spin original-law check of actual balanced three-source blocks.

The earlier B18 helper is imported without invoking its nine-spin main.
This program is a distinct computation, not a rerun of that model.
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import importlib.util
import json

helper = Path(__file__).with_name("batch18-three-source-exact.py")
spec = importlib.util.spec_from_file_location("b18_three_source_helpers", helper)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)


def balanced_certificate(law):
    base = h.charge_certificate(law)
    support = [i for i, wi in enumerate(law["weights"]) if wi > 0]
    g, q, w = law["G"], law["Q"], law["weights"]
    assert len(support) == 3
    tests = []
    for a, b in ((a,b) for a in support for b in support if a != b):
        assert w[a]*g[a][b] >= Q(4,5)*w[b]
    exact_remainder = Q(0)
    for a,b in combinations(support,2):
        c = next(v for v in support if v not in (a,b))
        charge = h.matvec(q, [row[a]*row[b] for row in g])
        r = [charge[i]-(g[a][b]/2 if i in (a,b) else 0) for i in range(len(w))]
        for i, ri in enumerate(r):
            fa, fb, fc = w[a]*g[i][a], w[b]*g[i][b], w[c]*g[i][c]
            assert fc >= Q(2,5)*(fa+fb)
            first = (fa-fb)**2
            second = fc*(5*fc-2*(fa+fb))
            assert first >= 0 and second >= 0
            value = 2*w[a]*w[b]*ri*(first+second)
            assert value >= 0
            exact_remainder += value
        tests.append(dict(pair=[law["vertices"][a],law["vertices"][b]], third=law["vertices"][c]))
    assert exact_remainder == 2*law["K"]-law["E"]-law["D0"] > 0
    return dict(three_source_certificate=base, pointwise_tests=tests,
                exact_coefficient_two_remainder=exact_remainder)


def main():
    t, bridge_t = Q(4,5), Q(1,4)
    g = (t**2+t**4)/(1+t**6)
    assert g == Q(16400,19721) > Q(4,5)
    s = (1-2*bridge_t*g)/(1+bridge_t)
    assert s == Q(46084,98605) > 0
    u = s+2*g
    assert s+bridge_t*u == 1
    left_v, right_v = list(range(6)), list(range(6,12))
    def cycle_edges(vs):
        return [(vs[i],vs[(i+1)%6],t) for i in range(6)]
    left_e, right_e = cycle_edges(left_v), cycle_edges(right_v)
    original_w = {0:s, 2:Q(1),4:Q(1),6:s,8:Q(1),10:Q(1)}
    full = h.enumerate_law(list(range(12)), left_e+right_e+[(0,6,bridge_t)], original_w)
    left = h.enumerate_law(left_v,left_e,{0:Q(1),2:Q(1),4:Q(1)})
    right = h.enumerate_law(right_v,right_e,{6:Q(1),8:Q(1),10:Q(1)})
    bridge = h.enumerate_law([0,6],[(0,6,bridge_t)],{0:u,6:u})
    assert s+sum((original_w[x]*full["G"][0][x] for x in (6,8,10)),Q(0)) == 1
    assert s+sum((original_w[x]*full["G"][6][x] for x in (0,2,4)),Q(0)) == 1
    assert s+sum((original_w[x]*full["G"][0][x] for x in (2,4)),Q(0)) == u
    assert s+sum((original_w[x]*full["G"][6][x] for x in (8,10)),Q(0)) == u
    for block in (left,right,bridge):
        assert block["F"] == [full["F"][i] for i in block["vertices"]]
    subtraction = full["F"][0]**4+full["F"][6]**4
    for key in ("K","E","D0"):
        assert full[key] == left[key]+right[key]+bridge[key]-subtraction
    for key in ("H","D"):
        assert full[key] == left[key]+right[key]+bridge[key]
    lc,rc = balanced_certificate(left),balanced_certificate(right)
    bridge_remainder = 2*bridge["K"]-bridge["E"]-bridge["D0"]
    d = (1-bridge_t**2)/(1+bridge_t**2)
    assert bridge_remainder == 2*bridge_t*d*(1-bridge_t)**2*u**4 > 0
    remainder = 2*full["K"]-full["E"]-full["D0"]
    assert remainder == lc["exact_coefficient_two_remainder"]+rc["exact_coefficient_two_remainder"]+bridge_remainder > 0
    window = [1,3,5,7,9,11]
    assert all(i not in original_w for i in window)
    cw = [[full["c"][i][j] for j in window] for i in window]
    pw = [full["p"][i] for i in window]
    ew = h.dot(pw,h.matvec(h.inverse(cw),pw))
    assert ew <= full["E"]
    result = dict(
        mathematical_scope="One fixed 12-spin original-law enumeration (4096 states), two 6-spin isolated cycles (64 states each), and one physical 2-spin bridge (4 states). Exact rational arithmetic. The earlier nine-spin main is not invoked.",
        original_law="mu(sigma) proportional to product_edges(1+t_e sigma_u sigma_v), sigma in {-1,+1}^12; cycle tangents 4/5, bridge tangent 1/4; free zero field and original source as saved.",
        helper_sha256=hashlib.sha256(helper.read_bytes()).hexdigest(),
        program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        source_pair_correlation=g, original_articulation_source=s,
        bridge_effective_source=u, full=full, left=left, right=right,bridge=bridge,
        left_certificate=lc,right_certificate=rc,
        articulation_subtraction=subtraction, bridge_remainder=bridge_remainder,
        full_coefficient_two_remainder=remainder,
        window=dict(vertices=window,E=ew,remainder=2*full["K"]-ew-full["D0"],excludes_all_original_source_positions=True),
        all_assertions_passed=True)
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(h.encode(result),indent=2)+"\n")
    print(json.dumps(dict(output=str(target),all_assertions_passed=True,
                         original_articulation_source=float(s),
                         full_coefficient_two_remainder=float(remainder),
                         cycle_remainder=float(lc["exact_coefficient_two_remainder"]),
                         bridge_remainder=float(bridge_remainder),
                         window_remainder=float(2*full["K"]-ew-full["D0"])),indent=2))


if __name__ == "__main__":
    main()
