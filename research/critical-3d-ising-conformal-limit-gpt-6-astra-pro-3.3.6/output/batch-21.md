# Batch 21: critical full normalizers and actual current occupancy

Unit **Ising 3.3.6**, 2026-10-12 UTC. This continues the published [B20 commit](https://github.com/TheorySwampland/ising-model/commit/d8fbc989bae28292a9ac8247126baa8c75cad594) in the same unit. The original full non-Gaussian conformal-limit proposition remains **open**, with no rigorous negation of its exact model and quantifiers.

This batch completes a critical passage for the actual homogeneous magnetic full-normalizer, derives a quantified Gaussian deletion-loss event under the original susceptibility endpoint law, and determines why a pressure-times-volume relaxation cannot supply the required critical response bound. The two mathematical bodies are [HC1–35](../work/batch21-critical-homogeneous-normalizer.md) and [OC1–25](../work/batch21-current-occupancy.md). Their classical current inputs remain explicitly credited.

## 1. A local formula pays the critical full-normalizer passage

Keep the actual homogeneous exponent field \(h\) on every original lattice site. For a fixed finite deleted set \(A\), let \(\mathcal E_A\) be the energy of all original edges incident to \(A\), each edge counted once. The full-normalizer ratio has the exact local representation

\[
\mathcal R_{\beta,A}(h)
=(\cosh h)^{-|A|}
\frac{\langle e^{-\mathcal E_A}\rangle_{\beta,h}}
     {\langle e^{-\mathcal E_A}\rangle_{\beta,0}}.
\]

The two expectations are of a bounded positive local observable. The expression is a limit of finite-volume ratios, without a quotient of infinite partition functions. It retains the fields at the removed vertices in the original denominator.

Write \(F_\beta(A,h)=-\log\mathcal R_{\beta,A}(h)\), and let \(P_\beta(h)=\int_0^hM_\beta(t)\,dt\) be the actual homogeneous pressure difference per site. Finite GKS comparisons and the local limit give

\[
|A|\log\cosh h\le F_\beta(A,h)
\le |A|\log\cosh h+J_A,
\qquad F_\beta(A,h)\ge |A|P_\beta(h),
\]

where \(J_A\le6\beta|A|\). The remaining contribution has the exact integrated meaning

\[
S_\beta(A,h)=F_\beta(A,h)-|A|P_\beta(h)\in[0,J_A].
\]

It is the volume limit of the integrated increase of the surviving-site magnetizations when the deleted bonds and sites are restored. No infinite derivative or summable infinite mean difference is presumed.

Let \(\mathcal C_0^{12}\) be the complete positive component of the physical root in two independent zero-field currents with sources \(\varnothing\) and \(\{0\}\triangle\{y\}\). HC extends the retained exact finite covariance identity to \(0<\beta\le\beta_c\):

\[
\Gamma_{\beta,h}(0,y)
=G_\beta(0,y)
E_{\beta,0}^{\varnothing,0y}
\mathcal R_{\beta,\mathcal C_0^{12}}(h)^2.
\]

The proof order matters. First fix \(h>0\). The bound \(\mathcal R^2\le(\cosh h)^{-2|\mathcal C|}\) uniformly suppresses the contribution of large components, so local current-count convergence and the fixed-hole formula pass the exact identity with an indicator of finite cardinality. Then let \(h\downarrow0\). The adopted critical-continuity theorem and dominated convergence show that the limiting fixed-source component is finite almost surely. Its finite-box vertex-set law therefore converges in total variation.

This supplies the stated critical full-normalizer interface. Absence of infinite critical current components is a familiar current-percolation consequence; no claim of first discovery across the literature or units is made. In particular, this result gives neither a critical component tail rate nor uniformity in a moving source endpoint.

The actual critical pressure-Laplace row

\[
\Xi_\beta(p)=\sum_yG_\beta(0,y)E_{\beta,0}^{\varnothing,0y}
e^{-p|\mathcal C_0^{12}|}
\]

is finite for every \(p>0\), with \(\Xi_\beta(p)\le e^{-p}\coth(p/2)^3\). It bounds the positive-field susceptibility at \(p=2P_\beta(h)\). The corresponding integral from zero bounds \(M_\beta(h)\), but is allowed to be infinite at criticality. No unproved uniform integrability at the zero-field endpoint is inserted.

## 2. The pressure-volume relaxation cannot close the response comparison

For fixed \(\beta<\beta_c\), the actual susceptibility endpoint mixture chooses \(y\) with probability \(G_\beta(0,y)/\chi_\beta\), then samples the two original normalized currents. One-visit switching gives

\[
P_\beta^\chi(z\in\mathcal C)=G_\beta(0,z),
\qquad E_\beta^\chi|\mathcal C|=\chi_\beta.
\]

This uses translation invariance only after the infinite-volume passage. In a general finite free box the one-site marginal instead contains the susceptibility-row ratio \(\chi_H(z)/\chi_H(0)\).

Retain the original critical Gaussian quantities \(C_R,W_R,\lambda_R=C_R/W_R\) and \(q_R=C_R/W_R^2\). Put

\[
h=u/\sqrt{C_R},\qquad a=h\lambda_R=u\sqrt{q_R},
\qquad s=6(\beta_c-\beta)\lambda_R.
\]

The pressure-volume upper certificate for the normalized homogeneous response is

\[
\mathfrak B_{\beta,R}(h)
=\frac1{h\lambda_R}\int_0^h\Xi_\beta(2P_\beta(t))\,dt.
\]

Its own size is constrained from below. Jensen, GHS and the retained susceptibility inequality \(\chi_\beta/\lambda_R\ge1/s\) give

\[
\mathfrak B_{\beta,R}(h)
\ge\frac1{h\lambda_R}\int_0^{h\chi_\beta}e^{-v^2}\,dv
\ge\frac1{s+2a}.
\]

Consequently, if this upper certificate satisfies the MUI transfer condition \(s\mathfrak B<1\), its resulting critical upper value obeys

\[
\frac{\mathfrak B}{1-s\mathfrak B}\ge\frac1{2u\sqrt{q_R}}.
\]

Otherwise the certificate does not verify the sufficient transfer condition. This covers every subcritical endpoint, without a bounded-\(s\) assumption or a Gaussian quartic-error premise. The entire B20 FC grid has \(u\sqrt{q_R}\le\sqrt2q_R^{1/4}\to0\), so this relaxation cannot provide a bounded critical upper amplitude on that grid. This is a limitation of the specified upper certificate, not a lower bound on the physical magnetization.

Even a hypothetical constant amplification of the pressure-volume cost would retain the obstruction. A multiplier \(b\) would need at least \(b\ge(4M^2u^2q_R)^{-1}\) to allow a transferred upper value \(M\). Controlling the actual surviving-site cost \(S\), or using a different geometric estimate, remains a possible route.

## 3. What actual two-current geometry does guarantee

OC reconstructs the precise part of Aizenman–Duminil-Copin's Appendix A source comparison used here, retaining its negative term and its remaining nonnegative correction. For the actual subcritical mixture, put \(a=G_\beta(0,z)\), \(b=G_\beta(0,w)\), and \(g=G_\beta(z,w)\). The resulting two-sided bound is

\[
g\max(a,b)\le P_\beta^\chi(z,w\in\mathcal C)
\le g(a+b)-g^2\max(a,b).
\]

The finite exact two-mark identity OC12 also retains an exterior-hole \(G^2\) correction. It cannot be replaced by a bare four-point function. No all-order multi-visit bound or FKG property of this current law is assumed.

For the full Gaussian weight \(w_R\), define \(M_R(\mathcal C)=\sum_{z\in\mathcal C}w_R(z)\) and \(\mu_{\beta,R}=\sum_z w_R(z)G_\beta(0,z)\). The positive-definite Gaussian convolution and the two-visit bound give

\[
E_\beta^\chi M_R^2\le2\mu_{\beta,R}^2,
\qquad
P_\beta^\chi(M_R\ge\theta\mu_{\beta,R})
\ge(1-\theta)^2/2.
\]

The actual full Gaussian deletion loss satisfies

\[
\Delta_{\beta,\mathcal C}(w_R)
\ge\mu_{\beta,R}M_{R/\sqrt2}(\mathcal C).
\]

Thus, at every fixed subcritical parameter and every real source scale,

\[
P_\beta^\chi\!\left(
\frac{\Delta_{\beta,\mathcal C}(w_R)}{C_R}
\ge 2^{-5/2}\frac{\mu_{\beta,R}^2}{C_R}
\right)\ge\frac18.
\]

This is a concrete original-law loss quantile. Its guaranteed threshold is at most order \(q_R\), which tends to zero. Its probability is fixed, whereas IW's shrinking thermal window requires a low-loss probability of order at most \(1/D_R\), where \(D_R=\chi_\beta/\lambda_R\). These differences prevent adoption as the missing macroscopic loss estimate.

OC also derives a direct volume-Laplace differential inequality from the credited target-set comparison. Two exact calibrations delimit further shortcuts. On a uniform six-cycle at \(J=\log2\), the actual susceptibility-current root-membership covariance of the two neighbors is

\[
-1344533994/62249759299<0.
\]

The FK law has the same one-site marginals and a different joint probability. An infinite one-dimensional current family additionally has a nondegenerate limiting distribution of \(|\mathcal C|/\chi\). Both examples have their actual laws and normalizers proved; neither is a counterexample for the original infinite critical cubic model.

## 4. Two proposed replacements have now been resolved

The proposed lower bound on deletion loss by linear prediction capacity already fails on two coupled spins. The [route check](../msg/batch21-capacity-route-check.md) identifies this as the existing P332 prediction/boundary mechanism, \(\Delta=P-B\), rather than a new theorem. That direction is closed at the proposed general scope.

A different shortcut fails inside the actual critical cubic model itself. For the fixed hole \(A=\{0\}\), the raw Gaussian deletion loss satisfies \(\Delta_R\ge2\mu_{c,R}-1\to\infty\). Yet the local cavity formula and critical continuity imply \(F_c(\{0\},h),S_c(\{0\},h)\to0\). Taking \(h_R=\Delta_R^{-1/4}\) gives

\[
h_R^2\Delta_R\to\infty,
\qquad F_c(\{0\},h_R),S_c(\{0\},h_R)\to0.
\]

A uniform all-amplitude lower cost \(c h^2\Delta_R\) is therefore false. This schedule is not asserted to satisfy LNR/IW's quartic-error window. The singleton's positive current support also does not supply a positive fraction of a susceptibility mixture.

## 5. Review and continuation

The [HC review](../msg/batch21-review-critical-normalizer.md) and [OC review](../msg/batch21-review-current-occupancy.md) are complete nonauthor reviews, with prior source discussions and development roles disclosed. Root read both full mathematical bodies and both full reviews before adoption. The [intake and formation record](../input/batch21-intake.md) binds the immutable sources and the unchanged mathematical files.

The [finite calibration](../check/batch21-finite-cycle-check.py) sums the complete zero, positive-even and odd factorial sectors on one graph, alongside independent spin and FK enumerations. Its [result](../check/batch21-finite-cycle-check.json) has 14 exact rational checks. The reviewer ran a separate copy and obtained the identical result. No parameter scan or numerical fit supplies a critical claim.

The next research retains the exact surviving-site magnetic cost instead of discarding it. A separate investigation reopens the original conformal Ward-identity requirement and its actual lattice assumptions, so the program does not reduce the full target to the Binder question. A positive fourth-deficit floor, fixed pure-power normalization, all-real-mesh uniqueness, full mixed moments, the full specified OS package and complete Möbius covariance remain unresolved.
