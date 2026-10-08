#!/usr/bin/env python3
"""Exact finite checks for source-aware terminal compression, batch 20.

Every physical spin/current law is evaluated independently of the proposed
source-routing formula. Integer-current magnitudes are summed exactly through
their parity weights; no current cutoff or critical extrapolation is used.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import json
from pathlib import Path

COUNT = {"boundary_source_checks": 0, "external_ratio_checks": 0,
         "two_terminal_resolvent_checks": 0, "ns_atoms": 0,
         "ns_prefixes": 0, "ns_bridge_source_checks": 0,
         "ns_first_pair_checks": 0, "zero_source_sectors": 0}

def bits(mask, n):
    return [i for i in range(n) if mask >> i & 1]

def character(spin, mask):
    ans = 1
    for i in bits(mask, len(spin)):
        ans *= spin[i]
    return ans

@lru_cache(None)
def spin_data(n, edges, emask):
    rows = []
    total = F(0)
    for spin in product((-1, 1), repeat=n):
        wt = F(1)
        for k, (i, j, t) in enumerate(edges):
            if emask >> k & 1:
                wt *= 1 + t * spin[i] * spin[j]
        rows.append((spin, wt))
        total += wt
    moment = [sum(wt * character(s, a) for s, wt in rows) / total
              for a in range(1 << n)]
    return tuple(rows), total, tuple(moment)

@lru_cache(None)
def parity_data(n, edges, emask):
    part = [F(0) for _ in range(1 << n)]
    atoms = [[] for _ in range(1 << n)]
    ids = bits(emask, len(edges))
    for active in product((0, 1), repeat=len(ids)):
        source = 0
        wt = F(1)
        chosen = 0
        for bit, k in zip(active, ids):
            if bit:
                i, j, t = edges[k]
                source ^= (1 << i) ^ (1 << j)
                wt *= t
                chosen |= 1 << k
        part[source] += wt
        atoms[source].append((chosen, wt))
    return tuple(part), tuple(tuple(a) for a in atoms)

def conditional_table(n, edges, B, A):
    rows, _, _ = spin_data(n, edges, (1 << len(edges)) - 1)
    ans = {}
    for boundary in product((-1, 1), repeat=len(B)):
        chosen = [(s, wt) for s, wt in rows
                  if tuple(s[i] for i in B) == boundary]
        den = sum(wt for s, wt in chosen)
        ans[boundary] = sum(wt * character(s, A) for s, wt in chosen) / den
    return ans

def fourier(table, B):
    coeff = {}
    for a in range(1 << len(B)):
        key = sum(1 << B[k] for k in bits(a, len(B)))
        coeff[key] = sum(
            val * product_sign([boundary[k] for k in bits(a, len(B))])
            for boundary, val in table.items()) / (1 << len(B))
    return coeff

def product_sign(values):
    ans = 1
    for value in values:
        ans *= value
    return ans

def check_boundary_sources():
    # Standalone branches: no retained-core interaction is included.
    fixture = [
        (4, ((0,2,F(1,3)),(2,3,F(1,2)),(3,1,F(2,5)),
             (0,3,F(1,4))), (0,1), (2,3)),
        (4, ((0,2,F(1,3)),(2,3,F(0)),(3,1,F(2,5))),
             (0,1), (2,3)),
        (4, ((0,1,F(1,3)),(1,2,F(1,2)),(2,3,F(2,5))),
             (0,), (1,2,3)),
        (3, ((0,1,F(1,3)),(1,2,F(1,2)),(2,0,F(2,5))),
             (), (0,1,2)),
    ]
    for n, edges, B, U in fixture:
        mom = spin_data(n, edges, (1 << len(edges))-1)[2]
        for localA in range(1 << len(U)):
            A = sum(1 << U[k] for k in bits(localA, len(U)))
            table = conditional_table(n, edges, B, A)
            coeff = fourier(table, B)
            assert all(c >= 0 for c in coeff.values())
            assert sum(coeff.values()) <= 1
            assert all(c == 0 for key, c in coeff.items()
                       if (key.bit_count()-A.bit_count()) % 2)
            if len(B) == 2:
                u, v = B
                uv = (1 << u) ^ (1 << v)
                g = mom[uv]
                assert g < 1
                if A.bit_count() % 2 == 0:
                    a, b = mom[A], mom[A ^ uv]
                    assert coeff[0] == (a-g*b)/(1-g*g)
                    assert coeff[uv] == (b-g*a)/(1-g*g)
                else:
                    a, b = mom[A ^ (1 << u)], mom[A ^ (1 << v)]
                    assert coeff[1 << u] == (a-g*b)/(1-g*g)
                    assert coeff[1 << v] == (b-g*a)/(1-g*g)
            COUNT["boundary_source_checks"] += 1

def convolve(c, d):
    out = {}
    for a, v in c.items():
        for b, w in d.items():
            out[a ^ b] = out.get(a ^ b, F(0)) + v*w
    return out

def check_exterior_routing():
    fixture = [
        (7,
         ((0,2,F(1,3)),(1,4,F(2,5)),(0,3,F(1,4)),
          (1,3,F(1,5)),(2,3,F(1,2)),(3,4,F(1,3)),
          (2,4,F(1,6)),(0,1,F(2,7)),(0,5,F(1,3)),
          (5,6,F(1,2)),(6,1,F(1,4)),(0,6,F(1,5))),
         (0,1,5,6), (((2,3,4),(0,1)),)),
        (7,
         ((0,4,F(1,3)),(4,5,F(1,2)),(5,1,F(2,5)),
          (0,5,F(1,4)),(1,6,F(1,3)),(6,2,F(2,7)),
          (0,1,F(1,5)),(1,2,F(1,4)),(2,3,F(1,3)),
          (3,0,F(2,5))),
         (0,1,2,3), (((4,5),(0,1)),((6,),(1,2)))),
        (6,
         ((0,2,F(1,3)),(1,3,F(2,5)),(0,4,F(1,2)),
          (1,5,F(1,4))),
         (0,1,4,5), (((2,),(0,)),((3,),(1,)))),
    ]
    for n, edges, T, branch in fixture:
        _, _, mom = spin_data(n, edges, (1 << len(edges))-1)
        Tmask = sum(1 << i for i in T)
        # Effective moments are measured directly in the original retained
        # marginal, not obtained from the source-routing identity.
        for S in range(1 << n):
            if S.bit_count() % 2:
                continue
            coeff = {0:F(1)}
            for U, B in branch:
                Uset, Bset = set(U), set(B)
                ids = Uset | Bset
                be = tuple((i,j,t) for i,j,t in edges
                           if i in ids and j in ids and
                           (i in Uset or j in Uset))
                Amask = S & sum(1 << i for i in U)
                c = fourier(conditional_table(n, be, B, Amask), B)
                coeff = convolve(coeff, {a:v for a,v in c.items() if v})
            outside = S & Tmask
            den = sum(c*mom[outside ^ a] for a,c in coeff.items())
            assert den == mom[S]
            assert all(c >= 0 for c in coeff.values())
            assert sum(coeff.values()) <= 1
            if den == 0:
                COUNT["zero_source_sectors"] += 1
                continue
            rho = {a:c*mom[outside ^ a]/den for a,c in coeff.items()}
            assert all(r >= 0 for r in rho.values()) and sum(rho.values()) == 1
            for ix, x in enumerate(T):
                for y in T[ix:]:
                    xy = (1 << x) ^ (1 << y)
                    direct = mom[S ^ xy] / mom[S]
                    num = sum(c*mom[outside ^ a ^ xy] for a,c in coeff.items())
                    assert num / den == direct
                    # Important zero-sector rule: the undivided form, not a
                    # fictitious ratio in a sector with zero denominator.
                    positive = [a for a in coeff if mom[outside ^ a] > 0]
                    assert sum(rho[a] * mom[outside ^ a ^ xy] /
                               mom[outside ^ a] for a in positive) == direct
                    COUNT["external_ratio_checks"] += 1
        for S in range(1 << n):
            if S.bit_count() % 2 or mom[S] == 0:
                continue
            for x in range(n):
                for y in range(x+1,n):
                    xy = (1 << x) ^ (1 << y)
                    g, a, b = mom[xy], mom[S], mom[S ^ xy]
                    c0, c2 = (a-g*b)/(1-g*g), (b-g*a)/(1-g*g)
                    assert c0 >= 0 and c2 >= 0 and c0+c2 <= 1
                    if g:
                        theta = c2*g/a
                        assert 0 <= theta <= 1
                        assert b/a == (1-theta)*g + theta/g
                    COUNT["two_terminal_resolvent_checks"] += 1

def component_labels(n, edges, emask):
    adj = [[] for _ in range(n)]
    for k,(i,j,t) in enumerate(edges):
        if emask >> k & 1 and t > 0:
            adj[i].append(j)
            adj[j].append(i)
    label = [-1]*n
    for x in range(n):
        if label[x] >= 0:
            continue
        todo = [x]
        label[x] = x
        while todo:
            z = todo.pop()
            for y in adj[z]:
                if label[y] < 0:
                    label[y] = x
                    todo.append(y)
    return label

def variance(mom, weights):
    return sum(weights[x]*weights[y]*mom[(1<<x)^(1<<y)]
               for x in range(len(weights)) for y in range(len(weights)))

def ns_fixture(n, edges, weights):
    full = (1 << len(edges))-1
    rows, total, mom = spin_data(n, edges, full)
    V = variance(mom, weights)
    fourth = sum(wt*sum(weights[x]*s[x] for x in range(n))**4
                 for s,wt in rows)/total
    delta = (3*V*V-fourth)/(2*V*V)
    Z, atoms = parity_data(n, edges, full)
    expected = {k:F(0) for k in ("prob","loss","full_cut","nonbridge","X1","X2","Y1","Y2")}
    for color in (1,2):
        for threshold in (F(1,4),F(1,2)):
            expected[f"high_correlation_{color}_{threshold}"] = F(0)
        for limit in (2,5):
            expected[f"bounded_amplification_{color}_{limit}"] = F(0)
            expected[f"full_cut_amplification_{color}_{limit}"] = F(0)
        for threshold in (F(1,16),F(1,4)):
            expected[f"correlation_product_{color}_{threshold}"] = F(0)
    for a in range(n):
        for b in range(n):
            S = (1<<a)^(1<<b)
            for eta1, wt1 in atoms[S]:
                for eta2, wt2 in atoms[0]:
                    prob = weights[a]*weights[b]*wt1*wt2/(V*Z[0]*Z[0])
                    emask = full
                    source = [S,0]
                    X, Y = [F(0),F(0)],[F(0),F(0)]
                    nonbridge, bridge, full_cut = F(0),F(0),F(0)
                    first = {}
                    while source[0] or source[1]:
                        COUNT["ns_prefixes"] += 1
                        u = min(bits(source[0] | source[1], n))
                        e = next(k for k,(i,j,t) in enumerate(edges)
                                 if emask >> k & 1 and u in (i,j))
                        i,j,t = edges[e]
                        ee = (1<<i)^(1<<j)
                        nxt = emask ^ (1<<e)
                        zh = parity_data(n,edges,emask)[0]
                        zd = parity_data(n,edges,nxt)[0]
                        mh = spin_data(n,edges,emask)[2]
                        md = spin_data(n,edges,nxt)[2]
                        dV = variance(mh,weights)-variance(md,weights)
                        before = component_labels(n,edges,emask)
                        after = component_labels(n,edges,nxt)
                        isbridge = after[i] != after[j]
                        if isbridge:
                            bridge += dV
                            full_cut += sum(2*weights[x]*weights[y]*mom[(1<<x)^(1<<y)]
                                            for x in range(n) for y in range(x+1,n)
                                            if before[x] == before[y] and after[x] != after[y])
                        else:
                            nonbridge += dV
                        for color in range(2):
                            Sj = source[color]
                            assert zh[Sj] > 0
                            loss = F(0)
                            for bit in (0,1):
                                Q = Sj ^ (ee if bit else 0)
                                if zd[Q] == 0:
                                    num = sum(weights[x]*weights[y] *
                                              zd[Q^(1<<x)^(1<<y)]
                                              for x in range(n) for y in range(n))
                                    loss += t**bit*num/zh[Sj]
                            X[color] += loss
                            excess = F(0)
                            if isbridge:
                                for x in range(n):
                                    for y in range(x+1,n):
                                        if before[x] == before[y] and after[x] != after[y]:
                                            xy = (1<<x)^(1<<y)
                                            g, aa, bb = mh[xy],mh[Sj],mh[Sj^xy]
                                            assert g > 0 and aa > 0
                                            c2 = (bb-g*aa)/(1-g*g)
                                            theta = c2*g/aa
                                            assert 0 <= theta <= 1
                                            excess += 2*weights[x]*weights[y]*(1/g-g)*theta
                                            mass = 2*weights[x]*weights[y]*bb/aa
                                            original_g = mom[xy]
                                            for threshold in (F(1,4),F(1,2)):
                                                if g >= threshold:
                                                    expected[f"high_correlation_{color+1}_{threshold}"] += prob*mass
                                            for limit in (2,5):
                                                if bb/aa <= limit*g:
                                                    expected[f"bounded_amplification_{color+1}_{limit}"] += prob*mass
                                                if bb/aa <= limit*original_g:
                                                    expected[f"full_cut_amplification_{color+1}_{limit}"] += prob*mass
                                            for threshold in (F(1,16),F(1,4)):
                                                if g*original_g >= threshold:
                                                    expected[f"correlation_product_{color+1}_{threshold}"] += prob*mass
                                            if color == 0:
                                                assert (x,y) not in first
                                                first[(x,y)] = e
                                            COUNT["ns_first_pair_checks"] += 1
                                assert loss == dV+excess
                                COUNT["ns_bridge_source_checks"] += 1
                            else:
                                assert loss == 0
                            Y[color] += excess
                        for color,eta in enumerate((eta1,eta2)):
                            if eta >> e & 1:
                                source[color] ^= ee
                        emask = nxt
                    endV = variance(spin_data(n,edges,emask)[2],weights)
                    assert V-endV == bridge+nonbridge
                    assert full_cut <= V-endV
                    assert X[0] == bridge+Y[0]
                    assert X[1] == bridge+Y[1]
                    expected["prob"] += prob
                    expected["loss"] += prob*(V-endV)
                    expected["full_cut"] += prob*full_cut
                    expected["nonbridge"] += prob*nonbridge
                    expected["X1"] += prob*X[0]
                    expected["X2"] += prob*X[1]
                    expected["Y1"] += prob*Y[0]
                    expected["Y2"] += prob*Y[1]
                    COUNT["ns_atoms"] += 1
    assert expected["prob"] == 1
    assert expected["X1"] == (2-2*delta)*V+expected["loss"]
    assert expected["X2"] == expected["loss"]
    assert expected["Y2"] == expected["nonbridge"]
    assert expected["Y1"]-expected["Y2"] == 2*(1-delta)*V
    assert expected["loss"] <= delta*V
    for color in (1,2):
        for threshold in (F(1,4),F(1,2)):
            assert expected[f"high_correlation_{color}_{threshold}"] <= expected["loss"]/threshold**2
        for limit in (2,5):
            assert expected[f"bounded_amplification_{color}_{limit}"] <= limit*expected["loss"]
            assert expected[f"full_cut_amplification_{color}_{limit}"] <= limit*expected["full_cut"]
        for threshold in (F(1,16),F(1,4)):
            assert expected[f"correlation_product_{color}_{threshold}"] <= expected["full_cut"]/threshold
    return {"n":n,"edge_count":len(edges),"variance":str(V),"delta":str(delta),
            "expected":{key:str(value) for key,value in expected.items()}}

def check_three_terminal_obstruction():
    t = F(1,2)
    edges = ((0,1,t),(0,2,t),(0,3,t),(1,4,t))
    B = (1,2,3)
    odd = fourier(conditional_table(5,edges,B,1<<0),B)
    even = fourier(conditional_table(5,edges,B,(1<<0)^(1<<4)),B)
    assert odd[(1<<1)^(1<<2)^(1<<3)] == F(-1,7)
    assert all(odd[1<<i] == F(5,14) for i in B)
    assert even[(1<<2)^(1<<3)] == F(-1,14)
    assert even[0] == F(5,28)
    assert even[(1<<1)^(1<<2)] == F(5,28)
    assert even[(1<<1)^(1<<3)] == F(5,28)
    return {"odd_coefficients":{str(k):str(v) for k,v in odd.items()},
            "even_internal_source_coefficients":{str(k):str(v) for k,v in even.items()},
            "negative_even_pair_coefficient":"-1/14"}

def main():
    check_boundary_sources()
    check_exterior_routing()
    obstacle = check_three_terminal_obstruction()
    ns = [
        ns_fixture(5,((0,1,F(1,3)),(1,2,F(1,3)),(2,3,F(1,3)),
                      (3,0,F(1,3)),(3,4,F(1,3))),
                   (F(1),F(2),F(1),F(1),F(3))),
        ns_fixture(4,((0,1,F(1,2)),(1,2,F(1,2)),(2,3,F(1,2)),
                      (3,0,F(1,2)),(0,2,F(1,2))),
                   (F(1),F(1),F(2),F(1))),
    ]
    result = {"status":"PASS","method":"exact Fraction spin and full parity laws",
              "count":COUNT,"three_terminal_obstruction":obstacle,"ns_fixture":ns,
              "scope":"Finite diagnostics; no critical positivity or scale-uniform source-response bound."}
    out = Path(__file__).with_name("source_ratio_budget_batch20_result.json")
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":result["status"],"count":COUNT,
                      "negative_even_pair_coefficient":"-1/14",
                      "output":str(out)},ensure_ascii=False))
if __name__ == "__main__":
    main()

