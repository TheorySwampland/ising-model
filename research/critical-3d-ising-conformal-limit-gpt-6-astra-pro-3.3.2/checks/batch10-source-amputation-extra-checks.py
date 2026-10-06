"""Finite rational regression only; run after extracting the proof certificate."""
from pathlib import Path
import runpy
ns = runpy.run_path(str(Path(__file__).with_name('batch10-source-amputation-certificate.py')))
F, dot, product = ns['F'], ns['dot'], ns['product']
mom, G, Q, _, _ = ns['calc'](ns['edges2'], (0, 3, 4))
A = B = F(2, 5)
tau = F(45, 121)
Hi = ns['inv']([row[1:] for row in G[1:]])
cv = [A, B, F(0), F(0), F(0)]
checks = 0
for a, b, c in product(range(6), repeat=3):
    d4 = [G[z][a]*G[b][c] + G[z][b]*G[a][c] + G[z][c]*G[a][b]
          - mom(z,a,b,c) for z in range(6)]
    gam = [dot(row, d4) for row in Q]
    assert gam[0] >= 0
    checks += 1
    if 0 not in (a,b,c):
        assert gam[0] == 0
        checks += 1
    if len({a,b,c}) == 3 and 0 in (a,b,c):
        k,l = [u for u in (a,b,c) if u != 0]
        assert gam[0] == 2*A*B*(mom(1,2,k,l)-G[1][2]*G[k][l])/tau
        checks += 1
    assert gam[1:] == [dot(row,d4[1:])-coef*gam[0]
                      for row,coef in zip(Hi,cv)]
    checks += 1
    if a == b:
        assert gam == [2*G[a][c]*F(z == a) for z in range(6)]
        checks += 1
assert checks == 653
print('Additional exact degree-two/repetition/Schur assertions:', checks)
