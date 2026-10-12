# Batch 15 handoff: original pair Gram versus Gaussian comparison

Unit **Ising 3.3.10**. Author **/root / Lacia**.
Date **2026-10-12 UTC**. Baseline
`130f3e61688ddd472afa8d188106836ecd306800`.

Main manuscript:
[gaussian-gram-response.md](../work/gaussian-gram-response.md).
Author freeze: Git blob
`d906e8b786728b20bac4894ff3d1e52024768598`,
27,763 bytes / 618 LF. The complete nonauthor review by
`/root/critical_screen` is **PASS without requested changes**.
That reviewer did not supply a derivation to the manuscript.
The [review](../work/gaussian-gram-response-review.md) has Git blob
`819238750bd50d1e11bc43f0002df0391bef51af`,
27,686 bytes / 399 LF. The author read all 399 lines, including
the independent exact six-spin arithmetic, before updating status.
Only status and review provenance changed after the mathematical freeze;
the durable byte-exact reconstruction is in
[the batch source ledger](../input/batch15-source.json).

## Paid mathematical content, conditional on the stated inputs

The exact original GT index set remains unordered distinct
microscopic pairs. Write \(s_a=b_a^2a^{-3}\),
\(C_a(u,x)=s_aG(\theta_a u,x)\), and let \(K_a\) be GT's
actual reflected centered four-spin matrix. Define only the
comparison matrix
\[
 K_a^{\rm G}(uv,xy)=C_a(u,x)C_a(v,y)+C_a(u,y)C_a(v,x).
\]
It is the quadratic Gaussian Gram matrix with the original
two-point covariance. No spin law or physical response is replaced.

For one fixed everywhere positive Schwartz probe \(g\), put
\(\varepsilon_a(g)=3[\mu X_a(g)^2]^2-\mu X_a(g)^4\).
For every fixed bounded coordinate-reflection window with a
positive physical gap, sampled M0 and MMS give
\[
 \|K_a-K_a^{\rm G}\|_{\rm op}
 \le\|K_a-K_a^{\rm G}\|_{\rm HS}
 \le C_{D,\eta,g}\mathfrak M\sqrt{\varepsilon_a(g)}.
\]
The difference is entrywise \(s_a^2D_4\ge0\).
Its largest entry is \(O(\mathfrak M^2a^6)\); the sum of
all entries is at most \(a^{-6}(\min_{D_*}g)^{-4}\varepsilon_a(g)\).
These powers cancel in the Hilbert--Schmidt norm. No dimension
factor, pointwise power, covariance limit, or unsampled mesh
enters GG13.

The Gaussian tensor-square lift has eigenvalues
\(2\lambda_i(C_a)\lambda_j(C_a)\), \(i\le j\), but
\(K_a^{\rm G}\) is **one half of its off-diagonal symmetric
compression**. GG15--GG16 give buffered eigenvalue counts for
the actual pair matrix. They do not give exact product
eigenvectors in the original distinct-pair source space.

With the separate GT10 pointwise power and target pure
normalization, GG23 spreads the four-deficit measure over
physical cells and bounds it by one integrable Wick-kernel
majorant. Tails and all first-coordinate tie bands then have
uniformly small mass. Every remaining four-source tuple has
two sources on each side of one of finitely many fixed
coordinate planes. Exact unordered-pair coefficients give
GG26. Consequently:

- One-probe deficit tends to zero if and only if all fixed
  separated windows have vanishing operator discrepancy, if
  and only if all have vanishing Hilbert--Schmidt discrepancy.
- LY then identifies this with the already proved whole-field
  Gaussian approximation, retaining the original covariance
  at each mesh.
- A positive deficit lower bound forces a positive maximum
  discrepancy over a fixed finite collection of windows;
  one fixed window survives on a subsequence (GG27).

The converse tests all such windows, not just the six distant
SCT caps. Full-small-mesh M0 with the target pure power implies
GT10 through the owned bubble Theorem 4.1; an arbitrary sampled
M0 premise alone does not.

## New exact failure record

The finite six-site free NN ladder \(\{0,1\}\times\{0,1,2\}\)
at \(\tanh\beta=1/2\), reflected across \(x=1/2\), has
the actual unordered pairs \(01,02,12\). Its entrywise positive
deficit matrix is
\[
 D=\frac1{5329}
 \begin{pmatrix}2738&1924&2522\\1924&1352&1924\\2522&1924&2738\end{pmatrix},
 \quad (1,-3,1)D(1,-3,1)^T=-400/5329.
\]
Thus the general Ising signs and RP do not yield the matrix
inequality \(K\preceq K^{\rm G}\). This is a finite-graph
algebraic obstruction, not a counterexample to the critical
infinite-volume problem.

New check: [code](../code/check_gaussian_gram_ladder.py), Git
blob `5c47909029f6f72eb9d80c569f8f2e9aa5d4c146`, 4,069 bytes /
116 LF. Complete actual [output](../work/gaussian-gram-ladder-check.json),
Git blob `5ef3a8805ec1c0553b78a2ee21929cf58efd144a`, 2,295 bytes /
192 LF. Exact 128-subgraph and 64-spin expansions agree on all
64 parity correlations. The initial four-cycle candidate
needed diagonal ordered-pair variables and was therefore
insufficient for GT; the six-spin witness corrects that scope.
No old checker was rerun.

## What still needs a new estimate

GG13 supplies no rate for \(\varepsilon_a(g)\). At the actual
cutoff \(\ell_a=a\zeta_a^2\), even
\(\|K_a-K_a^{\rm G}\|_{\rm op}=o(\ell_a)\) needs a stronger
input such as \(\varepsilon_a(g)=o(a^2\zeta_a^4)\).
Sharp projector stability additionally needs a spectral buffer
or gap. Neither assertion bounds GT14's signed stress vector.
The constant in GG13 can grow with a distant cap because the
fixed positive probe is small on its reflected compact set.

The next alternatives are to prove a positive actual window
discrepancy, or to estimate the original signed retained
stress and its complete source derivatives. The common nonzero
stress amplitude, compact Ward and trace/source matching,
M0 at a valid pure normalization, full-mesh uniqueness,
non-Gaussianity, complete OS/clustering, smooth separated
kernels and finite-admissible Möbius/SCT covariance remain
unproved. The full original problem is unchanged and open.
