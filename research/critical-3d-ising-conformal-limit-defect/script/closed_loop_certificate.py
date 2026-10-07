from collections import Counter
from fractions import Fraction
from itertools import product

vertices = list(product(range(2), range(3), range(3)))
index = {v: i for i, v in enumerate(vertices)}
edges = [
    (i, index[tuple(x[k] + (k == j) for k in range(3))])
    for i, x in enumerate(vertices)
    for j in range(3)
    if x[j] < (1, 2, 2)[j]
]
def edge(a, b):
    return edges.index((index[a], index[b]))
d = edge((0, 1, 1), (1, 1, 1))
e = edge((0, 1, 1), (0, 2, 1))
f = edge((1, 1, 1), (1, 2, 1))
parent = list(range(len(vertices)))
tree = [[] for _ in vertices]
extra = []
def root(x):
    while parent[x] != x:
        x = parent[x]
    return x
for k, (u, v) in enumerate(edges):
    if root(u) == root(v):
        extra.append(k)
    else:
        parent[root(u)] = root(v)
        tree[u].append((v, k))
        tree[v].append((u, k))
def path(u, v, previous=-1):
    if u == v:
        return 0
    for w, k in tree[u]:
        if w != previous:
            rest = path(w, v, u)
            if rest is not None:
                return (1 << k) ^ rest
    return None
basis = [(1 << k) ^ path(*edges[k]) for k in extra]
assert len(vertices) == 18 and len(edges) == 33 and len(basis) == 16
source = [0, 1 << e, 1 << f, (1 << e) ^ (1 << f)]
polynomial = [Counter() for _ in source]
mask = 0
for n in range(1 << len(basis)):
    if n:
        mask ^= basis[(n & -n).bit_length() - 1]
    for p, shift in zip(polynomial, source):
        graph = mask ^ shift
        p[graph.bit_count()] += -1 if graph & (1 << d) else 1
def multiply(a, b):
    out = Counter()
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] += x * y
    return out
def clean(p):
    return {i: x for i, x in p.items() if x}
Q = dict(zip(range(0, 25, 2),
    [1, 0, 13, 14, 191, 526, 1404, 2274, 2545, 1018, 199, 8, -1]))
H = dict(zip(range(0, 37, 2),
    [1, 4, 8, -38, -323, -1504, -5335, -14898, -35113,
     -62436, -85063, -85290, -65065, -29416, -7853, -1022,
     84, 40, 3]))
assert clean(polynomial[0]) == clean(multiply({0: 1, 4: -1}, Q))
actual = multiply(polynomial[3], polynomial[0])
for k, c in multiply(polynomial[1], polynomial[2]).items():
    actual[k] -= c
expected = multiply({2: -1, 4: -1}, H)
for _ in range(8):
    expected = multiply(expected, {0: 1, 2: -1})
assert clean(actual) == clean(expected)
b = Fraction(21, 50)
assert sum(-c * b ** (k - 6) for k, c in H.items() if c < 0) < 194
assert 194 * b ** 4 < 7
assert 1 - 3 * b ** 2 > 0
print("Exact closed-loop covariance certificate passed.")
