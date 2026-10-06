from fractions import Fraction as F
from itertools import product

def moments(n, edges):
    out = [0] * (1 << n)
    for spin in product((-1, 1), repeat=n):
        wt = 3 ** sum(spin[i] == spin[j] for i, j in edges)
        for mask in range(1 << n):
            s = 1
            for i in range(n):
                if mask >> i & 1:
                    s *= spin[i]
            out[mask] += wt * s
    return [F(v, out[0]) for v in out]

def inv(a):
    n = len(a)
    m = [list(row) + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for j in range(n):
        p = next(i for i in range(j, n) if m[i][j])
        m[j], m[p] = m[p], m[j]
        q = m[j][j]
        m[j] = [x / q for x in m[j]]
        for i in range(n):
            if i != j:
                q = m[i][j]
                m[i] = [x - q * y for x, y in zip(m[i], m[j])]
    return [row[n:] for row in m]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def calc(edges, src):
    n = 6
    M = moments(n, edges)
    def mom(*ids):
        mask = 0
        for i in ids:
            mask ^= 1 << i
        return M[mask]
    G = [[mom(i, j) for j in range(n)] for i in range(n)]
    Q = inv(G)
    a, b, c = src
    v = [mom(z, a, b, c) for z in range(n)]
    d4 = [G[z][a] * G[b][c] + G[z][b] * G[a][c]
          + G[z][c] * G[a][b] - v[z] for z in range(n)]
    return mom, G, Q, v, [dot(row, d4) for row in Q]

edges3 = [(0,1),(0,2),(0,3),(1,2),(2,3),(3,1),
          (1,4),(2,4),(2,5),(3,5),(4,5)]
mom, G, Q, v, g = calc(edges3, (1,2,3))
A, d = F(5,14), F(-1,7)
tau = 1 - A * sum(G[0][i] for i in (1,2,3)) - d * v[0]
rv = 1 - dot(v, [dot(row, v) for row in Q])
assert tau == F(291,1708) and rv == F(162669,1856291)
assert g[0] == F(2236,30431) == -d * rv / tau
for z in range(6):
    rhs = F(z == 0) + d * g[z]
    for i,j,k in ((1,2,3),(2,1,3),(3,1,2)):
        if z == i:
            rhs -= A + d * G[j][k]
    assert tau * Q[0][z] == rhs
assert Q[0][4] == F(-1952,91293) and g[4] == F(776,30431)

edges2 = [(0,1),(0,2)] + [(i,j) for i in range(1,6)
                         for j in range(i+1,6)]
mom, G, Q, v, g = calc(edges2, (0,3,4))
A = B = F(2,5)
tau = 1 - A * G[0][1] - B * G[0][2]
cov = mom(1,2,3,4) - G[1][2] * G[3][4]
assert tau == F(45,121) and cov == F(150,14641)
assert g[0] == F(16,1815) == 2 * A * B * cov / tau
assert Q[0] == [1/tau,-A/tau,-B/tau,F(0),F(0),F(0)]
assert calc(edges2, (3,4,5))[4][0] == 0
print('All rational local identities verified.')