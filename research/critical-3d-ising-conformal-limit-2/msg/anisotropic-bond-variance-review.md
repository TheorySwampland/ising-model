# Review of anisotropic bond variance

Date: 2026-10-07. The complete [main proof](anisotropic-bond-variance.md), equations (1)–(32), passes independent reconstruction. The covariance bound holds for arbitrary finite real coefficient arrays in the actual infinite critical free state. Its thermal consequence identifies the three directional energy limits and gives a vanishing total-variation bound for small trace-free thermal perturbations under the stated additional upper envelope. No Gaussian premise is used.

## State and reflection

Cubic symmetry makes each \(d_{ij}(x)=B_i(x)-B_j(x)\) mean zero. Translation invariance is used only in the specified infinite state; the proof does not assign it to a finite free box.

For \(q(x)=x_i-x_j\), the affine map \(\vartheta_cx=\rho_{ij}x+c(e_i-e_j)\) is an integer-lattice involution fixing every site of \(q=c\). A nearest-neighbor step changes \(q\) by at most one, so no edge directly connects the two strict sides. Finite free domains invariant under this reflection give reflection positivity by conditioning on the fixed plane. Such domains exhaust the lattice; keeping each local observable fixed passes the inequality to the prescribed free state. This needs no infinite-half-space conditional independence theorem.

The forward vectors \(e_i,e_j\) are exchanged by the reflection, giving exactly
\[
\vartheta_c d_{ij}(x)=-d_{ij}(\vartheta_cx).
\]
The three possible support levels are \(q(x)-1,q(x),q(x)+1\). Their inclusion is essential when selecting the first lag at which strict-half support is available.

## Parity and matrix order

Write \(v=e_i-e_j\) and \(H=\{q=0\}\). Every lattice point has a unique representation \(r+nv+z\), with \(z\in H\), \(n\in\mathbb Z\), and \(r=0\) or \(e_i\), according to the parity of \(q(x)\). For a common finite tangential set \(T\), let \(X_n=(d_{ij}(r+nv+z))_{z\in T}\).

Reflection in \(q=q(r)\) maps \(X_n\) to \(-X_{-n}\) with exactly the same tangential indices. In particular, for \(r=e_i\), the affine translation cancels \(\rho_{ij}e_i-e_i=-v\). Reflection invariance therefore gives \(C_n=C_{-n}\), while stationarity gives \(C_{-n}=C_n^{\mathsf T}\). Thus every lag matrix is genuinely symmetric. A statement about only its symmetric part would have been insufficient for different slice profiles.

The covariance of \(X_0\pm X_1\) yields \(-C_0\preceq C_1\preceq C_0\). At lag \(n\ge2\), the midpoint plane is \(q=q(r)+n\). All endpoints of bonds in \(X_n\) lie strictly above it because \(q(r)+2n-1>q(r)+n\). Reflection sends \(X_n\) to \(-X_0\), so reflection positivity for every real coefficient vector gives
\[
C_n\preceq0\qquad(n\ge2).
\]
This proves the full matrix order needed later. No sign is assumed for the exceptional lag \(1\).

## Fourier bound with varying profiles

Put \(A_n=-C_n\succeq0\) for \(n\ge2\). Positivity of the covariance of the average of \(L\) consecutive vectors gives the main proof's Fejér-weighted inequality. Dropping all positive \(A_n\) terms beyond a fixed partial sum, then taking \(L\to\infty\), proves
\[
\sum_{n=2}^N A_n\preceq\tfrac12C_0+C_1\preceq\tfrac32C_0.
\]
Since \(T\) is finite, the bounded sum of traces implies \(\sum_{n\ge2}\|A_n\|<\infty\). This is a proved convergence statement. No operator-norm summability is assumed, and the trace introduces no dimension factor into the matrix inequality.

The resulting continuous Fourier matrix \(\mathcal C(t)\) is positive because its Fejér sums are covariances of finite complex oscillatory sums. The same partial-sum bound gives
\[
\begin{aligned}
\mathcal C(t)
&\preceq C_0+2C_1\cos t+2\sum_{n\ge2}A_n\\
&\preceq2C_0+2(1+\cos t)C_1
\preceq6C_0.
\end{aligned}
\]
The nonnegativity of \(1+\cos t\) justifies the last use of \(C_1\preceq C_0\).

For an arbitrary finite sequence of different vectors \(h_n\), matrix Parseval applied to \(H(t)=\sum_ne^{int}h_n\) now gives
\[
\operatorname{Var}\Big(\sum_nh_n^{\mathsf T}X_n\Big)
\le6\sum_nh_n^{\mathsf T}C_0h_n.
\]
Real symmetric matrix order extends to the complex vectors \(H(t)\). Choosing \(T\) as the union of the finitely many tangential projections accommodates every original coefficient array. No common profile is required. A \(C_0\)-null vector causes no division: ordinary covariance Cauchy–Schwarz kills its covariance with every layer.

The two parity classes need not be independent. The inequality \(\operatorname{Var}(U+V)\le2\operatorname{Var}U+2\operatorname{Var}V\) gives precisely the factor \(12\) in (16). A separate reader independently reconstructed this entire matrix argument, including its dependence on the finite tangential space.

## Second slicing and line covariance

The identity \(d_{12}=d_{10}-d_{20}\) holds at each anchor. After the first slicing in \(x_1-x_2=c\), variance subadditivity costs a factor two. The global slicing inequality can then be applied to each \(d_{10}\) or \(d_{20}\) term with coefficients supported on that first plane. It does not require invariance of those restricted coefficients under the second reflection.

The intersections
\[
\{x_1-x_2=c,\ x_1-x_0=b\},
\qquad
\{x_1-x_2=c,\ x_2-x_0=b\}
\]
are integer lines parallel to \((1,1,1)\). Each of the two families partitions the coefficient array. Thus the first two stages give \(12\cdot2\cdot12=288\), followed by two line families.

The actual bound \(G_c(z)\le C/(1+|z|)\) was checked at its primary source: [Aizenman–Duminil-Copin, Proposition 5.1, equation (5.4), and Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4). Fixing the lower susceptibility scale at one gives \(\chi_R\le CR^2\); averaging the MMS comparison over a radius comparable to \(|z|\) gives the displayed pointwise bound. The theorem includes the critical point in dimension three.

GKS makes each bond-bond covariance nonnegative, and Lebowitz bounds it by the two cross pairings. Expanding two directional differences produces four such covariances. On a body-diagonal line, every endpoint separation differs from the center separation by a bounded amount, so the absolute covariance is at most \(C(1+|k-\ell|)^{-2}\). Finitely many short separations, including shared vertices, are absorbed into the constant.

Translation invariance and the ordinary discrete Schur bound therefore give the same finite \(M_{\rm line}\) for every line. Applying it to both line families proves
\[
\operatorname{Var}D_{ij}(h)\le576M_{\rm line}\sum_xh_x^2.
\]
This estimate permits signed \(h\) and arbitrary finite geometry. It uses the ordinary covariance form throughout.

## Reflected norm and midpoint profile

For the stated positive-half support, ordinary Cauchy–Schwarz and reflection invariance bound the positive reflected norm by the ordinary variance. This proves (23) without moving the observable or changing its reflection plane. Bounded coefficients on \(O(a^{-3})\) sites give the asserted \(Ca^{-3}\) upper bound.

For the midpoint profile in (24), the mean-value theorem gives \(O(a)\) remainder coefficients on \(O(a^{-3})\) sites. The absolute bond-covariance row sum over diameter \(O(a^{-1})\) is \(O(a^{-1})\). Therefore the remainder variance is \(O(a^2a^{-3}a^{-1})=O(a^{-2})\), and variance subadditivity gives \(O(a^{-3})\) for the whole observable. The midpoint observable need not have zero mean; the proof correctly uses its centered version for the reflected norm. Compact support at a positive physical distance retains strict positive-half support for sufficiently small \(a\).

## Thermal consequence

The cell coefficients and critical centering agree with [the inherited energy theorem](native-energy-independence.md#cell-energy-field-and-schwartz-scope). The relevant cell definition, covariance tightness argument, weighted exponential bound, and summable-interaction Gibbs identification in that theorem were read for this audit.

Cell Jensen gives \(\sum_x\overline g_N(x)^2\le N^3\|g\|_2^2\). A common finite anchor cutoff, the new variance inequality, and convergence of the coefficient tails in \(\ell^2\) justify removal of the cutoff. The resulting \(L^2\) limit agrees with the absolutely convergent Schwartz series. Equal directional means then give exactly
\[
E|\mathcal E_{N,i}(g)-\mathcal E_{N,j}(g)|^2
\le C N^{2p-3}\|g\|_2^2.
\]
For \(1<p<3/2\) this vanishes without any Gaussian premise or additional two-point power hypothesis; \(p\) here only specifies \(\chi_N=N^{3-p}\).

The stronger upper envelope with exponent \(p\) is used separately for the inherited joint energy tightness and exponential integrability. Under it, testing the preceding difference on a countable determining family makes all three directional coordinates agree almost surely in every joint field limit. It does not make their common scalar field zero or independent of the spin field.

For pointwise trace-free Schwartz profiles, common cell averaging preserves their sum zero exactly. Hence \(Y_N\) in (29) is a sum of two directional differences, is centered, and has squared \(L^2\) norm \(O(N^{2p-3})\). The inherited signed weighted estimate supplies \(E e^{\eta|Y_N|}\le C\). Choosing \(2|\lambda|<\eta\) gives uniform integrability and the normalized likelihood convergence in (30). For a fixed larger \(L^q\) requirement, a smaller parameter neighborhood supplies the necessary margin.

At each fixed \(N\), summability of the interaction change identifies the actual free-exhaustion law with this density. Bounded cell coefficients and \(\chi_N\to\infty\) make all couplings eventually nonnegative. Finally, with \(Z_N=E e^{\lambda Y_N}\ge1\),
\[
\begin{aligned}
\|L_{N,\lambda}\mu_c-\mu_c\|_{\rm TV}
&=\frac{E|e^{\lambda Y_N}-Z_N|}{2Z_N}\\
&\le E|e^{\lambda Y_N}-1|\\
&\le|\lambda|\|Y_N\|_2
       (E e^{2|\lambda||Y_N|})^{1/2}
\le C_{\lambda,\mathbf g}N^{p-3/2}.
\end{aligned}
\]
This checks the normalization, factor, and rate in (32). It is full microscopic total variation, not only convergence of smeared observables. The upper-envelope and small-fixed-parameter hypotheses remain essential to the exponential control used here.

## Scope and verification

The new theorem improves the available upper bound for this signed physical source to volume order. Its thermal corollary excludes a distinct directional energy component at the stated normalization and proves the indicated trace-free perturbations vanish in total variation. Neither conclusion assumes Gaussian scaling.

The \(Ca^{-3}\) reflected upper bound still diverges. It proves neither divergence nor a uniform bound for the actual separated norm, and supplies no nonzero mixed response or lower bound on the certificate ratio. The covariance slicing order has not been transferred to an OS form with an additional time reflection.

All steps above were checked analytically. A separate reader independently checked the full matrix lemma and the complete thermal appendix, including the relevant inherited exponential and Gibbs-density proofs; both checks passed. No numerical checker or peer edit was used. This review is complete and frozen.
