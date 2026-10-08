"""Nonauthor exact finite-law calibration for BR9, BR13, BR16 and BR30.

This is not the author's geometric count script. Mixed fixed-boundary Ising
spins are summed exactly at tanh(beta)=1/5, with no current or spin sampling.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import json


def near(x):
    for i in range(3):
        for sign in [-1, 1]:
            yield tuple(a+(sign if j == i else 0) for j, a in enumerate(x))


def mean_spin(field):
    ratio = F(3, 2) ** field
    return (ratio-1)/(ratio+1)


def spin_checks():
    root = (0, 0, 0)
    T = [root]+list(near(root))
    hidden = [(-2, 0, 0), (2, 0, 0)]
    C = T+hidden
    index = {x: j for j, x in enumerate(C)}
    edges = sorted({tuple(sorted((x, y))) for x in C for y in near(x)})
    outside = sorted({x for e in edges for x in e if x not in index})
    pins = [
        {x: 1 for x in outside},
        {x: (-1) ** (sum(x) % 2) for x in outside},
        {x: (1 if (3*x[0]+5*x[1]+7*x[2]) % 5 < 2 else -1) for x in outside},
    ]
    directions = [(1, -1, 0), (1, 0, -1), (0, 1, -1)]
    results = []
    sstar = 1-mean_spin(6)**2
    for pin_id, boundary in enumerate(pins):
        for u in directions:
            records = []
            groups = {}
            Z = A1 = A2 = 0
            for values in product([-1, 1], repeat=len(C)):
                spin = boundary | dict(zip(C, values))
                weight, obs = 1, 0
                for x, y in edges:
                    prod = spin[x]*spin[y]
                    weight *= 5+prod
                    axis = next(j for j in range(3) if x[j] != y[j])
                    obs += u[axis]*prod
                key = values[:len(T)]
                z, a = groups.get(key, (0, 0))
                groups[key] = z+weight, a+weight*obs
                field = sum(spin[y] for y in near(root))
                coeff = sum(u[next(j for j in range(3) if y[j])]
                            *spin[y] for y in near(root))
                score = (spin[root]-mean_spin(field))*coeff
                records.append((key, weight, obs, score))
                Z += weight
                A1 += weight*obs
                A2 += weight*obs*obs
            var = F(A2, Z)-F(A1, Z)**2
            gain = sum(F(a*a, z*Z) for z, a in groups.values())-F(A1, Z)**2
            local = F(0)
            for key, (z, a) in groups.items():
                spin = boundary | dict(zip(T, key))
                loss = F(0)
                for x in hidden:
                    field = sum(spin[y] for y in near(x))
                    coeff = sum(u[next(j for j in range(3) if y[j] != x[j])]
                                *spin[y] for y in near(x))
                    loss += coeff*coeff*(1-mean_spin(field)**2)
                local += F(z, Z)*loss
            assert var == local+gain
            es = sum(F(w, Z)*score for key, w, obs, score in records)
            es2 = sum(F(w, Z)*score*score for key, w, obs, score in records)
            efs = sum(F(w, Z)*F(groups[key][1], groups[key][0])*score
                      for key, w, obs, score in records)
            eas = sum(F(w, Z)*obs*score for key, w, obs, score in records)
            assert es == 0 and es2 == efs == eas
            assert gain >= es2 >= 2*sstar*sstar*sum(a*a for a in u)
            results.append(dict(boundary=pin_id, u=u, variance=str(var),
                                gain=str(gain), score_variance=str(es2)))
    return dict(cases=len(results), internal_vertices=len(C), pin_vertices=len(outside),
                spins_per_case=2**len(C), result=results)


def partitions(n):
    ans = []
    for labels in product(range(n), repeat=n):
        if labels[0] != 0:
            continue
        if all(labels[j] <= 1+max(labels[:j]) for j in range(1, n)):
            ans.append(labels)
    return ans


def partition_checks(n=5):
    parts = partitions(n)
    count = 0
    equality = 0
    for fine in parts:
        for coarse in parts:
            if not all(fine[i] != fine[j] or coarse[i] == coarse[j]
                       for i in range(n) for j in range(n)):
                continue
            r0, r1 = len(set(fine)), len(set(coarse))
            tv = F(0)
            for values in product([-1, 1], repeat=n):
                ok0 = all(fine[i] != fine[j] or values[i] == values[j]
                          for i in range(n) for j in range(n))
                ok1 = all(coarse[i] != coarse[j] or values[i] == values[j]
                          for i in range(n) for j in range(n))
                tv += abs(F(ok0, 2**r0)-F(ok1, 2**r1))/2
            added = sum(coarse[i] == coarse[j] and fine[i] != fine[j]
                        for i in range(n) for j in range(i+1, n))
            assert tv == 1-F(1, 2**(r0-r1))
            assert tv <= F(r0-r1, 2) <= F(added, 2)
            equality += (tv == F(added, 2) and added > 0)
            count += 1
    return dict(partitions=len(parts), nested_pairs=count,
                nontrivial_half_constant_equalities=equality)


if __name__ == "__main__":
    report = dict(status="PASS", arithmetic="exact Fraction / integer spin enumeration",
                  parameter="tanh(beta)=1/5; calibration only, not critical estimate",
                  spin=spin_checks(), coloring=partition_checks(),
                  scope="Exact nested conditional variance and observable-score law under three genuine fixed mixed boundary conditions; all ordered five-label partition coloring pairs.",
                  omitted="No claim to calculate a critical kappa, boundary recovery density or Gibbs uniqueness theorem.",
                  script_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({key: val for key, val in report.items() if key != "spin"}, indent=2))
    print("spin_cases", report["spin"]["cases"])
