# Gaussianization of an arbitrarily long nested grid record

Research date: 2026-10-08 UTC. Unit **Ising 3.3.8**, batch 03.

## 1. Native statement and scope

Work in the prescribed critical free, zero-field, nearest-neighbor Ising state on
\(\mathbb Z^3\). For an integer \(r\ge1\), let
\[
 \Sigma_r=\{x:\text{some }x_k\in r\mathbb Z\},\qquad
 \mathcal F_r=\sigma(\sigma_x:x\in\Sigma_r),\qquad
 P_r=\mathbb E[\,\cdot\mid\mathcal F_r].                 \tag{NG1}
\]
In particular \(\mathcal F_1\) is the full spin sigma-field. Fix any finite
divisibility chain
\[
 1=r_0\mid r_1\mid\cdots\mid r_J=s,\qquad s\ge2.       \tag{NG2}
\]
The number of levels may grow with the observation scale. Repeated levels can
be removed or retained as zero increments. The grids in this note have the
same origin, so \(\mathcal F_{r_{i+1}}\subseteq\mathcal F_{r_i}\).

Let \(\mathcal H\) be a real separable Hilbert space, let deterministic
\(v_x\in\mathcal H\) satisfy \(\sum_x\|v_x\|<\infty\), and set
\[
 X=\sum_x v_x\sigma_x,\qquad
 a_C=\chi_s\sum_{x\in C}\|v_x\|^2,\quad
 A=\sum_Ca_C,\quad S=\sum_Ca_C^{3/2},                  \tag{NG3}
\]
where \(C=sz+\{1,\ldots,s-1\}^3\) ranges over the coarse cell interiors and
\(\chi_s=\sum_{|z|_\infty\le s}\mathbb E\sigma_0\sigma_z\).
The assumptions make \(A,S\) finite. The absolute summability assumption is
convenient and holds for all applications below; no ultraviolet completion is
being assumed.

There is a conditionally Gaussian reverse martingale \((G_i)_{i=0}^J\), given
\(\mathcal F_s\), with \(G_J=0\) and independent Gaussian innovations in its
forward order from coarse to fine, such that
\[
 \mathbb E[G_i\mid\mathcal F_s]=0,\qquad
 \mathbb E[G_i\otimes G_j\mid\mathcal F_s]
 =\operatorname{Cov}(P_{r_i}X,P_{r_j}X\mid\mathcal F_s).\tag{NG4}
\]
The convention for \(u\otimes v\) is the operator
\(h\mapsto u\langle v,h\rangle\); covariance equalities include all bilinear
forms. Thus the whole actual record has exactly the conditional first and
second moments of
\[
 \widehat X_i=P_sX+G_i,\qquad 0\le i\le J.             \tag{NG5}
\]

Equip \(E_J=\mathcal H^{J+1}\) with the maximum norm
\(\|z\|_{E_J}=\max_i\|z_i\|_{\mathcal H}\). For every bounded three times
continuously Fréchet differentiable \(F:E_J\to\mathbb R\) with bounded
derivatives,
\[
 \boxed{\quad
 \left|\mathbb E\!\left[
 F((P_{r_i}X)_{i=0}^J)-F((\widehat X_i)_{i=0}^J)
 \mid\mathcal F_s\right]\right|
 \le C\|D^3F\|_{\infty,E_J}\,S .\quad}                \tag{NG6}
\]
The absolute constant does not depend on \(J\), the chosen intermediate
divisors, the Hilbert dimension, or the revealed coarse grid. The derivative
norm is its trilinear operator norm for the **maximum norm**, not an
unmentioned Euclidean norm with a level-dependent comparison constant.
Multiplication by any \(\mathcal F_s\)-measurable \(|B|\le1\) and averaging
preserves the same bound. No positivity of the probe coefficients is required.

This is a theorem about one original spin state and its nested conditional
expectations. It does not assert independence of its actual innovations or
identify the law of the coarse predictor and Gaussian covariances.

## 2. Coarse-cell localization of the entire record

The nearest-neighbor DLR property makes the coarse interiors conditionally
independent given \(\mathcal F_s\). Each interior has its actual finite
ferromagnetic Ising law with the possibly signed field induced by the coarse
boundary. The batch-01 [grid proof](amplitude-mechanism.md), and Sections 2--3
of [the batch-02 cell theorem](cell-gaussianization.md), establish this
conditional product statement and the following moment bound:
\[
 Y_C=\sum_{x\in C}v_x\bigl(\sigma_x-P_s\sigma_x\bigr)
 \quad\Longrightarrow\quad
 \mathbb E[\|Y_C\|^p\mid\mathcal F_s]\le C_p a_C^{p/2}
 \quad(p\ge1).                                      \tag{NG7}
\]
For completeness the input is the arbitrary-real-field covariance bound of
Ding--Song--Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3),
combined with conditional FKG and ferromagnetic volume monotonicity:
\[
 0\le\operatorname{Cov}_{C,h}(\sigma_x,\sigma_y)
 \le G_C^{\mathrm f,0}(x,y)\le G(x-y),\qquad
 \sup_x\sum_{y\in C}\operatorname{Cov}_{C,h}(\sigma_x,\sigma_y)
 \le\chi_s.                                         \tag{NG8}
\]
Here \(h\) is every real signed field, including all source tilts used to obtain
(NG7). Schur's bound then gives directional subgaussian proxy
\(\chi_s\sum_{x\in C}v_x\otimes v_x\). The dimension-free Hilbert moment
argument is displayed in (CG12)--(CG16) of the cited cell theorem. This uses
the full pair-Ising input, not a generic association assertion.

Put \(X_C=\sum_{x\in C}v_x\sigma_x\). Given the coarse grid, the random
quantity \(P_{r_i}X_C\) is a function only of the fine grid spins
\(C\cap\Sigma_{r_i}\) and the fixed coarse boundary. Indeed every finer cell
meeting \(C\) lies inside \(C\), since \(r_i\mid s\). The conditional mean at
a non-fine-grid site is determined by that finer cell's boundary. Equivalently,
within the coarse conditional product law,
\[
 P_{r_i}X_C
 =\mathbb E[X_C\mid\mathcal F_s,
                  (\sigma_x)_{x\in C\cap\Sigma_{r_i}}].\tag{NG9}
\]
Spins in other coarse interiors give no further information once
\(\mathcal F_s\) is fixed. This proves the equality as a conditional
expectation, rather than relying just on a heuristic boundary picture.

Define the centered cell path and its descending-grid increments by
\[
 V_{C,i}=P_{r_i}X_C-P_sX_C,\qquad
 D_{C,i}=P_{r_i}X_C-P_{r_{i+1}}X_C \quad(i<J).        \tag{NG10}
\]
The whole paths \(V_C=(V_{C,i})_{i=0}^J\) are conditionally independent across
coarse cells. Reversing the index makes each path a Hilbert martingale,
starting at zero and ending at \(Y_C\). The tower property gives
\[
 \mathbb E[D_{C,i}\mid\mathcal F_{r_{i+1}}]=0,
 \qquad
 \mathbb E[D_{C,i}\otimes D_{C,j}\mid\mathcal F_s]=0
 \quad(i\ne j).                                    \tag{NG11}
\]
For \(i<j\), the second assertion follows because \(D_{C,j}\) is
\(\mathcal F_{r_{i+1}}\)-measurable; the reverse order follows by adjoints.

Conditional Hilbert Doob gives, with the usual scalar submartingale
\(\|V_{C,J-k}\|\),
\[
 \mathbb E[\|V_C\|_{E_J}^p\mid\mathcal F_s]
 \le\left(\frac p{p-1}\right)^p
       \mathbb E[\|Y_C\|^p\mid\mathcal F_s]
 \le C_p a_C^{p/2},\qquad p>1.                       \tag{NG12}
\]
There is no sum over levels in this estimate.

## 3. Independent Gaussian innovations and exact covariance

Let the finite-rank, measurable nonnegative operator
\[
 B_{C,i}=\mathbb E[D_{C,i}\otimes D_{C,i}\mid\mathcal F_s].\tag{NG13}
\]
Conditional on \(\mathcal F_s\), choose independent centered Hilbert Gaussian
vectors \(\xi_{C,i}\) of covariances \(B_{C,i}\), for every \(C,i<J\), also
independent of the original conditional spins. Each lies in the finite span
of the \(v_x\) in \(C\); an ordinary matrix square root therefore constructs
it measurably, without a choice of an infinite-dimensional standard Gaussian.
Set
\[
 W_{C,i}=\sum_{k=i}^{J-1}\xi_{C,k},\quad W_{C,J}=0,
 \qquad G_i=\sum_CW_{C,i}.                            \tag{NG14}
\]
Orthogonality (NG11) proves
\[
 \sum_{i=0}^{J-1}B_{C,i}
 =\mathbb E[Y_C\otimes Y_C\mid\mathcal F_s],\qquad
 \mathbb E[V_{C,i}\otimes V_{C,j}\mid\mathcal F_s]
 =\sum_{k\ge\max(i,j)}B_{C,k}.                       \tag{NG15}
\]
These are also the covariances of \(W_C\). Thus the linear and all bounded
bilinear moments of the two cell paths agree exactly, including cross-level
moments. The Gaussian endpoint has covariance trace at most \(a_C\), by
(NG8). Gaussian Hilbert moments and Doob give
\[
 \mathbb E[\|W_C\|_{E_J}^p\mid\mathcal F_s]
 \le C_pa_C^{p/2}\qquad(p>1),                        \tag{NG16}
\]
again uniformly in \(J\).

Since the spins on \(\Sigma_s\) are already observed,
\[
 (P_{r_i}X)_{i=0}^J=(P_sX)_{i=0}^J+\sum_C V_C.       \tag{NG17}
\]
The covariance equality (NG4) follows by conditional cell independence and
(NG15).

## 4. One replacement per coarse cell, rather than per level

Condition on \(\mathcal F_s\) and first retain finitely many coarse cells.
Replace each full \(V_C\) by \(W_C\) in the Banach space \(E_J\). The common
background is independent of the path being replaced. Taylor's formula gives
remainder at most
\(\|D^3F\|_{\infty,E_J}\|u\|_{E_J}^3/6\); its linear and quadratic
terms cancel by (NG15). Equations (NG12) and (NG16), at \(p=3\), therefore
give a single-cell error at most
\(C\|D^3F\|_{\infty,E_J}a_C^{3/2}\). Summing over coarse cells proves
(NG6) for the finite truncation. The space \(E_J\) need not itself be Hilbert:
the proof uses Banach Taylor expansion and the already proved maximum-norm
moments.

For countably many cells the same reverse-martingale argument applies to any
finite tail sum. Conditional independence and Doob at \(p=2\) give
\[
 \mathbb E\left[\max_i\left\|\sum_{C\in T}V_{C,i}\right\|^2
                \mid\mathcal F_s\right]
 \le4\sum_{C\in T}a_C,                              \tag{NG18}
\]
and the same estimate for \(W\). Both sums converge in conditional
\(L^2(E_J)\); the tail bound is also independent of the chain length.
Bounded continuity passes the replacement inequality to the limit. This
completes the proof of (NG6).

The construction is consistent under deleting intermediate levels: merge the
corresponding Gaussian innovations. By (NG15), the merged covariance is the
covariance of the merged actual increment. Thus a coarsened Gaussian record
has precisely the law constructed directly for that coarsened chain, given
the same coarse grid. This statement concerns deleting levels with the same
coarsest sigma-field; it does not identify conditional kernels when the
coarsest grid is changed.

## 5. Physical normalization and useful corollaries

For signed real Schwartz probes \(f_1,\ldots,f_m\), choose
\[
 v_x=\Gamma_L^{-1}(f_1(x/L),\ldots,f_m(x/L))\in\mathbb R^m,
 \qquad
 \Gamma_L^2=\mathbb E\left(\sum_x\sigma_x\psi(x/L)\right)^2,\tag{NG19}
\]
with the fixed positive reference from the original reduction. The previously
proved actual-state bounds give
\[
 A\le Cq_{L,s},\qquad \sup_Ca_C\le Cq_{L,s}(s/L)^3,
 \quad S\le C\varepsilon_{L,s},\qquad
 q_{L,s}=\frac{\chi_s}{\chi_{\lfloor L\rfloor}},\quad
 \varepsilon_{L,s}=q_{L,s}^{3/2}(s/L)^{3/2},           \tag{NG20}
\]
for every sufficiently large real \(L\) and \(s\le\lfloor L\rfloor\).
Consequently the entire nested record from the original field to any
sublinear coarse spacing \(s=o(L)\) is approximated by (NG5) with vanishing
\(C_b^3\) error, uniformly in all intermediate levels. The residual variance
need not tend to zero; every level's covariance is retained.

The same theorem applies to the whole-field Hilbert coefficients
\(v_x=\Gamma_L^{-1}\rho(x/L)\delta_{x/L}\in H^{-\nu}(\mathbb R^3)\),
\(\rho(u)=(1+|u|^2)^{-2}\), \(\nu>3/2\). Their norms are absolutely
summable for fixed \(L\), and (NG20) holds by (CG19)--(CG20). It also applies
to the coefficients in
\(\mathcal H=H^{K+1}(I;\mathbb R^m)\) from the already proved
[physical-scale path corollary](cell-scale-path-corollary.md). On its fixed
compact logarithmic interval, the same estimates have \(L\) replaced by
the interval anchor \(R\), and \(s\le\lfloor R\rfloor\). Thus one can
retain simultaneously a continuous physical-scale path and arbitrarily many
grid levels, in the maximum-over-levels Sobolev path norm. These are direct
applications of the displayed Hilbert theorem, not fresh source estimates.

For completeness, polynomially growing derivatives are also permitted.
Suppose \(A\le A_0\), \(\mathbb E\|X\|^p\le M_p\), and
\[
 |D^3F(z)[h,h,h]|
 \le C_F(1+\|z\|_{E_J}^p)\|h\|_{E_J}^3.             \tag{NG21}
\]
Then the annealed stable error is at most
\(C_{p,A_0,M_p}C_FS\), uniformly in \(J\). To prove this, each replacement
background minus the common \(P_sX\) is a reverse Hilbert martingale: it is
a sum of independent original cell martingales and Gaussian cell
martingales. Its terminal directional subgaussian proxy has trace at most
\(A\). The Hilbert moment lemma followed by Doob bounds its maximum norm
moments by constants depending only on \(p,A_0\). A single-cell Taylor
remainder is bounded by
\(C_F\|u\|^3(1+\|z\|^p+\|u\|^p)\); independence and (NG12), (NG16)
give \(Ca_C^{3/2}(1+\|P_sX\|^p)\). Conditional Jensen and the assumed
moment bound finish the argument. Higher moments give the truncation needed
for unbounded tests, and are available in the stated Ising applications.
In particular fixed mixed moments at any fixed number of levels obey the
same rate; the constants depend on their degree and probe seminorms, not on
how many other levels occur in the chain.

## 6. Remaining obstruction and provenance

The new step beyond separate-scale Gaussianization is replacement of the
**entire coarse-cell conditional expectation record**. Coarse-cell DLR,
tower localization, and Doob's maximum estimate avoid an artificial loss
proportional to the number of intermediate grids. The Gaussian innovations
are independent only conditional on the coarse grid. Their covariance
operators remain actual random functions of that grid.

The theorem neither forces a susceptibility plateau to collapse nor proves
that the coarse predictor or covariance record has a unique limit as the
physical observation scale changes. In particular it yields no fixed pure
power for \(\Gamma_L\), no Cauchy bound between original laws at \(L\) and
\(2L\), no non-Gaussian lower bound, and no conformal transformation law.
The original complete problem remains open. Treating the Gaussian
innovations as unconditionally independent, or treating bounded total
innovation variance as summable physical-scale drift, would be invalid.

The inputs are the source-audited original-grid and cell lemmas cited above;
the new proof is (NG9)--(NG18). A separate root-owned exact nine-site
pair-Ising calibration checks the conditional hierarchy algebra, including
cross-innovation orthogonality and covariance telescoping. It is a finite
identity check, not numerical evidence for an infinite-volume critical
asymptotic. No new broad scan was run. Spatial whitening and further
innovation-kernel consequences are reserved for the independent root branch.
