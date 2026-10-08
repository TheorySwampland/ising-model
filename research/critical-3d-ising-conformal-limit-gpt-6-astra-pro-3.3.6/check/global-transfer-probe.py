"""Exploratory full-current component probe via induced spin partitions.

The exact recurrence is credited to Ising 3.3.1, source-averaged-current-transfer.md
at 58f69d8277dea1d611613445dac54b24bf2ee52d. This independent float implementation
is a search, not a proof of the open global inequality A <= 2 delta.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def evaluate(n, edges, weights):
    size = 1 << n
    logw = np.zeros(size)
    variance = np.zeros(size)
    fourth = 0.0
    for mask in range(1, size):
        vertex = [v for v in range(n) if mask >> v & 1]
        local = {v: i for i, v in enumerate(vertex)}
        spins = 1 - 2 * ((np.arange(1 << len(vertex))[:, None] >> np.arange(len(vertex))) & 1)
        energy = np.zeros(len(spins))
        for a, b, t in edges:
            if a in local and b in local:
                energy += np.arctanh(t) * spins[:, local[a]] * spins[:, local[b]]
        largest = energy.max()
        mass = np.exp(energy - largest)
        partition = mass.sum()
        logw[mask] = 2 * (np.log(partition) + largest - len(vertex) * np.log(2))
        source = spins @ np.asarray(weights)[vertex]
        variance[mask] = mass @ (source ** 2) / partition
        if mask == size - 1:
            fourth = mass @ (source ** 4) / partition
    connected = np.zeros(size)
    for mask in range(1, size):
        sub = (mask - 1) & mask
        correction = 0.0
        while sub:
            rest = mask ^ sub
            correction += connected[sub] * np.exp(logw[sub] + logw[rest] - logw[mask])
            sub = (sub - 1) & mask
        connected[mask] = variance[mask] - correction
    full = size - 1
    q = connected * np.exp(logw + logw[full ^ np.arange(size)] - logw[full]) / variance[full]
    cumulative = q.copy()
    for i in range(n):
        for mask in range(size):
            if mask >> i & 1:
                cumulative[mask] += cumulative[mask ^ (1 << i)]
    augmented = 1 - q @ cumulative[full ^ np.arange(size)]
    delta = (3 * variance[full] ** 2 - fourth) / (2 * variance[full] ** 2)
    deletion_delta = 1 - q @ variance[full ^ np.arange(size)] / variance[full]
    return dict(augmented=float(augmented), delta=float(delta), ratio=float(augmented / delta),
                mass=float(q.sum()), min_mass=float(q.min()), deletion_error=float(deletion_delta - delta))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--count', type=int, default=120)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    rng = np.random.default_rng(33620261009)
    best = None
    invalid = 0
    for k in range(args.count):
        n = 4 + k % 4
        density = rng.uniform(.25, 1)
        edges = [(i, j, float(rng.uniform(.03, .95)))
                 for i in range(n) for j in range(i) if rng.random() < density]
        weights = np.exp(rng.uniform(-3, 1, n)).tolist()
        result = evaluate(n, edges, weights)
        if abs(result['mass'] - 1) > 1e-9 or result['min_mass'] < -1e-9 or abs(result['deletion_error']) > 1e-9:
            invalid += 1
            continue
        if best is None or result['ratio'] > best['result']['ratio']:
            best = dict(n=n, edges=edges, weights=weights, result=result)
        if result['ratio'] > 2.000001:
            print(json.dumps(dict(candidate=best)))
            break
    report = dict(seed=33620261009, attempted=k + 1, rejected_roundoff=invalid, best=best,
                  scope='Exploratory finite ferromagnets only; no critical cubic or universal conclusion.')
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + '\n')
    print(rendered)


if __name__ == '__main__':
    main()
