# Read-only checkpoint: the published FO fixed-order Hilbert–Schmidt inputs

8 October 2026. This note prepares a later independent review. It does not develop a new Gaussian reference, Mehler identity, strength-coupling argument, or posterior-tail theorem. No manuscript or repository file is changed.

## FI1. Exact published source and reading scope

Batch 44 commit: 0521c6ce300193d6b20476b7a6943584afec9411. All paths below are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/.

| Source | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| work/fixed-odd-degree-binder-budget.md | 27308 / 370 | 62e15d5c89d40906138edc6dde384d68bd8e0428c2895c3309a79917cafde9e7 | 86757448b5cd6219ddf1c062a62f7247c12813b3 |
| work/review-fixed-odd-degree-binder-budget.md | 21416 / 101 | ecc7866ddbe8e13530937d9176eccc0efb5b0100c182e178efcff13aeba40ed7 | d8b9b2f9264335980178b025f36380746bc3f8f8 |
| work/review-fixed-odd-and-positive-root-chain.md | 11765 / 87 | 1729b94aa30eb349a9b7bfa95081389175a7cb0cd619f4eed20d3b7f08d942e9 | d5b270f6201097f58a49303c13b203bbaf49ab3e |
| input/fixed-odd-source-audit.md | 7747 / 69 | 39b45b68dbb6124b9566ce824aa93478d3109382363d40c19efc922fb45e1dbb | 8ba6d1038e7164f77b4c7969443cbbd1cf4f3e50 |

I read the entire published FO author, the complete 44 source audit, its coordinating review, and the complete FO independent review, including its long paragraphs. I independently reconstructed the FO4–FO22 route needed below. Historical upstream primary-reading boundaries remain as in the source audit; this is not a new full review of every cited paper. No checker or PASS label is substituted for those derivations.

The exact historical FO author was 26886 bytes, SHA256 65dd8ec7c6eddb3aada3f592bccbe5937e5a3c7b9a717063c484e861b0aaf336. Published status/provenance changes leave the mathematics unchanged, as recorded in the batch manifest. CJN coupling monotonicity and the conditional labeled root-spectator hypothesis are explicitly not FO premises.

## FI2. Norm conventions and the three spatial estimates

Work in the actual infinite-volume critical free zero-field nearest-neighbor law on the original SQ sequence. Use the original Gaussian w, W=sum w, X=sum w sigma, lambda=E[X sigma_0], V=EX^2 comparable to W lambda, and delta=-kappa_4(X)/(2V^2). Every sum below is over ordered physical indices and includes every repeated index. It is not an unordered distinct-feature sum.

For every fixed integer m at least two, the published estimates are:

\[
\sup_i\sum_{x_1,\ldots,x_{2m-1}}\prod_jw_{x_j}
 |\kappa_{2m}(\sigma_i,\sigma_{x_1},\ldots,\sigma_{x_{2m-1}})|^2
\le C_m\lambda^{2m}/W; \tag{FI1}
\]
\[
\sum_{x_0,\ldots,x_{2m-1}}\prod_{j=0}^{2m-1}w_{x_j}
 |\kappa_{2m}(\sigma_{x_0},\ldots,\sigma_{x_{2m-1}})|^2
\le C_m\lambda^{2m}; \tag{FI2}
\]
\[
A_m(\mathbf x)=\sum_z w_z
 |\kappa_{2m}(\sigma_z,\sigma_{x_1},\ldots,\sigma_{x_{2m-1}})|,\qquad
\sum_{\mathbf x}\prod_jw_{x_j} A_m(\mathbf x)^2
\le C_m W\lambda^{2m}\delta^{1/(m+1)}. \tag{FI3}
\]

FI1 is FO17 at author lines 182–188; FI2 is FO18 at lines 189–195; FI3 is FO22 at lines 232–244. The absolute value is inside the source sum in FI3. The constants may grow with m. The covariance case m=1 is excluded: it has its separate infrared square bound and cannot be assigned FI1 or FI2.

## FI3. Verification of the needed proof

The finite moment recursion and pair lower comparison imply FO4 even at repeated physical marks, by the auxiliary-leaf construction. In the even-block cumulant expansion, fix a forbidden formal pair. For any partition of the remaining labels into r blocks, its pure-pair contributions have coefficient (-1)^r r!+r(-1)^(r-1)(r-1)!=0. Every term left after cancellation is bounded by perfect matchings avoiding the chosen pair. This proves the absolute FO7 bound without assuming signs of all higher mixed cumulants.

Threshold matching weights at the minimum, over forbidden edges, of the largest avoiding weight. One chosen matching and an avoiding matching for each of its m edges give at most m+1 matchings with empty total edge intersection. The fractional square product has weighted vertex degrees two and each individual edge exponent at most 2-2/(m+1). This is not the false two-disjoint-matchings assertion.

The SQ covariance envelope supplies the prefactor (lambda/W)^(2m) for an unrooted cumulant square. The strict subset margins of the fractional graph are preserved after multiplying all exponents by 1+1/(2m). In the discrete minimum-spanning-tree proof, every ordered-prefix exponent is the sum of the strict margins in the corresponding forest components. Dyadic leaf integration is uniform with one physical root fixed; long edges occupy one unconstrained bin, and physical coincidences occupy the innermost bin. Integrating 2m-1 weighted indices yields FI1; integrating the root yields FI2.

For the source fold, first sum the absolute forbidden-edge inequalities with w_z, and only then apply the matching minimum. Each matching contains one source potential F_i bounded by lambda. Its total exponent in the fractional square product is exactly two. Removing the formal source vertex therefore leaves prefactor lambda^2(lambda/W)^(2m-2), with the same strict cluster margins. Thus

\[
a_m=W^{m-1}\lambda^{-m}A_m
\quad\hbox{has uniformly bounded }L^{2+1/m}(\mu^{2m-1}),\quad \mu=w/W.
\]

For its L1 mass, the exact moment-cumulant identity gives pointwise absolute full cumulant at most W_pairing-S_moment plus proper even-block products of absolute cumulants. Ordinary Wick domination makes the first difference nonnegative pointwise. Summing one common positive coefficient array on all labels turns it into a scalar moment deficit. The corrected positive-source Lee–Yang product gives that deficit at most C_m V^(m-2)D. Finite partition induction and D at most 2V^2 give the same bound for the full absolute cumulant mass T_m. Consequently integral a_m is at most C_m delta. This uses no inference of coefficientwise domination from a scalar polynomial inequality.

Hölder interpolation between L1 and L^(2+1/m) gives integral a_m^2 at most C_m delta^(1/(m+1)). Restoring W and lambda gives FI3 exactly.

## FI4. Direct Hilbert–Schmidt translation

Let s_i=alpha w_i/lambda and u_i=sqrt(s_i) sigma_i. Define Hilbert–Schmidt norm in the ordinary ordered tensor power of ell^2 of the physical sites: the norm square is the sum of the squares of every ordered component, with no factorial.

For the unrooted order-2m cumulant tensor K_2m of u, multilinearity and FI2 give

\[
\|K_{2m}\|_{\rm HS}^2
=(\alpha/\lambda)^{2m}\sum_{\mathbf x}\prod_jw_{x_j}|\kappa_{2m}(\mathbf x)|^2
\le C_m\alpha^{2m}. \tag{FI4}
\]

Let Y=sum y_z sigma_z in this same spin law, with deterministic coefficients satisfying 0 at most y_z at most w_z. Then

\[
|\kappa_{2m}(Y,\sigma_{x_1},\ldots,\sigma_{x_{2m-1}})|
\le A_m(\mathbf x).
\]

Hence its rooted order-(2m-1) tensor C_2m-1(Y) obeys

\[
\|C_{2m-1}(Y)\|_{\rm HS}^2
\le C_m\alpha^{2m-1}W\lambda\,\delta^{1/(m+1)}
\le C'_m\alpha^{2m-1}V\,\delta^{1/(m+1)}. \tag{FI5}
\]

This simple domination actually needs only |y_z| at most w_z, by the triangle inequality. It does not invoke a signed-source Lee–Yang theorem: the source producing delta and the absolute majorant remains the original positive X. A bound |y_z| at most Lw_z instead costs L^2 in FI5. No claim about the sign of any regression coefficient is made here.

If a convention includes factorial normalizations for a symmetric tensor or Fock component, divide FI4 and FI5 by the corresponding factorial explicitly. If a coordinate contraction is applied, its tensor operator norms must also be accounted for. The displayed bounds themselves are the raw ordered Hilbert–Schmidt budgets, not a statement of Fock-tail summability.

## FI5. Necessary boundaries for later use

Coefficient domination means a bound on the deterministic source array. A pointwise random-variable assertion Y at most X would not imply it. The same-law condition is essential: a posterior or externally tilted spin law is not automatically covered by these zero-field cumulant estimates. A proposed calibrated Y_1 must establish its own coefficient bound before FI5 is applied. The signed random full-mask linear residual in FO27 is controlled there by a different outside/inside calculation, not by a claim that its source coefficients lie between zero and w.

The delta in FI5 is always delta of X_w. Replacing it by the fourth deficit of Y is not justified by the domination argument. FI4 is exactly the published unrooted FO18 bound and contains no delta factor. No new strengthening of that input is proposed in this checkpoint.

Each degree is fixed before all limits. Finite algebra first takes the containing free box to infinity at fixed finite source and observation supports; positive summable source truncations are removed at fixed R. FO's actual spatial estimates concern that infinite free state. Only afterward does R move along the fixed SQ sequence. The bounds include all microscopic coincidences and therefore require no later deletion of tensor diagonals.

Neither the constants C_m nor the exponent 1/(m+1) are uniform in degree. Neither FI4 nor FI5 licenses an infinite-order sum, an exchange of degree and scale limits, or a replacement of the covariance trace budget by C alpha^2. This checkpoint verifies only the published fixed-order inputs for a future separately authored argument.
