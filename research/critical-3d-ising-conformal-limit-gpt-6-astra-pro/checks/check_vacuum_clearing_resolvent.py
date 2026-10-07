#!/usr/bin/env python3
"""Exact finite spin/current audit of the vacuum-clearing resolvent.

All induced spin moments are direct Boltzmann sums. Root kernels come from
five independent edge classes summing two full integer currents, not from
the covariance identities being checked. Fraction arithmetic is used for
matrices, inequalities, moments and current probabilities throughout.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path


SOURCE_REF = "c43ae475f14f17af9cc6b4c0423f2657e66ce0ae"


def bits(mask):
    return tuple(i for i in range(mask.bit_length()) if mask & (1 << i))


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))


def mv(a, x):
    return tuple(dot(row, x) for row in a)


def identity(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))


def subtract(a, b):
    return tuple(tuple(x-y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def inverse(a):
    n = len(a)
    x = [list(row)+list(ir) for row, ir in zip(a, identity(n))]
    for j in range(n):
        pivot = next((i for i in range(j, n) if x[i][j]), None)
        if pivot is None:
            raise AssertionError("singular exact rational matrix")
        x[j], x[pivot] = x[pivot], x[j]
        p = x[j][j]
        x[j] = [v/p for v in x[j]]
        for i in range(n):
            if i != j:
                p = x[i][j]
                x[i] = [v-p*u for v, u in zip(x[i], x[j])]
    return tuple(tuple(row[n:]) for row in x)


def determinant(a):
    n = len(a)
    if not n:
        return F(1)
    x = [list(row) for row in a]
    answer = F(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if x[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            x[j], x[pivot] = x[pivot], x[j]
            answer = -answer
        p = x[j][j]
        answer *= p
        for i in range(j+1, n):
            ratio = x[i][j]/p
            for k in range(j+1, n):
                x[i][k] -= ratio*x[j][k]
    return answer


def encode(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, dict):
        return {str(k): encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    return x


class Audit:
    def __init__(self):
        self.counts = Counter()
        self.context = ""

    def check(self, category, condition, detail=""):
        self.counts[category] += 1
        if not condition:
            raise AssertionError(f"{self.context}: {category}: {detail}")

    def eq(self, category, actual, expected):
        self.check(category, actual == expected,
                   f"actual={actual}, expected={expected}")

    def psd(self, category, matrix):
        n = len(matrix)
        self.check(category+" symmetry", all(matrix[i][j] == matrix[j][i]
                                            for i in range(n) for j in range(n)))
        for k in range(1, n+1):
            for indices in combinations(range(n), k):
                minor = tuple(tuple(matrix[i][j] for j in indices) for i in indices)
                self.check(category+" principal minors", determinant(minor) >= 0)


@dataclass(frozen=True)
class Fixture:
    name: str
    n: int
    edges: tuple  # entries u,v,exp(K), with exp(K) rational
    w: tuple
    rates: tuple


class Model:
    def __init__(self, fixture, audit):
        self.spec = fixture
        self.audit = audit
        self.n = fixture.n
        self.full = (1 << self.n)-1
        self.w = tuple(map(F, fixture.w))
        self.rates = tuple(map(F, fixture.rates))
        self.states = {active: self.make_state(active)
                       for active in range(self.full+1)}

    @lru_cache(None)
    def component(self, active, support, root):
        if not active & (1 << root):
            return 0
        seen = 1 << root
        while True:
            new = seen
            for e, (u, v, _) in enumerate(self.spec.edges):
                if support & (1 << e) and seen & ((1 << u) | (1 << v)):
                    new |= (1 << u) | (1 << v)
            if new == seen:
                return seen
            seen = new

    def make_state(self, active):
        vertices = bits(active)
        edges = [(e, u, v, F(r)) for e, (u, v, r) in enumerate(self.spec.edges)
                 if active & (1 << u) and active & (1 << v)]
        raw_spins = []
        partition = F(0)
        for signs in product((-1, 1), repeat=len(vertices)):
            spin = [0]*self.n
            for i, sign in zip(vertices, signs):
                spin[i] = sign
            mass = F(1)
            for _, u, v, r in edges:
                mass *= r if spin[u] == spin[v] else 1/r
            raw_spins.append((tuple(spin), mass))
            partition += mass
        spins = tuple((row, mass/partition) for row, mass in raw_spins)
        G = tuple(tuple(sum((p*s[i]*s[j] for s, p in spins), F(0))
                        for j in range(self.n)) for i in range(self.n))

        # Pair classes: (support, parity first, parity second, exact weight).
        classes = []
        for _, _, _, r in edges:
            c, sh = (r+1/r)/2, (r-1/r)/2
            classes.append(((0, 0, 0, F(1)), (1, 0, 0, c*c-1),
                            (1, 1, 0, sh*c), (1, 0, 1, sh*c),
                            (1, 1, 1, sh*sh)))
        pair_sums = defaultdict(lambda: defaultdict(F))
        for row in product(*classes):
            first = second = support = 0
            mass = F(1)
            for (e, u, v, _), (positive, odd1, odd2, weight) in zip(edges, row):
                mass *= weight
                if positive:
                    support |= 1 << e
                if odd1:
                    first ^= (1 << u) | (1 << v)
                if odd2:
                    second ^= (1 << u) | (1 << v)
            if mass:
                pair_sums[first, second][support] += mass
        vacuum = pair_sums[0, 0]
        W = sum(vacuum.values(), F(0))
        self.audit.eq("spin versus full-current vacuum partition",
                      W, (partition/(2**len(vertices)))**2)
        roots = {}
        for u in vertices:
            law = defaultdict(F)
            for support, mass in vacuum.items():
                remainder = active ^ self.component(active, support, u)
                law[remainder] += mass/W
            roots[u] = dict(law)
            self.audit.eq("root current kernel normalizer", sum(law.values(), F(0)), F(1))
        return dict(active=active, spins=spins, G=G, W=W,
                    kernels=roots, pair_sums=dict(pair_sums),
                    current_assignments=5**len(edges))

    @lru_cache(None)
    def moments(self, active, source):
        state = self.states[active]
        values = [(dot(source, spin), spin, p) for spin, p in state["spins"]]
        V = sum((p*m*m for m, _, p in values), F(0))
        mu4 = sum((p*m**4 for m, _, p in values), F(0))
        potential = tuple(sum((p*m*s[u] for m, s, p in values), F(0))
                          for u in range(self.n))
        U = tuple(3*V*potential[u]-sum((p*m**3*s[u] for m, s, p in values), F(0))
                  for u in range(self.n))
        H = tuple(tuple(V*state["G"][u][v]+2*potential[u]*potential[v]
                        -sum((p*m*m*s[u]*s[v] for m, s, p in values), F(0))
                        for v in range(self.n)) for u in range(self.n))
        return dict(V=V, D=3*V*V-mu4, F=potential, U=U, H=H)

    def source_kernel(self, active):
        state = self.states[active]
        V = self.moments(active, self.w)["V"]
        if not V:
            return {active: F(1)}
        out = defaultdict(F)
        for x in bits(active):
            for y in bits(active):
                weight = self.w[x]*self.w[y]
                if not weight:
                    continue
                boundary = (1 << x) ^ (1 << y)
                raw = state["pair_sums"].get((boundary, 0), {})
                self.audit.eq("independent sourced-current normalizer",
                              sum(raw.values(), F(0)), state["W"]*state["G"][x][y])
                for support, mass in raw.items():
                    remainder = active ^ self.component(active, support, x)
                    out[remainder] += weight*mass/(V*state["W"])
        self.audit.eq("actual source-Q normalizer", sum(out.values(), F(0)), F(1))
        return dict(out)

    def resolvent(self, active, s):
        C = self.states[active]["G"]
        matrix = tuple(tuple(F(i == j)+s*self.rates[i]*C[i][j]
                             for j in range(self.n)) for i in range(self.n))
        inv = inverse(matrix)
        h = mv(inv, self.w)
        q = dot(self.w, mv(C, h))
        # A(I+s C A)^(-1) = (I+s A C)^(-1) A.
        kernel = tuple(tuple(inv[i][j]*self.rates[j] for j in range(self.n))
                       for i in range(self.n))
        return q, h, kernel

    def run(self):
        a = self.audit
        full = self.states[self.full]
        original = self.moments(self.full, self.w)
        patch = bits(sum(1 << i for i, r in enumerate(self.rates) if r))
        rmax = max(self.rates)
        K = max(sum((full["G"][z][u] for u in patch), F(0)) for z in patch)
        Fmax = max(original["F"][z] for z in patch)
        T = 1/(2*rmax*K)
        Wsource = tuple(self.w[i]+(2*T*rmax*Fmax if i in patch else 0)
                        for i in range(self.n))
        Wmom0 = self.moments(self.full, Wsource)
        B0 = sum((self.rates[u]*self.rates[v]*full["G"][u][v]*Wmom0["H"][u][v]
                  for u in range(self.n) for v in range(self.n)), F(0))
        non_psd = None
        signed_witness = None
        strict_bregman = 0
        strict_mixed = 0
        state_rows = []
        for active, state in self.states.items():
            a.context = f"{self.spec.name}: active={active}"
            C = state["G"]
            mw = self.moments(active, self.w)
            mW = self.moments(active, Wsource)
            a.psd("actual zero-extended covariance", C)
            a.check("positive envelope mixed quartic tensor",
                    all(x >= 0 for row in mW["H"] for x in row))
            Q = self.source_kernel(active)
            for u, law in state["kernels"].items():
                for i in range(self.n):
                    for j in range(self.n):
                        e_after = sum((p*self.states[rem]["G"][i][j]
                                       for rem, p in law.items()), F(0))
                        a.eq("root rank-one covariance decrement", C[i][j]-e_after,
                             C[i][u]*C[u][j])
                for v in range(self.n):
                    e_df2 = sum((p*(mw["F"][v]-self.moments(rem,self.w)["F"][v])**2
                                 for rem,p in law.items()),F(0))
                    e_dV_visit = sum((p*(mw["V"]-self.moments(rem,self.w)["V"])
                                     for rem,p in law.items()
                                     if active & (1 << v) and not rem & (1 << v)),F(0))
                    a.eq("root mixed potential square identity", e_df2+e_dV_visit,
                         C[u][v]*mw["H"][u][v])
                    if e_df2 < C[u][v]*mw["H"][u][v]:
                        strict_mixed += 1
                    if mw["V"]:
                        both = sum((p for rem,p in Q.items()
                                    if active & (1 << v) and not rem & (1 << u)
                                    and not rem & (1 << v)),F(0))
                        a.eq("two-hit square-deficit identity",mw["V"]*both,
                             2*C[u][v]*mw["F"][u]*mw["F"][v]-e_df2)
                    for y in range(self.n):
                        expected_H = sum((p*self.moments(rem,Wsource)["H"][v][y]
                                          for rem,p in law.items()),F(0))
                        a.check("mixed quartic annealed contraction",
                                0 <= expected_H <= mW["H"][v][y])
                root_dV2 = sum((p*(mw["V"]-self.moments(rem,self.w)["V"])**2
                                for rem,p in law.items()),F(0))
                a.check("root original-source second loss bound",
                        root_dV2 <= 2*mw["F"][u]*mw["U"][u]/3)
            row = {"active":active,"V":mw["V"],"time_values":[]}
            for s in (F(0),T/3,T/2,T):
                a.context = f"{self.spec.name}: active={active}, s={s}"
                q,h,kernel = self.resolvent(active,s)
                rate_matrix = tuple(tuple(self.rates[i] if i == j else F(0)
                                          for j in range(self.n)) for i in range(self.n))
                a.psd("resolvent rate kernel",kernel)
                a.psd("resolvent inverse contraction",subtract(rate_matrix,kernel))
                a.check("small-time deterministic signed envelope",
                        all(abs(h[i]) <= Wsource[i] for i in range(self.n)))
                a.check("Gaussian residual nonnegative",0 <= q <= mw["V"])
                Ch = mv(C,h)
                backward_derivative = sum((self.rates[u]*Ch[u]**2
                                           for u in range(self.n)),F(0))
                a.eq("analytic time derivative via matrix inverse",
                     dot(self.w,mv(C,mv(inverse(tuple(tuple(F(i == j)+s*self.rates[i]*C[i][j]
                                                            for j in range(self.n)) for i in range(self.n))),
                                             tuple(self.rates[u]*Ch[u] for u in range(self.n))))),
                     backward_derivative)
                generator = exact_remainder = inverse_upper = mixed_upper = F(0)
                for u,law in state["kernels"].items():
                    rate = self.rates[u]
                    for rem,p in law.items():
                        Cp = self.states[rem]["G"]
                        deltaC = subtract(Cp,C)
                        lossC = subtract(C,Cp)
                        a.check("entrywise covariance domain comparison",
                                all(x >= 0 for rr in lossC for x in rr))
                        qp,_,kernel_after = self.resolvent(rem,s)
                        dh = mv(deltaC,h)
                        remainder = dot(dh,mv(kernel_after,dh))
                        linear = dot(h,mv(deltaC,h))
                        a.eq("exact signed Bregman remainder",qp-q-linear,-s*remainder)
                        a.check("nonnegative Bregman quadratic",remainder >= 0)
                        diagonal_bound = sum((self.rates[v]*dh[v]**2 for v in range(self.n)),F(0))
                        a.check("resolvent inverse upper bound",remainder <= diagonal_bound)
                        envelope_drop = mv(lossC,Wsource)
                        a.check("signed drop controlled entrywise by positive envelope",
                                all(abs(dh[v]) <= envelope_drop[v] for v in range(self.n)))
                        generator += rate*p*(qp-q)
                        exact_remainder += rate*p*remainder
                        inverse_upper += rate*p*diagonal_bound
                        mixed_upper += rate*p*sum((self.rates[v]*envelope_drop[v]**2
                                                   for v in range(self.n)),F(0))
                        if s and rate and remainder:
                            strict_bregman += 1
                        if non_psd is None:
                            for i,j in combinations(range(self.n),2):
                                det = lossC[i][i]*lossC[j][j]-lossC[i][j]**2
                                if det < 0:
                                    non_psd = dict(active=active,remainder=rem,root=u,
                                                   indices=(i,j),principal_determinant=det,
                                                   covariance_drop=lossC)
                                    break
                        if signed_witness is None and s and rate and any(x < 0 for x in h):
                            abs_h = tuple(abs(x) for x in h)
                            wrong_dh = mv(deltaC,abs_h)
                            wrong_error = (qp-q-dot(abs_h,mv(deltaC,abs_h))
                                           +s*dot(wrong_dh,mv(kernel_after,wrong_dh)))
                            if wrong_error:
                                signed_witness = dict(active=active,remainder=rem,root=u,s=s,h=h,
                                                      exact_bregman=qp-q-linear,
                                                      error_if_abs_h_substituted=wrong_error,
                                                      q=q,q_after=qp)
                local_budget = sum((self.rates[u]*self.rates[v]*C[u][v]*mW["H"][u][v]
                                    for u in range(self.n) for v in range(self.n)),F(0))
                a.eq("backward generator cancellation",backward_derivative+generator,-s*exact_remainder)
                a.check("full local error budget chain",
                        0 <= exact_remainder <= inverse_upper <= mixed_upper <= local_budget)
                row["time_values"].append(dict(s=s,q=q,backward_derivative=backward_derivative,
                                               generator=generator,remainder=exact_remainder,
                                               inverse_bound=inverse_upper,
                                               envelope_bound=mixed_upper,mixed_budget=local_budget))
            state_rows.append(row)
        # The continuous-time integration constant is exact, not an estimated
        # finite-time Markov expectation: integral_0^T (T-t) dt = T^2/2.
        return dict(name=self.spec.name,n=self.n,edges=self.spec.edges,w=self.w,rates=self.rates,
                    state_count=len(self.states),five_class_assignments=sum(st["current_assignments"] for st in self.states.values()),
                    horizon=T,row_sum_K=K,Fmax=Fmax,envelope=Wsource,
                    original_budget=B0,integrated_budget=T*T*B0/2,
                    strict_bregman_cases=strict_bregman,strict_mixed_cases=strict_mixed,
                    non_psd_covariance_drop=non_psd,signed_h_witness=signed_witness,states=state_rows)


def fixtures():
    return (
        Fixture("edge_unequal_source",2,((0,1,F(2)),),(1,2),(1,F(1,2))),
        Fixture("path3_source_free_middle",3,((0,1,F(2)),(1,2,F(3,2))),(1,0,1),(0,1,0)),
        Fixture("triangle_unequal",3,((0,1,F(3,2)),(1,2,F(2)),(0,2,F(5,3))),(1,0,2),(0,1,F(1,2))),
        Fixture("cycle4_opposite_sources",4,((0,1,F(2)),(1,3,F(2)),(0,2,F(2)),(2,3,F(2))),(1,0,0,1),(0,1,F(2,3),0)),
        Fixture("disconnected_source_extinction",4,((0,1,F(2)),(2,3,F(3,2))),(1,0,0,0),(0,1,1,0)),
        Fixture("cycle_with_tail",5,((0,1,F(3,2)),(1,2,F(2)),(2,3,F(4,3)),(0,3,F(5,3)),(3,4,F(2))),(1,0,2,0,1),(0,1,0,F(1,2),0)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,
                        default=Path(__file__).resolve().parent.parent/"output"/"vacuum-clearing-resolvent-checks.json")
    args = parser.parse_args()
    audit = Audit()
    rows = [Model(f,audit).run() for f in fixtures()]
    audit.check("non-PSD covariance-drop adversary present",any(r["non_psd_covariance_drop"] is not None for r in rows))
    audit.check("signed resolvent-vector adversary present",any(r["signed_h_witness"] is not None for r in rows))
    report = dict(status="PASS",source_ref=SOURCE_REF,
                  script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  assertion_counts=dict(sorted(audit.counts.items())),
                  total_assertions=sum(audit.counts.values()),
                  graph_count=len(rows),induced_state_count=sum(r["state_count"] for r in rows),
                  exact_arithmetic="fractions.Fraction; no floating point comparisons",
                  scope="Finite identities and local generator/budget checks; no exact finite-time exponential expectation, critical-limit proof or non-Gaussian conclusion.",
                  fixtures=rows)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(encode(report),indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":"PASS","graphs":len(rows),"induced_states":report["induced_state_count"],
                      "assertions":report["total_assertions"],"output":str(args.output),
                      "script_sha256":report["script_sha256"]},sort_keys=True))


if __name__ == "__main__":
    main()
