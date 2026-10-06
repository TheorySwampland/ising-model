# Native energy independence audit

Date: 2026-10-06. This is a fresh independent review of [native thermal stability and independence of bare energy](native-energy-independence.md), equations (1)–(33), including its weighted Schwartz extension, actual infinite-state thermal changes, and final deformation statement without a Gaussian premise. The [native thermal stability theorem](native-thermal-stability.md) and its [accepted review](native-thermal-stability-review.md) are inputs. The energy exponential estimates and weighted extension were also reconstructed in a separate independent audit.

**Verdict: pass.** The Gaussian-branch conclusions follow under the stated two-sided power and Gaussian-subsequence hypotheses, with \(1<p<3/2\). Equation (33) needs only the upper power bound in that range and convergence along a joint field subsequence. No mathematical correction is needed. Inline formatting and the covariance-kernel identification were clarified during review. The result does not establish the Gaussian branch, a nonzero energy limit, or a contradiction to Gaussianity.

## Attribution and hypothesis

The earlier [energy-independence theorem](../../critical-3d-ising-conformal-limit/work/energy-independence.md) and [current Hölder transfer](../../critical-3d-ising-conformal-limit/work/current-holder-transfer.md) were read in full. They already prove energy independence and all fixed compact weakenings without the disputed CJN monotonicity. In some parameters that theorem is broader: it permits a general common spin normalization, the infrared endpoint \(p=1\), and a logarithmically adjusted energy normalization at \(p=3/2\). It explicitly withholds energy second-moment convergence.

The valid energy determinant argument in [the old-pro thermal-tilt note, Section 3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/weak-thermal-tilt-independence.md#3-two-sided-exponential-energy-control) is separate from that note's qualified spin-stability argument. The present proof correctly uses the accepted native estimate for stability, and ordinary GKS, Lebowitz, and labelled Wick domination for energy integrability. It does not use the invalid literal all-order upper expression ADC (6.44).

The gain is therefore an alternative native proof together with two-sided energy exponential control, all mixed Schwartz energy/spin moments, small signed heating, decaying-profile tilts, and local Sobolev tightness in the stated strict branch. It is not the first CJN-free independence theorem.

Under the two-sided power bound, every nonzero positive compact spin envelope has a normalized variance bounded above and away from zero. Ordinary pairing bounds give all higher moment bounds. Thus the assumed Gaussian convergence in law implies mixed spin-moment convergence and \(\delta_N(f)\to0\) for each such envelope. A possibly zero Gaussian marginal without the lower variance bound would not justify this relative-defect inference; the present hypotheses avoid that issue.

## Compact exponential control

The derivative inequality \(0\le C_t'\le C_tAC_t\) follows entrywise from GKS and the four-spin bound, including repeated sites. It is not a Loewner comparison. Both comparison matrices have nonnegative entries, so Perron–Frobenius controls their operator norms; the Hilbert–Schmidt norm is monotone entrywise. Norm differentiation and submultiplicativity then give

\[
 u'\le6u^2,\qquad q'\le6uq.
\]

In particular,

\[
 u(t)\le\frac{u(0)}{1-6u(0)t},
 \qquad
 q(t)\le\frac{q(0)}{1-6u(0)t}.
\]

The initial critical envelope gives \(u(0)\le c_u\chi_N\) and \(q(0)\le c_q\chi_N\), uniformly in the outer free box. The latter uses \(2p<3\). Thus (8) holds on the stated interval.

The factor \(1/2\) in (9) is correct because \(E_a=\sigma^{\mathsf T}A\sigma/2\). Lebowitz gives the Gaussian quadratic variance upper bound \(\operatorname{Tr}(AC_tAC_t)/2\). The trace estimate remains valid for indefinite \(A\); positivity of \(A\) as a quadratic form is not used.

For example, the displayed estimates permit \(\eta_0=(12c_u)^{-1}\) and \(C_0=36c_q^2\) in (10), before harmless profile rescaling. Under weakening, \(q(t)\le q(0)\), so double integration gives exactly the coefficient \(9c_q^2\) in (11).

Centering is handled in the correct order: use the finite original mean when integrating the finite log moment-generating function, then take free exhaustion at fixed \(N\) and fixed finite selected set. The resulting critical centering and Gibbs density are exact. No derivative is interchanged with a thermodynamic limit, and no uniform-in-\(N\) deterministic density bound is needed. Positive/negative profile decomposition and Hölder give the finite-vector two-sided exponential neighborhood.

## Native transfer and independence

A fixed compact penalty \(t a_e/\chi_N\) has fractional high-temperature attenuation \(O(t/\chi_N)\). The accepted native theorem consequently gives (15), with error \(O(\delta_N(f)^{1/4})\) for each fixed source envelope and fixed \(t\). This uses only the original critical defect. No defect bound in the modified state is required.

The Gibbs identity (16) transports bounded spin characteristic functions under a simultaneous positive energy penalty. Exponential uniform integrability on a smaller parameter neighborhood permits passage to the joint limit, yielding the Laplace/Fourier factorization (17).

The open-cone uniqueness argument proves full independence. The finite complex measure \(\mu_u\) has an exponential neighborhood; after an interior tilt its transform vanishes on a real neighborhood of zero. Iterated analytic uniqueness and Fourier uniqueness imply \(\mu_u=0\). This is stronger than vanishing mixed covariance. No assertion of an entire energy transform is needed.

Signed energy profiles are differences of nonnegative ones. If only the signed vector is initially convergent, tightness of the positive and negative parts permits a further subsequence without changing that signed limit. Compact spin tests determine the complete tempered spin field. Hölder, the energy exponential bound, and ordinary spin pairing bounds supply uniform integrability of every fixed mixed polynomial.

## Cell field and local regularity

The cell field has the stated energy-score pairing with cell-averaged profiles. This convention is necessary for the local \(H^{-s}\) claim below \(s=3/2\); an atomic measure at fixed mesh would not have that regularity.

GKS permits each nearest-neighbor shift at a fixed inverse-correlation cost, uniformly over the three directions. Together with Lebowitz this gives (20), including coincident and neighboring bonds. Cell geometry then proves the physical covariance bound \(C|u-v|^{-2p}\).

Because \(2p<3\), splitting at \(|u-v|=1\) proves the continuous Schwartz-seminorm estimate (22). Characteristic equicontinuity gives strong-\(\mathcal S'\) tightness by the cited [Biermé–Durieu–Wang criterion](https://arxiv.org/html/1706.09326v1). It also gives uniform \(L^2\) cutoff approximation.

For a compact smooth cutoff, the positive Bessel kernel gives the radial integrability condition

\[
 \int_0^1r^{2s'-2p-1}\,dr<\infty
 \quad\Longleftrightarrow\quad s'>p.
\]

Choosing \(p<s'<\min(s,3/2)\) and applying compact embedding proves tightness in \(H^{-s}_{\mathrm{loc}}\) for every \(s>p\). The torus is only a norm convention, not an Ising boundary condition. None of these covariance arguments alone would imply uniform integrability of energy squares; that comes from the next estimate.

## Weighted Schwartz estimate

The weighted extension (24)–(29) passes independently. For a finite cutoff of a nonnegative profile, define \(J,D,T,S\) as in (25). The elementary inequality \(2|x_ix_j|\le x_i^2+x_j^2\) proves

\[
 -D\preceq J\preceq D,\qquad -S\preceq T\preceq S.
\]

Weighted Schur with weight \(\sqrt{d_i}\), omitting zero rows, gives

\[
 \|T\|_{\mathrm{op}}
 \le\|D^{1/2}\Gamma D^{1/2}\|_{\mathrm{op}}
 \le\sup_i\sum_jG_c(i-j)d_j.
\]

The Hilbert–Schmidt comparison is also valid. Factoring \(T=S^{1/2}KS^{1/2}\), with \(K\) a self-adjoint contraction, and diagonalizing \(S\) gives the elementary verification

\[
 \|T\|_{\mathrm{HS}}^2
 =\sum_{i,j}s_is_j|K_{ij}|^2
 \le\sum_i s_i^2\sum_j|K_{ij}|^2
 \le\operatorname{Tr}S^2.
\]

For \(m>3\), the weighted convolution bounds follow by splitting \(|i-j|\le N\) from its complement. Applied with exponents \(p\) and \(2p\), they give \(\|T\|_{\mathrm{op}}\le CB\) and \(\|T\|_{\mathrm{HS}}^2\le CB^2\), uniformly in both cutoffs. All matrix square roots and determinants remain finite-dimensional.

Ordinary labelled Wick domination bounds the raw moments of \(\sigma^{\mathsf T}J\sigma\) by those of the corresponding Gaussian quadratic form because the monomial coefficients are nonnegative. Gaussian absolute exponential integrability justifies summation on \(2\lambda\|T\|_{\mathrm{op}}<1\). Cancellation of the linear trace term gives exactly (27), even though \(J\) and \(T\) can be indefinite.

For the negative parameter, GKS and Lebowitz give

\[
 \ell''(t)
 \le2\operatorname{Tr}(\Gamma_tJ\Gamma_tJ)
 \le2\|T\|_{\mathrm{HS}}^2.
\]

The last comparison is entrywise and is used only for weakening with nonnegative profile. Every fixed weakening parameter, including larger parameters needed for uniform integrability, is eventually ferromagnetic. Signed profiles follow by Hölder, not by a direct nonnegative-coefficient argument for signed \(J\).

At fixed \(N\), the weighted profile is summable, so its energy and exponential are uniform limits of cylinder observables. This removes the spatial cutoff after free exhaustion. Uniformity in \(N\) for spatial tails uses a different argument: choose \(3<m_0<m\), divide the tail by \(\varepsilon_R=B(1+R)^{-(m-m_0)}\), and apply the weighted exponential estimate. This proves all the \(L^k\) bounds in (28). A deterministic microscopic tail estimate, which would contain a growing factor \(N^p\), is not used for this uniform conclusion.

Cell averages of every fixed Schwartz test satisfy the weighted envelope. Thus (29) supplies a common exponential neighborhood for every finite Schwartz energy family. The uniform all-moment tails extend compact independence to decaying profiles and justify all mixed Schwartz energy/spin moment convergence, including second energy moments. This is the substantive strengthening over covariance tightness alone.

## Actual tilt and Wick square

For a decaying profile, the coupling changes are absolutely summable at each fixed \(N\). Uniform approximation of that interaction by finite sets identifies its normalized Gibbs density with the actual free-exhaustion state. No Gibbs-state uniqueness or infinite partition function is assumed. A spatially constant temperature change is outside this profile class.

For small signed \(\lambda\), choose the parameter with an exponential-integrability margin. Jensen bounds the centered denominator below by one, and the uniform \(L^q\) density bound transfers field tightness. Joint-limit independence makes the limiting reweighting act only on energy. Hölder with the critical spin moments gives tilted moment convergence. The same proof applies to every fixed nonnegative weakening parameter using its stronger negative exponential estimate. It does not provide arbitrary or growing positive heating strengths, or automatically extend the separate growing compact weakening window to decaying profiles.

The added covariance-kernel argument closes the Wick-square deduction. Cell interpolation changes each fixed compact smooth spin smear by a term vanishing in \(L^2\). Its covariance kernels are bounded by \(C|u-v|^{-p}\), hence bounded in local \(L^2\) because \(2p<3\). Weak local \(L^2\) limits identify the Gaussian covariance distribution with a locally square-integrable kernel, excluding an additional contact term. Mollification then constructs the centered Wick square in \(L^2\).

Energy centering passes by the established moment bounds. Independence from the spin field therefore proves the orthogonality and exact squared-distance identity (31), while Gaussian Wick calculus proves (32). This excludes identifying a limiting bare energy with a nonconstant spin-measurable Wick square at bounded multiplicative normalization. It permits a zero or independent energy sector and does not control a diverging renormalization.

## General joint deformation

Equation (33) also passes. Under only the upper envelope, the spin pairing bounds and energy estimates already give joint field tightness and the required uniform integrability. For a fixed directional Schwartz profile, its cell energy is a continuous evaluation of the joint fields. Joint weak convergence and exponential integrability at a strictly larger parameter therefore pass both the numerator and denominator of every bounded continuous tilted test. The limiting normalizer is finite and positive; critical centering also gives its Jensen lower bound of one.

Hölder with the same exponential margin and the higher spin and energy moments passes every fixed mixed Schwartz polynomial. The all-strength negative estimate supplies that margin for every fixed weakening when the profile is nonnegative. The original critical centering remains in the modified-law energy observable, as required by the displayed density.

This identifies the limiting joint law as the exponential reweighting of \(\nu\). It does not make the spin marginal invariant without the separate independence conclusion, and it does not treat an arbitrary scale-dependent profile as a fixed continuous field evaluation. Both distinctions are stated correctly.

The complete note is suitable for adoption with these hypotheses and attribution. Its global moment assertions rest on the weighted estimate, while its sharper spatial regularity remains a local \(H^{-s}\) statement.
