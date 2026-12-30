# Coordinating audit: full output density and finite smooth bulk records

Ising 3.3.3, batch 47, 8 October 2026. This batch adopts [BD](binder-sensitive-output-density.md), [LC](smooth-common-linear-record-compactness.md), and [CI](cp17-and-matched-posterior-interface.md), with their complete [BD](review-binder-sensitive-output-density.md), [LC](review-smooth-common-linear-record-compactness.md), and [CI](review-cp17-and-matched-posterior-interface.md) reviews. The exact originals and role boundaries are in the [source audit](../input/density-and-record-source-audit.md) and [frozen archive](../input/density-and-records/frozen-manuscripts.json). Root authored BD, suggested the LC research direction, and authored the earlier MP input. This coordinating check is not counted as an additional wholly nonparticipating review.

## 1. Full original output density: the accepted BD statement

Keep the actual infinite critical free nearest-neighbor state, the existing SQ sequence, the original Gaussian source \(w\), \(X=\sum w\sigma\), \(W=\sum w\), \(\lambda=E[X\sigma_0]\), \(V=EX^2\asymp W\lambda\), and \(\delta=-\kappa_4(X)/(2V^2)\). The original diagonal Gaussian precision is \(s_x=\alpha w_x/\lambda\); the full output law is \(p_{R,\alpha}\). Its comparison \(Q_{R,\alpha}\) is the Gaussian law with exactly the same covariance \(I+A\), \(A=\sqrt S G\sqrt S\). For every fixed \(m\ge2\), uniformly over finite observation windows and then the complete countable output,

\[
\chi^2(p_{R,\alpha}\Vert Q_{R,\alpha})
\le C_m\alpha^4\delta_R^{1/(m+1)}
+C\alpha^3 3^{-(2m+1)},\qquad 0<\alpha\le\alpha_0\le1/64.
\]

On any subsequence of this same SQ list with \(\delta_R\to0\), this gives uniform chi-square, total-variation and both relative-entropy convergence over that entire small-strength interval. The review's separately attributed RD14 observation also follows directly: divide the displayed bound by \(\alpha^3\), bound the remaining first power of \(\alpha\) by \(\alpha_0\), take the scale limit at fixed \(m\), and then let \(m\to\infty\). Thus the adopted direct consequence is

\[
\sup_{0<\alpha\le\alpha_0}
\frac{\chi^2(p_{R,\alpha}\Vert Q_{R,\alpha})}{\alpha^3}\longrightarrow0.
\]

The original author states a weaker correct consequence; the mathematical body is preserved, and RD14 remains explicitly attributed to its reviewer. No such Binder-vanishing subsequence is asserted to exist.

The decisive fixed-order input is an unrooted strengthening of the already proved FO geometry. For \(r\ge2\), normalize \(F=(W/\lambda)^r|\kappa_{2r}|\) on \(\mu^{2r}\), \(\mu=w/W\). The complete same-positive-source absolute mass budget gives \(\int F\le C_r\delta\); the strict fractional-matching cluster bounds give \(\int F^{2+1/r}\le C_r\), including all physical coincidences and the Gaussian tails. Holder interpolation gives \(\int F^2\le C_r\delta^{1/(r+1)}\), hence \(\|\kappa(u^{\otimes2r})\|_{\rm HS}^2\le C_r\alpha^{2r}\delta^{1/(r+1)}\). The covariance order \(r=1\) is excluded.

In finite whitened coordinates, the likelihood's exact generating function is \(e^{-t^\mathsf THAHt/2}Ee^{t\cdot Hu}\), \(H=(I+A)^{-1/2}\). Its covariance blocks cancel. Every fixed nonconstant coefficient consists only of even cumulant blocks of size at least four, so the preceding tensor bound controls all degrees through \(2m\). This is a finite Taylor-coefficient calculation, without an assumed uniform complex convergence radius.

For the complete tail, the stronger original precision \(4S\) gives the exact density transfer \(\nu_1=\Gamma_M\nu_4\), with \(\|M\|^2\le17/65\). MG gives \(E\nu_4^2-1\le C\alpha^3\); subtracting one is essential. Hermite orthogonality then bounds the weighted nonconstant sum \(\sum_{n\ge1}3^n\|D_n\|^2/n!\le C\alpha^3\). There is no target residual here, so the separate MP gradient correction is not part of this identity. There is also no hypercontractive step needed for the BD density tail.

At each fixed width the unwhitened window likelihoods form a martingale under one consistent countable Gaussian reference. MG's uniform third moment gives convergence in \(L^2\). The resulting chi-square limit is for the complete output, beyond finite cylinders. TV is at most half the square root of chi-square; the forward entropy is at most chi-square; the reverse entropy is at most \(C\sqrt{\chi^2}\) by the matched inverse second moment and \(|\log x|\le|x-1|(1+x^{-1})\). Outer free volumes precede the infinite-state FO estimates. No higher-cumulant domain monotonicity is invoked.

## 2. LC supplies actual uniform spatial approximation

LC's spatial theorem has a wider, elementary covariance scope: a centered translation-invariant \(\{-1,1\}\)-valued spin law with nonnegative positive-definite covariance \(g\), \(g(0)=1\), every real \(R\ge1\), and \(0<\alpha\le\alpha_0<1\). The spin-valued hypothesis matters for the erasure diagonal identity. The theorem does not need SQ, a critical exponent, or Gaussianity of the spin law.

Poisson summation gives the pointwise periodized-Gaussian inequality \(\widehat w_{cR}\le c^3\widehat w_R\) for \(c\ge1\). Integrating against the positive spectral measure of \(g\) proves \(\lambda_{cR}\le c^3\lambda_R\). The positive-definite convolution has its maximum at zero, so \(G*w_R\le\lambda_R\). Completing the square in \(\sum_iw_iw_{i-z}\), with a shifted lattice Gaussian lower bound, proves \(V_R\asymp W_R\lambda_R\) uniformly for all real widths.

Define the positive row contraction \(T_Rh=\lambda_R^{-1}G*(w_Rh)\). Shifting the summation variable, followed by \(|w_{i+e}-w_i|\le CR^{-1}w_{\sqrt2R}(i)\), gives

\[
\operatorname{Lip}_R(T_Rh)\le\operatorname{Lip}_R(h)+C\|h\|_\infty.
\]

The bounded Neumann representative \(H_R=(I+\alpha T_R)^{-1}T_R1\) therefore has uniform sup and physical-scale Lipschitz bounds. The exact full regression coefficient obeys

\[
\frac{b_R(i)}{\sqrt{V_R}}
=\sqrt\alpha\sqrt{\frac{W_R\lambda_R}{V_R}}\sqrt{\mu_R(i)}H_R(i).
\]

Multilinear interpolation, fixed smooth partitions on increasing compact balls, and uniform Gaussian tails approximate this profile in \(L^2(\mu_R)\). The same fixed countable family of smooth tests consequently gives

\[
\lim_{k\to\infty}\sup_{R\ge1,\ 0<\alpha\le\alpha_0}
\frac{q_R-q_{R,k}}{\alpha V_R}=0.
\]

The common score \(q\) belongs to the deterministic linear span. The full erasure record includes its random mask and may support better mask-adaptive predictors. LC preserves the original statistic \(Y_i^E=(1+s_i)B_i\sigma_i/\sqrt{s_i}\), whose covariance is exactly \(I+A\). Replacing it by ordinary smooth count coordinates is the exact identity LC24 after enlarging the fixed test family; the \((1+s_i)\) factor is retained.

## 3. Fixed finite noise and the LC–CI composition

For every fixed linearly independent finite test family, its covariance is bounded below by the deterministic discrete Gaussian Gram matrix, which tends to a positive matrix. Hence it is at least \(c_kI\) for all sufficiently large \(R\). If \(a\) is the optimal finite linear coefficient, \(\|a\|^2\le q_{R,k}/c_k\le\alpha V_R/c_k\). Using that same coefficient on the record plus independent \(\varepsilon\eta\) raises its mean-square loss by exactly \(\varepsilon^2\|a\|^2\). This proves LC25–LC26 directly, with no uniformity in \(k\) claimed.

The old-unit LC reviewer had supplied that elementary noise interface before LC was written. The review states this participation precisely. Its new spatial review LC1–LC24 is nonparticipating. Root independently checked the above noise calculation; moreover the identical normalized formula CI8 received the separate complete native nonauthor CI review. These roles cover the mathematical chain without describing the entire LC review as wholly nonparticipating.

LC's uniform statement supplies the exact previously isolated premise CI7. One may enlarge its fixed test family by any countable dense smooth family and by the LC24 auxiliary count tests; increasing the finite spans preserves its approximation. There is no selection of tests from the sampled record. For the original positive target and full bulk record, combine MP with the finite noisy linear trial to obtain

\[
0\le\frac{P_R-P_{R,k,\varepsilon}}{V_R}
\le\frac{P_R-q_R}{V_R}
+\frac{q_R-q_{R,k}}{V_R}
+\frac{\alpha\varepsilon^2}{c_k}.
\]

At fixed positive sufficiently small \(\alpha\), on the same SQ subsequence with \(\delta_R\to0\), take the scale limit first, then \(\varepsilon\downarrow0\) at fixed \(k\), and finally \(k\to\infty\). MP, LC, and the explicit noise loss remove the three terms, respectively. The stronger normalization by \(\alpha^3V_R\) is also valid at fixed \(\alpha\), exactly as in LC29. The full nonlinear finite-record posterior dominates the linear trial; the target remains the one positive spin-linear variable.

## 4. Actual joint finite-record limits and their posterior identification

CI supplies the missing finite-coordinate identification in the same normalization \(\Xi_R(f)=\sum_xf(x/R)\sigma_x/\sqrt{W_R\lambda_R}\). Every fixed compact profile is bounded in absolute value by a constant times the full Gaussian source. Nonnegative covariance and ordinary Wick domination give uniform second and fourth moments. The factor \(c_R=\sqrt{W_R\lambda_R/V_R}\) remains in a fixed compact positive interval. A countable product tightness argument therefore extracts the target, all declared spin tests, and this factor jointly, within any given SQ subsequence. Fixed products are uniformly integrable. Neither a unique covariance limit nor a fixed power normalization is assumed.

The Gaussian record decomposes exactly as \(Z_R^G(h)=\sqrt\alpha\,\Xi_R(wh)+W_R(h)\), with independent Gaussian noise and deterministic Gram matrix. In the matched erasure record, the centered conditional noise summand is

\[
\sqrt{\frac{\lambda_R}{\alpha W_R}}h(x/R)
\big[(1+s_x)B_x-s_x\big]\sigma_x.
\]

It has spin-independent total conditional covariance equal to the same Gram matrix. Its maximum absolute size tends to zero at every fixed strength, because \(\lambda_R\le CR^2\) and \(W_R\asymp R^3\). The conditional characteristic-function expansion has summed third-order error bounded by that maximum times the total variance. The logarithm error is bounded by maximum single variance times total variance. Both vanish uniformly over spin configurations, proving stable convergence to independent Gaussian noise. The fourth-moment bound for independent centered sums supplies uniform integrability. This proves equality of the two finite joint record limits, not equivalence of the two complete experiments.

Root freshly fetched and read all 264 LF of the exact peer CP paper at [2476bd3b](https://github.com/TheorySwampland/ising-model/blob/2476bd3bd8f67b3aae633737a2f670c71f161088/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md), blob 6502f046c222f34dda3718408c8605705b318bc5. CP12's fixed-noise numerator and density converge locally uniformly; the limiting density is strictly positive on every compact set, and tight tails control the remaining integral. For the unbounded linear target, continuous clipping and uniform fourth moments transfer this continuity by conditional-expectation contraction. Increasing limiting coordinates then identify the complete bulk linear-target posterior energy via the preceding three-term bound. This is the CI6 use of CP6/CP12, with their measurability and limit assumptions retained.

## 5. Adopted scope and successors

Root read the complete BD author 224 LF and complete review 208 LF; LC author 296 LF and complete review 130 LF; CI author 197 LF and complete review 155 LF. A truncated middle of the LC review was separately reread. The frozen identities were checked against actual source bytes. CI's native reviewer did not participate in its new finite-record or stable-noise proof, while clearly disclosing authorship of several older inputs. The author/reviewer roles, primary-reading limits and navigation-only adoption changes are explicit in the [manifest](../input/density-and-record-source-manifest.json).

CI's signed spin-linear modifications are accepted as the precisely stated extension: retain the original \(V_w,\delta_w\), use the absolute target envelope in DSS and FO, bound the residual coefficients through \((I+K)^{-1}\) in the weighted sup norm, and use that same envelope in the erasure telescope. This does not state a smooth-profile compactness theorem for arbitrary width-dependent signed coefficients, nor does it prove sufficiency for every nonlinear target.

The combined LC–CI result closes the same-bulk, same-positive-linear-target finite-record gap left in MP. The original CP17 still concerns retained separating-boundary/plane records, their own compatible coordinates, and every bounded-Lipschitz target. Full bulk coordinates are not automatically measurable in that retained record. Complete-boundary-to-sparse recovery remains a separate projection loss. No native positive Binder amplitude, unique fixed-power field, or full conformal covariance is obtained.

The new all-strength Fisher/moment density candidate and general-target Gaussian/erasure candidates are separate successors, still outside this batch's adopted claims. Their proofs must be independently reviewed and published in their own natural batch. The [actual batch 46 receipt](../input/publication-batch46.json) is archived here; the mathematical sources used above are already fixed, and no reply from the Forum is assumed.
