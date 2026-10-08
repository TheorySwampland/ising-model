# Independent scope review of the fourth-batch report

Unit **Ising 3.3.8**, batch 04. Reviewed 2026-10-08 UTC.

**Final disposition: PASS after one explicit schedule clarification and one normalization wording clarification.** The entire report was read. Its final claims are faithful to the four frozen proofs and preserve the unresolved parts of the full problem.

Reviewed report: [`output/batch-04.md`](../output/batch-04.md).

- Initial reviewed SHA-256: `40a5e33797121985e3550ac7174bee966be3f58510e011cb0b62e6afa0a659fb`.
- Final approved SHA-256: `515e1df2517071bedfb309c9b2585c8905b5d815fc3e22c6584055aaaebbd45e`.

Only this review file was written by the reviewer. The report author made the two clarifications described below. Reversing exactly those two text changes reproduces the initial SHA-256, so there are no unreviewed intervening report changes. No checker was rerun.

**Role disclosure.** The reviewer authored CL and independently reviewed SS. This is an independent, nonauthor review of the aggregate report and its new consequence, not a claim to independently reprove the reviewer's own CL manuscript. CL has a separate full nonauthor review. The necessary RF and GD statements and their nonauthor review records were inspected at their source locations; their entire earlier prerequisite chains were not redundantly re-audited.

## 1. Corrections raised and verified

The first report stated the retained-curvature sufficient condition without defining which grid schedule makes the comparison error integrable with a first logarithmic weight. The old curvature proof does not supply that property for every merely legal or sublinear schedule. This missing quantifier was reported to the author before approval.

The final report now chooses, for any fixed `p>0` and all sufficiently large real `L`,

\[
 r(L)=\max\{2,\lfloor L/(\log L)^p\rfloor\},
 \qquad pN>2
\]

with a fixed remainder order `N`. It explicitly defines the curvature at fixed `r` before substituting the schedule, without differentiating the floor. These are precisely the assumptions in (5.8)--(5.10) of the frozen [`curvature-batch-02.md`](../work/curvature-batch-02.md). Under this choice the comparison error has the required weighted integrability, so B4.22 is a valid sufficient condition. Its truth in the original model is still not proved.

The second clarification replaces “cell volume normalization” by **periodic-cell volume `r^3` normalization** for `g_r`. This avoids confusing the period volume with the number `(r-1)^3` of interior sites. The displayed B4.17 coefficient was already correct and is unchanged.

## 2. Model, normalizer, and the physical fourth-defect statements

The opening restates the full prescribed problem, including fixed exponent and amplitude, all real meshes, strong tempered-distribution topology, all fixed real Schwartz mixed moments, non-Gaussianity, OS and clustering, the specified two-point kernel, and full Möbius covariance. It does not declare any of these still-unproved joint obligations completed.

The normalizer remains the original `Gamma_L` obtained from the compact nonnegative reference `psi`. The Gaussian function `g` is an observed probe. In particular `v_L=E X_L(g)^2` is bounded above and below but is not reset to one. The definitions of `D=v_L-Q`, the joint functional, and the Gaussian comparator preserve this convention throughout.

For B4.3--B4.7, the adopted object is the original zero-field nonnegative four-point weight, with repeated positions included. The repeated-site reductions in the report are correct. It is one fixed positive measure on ordered quadruples, and its inverse-square-scale Laplace transform compares genuinely different physical source profiles in one unchanged state.

The Hölder exponent and inequality direction in B4.4 agree with RF12. The lower bound comes from monotonicity of the unnormalized Laplace transform and fixed-ratio normalization control. The upper bound uses the enlarged scale `BL` and its bounded normalized defect. For `0<b<1`, apply the `1/b>1` comparison with base scale `bL`; this gives both directions of B4.5. No monotonicity of the normalized defect is asserted.

The moment-generating ratio for the auxiliary positive measure changes `L` to `sqrt(2)L`. Its logarithmic tail split gives the stated powers of `1+log(C_*/delta_L)`. Thus the derivative damping and Osgood conclusion concern each fixed compact physical log-scale interval and each fixed derivative order. The report correctly withholds summability on the entire scale axis.

For B4.8--B4.9, the original conditional Gaussianization keeps the random variance `Q`, and its negative fourth cumulant is exactly the displayed joint functional. The error exponent is

\[
 (\chi_r/\chi_{\lfloor L\rfloor})^{3/2}(r/L)^{3/2}.
\]

The report explicitly requires `r_n=o(L_n)` before claiming vanishing of that error and the resulting retained-response jets. On each physical interval the grid is fixed. Comparisons of arbitrary endpoint grids use the original defect as their common object and do not assert a distance estimate between the full predictor/variance joint laws. The positive-part and error placement is correctly delegated to RF27.

## 3. Signed probes, paths, and strong field topology

B4.10 uses the fourth defect of a **nonnegative coefficientwise envelope**, not the signed source's own fourth cumulant. The fixed-source Lee--Yang product, interpolation constant, and characteristic estimate are stated in the correct scopes. In particular, the report does not apply Lee--Yang directly to a signed ray or use an unproved higher-order tensor sign. It distinguishes the absence of a quadratic exponential factor for a bounded fixed source from a Gaussian factor in a scaling limit.

For fixed mixed moments, the stated `O(epsilon)` comparison follows from polarization, bounded envelope variance, and the moment partition formula, as in GD15--GD18. Covariance is exactly matched. The Gaussian-polynomial estimate retains the `delta_L` factor with its finite logarithmic power.

The extension to arbitrary Schwartz functions uses a separate spatial cutoff and the uniform higher source moments. The cutoff exponential `exp(16 M^2)`, the choice `M^2=(Lambda_L-1)/32`, and the arbitrary inverse-logarithmic tail rate match GD23--GD24. These are bounds on fixed probes, uniform on specified Schwartz bounded sets, not uniform estimates over the whole Schwartz space.

The same Gaussian lattice field is reused for all source and physical-scale evaluations. It therefore matches actual cross-scale covariances, rather than selecting a limiting covariance. Anchoring all physical profiles at `R` gives bounded Schwartz families for all prescribed finite jets. The report correctly distinguishes a time derivative of a characteristic function from the characteristic function of a path derivative; joint derivative evaluations can directly use the anchored derivative sources in GD22.

B4.15 states qualitative bounded-Lipschitz convergence of the whole `C^K` path laws along a vanishing-defect sequence. It gives no quantitative rate in that path metric. The required compactness comes from uniform higher Sobolev time moments, while finite-dimensional identification comes from the signed source estimates. Neither family must have a unique limiting covariance.

For the full field topology, the harmonic-oscillator eigenvalue multiplicity in dimension three has order `k^2`. A variance bound by `||A^m f||_2^2` therefore gives uniformly finite negative `n`-order second moments when `n>m+3/2`. The compact inclusion into the next weaker Hilbert space and its continuous inclusion into strong `S'` supply the stated common compact tightness sets. This is a strong-topology subsequence statement and does not identify covariance across subsequences.

## 4. Independent reconstruction of the additional Gaussianity criterion

The report adds the useful consequence that an already obtained reference-normalized field limit is Gaussian if and only if its `g`-probe fourth defect vanishes. I reconstructed this implication explicitly rather than treating it as a merely verbal restatement of GD.

Suppose `L_n -> infinity` and `X_(L_n)` converges in law in strong `S'` to a field `X`. Evaluation at every real Schwartz test is continuous. The inherited uniform moments of orders strictly larger than four give uniform integrability, so

\[
 \delta_{L_n}\longrightarrow -\kappa_4(X(g)).
\]

If `X` is Gaussian, its probe fourth cumulant is zero, proving one direction. Conversely, assume the limiting defect is zero. Then `Lambda_(L_n) -> infinity`. For any finite real Schwartz list and any fixed real coefficients, GD22 says that the characteristic function of the corresponding original linear combination differs by a vanishing quantity from the Gaussian characteristic function with its **current** covariance matrix. Uniform higher moments also pass all second mixed moments to the given field limit, so those current covariance matrices converge to the covariance matrix of that limit. Hence every finite Schwartz evaluation vector of `X` is centered Gaussian.

This is the defining finite-dimensional Gaussian property of the limiting random tempered distribution. GD21 and uniform higher moments give its Wick mixed moments as well. Since the original defects are nonnegative, a nonzero limiting defect is positive and is an immediate non-Gaussian witness. The criterion proves neither that a zero-defect sequence exists nor that a positive defect is bounded uniformly away from zero. It also does not select a covariance or a unique field law. Those limitations are explicitly retained in the report.

## 5. Geometry, source experiments, and the remaining normalization target

B4.16 correctly records the three kernels under the actual mixed grid boundary law. Their double positivity comes from conditional independent edge coins, monotonicity of the coin-averaged spin response, and spin FKG. It does not assume a mixed-boundary FK bond FKG theorem.

B4.17 has the exact coefficient

\[
 \frac{p}{4(1-p)\pi_c}\,r^{-3},
\]

with original FK internal-cluster row mass and boundary-edge multiplicities. The finite-energy corollary is of order `r^(-1)` and has factor `3p(1-p)^11/(2 pi_c)`. It is strictly positive but supplies no growing critical mass estimate. The report does not replace the actual boundary law with a free-cell susceptibility or promote a mass-weighted logarithmic-radius identity into a paid localization bound.

B4.18--B4.20 preserve the final tilted law `nu` in every conditional innovation and expectation. The endpoint entropy expansion gives `2(S_r+S_s)/3`, and the divisibility comparison gives its `4S_s/3` upper budget. The physical error has the correct cubic source displacement and `q^(3/2)(s/R)^(3/2)` factors. The no-level-count telescope holds for fixed experiments and nested observations. It is not a physical time contraction. The report distinguishes these source-experiment entropies from potentially singular pushforward laws of the unperturbed distribution-valued fields at different lattice meshes.

Finally, with the clarified schedule in Section 1 of this review, B4.22 implies weighted absolute integrability of the actual second derivative of `log Gamma_(e^t)`. One integration gives a finite limiting slope; the first moment of the curvature makes the difference from that limiting linear function converge to a finite constant. Exponentiating yields a finite positive amplitude. This checks the sufficiency assertion while preserving the extra obligation to place the limiting exponent in the requested interval. The estimate itself is unproved. B4.6 bounds a fourth-defect response and does not supply this two-point curvature bound.

The log-periodic positive-measure example is correctly labeled as a limitation of abstract Laplace structure, not a counterexample to the critical cubic Ising model. The report does not turn any grid consistency, positive information loss, or finite calibration into a fixed pure power, a positive non-Gaussian gap, full-sequence uniqueness, or complete conformal covariance.

## 6. Frozen identities, exact-count audit, and review independence

The proof identities checked for this report are:

| Proof | Final SHA-256 |
| --- | --- |
| RF | `34dff8a5a753d019c55431fd6dc9ecb555582bdcf1bd956ff6008d143b591d89` |
| GD | `9f3c2ecfed76d8f7273e91eb7cea06b952321d1442c5a482c4a2b00581913a8d` |
| CL | `b5a6eb0bf4ec7a0a7de7395bf0834b54f5129db01fcda5e60756bb923bf4c0cf` |
| SS | `bcbba13cda71631170a435bce79ed12a43251214bea19d15d11304192fbd44b0` |

Reading the four saved result JSON files gives `301 + 504 + 5824 + 249 = 6878` exact assertions. SS separately records three floating bridge readouts. The report keeps these categories separate and describes all four programs as finite algebra calibrations, not estimates of the critical temperature or exponent. This metadata check did not execute any mathematical checker.

The report's role disclosure matches the review records: RF's new derivation has a nonauthor review; GD's reviewer authored RF/FT antecedents but not the new GD deductions, and that overlap is disclosed. CL's final one-backslash typesetting repair is covered by the reviewer's reverse-byte identity check. Team-internal nonauthor reconstruction is not presented as external peer certification. The source distinctions for other units are preserved, with no peer heat-bath, source-current, or complete-graph comparison silently substituted for an original cubic physical-scale estimate.

The final report is approved within these explicit limits. The full unit problem remains open.
