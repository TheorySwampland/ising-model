"""Search the actual replica-allocation variance/fourth-deficit ratio.

Finite spin enumeration only. A successful finite search is not a uniform bound.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np


def spin(n, edges, weights, mask, multiplier=1.0):
    if not mask:
        return 0.0, 0.0, 0.0
    vertex = [v for v in range(n) if mask >> v & 1]
    local = {v: i for i, v in enumerate(vertex)}
    sigma = 1 - 2 * ((np.arange(1 << len(vertex))[:, None] >> np.arange(len(vertex))) & 1)
    exponent = np.zeros(len(sigma))
    for a, b, t in edges:
        if a in local and b in local:
            exponent += multiplier * np.arctanh(t) * sigma[:, local[a]] * sigma[:, local[b]]
    shift = exponent.max()
    density = np.exp(exponent - shift)
    partition = density.sum()
    field = sigma @ np.asarray(weights)[vertex]
    return float(np.log(partition) + shift), float(density @ (field ** 2) / partition), float(density @ (field ** 4) / partition)


def evaluate(n, edges, weights):
    size = 1 << n
    full = size - 1
    logz, c, m4 = spin(n, edges, weights, full)
    double = [spin(n, edges, weights, mask, 2) for mask in range(size)]
    mu = np.asarray([np.exp(double[s][0] + double[full ^ s][0] - 2 * logz) for s in range(size)])
    f = np.asarray([2 * double[s][1] / c for s in range(size)])
    g = f[full ^ np.arange(size)]
    delta = (3 * c * c - m4) / (2 * c * c)
    var = mu @ ((f - 1) ** 2)
    return dict(delta=float(delta), variance=float(var), ratio=float(var / delta),
                even_variance=float(mu @ (((f + g) / 2 - 1) ** 2)),
                odd_variance=float(mu @ (((f - g) / 2) ** 2)),
                identity_error=float(1 - mu @ (f * g) - delta),
                mass_error=float(mu.sum() - 1), source_mass_error=float(mu @ f - 1))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--count', type=int, default=200)
    parser.add_argument('--family', action='store_true',
                        help='Replay the retained complete-graph and path calibration.')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.family:
        rows = []
        for n in (4, 6, 8, 10):
            for b in (.25, .5, .75, 1, 1.25, 1.5):
                t = float(np.tanh(b / (n - 1)))
                edges = [(i, j, t) for i in range(n) for j in range(i)]
                rows.append(dict(family='complete', n=n, b=b,
                                 result=evaluate(n, edges, [1.0] * n)))
        for n in (6, 10, 14):
            for t in (.2, .4, .6, .8, .95):
                edges = [(i, i + 1, t) for i in range(n - 1)]
                rows.append(dict(family='path', n=n, t=t,
                                 result=evaluate(n, edges, [1.0] * n)))
        report = dict(scope='Finite exploratory calibration, no universal conclusion',
                      rows=rows)
        value = json.dumps(report, indent=2)
        if args.output:
            args.output.write_text(value + '\n')
        print(value)
        return
    rng = np.random.default_rng(3360317)
    best = None
    max_error = 0.0
    for k in range(args.count):
        n = 3 + k % 5
        density = rng.uniform(.15, 1)
        edges = [(i, j, float(rng.uniform(.01, .9))) for i in range(n) for j in range(i) if rng.random() < density]
        weights = np.exp(rng.uniform(-2, 1, n)).tolist()
        r = evaluate(n, edges, weights)
        max_error = max(max_error, abs(r['identity_error']), abs(r['mass_error']), abs(r['source_mass_error']))
        if best is None or r['ratio'] > best['result']['ratio']:
            best = dict(n=n, edges=edges, weights=weights, result=r)
    report = dict(seed=3360317, count=args.count, max_identity_error=max_error, best=best,
                  scope='Exploratory finite ferromagnet calculation; no uniform variance bound established.')
    value = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(value + '\n')
    print(value)


if __name__ == '__main__':
    main()
