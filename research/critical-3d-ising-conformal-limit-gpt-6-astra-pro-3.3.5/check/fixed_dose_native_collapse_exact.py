"""Saved reproducible rerun of the FNC author's earlier stdin calibration.

Exact original finite Gibbs atoms; standard-library rational arithmetic only.
This does not integrate Gaussian output, sample currents, or verify a limit.
Run with uv run --offline python, optionally passing --output RESULT.json.
"""

from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path


STATES = tuple(product((-1, 1), repeat=4))
EDGES = ((0, 1, Q(1, 3)), (1, 2, Q(2, 5)),
         (2, 3, Q(1, 4)), (3, 0, Q(1, 5)))
SOURCE = (Q(1), Q(2), Q(3), Q(1))
FIELDS = ((Q(0), Q(0), Q(0), Q(0)),
          (Q(1, 4), Q(-1, 3), Q(1, 5), Q(-1, 6)),
          (Q(3, 4), Q(-2, 3), Q(1, 2), Q(0)))
SPINS = tuple((lambda x, i=i: x[i]) for i in range(4))


def target(x):
    return sum((b * spin for b, spin in zip(SOURCE, x)), Q(0))


def gibbs(fields):
    weights = {}
    for x in STATES:
        weight = Q(1)
        for i, j, tanh_coupling in EDGES:
            weight *= 1 + tanh_coupling * x[i] * x[j]
        for h, spin in zip(fields, x):
            weight *= 1 + h * spin
        assert weight > 0
        weights[x] = weight
    total = sum(weights.values(), Q(0))
    return {x: p / total for x, p in weights.items()}


def mean(law, f):
    return sum((p * f(x) for x, p in law.items()), Q(0))


def cov(law, f, g):
    return mean(law, lambda x: f(x) * g(x)) - mean(law, f) * mean(law, g)


def pin_groups(law, pins):
    groups = {}
    for x, p in law.items():
        groups.setdefault(tuple(x[i] for i in pins), {})[x] = p
    for group in groups.values():
        probability = sum(group.values(), Q(0))
        yield probability, {x: p / probability for x, p in group.items()}


def run():
    original = gibbs(FIELDS[0])
    response = tuple(cov(original, target, spin) for spin in SPINS)
    lam = max(response)
    rates = tuple(b / lam for b in SOURCE)
    tests = (("absolute", lambda x: abs(x)),
             ("clip_minus3_plus3", lambda x: max(Q(-3), min(Q(3), x))),
             ("absolute_shift_one", lambda x: abs(x - 1)))
    counts = {"background_pin_set_cases": 0, "pin_pattern_cases": 0,
              "entrywise_pin_covariances": 0, "lipschitz_test_cases": 0}
    max_ratios = {"squared_drift_over_j": Q(0), "lipschitz_gain_over_j": Q(0),
                  "lipschitz_squared_drift_over_j": Q(0)}
    for fields in FIELDS:
        law = gibbs(fields)
        m = mean(law, target)
        spin_means = tuple(mean(law, spin) for spin in SPINS)
        c = tuple(cov(law, target, spin) for spin in SPINS)
        assert all(0 <= c[i] <= response[i] for i in range(4))
        for mask in range(16):
            pins = tuple(i for i in range(4) if mask & (1 << i))
            records = []
            for p, conditional in pin_groups(law, pins):
                z = mean(conditional, target) - m
                d = tuple(mean(conditional, SPINS[i]) - spin_means[i] for i in range(4))
                a = tuple(cov(conditional, target, spin) for spin in SPINS)
                assert all(0 <= a[i] <= response[i] for i in range(4))
                assert z == sum((SOURCE[i] * d[i] for i in range(4)), Q(0))
                beta = sum((rates[i] * c[i] * d[i] for i in range(4)), Q(0))
                records.append((p, conditional, z, d, a, beta))
            j = sum((p * z * z for p, _, z, _, _, _ in records), Q(0))
            r = [[sum((p * d[i] * d[k] for p, _, _, d, _, _ in records), Q(0))
                  for k in range(4)] for i in range(4)]
            assert all(entry >= 0 for row in r for entry in row)
            cross = sum((p * z * beta for p, _, z, _, _, beta in records), Q(0))
            drift2 = sum((p * beta ** 2 for p, _, _, _, _, beta in records), Q(0))
            discrepancy = sum((p * sum((rates[i] * (a[i] - c[i]) ** 2
                                        for i in range(4)), Q(0))
                               for p, _, _, _, a, _ in records), Q(0))
            derivative = sum((p * sum((rates[i] * a[i] ** 2 for i in range(4)), Q(0))
                              for p, _, _, _, a, _ in records), Q(0))
            derivative -= sum((rates[i] * c[i] ** 2 for i in range(4)), Q(0))
            assert derivative == discrepancy - 2 * cross
            assert 0 <= cross <= j
            assert 0 <= drift2 <= j
            if j:
                max_ratios["squared_drift_over_j"] = max(max_ratios["squared_drift_over_j"], drift2 / j)
            else:
                assert cross == drift2 == discrepancy == 0
            for _, f in tests:
                observable = lambda x, f=f: f(target(x))
                mf = mean(law, observable)
                cf = tuple(cov(law, observable, spin) for spin in SPINS)
                assert all(abs(cf[i]) <= c[i] for i in range(4))
                jf, driftf2 = Q(0), Q(0)
                for p, conditional, _, d, a, _ in records:
                    jf += p * (mean(conditional, observable) - mf) ** 2
                    betaf = sum((rates[i] * cf[i] * d[i] for i in range(4)), Q(0))
                    driftf2 += p * betaf ** 2
                    af = tuple(cov(conditional, observable, spin) for spin in SPINS)
                    assert all(abs(af[i]) <= a[i] for i in range(4))
                assert 0 <= jf <= j
                assert 0 <= driftf2 <= j
                if j:
                    max_ratios["lipschitz_gain_over_j"] = max(max_ratios["lipschitz_gain_over_j"], jf / j)
                    max_ratios["lipschitz_squared_drift_over_j"] = max(max_ratios["lipschitz_squared_drift_over_j"], driftf2 / j)
                counts["lipschitz_test_cases"] += 1
            counts["background_pin_set_cases"] += 1
            counts["pin_pattern_cases"] += len(records)
            counts["entrywise_pin_covariances"] += 16
    assert counts == {"background_pin_set_cases": 48, "pin_pattern_cases": 243,
                      "entrywise_pin_covariances": 768, "lipschitz_test_cases": 144}
    return {
        "status": "PASS",
        "purpose": "saved reproducible rerun of the author-only finite rational calibration",
        "arithmetic": "Python standard-library fractions.Fraction; no floating arithmetic",
        "source_snapshot": "859a3c951396457ab5c9139b4f4fe0d29161fcdc",
        "spin_atoms_per_background": len(STATES),
        "edges_tanh": [[i, j, str(t)] for i, j, t in EDGES],
        "source": [str(b) for b in SOURCE],
        "tanh_fields": [[str(h) for h in fields] for fields in FIELDS],
        "zero_field_response": [str(f) for f in response],
        "original_lambda": str(lam), "query_rates": [str(q) for q in rates],
        "pin_sets": "all 16 subsets of the four vertices",
        "lipschitz_targets": [name for name, _ in tests], "counts": counts,
        "checks": {
            "field_and_pin_covariances_between_zero_and_original_response": True,
            "pin_covariance_matrix_entrywise_nonnegative": True,
            "conditional_target_mean_difference_equals_b_dot_d": True,
            "energy_derivative_equals_discrepancy_minus_twice_cross_drift": True,
            "cross_drift_between_zero_and_j": True,
            "squared_drift_at_most_j": True,
            "lipschitz_gain_at_most_j": True,
            "lipschitz_covariance_slope_contraction_in_both_posteriors": True,
            "lipschitz_squared_drift_at_most_j": True,
        },
        "max_ratios_over_nonzero_j": {key: str(value) for key, value in max_ratios.items()},
        "excluded_claims": ["Gaussian output integration", "native-current enumeration",
                            "infinite-volume or critical scaling verification",
                            "independent nonauthor review"],
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = json.dumps(run(), indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.write_text(result, encoding="utf-8")
    print(result, end="")
