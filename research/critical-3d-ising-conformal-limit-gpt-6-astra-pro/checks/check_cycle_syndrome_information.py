"""Exact finite checks of squared-noise interpolation and cycle conditioning.

Run from this unit with uv run --offline python checks/check_cycle_syndrome_information.py.
Use --write-results output/cycle-syndrome-information-checks.json to save the report.
These regression checks supplement the written proof; no floating-point tests are used.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import random
from fractions import Fraction as Q
from pathlib import Path


def signs(n):
    return itertools.product((-1, 1), repeat=n)


def add(table, key, p, mass):
    old_p, old_mass = table.get(key, (Q(0), Q(0)))
    table[key] = old_p + p, old_mass + mass


def information(table):
    total = sum((p for p, _ in table.values()), Q(0))
    assert total > 0
    mean = sum((h for _, h in table.values()), Q(0)) / total
    value = sum((h*h/p for p, h in table.values() if p), Q(0))/total - mean*mean
    assert value >= 0
    return value


def ising_atoms(n, edges, t, w=None, gauge=None):
    """Direct vertex-spin enumeration, also allowing signed edge couplings."""
    if w is None:
        w = (Q(1),)*n
    if gauge is None:
        gauge = (1,)*len(edges)
    atoms = []
    for x in signs(n):
        p = Q(1)
        for (u, v), te, se in zip(edges, t, gauge):
            p *= 1 + se*te*x[u]*x[v]
        h = sum((wi*xi for wi, xi in zip(w, x)), Q(0))**2
        atoms.append((x, p, h))
    z = sum((p for _, p, _ in atoms), Q(0))
    return [(x, p/z, h) for x, p, h in atoms], z/Q(2**n)


def overlap_table(first, second):
    table = {}
    for x, px, h in first:
        for y, py, _ in second:
            add(table, tuple(a*b for a, b in zip(x, y)), px*py, px*py*h)
    return table


def subset_info(table, selected):
    reduced = {}
    for x, (p, h) in table.items():
        add(reduced, tuple(x[i] for i in selected), p, h)
    return information(reduced)


def subsets(n):
    for bits in itertools.product((False, True), repeat=n):
        yield tuple(i for i, b in enumerate(bits) if b)


def components(n, edges, opened):
    parent = list(range(n))
    def find(u):
        while parent[u] != u:
            u = parent[u]
        return u
    for e in opened:
        u, v = edges[e]
        parent[find(u)] = find(v)
    return tuple(find(u) for u in range(n))


def parity_information(first, labels, selected):
    groups = {}
    for u in selected:
        groups.setdefault(labels[u], []).append(u)
    pairs = [(vs[0], u) for vs in groups.values() for u in vs[1:]]
    table = {}
    for x, p, h in first:
        add(table, tuple(x[u]*x[v] for u, v in pairs), p, p*h)
    return information(table)


def forest_bound(first, n, edges, t, selected):
    value = Q(0)
    for opened in subsets(len(edges)):
        probability = Q(1)
        for e, te in enumerate(t):
            probability *= te*te if e in opened else 1-te*te
        if probability:
            value += probability*parity_information(first, components(n, edges, opened), selected)
    return value


def tree_chords(n, edges):
    parent = list(range(n))
    def find(u):
        while parent[u] != u:
            u = parent[u]
        return u
    tree, chords = [], []
    for i, (u, v) in enumerate(edges):
        if find(u) != find(v):
            tree.append(i)
            parent[find(u)] = find(v)
        else:
            chords.append(i)
    assert len(tree) == n-1, 'Connected graph required'
    return tree, chords


def noise_atoms(n, edges, theta, tree, chords):
    """Independent edge signs mapped to vertex noise and fundamental syndromes."""
    adjacency = [[] for _ in range(n)]
    for i in tree:
        u, v = edges[i]
        adjacency[u].append((v, i)); adjacency[v].append((u, i))
    answer = []
    for eta in signs(len(edges)):
        p = Q(1)
        for z, th in zip(eta, theta):
            p *= (1+th*z)/2
        if not p:
            continue
        base = [None]*n
        base[0] = 1
        stack = [0]
        while stack:
            u = stack.pop()
            for v, i in adjacency[u]:
                if base[v] is None:
                    base[v] = base[u]*eta[i]
                    stack.append(v)
        syndrome = tuple(eta[i]*base[edges[i][0]]*base[edges[i][1]] for i in chords)
        for root in (-1, 1):
            answer.append((tuple(root*x for x in base), syndrome, p/2))
    assert sum((p for _, _, p in answer), Q(0)) == 1
    return answer


def syndrome_information(first, noise, selected):
    table = {}
    for x, px, h in first:
        for y, syndrome, py in noise:
            key = syndrome + tuple(x[i]*y[i] for i in selected)
            add(table, key, px*py, px*py*h)
    return information(table)


def check_interpolation(rng):
    count = 0
    for _ in range(40):
        # Completely arbitrary target masses; the involution swaps adjacent outputs.
        raw = [(Q(rng.randrange(1, 10)), Q(rng.randrange(-8, 9))) for _ in range(6)]
        normalizer = sum(p for p, _ in raw)
        p = [a/normalizer for a, _ in raw]
        h = [p[i]*raw[i][1] for i in range(6)]
        def f(theta):
            table = {i: ((1+theta)*p[i]/2+(1-theta)*p[i^1]/2,
                         (1+theta)*h[i]/2+(1-theta)*h[i^1]/2) for i in range(6)}
            return information(table)
        for theta in (Q(0), Q(1, 5), Q(1, 2), Q(9, 10), Q(1)):
            direct = f(theta)
            assert direct == f(-theta)
            assert direct <= (1-theta*theta)*f(0)+theta*theta*f(1)
            exact = f(0)
            for i in (0, 2, 4):
                P = (p[i]+p[i^1])/2; D = (p[i]-p[i^1])/2
                A = (h[i]+h[i^1])/2; B = (h[i]-h[i^1])/2
                exact += 2*theta*theta*(P*B-D*A)**2/(P*(P*P-theta*theta*D*D))
            assert direct == exact
            count += 1
    return count


def run():
    rng = random.Random(20261003)
    interpolation_checks = check_interpolation(rng)
    half = Q(1, 2)
    cases = [
        (1, (), (), (Q(1),)),
        (2, ((0,1),), (half,), (Q(1), Q(1))),
        (3, ((0,1),(1,2)), (Q(1,3), Q(3,4)), (Q(1),Q(0),Q(2))),
        (4, ((0,1),(0,2),(0,3)), (Q(0),half,Q(9,10)), (Q(1),Q(2),Q(0),Q(1))),
        (5, ((0,1),(0,2),(1,3),(1,4)), (Q(1,3),half,Q(2,3),Q(3,4)), (Q(1),)*5),
        (3, ((0,1),(1,2),(2,0)), (half,)*3, (Q(1),Q(1),Q(0))),
        (4, ((0,1),(1,2),(2,3),(3,0)), (Q(1,3),)*4, (Q(1),Q(1),Q(0),Q(0))),
        (4, ((0,1),(1,2),(2,0),(2,3)), (half,Q(1,3),Q(2,3),Q(0)), (Q(1),)*4),
        (4, ((0,1),(1,2),(2,3),(3,0),(0,2)), (Q(1,3),)*5, (Q(0),Q(1),Q(2),Q(1))),
    ]
    graph_checks = sector_checks = probability_checks = endpoint_checks = mask_checks = 0
    samples = []
    for case, (n, edges, t, w) in enumerate(cases):
        first, zht = ising_atoms(n, edges, t, w)
        second, _ = ising_atoms(n, edges, t)
        # One deliberately non-Ising, non-even target to check arbitrary-first-law scope.
        variants = [first]
        if n == 3 and len(edges) == 2:
            raw = [(x, Q(i+1), Q((-1)**i*(i+2),3)) for i,x in enumerate(signs(n))]
            z = sum(p for _,p,_ in raw)
            variants.append([(x,p/z,h) for x,p,h in raw])
        tree, chords = tree_chords(n, edges)
        noise = noise_atoms(n, edges, t, tree, chords)
        masses = {}
        for y, label, p in noise:
            add(masses, (label,y), p, Q(0))
        for label in signs(len(chords)):
            p_label = sum((p for y,l,p in noise if l == label), Q(0))
            if label == (1,)*len(chords):
                assert p_label == zht/Q(2**len(chords))
            gauge = [1]*len(edges)
            for e, se in zip(chords,label):
                gauge[e] = se
            signed, _ = ising_atoms(n,edges,t,gauge=gauge)
            for y, py, _ in signed:
                assert masses.get((label,y),(Q(0),Q(0)))[0] == p_label*py
                probability_checks += 1
        for prior in variants:
            original = overlap_table(prior,second)
            J, A, K = {}, {}, {}
            for selected in subsets(n):
                j = subset_info(original,selected)
                annealed = syndrome_information(prior,noise,selected)
                k = forest_bound(prior,n,edges,t,selected)
                pplus = zht/Q(2**len(chords))
                assert pplus*j <= annealed <= k, (case,selected,j,annealed,k)
                if len(selected)<2:
                    assert j == annealed == k == 0
                if not chords:
                    assert annealed == j
                J[selected], A[selected], K[selected] = j, annealed, k
                graph_checks += 1
                sector_checks += 1
            # Directly verify the final zero/one-noise experiment for selected outputs.
            for selected in [tuple(range(n)), tuple(range(min(2,n)))]:
                total = Q(0)
                for opened in subsets(len(edges)):
                    weight = Q(1)
                    for e,te in enumerate(t):
                        weight *= te*te if e in opened else 1-te*te
                    if weight:
                        theta = tuple(Q(int(e in opened)) for e in range(len(edges)))
                        endpoint_noise = noise_atoms(n,edges,theta,tree,chords)
                        value = syndrome_information(prior,endpoint_noise,selected)
                        parity = parity_information(prior,components(n,edges,opened),selected)
                        assert value == parity
                        total += weight*value
                        endpoint_checks += 1
                assert total == K[selected]
            q = tuple(Q((i%3)+1,4) for i in range(n))
            jmix = kmix = Q(0)
            for selected in subsets(n):
                weight = Q(1)
                for i,qi in enumerate(q):
                    weight *= qi if i in selected else 1-qi
                jmix += weight*J[selected]; kmix += weight*K[selected]
            assert zht*jmix/Q(2**len(chords)) <= kmix
            mask_checks += 1
            if case in (5,6):
                selected = (0,1)
                samples.append(dict(vertices=n,edges=len(edges),t=[str(x) for x in t],
                                    selected=list(selected),J=str(J[selected]),K=str(K[selected]),
                                    p_plus=str(zht/Q(2**len(chords))),
                                    corrected_upper=str(K[selected]*2**len(chords)/zht)))
    return dict(arithmetic='fractions.Fraction; exact enumeration',seed=20261003,
                interpolation_identity_and_chord_checks=interpolation_checks,
                graph_models=len(cases),prior_variants=10,
                fixed_mask_inequality_checks=graph_checks,annealed_checks=sector_checks,
                syndrome_probability_atom_checks=probability_checks,
                erased_endpoint_parity_identities=endpoint_checks,
                heterogeneous_mask_checks=mask_checks,cycle_samples=samples,
                all_checks_passed=True,
                scope='Finite regression evidence; universal comparison is proved in the accompanying note.',
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args = parser.parse_args()
    text = json.dumps(run(),indent=2,ensure_ascii=False)+'\n'
    print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text,encoding='utf-8')

if __name__ == '__main__':
    main()
