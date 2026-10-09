# Independent review of the Gaussian-cluster construction and radial pinning path

2026-10-09 UTC. Unit **Ising 3.3.7**, batch006. Reviewer: **cubic_amplitude006**. Author of the reviewed construction: **gaussian_cluster006**. Root proposed and co-developed GC35 and is explicitly not counted as its independent reviewer. The reviewer had no role in developing GC35 or the other GC propositions.

## 1. Verdict and bound artifacts

**PASS after one localized event-scope correction in the proof of GC20.** The complete mathematics, GC1–GC44 and the unnumbered statements of Sections 1–11, was read and checked. This includes the full Gaussian sign-field limit, all Schwartz mixed moments, strong distribution topology, reflection positivity and Möbius covariance; the countable fair-color partition construction and rank-tail statement; the actual finite-conditioning violation of nearest-neighbor Ising DLR; the radial insertion, response scaling, and original-coupling hard endpoint; the first hard-pinning correction and the recorded failed monotonicity candidate.

The corrected final mathematics and all supporting files were independently read and identified:

| Artifact | Bytes | SHA256 |
|---|---:|---|
| [Mathematics](../work/gaussian-cluster.md) | 47,436 | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 |
| [Exact checker](../check/gaussian_cluster.py) | 11,896 | 2239f3e22d058bf8529d134fb82c98c9ab5b6251257fb7773fe87ad63e6c4252 |
| [Stored checker output](../check/gaussian_cluster.json) | 1,301 | c3d949303c69273ca4b2a70ba1ab05d35ec309d71f169fe3de4ed8d6ae041716 |
| [Author handoff and revision record](gaussian-cluster.md) | 16,661 | be81e000e4b184af0a1ff673c0ccf85b0de7a7df80e596f7cca88babe1d57797 |

Their Git blob identities are, in the same order:

- 9756028b25144353a5d0fc1c2e0da6c6c36039cc
- f8a2fb1bdb8377ccc384bbdedb0a65847d1be354
- b477bcc3c93e4ae4cf1836e6fd2650a6fd840cab
- 22114ecd72917180bd3e4ea1c2c3f83a7ee32cd6

These identities were computed from file bytes, without Git mutations. The reviewer did not alter the author's proof, checker, or handoff. Both checker files were reviewed statically in full; no checker was rerun.

This PASS does **not** establish the original non-Gaussian critical conformal limit. The auxiliary sign model is explicitly different from nearest-neighbor Ising, while the original-coupling return theorem is a fixed-cylinder endpoint result. The scale-dependent signed response needed to connect those endpoints remains open.

## 2. Exact correction trail

The original manuscript had 47,358 bytes, SHA256
381f0240630682501f17e042ea15873a19ec743f90c39c084c8e3d7e4ccbb30a,
Git blob 9a54ac87ec91c4e7dee91004b9eb87d4607a5f64. The original handoff had 13,574 bytes, SHA256
543bc40568f028f9e33255784200756b373648e624737b85b1356a3b455a7fea.

In GC20, a sentence bounded the probability that a leading cluster contribution is at most \(2t\) by a small-ball probability for the full probe and a remainder probability. That assertion requires intersection with the event that all selected cluster colors are plus. Without that intersection it would also include negative leading contributions. The reviewer identified this issue, and root independently agreed with the same event restriction.

The author replaced exactly that paragraph. The corrected proof writes \(Y_i=L_i+T_i\), lets \(A\) be the all-plus event, notes \(L_i\ge0\) on \(A\), and states
\[
 P(A\cap\{L_i\le2t\})
 \le P(|Y_i|\le3t)+P(|T_i|>t),
\]
followed by
\[
 P(Y_i>0\ \hbox{for every }i)
 \ge 2^{-m}-\sum_iP(|Y_i|\le3t)-2\sum_iP(|T_i|>t).
\]
Both inequalities are valid. They preserve the claimed fixed-rank conclusion.

The final handoff preserves the exact old and replacement passages. The reviewer independently replaced the new passage by the old one in memory, checked that the replacement occurred exactly once, and recovered both the original 47,358-byte size and the original SHA256. Thus the rest of the complete mathematical freeze is byte-identical. The checker identities are also unchanged. No numerical rerun was warranted by this event-scope repair.

## 3. Sources, read scope, and dependency boundaries

The complete ENTRY.md, input/problem.md, and input/README.md had been read before this review assignment. The original target, its precise state and normalization, and its full real-mesh, moment, OS, and Möbius requirements remain the standard against which scope is assessed.

### Fresh primary-source verification

**Lupu–Werner, arXiv:1511.05524.** The complete six-page text was read. The adopted part is the finite Gaussian radius/sign/Ising/FK dictionary. It is independently rederived in GC1–GC2 from the density. No loop-soup theorem, continuum cluster theorem, uniqueness of a partition representation, or infinite-volume random-coupling FK DLR result is adopted. The explicit density and edge construction, rather than an informal description of coloring, are the relevant source input.

**Biermé–Durieu–Wang, arXiv:1706.09326.** The strong and weak topology definitions, generalized-field definition, Theorem 2.3, the Hermite/sequence-space identifications, Proposition 3.8 and its proof, and the complete Section 5 through Lemma 5.3 were read. The review also followed the tightness dependencies in Lemma 4.2 and the appendix. The cited theorem is indeed a probability-law convergence statement for the strong topology, and the Borel identification has the required scope. The source is not being used merely as a citation to a finite-dimensional convergence theorem.

For additional verification, Section 6 of this review gives a complete direct Hilbert-space tightness argument using GC11. It avoids needing a general nonmetrizable-space tightness argument in this application. This argument, including its measurable reconstruction and exact exponents, also received a separate focused check from cluster_spatial006; that focused check is not represented as a second complete review of the GC manuscript.

**Fortuin–Kasteleyn–Ginibre, CMP 22 (1971), Proposition 1.** The finite distributive-lattice lemma and complete proof on printed pages 91–93 were read, including the page images where the text extraction obscured lattice notation. The continuous Gaussian use in Section 6 of the manuscript is justified by its rectangular finite-grid passage. It does not assume that arbitrary conditioning preserves positive association.

Primary URLs:

- https://arxiv.org/pdf/1511.05524
- https://arxiv.org/pdf/1706.09326
- https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf

The retrieval records available in this review session include turn195view0 for the complete Lupu–Werner text; turn198view0–turn198view1, turn199view0, turn200view0, turn201view0–turn201view2, and turn205view0 for the specified BDW material; and turn199view1, turn200view1, and page images turn202view0–turn202view2 for FKG. These identifiers are retrieval provenance, not repository dependencies. Root must independently open any source before using a web citation from this session in a final answer.

### Inherited and non-adopted material

The opening through IF3 and its complete proof in [information-flow.md](../work/information-flow.md) was read. The exact local file identity is 12,473 bytes, SHA256
6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae.
For GC35 the required inherited input is only
\[
 \sum_{x\in K}\langle\sigma_x\rangle_{\Lambda_R}^{+}\longrightarrow0
 \quad\text{for each fixed finite }K
\]
at the prescribed three-dimensional nearest-neighbor critical point. Its primary provenance is the already approved Aizenman–Duminil-Copin–Sidoravicius critical-continuity result, arXiv:1311.1937. This review matched the precise statement and its use; it does not claim a fresh independent rereading of that entire primary proof. GC35 does not use the Ding–Song–Sun signed-background-field theorem from the larger IF argument, and it needs no rate of critical magnetization decay.

The Lodhia–Sheffield–Sun–Watson paper in the author's bibliography supplies terminology only. No theorem from that paper is needed for the discrete fractional construction or the continuum scaling proof. The fair-color cone argument is given in full in the manuscript and checked below, so no unverified peer conclusion is substituted for that proof. Peer messages concerning other units' cluster tails or exponent statements are not mathematical premises of this review.

## 4. Finite Gaussian signs and the fractional lattice model

### GC1–GC5: conditional kernels and moment majorants

For finite positive-definite \(Q=D-J\), \(J_{xy}\ge0\), the substitution \(\phi_x=\sigma_xr_x\), \(r_x>0\), gives the conditional sign kernel at couplings \(J_{xy}r_xr_y\). Diagonal terms do not depend on signs. At \(r=1\) this is exactly the Ising kernel at \(J\); the statement is an identity between continuous conditional kernels and does not condition probabilistically on a positive-probability radius event.

The finite FK construction is exact: for an edge of strength \(K\ge0\),
\[
 e^{K\sigma_x\sigma_y}
 =e^K\big[(1-p)+p\,\mathbf1_{\{\sigma_x=\sigma_y\}}\big],
 \qquad p=1-e^{-2K}.
\]
Expanding over edges and then coloring each connected block by a fair sign proves the asserted joint construction.

The current moment comparison has the correct parity and diagonal factors, including repeated physical labels. After scaling the \(x\)-th Gaussian coordinate by \(\sqrt{d_x}\), write \(a_j=E|Z|^j\) for a standard normal \(Z\). In each positive edge-current term the same condition \(m_x+n_x\) even occurs in both the sign moment and the ordinary Gaussian moment. The sign term contains \(a_{m_x}\), and the latter contains \(a_{m_x+n_x}\).

If \(n_x\) is even, the recurrence \(a_{j+2}=(j+1)a_j\) proves the needed comparison. If \(n_x\) is odd, parity forces \(m_x\) odd and at least one; log-convexity and \(a_2/a_1>1\) give \(a_{m_x+1}\ge a_{m_x}\), after which the even recurrence applies. Thus the termwise comparison is valid. Gaussian positive-definiteness gives absolute integrability of the original expansion with the required polynomial factors. Returning to the unscaled coordinates gives exactly the factors \(\prod_xd_x^{n_x/2}\) in GC3.

For a signed source, the proof first takes absolute coefficient values before applying the comparison and Wick's formula. Hence GC4–GC5 give a Gaussian moment/exponential majorant based on \(\sum |b_x||b_y|G(x,y)\). They do not assert an actual-variance-normalized Lebowitz or Lee–Yang bound for the annealed sign law. This distinction is maintained later.

### GC6–GC11: positivity, construction, and spatial bounds

For \(s=3/2-\Delta\in(1/2,1)\), the Bernstein integral for \(q^s\) has negative off-diagonal Fourier coefficients and positive jump strengths at every nonzero displacement. Their total is finite: the small-time factor \(1-p_t(0)\) is \(O(t)\), while the large-time integrability follows from \(s>0\). The diagonal equals the sum of jump strengths.

Every finite principal precision is positive definite by its Fourier quadratic form. The killed-walk Neumann expansion of its inverse has nonnegative terms and increases along containing volumes to the full Green kernel with multiplier \(q^{-s}\). Integrability of \(q^{-s}\) in dimension three supplies transience and finite one-site variance. This constructs the required stationary Gaussian field.

The dyadic Fourier proof of GC9 is valid. A shell of radius \(2^{-j}\) contributes \(O(2^{-j(3-2s)})\), while repeated integration by parts supplies an additional \((2^{-j}|z|)^{-M}\). Splitting at the reciprocal distance and choosing \(M>3-2s\) gives the claimed \(O((1+|z|)^{-2\Delta})\) bound. No sharp heat-kernel asymptotic is needed.

The envelope convolution GC10 and the annular summation GC11 are uniform for every real \(0<a\le1\), with the displayed Schwartz seminorm. In particular the constant in GC11 is uniform in both \(a\) and \(f\) after that seminorm is included. This is enough for the moment and topology passages; it is stronger than separate source-by-source boundedness.

## 5. Gaussian projection, normalization, and all moments

The regression coefficient is
\[
 A_s=E[\phi_x\operatorname{sign}\phi_x]/G_s(0)
 =\sqrt{2/(\pi G_s(0))}.
\]
Thus \(\zeta_x=\operatorname{sign}\phi_x-A_s\phi_x\) is orthogonal to every linear Gaussian coordinate. The two-variable Gaussian angular formula gives
\[
 E\zeta_0\zeta_z=\frac2\pi(\arcsin\rho_z-\rho_z).
\]
The quotient by \(\rho_z^3\) stays bounded on \([0,1]\), including both endpoints. Since \(6\Delta>3\), its lattice covariance is summable. Young's inequality therefore gives GC17, with squared error \(O(a^{3-2\Delta})\). This argument uses the actual sign field, not a hypothetical Gaussian cluster scaling limit.

The Poisson normalization in GC15 was checked explicitly. The nonzero aliases are uniformly \(O_M(a^M)\) before the common factor \(a^{-3}\). Their quadratic covariance contribution is \(O(a^{2M-2\Delta})\), and the mixed contribution vanishes by Cauchy–Schwarz. On the rescaled main torus,
\[
 a^{2s}q(ap)^{-s}\le C|p|^{-2s},
\]
which is locally integrable at zero and integrable after multiplication by Schwartz Fourier factors at infinity. Thus dominated convergence applies along every positive real mesh.

Fourier inversion of the heat-kernel integral gives the exact Riesz coefficient
\[
 c_s^{\mathrm R}
 =\frac{\Gamma(\Delta)}{4^s\pi^{3/2}\Gamma(s)}.
\]
Consequently \(c_\Delta=(A_s^2c_s^{\mathrm R})^{-1/2}\) yields the two-point normalization in GC14. There is no missing Fourier factor or implicit mesh-dependent normalization.

All fixed-mesh sums are legitimate: sign sums converge absolutely, and Gaussian and remainder sums converge in each finite \(L^p\) by their \(\ell^1\) coefficients. Uniform higher moments follow from GC4/GC11 and Gaussianity. Interpolating the \(L^2\) remainder convergence with a higher fixed \(L^q\) bound gives convergence in every finite \(L^p\). Multilinear Hölder then proves every finite Schwartz mixed-moment limit. This is a moment argument, not merely uniform integrability of fourth moments.

## 6. Complete direct check of the strong distribution topology

The manuscript's BDW application has the correct theorem, topology, Borel sigma field, and continuous limiting characteristic functional. A direct compactness proof is also available from its own bounds. It is recorded here to make the strong-topology conclusion fully reviewable in this specific model.

Let \(Y_a\) denote the normalized sign field of GC13 and set
\[
 H=1-\Delta_{\mathbb R^3}+|x|^2,\qquad
 Hh_n=\lambda_nh_n,\qquad
 \lambda_n=2|n|+4,\quad n\in\mathbb N^3,
\]
for the real orthonormal Hermite basis. Write
\[
 P_4(f)=\sup_x(1+|x|)^4|f(x)|.
\]
The three-dimensional Sobolev inequality applied to \(Wf\), \(W=(1+|x|^2)^2\), gives
\[
 P_4(f)\le C\sum_{|\alpha|\le2}\|\partial^\alpha(Wf)\|_2
 \le C\|H^3f\|_2.
 \tag{GCR1}
\]
For completeness, the second inequality follows by the Leibniz rule: each resulting monomial has the form \(x^\gamma\partial^\delta f\) with total degree at most six. Express each coordinate and derivative through creation and annihilation operators. A word of length \(\ell\le6\) sends \(h_n\) to a fixed index shift, with coefficient at most \(C_\ell\lambda_n^{\ell/2}\). The index shift is injective on its nonzero outputs, so Parseval bounds its norm by \(C_\ell\|H^{\ell/2}f\|_2\), and then by \(C\|H^3f\|_2\). This proves GCR1 without an unstated derivative loss.

GC11 and GC4 at second order now give
\[
 E|Y_a(h_n)|^2\le C\lambda_n^6,
 \qquad 0<a\le1.
\]
Define the Hilbert norms on Hermite coefficient sequences by
\[
 \|u\|_{-q}^2
 =\sum_n\lambda_n^{-2q}|u(h_n)|^2.
\]
Tonelli yields
\[
 \sup_{0<a\le1}E\|Y_a\|_{-5}^2
 \le C\sum_n\lambda_n^{-4}<\infty.
 \tag{GCR2}
\]
Indeed, the number of indices with \(|n|=m\) is \((m+1)(m+2)/2\), so the final sum has a summable \(m^{-2}\) tail. The choice \(q=5\) is sufficient; the condition from this estimate is \(q>9/2\).

There is a measurable Hilbert-valued random variable behind GCR2. For each fixed \(a\), the finite Hermite reconstructions are measurable and converge almost surely in \(H_{-5}\) by GCR2. Set their limit to zero on the null exceptional set. Because the original sign field is samplewise tempered and Hermite expansions converge in Schwartz space, the reconstruction agrees with the original random distribution. No common full-measure event for uncountably many meshes is required.

For \(R>0\), the ball
\[
 K_R=\{u:\|u\|_{-5}\le R\}
\]
is compact when considered inside \(H_{-6}\). Its Hermite tail obeys
\[
 \|(I-P_M)u\|_{-6}^2
 \le \left(\min_{|n|>M}\lambda_n\right)^{-2}R^2,
\]
uniformly on the ball, while each finite projection is bounded. The ball is also closed in \(H_{-6}\), by coordinatewise convergence and lower semicontinuity of the positive partial sums defining \(\|\cdot\|_{-5}^2\). Thus finite-dimensional total boundedness plus the uniform tail proves compactness. Markov's inequality gives
\[
 \sup_a P(Y_a\notin K_R)\le C/R^2.
\]

Apply Prokhorov in the separable Hilbert space \(H_{-6}\). Every real-mesh sequence tending to zero has subsequential limits there. The already established finite-dimensional Gaussian limits identify every finite collection of continuous Hermite coordinates of each such limit. These countably many coordinates generate the Hilbert Borel sigma field, so all subsequential limits have the same law. This proves convergence of the entire real parameter family in \(H_{-6}\), and also constructs the Gaussian Hilbert-space law if it had previously been specified only by its cylindrical Gaussian marginals.

Finally, the inclusion \(H_{-6}\to\mathcal S'_\beta\) is continuous for the strong topology. For every bounded subset \(B\) of Schwartz space,
\[
 \sup_{f\in B}|u(f)|
 \le \|u\|_{-6}\sup_{f\in B}\|H^6f\|_2,
\]
and the last factor is finite. The continuous mapping argument therefore gives the claimed strong-\(\mathcal S'\) probability-law convergence. No Prokhorov assertion on a nonmetrizable space is needed.

The focused independent check by cluster_spatial006 confirmed GCR1–GCR2, the almost-sure measurable reconstruction, the compact-ball estimate, the Borel-coordinate uniqueness argument, and the final strong-topology inclusion. The complete GC review remains the responsibility of cubic_amplitude006.

## 7. Reflection positivity, OS properties, and Möbius covariance

The positive resolvent mixture GC18 has exactly the allowed range \(0<s<1\), which includes all of GC-A. At fixed tangential momentum, the reflected continuum massive covariance factors into a positive multiple of an exponential in each normal height. Thus its quadratic form is a squared Laplace transform with positive weight. Integrating the nonnegative forms over tangential momentum and the resolvent mixture proves covariance reflection positivity. The covariance is finite on the test-function class, so the needed integrals are legitimate.

For Gaussian exponential cylinders the reflection kernel is the product of positive diagonal factors and the entrywise exponential of the reflected covariance matrix. Positive semidefiniteness follows from Schur powers and the nonnegative exponential series. Density of Fourier exponential cylinders in each finite Gaussian \(L^2\), followed by cylinder approximation, gives full reflection positivity. Reflection acts isometrically on \(L^2\), so this extension preserves the inequality.

The same argument applies on the lattice. The normal massive kernel is
\[
 e^{-\eta|n|}/(2\sinh\eta),\qquad
 2\cosh\eta=2+q_\parallel(k)+u.
\]
For either a site or a link reflection plane, the reflected normal separation is the sum of the two nonnegative heights. Its kernel therefore factors with positive coefficient. Integrating GC18 preserves reflection positivity, and coordinatewise sign-taking preserves each half-space sigma field. This proves the auxiliary sign-law assertion.

The limiting Riesz covariance is a continuous Schwartz bilinear form. Wick's formula gives the usual factorial moment bounds with continuous Schwartz seminorms, so the Gaussian OS regularity statement is justified. Euclidean invariance and symmetry are immediate from the covariance. For two translated groups, each cross covariance tends to zero by the Riemann–Lebesgue lemma for the integrable Fourier product; Wick expansion gives clustering of all Schwinger functions. Bounded cylinder clustering, when desired, follows by Gaussian \(L^2\) approximation.

The Möbius claim is stated on the exact finite domain. For translations, rotations, dilations, and inversion,
\[
 |gu-gv|^2=\Omega_g(u)\Omega_g(v)|u-v|^2,
\]
and composition preserves the identity. Each Wick pairing uses each marked point once, giving the product factor \(\prod_i\Omega_g(u_i)^{-\Delta}\). This includes the special conformal maps in the original question, with their poles excluded as required. Off-diagonal smoothness follows termwise from the Riesz kernels. These are properties of a Gaussian limiting field; its non-Gaussian clause fails expressly.

## 8. Countable partition and the corrected fixed-rank argument

The space of equivalence relations on a countable vertex set is closed in the product of pair indicators and is compact metrizable. The finite-coordinate radius laws are tight, and countable product tightness follows by choosing coordinate compact sets with summable exceptional probabilities. Combined with the compact sign and partition coordinates, this gives the asserted subsequential joint limit.

The fair-color identity passes using bounded continuous tests of finitely many radius coordinates and finitely many pair indicators. For a finite marked set, the relevant block-parity event is determined by finitely many indicators. A monotone-class argument then extends the identity to conditioning on the full radius field and partition. Enumerating blocks by their first vertex gives a measurable countable fair-color description. It is not necessary to identify the partition with connectivity in a limiting open-edge configuration.

For a deterministic positive \(\ell^1\) source, truncation gives the exact color identities in GC19. They pass with deterministic bounds on the total source mass. The compensation term \(3\operatorname{Var}S_2\) is retained; there is no inference that Gaussian source convergence forces \(ES_4\) to zero.

In GC20, a supposed subsequence of vanishing expected tail variance controls each probe remainder by the common positive envelope. The number of probes and the envelope constants are fixed before taking the sequence limit. Widely separated or sufficiently narrow fixed Gaussian profiles can have a nondegenerate limiting Gaussian correlation matrix with positive-orthant probability strictly below \(2^{-m}\), because the number of probes is chosen larger than \(m\).

The corrected all-plus event bounds in Section 2 then force the opposite inequality. Chebyshev uses the unconditional remainder second moment; no unproved estimate conditional on the possibly rare all-plus event is needed. The order is first the source-scale subsequence and then the small-ball parameter \(t\downarrow0\). Gaussian marginal continuity removes the small-ball terms. The contradiction proves a positive liminf for every fixed rank \(m\).

The result does not give a uniform bound as \(m\) grows, a nonzero individual cluster weight, a selected minor or cluster profile, or a positive limiting \(ES_4\). No such strengthening is needed for compatibility with a Gaussian field.

## 9. A genuine finite-conditioning DLR discriminator

The Schur-complement sign argument is valid in the required strict form. Finite marginal precision matrices of the fractional Gaussian model have off-diagonal entries at most \(-J_s(x-y)<0\). In a containing finite volume this follows because the Schur correction is entrywise nonnegative: the off-block precision entries are nonpositive and the eliminated inverse is nonnegative. Passing to the finite Gaussian marginal limit preserves the strict upper bound.

For the marked pair \(x,z\), conditioned on the other finitely many Gaussian coordinates, the two-variable precision has a strictly negative off-diagonal entry. Its conditional covariance is therefore strictly positive and nonsingular. At arbitrary finite conditional means, the conditional expectation of one sign as a function of the other Gaussian coordinate is strictly increasing. The two-copy covariance identity with the other sign is strictly positive, since a nonsingular Gaussian has positive mass on both sides of zero.

The remaining covariance term in the law of total covariance is nonnegative. The Gaussian density is log-supermodular, and restriction to the coordinate rectangle specifying the neighbor signs preserves that lattice condition. Finite product grids, followed by Riemann approximation and exhaustion, give association of the conditioned continuous coordinates. The conditional sign means are bounded continuous increasing functions of them, because the conditional covariance is entrywise nonnegative and the mean coefficients are nonnegative. This justifies the required application of FKG.

Thus GC21 gives a strictly positive covariance after conditioning only the six neighbor signs of \(x\) to plus, a finite event of positive probability.

For every nearest-neighbor Ising Gibbs state at fixed finite coupling, including the original critical free state, the one-site DLR expectation at \(x\) depends only on those six neighbor signs. It is constant on the conditioning event, hence has zero conditional covariance with \(\sigma_z\) for remote \(z\). Averaging the DLR identity over the rest of the environment is valid also for a mixture state. This is an actual distinction of conditional laws, not merely a different Gaussian precision or an all-plus infinite event.

The three-variable chain witness GC22 was independently checked. Gaussian conditional endpoint covariance given the middle Gaussian coordinate is zero, but conditioning only its sign leaves
\[
 \frac2\pi\arcsin(1/4)-\frac19>\frac1{72}.
\]
The middle-positive conditional endpoint means equal \(1/3\); the endpoint product is unchanged by this conditioning by spin-flip symmetry. The strict lower bound follows from \(\arcsin(1/4)>1/4\) and \(\pi<4\). The corresponding actual Ising chain is screened by its middle spin. The two conditioning operations are correctly distinguished.

## 10. Radial path, exact insertion, and Gaussian response scaling

### Finite endpoint and differentiation

GC23 defines an integrable finite-dimensional density. Around \(t=0\), choose a two-sided neighborhood small enough that the quadratic form stays positive definite and every local power \(|\phi_x|^t\) is integrable. Polynomial factors and powers of the logarithm are then dominated, which justifies differentiation of the fourth cumulant.

The pinning potential \(\log r-r^2/2\) has its unique maximum at \(r=1\), with strictly negative second derivative there. Finite-dimensional Laplace concentration in each of the finitely many orthants proves convergence to the Ising sign law at the unchanged \(J\), including polynomial moments. It does not by itself give a containing-volume-uniform conclusion.

For \(X=b\cdot\phi\), the fourth cumulant vanishes at \(t=0\). Therefore differentiation of its variance normalization contributes no additional term to the initial deficit derivative. Gaussian regression onto the inserted coordinate leaves precisely its fourth Hermite component, and
\[
 E[H_4(Z)\log|Z|]=-2.
\]
The resulting coefficient is
\[
 D'_0=
 \frac{2}{(b^TGb)^2}
 \sum_x\frac{(Gb)_x^4}{G(x,x)^2}.
\]
It is strictly positive for \(b\ne0\), since the finite positive-definite \(G\) is invertible. Any differentiable quadratic counterterm lies in Gaussian chaos of degree at most two and is orthogonal to this fourth-chaos expression; off-diagonal quadratic counterterms are included in that observation.

The conditional fourth-cumulant decomposition GC28 and nested conditional-FK identity GC29 retain both variance terms. They do not turn an annealed Gaussian cancellation into a pointwise conditional assertion. The radial derivative GC30 includes both differentiation of the observable and of its Ising kernel; for a positive source each sign assertion follows from the conditional ferromagnetic GKS inequalities. That monotonicity is not a fourth-deficit lower bound.

### GC31–GC34: actual couplings and precise order of limits

The finite Gaussian precision is the Dirichlet principal matrix \(\beta_c(L_{\rm lat})_{HH}\), with diagonal \(6\beta_c\). It is positive definite. At pinned radii one, the diagonal is sign-independent and the internal edge strengths are exactly \(\beta_c\), so the sign endpoint is the original finite **free Ising** law. Confusing this Gaussian Dirichlet construction with a free Gaussian precision would create a zero mode; the manuscript does not make that confusion.

The first containing-volume limit in GC32 is at fixed source scale \(N\). The monotone Green limit, the lower bound \(G_H(x,x)\ge(6\beta_c)^{-1}\), and the summable fourth-power convolution majorant justify it. At fixed \(N\), the far-field convolution is \(O(|x|^{-1})\) for the nearest-neighbor Gaussian endpoint, whose fourth power is summable in three dimensions. No infinite-volume differentiation along an entire pinning path is inferred.

For the subsequent real \(N\to\infty\) limit, the Gaussian variance has order \(N^{6-2\Delta}\), and the normalized convolution has order \(N^{-\Delta}\), uniformly after rescaling on compact spatial sets. Its fourth-power Riemann sum thus has order \(N^{3-4\Delta}\). The bound
\[
 C(1+|x|/N)^{-2\Delta}
\]
on the rescaled convolution gives a summable fourth-power envelope because \(8\Delta>3\). Poisson aliases vanish in the needed Fourier \(L^1\) norm. These observations justify GC33 with a finite strictly positive constant along all real \(N\).

Uniformly multiplying the precision by \(\kappa\) multiplies \(G\) by \(\kappa^{-1}\), \(Gb_N\) by \(\kappa^{-1/2}\), and \(G(0)^2\) by \(\kappa^{-2}\), so the coefficient cancels exactly. At the actual nearest-neighbor Gaussian endpoint, \(\Delta=1/2\) and the response is \(C_{1/2}N(1+o(1))\). This is a Gaussian endpoint response at the actual couplings; it neither assigns \(\Delta=1/2\) to the original critical Ising model nor proves an exponent restriction for it.

## 11. Complete independent review of the uniform local original-model endpoint

GC35 is independently verified here, including the endpoint \(t=1\) in its radial estimates.

Condition on every finite sign pattern. The one-site radial potential is
\[
 V_h(r)=qr^2/2-hr-t\log r,\qquad q=t+6\beta_c,
\]
where the possibly signed \(h\) is bounded in magnitude by the sum of the six adjacent radii times \(\beta_c\). The density at zero is \(O(r^t)\). For \(t\ge1\), the two integrations by parts have vanishing boundary terms and require only integrability of \(V'_h\) and \(rV'_h\). At \(t=1\), square integrability of \(V'_h\) can fail, but it is not used.

The identities \(EV'_h=0\) and \(\operatorname{Cov}(R,V'_h(R))=1\), together with the two-copy formula and \(V''_h\ge q\), give
\[
 \operatorname{Var}_hR\le q^{-1},\qquad m'(h)\le q^{-1}.
\]
At zero source, \(E_0R^2=(t+1)/q\). Combining this with the variance bound gives the lower and upper bounds for \(m(0)\) in GC38, and hence its \(O(t^{-1})\) distance from one.

Under any fixed sign pattern, let \(M=\max_x\|R_x\|_2\). Conditional centering has \(L^2\) norm at most \(q^{-1/2}\); the Lipschitz bound for \(m(h)\) then gives
\[
 M\le q^{-1/2}+m(0)+(6\beta_c/q)M.
\]
The exact gap \(q-6\beta_c=t\) bounds \(M\) uniformly in signs, containing set, and \(t\ge1\). Repeating the same estimate after subtracting one proves GC39. The edge estimate GC40 follows from
\[
 R_xR_y-1=(R_x-1)R_y+(R_y-1)
\]
and Cauchy–Schwarz. No radial independence is needed.

Conditional on the radii and outer signs, interpolate the finitely many couplings touching \(\Lambda_R\) from \(\beta_cR_xR_y\) to \(\beta_c\). For an event \(B\), differentiation gives a covariance of \(\mathbf1_B\) with the edge energy. Its absolute value is bounded by the sum of the absolute coupling derivatives. Taking the supremum over events and integrating the interpolation parameter gives the stated TV bound. Since \(H\supset\Lambda_{R+1}\), every needed edge is present. Averaging GC40 gives \(C_{\beta_c}|\Lambda_{R+1}|t^{-1/2}\).

The last comparison with the prescribed critical free state is also valid for arbitrary mixtures of outer-sign kernels. One may construct a common grand monotone coupling of all finite boundary conditions by finite-volume heat-bath updates with common uniforms. Every boundary kernel, and a mixture of such kernels, lies between the plus and minus chains in this coupling. In stationarity, a disagreement at \(x\) between any two intermediate samples is possible only if the plus and minus samples disagree there. Spin-flip symmetry gives that extreme disagreement probability as \(\langle\sigma_x\rangle_{\Lambda_R}^{+}\). A union bound over \(K\) gives exactly the second term in GC35.

The restriction of an infinite-volume Ising Gibbs state is a mixture of these exact kernels by finite DLR. Hence the comparison applies to \(\mu_{\beta_c}^{\mathrm f}\) as stated. Only the inherited critical plus-magnetization continuity is needed to send \(R\to\infty\).

For the consequence, first fix \(K,R\). Along any joint exhausting \(H\) and diverging \(t\), eventual containment holds and the first term tends to zero independently of the containing volume. Then increase \(R\). This proves every fixed cylinder converges to the original state. It gives no bound with a growing critical probe inserted in place of \(K\), no uniform source-moment convergence, and no interchange of the hard endpoint with the critical scaling limit. Those limitations are explicit in the manuscript and handoff.

## 12. Hard-endpoint correction and candidate failures

The one-dimensional Laplace coefficients in GC41 were checked by expansion at \(r=1+u/\sqrt t\), with Gaussian weight \(e^{-u^2}\). They are
\[
 g''(1)/4+g'(1)/4-g(1)/12.
\]
The first derivative term comes from the cubic pinning correction; omitting it would alter the generated original-edge coefficient. In several variables the first-order cross terms vanish by oddness, so the one-site operators add.

For the sign-dependent factor, \(g'_x/g=E_x-d_x\) and \(g''_{xx}/g=(E_x-d_x)^2-d_x\). Removing sign-independent terms gives GC41. Expanding \(E_x^2\) creates
\[
 \frac{J_{xy}J_{xz}}{2t}\sigma_y\sigma_z
\]
for distinct neighbors \(y,z\) of \(x\), with the coefficient and positive sign stated. On the cubic nearest-neighbor graph these are distance-two interactions. They cannot be represented by a single adjustment of the original temperature. The error is explicitly fixed-volume only.

The independent-site counterexample GC43 was checked analytically as well as against the stored exact rational output. Its limiting deficit is \(34/25\), and its first correction is \(4582/(125t)>0\), giving eventual decrease. The precise rational derivative at \(t=100\) is negative. This rejects a universal monotonicity rule over all finite diagonals and sources. It does not establish failure of monotonicity for the original uniform-diagonal nearest-neighbor path.

The finite response integral GC44 is exact, but a positive initial derivative has no implication for the sign of its integral without further estimates. The nonzero second Gaussian-chaos component of the logarithmic perturbation also makes critical mass tuning a real missing step. Subtracting a quadratic term leaves the fourth insertion unchanged at the Gaussian endpoint, while it does not solve the full tuning or integrated-response problem.

The two three-site partition mixtures have identical colored spin laws and the stated different fourth cluster sums. Their values \(ES_4=45/2\) and \(27/2\), respectively, satisfy the compensation identity with their different conditional-variance fluctuations. The value \(27/2\) was corrected by the author before the reviewed original freeze; the exact checker confirms it. The example concerns nonuniqueness among fair-color partition representations, not nonuniqueness of the specified ordinary FK joint law at fixed Ising couplings.

## 13. Static checker review

The complete checker and its stored JSON were read. The script uses exact rational arithmetic, explicit finite color enumeration, matrix inversion, Gaussian moment recurrences, and finite polynomial comparison. Its embedded script identity agrees with the independently computed SHA256 above.

The stored PASS covers:

- Four Gaussian chain matrix/conditional identities.
- All eight colored spin patterns in the partition comparison and six cluster moment identities.
- Six exact finite Ising-chain screening cases.
- Four logarithmic Hermite coefficients and twelve Gaussian regression/quadratic-counterterm cases.
- Three one-dimensional Laplace coefficients.
- All 160 sign patterns used for the path, triangle, square, and six-leaf-star interaction comparisons.
- Seven independent-site pinning formula checks.

The script checks the finite algebra asserted in those examples. It is not a numerical verification of criticality, Gaussian field convergence, a source-scale limit, or a volume-uniform theorem. Those passages were reviewed analytically above. The GC20 wording repair changes none of this finite algebra, so the existing single successful run is sufficient and no old or new scan was repeated.

## 14. Retained conclusions and unresolved original problem

The retained auxiliary result is a spatial, fixed-magnitude, positively associated, reflection-positive sign field with fair colors and a fully proved Gaussian Riesz scaling limit for every fixed \(\Delta\in(1/2,1)\). Its finite-conditioning law is explicitly incompatible with original nearest-neighbor Ising. It is therefore a useful discriminator against inferences based only on bounded spins, coloring, power-law covariance, or fixed-rank tail constraints.

The retained original-model connection is concrete: the radial family reaches exactly the original finite Ising laws, its fixed-cylinder endpoint is uniform in containing volume, and its Gaussian endpoint has a positive explicitly growing fourth insertion at the actual nearest-neighbor couplings. These statements identify a possible mechanism and the point at which a new estimate is required.

The necessary next control would concern the original uniform-coupling path at a growing source scale, with a justified critical tuning and an integrated signed lower bound, or another comparison that exploits the generated local interactions without losing scale information. None of GC25, GC33, GC35, or GC41 supplies that missing bridge on its own.

Accordingly the original three-dimensional critical Ising **non-Gaussian conformal scaling-limit assertion remains OPEN**, including its fixed normalization/exponent, full real-mesh field and moment convergence, and the full OS/Möbius conclusions for a non-Gaussian original-model limit.

**Final review status: PASS for the precisely scoped corrected manuscript identified in Section 1; no remaining mathematical correction requested.**
