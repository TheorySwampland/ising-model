"""Exact original-current versus two-terminal forest reduction, batch 15.

Run with uv run python. All probabilities are Fractions; integer current counts
are summed by exact hyperbolic/high-temperature normalizers, never truncated.
The checks compare full induced-graph component activity with independent
quotient bonds, including actual remaining-domain variances and fresh losses.
"""
from fractions import Fraction as F
from functools import lru_cache
import json


def subsets(s):
    u = s
    while True:
        yield u
        if not u:
            break
        u = (u - 1) & s


def bitlist(s):
    return [i for i in range(s.bit_length()) if s >> i & 1]


def rat(x):
    return str(x.numerator) + '/' + str(x.denominator)


def actual(n, edges, tangent, weights):
    p, q = tangent.numerator, tangent.denominator
    count = 1 << n
    Z, G, activity, V, gamma, psi, B = [], [], [], [], [], [], []
    kernel_checks = 0
    for s in range(count):
        es = [(a, b) for a, b in edges if s >> a & 1 and s >> b & 1]
        m = len(es)
        normal = {}
        for mask in range(1 << m):
            boundary = 0
            for j, (a, b) in enumerate(es):
                if mask >> j & 1:
                    boundary ^= (1 << a) | (1 << b)
            k = mask.bit_count()
            normal[boundary] = normal.get(boundary, 0) + p ** k * q ** (m-k)
        i0 = normal[0]
        Z.append(F(i0*i0, (q*q-p*p)**m))
        gs = {(a, b): F(normal.get((1 << a) ^ (1 << b), 0), i0)
              for a in bitlist(s) for b in bitlist(s)}
        G.append(gs)
        V.append(sum((weights[a]*weights[b]*g for (a,b),g in gs.items()), F(0)))
        if s:
            root = s & -s
            c = Z[s] - sum((activity[u]*Z[s ^ u] for u in subsets(s)
                           if u and u != s and u & root), F(0))
        else:
            c = F(0)
        assert c >= 0
        activity.append(c)
        gams = {z: F(0) for z in bitlist(s)}
        mass = {z: F(0) for z in bitlist(s)}
        pairhit = {(a,b): F(0) for a in bitlist(s) for b in bitlist(s)}
        for u in subsets(s):
            if not u:
                continue
            prob = activity[u]*Z[s ^ u]/Z[s]
            loss = V[s]-V[s ^ u]
            assert loss >= 0
            for z in bitlist(u):
                gams[z] += prob*loss*loss
                mass[z] += prob
            for a in bitlist(u):
                for b in bitlist(u):
                    pairhit[a,b] += prob
        for z in bitlist(s):
            assert mass[z] == 1
            kernel_checks += 1
        for a,b in pairhit:
            assert pairhit[a,b] == gs[a,b]**2
            kernel_checks += 1
        gamma.append(gams)
        psi.append(sum((weights[z]*gams[z] for z in gams), F(0)))
        bs = sum((weights[z] for z in bitlist(s)), F(0))*psi[s]
        for u in subsets(s):
            if u:
                bs -= sum((weights[z] for z in bitlist(u)), F(0))*activity[u]*Z[s ^ u]/Z[s]*psi[s ^ u]
        B.append(bs)
    return dict(Z=Z,G=G,activity=activity,V=V,gamma=gamma,psi=psi,B=B,kernel_checks=kernel_checks)


def quotient_factory(terminals, cells, source, domain, data):
    active = domain & sum(1 << z for z in terminals)
    params = []
    for a,b,vertices in cells:
        if active >> a & 1 and active >> b & 1:
            ds = domain & sum(1 << z for z in vertices)
            params.append((a,b,data['G'][ds][a,b]))

    @lru_cache(None)
    def variance(s):
        adjacency = {a: [] for a in bitlist(s)}
        for a,b,t in params:
            if s >> a & 1 and s >> b & 1:
                adjacency[a].append((b,t)); adjacency[b].append((a,t))
        answer = F(0)
        correlations = {}
        for a in adjacency:
            stack = [(a,-1,F(1))]
            while stack:
                b, prev, value = stack.pop()
                answer += source[a]*source[b]*value
                correlations[a,b] = value
                stack += [(c,b,value*t) for c,t in adjacency[b] if c != prev]
        return answer, correlations

    @lru_cache(None)
    def distribution(s):
        es = [(a,b,t*t) for a,b,t in params if s >> a & 1 and s >> b & 1]
        result = []
        for mask in range(1 << len(es)):
            clusters = {a: 1 << a for a in bitlist(s)}
            prob = F(1)
            for j,(a,b,p) in enumerate(es):
                if mask >> j & 1:
                    prob *= p
                    union = clusters[a] | clusters[b]
                    for c in bitlist(union):
                        clusters[c] = union
                else:
                    prob *= 1-p
            if prob:
                result.append((prob, clusters))
        assert sum((p for p,_ in result),F(0)) == 1
        return result

    @lru_cache(None)
    def losses(s):
        vs, _ = variance(s)
        gs = {z:F(0) for z in bitlist(s)}
        for prob, clusters in distribution(s):
            for z in gs:
                loss = vs-variance(s ^ clusters[z])[0]
                gs[z] += prob*loss*loss
        ps = sum((source[z]*gs[z] for z in gs),F(0))
        return gs, ps

    gs, ps = losses(active)
    bs = F(0)
    for prob, clusters in distribution(active):
        bs += prob*sum((source[z]*(ps-losses(active ^ clusters[z])[1]) for z in gs),F(0))
    return active, variance, distribution, gs, ps, bs


def fixture(name, n, edges, cells, tangent):
    terminals = list(range(5))
    source = [F(x) for x in [1,2,1,3,2]+[0]*(n-5)]
    d = actual(n, edges, tangent, source)
    check = dict(domains=1<<n, positive_source_locations=5, kernel_identities=d['kernel_checks'],
                 root_partition_equalities=0, complement_variance_equalities=0,
                 gamma_equalities=0, covariance_equalities=0, psi_equalities=0,
                 B_equalities=0, stronger_B_bounds=0, full_domain_gamma_comparisons=0)
    for s in range(1 << n):
        active, variance, distribution, gs, ps, bs = quotient_factory(terminals,cells,source,s,d)
        vf,corr = variance(active)
        assert vf == d['V'][s]
        for a in bitlist(active):
            for b in bitlist(active):
                assert corr.get((a,b),F(0)) == d['G'][s][a,b]
                check['covariance_equalities'] += 1
        for z in bitlist(active):
            actual_partition = {}
            for u in subsets(s):
                if u >> z & 1:
                    p = d['activity'][u]*d['Z'][s ^ u]/d['Z'][s]
                    if p:
                        k = u & active
                        actual_partition[k] = actual_partition.get(k,F(0))+p
                        assert d['V'][s ^ u] == variance(active ^ k)[0]
                        check['complement_variance_equalities'] += 1
            forest_partition = {}
            for p, clusters in distribution(active):
                k = clusters[z]
                forest_partition[k] = forest_partition.get(k,F(0))+p
            assert actual_partition == forest_partition
            check['root_partition_equalities'] += 1
            assert gs[z] == d['gamma'][s][z]
            check['gamma_equalities'] += 1
            assert d['gamma'][s][z] <= d['gamma'][-1][z]
            check['full_domain_gamma_comparisons'] += 1
        assert ps == d['psi'][s]
        assert bs == d['B'][s]
        check['psi_equalities'] += 1; check['B_equalities'] += 1
        lower = sum((source[z]*d['gamma'][s][z]*sum((source[w]*d['G'][s][w,z]**2
                      for w in bitlist(active)), F(0)) for z in bitlist(active)), F(0))
        assert bs >= lower
        check['stronger_B_bounds'] += 1
    return dict(name=name,n=n,edges=edges,cells=cells,tangent=rat(tangent),source=list(map(rat,source)),
                checks=check,full=dict(V=rat(d['V'][-1]),Psi=rat(d['psi'][-1]),B=rat(d['B'][-1])),
                status='PASS')


def cycle_bypass():
    # a=0, b=1, x=2, y=3. Source at x invalidates the two-terminal source condition.
    source = [F(1),F(1),F(1,12),F(0)]
    d = actual(4,[(0,2),(2,1),(1,3),(3,0)],F(1,2),source)
    H,A,C=15,7,4
    dh=d['V'][H]-d['V'][H ^ C]
    da=d['V'][A]-d['V'][A ^ C]
    assert dh-da == F(-1,34)
    ph=d['activity'][C]*d['Z'][H ^ C]/d['Z'][H]
    pa=d['activity'][C]*d['Z'][A ^ C]/d['Z'][A]
    assert ph>0 and pa>0
    assert d['B'][H]>0 and d['B'][A]>0
    return dict(full_loss=rat(dh),path_loss=rat(da),difference=rat(dh-da),
                full_record_probability=rat(ph),path_record_probability=rat(pa),
                full_B=rat(d['B'][H]),path_B=rat(d['B'][A]),
                scope='Pathwise loss failure only; no averaged sign counterexample.',status='PASS')


def main():
    triangle_edges=[(0,1),(1,2),(1,5),(5,2),(2,3),(3,4)]
    triangle_cells=[(0,1,[0,1]),(1,2,[1,2,5]),(2,3,[2,3]),(3,4,[3,4])]
    theta_edges=[(0,1),(2,3),(3,4)]+[(a,i) for a in [1,2] for i in [5,6,7]]
    theta_cells=[(0,1,[0,1]),(1,2,[1,2,5,6,7]),(2,3,[2,3]),(3,4,[3,4])]
    results=[fixture('five_source_triangle_chain',6,triangle_edges,triangle_cells,F(1,3)),
             fixture('five_source_triangle_chain_stronger',6,triangle_edges,triangle_cells,F(2,3)),
             fixture('five_source_K2_3_cell_chain',8,theta_edges,theta_cells,F(1,2))]
    return dict(arithmetic='Exact rational high-temperature expansion and complete original integer-current component recurrence; no count cutoff.',
                models=results,cycle_bypass=cycle_bypass(),
                scope='Finite calibration only. No critical or infinite-volume inference.',status='PASS')


if __name__ == '__main__':
    print(json.dumps(main(),indent=2)+'\n',end='')
