"""Exact finite calibration of MF: Gibbs, parity, and two-current constructions.

Run with uv run --no-project python check/mean-field-native-mass-gap.py.
Stdout is the complete JSON record. No Gaussian quadrature or simulation.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial
import json


def edge_list(n):
    return list(combinations(range(n), 2))


@lru_cache(None)
def spin_stat(n, t):
    edges = edge_list(n)
    z = v = m4 = h4 = Q(0)
    for spins in product((-1, 1), repeat=n):
        weight = Q(1)
        for i, j in edges:
            weight *= 1 + t * spins[i] * spins[j]
        total = sum(spins)
        z += weight
        v += weight * total**2
        m4 += weight * total**4
        if n >= 4:
            h4 += weight * spins[0] * spins[1] * spins[2] * spins[3]
    xi = z / 2**n
    V = v / z
    chi = V / n if n else Q(0)
    g = (chi - 1) / (n - 1) if n >= 2 else Q(0)
    return {"xi": xi, "Z2": xi**2 / (1-t*t)**len(edges),
            "V": V, "chi": chi, "g": g, "m4": m4/z,
            "h4": h4/z if n >= 4 else Q(0)}


def component(root, n, edges):
    seen = {root}
    while True:
        enlarged = seen | {j for i, j in edges if i in seen}
        enlarged |= {i for i, j in edges if j in seen}
        if enlarged == seen:
            return seen
        seen = enlarged


def parity_native(n, t):
    edges = edge_list(n)
    native = {k: Q(0) for k in range(1, n+1)}
    path = {k: Q(0) for k in range(n)}
    normalizer = Q(0)
    even_weight = incident_zero = Q(0)
    accepted = 0
    powers = [t**k for k in range(len(edges)+1)]
    for mask in range(1 << len(edges)):
        active = [e for j, e in enumerate(edges) if mask >> j & 1]
        degree = [0] * n
        for i, j in active:
            degree[i] += 1
            degree[j] += 1
        boundary = [i for i in range(n) if degree[i] % 2]
        weight = powers[len(active)]
        if not boundary:
            even_weight += weight
            if degree[0]:
                incident_zero += weight
            channels = [(i, 1, True) for i in range(n)]
        elif len(boundary) == 2:
            channels = [(boundary[0], 2, False)]
        else:
            continue
        accepted += 1
        for root, multiplicity, diagonal in channels:
            S = component(root, n, active)
            value = multiplicity * weight
            normalizer += value
            native[len(S)] += value
            is_path = len(S) == 1 if diagonal else (
                sum(degree[i] for i in S) == 2*(len(S)-1)
                and max(degree[i] for i in S) <= 2)
            if is_path:
                path[len(S)-1] += value
    stat = spin_stat(n, t)
    assert normalizer == stat["V"] * stat["xi"]
    assert even_weight == stat["xi"]
    return ({k: v/normalizer for k, v in native.items()},
            {k: v/normalizer for k, v in path.items()},
            incident_zero/even_weight, accepted)


def complete_mass(n, t):
    connected = {0: Q(0)}
    for m in range(1, n+1):
        s = spin_stat(m, t)
        connected[m] = s["V"] * s["Z2"] - sum(
            comb(m, k)*connected[k]*spin_stat(m-k, t)["Z2"]
            for k in range(1, m))
        assert connected[m] >= 0
    den = spin_stat(n, t)["V"] * spin_stat(n, t)["Z2"]
    law = {k: comb(n, k)*connected[k]*spin_stat(n-k, t)["Z2"]/den
           for k in range(1, n+1)}
    assert sum(law.values()) == 1
    return law


def deletion_cost(n, k, t):
    chi = spin_stat(n, t)["chi"]
    g = spin_stat(n, t)["g"]
    gd = spin_stat(n-k, t)["g"]
    G = [[Q(1) if i == j else g for j in range(n)] for i in range(n)]
    B = [[G[i][j] - (
        (Q(1) if i == j else gd) if i >= k and j >= k else Q(0))
        for j in range(n)] for i in range(n)]
    gamma = sum(B[i][j]**2 for i in range(n) for j in range(n))/chi**2
    gamma_formula = (k + k*(2*n-k-1)*g*g
                     + (n-k)*(n-k-1)*(g-gd)**2)/chi**2
    assert gamma == gamma_formula
    T = sum(B[i][j]*B[j][l]*G[l][i]
            for i in range(n) for j in range(n) for l in range(n))/chi**3
    assert gamma >= 0 and T >= 0
    return gamma, T


def five_class(n, t):
    """Independent actual current positive-union enumeration, not the recurrence."""
    edges = edge_list(n)
    z = 1-t*t
    category = [(0, 0, 0, Q(1)), (0, 0, 1, t*t/z),
                (1, 0, 1, t/z), (0, 1, 1, t/z), (1, 1, 1, t*t/z)]
    native = {k: Q(0) for k in range(1, n+1)}
    complete = {k: Q(0) for k in range(1, n+1)}
    norm = mismatch = Q(0)
    accepted = 0
    for code in product(range(5), repeat=len(edges)):
        ba = bb = 0
        odd = []
        positive = []
        weight = Q(1)
        for (i, j), typ in zip(edges, code):
            a, b, pos, w = category[typ]
            bits = (1 << i) | (1 << j)
            if a:
                ba ^= bits
                odd.append((i, j))
            if b:
                bb ^= bits
            if pos:
                positive.append((i, j))
            weight *= w
        if bb or ba.bit_count() not in (0, 2):
            continue
        accepted += 1
        roots = ([(i, 1) for i in range(n)] if not ba else
                 [((ba & -ba).bit_length()-1, 2)])
        for root, count in roots:
            S = component(root, n, odd)
            C = component(root, n, positive)
            assert S <= C
            w = count * weight
            native[len(S)] += w
            complete[len(C)] += w
            norm += w
            if C != S:
                mismatch += w
    stat = spin_stat(n, t)
    assert norm == stat["V"] * stat["Z2"]
    return ({k: v/norm for k, v in native.items()},
            {k: v/norm for k, v in complete.items()},
            mismatch/norm, accepted)


def fixture(n, t, use_five=False):
    s = spin_stat(n, t)
    chi, V, g = s["chi"], s["V"], s["g"]
    eps, b = 1-n*t, n*t
    assert eps > 0
    h = b**n + (b+b**3/2)/(n*eps**2)
    native, path, pv, accepted = parity_native(n, t)
    assert pv <= b**3/(2*n*eps)
    assert 1-h <= eps*chi <= 1
    for k in range(n):
        falling = factorial(n)//factorial(n-k-1)
        formula = falling*t**k*spin_stat(n-k-1, t)["xi"]/(V*s["xi"])
        assert path[k] == formula
    assert sum(path.values()) >= 1-h
    # The geometric probability has an infinite tail b**n.
    tv = sum(max(Q(0), eps*b**k-native[k+1]) for k in range(n)) + b**n
    assert tv <= h
    complete = complete_mass(n, t)
    q = 1/chi
    moment = {j: sum(p*(k*q)**j for k, p in complete.items())
              for j in (1, 2, 3)}
    oddmoment = {j: sum(p*(k*q)**j for k, p in native.items())
                 for j in (1, 2, 3)}
    delta = (3*V*V-s["m4"])/(2*V*V)
    assert delta >= 0
    ud = 3*chi*g-3*g-(n-3)*s["h4"] if n >= 3 else Q(0)
    assert ud >= 0
    U1, U2 = 2*chi, 2*chi*g
    count3 = n*(n-1)*(n-2)
    assert n*U1 + 3*n*(n-1)*U2 + count3*ud == 2*delta*V*V
    J3 = (n*U1**2+3*n*(n-1)*U2**2+count3*ud**2)/(6*n*chi**4)
    if n >= 3:
        bound = 2/(3*chi**2)+Q(2, n-1)+2*delta**2*n*n/(3*(n-1)*(n-2))
        assert J3 <= bound
    e_gamma = e_mgamma = e_T = Q(0)
    for k, p in complete.items():
        gamma, T = deletion_cost(n, k, t)
        e_gamma += p*gamma
        e_mgamma += p*k*q*gamma
        e_T += p*T
    assert moment[1] == 1
    assert moment[2] + e_gamma == 2
    assert moment[3] + 3*e_mgamma + 6*e_T == 6+6*J3
    assert moment[3] <= 10
    assert all(oddmoment[j] <= moment[j] for j in (1, 2, 3))
    five = None
    if use_five:
        ns, cs, mismatch, accepted5 = five_class(n, t)
        assert ns == native and cs == complete
        assert mismatch <= b**3/(2*n*eps**2)+2*b*b/(n*eps)
        five = {"candidate_states": 5**len(edge_list(n)),
                "compatible_states": accepted5, "P_C_not_S": mismatch}
    return {"n": n, "tanh_K": t, "epsilon": eps, "chi": chi,
            "delta": delta, "J3": J3,
            "source_path_probability": sum(path.values()),
            "cardinality_geometric_TV": tv, "h_bound": h,
            "native_mass_moment": oddmoment, "complete_mass_moment": moment,
            "E_Gamma": e_gamma, "E_mass_Gamma": e_mgamma, "E_T": e_T,
            "parity_candidate_states": 2**len(edge_list(n)),
            "parity_compatible_states": accepted, "five_class": five}


def encode(x):
    if isinstance(x, Q):
        return {"numerator": x.numerator, "denominator": x.denominator}
    raise TypeError(type(x).__name__)


if __name__ == "__main__":
    settings = [(n, Q(1, 2*n), n in (3, 4)) for n in range(2, 7)]
    settings += [(4, Q(1, 6), True)]
    result = [fixture(*args) for args in settings]
    record = {
        "status": "PASS",
        "method": "Exact Fraction arithmetic; independent spin, parity, and complete-current constructions.",
        "scope": "Finite identity calibration only; the asymptotic proof is in MF.",
        "fixture_count": len(result),
        "spin_atoms": sum(2**n for n, _, _ in settings),
        "parity_candidate_states": sum(x["parity_candidate_states"] for x in result),
        "five_class_candidate_states": sum(
            x["five_class"]["candidate_states"] for x in result if x["five_class"]),
        "fixture": result,
    }
    print(json.dumps(record, default=encode, indent=2, sort_keys=True))
