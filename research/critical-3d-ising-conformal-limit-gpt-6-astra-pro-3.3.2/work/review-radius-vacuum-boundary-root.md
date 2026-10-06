# Root review of radius memory, vacuum response, and the boundary deficit

Date: 2026-10-06. Batch 12 of the independent 3.3.2 Ising unit. This review records the root branch's complete reading and independent algebraic reconstruction of the Gaussian radius-memory theorem GM1–GM46, the full Taylor vacuum-response theorem TA1–TA44, the law branch's radius-memory review, the amplitude branch's vacuum-response review, and the source branch's boundary-deficit review. It distinguishes an author check from an independent review.

The root authored BD1–BD21. Its independent review is review-free-boundary-deficit.md; this document does not count the root's own recheck as an independent review of BD.

## 1. Verdict and exact objects

All three proofs pass within their stated scope. The independently frozen author objects are:

| Object | SHA256 |
|---|---|
| Gaussian radius memory, GM1–GM46 | 7a8f4501ce388170d3d6ccc8c21b43463e2ceac11dbba473b594151e4e8d88fd |
| Full Taylor vacuum response, TA1–TA44 | b7441204678109c89e16fb3fc1eefd6718aa21417e8e435c4597ecddc318102c |
| Free-boundary deficit, BD1–BD21 | 17fd33eee60cbce13e39153c1c71487c90a411b95b2e04e9e127198cfab8a866 |

The batch source manifest maps these objects to their canonical files and records the review hashes. The author texts are preserved byte for byte. Their original scratch filenames, where mentioned in a review, identify those frozen objects; the canonical navigation is in the manifest and unit overviews.

The unconditional new conclusions concern the actual critical free state, at real Gaussian widths. In particular the recurrence threshold may depend on a chosen density strictly below one quarter. Neither recurrence nor an individual local response estimate is a full-sequence field theorem.

## 2. The radius law has the correct normalization

Write H for the Gaussian displacement sum, I for its inverse-radius moment, and K=HI/N. This K is unrelated to the gradient-energy variable in the earlier law-flow papers. Likewise the displacement probability pi is distinct from the one-label probability mu=fGf. Keeping these two radii separate is essential.

Square completion in the raw variance gives a lattice Gaussian centered at half the displacement. The exact Poisson phase is \((-1)^{m\cdot x}\), including odd displacement classes. Summing the nonzero modes gives a relative error bounded uniformly in the displacement, and its differentiated error is exponentially small. Therefore

\[
V_N=\pi^{3/2}N^3H_N(1+e_N),\qquad
2k_N=3+h_N+O(e^{-cN^2}).
\]

The covariance spectral measure gives the full positive mixture

\[
\frac{H_{\sqrt s}}{(4\pi s)^{3/2}}
=\int_{\mathbb T^3}\sum_{m\in\mathbb Z^3}
e^{-s|p+2\pi m|^2}\rho_G(dp).
\]

All reciprocal-lattice terms stay in this identity. It yields \(h_N\le3\); positivity of the real-space sum gives \(h_N\ge0\). Thus \(|\partial_t\log(e^{-3t/2}H_{e^t})|\le3/2\). No continuum replacement of the spectral measure occurs.

The Duminil-Copin–Panis inequality, the MMS inner-cube comparison, and the shells with \(24r^2+2\) sites give exactly

\[
1\le C\frac{H_N}{N^3}(H_N+NK_N),
\qquad H_N^2(1+I_N)\ge cN^3.
\]

The root checked the direction of all three comparisons: q(n) is bounded above by H/N cubed, the box susceptibility is bounded above by H, and the weighted axial sum is bounded above by K. The shell argument includes the fixed origin block. These bounds do not assume a correlation exponent.

## 3. Positive transfer input: a complete replacement of a potentially excessive reading

The root reopened [Duminil-Copin–Panis, 2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3 and its derivation, footnote 4 and equation (1.17), and the complete short proof of Theorem 1.5. The root also read [Aizenman–Duminil-Copin, 1912.07973v4](https://arxiv.org/html/1912.07973v4), Appendix A.3 through (A.31). The law reviewer separately read the entire DCP Ising proof in Sections 2.1–2.2 and the specified ADC spectral passages. These are separate reading records.

The needed inequality is obtained without assigning a positive measure to an off-axis matrix entry. Fix a transverse vector a and let

\[
q(k)=G((k,0)),\quad v(k)=G((k,a)),\quad
w(k)=q(k)+v(k).
\]

For \(A=\sigma_0+\sigma_a\), the transverse quadratic correlation is \(2w(k)\). On a finite free transverse box the axial transfer matrix is DBD, with D positive diagonal and B a tensor product of matrices whose eigenvalues are \(2\cosh\beta\) and \(2\sinh\beta\). It is positive definite. Its Perron eigenvector and the free axial limit give a positive measure on [0,1] for the half quadratic form. The total mass is at most 2. Increasing the free transverse boxes, then taking a weak limit of these finite measures, proves

\[
w(k)=\int_{[0,1]}\lambda^k\,\mu(d\lambda)
\]

in the prescribed free state. Directed free-volume monotonicity justifies the iterated exhaustion; translation and transverse reflection apply to the resulting infinite-state quadratic form.

For \(k\ge1\),

\[
k\lambda^k(1-\lambda)\le2\lambda^{\lfloor k/2\rfloor},
\qquad
v(k)-v(k+1)
\le w(k)-w(k+1)
\le\frac4k q(\lfloor k/2\rfloor).
\]

The first comparison uses the decrease of q; the last uses MMS. Telescoping over the reflected interval is the required DCP gradient bound. Its proof needs no positivity claim for the spectral measure of v alone.

Only the actual quadratic mass is used. In particular the printed ADC (A.21) upper bound is not an adopted premise: for the finitely supported vector \(\delta_0+\delta_a\), its mass at longitudinal separation zero is \(2+2G((0,a))\), which exceeds 2 at positive coupling. The finite Ising transfer proof avoids that stronger bound entirely. This clarification repairs the needed proof path; it does not challenge DCP Theorem 1.3 or import the 4D Gaussian conclusion into dimension three.

## 4. Memory, recurrence, and accumulated deficit

The root independently changed variables in the gamma integral for \((1+|x|^2)^{-1/2}\). With \(u=R/N\),

\[
I_N=\frac1{\sqrt\pi}\int_0^1
\frac{H_{uN}}{H_N}
\frac{e^{-(u^{-2}-1)/(4N^2)}}{u^2\sqrt{1-u^2}}\,du.
\]

The Jacobian is \(s^{-1/2}|ds|=N^{-1}u^{-2}(1-u^2)^{-1/2}du\). The singularity at u=1 is integrable. The exponential controls R<1, so no nonexistent scale-zero estimate is inserted.

For \(y(t)=e^{-3t/2}H_{e^t}\), the inverse moment is bounded by the actual earlier-width convolution with kernel \(e^{-s/2}\), plus the controlled head and present value. The resulting memory Z satisfies

\[
Z'=y-\frac12Z,\quad Z\ge\frac12y,\quad
y(y+Z)\ge c_0.
\]

At \(Z\le\sqrt{c_0}/2\), the derivative points upward with a strictly positive lower bound. This yields the eventual fixed lower barrier for Z used in the occupation argument. On \(y<\eta\),

\[
(\log Z)'\le-b_\eta,\qquad
b_\eta=\frac12-\frac{\eta^2}{c_0-\eta^2}>0,
\]

whereas globally \((\log Z)'\le3/2\). Integration against the lower barrier proves the density coefficient \(b_\eta/(3/2+b_\eta)\), approaching one quarter as the chosen threshold tends to zero.

Consequently, for each fixed \(\rho<1/4\), some positive threshold \(a_\rho\) satisfies

\[
\liminf_{T\to\infty}\frac1T
\int_1^{e^T}\mathbf1_{\{V_N\ge a_\rho N^{9/2}\}}\frac{dN}{N}
\ge\rho.
\]

Changing a finite lower endpoint does not affect the density. This gives neither a single positive threshold with density at least exactly one quarter nor an eventual bound at every width. It also does not establish overlap with the earlier density-one-eighth set for the relative fourth response.

The supremum defining the smaller-width deficit is finite and attained. After substituting \(h=2k-3\), division by two is indispensable and gives

\[
\sup_{1\le R\le N}
\int_{\log R}^{\log N}(2+\delta/2-k_{e^u})\,du
\ge \log(N^{3/2}/H_N)-C_\delta.
\]

An integrable Poisson error is uniformly controlled even when the lower endpoint varies. The contrapositive proof of
\(\liminf V_N/N^{9/2}=0\Rightarrow\liminf k_N\le2\)
is valid. It does not supply convergence of k.

Under the explicitly added Gaussian regular-variation premise, the radius Laplace transform identifies a gamma law. Its inverse moment needs the small-width dyadic majorant with exponent \(\alpha-\epsilon>1\), not weak convergence alone. The resulting constant
\(\Gamma((\alpha-1)/2)/(2\Gamma(\alpha/2))\)
checks. Hence \(\alpha\ge3/2\), or \(\Delta_\sigma\le3/4\), is necessary for the requested type of variance growth. DCP Theorem 1.5 already gives the matching numerical bound under existence of an axial exponent; the batch claims a Gaussian-variance implication and recurrence theorem, not discovery of a new numerical exponent bound.

## 5. Full Taylor response: independent normalization checks

The root checked TA1–TA44 at the level of complete source/current laws. The component-deletion identity retains the common inside factors and both outside source partitions before canceling. An arbitrary even source set may meet either selected endpoint. Marked occurrences remain a list even when their reduced parity is empty.

In the deterministic-window split, the nonroot-u components and the components avoiding both endpoints but meeting the window partition the marked nonroot hit count. This explains the coefficient one, with no extra copy of the u-component count. A mark already inside the window is a length-zero hit.

The exact vacuum parity score has mean g independently of the old source and of the Taylor list. Resampling its entire opposite-parity count gives the augmented law. An odd vacuum edge has an alternative odd path; a positive even edge remains present on odd replacement. Thus the only support change is an old zero edge joining distinct endpoint components. The old score is then t. This verifies

\[
\operatorname{Cov}(\Psi_e^0,L_v^a)
=g\alpha^a-t\,EM_u^a
=(g-t)EM_u^a+g\sum_j a_j\Gamma_j.
\]

For nonnegative marks both terms are nonnegative. For a root mark the increment vanishes, and for a bridge g=t with a constant vacuum score; these degeneracies agree. This is not a sign statement for covariance with a total-connection indicator.

In the full odd mixture, selecting two ordered occurrences cancels m(m−1) against m! and leaves the exact root normalizer H_v. Cancellation happens before an upper bound or reciprocal estimate. Repeated positions are permitted. The internal-window term and the missing-label budget \(m-\widehat K_W\le m-1\) both stay present. They are needed for the z-squared gain.

For the total-connection indicator the list law changes under conditioning. Its full normalizer is

\[
\bar q_u=gH_v/H_u=g\,m_v/m_u\ge g^2,
\]

and the conditioned list has the root-v weights. This gives the individual identity

\[
\bar\delta_u/\bar q_u=\Omega_v-\Omega_u+\bar\alpha_{u\leftarrow v}.
\]

It cannot be obtained by averaging fixed-list normalized covariances with the original root-u list law. The root checked that the profile estimate imported from batch 11 has exactly the adjacent-root, bounded-real-tilt, macroscopic-window scope required here.

The even Palm factor is \(zf_xm_x\), obtained by removing a selected occurrence. It is not the variance endpoint weight \(f_x(Gf)_x\). The independent vacuum mean stays g before and after the Palm map, so the covariance subtraction also transfers. The resulting nonnegative location measure obeys its weighted z-fourth-power bound. The edge depends on the location. There is no identity equating this measure to the original surplus measure or its signed radial drift.

## 6. Limit and quantitative boundary checks

The fixed finite-source current passage is a retained input, freshly checked at the specified ADC and Panis statements by both source and amplitude reviewers. Their record explicitly separates the continuity theorem previously audited from proofs reread in this batch. The new arguments first fix the source list, then remove the Taylor cutoff, then the spatial source cutoff at fixed N. Count second moments, even count fourth moments, and Gaussian weighted tail estimates provide the needed uniform integrability. A first-moment bound alone is not invoked for that purpose.

The root's mixed-domain theorem has the direct finite identity

\[
E I_B(u,x)=\frac{G_G(v,x)G_B(u,x)}{G_G(u,v)}.
\]

The common-domain path switch leaves every outside edge untouched. A failed u-v connection inside B forces a first exit of the sourced current, giving the boundary sum. Only finitely many spin correlations are passed to infinite volume at fixed window radius. In particular this proof needs no additional infinite-volume mixed-current theorem.

For a fixed nearest-neighbor pair and \(a_R=\chi_R/R^2\), MMS and the number of boundary sites give

\[
b_R=1-\frac{G^{\mathrm{free}}_{B_R}(u,v)}{G(u,v)}
\le\min\{1,Ca_R^2\}.
\]

Composing with TA at \(R=\lfloor\sqrt N\rfloor\) gives the individual response budget \(N^{-1}+a_N+a_{\sqrt N}^2\). The square-root choice is legitimate because the actual \(a_N\) term is retained instead of being erased using infrared boundedness.

If \(V_N=N^{3+\alpha}L(N)\), \(L\) slowly varying and \(\alpha<2\), this budget is logarithmically integrable. The review's elementary dyadic proof uses compact boundedness of the actual continuous variance, so no unproved uniform slow-variation statement is hidden. In the requested pure-power case the local rate is \(N^{-(2\Delta_\sigma-1)}+N^{-1}\). The pure-power premise is not supplied by this estimate.

## 7. Research boundary

The normalized surplus mass is of order \(B_Nz^4\) on a bounded real-tilt interval. Dividing the new absolute response by that mass introduces a window-error-to-Binder ratio that remains uncontrolled. Under the already retained conditional two-sided power envelope with exponent \(1<p\le3/2\), the path-capacity lower bound and the new local budget have the same order \(N^{1-p}\). Their quotient is only bounded by these estimates; it need not vanish.

The fixed amplitude still requires convergence of

\[
\int^\infty (k_N-\kappa)\frac{dN}{N}.
\]

The scalar Gaussian law still requires the signed primitive of \(\nu_{N,z}(q_N-k_N)\), with the full field needing its joint-probe condition. A persistent non-Gaussian anchor and the OS and full Möbius conclusions remain open. This review accepts the proved actual-model restrictions while keeping each of those obligations visible.

