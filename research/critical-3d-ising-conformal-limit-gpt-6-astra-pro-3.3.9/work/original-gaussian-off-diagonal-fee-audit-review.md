# Complete nonauthor review of the original Gaussian off-diagonal fee audit

Unit Ising 3.3.9. Date 2026-10-12 UTC. Reviewer: /root (Lacia). This is a complete nonauthor, nonblind review of SFA-author-v1 by /root/repeated_sector_bounds. Root assigned the original-state source check and received the author's conclusions, but supplied none of the convolution, fee-equivalence, trace-ratio, or necessary-condition proof steps before the freeze. This is one review of SFA. It is not another OGM review and adds no review vote to the imported BQC, NB, susceptibility, or infrared manuscripts.

**Verdict: PASS for all SFA1–SFA14 and their unnumbered proofs, with zero required mathematical, normalization, scope, or attribution corrections.** This accepts a deterministic original-state fee audit. It does not establish the unpaid scale-uniform bubble upper bound or an infinite joint observation theorem. The author's exact frozen manuscript and freeze record remain unchanged.

## 1. Actual reviewed objects and reading

The two objects actually read and independently whole-hashed are:

| Object | UTF-8 bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| original-gaussian-off-diagonal-fee-audit.md | 23,621 / 270 / 0 | c80a7edbc71ff23f2fadeacf72546227b8bfadd87963360db1c8fbc8203634bc | 9a55d0a7f9c0c13547586f58da9035cadf48fa1a |
| original-gaussian-off-diagonal-fee-audit-author-freeze.json | 8,722 / 151 / 0 | 866a103cd054c34e4ee38fa831bda6dd07eb636699de58bbc7629af64ef3688c | a23178c05742dab26d849562ca336f664aba64c7 |

The complete 270-LF manuscript and complete 151-LF freeze were read in one untruncated return. All fourteen numbered displays, every intermediate formula, fixed-state qualification, source paragraph, and non-claim were included. Subsequent independent hashing also checked every source identity in the freeze and the two protected OGM identities.

The source readings below were actual semantic readings. A combined return initially truncated the middle of the BQC review. The missing material was not inferred from its title or verdict: the entire review was then read again in the complete consecutive ranges 1–130 and 131–239. This review only records the resulting completed reading.

## 2. SFA1–SFA4: exact original rate and operator contract

The state is the prescribed fixed critical free, zero-field, nearest-neighbor Ising state on Z^3. The positive coupling is fixed; constants may depend on it. All source scales are real R>=1. The Gaussian source, the infinite-state two-point function, and the original rate q_R=w_R/F_R(0) are kept literally.

At each fixed R, Gaussian summability and 0<=G<=1 give finite W_R, W_{2,R}, lambda_R, V_R, B_R and the double quadratic sum. Since lambda_R>=G(0)w_R(0)=1, no normalization denominator vanishes. The covariance matrix A_R is a well-defined Hilbert–Schmidt kernel; its squared Hilbert–Schmidt norm is bounded by lambda_R^{-2}W_R^2. Its symmetry follows from evenness of G.

For the potential maximum, positive definiteness supplies a finite positive spectral measure for G. The Gaussian Fourier transform is nonnegative. Thus the triangle inequality in the spectral integral gives |F_R(x)|<=F_R(0). Its real-space definition gives F_R(x)>=0. There is no use of rotational invariance, a spectral density, or radial monotonicity of an inhomogeneous deleted model.

With v_x=sqrt(w_R(x)), direct multiplication gives (A_R v)_x=v_x F_R(x)/lambda_R<=v_x. The weighted Schur test is valid even though an inverse lower bound for v is unavailable. For finitely supported u, apply
\[
 2|u_xu_y|\le |u_x|^2v_y/v_x+|u_y|^2v_x/v_y
\]
termwise against A_R(x,y)>=0, sum, and obtain |\langle u,A_Ru\rangle|<=||u||_2^2. Completion proves the operator bound. Covariance positivity separately proves positive semidefiniteness. Also q_R(x)F_R(x)<=w_R(x) exactly.

Evenness gives the Gaussian cosh identity
\[
 F_R(x)=w_R(x)\sum_zG(z)w_R(z)\cosh(x\cdot z/R^2)
 \ge\lambda_Rw_R(x).
\]
Multiplying by w_R(x) and summing proves
\[
 \lambda_RW_{2,R}\le V_R\le\lambda_RW_R.
\]
Both Gaussian masses are comparable to R^3 uniformly for real R>=1. Therefore V_R/W_{2,R} is comparable to lambda_R, but it is not identical to it. SFA does not exchange the two observation rates or import a probability law normalized by the other number. The three-dimensional W_{2,R} is explicitly distinguished from BQC's two-dimensional plane mass.

## 3. SFA5–SFA7: the convolution and exact off-diagonal criterion

Completing the square gives
\[
 |x|_2^2+|x-z|_2^2=2|x-z/2|_2^2+|z|_2^2/2.
\]
The Gaussian product therefore has precisely the exponent -|z|_2^2/(4R^2), with the remaining centered sum Theta_R(z/2). In one dimension, the interval of radius R about any real center contains at least cR integers, whose weights are at least e^{-1}; a shell comparison gives the upper bound CR. The product gives cR^3<=Theta_R(a)<=CR^3 uniformly in both R>=1 and real a. No lattice-center restriction is needed.

All terms are nonnegative, so the displacement reindexing is Tonelli. Removing x=y is exactly removing z=0, before making any estimate. The resulting sum is
\[
 \lambda_R^{-2}\sum_{z\ne0}
 e^{-|z|_2^2/(4R^2)}\Theta_R(z/2)G(z)^2.
\]
Consequently it is comparable to R^3(B_{\sqrt2R}-1)/lambda_R^2, with both upper and lower constants uniform in R. This confirms the width sqrt(2), the diagonal subtraction, and both directions of SFA6.

The width comparison is also reproduced correctly. For two independent spin copies the product field has two-point function G^2, giving a positive finite spectral measure mu_2. The displayed Poisson formula contains its exact (2pi)^{3/2}R^3 factor. Termwise Gaussian comparison at gamma R gives
\[
 \widehat w_{\gamma R}\le\gamma^3\widehat w_R,\qquad\gamma\ge1.
\]
Integration against the same mu_2 and real-space monotonicity give B_R<=B_{\gamma R}<=gamma^3B_R. No extra Haar factor, density assumption, or regular variation is inserted.

The onsite subtraction can be compared uniformly with B_R because the model has a fixed positive adjacent coupling. Finite free GKS allows removal of every other edge, yielding G(e_1)>=tanh(J_c)>0 after the prescribed infinite-volume passage. The six axial neighbors give
\[
 B_R-1\ge 6e^{-1/2}G(e_1)^2=:b_*>0.
\]
Thus B_R<= (1+b_*^{-1})(B_R-1). Together with the width bound, this proves
\[
 \mathcal S_R\asymp \frac{R^3B_R}{\lambda_R^2}
\]
for this fixed model on every real R>=1. This comparability immediately proves both directions of the stated uniform-fee equivalence. Uniform constants over a family whose coupling tends to zero are not claimed.

The warning about Cauchy–Schwarz is correct:
\[
 \lambda_R^2\le W_RB_R
\]
bounds the required ratio from below. It cannot pay the required upper bound. Gaussian completion, width comparison, and the existing NB13 logarithmic application are credited to their actual antecedents; SFA's contribution is their exact application to OGM's removed-diagonal fee and its source boundary.

## 4. SFA8–SFA9: full trace versus the removed diagonal

Because A_R is symmetric Hilbert–Schmidt, tr(A_R^2)=sum_{x,y}A_R(x,y)^2. At x=y the Ising normalization G(0)=1 gives precisely sum_xq_R(x)^2=W_{2,R}/lambda_R^2. No count of unweighted sites appears.

Dividing this diagonal by the positive off-diagonal fee and using SFA6 and W_{2,R}<=CR^3 gives
\[
 0\le\frac{\operatorname{tr}(A_R^2)}{\mathcal S_R}-1
 \le\frac{C}{B_R-1}.
\]
The critical bubble-divergence input is stated for this same original state. Monotone convergence as real R increases turns the infinite unweighted bubble into B_R->infinity. Therefore the ratio tends to one. This is a relative comparison of deterministic fees; it does not prove either fee diverges or stays bounded.

The comparison is compatible with OGM's growing complete-graph examples. Those examples have different graph/state families, in which the diagonal can carry the extensive contribution. SFA explicitly refrains from turning a fee comparison into a statement about the size of the actual joint likelihood.

## 5. SFA10–SFA11: all-scale inputs give only a growing envelope

The comparison lambda_R asymp chi_floor(R) is correctly justified for the original infinite-state covariance. On the cube of radius floor R the Gaussian is at least e^{-3/2}. Outside that cube, integer lattice coordinates satisfy |x|_infty>R; compare G(x) by MMS with all points in the cube of radius floor(R/3). This gives G(x)<=C R^{-3}chi_floor(R). The full exterior Gaussian mass is O(R^3). Bounded radii only change fixed constants.

The completely read baseline susceptibility derivation uses the exact Duminil-Copin–Panis reflected inequality and the original MMS/infrared bounds. Its radial comparison, interpolation H_N<=C sqrt(chi_N), and inequality
\[
 n^3\le C\{\chi_{4n}^2+n\chi_{4n}^{3/2}\}
\]
give chi_N>=cN^{4/3}; infrared gives chi_N<=CN^2. The distinction from the susceptibility of a moving free box is retained.

The strict-growth note separately uses the sliding inequality. Its refined interpolation
\[
 H_N\le H_K+C\sqrt{(\chi_K/K^2)\chi_N}
\]
is uniform in K<=N, including its optimized-cutoff endpoint case. If chi_N/N^{4/3} stayed bounded on a subsequence, the sliding input would imply chi_N/N^2->0 on every large scale. The interpolation would then give H_N=o(sqrt(chi_N)). Substitution in the reflected inequality contradicts that bounded subsequence. Thus the imported strict conclusion is chi_N/N^{4/3}->infinity, without an asserted rate.

The fully read own IR reconstruction supplies the original-state sliding input with its safe frequency cutoff, exact Poisson scale, Jacobian, and critical free limit. The note does not simply quote the erroneous factors in the literal printed primary derivation. It proves the needed spatial power (L/ell)^2, keeping the additive ell^{-3} term before absorption. This review uses that corrected proof and the primary theorem's stated scope; it does not claim a new complete audit of the whole primary paper.

The pointwise bound G(x)<=C(1+|x|_infty)^{-1} gives
\[
 B_{\sqrt2R}\le C\sum_{r\ge0}e^{-r^2/(4R^2)}\le CR
\]
after shell cardinalities cancel the squared power. Combining it with SFA6 gives
\[
 \mathcal S_R\le C R^4/\lambda_R^2=o(R^{4/3}).
\]
The exponent is correct: lambda_R^2/R^{8/3}->infinity. The little-o term is not bounded by a scale-independent constant and is not reported as such.

The qualitative B_R/lambda_R->0 deduction also retains the correct limit order. For each fixed epsilon>0 take a fixed finite head outside which G<=epsilon. Then B_R<=C_epsilon+epsilon lambda_R. First let real R increase using lambda_R->infinity, then let epsilon decrease. This yields only \mathcal S_R=o(R^3/lambda_R). No unknown rate is imported.

## 6. SFA12: stronger susceptibility is only a necessary condition

If the unproved uniform-fee upper bound were true, SFA7 would imply
\[
 \lambda_R/R^{3/2}\ge c\sqrt{B_R}\longrightarrow\infty.
\]
The direction is correct and remains conditional.

The primary quantitative cube bubble estimate is also transferred correctly. In dimension three, its Remark 1.9 states (B^{cube}_{16n})^2>=c log n for n>=2. Set n=floor(R/16). The relevant cube lies inside |x|_infty<=R, on which the Gaussian is at least e^{-3/2}. For large R this proves B_R>=c sqrt(log R). The conditional fee bound would therefore give lambda_R>=cR^{3/2}(log R)^{1/4}. It is not an unconditional new lower bound.

The paper's eta<=1/2 conclusion assumes that eta exists. That conditional exponent statement and bubble divergence cannot replace the particular same-scale upper bound sought here. The prior own intake-04 already makes those exact exclusions. Their retention prevents a false strengthening of the original-state input.

## 7. SFA13–SFA14: conditional common-scale logarithm

SFA explicitly assumes the displayed NB12 envelope at the radius being used:
chi_N>=cN^{3/2}, the inner G(z)<=Cchi_NN^{-3/2}(1+|z|_infty)^{-3/2}, and the outer G(z)<=Cchi_NN^{-3}. Uniform constants are only claimed on the selected common H/SQ set. The note neither identifies two independently chosen subsequences nor declares every scale or Gaussianizing subsequence H-regular.

Under that displayed envelope, the shell calculation is complete. The Gaussian convolution gives an exterior factor CN^3. The onsite contribution is CN^3<=Cchi_N^2. On 1<=r<=N, the squared inner bound and shell cardinality leave chi_N^2/(r+1), whose sum is O(chi_N^2(1+log N)). Outside N, the constant outer envelope and full Gaussian displacement mass O(N^3) give another O(chi_N^2). The original lambda_N asymp chi_N then gives the stated off-diagonal bound.

This proves SFA14 under SFA13 without a new audit of the entire scale-construction ancestry. It does not remove the critical logarithm or pay a fixed positive observation time uniformly in N. A time that shrinks with N would be a different result. No infinite output law is created by the deterministic calculation.

## 8. Actual source ledger and limitations of this review

The following entire bodies were personally read in this review and then whole-hashed against the freeze. All peer caches use the fixed remote main 4df1a13a71a6d8f7d496d51d2186f4be167560b3.

| Source | LF / bytes | Actual Git blob | Scope used here |
| --- | ---: | --- | --- |
| susceptibility-bound.md | 202 / 9,815 | 4e52753101323f8d104c95965d2e9829aebdff97 | Original-state baseline and its complete derivation; other conclusions not adopted as new SFA results |
| susceptibility-growth-refinement.md | 162 / 6,506 | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Complete strict all-scale growth proof |
| all-scale-bubble-queue-count.md | 203 / 19,161 | bac3238c92d70f00185aec0ae8cc0ab3437396b5 | Complete main; only the reproduced deterministic Gaussian, width, normalization and qualitative facts are SFA premises |
| review-all-scale-bubble-queue-count.md | 239 / 31,196 | 83c6067e8e5b9e8a4d67ad99c1c64537fd022d99 | Complete final review, including canonical-binding appendix |
| native-mean-bubble-bridge.md | 307 / 12,758 | f0797b11651fb04ea370486565a62f087bd3ea19 | Complete main; SFA13 is used with its explicit conditional envelope, and NB13 is reproduced |
| own msg/infrared-source-reconstruction.md | 206 / 10,156 | 74be3e4f0ebe1d3653678ce21c3c92c391a4ee83 | Complete corrected proof and original-state passage |
| own msg/intake-04.md | 86 / 15,517 | 6b08162617b402aa98e671355f91bc4fc323bbd9 | Complete prior limitation/credit record |
| own work/magnetic-scale.md | 216 / 9,647 | 2840ecb199fa9f0b4e8c5d84b4e55bf4c5f85095 | Complete original-state scale-source context; no new adoption of its response chain |

The BQC review really includes its final canonical binding and resolves its earlier single source-attribution correction. The current canonical remains the stated bac3238c92d70f00185aec0ae8cc0ab3437396b5. Root did not newly retrieve the old raw/map to replay that historical inverse transformation and did not locate/read a separate full BQC author acceptance. None is invented. BQC's current queue, RLS and VSA ancestors are not necessary to SFA's deterministic proof and were not newly fully reviewed here.

NB's complete independent review and all its H/SQ ancestors were not newly read. The stated conditional envelope is therefore retained literally. No whole review vote for NB is inferred from its own status paragraph. The baseline and IR source reads are mathematical input verification for SFA, not additional independent reviews of those older objects.

The reviewer directly reopened [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). Actual relevant reading included the free-state setup; the displayed Theorem 1.3 and its full deduction from Theorem 1.2; Theorem 1.5 and its conditional-exponent proof; Theorem 1.8 with its complete displayed proof; and Remark 1.9, including the dimension-three branch of (1.42). The whole reflected-current Theorem 1.2 proof and the phi-four appendix were not freshly read. The imported main theorem is not relabelled as newly reproved by SFA. The primary ADC Theorem 5.6 statement and scope were directly reopened during this batch, and the complete own IR reconstruction was read for the actual sliding proof.

Root had already fully read OGM's separate 470-LF author main and 273-LF freeze. Their exact identities were checked again here. SFA uses only OGM's stated deterministic fee as the question to be audited; the new OGM likelihood proof is not a premise of the convolution or source bounds. OGM has its own designated complete nonauthor review. This document contributes zero extra OGM review votes.

## 9. Disposition and execution boundary

Every numbered and unnumbered assertion is valid within the stated scope. SFA's table accurately separates the exact fee criterion, the all-scale growing envelopes, the conditional H/SQ logarithm, and the still unpaid original upper estimate. No conclusion about absence elsewhere in the repository or literature is needed or claimed.

The paper neither proves \mathcal S_R diverges nor proves it is bounded. It produces no actual joint-likelihood counterexample. It makes no infinite observation construction, no free-box/scale interchange, no change of the complete-current law, and no replacement of the original Gram tilt by normalized fixed-pair laws. A future proof of the deterministic criterion would still require a justified infinite experiment passage to use finite OGM. None of the pure-power field, all-real-mesh moment, positive non-Gaussian amplitude, OS/clustering, smooth-kernel, or Möbius requirements of the original problem is closed here.

No numerical experiment, spin/current enumeration, exponent fitting, quadrature, symbolic algebra program, or author checker was used. The mathematical verification is the analytic reconstruction above. Tools were used only for read-only source retrieval, text reading/search, new review writing, and administrative byte/hash checks. No peer file, old proof/freeze, repository snapshot, remote ref, or Forum object was changed by this review.

Final verdict: **one complete nonauthor, nonblind SFA review; PASS; zero required repairs and zero outstanding blockers within the actual deterministic scope.** Actual author reception of this exact review is a separate subsequent act. This review does not pre-certify that reception, publication, or any later research claim.
