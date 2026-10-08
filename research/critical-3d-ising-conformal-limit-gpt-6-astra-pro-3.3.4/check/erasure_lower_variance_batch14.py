"""Exact finite calibration of the credited CM mask-chaos upper variance.

This checks the unnormalized EL18–EL19 conversion, with the original rational
pi = alpha*w/(lambda+alpha*w), including absent flags and overlaps of two
distinct-site triples.  It is not a test of the critical Binder floor.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path


def prod(values):
    out = F(1)
    for value in values:
        out *= value
    return out


def run_case(name, n, edges, observation_sets):
    spins = list(product((-1, 1), repeat=n))
    masses = [prod(1 + t * s[i] * s[j] for i, j, t in edges) for s in spins]
    z = sum(masses, F(0))
    masses = [p / z for p in masses]
    weights = [F(4 + i % 4, 8) for i in range(n)]

    @lru_cache(None)
    def moment(labels):
        return sum((p * prod(s[i] for i in labels) for p, s in zip(masses, spins)), F(0))

    covariance = [[moment((i, j)) for j in range(n)] for i in range(n)]
    field = [sum((weights[j] * covariance[i][j] for j in range(n)), F(0)) for i in range(n)]
    variance = sum((weights[i] * field[i] for i in range(n)), F(0))
    lam = max(field)
    total_w = sum(weights, F(0))
    outputs = []
    for obs in observation_sets:
        obs = tuple(obs)
        triples = list(combinations(obs, 3))
        for alpha in (F(1, 10**6), F(1, 100), F(1, 3)):
            pi = {i: alpha * weights[i] / (lam + alpha * weights[i]) for i in obs}
            theta = {i: weights[i] ** 2 * (1-pi[i]) / pi[i] for i in obs}
            assert all(theta[i] == lam * weights[i] / alpha for i in obs)
            direct = F(0)
            for a in triples:
                for b in triples:
                    union = set(a) | set(b)
                    symdiff = tuple(sorted(set(a) ^ set(b)))
                    direct += (36 * prod(pi[i] for i in union)
                               * prod(weights[i] / pi[i] for i in a)
                               * prod(weights[i] / pi[i] for i in b)
                               * moment(symdiff))
            layers = []
            for degree in range(4):
                value = F(0)
                for retained in combinations(obs, degree):
                    complement = [i for i in obs if i not in retained]
                    remaining = list(combinations(complement, 3-degree))
                    value += (36 * prod(theta[i] for i in retained)
                              * sum((prod(weights[i] for i in a)
                                     * prod(weights[i] for i in b)
                                     * moment(tuple(sorted(set(a)^set(b))))
                                     for a in remaining for b in remaining), F(0)))
                layers.append(value)
            assert direct == sum(layers, F(0))
            mask_noise = lam * total_w / alpha
            bounds = [15*variance**3, 27*mask_noise*variance**2,
                      18*mask_noise**2*variance, 6*mask_noise**3]
            assert all(0 <= value <= bound for value, bound in zip(layers, bounds))
            r = variance/(lam*total_w)
            converted = (variance**3/(alpha**3*r**3)
                         * (6+18*alpha*r+27*alpha**2*r**2+15*alpha**3*r**3))
            assert converted == sum(bounds, F(0))
            outputs.append({
                'observations':list(obs), 'alpha':str(alpha),
                'exact_direct_variance_equals_four_layers':True,
                'exact_scale_conversion':True,
                'all_four_layers_below_bound':True,
                'direct_variance_over_bound':float(direct/converted),
                'layer_ratios':[float(x/y) for x,y in zip(layers,bounds)],
                'expected_mask_count':float(sum(pi.values(),F(0))),
                'observation_variance_budget_uses_full_source':True,
            })
    return {'name':name,'spins':n,'cases':outputs}


def main():
    results = [
        run_case('six-leaf cubic-lattice star', 7,
                 [(0,i,F(1,3)) for i in range(1,7)], [range(7),range(1,7),(1,2,3)]),
        run_case('five-site path',5,[(i,i+1,F(2,5)) for i in range(4)], [range(5),(0,2,4)]),
    ]
    output = {'status':'PASS','scope':'Finite exact rational variance and normalization calibration only; no new critical asymptotic test or proof review.',
              'models':results,'parameter_cases':sum(len(r['cases']) for r in results)}
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'status':output['status'],'parameter_cases':output['parameter_cases'],'output':str(path)}))


if __name__ == '__main__':
    main()
