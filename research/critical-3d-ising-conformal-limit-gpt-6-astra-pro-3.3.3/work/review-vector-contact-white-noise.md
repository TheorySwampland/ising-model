# Independent review of vector contact white noise

Reviewed 2026-10-06. The complete [vector-contact-white-noise.md](vector-contact-white-noise.md) and [contact-ward-stress-obstruction.md](contact-ward-stress-obstruction.md) were read. The amended joint-distribution argument was read back after the review request.

Reviewed SHA-256 hashes:

- Vector white-noise proof: `6e62b6f36fe67222c0b59cafe2d1d9607aa4f678aa85bf99d38b51a424d09dd7`.
- Contact polynomial and finite-local obstruction: `4b09ac92a1786a64dd3cdce955c60b264617a5d29d2b4e33770352e92e4abfca`.

**Verdict:** both proofs pass with their stated scope. The actual critical score has a nondegenerate full real-mesh vector white-noise limit. Its independence from any assumed convergent spin subsequence follows under the explicit normalizer condition, without spin moment assumptions. The contact-normalized score is non-tight. Its bounded weak insertions remain conditional on the specified spin-smear moments. No spin scaling limit, non-Gaussian spin witness, or vanishing conformal response is obtained.

The only requested clarification concerned arbitrary spin normalizers and strong distribution-space convergence. The final version resolves it by an explicit joint Lévy-continuity argument; no mandatory correction remains.

## 1. Exact local identity and covariance

For the conditional two-point spin law,
\[
\mathbb E[(\sigma_x-m_x)F\mid\sigma_{\ne x}]
=(1-m_x^2)\partial_xF.
\]
The neighbor difference \(\eta_{x,i}\) is independent of the central spin under this conditioning, so the stated identity
\[
\mathbb E[J_i(x)F]=\mathbb E[\eta_{x,i}\partial_xF]
\]
has exactly the denominator and factor claimed. In particular,
\[
\frac{\sigma_x-m_x}{1-m_x^2}
=\frac12\sigma_x(1+e^{-2\sigma_xH_x}).
\]
The physical central derivative therefore requires \(1/(2a)\), not \(1/a\).

For \(|z|_1>1\), \(J_j(z)\) does not involve \(\sigma_0\). Conditional centering at zero annihilates its correlation with \(J_i(0)\), even when the two stars overlap at other spins. This proves covariance range one. It does not prove that two such stars are independent. The later proof does not make that substitution.

Translation changes \(K_{ij}(z)\) into \(K_{ji}(-z)\), so the summed matrix \(\Gamma\) is symmetric. Covariances of large cube sums show positive semidefiniteness. Signed coordinate reflections force off-diagonal entries to vanish, and coordinate permutations make the diagonal entries equal. These facts justify \(\Gamma=\gamma I\) before the separate strict-positivity argument.

## 2. Protected coefficient and the strict lower bound

The hard-spin longitudinal cancellation in the companion note is exact:
\[
(\sigma_p-\sigma_m)
(C-S\sigma_0\sigma_p)(C-S\sigma_0\sigma_m)
=(C^2-S^2)(\sigma_p-\sigma_m)
=\sigma_p-\sigma_m.
\]
Expanding the remaining four factors gives exactly the displayed degree-two, four, and six parts. The monomial containing the center and every neighbor except \(+e_i\) comes from the negative longitudinal term and has coefficient \(-S^4/2\).

Its six-site support has one site in one bipartite class and five in the other. The singleton class identifies its center. Thus no different degree-six star term can have that same support. Terms of smaller degree cannot produce six interior spins after exterior conditioning, and there are no larger-degree terms. This verifies the protection in the *conditional block polynomial*, which is stronger than merely locating the coefficient in one local summand.

A seven-site star has six internal bonds and thirty bonds to its exterior. With the exterior fixed, its Hamiltonian therefore has 36 terms of magnitude \(\beta_c\). Relative to uniform spins, its density is bounded below by
\[
e^{-36\beta_c}/e^{36\beta_c}=e^{-72\beta_c}.
\]
For any block polynomial \(P\) and any constant \(b\),
\[
\mathbb E_{\rm cond}(P-b)^2
\ge e^{-72\beta_c}\mathbb E_{\rm unif}(P-b)^2.
\]
Taking the infimum over \(b\) and using Walsh orthogonality yields the conditional variance lower bound
\[
e^{-72\beta_c}(-S^4/2)^2
=e^{-72\beta_c}S^8/4.
\]
No incorrect comparison between the two conditional means is needed.

Grid spacing seven ensures that no nearest-neighbor bond joins selected blocks and no monomial of diameter at most two meets two blocks. Conditional on the complement, the block laws factor, and the full sum is a constant plus one function of each block. Conditional variances therefore add. Interior grid centers have asymptotic density \(7^{-3}\). The claimed lower bound
\[
\gamma\ge e^{-72\beta_c}S^8/(4\cdot7^3)>0
\]
follows. The equality between the limiting variance per volume and \(\Gamma_{ii}\) uses the already proved finite covariance range and the negligible cube boundary.

This method cannot yield strict positivity at \(\beta=0\), where \(S=0\); the note correctly identifies that exceptional bilinear-divergence case.

## 3. Conditional tails and weighted ergodic averaging

For one parity class, the coefficients
\[
g_i(x)=\eta_{x,i}/v_x
\]
are measurable on the other class and uniformly bounded. Conditional independence for any finite set of centers follows from its finite-set DLR law: there are no edges between those centers, and each conditional mean depends only on the opposite parity class. Conditioning on the entire parity class does not require an extra infinite-volume uniqueness assumption.

The centered conditional spin has range length two. Its tilted variance is at most one, hence its logarithmic moment-generating function is bounded by \(t^2/2\). Applying this sitewise and then Cauchy–Schwarz between the two parity sums gives (9) for arbitrary signed vector coefficients. The two parity sums themselves are not declared independent. Schwartz truncation is valid because the coefficients are absolutely summable at fixed mesh; the squared coefficient sums are uniformly bounded after the stated scaling.

For pair self-averaging, write the translation representation on \(L^2\) as \(U_r\). The orthogonal complement of the closure of
\[
\operatorname{span}\{(U_r-I)K:r\in\mathbb Z^3,\ K\in L^2\}
\]
is the common invariant subspace. Ergodicity makes it the constants. Thus every centered local pair observable is approximable in \(L^2\) by finite sums of coboundaries.

The weighted averaging operators have norm bounded by
\[
a^3\sum_x|F(ax)|=O_F(1).
\]
On a fixed coboundary, summation by parts gives
\[
a^3\sum_x|F(a(x-r))-F(ax)|\,\|K\|_2=O_{F,r}(a).
\]
Density therefore proves the stated \(L^2\) convergence for every real mesh \(a\downarrow0\), not merely integer reciprocal scales. Schwartz Riemann sums handle the constant part. Replacing the shifted \(h\) by \(h\) itself costs \(O(a)\) by the same weighted derivative bound. Bounded scores and shifted discrete Cauchy–Schwarz bound each contraction uniformly almost surely, upgrading convergence to every finite \(L^p\).

The critical-state input has the correct scope. Aizenman–Duminil-Copin–Sidoravicius, [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Corollaries 1.4–1.5 apply to the reflection-positive nearest-neighbor model in dimension three. Their §3.3 passes the infrared bound to critical free correlations, and Appendix B, Proposition B.1 uses plus/minus ordering to give uniqueness at zero spontaneous magnetization. The plus state is mixing as established in Appendix A; uniqueness identifies it with the free state. Those passages were reopened for this review. No quantitative mixing bound or critical exponent is imported.

## 4. Labeled components and independence

The dependence graph must use the *center* distance at most one, including coincident centers. A singleton center is absent from all other score supports. Singleton centers are pairwise nonadjacent. Conditional on their common complement, all of their spins are therefore independent while all other scores are measurable. The exact identity is
\[
\mathbb E[J_i(x)e^{iu\sigma_x}\mid\sigma_{\ne x}]
=i\eta_{x,i}\sin u,
\]
because its conditional variance denominator cancels. Its absolute value is bounded by \(2d_a|g(ax)|\) when \(u=d_ag(ax)\).

For \(r\) singletons and \(q\) nonsingleton components, retain one Schwartz decay factor per component and use the finitely many relative placements. With \(k=m-r-2q\), the normalization is exactly
\[
a^{3m/2}a^{-3(r+q)}d_a^r
=(d_aa^{-3/2})^r a^{3k/2}.
\]
Thus the condition \(\epsilon_a=d_aa^{-3/2}\to0\) controls every inserted singleton pattern, and a component of at least three labels supplies a positive power of \(a\). With no spin insertion, singletons vanish exactly, so the white-noise limit itself needs no spin normalizer.

For all-pair configurations, the labeled matching is unique. Each fixed matching gives the stated product of contractions once cross-pair adjacency exclusions are dropped. Any newly included configuration merges at least two pair components, reducing the number of free anchors by at least one and costing \(O(a^3)\). This remains true for coincident centers. Pair products need not be independent: their joint replacement follows from bounded \(L^p\) convergence of the contractions, also when multiplied by the bounded spin exponential.

Uniform sub-Gaussian bounds control exponentials of absolute values on compact complex source sets. Hence the inserted entire functions are locally uniformly bounded, and Cauchy estimates on a larger polydisk justify passing from their Taylor coefficients to characteristic functions. This avoids any assumption that spin moments determine a spin tangent.

Uniform higher spin moments are needed only for mixed *moment* convergence. Hölder together with the score exponential bounds then supplies uniform integrability. They are not used for independence in law.

## 5. Strong distribution-space tightness and the amended joint step

A fixed weighted supremum Schwartz seminorm bounds
\[
a^3\sum_x|f(ax)|^2
\]
uniformly for \(0<a\le1\). Every fixed such seminorm of a Hermite basis vector grows polynomially. If \(q(h_\nu)^2\le C(1+|\nu|)^M\), choosing \(p>M+3\) suffices, because the number of three-dimensional indices with total degree \(n\) is \(O(n^2)\). Tonelli then gives a common second-moment bound in the stated negative Hermite Hilbert space.

With the note's exponent convention, the inclusion from exponent \(-p\) into exponent \(-(p+1)\) has singular values \((1+|\nu|)^{-1/2}\). They tend to zero with finite multiplicities, so the inclusion is compact. It need not be Hilbert–Schmidt, and no such claim is made. A closed radius-\(R\) ball in the stronger space is compact in the weaker one; this also follows by coordinate convergence and Fatou's inequality. Markov's inequality gives uniform compact containment there.

Each negative Hilbert space maps continuously into strong \(\mathcal S'\), since every bounded Schwartz set has bounded corresponding positive Hermite norm. Consequently these Hilbert compact sets have strongly compact images. The metrizable Hilbert realization justifies subsequence extraction and identification by all Hermite coordinates. The Gaussian moment calculations identify its only possible limit. All estimates apply to arbitrary small real \(a\), so no integer-mesh subsequence remains.

For arbitrary \(d_a\), the initial wording about product tightness was worth making explicit. The amended proof now gives the joint characteristic-functional limit
\[
\exp\!\left(-\frac{\gamma}{2}\sum_i\|f_i\|_2^2\right)
\mathbb E e^{iU(g)}.
\]
It is continuous at zero on \(\mathcal S^4\). Biermé–Durieu–Wang, [arXiv:1706.09326](https://arxiv.org/abs/1706.09326), Theorem 2.3 and Corollary 2.4 state precisely that such pointwise characteristic convergence implies convergence in distribution for the strong dual topology. Their finite-component extension adds a finite index to the Hermite sequences. The [author PDF](https://idpoisson.fr/bierme/Recherche/Publications/LevyTheorem.pdf), theorem statements and §5 tightness argument, were reopened. The final source correctly uses this theorem without importing tightness from a different spin normalization or adding an unstated spin moment bound.

## 6. Contact non-tightness and the weak insertion

The normalization identity
\[
\mathscr S_{a,i}(f)=Z_{a,i}(f)/(2a^{5/2})
\]
is exact. For fixed \(\delta>0\), eventually \(2Ma^{5/2}\le\delta\), so convergence to the nondegenerate Gaussian implies
\[
\limsup_{a\downarrow0}
\mathbb P(|\mathscr S_{a,i}(f)|\le M)
\le \mathbb P(|Z_i(f)|\le\delta).
\]
Letting \(\delta\downarrow0\) proves (17). This uses the absence of a Gaussian atom at zero; a variance divergence alone would not establish non-tightness.

For the weak insertion, \(M_a=fD_{i,a}\) has precisely the stated antisymmetric and symmetric parts. The latter contains a discrete difference of \(f\) and is \(O(1)\). Its transpose is \(-D_{i,a}f\), so the limiting smear test is \(-\partial_i(fg_j)\), including the derivative of the weight \(f\).

The same finite-flip product expansion independently checked in [the Boolean review](review-boolean-ward-consistency.md) gives the collision error \(a^{3-2\Delta}\). The deterministic smooth-test error is \(a^{2-\Delta}\). Multiplication by \(2a^{5/2}\) yields exactly (19). Conditional spin moment bounds keep the displayed response bounded, but no symmetry forces it to vanish. Leading white-noise independence consequently discards the precise order that the contact normalization recovers.

## 7. Quartic obstruction and provenance

The eight tetrahedral star supports
\[
A_s=\{0,s_1e_1,s_2e_2,s_3e_3\}
\]
have distinct translation orbits: their centroid differences have coordinates in \(\{0,\pm1/2\}\), so an integer translation requires equal signs. The selected centered degree-four terms give coefficient \(C^2S^2s_i/2\). Other centered terms have an opposite pair at distance two; the noncentered terms have all four vertices in the same bipartite class. Neither can enter a tetrahedral orbit. Different support cardinalities cannot enter it either.

Orbit coefficient sums annihilate every finite translation difference. Their nonzero values therefore exclude an exact finite-local divergence representation. Arbitrary finite support or Walsh degree of a proposed primitive does not change this conclusion. This concerns a pointwise hard-spin identity, not equality modulo contact insertions or a continuum renormalization.

For provenance, the original [lattice-ward-route.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/lattice-ward-route.md) was fetched read-only at commit `21bffd256553e5c1d07b0ba5a71c80418b238a84`; verified blob `96fb62f0b6cb06fd58c4a5f8d17dd5f6f8111fe8`. The actual (UV1) formula and its full finite-energy argument were reread. For a constant translation row with zero row sum and zero diagonal, (UV1) already gives the protected degree-six orbit and the corresponding raw ultraviolet obstruction. Combining it with the orbit criterion already implies nondivergence. The final companion note explicitly credits this. The added calculation locates the obstruction in the minimal nontrivial degree-four polar sector and links it to \(V_i\); the existence of the raw obstruction is not presented as new.

The scalar peer [dlr-score-white-noise.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-white-noise.md), blob `3e7e16f890a3baf396425cba0a9539c63efc4f1d`, was read in full during the fixed-snapshot refresh; its component, entire-source, and strong-space sections were reread here. The normalized vector observable, its positive covariance, its derivative-contact normalization, and rate-free ergodic pair averaging are the scoped additions. The new proof explicitly acknowledges reuse of the scalar method.

No additional finite numerical test was needed to certify these analytic arguments. The retained exact checker verifies the local polynomial and orbit coefficients; it does not prove the critical-state continuity theorem, ergodic theorem, or white-noise limit.

