"""Exact baseline-change / entropy-chain / final-law innovation calibration.

Five-site free path, tanh(J)=1/3. This is a finite algebra calibration, not
the critical cubic model. Baseline and target site fields are integer
multiples of log(2); their source increment has both signs. Entropies are
stored exactly as rational linear combinations of prime logarithms.
No old checker or large scan is rerun.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log, sqrt
from pathlib import Path
import json


counts = defaultdict(int)


def verify(condition, label):
    assert condition, label
    counts[label] += 1


def factors(n):
    out = defaultdict(int)
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] += 1
            n //= p
        p += 1
    if n > 1:
        out[n] += 1
    return dict(out)


def formal_log(q):
    out = defaultdict(F)
    for p, e in factors(q.numerator).items():
        out[p] += e
    for p, e in factors(q.denominator).items():
        out[p] -= e
    return {p: e for p, e in out.items() if e}


def combine(*terms):
    answer = defaultdict(F)
    for multiplier, expression in terms:
        for p, a in expression.items():
            answer[p] += multiplier*a
    return {p: a for p, a in answer.items() if a}


def kl(q, p):
    return combine(*((q[x], formal_log(q[x]/p[x])) for x in q))


def evaluate(expression):
    return sum(float(a)*log(p) for p, a in expression.items())


states = list(product((-1, 1), repeat=5))
baseline = (1, 0, -1, 0, 1)
increment = (0, 1, 1, -1, 0)
target = tuple(a+b for a, b in zip(baseline, increment))
grids = (tuple(range(5)), (0, 2, 4), (0, 4))


def source(s):
    return sum(a*b for a, b in zip(increment, s))


def law(field):
    weights = {}
    for s in states:
        w = F(2)**sum(a*b for a, b in zip(field, s))
        for i in range(4):
            w *= 3+s[i]*s[i+1]
        weights[s] = w
    z = sum(weights.values(), F(0))
    return {s: w/z for s, w in weights.items()}


mu, nu = law(baseline), law(target)
ratio_normalizer = sum(mu[s]*F(2)**source(s) for s in states)
for s in states:
    verify(nu[s]/mu[s] == F(2)**source(s)/ratio_normalizer,
           "same_space_final_source_likelihood")


def marginal(p, grid):
    result = defaultdict(F)
    for s in states:
        result[tuple(s[i] for i in grid)] += p[s]
    return dict(result)


total_entropy = kl(nu, mu)
mean_v = sum(nu[s]*source(s) for s in states)
variance_v = sum(nu[s]*(source(s)-mean_v)**2 for s in states)
observed, residual, projected, conditional_var = [], [], [], []
for grid in grids:
    pm, qm = marginal(mu, grid), marginal(nu, grid)
    means, variances = {}, {}
    posterior_terms = []
    for eta in pm:
        block = [s for s in states if tuple(s[i] for i in grid) == eta]
        pc = {s: mu[s]/pm[eta] for s in block}
        qc = {s: nu[s]/qm[eta] for s in block}
        conditional_normalizer = sum(pc[s]*F(2)**source(s) for s in block)
        verify(qm[eta]/pm[eta] == conditional_normalizer/ratio_normalizer,
               "grid_likelihood_from_conditional_pressure")
        for s in block:
            verify(qc[s]/pc[s] == F(2)**source(s)/conditional_normalizer,
                   "final_conditional_source_likelihood")
        mean = sum(qc[s]*source(s) for s in block)
        means[eta] = mean
        variances[eta] = sum(qc[s]*(source(s)-mean)**2 for s in block)
        # K'(1) is the final conditional mean. Its units are log(2).
        conditional_entropy = kl(qc, pc)
        endpoint_expression = combine((mean, {2: F(1)}),
                                      (-1, formal_log(conditional_normalizer)))
        verify(conditional_entropy == endpoint_expression,
               "endpoint_pressure_entropy_identity")
        posterior_terms.append((qm[eta], conditional_entropy))
    information = kl(qm, pm)
    remaining = combine(*posterior_terms)
    verify(total_entropy == combine((1, information), (1, remaining)),
           "exact_entropy_chain_rule")
    observed.append(information)
    residual.append(remaining)
    predictor = {s: means[tuple(s[i] for i in grid)] for s in states}
    projected.append(predictor)
    qbar = sum(qm[e]*variances[e] for e in qm)
    conditional_var.append(qbar)
    verify(variance_v == qbar + sum(nu[s]*(predictor[s]-mean_v)**2 for s in states),
           "final_law_total_variance")


innovations = {}
for i, j in ((0, 1), (1, 2), (0, 2)):
    innovation = {s: projected[i][s]-projected[j][s] for s in states}
    b = sum(nu[s]*innovation[s]**2 for s in states)
    innovations[i, j] = b
    verify(b == conditional_var[j]-conditional_var[i],
           "final_law_innovation_variance_identity")
    coarse = grids[j]
    for eta in marginal(nu, coarse):
        block = [s for s in states if tuple(s[k] for k in coarse) == eta]
        verify(sum(nu[s]*innovation[s] for s in block) == 0,
               "innovation_centered_on_coarser_record")
    loss = combine((1, observed[i]), (-1, observed[j]))
    remaining_difference = combine((1, residual[j]), (-1, residual[i]))
    verify(loss == remaining_difference, "between_terminal_grid_entropy_loss")
    verify(b >= 0, "innovation_nonnegativity")
verify(innovations[0, 2] == innovations[0, 1]+innovations[1, 2],
       "endpoint_variance_telescope")
verify(sum(nu[s]*(projected[0][s]-projected[1][s])
                 *(projected[1][s]-projected[2][s]) for s in states) == 0,
       "cross_level_innovation_orthogonality")

# Numerical readout only: the exact log-linear entropy representation above
# is authoritative. The finite path Schur proxies are 1 in a one-site cell
# and 5/3 in its three-site coarse cell; W=log(2)*V.
ell = log(2)
a_fine = ell**2
a_coarse = 5*ell**2
s_values = (0.0, 2*a_fine**1.5, a_coarse**1.5)
numerical = []
for i, j in ((0, 1), (1, 2), (0, 2)):
    entropy = evaluate(combine((1, observed[i]), (-1, observed[j])))
    half_b = float(innovations[i, j])*ell**2/2
    error_budget = 2*(s_values[i]+s_values[j])/3
    assert entropy >= -1e-12
    assert abs(entropy-half_b) <= error_budget+1e-12
    numerical.append({"levels": [i, j], "entropy_loss": entropy,
                      "half_final_innovation_variance": half_b,
                      "cubic_error_budget": error_budget})

record = {
    "status": "PASS",
    "scope": "finite five-site Ising path; no critical asymptotic inference",
    "model": "tanh(J)=1/3; grids all sites, {0,2,4}, {0,4}",
    "baseline_fields_in_log2_units": baseline,
    "target_fields_in_log2_units": target,
    "source_increment_in_log2_units": increment,
    "exact_arithmetic": "Fraction plus formal rational linear combinations of prime logarithms",
    "exact_assertions": dict(sorted(counts.items())),
    "total_exact_assertions": sum(counts.values()),
    "total_entropy_formal_log_coefficients": {str(p): str(a) for p, a in total_entropy.items()},
    "innovation_variances_in_log2_squared_units":
        {str(pair): str(v) for pair, v in innovations.items()},
    "three_numerical_bridge_calibrations": numerical,
    "not_tested": ["critical susceptibility estimates", "physical dilation sign",
                   "infinite-source passage by enumeration", "full-sequence convergence"],
}
destination = Path(__file__).with_name("scale-source-information-result.json")
destination.write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps(record, indent=2))
