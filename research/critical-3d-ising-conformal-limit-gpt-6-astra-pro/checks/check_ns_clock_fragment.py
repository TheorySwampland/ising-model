"""Fresh exact finite diagnostic for P24's coloured replay/clock and fragment budget.

No prior diagnostic is imported or executed. Five analytically summed two-current
classes retain both parities and positive union support. This quotient suffices
for the tested maps, not for certification of every integer multiplicity. Direct
spin sums and a separate high-temperature partition enumerate all physical labels.
All arithmetic in assertions is rational. Critical/infinite-volume claims remain
analytic; the finite susceptibility surrogate is explicitly min(F(x)/w(x)).
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
import hashlib
import json


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def solve(matrix, rhs):
    n = len(rhs)
    a = [list(matrix[i])+[rhs[i]] for i in range(n)]
    for k in range(n):
        j = next(j for j in range(k, n) if a[j][k])
        a[k], a[j] = a[j], a[k]
        c = a[k][k]
        a[k] = [x/c for x in a[k]]
        for j in range(n):
            if j != k:
                c = a[j][k]
                a[j] = [x-c*y for x, y in zip(a[j], a[k])]
    return [row[-1] for row in a]


def fixture(name, coordinates, edges, t, w, probe):
    n, ne = len(w), len(edges)
    full_edges, full_vertices = (1 << ne)-1, (1 << n)-1
    edge_boundary = [(1 << a) ^ (1 << b) for a, b in edges]
    degree = max(sum(v in e for e in edges) for v in range(n))
    assert all(sum(abs(a-b) for a, b in zip(coordinates[u], coordinates[v])) == 1
               for u, v in edges)
    for u, v in combinations(range(n), 2):
        assert ((u, v) in edges or (v, u) in edges) == (
            sum(abs(a-b) for a, b in zip(coordinates[u], coordinates[v])) == 1)

    def vertices(mask):
        return tuple(i for i in range(n) if mask >> i & 1)

    @lru_cache(None)
    def components(mask):
        unseen, out = full_vertices, []
        while unseen:
            root = (unseen & -unseen).bit_length()-1
            c, todo = 1 << root, [root]
            while todo:
                a = todo.pop()
                for k, (u, v) in enumerate(edges):
                    if mask >> k & 1 and a in (u, v):
                        b = v if a == u else u
                        if not (c >> b & 1):
                            c |= 1 << b
                            todo.append(b)
            unseen &= ~c
            out.append(c)
        return tuple(out)

    def component(mask, v):
        return next(c for c in components(mask) if c >> v & 1)

    @lru_cache(None)
    def partitions(mask):
        # Independent high-temperature expansion, retaining isolated vertices.
        out = [F(0)]*(1 << n)
        active = [k for k in range(ne) if mask >> k & 1]
        for bits in product((0, 1), repeat=len(active)):
            boundary, power = 0, 0
            for k, bit in zip(active, bits):
                if bit:
                    boundary ^= edge_boundary[k]
                    power += 1
            out[boundary] += t**power
        return tuple(out)

    @lru_cache(None)
    def spin(mask):
        # Direct Ising spin oracle: exp(J ss) / cosh(J) = 1+t ss.
        z, moments = F(0), [F(0)]*(1 << n)
        for signs in product((-1, 1), repeat=n):
            mass = F(1)
            for k, (a, b) in enumerate(edges):
                if mask >> k & 1:
                    mass *= 1+t*signs[a]*signs[b]
            z += mass
            for subset in range(1 << n):
                character = 1
                for i in vertices(subset):
                    character *= signs[i]
                moments[subset] += mass*character
        g = tuple(x/z for x in moments)
        p = partitions(mask)
        assert z == (1 << n)*p[0]
        assert all(g[s] == p[s]/p[0] for s in range(1 << n))
        return tuple(tuple(g[(1 << a) ^ (1 << b)] for b in range(n))
                     for a in range(n)), g

    def variance(matrix, weights):
        return sum((weights[a]*weights[b]*matrix[a][b]
                    for a in range(n) for b in range(n)), F(0))

    original_g, original_moments = spin(full_edges)
    potential = [dot(row, w) for row in original_g]
    V = dot(w, potential)
    fourth = sum((w[a]*w[b]*w[x]*w[y]*original_moments[
        (1 << a) ^ (1 << b) ^ (1 << x) ^ (1 << y)]
        for a, b, x, y in product(range(n), repeat=4)), F(0))
    delta = (3*V*V-fourth)/(2*V*V)
    z0 = partitions(full_edges)[0]

    @lru_cache(None)
    def deleted_variance(c):
        mask = sum(1 << k for k, (a, b) in enumerate(edges)
                   if not (c >> a & 1 or c >> b & 1))
        ww = tuple(F(0) if c >> a & 1 else w[a] for a in range(n))
        return variance(spin(mask)[0], ww)

    # (first parity, second parity, positive union, normalized edge weight).
    classes = ((0, 0, 0, 1-t*t), (0, 0, 1, t*t),
               (1, 0, 1, t), (0, 1, 1, t), (1, 1, 1, t*t))
    swap = (0, 1, 3, 2, 4)
    configs = []
    for values in product(range(5), repeat=ne):
        s1, s2, support, mass = 0, 0, 0, F(1)
        for k, value in enumerate(values):
            p1, p2, pos, weight = classes[value]
            s1 ^= edge_boundary[k] if p1 else 0
            s2 ^= edge_boundary[k] if p2 else 0
            support |= (1 << k) if pos else 0
            mass *= weight
        configs.append((values, s1, s2, support, mass))

    def decor(values, support, a, b):
        c = component(support, a)
        assert c >> b & 1
        inside = tuple(values[k] if c >> u & 1 and c >> v & 1 else -1
                       for k, (u, v) in enumerate(edges))
        return a, b, c, inside

    @lru_cache(None)
    def run(values, a, b):
        mask, s1, s2 = full_edges, (1 << a) ^ (1 << b), 0
        trace, states = [], []
        while s1 or s2:
            origin = min(vertices(s1 | s2))
            k = next(k for k, edge in enumerate(edges)
                     if mask >> k & 1 and origin in edge)
            states.append((mask, s1, s2, origin, k))
            p1, p2 = classes[values[k]][:2]
            trace.append((origin, k, p1, p2))
            mask &= ~(1 << k)
            s1 ^= edge_boundary[k] if p1 else 0
            s2 ^= edge_boundary[k] if p2 else 0
            if partitions(mask)[s1] == 0 or partitions(mask)[s2] == 0:
                return True, tuple(trace), tuple(states), mask
        return False, tuple(trace), tuple(states), mask

    @lru_cache(None)
    def first_loss(mask, s1, s2, k):
        after = mask & ~(1 << k)
        before_z, after_z = partitions(mask), partitions(after)
        loss = F(0)
        for e1, e2 in product((0, 1), repeat=2):
            r1 = s1 ^ (edge_boundary[k] if e1 else 0)
            r2 = s2 ^ (edge_boundary[k] if e2 else 0)
            if after_z[r1]*after_z[r2] != 0:
                continue
            for x, y in product(range(n), repeat=2):
                loss += (w[x]*w[y]*t**(e1+e2)*
                         after_z[r1 ^ (1 << x) ^ (1 << y)]*after_z[r2])
        return loss/(before_z[s1]*before_z[s2])

    original_eta, ordinary = defaultdict(F), defaultdict(F)
    original_clock = defaultdict(F)
    original_count, original_repeated = 0, 0
    for values, s1, s2, support, mass in configs:
        if s2:
            continue
        for a, b in product(range(n), repeat=2):
            if s1 != ((1 << a) ^ (1 << b)):
                continue
            atom = w[a]*w[b]*mass/(V*z0*z0)
            eta = decor(values, support, a, b)
            original_eta[eta] += atom
            killed, trace, states, mask = run(values, a, b)
            assert not killed
            ordinary[a, b, trace] += atom
            clock = F(0)
            for mm, r1, r2, origin, k in states:
                clock += probe[origin]
                original_clock[clock] += atom*first_loss(mm, r1, r2, k)/V
            original_count += 1
            original_repeated += (a == b)
    assert sum(ordinary.values()) == 1

    killed_clock, B_eta, B_replays = defaultdict(F), defaultdict(F), defaultdict(F)
    B_mass = B_first = B_second = collision_killed = all_killed = F(0)
    marked_count = repeated_count = B_count = 0
    transport_count = reconstruction_count = empty_replays_nonempty_kill = 0
    for values, s1, s2, support, mass in configs:
        if s2:
            continue
        for a, b, x, y in product(range(n), repeat=4):
            if s1 != ((1 << a) ^ (1 << b) ^ (1 << x) ^ (1 << y)):
                continue
            atom = w[a]*w[b]*w[x]*w[y]*mass/(V*V*z0*z0)
            ca, cb = component(support, a), component(support, b)
            all_connected = bool(ca >> b & 1 and ca >> x & 1 and ca >> y & 1)
            b1 = ca != cb and bool(ca >> x & 1 and cb >> y & 1)
            b2 = ca != cb and bool(ca >> y & 1 and cb >> x & 1)
            assert not (b1 and b2)
            killed, trace, states, _ = run(values, a, b)
            assert killed == (b1 or b2 or (killed and all_connected))
            clock = sum((probe[row[0]] for row in trace), F(0))
            if killed:
                killed_clock[clock] += atom
                all_killed += atom
                if all_connected:
                    collision_killed += atom
            if b1 or b2:
                B_mass += atom
                B_first += atom*clock
                B_second += atom*clock*clock
                ax, by = (x, y) if b1 else (y, x)
                eta_a, eta_b = decor(values, support, a, ax), decor(values, support, b, by)
                B_eta[eta_a] += atom
                ra = run(tuple(0 if v == -1 else v for v in eta_a[3]), a, ax)
                rb = run(tuple(0 if v == -1 else v for v in eta_b[3]), b, by)
                assert not ra[0] and not rb[0]
                B_replays[a, ax, ra[1]] += atom
                if not ra[1] and not rb[1] and trace:
                    empty_replays_nonempty_kill += 1
                flipped = tuple(swap[value] if cb >> u & 1 and cb >> v & 1 else value
                                for value, (u, v) in zip(values, edges))
                fs1 = fs2 = 0
                for k, value in enumerate(flipped):
                    fs1 ^= edge_boundary[k] if classes[value][0] else 0
                    fs2 ^= edge_boundary[k] if classes[value][1] else 0
                    assert classes[value][3] == classes[values[k]][3]
                assert fs1 == ((1 << a) ^ (1 << ax))
                assert fs2 == ((1 << b) ^ (1 << by))
                inverse = tuple(swap[value] if cb >> u & 1 and cb >> v & 1 else value
                                for value, (u, v) in zip(flipped, edges))
                assert inverse == values
                reconstructed = tuple(eta_a[3][k] if eta_a[3][k] != -1 else
                                      eta_b[3][k] if eta_b[3][k] != -1 else 0
                                      for k in range(ne))
                assert run(reconstructed, a, b)[:3] == (killed, trace, states)
                assert clock <= degree*sum((probe[z] for z in vertices(ca | cb)), F(0))
                transport_count += 1
                reconstruction_count += 1
                B_count += 1
            marked_count += 1
            repeated_count += len({a, b, x, y}) < 4

    assert {k: v for k, v in killed_clock.items() if v} == {
        k: v for k, v in original_clock.items() if v}
    for eta in set(original_eta) | set(B_eta):
        assert B_eta[eta] == 2*deleted_variance(eta[2])/V*original_eta[eta]
    replay_reference = defaultdict(F)
    for eta, mass in original_eta.items():
        a, b, c, inside = eta
        replay = run(tuple(0 if v == -1 else v for v in inside), a, b)
        assert not replay[0]
        replay_reference[a, b, replay[1]] += 2*deleted_variance(c)/V*mass
    assert {k: v for k, v in B_replays.items() if v} == {
        k: v for k, v in replay_reference.items() if v}
    assert B_mass == 2*(1-delta)
    first_bound = 4*degree/V*sum((probe[z]*potential[z]**2 for z in range(n)), F(0))
    second_bound = 16*degree*degree/V*sum((probe[z]*probe[y]*original_g[z][y]*
        potential[z]*potential[y] for z in range(n) for y in range(n)), F(0))
    assert B_first <= first_bound and B_second <= second_bound

    theta = min(potential[x]/w[x] for x in range(n))
    assert theta > 0 and all(w[x] > 0 for x in range(n))
    p = t*t
    mean_loss = mean_fragment = mean_mixed = mean_accessibility_squared = F(0)
    trial_count = component_count = 0

    def cone_energy(matrix, target_potential, D):
        best = F(0)
        for size in range(1, len(D)+1):
            for active in combinations(D, size):
                coeffs = solve([[matrix[i][j] for j in active] for i in active],
                               [target_potential[i] for i in active])
                if all(c >= 0 for c in coeffs):
                    best = max(best, dot(coeffs, [target_potential[i] for i in active]))
        return best

    for (a, b, trace), mass in ordinary.items():
        mask, core, endpoints = full_edges, (1 << a) | (1 << b), 0
        cut_sum = F(0)
        for _, k, e1, e2 in trace:
            u, v = edges[k]
            before = component(mask, u)
            mask &= ~(1 << k)
            left = component(mask, u)
            if not (left >> v & 1):
                right = before & ~left
                cut_sum += 2*sum((w[x]*w[y]*original_g[x][y]
                    for x in vertices(left) for y in vertices(right)), F(0))
            endpoints |= edge_boundary[k]
            if e1 or e2:
                core |= edge_boundary[k]
        matrix, _ = spin(mask)
        fh = [dot(row, w) for row in matrix]
        remaining = dot(w, fh)
        ell = 1-remaining/V
        active_vertices = set(z for z in vertices(core | endpoints)
                              if any(mask >> k & 1 and z in edge for k, edge in enumerate(edges)))
        ordinary_block_sum = F(0)
        loss_sum = retained = mixed = A = B = F(0)
        for c in components(mask):
            cv = vertices(c)
            wc = [w[z] if c >> z & 1 else F(0) for z in range(n)]
            vc = variance(matrix, wc)
            nuc = sum((w[x]*potential[x] for x in cv), F(0))
            lc = nuc-vc
            assert lc >= 0
            loss_sum += lc
            ordinary_block_sum += variance(original_g, wc)
            dc = tuple(z for z in cv if z in active_vertices)
            isolated = len(cv) == 1
            if isolated:
                h = {cv[0]: F(1)}
                alpha = F(1)  # Paid SP isolated observed/padding branch, not a max on empty D.
            else:
                h = {x: max((matrix[x][z] for z in dc), default=F(0)) for x in cv}
                eta = sum((w[x]*fh[x]*h[x]**2 for x in cv), F(0))/vc
                alpha = eta*eta
                trial = [F(0)]*n
                if dc:
                    for x in cv:
                        anchor = min(z for z in dc if matrix[x][z] == h[x])
                        trial[anchor] += w[x]*h[x]
                energy = variance(matrix, trial)
                covariance = dot(fh, trial)
                assert energy <= vc and covariance >= vc*eta
                qplus = cone_energy(matrix, fh, dc)
                assert qplus >= vc*alpha
                trial_count += 1
            retained += alpha*vc
            A += sum((w[x]*potential[x]*h[x]**2 for x in cv), F(0))/V
            B += sum((w[x]*fh[x]*h[x]**2 for x in cv), F(0))/V
            # An exact rational Schur upper bound on the component operator norm.
            spectral_upper = max(sum((matrix[x][y] for y in cv), F(0)) for x in cv)
            ratio = min(F(1), spectral_upper/theta)
            assert vc <= ratio*nuc
            mixed += (1-(1-p*alpha)*ratio)*nuc/V
            component_count += 1
        assert loss_sum == V*ell
        assert cut_sum == V-ordinary_block_sum <= V*ell
        assert 0 <= A-B <= ell
        assert retained/V >= B*B/(1-ell)
        assert ell+p*retained/V >= p*A*A
        assert mixed <= ell+p*retained/V
        mean_loss += mass*ell
        mean_fragment += mass*(ell+p*retained/V)
        mean_mixed += mass*mixed
        mean_accessibility_squared += mass*A*A
    assert collision_killed == mean_loss
    assert all_killed == 2-2*delta+mean_loss
    assert mean_fragment <= delta
    assert mean_mixed <= delta
    assert p*mean_accessibility_squared <= delta
    assert empty_replays_nonempty_kill > 0

    return {
        'name': name, 'coordinates': coordinates, 'edges': edges, 't': str(t),
        'source': list(map(str, w)), 'clock_probe': list(map(str, probe)),
        'current_class_candidates': len(configs), 'original_atoms': original_count,
        'original_repeated_pair_atoms': original_repeated, 'ordinary_records': len(ordinary),
        'four_mark_atoms': marked_count, 'repeated_four_mark_atoms': repeated_count,
        'noncollision_atoms': B_count, 'component_flip_checks': transport_count,
        'killed_prefix_reconstructions': reconstruction_count,
        'decorated_component_marginal_entries': len(set(original_eta) | set(B_eta)),
        'predictable_clock_distribution_values': len(killed_clock),
        'nonempty_kill_with_two_empty_replays': empty_replays_nonempty_kill,
        'terminal_component_checks': component_count, 'nonisolated_transport_trials': trial_count,
        'variance': str(V), 'delta': str(delta), 'ordinary_query_loss_mean': str(mean_loss),
        'noncollision_mass': str(B_mass), 'noncollision_clock_first': str(B_first),
        'noncollision_clock_first_bound': str(first_bound),
        'noncollision_clock_second': str(B_second), 'noncollision_clock_second_bound': str(second_bound),
        'finite_theta_surrogate': str(theta), 'mixed_budget_mean': str(mean_mixed),
        'fragment_budget_mean': str(mean_fragment),
        'p_times_accessibility_second_moment': str(p*mean_accessibility_squared),
        'result': 'PASS'
    }


def main():
    fixtures = [
        fixture('induced-square', ((0,0,0),(1,0,0),(1,1,0),(0,1,0)),
                ((0,1),(1,2),(2,3),(0,3)), F(3,5),
                tuple(map(F, (1,2,1,3))), (F(1,2),F(2,3),F(3,4),F(1))),
        fixture('induced-three-leaf-star', ((0,0,0),(1,0,0),(0,1,0),(0,0,1)),
                ((0,1),(0,2),(0,3)), F(5,13),
                (F(1),F(1,2),F(3,4),F(5,4)), (F(2,3),F(1),F(1,2),F(3,4)))
    ]
    result = {
        'unit': 'Ising 3.3.1', 'batch': 'P24', 'result': 'PASS',
        'arithmetic': 'fractions.Fraction in every mathematical assertion; no numerical fitting',
        'fresh_successful_root_runs': 1,
        'old_diagnostics_imported_or_run': False,
        'method': 'five exact analytically summed edge classes; independent spin sum and parity partition oracles; all ordered physical marks including repetitions',
        'scope': [
            'HR7 coloured component flip and deterministic killed-prefix reconstruction in the parity/support quotient',
            'HR8-11 complete decorated-component and ordinary legal-replay marginal identities',
            'HR5 functional cancellation checked as equality of the entire finite predictable-clock distribution',
            'HR16-18 noncollision first and second clock moments with actual finite deterministic right sides',
            'FB component source-loss identity, repeated-anchor positive transport and cone comparison',
            'FB ordinary bridge first-cut account, average accessibility second moment and mixed component budget',
            'Finite mixed budget uses theta=min_x F(x)/w(x) and exact Schur norm upper bounds; not the infinite Gaussian spectral assertion'
        ],
        'not_checked': [
            'individual integer multiplicities beyond the sufficient analytically summed quotient',
            'critical coupling, infinite-volume construction, growing-scale tails or conformal limit',
            'a second moment of the collision sector or full selected-bridge clock',
            'independence of accepted components or equality of nominal and legal-replay histories',
            'scale-uniform positive original capture or solution of O1-O5'
        ],
        'fixtures': fixtures
    }
    path = Path(__file__)
    raw = path.read_bytes()
    result['executed_code'] = {'sha256': hashlib.sha256(raw).hexdigest(),
        'git_blob': hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),
        'bytes': len(raw), 'LF': raw.count(b'\n')}
    output = path.with_name('p24-clock-fragment-exact.json')
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'result':'PASS','output':str(output),'fixtures':len(fixtures),
        'four_mark_atoms':sum(x['four_mark_atoms'] for x in fixtures),
        'ordinary_records':sum(x['ordinary_records'] for x in fixtures)}, indent=2))


if __name__ == '__main__':
    main()
