"""Exact terminal-compression checks. No simulation or rounded eigenvalues.

Run from the unit: uv run --offline python checks/check_terminal_compression.py
Add --write-results output/terminal-compression-checks.json to store a report.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

Spin = tuple[int, ...]
Table = dict[Spin, tuple[Q, Q]]
Edge = tuple[int, int]


def states(n: int):
    return itertools.product((-1, 1), repeat=n)


def ising(n: int, edges: list[Edge], t: list[Q]) -> dict[Spin, Q]:
    if len(edges) != len(t) or any(not 0 <= a < 1 for a in t):
        raise ValueError('Finite nonnegative couplings and matching edge list required.')
    masses = {}
    for x in states(n):
        p = Q(1)
        for (u, v), a in zip(edges, t):
            p *= 1 + a*x[u]*x[v]
        masses[x] = p
    z = sum(masses.values(), Q(0))
    return {x: p/z for x, p in masses.items()}


def add(table: Table, key: Spin, p: Q, h: Q) -> None:
    a, b = table.get(key, (Q(0), Q(0)))
    table[key] = a+p, b+h


def marginal(prior: dict[Spin, Q], target: dict[Spin, Q], ports: tuple[int, ...]) -> Table:
    ans: Table = {}
    for x, p in prior.items():
        add(ans, tuple(x[i] for i in ports), p, p*target[x])
    return ans


def variance(table: Table) -> Q:
    mean = sum((h for p, h in table.values()), Q(0))
    return sum((h*h/p for p, h in table.values() if p), Q(0))-mean*mean


def overlap_info(prior: Table, noise: dict[Spin, Q]) -> Q:
    ans: Table = {}
    for x, (p, h) in prior.items():
        for z, q in noise.items():
            add(ans, tuple(a*b for a, b in zip(x, z)), p*q, h*q)
    return variance(ans)


def moment(prior: dict[Spin, Q], indices: tuple[int, ...]) -> Q:
    ans = Q(0)
    for x, p in prior.items():
        a = 1
        for i in indices:
            a *= x[i]
        ans += p*a
    return ans


def terminal_forest(noise: dict[Spin, Q], labels: tuple[int, ...], fresh: int):
    """Return edges and SQUARED reliabilities; no algebraic roots are evaluated."""
    k = len(labels)
    if k > 3:
        raise ValueError('At most three terminals.')
    if k <= 1:
        return [], []
    g = {(i, j): moment(noise, (i, j)) for i in range(k) for j in range(i+1, k)}
    for v in g.values():
        assert 0 <= v < 1
    if k == 2:
        return [(labels[0], labels[1])], [g[0, 1]**2]
    a, b, c = g[0, 1], g[0, 2], g[1, 2]
    assert a*b <= c and a*c <= b and b*c <= a
    # All eight probabilities are determined by the three pair correlations.
    for y, p in noise.items():
        assert p == (1+a*y[0]*y[1]+b*y[0]*y[2]+c*y[1]*y[2])/8
    if not a*b*c:
        positive = [(pair, v) for pair, v in g.items() if v]
        assert len(positive) <= 1
        return ([(labels[i], labels[j]) for (i, j), v in positive],
                [v*v for pair, v in positive])
    opening = [a*b/c, a*c/b, b*c/a]
    assert all(0 <= v <= 1 for v in opening)
    assert opening[0]*opening[1] == a*a
    assert opening[0]*opening[2] == b*b
    assert opening[1]*opening[2] == c*c
    return [(fresh, i) for i in labels], opening


def component_labels(n: int, edges: list[Edge], mask: int) -> tuple[int, ...]:
    parent = list(range(n))
    def root(i: int) -> int:
        while parent[i] != i:
            i = parent[i]
        return i
    for j, (u, v) in enumerate(edges):
        if mask >> j & 1:
            a, b = root(u), root(v)
            parent[max(a, b)] = min(a, b)
    return tuple(root(i) for i in range(n))


def partitions(n: int, edges: list[Edge], opening: list[Q]):
    ans: dict[tuple[int, ...], Q] = {}
    for mask in range(1 << len(edges)):
        p = Q(1)
        for j, a in enumerate(opening):
            p *= a if mask >> j & 1 else 1-a
        if p:
            key = component_labels(n, edges, mask)
            ans[key] = ans.get(key, Q(0))+p
    assert sum(ans.values(), Q(0)) == 1
    return ans


def parity_information(prior: Table, labels: tuple[int, ...], components: tuple[int, ...]) -> Q:
    groups: dict[int, list[int]] = {}
    for i, label in enumerate(labels):
        groups.setdefault(components[label], []).append(i)
    pairs = [(items[0], j) for items in groups.values() for j in items[1:]]
    ans: Table = {}
    for x, (p, h) in prior.items():
        add(ans, tuple(x[i]*x[j] for i, j in pairs), p, h)
    return variance(ans)


def comparison(prior: Table, noise: dict[Spin, Q], labels: tuple[int, ...], parts):
    j = overlap_info(prior, noise)
    k = sum((p*parity_information(prior, labels, cs) for cs, p in parts.items()), Q(0))
    assert 0 <= j <= k
    return j, k


def double_current_support(n: int, edges: list[Edge], t: list[Q]):
    """Exact support law via subset CDF and Moebius inversion, not current cutoff."""
    m = len(edges)
    z = [Q(0)]*(1 << m)
    absent = [Q(1)]*(1 << m)
    for mask in range(1 << m):
        boundary = 0
        weight = Q(1)
        for i, ((u, v), a) in enumerate(zip(edges, t)):
            if mask >> i & 1:
                boundary ^= (1 << u) | (1 << v)
                weight *= a
            else:
                absent[mask] *= 1-a*a
        if not boundary:
            z[mask] = weight
    for i in range(m):
        for mask in range(1 << m):
            if mask >> i & 1:
                z[mask] += z[mask ^ (1 << i)]
    cdf = [absent[mask]*(z[mask]/z[-1])**2 for mask in range(1 << m)]
    pmf = list(cdf)
    for i in range(m):
        for mask in range(1 << m):
            if mask >> i & 1:
                pmf[mask] -= pmf[mask ^ (1 << i)]
    assert all(p >= 0 for p in pmf) and sum(pmf, Q(0)) == 1
    # Independently sum each subset of the recovered exact-support law.
    for mask in range(1 << m):
        assert sum((pmf[a] for a in range(1 << m) if a & mask == a), Q(0)) == cdf[mask]
    ans = {}
    for mask, p in enumerate(pmf):
        cs = component_labels(n, edges, mask)
        ans[cs] = ans.get(cs, Q(0))+p
    return ans


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    graphs = [
        (3, [(0, 1), (1, 2), (2, 0)], [Q(1, 3)]*3),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [Q(1, 3)]*4),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], [Q(1, 2), Q(1, 5), Q(3, 4), Q(1, 3), Q(1, 4)]),
        (4, list(itertools.combinations(range(4), 2)), [Q(1, 4)]*6),
        (5, [(i, (i+1) % 5) for i in range(5)], [Q(1, 10), Q(4, 5), Q(1, 4), Q(0), Q(1, 2)]),
        (6, [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)], [Q(1, 3)]*7),
        (8, [(i, i ^ (1 << k)) for i in range(8) for k in range(3) if i < (i ^ (1 << k))], [Q(1, 5)]*12),
    ]
    comparisons = 0
    terminals = 0
    square_guards = 0
    for n, es, t in graphs:
        noise = ising(n, es, t)
        priors = [noise, ising(n, es, [Q(1, 20)]*len(es))]
        xs = list(noise)
        z = sum(range(1, len(xs)+1))
        priors.append({x: Q(i+1, z) for i, x in enumerate(xs)})
        targets = [
            {x: Q(sum((i % 3+1)*x[i] for i in range(n))**2) for x in xs},
            {x: Q(x[0]-2*x[-1]+3*x[0]*x[-1]) for x in xs},
        ]
        for k in range(1, 4):
            all_ports = list(itertools.combinations(range(n), k))
            # Every terminal set for n<=6; a fixed spread of sets in the cube.
            if n == 8:
                all_ports = all_ports[::max(1, len(all_ports)//8)]
            for ports in all_ports:
                nt = {x: p for x, (p, h) in marginal(noise, targets[0], ports).items()}
                edges, probs = terminal_forest(nt, tuple(range(k)), k)
                parts = partitions(k+1, edges, probs)
                for i, j in itertools.combinations(range(k), 2):
                    conn = sum((p for cs, p in parts.items() if cs[i] == cs[j]), Q(0))
                    assert conn == moment(nt, (i, j))**2
                for prior in priors:
                    for target in targets:
                        comparison(marginal(prior, target, ports), nt, tuple(range(k)), parts)
                        comparisons += 1
                terminals += 1
    # Two bipartite cyclic blocks, both with three active terminals.
    n = 7
    blocks = [([(0, 1), (1, 2), (2, 3), (3, 0)], (1, 2, 3)),
              ([(3, 4), (4, 5), (5, 6), (6, 3)], (3, 4, 5))]
    es = blocks[0][0]+blocks[1][0]
    t = [Q(1, 3)]*4+[Q(1, 2)]*4
    original = ising(n, es, t)
    eff_edges: list[Edge] = []
    eff_p: list[Q] = []
    factors = []
    for index, (bes, ports) in enumerate(blocks):
        block = ising(n, bes, t[index*4:(index+1)*4])
        factor = {x: p for x, (p, h) in marginal(block, {x: Q(0) for x in block}, ports).items()}
        edges, probs = terminal_forest(factor, ports, n+index)
        eff_edges.extend(edges)
        eff_p.extend(probs)
        factors.append(factor)
    selected = (1, 2, 4, 5)
    glued = {}
    for y in states(4):
        glued[y] = sum((2*factors[0][y[0], y[1], r]*factors[1][r, y[2], y[3]] for r in (-1, 1)), Q(0))
    nt = {x: p for x, (p, h) in marginal(original, {x: Q(0) for x in original}, selected).items()}
    assert glued == nt
    parts = partitions(n+2, eff_edges, eff_p)
    for i, j in itertools.combinations(range(4), 2):
        conn = sum((p for cs, p in parts.items() if cs[selected[i]] == cs[selected[j]]), Q(0))
        assert conn == moment(nt, (i, j))**2
    block_comparisons = 0
    for prior in (original, ising(n, es, [Q(1, 20)]*8)):
        for source in ([Q(1)]*7, [Q(0), Q(1), Q(0), Q(2), Q(0), Q(1), Q(3)], [Q(-1), Q(2), Q(1), Q(0), Q(0), Q(3), Q(1)]):
            H = {x: sum((w*a for w, a in zip(source, x)), Q(0))**2 for x in prior}
            comparison(marginal(prior, H, selected), nt, selected, parts)
            block_comparisons += 1
    # All-four-terminal tree metric obstruction, at exact rational parameters.
    for t in (Q(1, 100), Q(1, 10), Q(1, 3), Q(1, 2), Q(3, 4), Q(99, 100)):
        a = (t+t**3)/(1+t**4)
        b = 2*t*t/(1+t**4)
        assert a > b > 0
        assert a*a > b*b
        square_guards += 1
    # The squared-current candidate is NOT an arbitrary-target comparison.
    es = [(1, 0), (2, 0), (3, 2), (1, 2), (1, 3)]
    t = [Q(1, 10), Q(4, 5), Q(3, 100), Q(3, 100), Q(1, 5)]
    p = ising(4, es, t)
    S = (0, 2, 3)
    H = {x: Q(x[0]+x[2]-20*x[3])**2 for x in p}
    nt = {x: v for x, (v, h) in marginal(p, H, S).items()}
    inp = marginal(p, H, S)
    J = overlap_info(inp, nt)
    current = double_current_support(4, es, t)
    K = sum((q*parity_information(inp, S, cs) for cs, q in current.items()), Q(0))
    assert J-K > Q(1, 50)
    for i, j in itertools.combinations(range(4), 2):
        assert sum((q for cs, q in current.items() if cs[i] == cs[j]), Q(0)) == moment(p, (i, j))**2
    ee, ep = terminal_forest(nt, tuple(range(3)), 3)
    _, corrected = comparison(inp, nt, tuple(range(3)), partitions(4, ee, ep))
    report = {
        'arithmetic': 'fractions.Fraction; exact finite enumeration',
        'single_block_graphs': len(graphs), 'terminal_sets': terminals,
        'arbitrary_prior_target_comparisons': comparisons,
        'two_square_block_full_law_identities': 1,
        'two_square_block_comparisons': block_comparisons,
        'four_terminal_square_guards': square_guards,
        'matched_current_counterexample': {
            'edges': es, 't': [str(v) for v in t], 'observed': list(S),
            'probe': 'sigma_0+sigma_2-20 sigma_3 (SIGNED weights)',
            'J': str(J), 'K_double_current': str(K), 'J_minus_K': str(J-K),
            'gap_exceeds': '1/50', 'K_terminal_compression': str(corrected),
            'scope': 'Disproves arbitrary-target replacement only; nonnegative-probe conjecture not refuted.'},
        'all_checks_passed': True,
        'scope': 'Finite regression checks; universal results rest on the written proofs.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
