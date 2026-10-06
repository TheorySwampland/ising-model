"""Exact finite checks for reflected multipoint response.

Every coupling in the new reflected fixtures has exp(J)=2. Spin enumeration uses
the integer weight 4**(number of aligned edges), with a common factor removed.
The current check sums all integer counts analytically through the three edge
states zero / positive even / odd, with respective weights 4 / 1 / 3.
No current-count cutoff or floating-point comparison is used.
An additional reduced-criterion check reuses the exact nonuniform ordinary
fixtures retained in the earlier odd-port counterexample report.

Run from the repository root:
    uv run python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/code/check_reflected_multipoint_response.py
"""

from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
import runpy


def spin_table(vertices, edges):
    """All spin correlations, normalized using exact rational arithmetic."""
    out = [0] * (1 << vertices)
    for bits in range(1 << vertices):
        aligned = sum(((bits >> x) ^ (bits >> y)) & 1 == 0 for x, y in edges)
        weight = 4**aligned
        for mask in range(1 << vertices):
            out[mask] += weight * (-1 if (bits & mask).bit_count() & 1 else 1)
    return [Fraction(value, out[0]) for value in out]


def mask_of(vertices):
    return sum(1 << vertex for vertex in vertices)


def reflected_mask(mask, half):
    low = mask & ((1 << half) - 1)
    high = mask >> half
    return (low << half) | high


def exact_ldl_pivots(matrix):
    """An exact LDL^T factorization; positivity is a finite consistency check."""
    size = len(matrix)
    lower = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    pivots = []
    for i in range(size):
        lower[i][i] = 1
        pivot = matrix[i][i] - sum(lower[i][k] ** 2 * pivots[k] for k in range(i))
        assert pivot > 0
        pivots.append(pivot)
        for j in range(i + 1, size):
            lower[j][i] = (matrix[j][i] - sum(lower[j][k] * lower[i][k] * pivots[k] for k in range(i))) / pivot
    for i in range(size):
        for j in range(size):
            assert matrix[i][j] == sum(lower[i][k] * pivots[k] * lower[j][k] for k in range(size))
    return pivots


def doubled_fixture(name, half_edges, expect_omega_sign):
    half = 4
    edges = half_edges + [(x + half, y + half) for x, y in half_edges] + [(x, x + half) for x in range(half)]
    g = spin_table(2 * half, edges)
    u, v, ports = 0, half, (1, 2, 3)
    p_mask = mask_of(ports)
    fu, fv = g[p_mask | 1 << u], g[p_mask | 1 << v]
    pair_ratios = [g[(1 << u) | (1 << p)] / g[(1 << v) | (1 << p)] for p in ports]
    h = [g[p_mask ^ (1 << p)] for p in ports]
    pair_u = [g[(1 << u) | (1 << p)] for p in ports]
    pair_v = [g[(1 << v) | (1 << p)] for p in ports]
    omega_u = sum(pair * spectator for pair, spectator in zip(pair_u, h)) / fu
    omega_v = sum(pair * spectator for pair, spectator in zip(pair_v, h)) / fv
    assert (omega_u > omega_v) - (omega_u < omega_v) == expect_omega_sign
    ratio = fu / fv
    if expect_omega_sign == 1:
        assert ratio < min(pair_ratios)
    else:
        assert ratio > max(pair_ratios)
    weighted_rhs = sum((a - b) * spectator for a, b, spectator in zip(pair_u, pair_v, h))
    assert 0 < fu - fv <= weighted_rhs
    assert fu - fv <= sum(a - b for a, b in zip(pair_u, pair_v))

    # Check the exact Omega factorization, with weights normalized at u.
    lambdas = [pair * spectator / (fu * omega_u) for pair, spectator in zip(pair_u, h)]
    hitting_pairs = [b / a for a, b in zip(pair_u, pair_v)]
    hitting_all = fv / fu
    assert sum(lambdas) == 1
    assert omega_v / omega_u == sum(w * value for w, value in zip(lambdas, hitting_pairs)) / hitting_all

    # Exact positivity of the RP Gram matrix on all odd monomials in a half.
    odd_masks = [mask for mask in range(1 << half) if mask.bit_count() & 1]
    gram = [[g[a ^ reflected_mask(b, half)] for b in odd_masks] for a in odd_masks]
    pivots = exact_ldl_pivots(gram)

    # Check folded-spin formula and the elementary signed inequality for every
    # choice of u and odd P contained in that half, not just the witness tuple.
    spin_records = []
    total = 0
    for bits in range(1 << (2 * half)):
        aligned = sum(((bits >> x) ^ (bits >> y)) & 1 == 0 for x, y in edges)
        weight = 4**aligned
        spins = [(-1 if bits & (1 << x) else 1) for x in range(2 * half)]
        tau = [(spins[x] + spins[x + half]) // 2 for x in range(half)]
        eta = [(spins[x] - spins[x + half]) // 2 for x in range(half)]
        spin_records.append((weight, spins, tau, eta))
        total += weight
    signed_checks = 0
    for root in range(half):
        candidates = [x for x in range(half) if x != root]
        for size in (1, 3):
            for pset in combinations(candidates, size):
                pset_mask = mask_of(pset)
                delta = g[pset_mask | (1 << root)] - g[pset_mask | (1 << (root + half))]
                direct_fold_sum = 0
                for weight, _, tau, eta in spin_records:
                    observable = 2 * eta[root]
                    for p in pset:
                        observable *= tau[p] + eta[p]
                    direct_fold_sum += weight * observable
                assert Fraction(direct_fold_sum, total) == delta
                rhs = sum(g[(1 << root) | (1 << p)] - g[(1 << (root + half)) | (1 << p)] for p in pset)
                assert 0 <= delta <= rhs
                signed_checks += 1
    return {
        "name": name,
        "vertices": 8,
        "edges": edges,
        "all_exp_J": 2,
        "u": u,
        "v": v,
        "ports": ports,
        "f_u": fu,
        "f_v": fv,
        "multipoint_ratio": ratio,
        "pair_ratios": pair_ratios,
        "omega_u": omega_u,
        "omega_v": omega_v,
        "omega_difference": omega_u - omega_v,
        "weighted_inequality_slack": weighted_rhs - (fu - fv),
        "rp_gram_dimension": len(odd_masks),
        "rp_ldl_pivots_positive": all(value > 0 for value in pivots),
        "folded_signed_checks": signed_checks,
    }


def reflected_site_current_check():
    """Exact reflected-current switching on a graph with a fixed mirror vertex."""
    half = 4
    boundary = 8
    half_edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    edges = half_edges + [(x + half, y + half) for x, y in half_edges] + [(0, boundary), (half, boundary)]
    spin = spin_table(9, edges)
    masses = [0] * (1 << 9)
    hit_masses = [[0] * half for _ in masses]
    hit_size_masses = [[0] * half for _ in masses]
    size_masses = [[0] * half for _ in masses]

    def folded(vertex):
        return vertex - half if half <= vertex < 2 * half else vertex

    for states in product(range(3), repeat=len(edges)):
        weight = 1
        source_mask = 0
        adj = {x: set() for x in range(half)} | {boundary: set()}
        for (x, y), state in zip(edges, states):
            weight *= (4, 1, 3)[state]
            if state == 2:
                source_mask ^= (1 << x) | (1 << y)
            if state:
                fx, fy = folded(x), folded(y)
                adj[fx].add(fy)
                adj[fy].add(fx)
        masses[source_mask] += weight
        for root in range(half):
            reached = {root}
            frontier = [root]
            while frontier:
                x = frontier.pop()
                for y in adj[x] - reached:
                    reached.add(y)
                    frontier.append(y)
            size_masses[source_mask][root] += weight * len(reached)
            if boundary in reached:
                hit_masses[source_mask][root] += weight
                hit_size_masses[source_mask][root] += weight * len(reached)

    for source_mask, numerator in enumerate(masses):
        assert Fraction(numerator, masses[0]) == spin[source_mask]
    checked = 0
    for source_mask in range(1 << half):
        if source_mask.bit_count() & 1:
            continue
        for root in range(half):
            moved_mask = source_mask ^ (1 << root) ^ (1 << (root + half))
            assert hit_masses[source_mask][root] == masses[moved_mask]
            assert hit_size_masses[source_mask][root] == size_masses[moved_mask][root]
            checked += 1
    return {
        "vertices": 9,
        "edges": edges,
        "all_exp_J": 2,
        "support_parity_configurations": 3 ** len(edges),
        "current_spin_correlations_checked": len(masses),
        "reflected_source_identities_checked": checked,
        "folded_invariant_weighted_identities_checked": checked,
        "no_count_cutoff": True,
    }


def serial(value):
    if isinstance(value, Fraction):
        return str(value)
    raise TypeError(type(value).__name__)


def polynomial_sign_certificates():
    """Coefficient identities proving both envelope failures for every J>0."""
    def trim(poly):
        while len(poly) > 1 and poly[-1] == 0:
            poly.pop()
        return poly

    def add(a, b, scale=1):
        result = a[:] + [0] * max(0, len(b) - len(a))
        for i, value in enumerate(b):
            result[i] += scale * value
        return trim(result)

    def multiply(a, b):
        result = [0] * (len(a) + len(b) - 1)
        for i, value in enumerate(a):
            for j, other in enumerate(b):
                result[i + j] += value * other
        return trim(result)

    def power(a, exponent):
        result = [1]
        for _ in range(exponent):
            result = multiply(result, a)
        return result

    certificates = []
    for name, half_edges in [
        ("double_star", [(0, 1), (0, 2), (0, 3)]),
        ("unit_cube", [(0, 1), (1, 2), (2, 3), (3, 0)]),
    ]:
        edges = half_edges + [(a + 4, b + 4) for a, b in half_edges] + [(i, i + 4) for i in range(4)]
        z = [[0] * (len(edges) + 1) for _ in range(256)]
        for active in range(1 << len(edges)):
            sources = 0
            for i, (a, b) in enumerate(edges):
                if active & (1 << i):
                    sources ^= (1 << a) | (1 << b)
            z[sources][active.bit_count()] += 1
        z = [trim(poly) for poly in z]
        records = []
        for p in (1, 2, 3):
            actual = add(multiply(z[15], z[16 | (1 << p)]), multiply(z[30], z[1 | (1 << p)]), -1)
            if name == "double_star":
                shift, factor, residual = 5, -2, [1, 0, 1]
            elif p == 2:
                shift, factor, residual = 5, 4, [1, 0, 1, 0, 5, 0, 1]
            else:
                shift, factor, residual = 8, 8, [1, 0, 1]
            expected = [0] * shift + [factor * value for value in multiply(power([1, 0, -1], 4), residual)]
            assert actual == trim(expected)
            records.append({"port": p, "t_power": shift, "coefficient": factor, "one_minus_t_squared_power": 4, "positive_residual_coefficients_ascending": residual})
        certificates.append({"name": name, "parameter": "t=tanh(J), 0<t<1", "polynomial": "Z_uP(t)*Z_vp(t)-Z_vP(t)*Z_up(t)", "binary_graph_configurations": 1 << len(edges), "certificates": records})
    return certificates


def ordinary_transport_checks():
    """The old odd-port failures do not refute the one-bridge criterion."""
    unit = Path(__file__).resolve().parents[1]
    old_code = runpy.run_path(str(unit / "code" / "check_odd_port_ratio_counterexamples.py"))
    old_report = json.loads((unit / "output" / "odd-port-ratio-counterexamples.json").read_text())
    checks = []
    for name in ("convex_envelope_counterexample", "absolute_difference_counterexample"):
        fixture = old_report[name]
        g = old_code["correlations"](fixture["vertices"], fixture["edges"], [Fraction(q) for q in fixture["exp_couplings"]])
        u, v = fixture["adjacent_moved_vertices"]
        ports = set(fixture["odd_ports"])

        def defect(x):
            return sum(g((x, p)) * g(ports - {p}) for p in ports) - g(ports | {x})

        for source, target in ((u, v), (v, u)):
            lhs = defect(source)
            rhs = g((source, target)) * defect(target)
            assert lhs > rhs > 0
            checks.append({"fixture": name, "source": source, "bridge_vertex": target, "D_source_minus_G_D_bridge": lhs - rhs, "ratio": lhs / rhs, "strict_transport_inequality_holds": True})
    return checks


def main():
    report = {
        "date": "2026-10-06",
        "status": "exact finite consistency checks, not a critical scaling-limit proof",
        "fixtures": [
            doubled_fixture("double_star", [(0, 1), (0, 2), (0, 3)], 1),
            doubled_fixture("unit_cube", [(0, 1), (1, 2), (2, 3), (3, 0)], -1),
        ],
        "reflected_site_current": reflected_site_current_check(),
        "all_positive_couplings": polynomial_sign_certificates(),
        "ordinary_one_bridge_transport_checks": ordinary_transport_checks(),
    }
    destination = Path(__file__).resolve().parents[1] / "output" / "reflected-multipoint-response-checks.json"
    destination.write_text(json.dumps(report, indent=2, default=serial) + "\n")
    print(json.dumps({"status": "passed", "output": str(destination), "counterexamples": 2, "source_identities": report["reflected_site_current"]["reflected_source_identities_checked"]}))


if __name__ == "__main__":
    main()
