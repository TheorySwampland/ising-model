# Coordinating audit of the complete channel and likelihood chain

2026-10-08 UTC. Ising 3.3.3. Coordinator/root. This is an adoption and proof-composition audit. Root is the GLM author and participated in the later EG10a sharpening, so this document is not a nonauthor review of those contributions. The complete nonauthor GLM review is by old-unit/audit; that reviewer also independently reconstructed all of EG v3, including EG10a. The native/reflection EG author and current/mixing EG reviewer retain their separately recorded roles.

## RC1. Actual objects read, versions and verdict

The adopted EG author is v3, 20843 bytes / 319 LF, SHA256 971634dbe952dd2986eeff62ae3bc920eefbca124041c817623243e385f8f11a, blob 4c3fd1324ea4520d5c8db7f81c025a2a9916fa5c. Root read the entire saved v1 and v3 manuscripts, both complete intervening diffs, the entire final current/mixing review (18250 bytes / 127 LF, SHA256 3ef585c0a171bbee37efb9713ebebf0f138e304b10e6f0377f566db0558b9ea7, blob 487afe89b6b553d2f38fad8d0ff50d7abe05219c), and the whole source-identity manifest. V2 adds bounded κ, relative nonzero-energy scope, and a nonzero plane profile. V3 makes the displayed joint-strength conditions sufficient conditions. None of these revisions changes an equation or its proof.

The GLM author is the complete saved 14571-byte / 248-LF object, SHA256 f071c65caaba93b3626eecf13ae0d6bfb60823586a9c4cbee9c7521cc8bd5669, blob e09df6102e369de65a8eddb3faa6c77c3be049fb. Root read the saved text in full after writing it, including the range omitted by one truncated tool output. Root then read all 218 LF of the independent old-unit/audit review, 20955 bytes, SHA256 81c1d75b11e19de969195ff0ef72e2ae339da251b792f750bce24e27f9678ccb, blob f91a0ad7ae059e216b719983bfac05300e0ae229, and its entire seven-object source list. Every estimate and limit below was recomputed. No mandatory repair remains in the adopted domains.

The [exact frozen archive](../input/gaussian-channel/frozen-manuscripts.json) preserves EG v1, v2 and v3, the complete EG review, the original GLM author and the complete GLM review. Publication changes only the GLM waiting-status sentence and adds navigation/adoption banners. This note supplies the joint reading and scope record; it does not replace either full proof or either full review.

## RC2. The complete-energy telescope retains the original experiment

For a finite zero-field pair-ferromagnetic prior and a nonnegative linear spin target X, let \(V=EX^2\), \(F_i=EX\sigma_i\) and \(G_{ij}=E\sigma_i\sigma_j\). The erasure probabilities satisfy \(0\le\pi_i\le1/2\), and the matched Gaussian precision is exactly \(s_i=\pi_i/(1-\pi_i)\). The erasure record contains every presence/absence flag and every revealed spin; the Gaussian record contains every coordinate \(\sqrt{s_i}\sigma_i+Z_i\).

After any hybrid collection of other observations, the spin posterior is still the original ferromagnetic pair interaction with arbitrary real fields and signed pins. The identity \(\sigma_i^2=1\) removes the Gaussian likelihood's quadratic spin term at each observed site. DSS therefore bounds the normalized single-spin half-jump by the original zero-field \(F_i\), including backgrounds with both signs. Using only \(\operatorname{Cov}(X,\sigma_i)\le F_i\) and then dividing by a small conditional variance would not establish this normalized statement.

Given the other observations, write \(m=E\sigma_i\), \(v=1-m^2\), and \(a=\operatorname{Cov}(X,\sigma_i)/v\). Binary regression gives \(0\le a\le F_i\). The erasure gain is \(\pi_i a^2v\), while the Gaussian gain is \(a^2M(s_i,m)\). The binary filtering identity \(M'(s)=E(1-m_s^2)^2\) and the linear trial bound yield

\[
M(s,m)\ge \frac{s v^2}{1+s v},\qquad
M(s,m)\le v(1-e^{-s})\le sv.
\]

Consequently

\[
-\pi_i s_i v\le\pi_i v-M(s_i,m)
\le\frac{\pi_i v m^2}{1+s_i v}\le\pi_i m^2.
\]

For the background excluding i, reveal every other coordinate one at a time. The same normalized DSS bound applied to \(\sigma_i\), followed by orthogonality of the conditional-mean increments, gives \(E m_i^2\le2\sum_{j\ne i}\pi_jG_{ij}^2\). The two adjacent hybrid experiments have exactly the same background law. Thus one may bound \(a^2\) by \(F_i^2\) before averaging and telescope without an independence assertion about the conditional coefficient.

This proves the sharpened finite result

\[
-\sum_i\pi_i s_iF_i^2\le P_E-P_G
\le2\sum_i\pi_iF_i^2\beta_i,\qquad
\beta_i=\sum_{j\ne i}\pi_jG_{ij}^2.
\]

The original author's more conservative lower bound remains a valid separate EG3 estimate. Current/mixing suggested the sharper negative side; the native author and root rederived it. The old-unit/audit GLM reviewer subsequently reconstructed this whole sharpened telescope as a non-participating reviewer.

## RC3. Scalar energies, normalization and source attribution

Put \(S_F=\sum_i\pi_iF_i^2\), \(K=\sqrt\Pi G\sqrt\Pi\), \(\kappa_\pi=\|K\|\), \(\pi_*=\max_i\pi_i\), and \(\beta_2=\max_i\beta_i\). The covariance block inequality \(FF^{\mathsf T}\preceq VG\) implies \(S_F\le\kappa_\pi V\): take the operator norm after congruence by \(\sqrt\Pi\). Taking a trace instead would introduce an unnecessary dimension cost.

The SO/PS common linear predictor gives

\[
q_{\rm lin}=F^{\mathsf T}(G+\Pi^{-1}-I)^{-1}F
\ge \frac{S_F}{1+\kappa_\pi},
\qquad q_{\rm lin}\le\min(P_E,P_G).
\]

Hence, when \(S_F>0\),

\[
\frac{|P_E-P_G|}{\min(P_E,P_G)}
\le2(1+\kappa_\pi)\max(\pi_*,\beta_2).
\]

If \(S_F=0\), the same finite gain bounds give both energies zero; the quotient is not formed. Bounded \(\kappa_\pi\) and vanishing individual/row-square budgets imply relative energy agreement. This comparison concerns the optimal quadratic prediction energy for the specified target. It supplies no coupling of posterior random variables, no equality or convergence of their laws, and no statistical sufficiency of a finite smooth-test compression.

SO's exact matched linear benchmark and prior mask comparison retain their peer attribution. The new finite nonlinear-energy telescope uses the complete records throughout and is valid without a good-mask event or any degree cutoff.

## RC4. The likelihood theorem is a covariance-square bound

For the full finite Gaussian record, let \(\ell=dp/d\gamma\), \(f=\log\ell\), \(A=\sqrt S G\sqrt S\), \(\kappa_s=\|A\|<1\) and \(T=\operatorname{Tr}A^2\). Here \(\gamma\) is the pure product-noise reference. FKG and DSS give an entrywise envelope for the real-field covariance, while its positivity as a quadratic form gives

\[
0\preceq\nabla^2f\preceq\kappa_s I,\qquad
\|\nabla^2f\|_{\rm HS}^2\le T.
\]

The upper operator bound follows by replacing a signed test vector by its absolute value within the entrywise envelope. No Loewner inequality between field and zero-field covariance matrices is assumed. Since \(G_{ii}=1\), \(s_i\le\kappa_s<1\); thus this finite likelihood hypothesis automatically lies in EG's \(\pi_i\le1/2\) range.

For \(\phi(t)=\log E_\gamma e^{tf}\), the tilted reference has potential curvature at least \(c_t=1-\max(t,0)\kappa_s\) for \(t<1/\kappa_s\). The manuscript proves its dimension-free Poincaré inequality by the Langevin gradient contraction and variance integral. Evenness makes the mean of each \(\partial_i f\) vanish in every such tilt. Applying Poincaré first to those derivatives and then to f gives

\[
0\le\phi''(t)=\operatorname{Var}_{\gamma_t}f
\le \frac{T}{c_t^2}.
\]

The finite gradient and growth bounds justify the semigroup calculation and the integrations before any dimension or volume limit. The quantitative bound uses T, without \(\sum_i s_i\) or the number of observed sites.

Normalization \(\phi(0)=\phi(1)=0\) fixes the otherwise uncontrolled linear part. With

\[
J_\kappa=\frac{-\log(1-\kappa)-\kappa}{\kappa^2},\qquad J_0=\tfrac12,
\]

the twice-integrated variance bound gives, for every \(r\ge0\), and for \(q\ge1\) with \(q\kappa_s<1\),

\[
E_\gamma\ell^{-r}\le
 \exp\{T[rJ_{\kappa_s}+r^2/2]\},\qquad
E_\gamma\ell^q\le
 \exp\!\left\{\frac{Tq(q-1)}{2(1-q\kappa_s)^2}\right\}.
\]

The same calculation bounds \(D(\gamma\Vert p)\le TJ_{\kappa_s}\) and \(D(p\Vert\gamma)\le T/[2(1-\kappa_s)^2]\). For \(0\le q\le1\), normalization and concavity give \(E_\gamma\ell^q\le1\). If T tends to zero, \(\kappa_s^2\le T\) ensures every fixed positive-q curvature margin eventually; the indicated moments approach one and both entropies vanish. This last unscaled likelihood fact gives no automatically normalized posterior estimate.

## RC5. The same SQ scales control the complete channel error

Use the original Gaussian weight \(w_R\), \(W_R=\sum_iw_R(i)\asymp R^3\), infinite-state \(\lambda_R=(G*w_R)(0)\), positive target \(X_R=\sum_iw_R(i)\sigma_i\), variance \(V_R\), and unchanged rational mask with \(s_i=\alpha w_R(i)/\lambda_R\). The Gaussian convolution maximum gives \(\kappa_s,\kappa_\pi\le\alpha\).

On the original SQ sequence, the inherited \(3/2\) envelope and weighted ball estimate imply, including atoms and the far Gaussian tail,

\[
\sup_i\sum_j w_R(j)G_{ij}^2
 \le C\frac{\lambda_R^2}{W_R}L_R,\qquad L_R=1+\log R.
\]

Each interior dyadic shell contributes a bounded amount to the normalized square kernel; summing the shells produces \(L_R\). The independent infrared estimate is \(CR\). Consequently

\[
T\le C\alpha^2L_R,\qquad
\max(\pi_*,\beta_2)
 \le C\alpha\min\!\left(\frac R{\lambda_R},
                  \frac{\lambda_R L_R}{W_R}\right)
 \le C\alpha\frac{\sqrt{L_R}}R .
\]

The diagonal term is included in the row sum, so the same expression controls \(\pi_*\). Multiplying by \(S_F\le\alpha V_R\) in the finite energy telescope proves

\[
|P_E-P_G|
 \le C\alpha^2V_R
       \min\!\left(\frac R{\lambda_R},
                  \frac{\lambda_R L_R}{W_R}\right)
 \le C\alpha^2V_R\frac{\sqrt{L_R}}R .
\]

The one-sided lower error remains \(-C\alpha^2V_R/\lambda_R\). For the energy corollary alone, every fixed bounded strength interval is allowed after the inherited scale tail ensures \(\max_i s_i\le1\); the likelihood moment bounds retain \(\kappa_s<1\) and \(q\kappa_s<1\).

Thus \(\alpha_RR/\sqrt{L_R}\to\infty\) is sufficient for vanishing error after division by \(\alpha_R^3V_R\). No necessary condition on the actual error is asserted. With \(\alpha_R=b/\sqrt{L_R}\), fixed \(b>0\), the scaled comparison error is \(O_b(L_R/R)\), and every fixed positive and inverse likelihood moment is bounded uniformly on a sufficiently late tail. The positive moment's tail may depend on q. This uses the same SQ record list and does not replace it by an arbitrary Gaussianizing subsequence.

EG's separate plane calibration keeps nonzero compact \(\rho\), the exact plane spectral norm, and the all-real AL bound \(\lambda_R/\log R\to\infty\). It gives \(C_\rho\alpha^2V_R\log R/\lambda_R\), with the sufficient cubic-budget condition \(\alpha_R\lambda_R/\log R\to\infty\). Root directly reread AL lines 1–190 for that identity and implication; no new full audit of AL's upstream susceptibility proofs is claimed.

## RC6. Infinite records and the remaining mathematical gap

All comparisons first use finite positive sources and finite observation sets in finite free outer boxes. In the outer-volume limit, the finite Gaussian densities are finite mixtures at fixed means and the target numerators are dominated by a fixed sum of those densities. The normalized target-energy integrands therefore pass by dominated convergence. Erasure records pass through finitely many atoms and nonsingular finite Gram matrices. The infinite-state calibration is kept fixed throughout.

Next, positive \(\ell^1\) source cutoffs converge in \(L^2\), and conditional expectation is a contraction. Observation windows then exhaust the full Gaussian record by an \(L^2\) martingale; the complete erasure mask is almost surely finite because its total intensity is finite at each fixed R. All energy bounds are uniform through those limits.

For likelihoods, finite-window \(\ell_n\) form a nonnegative mean-one martingale under the infinite product Gaussian reference. A fixed \(q>1\) with \(q\bar\kappa_s<1\) gives uniform integrability when the window budgets are uniformly bounded. Fatou transfers inverse moments and proves the limiting likelihood positive almost surely. Its finite-dimensional marginals are exactly the original Gaussian observation law; no assertion that the infinite noise vector belongs to \(\ell^2\) is needed. Positive moments, inverse moments and entropy uniform integrability justify the stated limits. Only afterwards are scale and strength allowed to vary.

The exact complete nonlinear Gaussian gain is

\[
P_G-q_{\rm lin}
 =\int\frac{|\,n(y)-\ell(y)b\cdot y\,|^2}{\ell(y)}\,d\gamma(y),
\qquad
b=(I+A)^{-1}\sqrt S F .
\]

The coefficient vector is in \(\ell^2\), and the displayed Gaussian linear statistic is its \(L^2\) limit. The inverse-likelihood theorem controls the denominator. A degree-uniform bound for the full residual numerator, or an adequate full-tail theorem, is still required to exploit this identity on the original model. Fixed-degree BQR and the new likelihood estimates alone do not supply it.

The positive actual Binder/mixed fourth amplitude, CP17, fixed-power full-field convergence F and full SCT remain open. Unpublished Herglotz, labelled root-defect and Hermite candidates are not premises of this batch.

