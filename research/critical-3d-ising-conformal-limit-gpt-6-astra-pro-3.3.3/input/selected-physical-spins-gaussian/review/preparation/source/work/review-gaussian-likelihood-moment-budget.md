# Independent review of Gaussian likelihood moments and the SQ channel budget

Adopted in Ising 3.3.3, batch 43. Root read all 218 LF of this review and its complete seven-object source list. [Frozen original texts](../../../../../gaussian-channel/frozen-manuscripts.json) and the [source audit](../../../../../gaussian-channel-source-audit.md) preserve the full reading and attribution boundaries. Original review below is unchanged.

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: old-unit/audit investigator. The author is coordinator/root. This is a full nonauthor review of the newly written GLM manuscript, not a claim of restoration of any lost historical file.

**Frozen author object reviewed:** root-gaussian-likelihood/gaussian-likelihood-moment-budget.md; 14,571 bytes, 248 LF; SHA256 f071c65caaba93b3626eecf13ae0d6bfb60823586a9c4cbee9c7521cc8bd5669; Git blob e09df6102e369de65a8eddb3faa6c77c3be049fb. All 248 lines were read. Every GLM1–GLM12 estimate, the unnumbered countable-record argument, and the final complete-linear-residual identity were reconstructed independently.

**Verdict:** accepted in the manuscript's stated domains. No mandatory mathematical, limit-order or source-applicability repair was found. In particular the finite likelihood result requires \(\kappa<1\); the imported EG constant requires \(\max_i s_i\le1\), equivalently \(\pi_i\le1/2\). The former implies the latter when the same finite likelihood hypothesis is in force. For the separate spatial energy corollary the latter holds on the inherited scale tail for any fixed bounded strength interval. No statement here extends that constant to arbitrarily growing strengths with \(\alpha_R/\lambda_R>1\).

The new estimate is a covariance-square, dimension-independent budget for the likelihood of the complete microscopic Gaussian observation. It is neither a Gaussian prior assumption nor a proof that an unbounded polynomial or Hermite tail can be discarded. The observed noise measure and the original spin law remain different objects.

## RGL1. Exact reads and input boundaries

In addition to the full GLM object, I read the complete native/reflection EG v3 manuscript, 319 LF, and the complete current/mixing EG review, 127 LF. I rederived its normalized half-jump, both one-channel inequalities, full hybrid telescope and all limiting steps rather than adopting the review's verdict. EG10a retains the recorded current-review contribution.

For the spatial input I directly reread SQ through SQ12 and the beginning of its plane calculation, SB §§1–2 in full (SB1–SB12, followed by the initial fourth-budget formulas), and GHSC §§1–2 in full (GHSC1–GHSC4). These are exactly the original record construction, all-site normalized envelope, infrared row-square bound and Gaussian convolution maximum required here. The recent complete BQR review had already reread the entire restored SB and its inherited source ledger. That earlier full read is retained as prior scope, not represented as another whole-source read in this GLM review. No later contact-current or Binder-correction result is needed for GLM9–GLM12.

I directly reopened the primary [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), its finite setup, Theorem 1.1/(1.3), Corollary 1.3/(1.4), and the complete binary conditional calculation (3.1)–(3.2). The read establishes the exact arbitrary-real-field and signed-pin applicability. It is not a new audit of every step of the primary induction proof. FKG is the ordinary finite ferromagnetic real-field inequality.

The exact local bytes are bound in the adjacent source-identities.json. Important objects are:

| Source actually read | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| EG v3 | 20843 / 319 | 971634dbe952dd2986eeff62ae3bc920eefbca124041c817623243e385f8f11a | 4c3fd1324ea4520d5c8db7f81c025a2a9916fa5c |
| Complete EG review | 18250 / 127 | 3ef585c0a171bbee37efb9713ebebf0f138e304b10e6f0377f566db0558b9ea7 | 487afe89b6b553d2f38fad8d0ff50d7abe05219c |
| Published SQ | 12087 / 245 | 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5 | 77a199ed444beac95363118679e9e1748b455c94 |
| Restored published SB | 24761 / 380 | e23bb590476602c9f656b9aeaf8c5a309a06536a4839b2d01203e6120028b826 | b8d267416c47a9aa9f248b79839e96772333d1fd |
| GHSC exact source cache | 26872 / 586 | 43ce0e3c934d14aa073be18d93015d6cd11280c65548609bf817adfc9910f0da | e6ef035f99f0058436c54cf3563d6a8c9a8a991e |

SQ and GHSC retain their fixed source checkpoint 995e3259167d8cbda3e8b6b28ae0d73178d0737a. The SB bytes are the public restored object, not the differently labelled historical scratch author's bytes. The GLM discussion of the defect unit's line-response-continuity manuscript is background only; I have not newly read that peer source for this review and no conclusion below imports it.

## RGL2. Finite density, symmetry and Hessian

At a finite observation set, the output likelihood with respect to independent standard Gaussian noise is exactly the finite spin mixture
\[
\ell(y)=E_0\exp\{\langle\sqrt S\,y,\sigma\rangle-\tfrac12\operatorname{Tr}S\}.
\]
Its integral is one, since each component is a normalized translated Gaussian likelihood. Finite spin-flip symmetry makes \(\ell(-y)=\ell(y)\). Its logarithm \(f\) is smooth; \(|\partial_i f|\le\sqrt{s_i}\), so it is Lipschitz, and \(|f(y)|\le C+\sum_i\sqrt{s_i}|y_i|\). Thus every finite real exponential moment of f exists before any quantitative bound is invoked. Differentiation in the moment parameter is justified on compact parameter intervals by a Gaussian-integrable exponential-linear envelope with polynomial factors.

Differentiating the logarithm yields
\[
\nabla^2 f(y)=\sqrt S\,\operatorname{Cov}_{\sqrt S y}(\sigma_I)\sqrt S.
\]
This covariance matrix is positive semidefinite for every field. FKG gives nonnegative entries. Original DSS bounds each entry above by the corresponding original zero-field \(G_{ij}\). For a signed vector z,
\[
0\le z^TB(y)z
\le |z|^TA|z|
\le\kappa\|z\|^2,
\qquad
\sum_{i,j}B_{ij}(y)^2\le\sum_{i,j}s_is_jG_{ij}^2=T.
\]
The diagonal uses \(G_{ii}=1\) and conditional spin variance at most one. This is an entrywise envelope followed by an absolute-vector operator estimate; it does not assert the generally unavailable Loewner inequality \(B\preceq A\).

The zero-field symmetry is essential to the later first Poincaré step. In an asymmetric prior a nonzero mean-gradient term would remain. No small external field is required: the Hessian estimate holds for all real y.

## RGL3. Poincaré under every needed exponential tilt

Let \(\phi(t)=\log E_\gamma e^{tf}\). The tilted measure has potential
\[
U_t(y)=|y|^2/2-tf(y)+\text{constant}.
\]
For \(t\ge0\) with \(t\kappa<1\), \(\nabla^2U_t\succeq(1-t\kappa)I\). For \(t<0\), positivity of \(B\) gives the stronger lower bound \(I\), with no restriction on \(|t|\kappa\). Its Hessian is bounded for each fixed t in this domain, so the stated Langevin argument applies with \(c_t=1-\kappa\max(t,0)\).

I checked the normalization in that argument. For generator \(\Delta-\nabla U_t\cdot\nabla\), the derivative flow contracts by \(e^{-c_tu}\). Jensen therefore gives
\[
E|\nabla P_u h|^2\le e^{-2c_tu}E|\nabla h|^2.
\]
The invariant variance identity has factor 2, and its integral is \(2\int_0^\infty e^{-2c_tu}du=1/c_t\). Synchronous coupling with a stationary initial state establishes convergence to the mean for Lipschitz h using the finite stationary second moment. Strong convexity gives that moment. This supplies the claimed Poincaré constant without a hidden observed-dimension factor.

Both \(f\) and the tilted density are even. Hence every \(\partial_i f\) is odd and has tilted mean zero. Applying the inequality to these derivatives and adding i gives
\[
E_{\gamma_t}|\nabla f|^2
=\sum_i\operatorname{Var}_{\gamma_t}(\partial_i f)
\le c_t^{-1}E_{\gamma_t}\|\nabla^2f\|_{\rm HS}^2
\le T/c_t.
\]
A second use with h=f proves \(0\le\phi''(t)\le T/c_t^2\). The functions are Lipschitz with finite moments; alternatively smooth cutoffs yield the same passage. The coefficient T, not the trace of S and not the number of sites, is the resulting cost.

If \(\kappa=0\), each nonnegative diagonal \(s_i=A_{ii}\) vanishes, and the observation is pure noise. The manuscript's continuous convention is exact.

## RGL4. Signs, integration kernels and moment domains

Since \(\phi(0)=\phi(1)=0\),
\[
\phi'(0)=-\int_0^1(1-u)\phi''(u)\,du,\qquad
\phi'(1)=\int_0^1u\phi''(u)\,du.
\]
The elementary integral is
\[
J(\kappa)=\frac{-\log(1-\kappa)-\kappa}{\kappa^2},
\]
with value \(1/2\) at zero. It is increasing on \(0\le\kappa<1\), directly from its integral. Thus \(-TJ(\kappa)\le\phi'(0)\le0\).

For \(r\ge0\), Taylor's formula with the correct oriented negative interval gives
\[
\phi(-r)=-r\phi'(0)+\int_{-r}^0(r+u)\phi''(u)\,du
\le rTJ(\kappa)+Tr^2/2.
\]
Every intermediate t is nonpositive, where \(c_t=1\). This proves GLM5 for all finite r and confirms there is no \(r\kappa<1\) requirement.

For \(q\ge1\),
\[
\phi(q)
=(q-1)\int_0^1u\phi''(u)\,du
+\int_1^q(q-u)\phi''(u)\,du.
\]
The two kernel masses are \((q-1)/2\) and \((q-1)^2/2\), whose sum is \(q(q-1)/2\). Bounding the common denominator by \((1-q\kappa)^2\) proves GLM6 when \(q\kappa<1\). At finite dimension higher positive moments still exist, but this uniform estimate does not cover them. For \(0\le q\le1\), concavity and exact normalization give the stated bound.

The two entropy identities are also exact:
\[
D(\gamma\Vert p)=-E_\gamma f=-\phi'(0),\qquad
D(p\Vert\gamma)=E_\gamma[\ell f]=\phi'(1).
\]
Their signs, integral kernels and bounds in GLM7 follow. The reference is the observation's pure Gaussian noise measure; neither entropy compares the spin prior to a Gaussian spin field.

## RGL5. Free-volume passage and the full countable likelihood

At fixed finite I and fixed precision, free outer exhaustion converges each of the finitely many spin atom probabilities. The limiting likelihood is the finite mixture of the limiting spin marginal. Its normalization remains exactly one. Finite-free correlations are entrywise bounded by the infinite free-state correlations. For signed vectors, taking absolute values gives the same uniform norm bound; the Hilbert–Schmidt estimate is entrywise. Fatou passes the moment bounds. This avoids presuming convergence of an infinite random-field Gibbs state.

In the prescribed infinite state, enumerate the countable observations. The likelihoods of the first n coordinates form a mean-one nonnegative martingale under the product noise law. This follows by integrating the new independent Gaussian noise coordinate, whose conditional likelihood factor has mean one for each spin configuration. Consistency of the spin prior is retained even though the spins are dependent.

A common \(\bar\kappa<1\) permits a q strictly between 1 and \(1/\bar\kappa\). GLM6 then makes the likelihood martingale uniformly integrable, hence its limit \(\ell\) has mean one and defines the full output measure. Its finite marginals are the original Gaussian channel marginals, so uniqueness on the countable product sigma-field identifies that measure. No hypothesis that a noise realization belongs to \(\ell^2\) is used.

Apply Fatou to \(\ell_n^{-r}\), treating \(0^{-r}=+\infty\). The result proves both GLM8 and \(\ell>0\) almost surely under the reference measure. Hence mutual absolute continuity is justified, not merely one-sided absolute continuity. All allowed fixed positive moments also pass. The summable precision assumption is satisfied at each fixed original Gaussian width and is stronger than what this martingale portion alone needs; keeping it causes no issue.

For entropy passage, choose some \(q>1\) with \(q\bar\kappa<1\). A smaller exponent strictly above one controls the uniform integrability of \(\ell_n\log\ell_n\), including its bounded negative part. Any fixed inverse moment controls the negative part of \(\log\ell_n\), and the positive moment controls its positive part. Almost-sure convergence and uniform integrability therefore identify both full entropy integrals and transfer their finite bounds. No derivative of a countable-dimensional log moment is presumed.

The order is fixed finite observations and precisions, free outer exhaustion, then the complete observation window at fixed width. Only after these steps may width and strength vary.

## RGL6. Same SQ sequence, all centers and the logarithm

SQ uses the actual bubble lower bound and MMS to choose one unbounded sequence \(n_j\) and a fixed quasirecord constant for \((r+1)^{3/2}q(r)\). It keeps both bounded-amplitude and unbounded-amplitude cases. The radii are \(R_j=\lfloor n_j/16\rfloor\), with repetitions and a finite initial part removed. SB9–SB10 then give \(\lambda\asymp R^3q(n_j)\), \(\lambda\ge cR^{3/2}\), and the global all-site envelope \(G(i-j)\le C(\lambda/W)k_R(i,j)\). The infrared bound gives \(\lambda\le CR^2\). This is the original SQ sequence; no intersection with a different susceptibility record sequence is taken.

For \(\mu_j=w_j/W\), a ball of radius u around any center has mass at most \(C(u/R)^3\), for \(u\ge1\). This uses the count of lattice sites and \(\sup_j w_j\le1\), so it is uniform even for centers far into the Gaussian tail. On a dyadic annulus of radius u up to R, \(k_R^2\le C R^3/u^3\). The product of this bound and the annulus mass is at most C. There are \(O(1+\log R)\) such annuli. The innermost sites have mass \(O(R^{-3})\) and square kernel \(O(R^3)\), including the onsite term; the region beyond R has kernel one and total mass at most one. Therefore
\[
\sup_i\sum_j\mu_j k_R(i,j)^2\le C(1+\log R).
\]
Multiplication by \(W(\lambda/W)^2\) proves GLM9. There is no uniform constant endpoint bound silently replacing this logarithm.

Independently, the infrared \(G(x)\le C/(1+|x|_\infty)\) gives
\(\sup_i\sum_jw_jG(i-j)^2\le CR\). For the inner radius-R ball use \(w_j\le1\) and three-dimensional shells; outside, \(G^2\le C/R^2\) and \(\sum_jw_j\asymp R^3\). Both alternatives include the diagonal and all centers.

The Gaussian convolution maximum \(F_i=\sum_jG(i-j)w_j\le\lambda\) follows from GHSC's positive spectral measure and positive Gaussian Fourier series. Weighted Schur with positive vector \(\sqrt{w_i}\) consequently gives \(\|\sqrt w\,G\sqrt w\|\le\lambda\), and hence \(\|\sqrt S\,G\sqrt S\|\le\alpha\). It does not require a pointwise asymptotic for G or a spin scaling law.

## RGL7. Covariance-square trace and calibrated row budget

Summing the GLM9 row bound against \(w_i\) gives
\[
T=(\alpha/\lambda)^2\sum_{i,j}w_iw_jG_{ij}^2
\le C\alpha^2(1+\log R).
\]
For rational \(\pi_j=s_j/(1+s_j)\le s_j\), the two row estimates give
\[
\sup_i\sum_j\pi_jG_{ij}^2
\le C\alpha\min\{R/\lambda,\lambda(1+\log R)/W\}.
\]
The diagonal summand is \(\pi_i\), so this controls both \(\pi_*\) and the off-diagonal row-square \(\beta_2\). With \(W\asymp R^3\),
\[
\min\{R/\lambda,\lambda L_R/W\}
\le \sqrt{RL_R/W}
\le C\sqrt{L_R}/R.
\]
This interpolation is valid without locating the actual \(\lambda\) between its lower and upper bounds more precisely. In particular it does not assert new susceptibility growth. It balances a large-\(\lambda\) infrared estimate with a small-\(\lambda\) SQ estimate.

All constants depend on the fixed model and fixed SQ quasirecord constant, not the observation cutoff or center. Finite-box likelihood and EG estimates are passed before this infinite-state translation-invariant geometry is used.

## RGL8. Imported complete posterior comparison, freshly reconstructed

For clarity I checked the exact strength-dependent EG mechanism used in GLM11. Under any hybrid background excluding site i, the posterior spin law is the original ferromagnet with signed pins and real site fields. If \(m=E[\sigma_i\mid O]\), then
\[
a=\frac{\operatorname{Cov}(X,\sigma_i\mid O)}{1-m^2}
\]
is the binary half-jump. The primary theorem with a single infinite perturbation gives \(0\le a\le F_i\) for a nonnegative linear target. This is stronger than the unnormalized covariance inequality alone. Existing pins at other coordinates are admissible. No variance lower bound is used.

An erasure of probability \(\pi\) gains \(\pi a^2(1-m^2)\). Gaussian precision \(s=\pi/(1-\pi)\) gains \(a^2M(s,m)\), where the binary filtering martingale obeys \(dm_t=(1-m_t^2)dW_t\). Its scalar linear trial gives
\[
\pi(1-m^2)-M(s,m)\le\pi m^2.
\]
Also \(M'(s)\le(1-m^2)-M(s)\), hence \(M(s,m)\le s(1-m^2)\), giving the opposite difference at most \(F_i^2\pi s\).

Reveal all other hybrid channels one at a time. Original DSS bounds each erasure increment for predicting \(\sigma_i\) by \(\pi_jG_{ij}^2\) and each Gaussian increment by \(s_jG_{ij}^2\). When \(\pi_j\le1/2\), \(s_j\le2\pi_j\), so \(E m_i^2\le2\beta_i\). The adjacent hybrid experiments have exactly the same remaining background distribution. Summing the conditional energy replacements yields
\[
-\sum_i\pi_i s_iF_i^2\le P_E-P_G
\le2\sum_i\pi_iF_i^2\beta_i.
\]
The original covariance block gives \(FF^T\preceq VG\), hence
\(\sum_i\pi_iF_i^2\le\|\sqrt\Pi G\sqrt\Pi\|V\). This is a rank-one operator bound, not a trace bound. Therefore the EG constant quoted in GLM is correct.

The finite proof covers complete conditional expectations, rather than only degree-limited predictors. For finite observation and target supports, the outer-volume Gaussian score is an integral of \(n_H^2/p_H\). It converges by the common finite Gaussian-mixture envelope \(n_H^2/p_H\le\|X\|_\infty^2p_H\). Positive summable source truncation passes by a deterministic coefficient-tail bound and conditional-expectation contraction. Increasing observation windows then pass by the L² martingale theorem. This reconstructs the imported limiting interface without applying finite DSS to an unspecified infinite random-field posterior.

With \(\|\sqrt\Pi G\sqrt\Pi\|\le\alpha\), RGL7 gives GLM11. The sharper negative side also remains \(-C\alpha^2V/\lambda\) since \(\sup_i s_i=\alpha/\lambda\). The EG restriction is automatic under GLM's finite \(\kappa_s<1\), because \(s_i\le\kappa_s\). Independently, for every fixed bounded strength interval it holds on a uniform SQ tail because \(\lambda_R\to\infty\). This does not justify the same numerical constant for unbounded strengths violating that restriction.

Only nonnegative linear targets are covered by this EG step. GLM1–GLM10 concern the output density and need no target. A signed target cannot be inserted into the EG normalized bound using signed F without an additional argument.

## RGL9. Compatible strength schedule and what remains open

For \(\alpha_R=b/\sqrt{L_R}\) with fixed \(b>0\), a scale tail has \(\kappa_s\le\alpha_R<1\), while \(T\le Cb^2\). Thus every fixed inverse moment is bounded uniformly over that tail. For each fixed positive q, \(q\alpha_R<1\) eventually, giving its uniform positive moment too. The required starting scale may depend on q and b; there is no uniformity over unbounded moment order.

Moreover
\[
\frac{|P_E-P_G|}{\alpha_R^3 V}
\le \frac{C\sqrt{L_R}}{\alpha_RR}
=O_b(L_R/R)\longrightarrow0.
\]
For a general schedule the author's two sufficient conditions, bounded \(\alpha_R^2L_R\) and \(\alpha_RR/\sqrt{L_R}\to\infty\), provide the same compatible budget under a common strength bound below one. Failure of this sufficient error test is not proof that the actual energies fail to approach one another.

If \(T_R\to0\), the moment estimates approach one in their stated admissible exponent ranges and the entropies approach zero, assuming the indicated uniform curvature margins. For example Jensen supplies the matching lower bound one for fixed inverse moments. These are output marginal conclusions; they do not control a target posterior after dividing by its possibly small nonlinear signal.

For the final countable-record identity, \(b\cdot Y\) is interpreted as the L² limit of linear observations. At fixed width the observation covariance is \(I+A\), bounded and bounded below by I, and the target covariance vector is \(\sqrt S\,F\in\ell^2\). Thus \(b=(I+A)^{-1}\sqrt S\,F\in\ell^2\) exists and is the full Gaussian linear optimizer. Conditional-expectation orthogonality gives
\[
P_G-q_{\rm lin}=E_p|E[X\mid Y]-b\cdot Y|^2
=\int\frac{|n-\ell\,b\cdot Y|^2}{\ell}\,d\gamma.
\]
Here n is the target-first-moment density; for a summable spin source it exists and \(|n|\le\|X\|_\infty\ell\). Mutual absolute continuity makes the formula unambiguous. This fills in the countable meaning of the displayed finite-looking notation without changing the claim.

Inverse moments can control the denominator in Hölder estimates, but they do not supply a summable bound for all Hermite degrees of the numerator. No uniform-degree tail, finite smooth-record sufficiency, complete posterior-law coupling, positive Binder amplitude, fixed-power full field limit or special conformal convergence follows. The new useful input is exactly the dimension-independent likelihood budget and its sharper original-SQ energy calibration.

The author file and all source files were left unchanged. No numerical calibration is used as a proof premise. The complete saved review was read back, checked for control characters, and bound in adjacent frozen metadata.

