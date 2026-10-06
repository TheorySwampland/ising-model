"""Exact source-multiplicity response checks, without a current cutoff.

Each edge state is zero, positive even, or odd. Its weights are 1,
cosh(J)-1, and sinh(J), which sum every integer count in that class.
All exp(J) are rational. The separate total-current formula is checked
against the complete two-color sum and independent spin enumeration.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import argparse
import json


def mul(values):
    result = Q(1)
    for value in values:
        result *= value
    return result


class Model:
    def __init__(self, vertices, edges, exp_j):
        self.vertices, self.edges = tuple(vertices), tuple(edges)
        self.exp_j = tuple(map(Q, exp_j))
        self.cosh = tuple((a + 1 / a) / 2 for a in self.exp_j)
        self.sinh = tuple((a - 1 / a) / 2 for a in self.exp_j)
        self.tanh = tuple(s / c for s, c in zip(self.sinh, self.cosh))
        self.states = defaultdict(list)
        self.components = {}
        for state in product(range(3), repeat=len(edges)):
            weight = mul((Q(1), c - 1, s)[x]
                         for x, c, s in zip(state, self.cosh, self.sinh))
            self.states[self.boundary(state)].append((state, weight))
        self.z = {source: sum(w for _, w in rows)
                  for source, rows in self.states.items()}
        self.total_cache = {}
        self.g_cache = {}
        self.spin_rows = []
        for spins in product((-1, 1), repeat=len(vertices)):
            weight = mul(a ** (spins[u] * spins[v])
                         for (u, v), a in zip(edges, self.exp_j))
            self.spin_rows.append((spins, weight))
        self.spin_z = sum(w for _, w in self.spin_rows)
        for source, normalizer in self.z.items():
            assert normalizer / self.z[frozenset()] == self.g(source)

    def boundary(self, state):
        source = set()
        for trit, edge in zip(state, self.edges):
            if trit == 2:
                source.symmetric_difference_update(edge)
        return frozenset(source)

    def g(self, source):
        source = frozenset(source)
        if source not in self.g_cache:
            self.g_cache[source] = sum(w * mul(s[v] for v in source)
                                       for s, w in self.spin_rows) / self.spin_z
        return self.g_cache[source]

    def component_list(self, state):
        support = tuple(bool(x) for x in state)
        if support not in self.components:
            adjacency = {v: set() for v in self.vertices}
            for on, (u, v) in zip(support, self.edges):
                if on:
                    adjacency[u].add(v)
                    adjacency[v].add(u)
            seen, result = set(), []
            for v in self.vertices:
                if v in seen:
                    continue
                component, todo = {v}, [v]
                while todo:
                    for x in adjacency[todo.pop()] - component:
                        component.add(x)
                        todo.append(x)
                seen.update(component)
                result.append(frozenset(component))
            self.components[support] = tuple(result)
        return self.components[support]

    def component(self, state, vertex):
        return next(c for c in self.component_list(state) if vertex in c)

    def union(self, first, second):
        return tuple(2 if (a == 2) != (b == 2) else int(bool(a or b))
                     for a, b in zip(first, second))

    def total(self, source):
        """Law of n0+nA: 2^(c-|V|) times current weights at 2J."""
        source = frozenset(source)
        if source not in self.total_cache:
            c2 = tuple((a * a + 1 / (a * a)) / 2 for a in self.exp_j)
            s2 = tuple((a * a - 1 / (a * a)) / 2 for a in self.exp_j)
            result = {}
            for state, _ in self.states[source]:
                components = len(self.component_list(state))
                weight = Q(2) ** (components - len(self.vertices))
                weight *= mul((Q(1), c - 1, s)[x]
                              for x, c, s in zip(state, c2, s2))
                result[state] = weight / (self.z[frozenset()] * self.z[source])
            assert sum(result.values()) == 1
            self.total_cache[source] = result
        return self.total_cache[source]

    def product_total(self, first, second):
        first, second = frozenset(first), frozenset(second)
        result = defaultdict(Q)
        for n, wn in self.states[first]:
            for m, wm in self.states[second]:
                result[self.union(n, m)] += wn * wm / (self.z[first] * self.z[second])
        return dict(result)

    def multiplicity(self, state, root, ports):
        return len(self.component(state, root) & ports)

    def nonroot_ports(self, state, root, ports, window):
        return sum(len(c & ports) for c in self.component_list(state)
                   if root not in c and c & window)

    def boundary_window(self, window):
        return frozenset(u for u in window
                         if any(u in e and not set(e) <= window for e in self.edges))

    def wired_exterior_ports(self, state, ports, window):
        exterior = tuple(trit if not set(edge) <= window else 0
                         for trit, edge in zip(state, self.edges))
        return sum(bool(self.component(exterior, p) & window) for p in ports)

    def port_partition(self, state, ports, window=None):
        if window is None:
            return frozenset(c & ports for c in self.component_list(state) if c & ports)
        exterior = tuple(trit if not set(edge) <= window else 0
                         for trit, edge in zip(state, self.edges))
        blocks, wired = set(), set()
        for component in self.component_list(exterior):
            if component & window:
                wired.update(component & ports)
            elif component & ports:
                blocks.add(component & ports)
        if wired:
            blocks.add(frozenset(wired))
        return frozenset(blocks)


def tv(first, second):
    return sum(abs(first.get(s, Q(0)) - second.get(s, Q(0)))
               for s in first.keys() | second.keys()) / 2


def check_fixture(model, u, v, ports, windows, all_color_sum=False):
    ports = frozenset(ports)
    au, av = ports | {u}, ports | {v}
    nu, nv = model.total(au), model.total(av)
    if all_color_sum:
        assert nu == model.product_total((), au)
        assert nv == model.product_total((), av)
    f = {x: model.g(ports | {x}) for x in (u, v)}
    omega = {}
    for x, law in ((u, nu), (v, nv)):
        omega[x] = sum(mass * model.multiplicity(n, x, ports)
                       for n, mass in law.items())
        assert omega[x] == sum(model.g((x, p)) * model.g(ports - {p}) / f[x]
                               for p in ports)
    point_checks = []
    for root, z, law in ((u, v, nu), (v, u, nv)):
        lhs_m = sum(mass * model.nonroot_ports(n, root, ports, {z})
                    for n, mass in law.items())
        lhs_hit = sum(mass for n, mass in law.items()
                      if model.nonroot_ports(n, root, ports, {z}))
        rhs = sum(model.g((z, s)) * model.g((z, t))
                  * model.g((ports - {s, t}) | {root}) / f[root]
                  for s, t in combinations(ports, 2))
        assert lhs_m <= 2 * rhs and lhs_hit <= rhs
        # Verify the critical exclusion step separately for every marked s.
        for s in ports:
            source_e = (ports - {s}) | {root, z}
            lhs = sum(mass for n, mass in law.items()
                      if s in model.component(n, z) and root not in model.component(n, z))
            if all_color_sum:
                split = model.product_total((z, s), source_e)
                no_root = sum(mass for n, mass in split.items()
                              if root not in model.component(n, z))
                assert lhs == model.g((z, s)) * model.g(source_e) / f[root] * no_root
            bound = sum(model.g((z, s)) * model.g((z, t))
                        * model.g((ports - {s, t}) | {root}) / f[root]
                        for t in ports - {s})
            assert lhs <= bound
        point_checks.append({"root": root, "observation": z,
                             "nonroot_port_expectation": str(lhs_m),
                             "nonroot_hit_probability": str(lhs_hit),
                             "weighted_pair_sum": str(rhs)})
    common = []
    for a in sorted(ports):
        remote_even = ports - {a}
        d = remote_even | {u, v}
        law = model.total(d)
        owned_v = sum(mass for n, mass in law.items()
                      if a in model.component(n, v) and u not in model.component(n, v))
        owned_u = sum(mass for n, mass in law.items()
                      if a in model.component(n, u) and v not in model.component(n, u))
        lhs = f[u] * model.g((v, a)) - f[v] * model.g((u, a))
        assert lhs == model.g(d) * (owned_v - owned_u)
        common.append({"anchor": a, "signed_product_difference": str(lhs),
                       "v_ownership": str(owned_v), "u_ownership": str(owned_u)})
    window_checks = []
    for raw_window in windows:
        window = frozenset(raw_window)
        assert {u, v} <= window and not window & ports
        exterior = tuple(i for i, e in enumerate(model.edges) if not set(e) <= window)
        boundary = model.boundary_window(window)
        projected, grouped = [], []
        expected_m = {}
        bounds_m = {}
        pair_checks = 0
        conditional_error = Q(0)
        for root, law in ((u, nu), (v, nv)):
            projection, groups = defaultdict(Q), defaultdict(list)
            for n, mass in law.items():
                key = tuple(n[i] for i in exterior)
                projection[key] += mass
                groups[key].append((n, mass))
                assert model.wired_exterior_ports(n, ports, window) == (
                    model.multiplicity(n, root, ports)
                    + model.nonroot_ports(n, root, ports, window))
                assert (model.port_partition(n, ports) != model.port_partition(n, ports, window)) == bool(
                    model.nonroot_ports(n, root, ports, window))
                if len(ports) == 3:
                    assert (int(model.wired_exterior_ports(n, ports, window) == 3)
                            - int(model.multiplicity(n, root, ports) == 3)) == bool(
                                model.nonroot_ports(n, root, ports, window))
            projected.append(dict(projection))
            grouped.append(groups)
            expected_m[root] = sum(mass * model.nonroot_ports(n, root, ports, window)
                                   for n, mass in law.items())
            bounds_m[root] = 2 * sum(model.g((z, s)) * model.g((z, t))
                                    * model.g((ports - {s, t}) | {root}) / f[root]
                                    for z in boundary - {root}
                                    for s, t in combinations(ports, 2))
            assert expected_m[root] <= bounds_m[root]
            # K is almost an exterior observable; verify the actual conditional
            # mean, not merely a worst-case upper bound.
            local_error = Q(0)
            for key, rows in groups.items():
                mean = sum(mass * model.multiplicity(n, root, ports)
                           for n, mass in rows) / projection[key]
                local_error += sum(mass * abs(model.multiplicity(n, root, ports) - mean)
                                   for n, mass in rows)
            assert local_error <= 2 * expected_m[root]
            conditional_error += local_error
        for key in grouped[0].keys() & grouped[1].keys():
            for n, _ in grouped[0][key]:
                for m, _ in grouped[1][key]:
                    delta = abs(model.multiplicity(n, u, ports) - model.multiplicity(m, v, ports))
                    correction = model.nonroot_ports(n, u, ports, window) + model.nonroot_ports(m, v, ports, window)
                    assert delta <= correction
                    assert model.wired_exterior_ports(n, ports, window) == model.wired_exterior_ports(m, ports, window)
                    pair_checks += 1
        variation = tv(*projected)
        bound = (len(ports) - 1) * variation + sum(bounds_m.values())
        assert abs(omega[u] - omega[v]) <= bound
        window_checks.append({"window": sorted(window), "boundary": sorted(boundary),
                              "all_compatible_state_pairs_checked": pair_checks,
                              "total_current_exterior_tv": str(variation),
                              "multiplicity_difference": str(abs(omega[u] - omega[v])),
                              "coupling_bound": str(bound),
                              "wired_exterior_identity_exact": True,
                              "wired_port_partition_discrepancy_exact": True,
                              "wired_localization_errors": {str(x): str(y) for x, y in expected_m.items()},
                              "sum_conditional_localization_error": str(conditional_error)})
    return {"vertices": model.vertices, "edges": model.edges,
            "exp_couplings": [str(x) for x in model.exp_j],
            "moved_sources": [u, v], "ports": sorted(ports),
            "current_states_all_sources": sum(map(len, model.states.values())),
            "total_law_state_counts": [len(nu), len(nv)],
            "all_two_color_states_summed": all_color_sum,
            "multiplicities": {str(x): str(value) for x, value in omega.items()},
            "nonroot_checks": point_checks, "common_ensemble_checks": common,
            "window_checks": window_checks}


def check_local_score(model, u, v, ports):
    ports = frozenset(ports)
    au, av = ports | {u}, ports | {v}
    edge_index = next(i for i, e in enumerate(model.edges) if set(e) == {u, v})
    t, c = model.tanh[edge_index], model.cosh[edge_index]
    ratio = model.g(av) / model.g(au)
    assert ratio >= model.g((u, v)) >= t
    covariance_first, psi_mean, omega_u, omega_v = Q(0), Q(0), Q(0), Q(0)
    wired_first = wired_mean = Q(0)
    plus, minus = Q(0), Q(0)
    transformed = defaultdict(Q)
    expected_m_u = expected_m_v = Q(0)
    normalizer = model.z[frozenset()] * model.z[au]
    count = 0
    for n0, w0 in model.states[frozenset()]:
        for n, wn in model.states[au]:
            mass = w0 * wn / normalizer
            total = model.union(n0, n)
            k_before = model.multiplicity(total, u, ports)
            wired_before = model.wired_exterior_ports(total, ports, {u, v})
            psi = 1 / t if n[edge_index] == 2 else t
            covariance_first += mass * psi * k_before
            wired_first += mass * psi * wired_before
            wired_mean += mass * wired_before
            psi_mean += mass * psi
            omega_u += mass * k_before
            expected_m_u += mass * model.nonroot_ports(total, u, ports, {v})
            transitions = ((0, 1 / c), (1, (c - 1) / c)) if n[edge_index] == 2 else ((2, Q(1)),)
            for status, probability in transitions:
                updated = n[:edge_index] + (status,) + n[edge_index + 1:]
                assert model.boundary(updated) == av
                after = model.union(n0, updated)
                new_mass = mass * psi * probability / ratio
                transformed[after] += new_mass
                k_after = model.multiplicity(after, v, ports)
                assert model.wired_exterior_ports(after, ports, {u, v}) == wired_before
                omega_v += new_mass * k_after
                delta = k_after - k_before
                plus += new_mass * max(delta, 0)
                minus += new_mass * max(-delta, 0)
                expected_m_v += new_mass * model.nonroot_ports(after, v, ports, {u})
                count += 1
    assert dict(transformed) == model.total(av)
    assert psi_mean == ratio
    covariance = covariance_first - ratio * omega_u
    wired_covariance = wired_first - ratio * wired_mean
    assert omega_v - omega_u == covariance / ratio + plus - minus
    assert omega_v - omega_u == wired_covariance / ratio + expected_m_u - expected_m_v
    assert plus <= (t / ratio) * expected_m_u and minus <= expected_m_v
    return {"all_joint_state_transitions": count, "source_ratio": str(ratio),
            "bounded_score_range": [str(t), str(1 / t)],
            "score_multiplicity_covariance": str(covariance),
            "score_wired_exterior_covariance": str(wired_covariance),
            "wired_remainder_before": str(expected_m_u),
            "wired_remainder_after": str(expected_m_v),
            "addition_remainder": str(plus), "deletion_remainder": str(minus),
            "nonroot_remainder_bound": str(expected_m_u + expected_m_v),
            "multiplicity_change": str(omega_v - omega_u),
            "normalized_transformed_total_law_exact": True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    first = Model(range(5), ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2), (1, 3)),
                  ("3", "3/2", "2", "2", "3", "3/2", "3/2"))
    second = Model(range(7), ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0), (1, 5)),
                   ("3/2", "2", "5/4", "3", "4/3", "2", "7/5", "3/2"))
    result = {
        "all_checks_exact": True,
        "integer_counts_summed_without_truncation": True,
        "scope": "finite ferromagnets; identities and bounds, no critical rate experiment",
        "three_port_fixture": check_fixture(first, 1, 3, (0, 2, 4), ((1, 3),), True),
        "five_port_fixture": check_fixture(second, 0, 1, (2, 3, 4, 5, 6), ((0, 1),)),
        "local_bounded_score": check_local_score(first, 1, 3, (0, 2, 4)),
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
