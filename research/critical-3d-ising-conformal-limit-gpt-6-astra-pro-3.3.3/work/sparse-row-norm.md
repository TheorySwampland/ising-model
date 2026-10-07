# Uniform sparse covariance row bounds and cross-pairing operators

2026-10-07, Ising 3.3.3. SR1–SR14 have passed a
[complete non-author review](review-sparse-row-norm.md), including
explicit moment and bad-mask consequences of the exact row tail.
This note proves a probability bound for the complete covariance matrix
of the actually observed spins. It does not assert covariance-operator
convergence or the convergence of an optimized cubic predictor.

## 1. Same finite law and a fixed sparse observation intensity

Assume the actual critical free-state planar upper bound
\[
 0\le G_\infty((0,z),(0,w))
       \le C_P(1+|z-w|_\infty)^{-p},\qquad 1<p<2.
 \tag{SR1}
\]
Let \(K\subset\mathbb R^2\) be bounded, \(0<a\le1/2\), and
\(\Lambda_a=\{z:az\in K\}\). Let \((\xi_z)_{z\in\Lambda_a}\)
be independent Bernoulli variables, independent of all spins, with
\[
 \pi_z=E\xi_z\le C_\pi a^{2-p}.
 \tag{SR2}
\]
The prescribed observation probabilities
\(1-\exp[-\alpha c^2a^{2-p}\rho(az)]\), for a fixed bounded
nonnegative profile and fixed \(\alpha\), satisfy SR2. No intensity
parameter tends to infinity with the mesh in this statement.

Work first in any finite free outer box containing the observed
window. Every correlation \(G_N(z,w)\) in a formula below belongs
to that same law. GKS and bounded spins give
\(0\le G_N\le G_\infty\) and \(G_N\le1\). Put
\[
 B=\{z:\xi_z=1\},\qquad
 V_z=\sum_{w\in\Lambda_a}\xi_wG_N(z,w),\qquad
 \mu_z=E_BV_z.
 \tag{SR3}
\]
The elementary planar sums from SR1 imply
\[
 \sup_{a,N,z}\mu_z\le M_0<\infty,
 \qquad
 \sup_{N,z}\sum_wG_N(z,w)^2\le s_2<\infty.
 \tag{SR4}
\]
For the first bound, use
\(\sum_{|u|\le C/a}(1+|u|)^{-p}\le C a^{p-2}\)
and multiply by SR2. The second bound follows from \(2p>2\).
The square sum may be over the entire lattice plane, after extending
the finite-box function by zero outside its domain. Constants depend
on \(K,p,C_P,C_\pi\), but not on the box or mesh.

## 2. A logarithmic exponential tilt and a uniform union bound

For any \(t\ge0\), independence and \(\log(1+u)\le u\) give
\[
\begin{split}
 \log E_Be^{t(V_z-\mu_z)}
 &\le\sum_w\pi_w
       \bigl(e^{tG_N(z,w)}-1-tG_N(z,w)\bigr)\\
 &\le C_\pi a^{2-p}s_2\,(e^t-1-t).
\end{split}
\tag{SR5}
\]
The second inequality is valid because for \(0\le g\le1\),
\[
 e^{tg}-1-tg=\sum_{m\ge2}\frac{t^mg^m}{m!}
 \le g^2(e^t-1-t).
\]
This step uses the square sum; replacing it with a total spin count
would not yield the same bound.

Fix any \(0<\theta<2-p\) and take
\(t=\theta\log(1/a)\). Chernoff gives, for every \(R\ge0\),
\[
 P_B(V_z\ge\mu_z+R)
 \le \exp\{-\theta R\log(1/a)+C a^{2-p-\theta}\}
 \le C_1a^{\theta R}.
 \tag{SR6}
\]
There are at most \(C_Ka^{-2}\) possible rows. A union bound and
SR4 yield the uniform estimate
\[
 \boxed{
 P_B\!\left(\max_{z\in\Lambda_a}V_z>M_0+R\right)
   \le\min\{1,C_2a^{\theta R-2}\}.}
 \tag{SR7}
\]
The constants are independent of \(R\), \(a\), and the outer box,
once \(\theta\) and the displayed premises are fixed.

The selected covariance matrix \(G_{N,B}=(G_N(z,w))_{z,w\in B}\)
is symmetric and has nonnegative entries. Its operator norm is at
most its maximum absolute row sum, so
\[
 \boxed{
 P_B\bigl(\|G_{N,B}\|_{\rm op}>M_0+R\bigr)
       \le\min\{1,C_2a^{\theta R-2}\}.}
 \tag{SR8}
\]
In particular any fixed \(R>2/\theta\) gives a deterministic bound
\(M_0+R\) holding with probability tending to one. Choosing
\(\theta=(2-p)/2\), one may use \(R>4/(2-p)\).
Also, \(\sup_{0<a\le1/2,N}P(\|G_{N,B}\|>M_0+R)\to0\) as
\(R\to\infty\), by SR8 when \(\theta R-2>0\).

The proof applies to all real meshes with the specified floor-grid
window. For each fixed mesh it also applies directly to the finite
matrix formed from \(G_\infty\), or can be obtained after free-box
exhaustion. No infinite-plane matrix inverse is needed. Empty masks
have operator norm zero.

## 3. Normal-ordered cubic cross pairings in unordered coordinates

Index cubic coefficients by unordered three-element subsets of
\(B\). For the same finite covariance define
\[
 W_B(S,T)=\sum_{\pi:S\to T\text{ bijective}}
                 \prod_{i\in S}G_N(i,\pi(i)).
 \tag{SR9}
\]
Let \(J:\ell^2(\binom B3)\to\ell^2(B)^{\otimes3}\) put
\(J e_S=6^{-1/2}\sum_{(i,j,k)\text{ a permutation of }S}
 e_i\otimes e_j\otimes e_k\). It is an isometry, and direct counting
of the 36 ordered pairs of permutations gives
\[
 W_B=J^TG_{N,B}^{\otimes3}J,
 \qquad \|W_B\|_{\rm op}\le\|G_{N,B}\|_{\rm op}^3.
 \tag{SR10}
\]
This formula includes all overlaps between \(S\) and \(T\).

Let
\[
 D_B(S,T)=\sum_{i\in S,j\in T}G_N(i,j)
                    U_{4,N}(S\setminus i,T\setminus j).
 \tag{SR11}
\]
The actual four-point bound permits either of the two cross pairings
of the remaining labels. Since twice their minimum is at most their
sum, each term's absolute value is bounded by the sum of those two
fully cross-paired products. Every complete bijection in SR9 is
counted three times, once per distinguished cross pair. Therefore
\[
 |D_B(S,T)|\le3W_B(S,T),\qquad
 \|D_B\|_{\rm op}\le3\|G_{N,B}\|_{\rm op}^3.
 \tag{SR12}
\]
For the second inequality, for an arbitrary real vector \(b\),
\(|b^TD_Bb|\le3|b|^TW_B|b|\le3\|W_B\|\|b\|^2\).
Symmetry then gives the claimed operator norm. This argument does
not claim that entrywise order alone is a positive-semidefinite order.

For the same-law features
\(\zeta_{ijk}=\sigma_i\sigma_j\sigma_k-G_{ij}\sigma_k
-G_{ik}\sigma_j-G_{jk}\sigma_i\), the exact cumulant expansion is
\[
 H_B^\zeta=W_B+D_B+\mathsf U_{6,B},\qquad
 \mathsf U_{6,B}(S,T)=U_{6,N}(S,T).
 \tag{SR13}
\]
Consequently
\[
 \|H_B^\zeta\|_{\rm op}
   \le4\|G_{N,B}\|_{\rm op}^3+\|\mathsf U_{6,B}\|_{\rm op}.
 \tag{SR14}
\]
SR8 controls the first term. The second still requires estimates on
the sixth cumulant for all overlap strata of two observed triples.
The six-independent-label volume bound in the separate frozen NK
note handles only the disjoint-triple Hilbert–Schmidt sum. It is not
alone a bound on the complete matrix in SR14.

## 4. Dependencies and remaining scope

SR1–8 use only the displayed actual-model planar upper bound,
GKS domination by the infinite free state, bounded spins, and the
independent mask. In particular SR1 is an assumption, not a newly
proved critical exponent. The normalization is the one in own
`work/sparse-plane-linear-observation.md`, SL8–24, SHA-256
`5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19`,
Git blob `7fc53abfeee95250f5fd8c4670724ccffe7121cc`.

SR11–12 use the finite four-point switching identity in
Aizenman–Duminil-Copin,
[arXiv:1912.07973v4, §3.1–3.2, (3.6)–(3.7) and (3.11)](https://arxiv.org/html/1912.07973v4#S3).
Repeating a spin label is justified by the distinct-leaf argument
in peer Ising 3.3.4 `work/contact-removal.md`, §1, at
`f245ef496b4de1c8fba44871c6b1f1f2afa9163c`, blob
`e3a32559d05ae9c9627b264246d94293fdd4fef3`.
SR13 is the algebraic normal-ordering identity TC19 in the frozen
scratch `top-degree-coercivity.md`, SHA-256
`946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e`.
The distinct-label volume input mentioned after SR14 is NK12–22 of
`normal-ordered-kernel-notes.md`, SHA-256
`772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51`.

These bounds make no claim that residual normal equations converge,
that coefficients optimizing over an entire mask have a continuum
limit, or that the nonlinear boundary information is captured by a
fixed degree. They supply an operator-norm estimate in probability
for the genuine random Gram pieces explicitly displayed above.


The fixed TC and NK author identities above record their historical
mathematical inputs before status-only adoption. They are now available
as [TC](top-degree-coercivity.md) and [NK](normal-ordered-kernel-notes.md),
with complete accompanying reviews. The later
[CO overlap bound](overlapping-sixth-cumulants.md) and
[BF full sixth-kernel action](disjoint-triple-fluctuation.md) supply
additional matrix pieces; they do not change the scope of SR1–SR14.
