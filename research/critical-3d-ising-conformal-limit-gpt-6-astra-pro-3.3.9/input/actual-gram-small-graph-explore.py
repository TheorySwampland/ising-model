"""Bounded exact-rational route exploration; no frozen theorem verification.

Reconstructs the original source-plus-vacuum complete component probabilities
from finite raw partition sums. All computations use Fraction. Searches only
the explicitly listed 3/4-vertex cyclic graphs and finite field/source grids.
The output concerns a pointwise stronger candidate, not actual Gaussian mass.
"""
from fractions import Fraction as F
from itertools import product


def model(n, edges, weights):
    full = (1 << n) - 1
    z, zz, corr = {}, {}, {}
    for mask in range(full + 1):
        vs = [i for i in range(n) if mask >> i & 1]
        subtotal = F(0)
        pairs = {(i, j): F(0) for i in vs for j in vs}
        for signs in product((-1, 1), repeat=len(vs)):
            spins = dict(zip(vs, signs))
            mass = F(1, 2 ** len(vs))
            for i, j, theta in edges:
                if i in spins and j in spins:
                    mass *= 1 + theta * spins[i] * spins[j]
            subtotal += mass
            for i, j in pairs:
                pairs[i, j] += mass * spins[i] * spins[j]
        z[mask] = subtotal
        factor = F(1)
        for i, j, theta in edges:
            if mask >> i & 1 and mask >> j & 1:
                factor /= 1 - theta ** 2
        zz[mask] = factor * subtotal ** 2
        corr[mask] = {ij: val / subtotal for ij, val in pairs.items()}
    g = corr[full]
    source = [sum(weights[x] * g[x, k] for x in range(n)) for k in range(n)]
    rates = [weights[k] / source[k] for k in range(n)]
    laws = []
    for k in range(n):
        raw = {}
        for mask in range(1, full + 1):
            if not (mask >> k & 1):
                continue
            total = sum(weights[x] * corr[mask][x, k]
                        for x in range(n) if mask >> x & 1) * zz[mask]
            for sub, value in raw.items():
                if sub & mask == sub:
                    total -= value * zz[mask ^ sub]
            assert total >= 0, (n, edges, weights, k, mask, total)
            raw[mask] = total
        law = {mask: value * zz[full ^ mask] / (zz[full] * source[k])
               for mask, value in raw.items() if value}
        assert sum(law.values()) == 1
        laws.append(law)
    marks = {}
    for mask in range(1, full + 1):
        marks[mask] = {(i, j): g[i, j] - corr[full ^ mask].get((i, j), F(0))
                       for i in range(n) for j in range(n)}
    def energy(ratios):
        total = F(0)
        for k, law in enumerate(laws):
            for i in range(n):
                for j in range(n):
                    mean = sum(p * ratios[mask] * marks[mask][i, j]
                               for mask, p in law.items())
                    total += rates[k] * source[k] ** 2 * rates[i] * rates[j] * mean ** 2
        return total
    base = energy({mask: F(1) for mask in range(1, full + 1)})
    assert base > 0
    def at(field_tanh):
        poly = {}
        for mask in range(full + 1):
            vs = [i for i in range(n) if mask >> i & 1]
            subtotal = F(0)
            for signs in product((-1, 1), repeat=len(vs)):
                spins = dict(zip(vs, signs))
                mass = F(1, 2 ** len(vs))
                for i, j, theta in edges:
                    if i in spins and j in spins:
                        mass *= 1 + theta * spins[i] * spins[j]
                for i in vs:
                    mass *= 1 + field_tanh[i] * spins[i]
                subtotal += mass
            poly[mask] = subtotal / z[mask]
        ratios = {}
        for mask in range(1, full + 1):
            fac = F(1)
            for i in range(n):
                if mask >> i & 1:
                    fac *= 1 - field_tanh[i] ** 2
            ratios[mask] = fac * poly[full ^ mask] ** 2 / poly[full] ** 2
        return energy(ratios) / base
    return at, rates


if __name__ == '__main__':
    graphs = [
        ('triangle', 3, [(0, 1), (1, 2), (0, 2)]),
        ('cycle4', 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ('diamond', 4, [(0, 1), (1, 2), (2, 3), (3, 0), (1, 3)]),
        ('complete4', 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
    ]
    found = False
    checked = 0
    for name, n, pairs in graphs:
        for theta in (F(1, 5), F(1, 2), F(4, 5)):
            for weights in (tuple(F(1) for _ in range(n)),
                            tuple(F(1, 10) if i == 0 else F(1) for i in range(n))):
                at, rates = model(n, [(i, j, theta) for i, j in pairs], weights)
                top = (F(0), None)
                for field in product((F(-4, 5), F(0), F(4, 5)), repeat=n):
                    if next((a for a in field if a), F(1)) < 0:
                        continue
                    value = at(field)
                    checked += 1
                    if value > top[0]:
                        top = value, field
                    if value > 1:
                        print('COUNTER_TO_POINTWISE', name, theta, weights, rates, field, value, flush=True)
                        found = True
                        break
                print('BLOCK', name, theta, weights, 'max', top, 'checked', checked, flush=True)
                if found:
                    break
            if found:
                break
        if found:
            break
    print('DONE', 'pointwise_counter' if found else 'no_pointwise_counter_in_finite_grid', checked, flush=True)
