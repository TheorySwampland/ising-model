"""Exact Bernoulli-fiber/native-capture law checks for batch 14.

All four-vertex ambient and forced graphs are covered. The conditional
Bernoulli lemma is more general than current-realizable parity fibers.
No current cutoff, critical simulation, or new source retuning occurs.
Run with uv run --offline python native_recovery_check.py.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import json
import time

EDGES = list(combinations(range(4), 2))


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            return
        s = (s-1) & mask


def comp(mask):
    out = [1 << j for j in range(4)]
    for j, (x, y) in enumerate(EDGES):
        if mask >> j & 1:
            union = out[x] | out[y]
            for z in range(4):
                if union >> z & 1:
                    out[z] = union
    return out


COMPS = [comp(g) for g in range(64)]
CUT = {}
for a in range(16):
    for b in range(16):
        CUT[a, b] = sum(1 << j for j, (x, y) in enumerate(EDGES)
                        if ((a >> x & 1) and (b >> y & 1))
                        or ((a >> y & 1) and (b >> x & 1)))


def probabilities(free, prob):
    n = free.bit_count()
    return [(s, prob**s.bit_count()*(1-prob)**(n-s.bit_count()))
            for s in subsets(free)]


def distances(forced, support):
    d = [[0 if x == y else 100 for y in range(4)] for x in range(4)]
    for j, (x,y) in enumerate(EDGES):
        if support >> j & 1:
            d[x][y] = d[y][x] = 0 if forced >> j & 1 else 1
    for z in range(4):
        for x in range(4):
            for y in range(4):
                d[x][y] = min(d[x][y], d[x][z]+d[z][y])
    return d


def capture_law_check():
    p = F(1, 25)
    etas = [F(0), F(1,3), F(1,2), F(2,3)]
    result = dict(ambient_graphs=64, forced_graphs=0, eta_fibers=0,
                  exact_exponential_identities=0, capture_depth_inequalities=0,
                  zero_acceptance_root_diagonal_cases=0)
    for graph in range(64):
        for forced in subsets(graph):
            result["forced_graphs"] += 1
            free = graph ^ forced
            support_law = probabilities(free, p)
            r = [[F(0) for y in range(4)] for x in range(4)]
            for extra, mass in support_law:
                cs = COMPS[forced | extra]
                for x in range(4):
                    for y in range(4):
                        r[x][y] += mass * (cs[x] == cs[y])
            for eta in etas:
                result["eta_fibers"] += 1
                expa = (1-eta*p)/(1-p)
                powers = [expa**j for j in range(7)]
                rbase = [[F(0) for y in range(4)] for x in range(4)]
                lhs = [[F(0) for y in range(4)] for x in range(4)]
                for added, mass in probabilities(free, eta*p):
                    cb = COMPS[forced | added]
                    for x in range(4):
                        for y in range(4):
                            rbase[x][y] += mass * (cb[x] == cb[y])
                for added, mass in support_law:
                    support = forced | added
                    cf, d = COMPS[support], distances(forced, support)
                    kappa = [[F(0) for v in range(4)] for y in range(4)]
                    for retained, coinmass in probabilities(added, eta):
                        if not coinmass:
                            continue
                        cb = COMPS[forced | retained]
                        for y in range(4):
                            for v in range(4):
                                kappa[y][v] += coinmass * (cb[y] == cb[v])
                            for x in range(4):
                                if cf[x] == cf[y]:
                                    continue
                                cut = graph & CUT[cf[x], cb[y]]
                                assert not cut & support
                                lhs[x][y] += mass*coinmass*(powers[cut.bit_count()]-1)
                    for y in range(4):
                        for v in range(4):
                            if cf[y] == cf[v]:
                                assert kappa[y][v] >= eta**d[y][v]
                                result["capture_depth_inequalities"] += 1
                for x in range(4):
                    for y in range(4):
                        assert lhs[x][y] == r[x][y]-rbase[x][y]
                        result["exact_exponential_identities"] += 1
                        if x == y:
                            assert r[x][y] == rbase[x][y] == 1 and lhs[x][y] == 0
                            result["zero_acceptance_root_diagonal_cases"] += 1
    result.update(p=str(p), eta_values=list(map(str,etas)))
    return result


def killed_capture_check():
    q = F(1,49)
    cases = 0
    for graph in range(64):
        for base in subsets(graph):
            law = probabilities(graph ^ base, q)
            direct = [[F(0) for y in range(4)] for x in range(4)]
            for extra, mass in law:
                cs = COMPS[base | extra]
                for x in range(4):
                    for y in range(4):
                        direct[x][y] += mass*(cs[x] == cs[y])
            for y in range(4):
                target = COMPS[base][y]
                domain_edges = sum(1 << j for j,(a,b) in enumerate(EDGES)
                                   if not target >> a & 1 and not target >> b & 1) & graph
                rest = domain_edges & ~base
                for x in range(4):
                    if target >> x & 1:
                        assert direct[x][y] == 1
                        continue
                    hazard = F(0)
                    for extra, mass in probabilities(rest,q):
                        root_component = COMPS[base | extra][x]
                        boundary = graph & CUT[root_component,target]
                        hazard += mass*(1-(1-q)**boundary.bit_count())
                    assert hazard == direct[x][y]
                    cases += 1
    return dict(reserve_probability=str(q), exact_killed_vs_full_probabilities=cases)


def path_check():
    p = F(1,25)
    cases = 0
    for n in range(1,10):
        for D in range(n+2):
            raw = F(0)
            for mask in range(1<<n):
                if mask == (1<<n)-1:
                    continue
                # Physical source components touch iff exactly one edge is absent.
                if mask.bit_count() == n-1:
                    missing = next(j for j in range(n) if not mask >> j & 1)
                    right_depth = n-1-missing
                    if right_depth <= D:
                        raw += p**(n-1)*(1-p)
            assert raw/p**n == min(D+1,n)*(1-p)/p
            cases += 1
    return dict(cases=cases, quantity="Integral T_D divided by ell_e and r; logarithm factor kept analytic.")


if __name__ == "__main__":
    start = time.time()
    out = dict(status="PASS", capture=capture_law_check(),
               killed=killed_capture_check(), path=path_check(),
               arithmetic="Exact Fraction enumeration, finite support/base flags only.",
               scope="All simple four-label ambient graphs and every forced-open subgraph; arbitrary roots including repeated roots. This calibrates the conditional Bernoulli theorem and therefore every compatible current fiber among them.",
               not_claimed="No critical positive amplitude, no typical-parity lower bound, no infinite current-count enumeration, no complete-source asymptotic estimate.",
               script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
               elapsed_seconds=round(time.time()-start,3))
    Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))
