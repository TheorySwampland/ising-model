# Review of the actual-observation occupation argument

Date: 2026-10-06. This fresh full review checks [current-observation-occupation.md](current-observation-occupation.md), equations (1)–(27), and the dependencies used at its new endpoint steps. The complete conditional argument passes. It retains the actual output density in the chi-square denominator, proves the required uniform integrability at small strength, and then identifies the endpoint occupation law by Laplace-transform continuation. The Gaussian bulk moment branch remains an assumption.

The review read the full new proof, the [deletion-covariance theorem](augmented-deletion-covariance.md), the signed-field component identity, the matched-Sobolev input, the bulk Hessian theorem and auxiliary-source argument, and the fractional-precision slab comparison. It does not substitute the earlier component audits for checking how these ingredients compose.

## Exact finite identity

The marked law is the original augmented current experiment: ordered source marks with weight \(w_xw_yG_H(x,y)/V\), followed by an \(x\triangle y\)-sourced current and an independent sourceless current. Repeated marks retain their labelled vertex. The deleted output uses fresh spins on the induced free complement and standard noise on every observed coordinate, including deleted ones.

With the normalized partition convention, the density ratio is exactly

\[
\frac{dP_C}{dP}
=e^{S_C/2}\frac{r_C(h)}{r_C(0)}.
\]

Consequently
\(E_P[(r_C(h)/r_C(0))^2]=e^{-S_C}[1+\chi^2(P_C\Vert P)]\).
The [signed-field component identity](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md#signed-field-component-identity) has coefficient \(W_{xy}(C)r_C(h)^2\); at zero field its coefficient divided by \(G_H(x,y)\) is precisely the augmented-component probability. Source contraction therefore proves (3) with no extra factor of two. The same linear contraction with ordered positive cross-source weights proves the cross identity. It does not polarize an inequality or change the source experiment.

The current note now starts with continuous compactly supported observation profiles. For its atomic occupation and displayed point sampling, \(S_C=\alpha\mu_a(g)\) is an exact finite identity. The optional cell-average convention uses the corresponding cell-spread occupation. This avoids a sampling assumption on arbitrary bounded measurable functions.

## Endpoint integrability

The companion covariance theorem supplies averaged Hilbert–Schmidt smallness, but the proof correctly obtains a separate deterministic bound before using a chi-square estimate. In physical lattice coordinates the normalization is

\[
\|\Delta K_a^C\|_{\mathrm{HS}}^2
\le C\alpha^2\iint_{I^2}d_a(u,v)^2\,d\lambda_a(u)d\lambda_a(v).
\]

The deletion inequality gives the triple-kernel majorant in (10). For the near region, the two factors involving the deleted point have a logarithmic convolution at exponent \(3/2\); summing the remaining kernel up to \(\varepsilon\) gives
\(\psi(z)\varepsilon^{3/2}[1+\log(1/\varepsilon)]\).
The coincident-site contribution is \(O(a^{3/2}[1+\log(1/a)])\), so it is included when \(\varepsilon\ge a\). For a distant deleted point, the two corresponding kernels directly supply \(\psi(z)\). The far-pair bound is \(C[1+\log(1/\varepsilon)]\).

For \(M_a>1\), choosing \(\varepsilon=(1+M_a)^{-2/3}\) proves the logarithmic estimate when this exceeds the mesh. If it is below the mesh, the global \(C[1+\log(1/a)]\) bound is absorbed by \(C\log(1+M_a)\). For \(M_a\le1\), the full integrable triple kernel gives \(CM_a\). Thus (9) is valid for every deterministic deleted set, with constants independent of the outer graph.

The weighted second moment also has the correct lattice powers. The off-diagonal contribution is bounded by

\[
CN^{-9/2}\sum_x b_x\sum_yG(x,y)b_y,
\qquad
\sum_xb_x\le CN^3,\qquad
\sup_x\sum_yG(x,y)b_y\le CN^{3/2}.
\]

The diagonal uses the exact one-visit identity and is \(O(N^{-3/2})\). This proves (13) uniformly over arbitrarily large outer boxes. It uses only the original one- and two-visit formulas, rather than the unavailable endpoint argument based on an integrable covariance square.

## Actual likelihood denominator

The negative-tilt argument in (14)–(15) checks independently. With the stated \(A\) and \(\lambda_*\), the entropy-variational substitution has absorption coefficient
\(C_0\lambda^2/(2A)\le1/2\).
The resulting coefficient is exactly
\[
B=8(\log2)C_0^2L^2+2C_0B_3.
\]
For the negative direction, \(\Psi(-1)=0\) is essential: differentiating \(\Psi(-u)/u\) gives \(D_{-u}/u^2\), which yields the displayed inverse-moment bound. No upper entropy estimate is used with an invalid reversed sign. A single atom of the finite Gaussian mixture justifies the initial negative moments when \(r\kappa<1\); the claimed range has this strict margin.

For \(\kappa\le1/64\), the stated radius includes both \(q=16\) and \(r=2\). These bounds hold uniformly for induced deleted graphs: their covariance matrices are nonnegative entrywise and dominated entrywise by the original matrix, which bounds both their operator norm and cubic trace. No Loewner domination of the covariance difference is needed.

The Gaussian-reference comparison in (16) cancels its linear eigenvalue term. Small fixed strength keeps \(1-(t-1)d_j\) positive, and the remaining logarithm is bounded by \(c_t\sum_jd_j^2\le c_tD_C\). In the common physical reference, the subsequent exponent calculation is

\[
\|h_a^CL_C\|_8\le C e^{c_{15}D_C/16},\qquad
\chi^2(P_{a,C}\Vert P_a)\le C\|h_a^CL_C-h_a\|_4^2.
\]

Interpolation from \(L^1\) to \(L^8\) has \(L^1\) exponent \(1/7\). Squaring therefore gives the exponent \(2/7\) on \(\eta_C\) and \(3c_{15}/28\) on \(D_C\), as in (17). Combining the logarithmic deterministic bound with (13) makes this exponential factor uniformly \(L^2(Q_f)\) for sufficiently small fixed strength. Equation (18), and hence the averaging of the actual-denominator chi-square divergence, follows. Averaged covariance smallness alone would not prove this step.

## Deleted Gaussian input and source prediction

The deleted likelihood theorem needs a Gaussian moment input, and the proof supplies it. Choose one fixed smooth nonnegative envelope covering every observed cell and its mesh overhang, with support inside the positive source plateau. The source-adapted FK coupling gives its squared field difference at most \(C\ell_a(C)\). This coupling concerns linear fields and does not require square-integrable covariance. Uniform higher Wick moment bounds then transfer every fixed scalar envelope moment; for example, the difference of \(n\)-th moments is bounded by the \(L^2\) field difference times bounded moments of order \(2n-2\).

For every deterministic sequence with \(\ell_a(C_a)\to0\), the bulk Hessian theorem therefore applies to the recomputed deleted models, with constants uniform over their missing sites. Zero padding corresponds to independent pure-noise coordinates. The deterministic-sequence contradiction, using \(E_Q\ell_a\to0\), proves deleted likelihood convergence in \(Q_f\)-probability. Gaussian relative entropy and the companion Hilbert–Schmidt estimate likewise compare the two Gaussian references. These facts prove \(\eta_C\to0\) in probability and, with the preceding integrability bound, (20).

The overlap extension of the auxiliary-record source theorem is valid. At a site observed twice, an orthogonal rotation turns signal amplitudes \(a_i,b_i\) into one amplitude \(\sqrt{a_i^2+b_i^2}\) and one independent pure-noise coordinate. The resulting signal is still native diagonal with a bounded profile, so the bulk theorem applies. Undoing the rotation preserves the total variation comparison. In the original coordinates the auxiliary source statistic remains the unchanged source plus noise independent of the original record. The regression stability argument consequently proves (21) even when source and observation overlap. Covariance operator convergence requires only the integrable power envelope and convergence away from the diagonal, which remain valid at \(p=3/2\).

## Occupation and slab passage

Small-strength chi-square convergence and the exact finite identity give (22) on a nonempty interval. Local first-moment bounds give tightness of positive occupation measures. For each subsequential scalar limit, its Laplace transform is holomorphic on \(\operatorname{Re}\alpha>0\); the bounded positive operator resolvent in (21) is holomorphic there as well. The identity theorem applies to these limits and proves all positive strengths. It does not continue an uncontrolled sequence of finite-volume analytic functions.

Positive combinations of compact tests identify the joint Laplace transforms and the locally finite measure law. To treat a fixed original source on larger compact observation regions, the plateau envelope may depend on the region: recordwise domination is always applied back to the same original source law. Both endpoint sources must be dominated in the cross version, with a cross-covariance normalizer bounded below relative to that envelope. These are the hypotheses supplied by the companion corollary. Thus (23)–(24) retain the original endpoint weights.

The mean identity (26) has the needed moment justification. On each compact set, \(\mu_a(K)\le C_KM_a(C)\); equation (13) and recordwise domination yield local uniform integrability for the original and cross-source laws. Hence the exact first-visit expectation passes to the limit as an equality. Boundary collars have vanishing expectation, which also permits the stated slab indicators.

For the full slab, the original compact source potentials give the bound directly: their product decays as \(|z|^{-3}\) at the endpoint, whose tangential integral outside radius \(R\) is \(O(R^{-1})\). This bound is uniform in the finite approximations and does not use envelope constants growing with the observation patch. It justifies the full-slab occupation limit. On the Gaussian side, increasing patches at fixed strength gives the complete noisy-slab record; increasing strength recovers exact slab prediction by approximation with compact smooth slab tests. Convergence of the posterior means proves convergence of the cross covariance without assuming general monotonicity of conditional cross covariances.

The fractional-precision comparison supplies the strictly positive exact full-slab residual. Since the slab occupation is nonnegative and finite almost surely, letting \(\alpha\to\infty\) in its Laplace transform proves (27). A finite nearest-neighbor component joining the two source supports still crosses the microscopic slab. The atom concerns zero limiting normalized occupation, not finite geometric avoidance.

## Verdict

Equations (1)–(27) pass with the clarified continuous-test and occupation conventions. The endpoint conclusion is conditional on the stated full Gaussian moment and covariance assumptions and uses finite free graphs throughout. The unweighted chi-square convergence is proved only at sufficiently small fixed strength; the weighted correction at every fixed strength follows from the exact nonnegative difference after identifying the occupation transform. No raw replica product, uniform large-strength inverse-density bound, microscopic screening estimate, or Gaussian exclusion is asserted or needed.
