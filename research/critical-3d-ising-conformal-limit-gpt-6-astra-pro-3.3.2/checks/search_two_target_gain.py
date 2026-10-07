"""Search a precise finite source-insertion monotonicity claim.

This is a floating-point search only. Any discovered sign must be certified
by an exact rational spin/current calculation before it is used in a proof.
It does not test the infinite-volume critical state.
"""
import itertools
import math
import random


def event_probability(n, edges, root, other, target, beta, fixed=()):
    """Current source root--other; other=None denotes vacuum.

    Compute exact current connected partition functions by component
    subtraction. Numeric weights only locate possible finite counterexamples.
    """
    full = (1 << n) - 1
    rbit = 1 << root
    abit = 0 if other is None else rbit | (1 << other)
    z0 = [0.0] * (1 << n)
    za = [0.0] * (1 << n)
    conn = [0.0] * (1 << n)
    for size in range(n + 1):
        for verts in itertools.combinations(range(n), size):
            mask = sum(1 << v for v in verts)
            if any(bool(mask >> a & 1) != bool(mask >> b & 1) for a, b in fixed):
                continue
            pairs = [(verts.index(a), verts.index(b)) for a, b in edges if mask >> a & 1 and mask >> b & 1]
            spinsum = 0.0
            sourcesum = 0.0
            for bits in range(1 << size):
                spins = [1 if bits >> j & 1 else -1 for j in range(size)]
                w = math.exp(beta * sum(spins[a] * spins[b] for a, b in pairs))
                spinsum += w
                if (mask & abit) == abit:
                    p = 1
                    for j, v in enumerate(verts):
                        if abit >> v & 1:
                            p *= spins[j]
                    sourcesum += p * w
            z0[mask] = spinsum / (1 << size)
            if (mask & abit) != abit or not (mask & rbit):
                continue
            za[mask] = sourcesum / (1 << size)
            value = za[mask]
            sub = (mask - 1) & mask
            while sub:
                if sub & rbit and (sub & abit) == abit:
                    value -= conn[sub] * z0[mask ^ sub]
                sub = (sub - 1) & mask
            conn[mask] = value
    target_mask = sum(1 << v for v in target) | rbit
    return sum(conn[mask] * z0[full ^ mask] for mask in range(1 << n) if mask & target_mask == target_mask) / za[full]


def main():
    rng = random.Random(173)
    for n in (4, 5, 6):
        pairs = list(itertools.combinations(range(n), 2))
        for trial in range(1500):
            edges = [e for e in pairs if rng.random() < 0.5]
            if not edges:
                continue
            beta = rng.choice((0.1, 0.2217, 0.5, 1.0, 2.0))
            root, other = 0, 1
            target = (2, 3)
            fixed = [e for e in edges if rng.random() < 0.18]
            seen = {root}
            while True:
                more = seen | {b for a, b in edges if a in seen} | {a for a, b in edges if b in seen}
                if more == seen:
                    break
                seen = more
            if any(v not in seen for v in (other, *target)):
                continue
            try:
                vacuum = event_probability(n, edges, root, None, target, beta, fixed)
                source = event_probability(n, edges, root, other, target, beta, fixed)
            except ZeroDivisionError:
                continue
            if source < vacuum - 1e-8:
                print({'n': n, 'edges': edges, 'fixed': fixed, 'beta': beta, 'source': source, 'vacuum': vacuum, 'difference': source - vacuum})
                return
        print({'n': n, 'trial': trial + 1, 'negative_found': False}, flush=True)


if __name__ == '__main__':
    main()
