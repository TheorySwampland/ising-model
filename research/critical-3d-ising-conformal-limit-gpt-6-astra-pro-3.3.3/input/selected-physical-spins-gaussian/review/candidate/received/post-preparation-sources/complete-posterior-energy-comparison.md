# Complete posterior-energy comparison for sparse erasures and matched Gaussian channels

Adopted in Ising 3.3.3, batch 43, with the [complete review](../../../preparation/source/work/review-complete-posterior-energy-comparison.md) and [coordinating audit](../../../../../../work/review-gaussian-channel-likelihood-chain.md). The [GLM companion](gaussian-likelihood-moment-budget.md) strengthens the original SQ error and supplies likelihood moments. The exact v1/v2/v3 and reviews are preserved in the [frozen archive](../../../../../gaussian-channel/frozen-manuscripts.json); the EG proof below is unchanged.

2026-10-08 UTC. Ising 3.3.3. Native/reflection author. This manuscript was first preserved in three complete messages during a filesystem outage, then written after service returned. It is a finite ferromagnetic prediction theorem followed by actual-lattice calibrations. It does not assume a Gaussian spin prior or a degree-tail theorem.

Under the covariance calibrations below, where κ stays bounded, the full erasure record and the full sitewise Gaussian record have asymptotically equal optimal quadratic prediction energies, relative to either nonzero energy, for positive linear spin targets when the individual sampling probabilities and calibrated covariance-square budget vanish. Every microscopic Gaussian coordinate remains available. The comparison does not compress that record to finitely many smooth tests.

The original author proof gives EG3. The sharper negative side in EG10a was suggested during current's first-pass review and independently reconstructed by the author and coordinator. Its participation is stated explicitly; it is not labelled a non-participating review of that additional step. The common linear benchmark in EG11a retains SO/PS attribution.

## 1. Finite objects and result

Let \(\mu_0\) be a finite zero-field pair-ferromagnetic Ising law with finite couplings. Let
\[
 X=\sum_x a_x\sigma_x,\quad a_x\ge0,\qquad
 V=E X^2,\quad G_{ij}=E[\sigma_i\sigma_j],\quad F_i=E[X\sigma_i].
\]
Choose a finite observation set I and independent \(\xi_i\sim\operatorname{Bernoulli}(\pi_i)\), independent of the spins, with \(0\le\pi_i\le1/2\). The erasure record includes all absence flags. The Gaussian noises below are independent standard normals, also independent of the spins:
\[
 \mathsf E=(\xi,\sigma_{\{i:\xi_i=1\}}),\qquad
 Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad s_i=\frac{\pi_i}{1-\pi_i},
\]
\[
 P_E=E|E[X\mid\mathsf E]|^2,\qquad
 P_G=E|E[X\mid Y]|^2.
 \tag{EG1}
\]
Coordinates with \(\pi_i=0\) are omitted. These are two distinct experiments on exactly the same spin prior. Their complete posterior energies equal V minus their optimal quadratic prediction risks. No restriction is imposed on the predictor's complexity.

Write
\[
 \Pi=\operatorname{diag}(\pi_i),\quad
 K=\Pi^{1/2}G_I\Pi^{1/2},\quad \kappa=\|K\|,
 \quad S_F=\sum_i\pi_iF_i^2,\quad \pi_* =\max_i\pi_i,
\]
\[
 \beta_i=\sum_{j\ne i}\pi_jG_{ij}^2,
 \qquad \beta_2=\max_i\beta_i.
 \tag{EG2}
\]

The first proof below establishes
\[
 -(2\beta_2+10\pi_*)S_F\le P_E-P_G\le2\beta_2S_F,
 \qquad
 |P_E-P_G|\le(2\beta_2+10\pi_*)\kappa V.
 \tag{EG3}
\]
The subsequent sharpening gives the stronger main estimate
\[
 \boxed{-2\pi_*S_F\le P_E-P_G\le2\beta_2S_F,\qquad
 |P_E-P_G|\le2\max\{\pi_*,\beta_2\}\kappa V.}
\]
In particular the erasure-minus-Gaussian side has no diagonal \(\pi_*\) cost. No small \(\kappa\), Dobrushin condition, spatial geometry, clipping, separation of target and observations, or polynomial truncation is required for the finite result.

## 2. The exact normalized external-field input

Let \(\nu\) be the original finite Ising law with arbitrary deterministic real external fields and fixed spins outside i. Put \(m=E_\nu\sigma_i\). The original Ding--Song--Sun Theorem 1.1, with perturbation \(h_i=+\infty\) and zero elsewhere, gives
\[
 0\le\frac{E_\nu[X\mid\sigma_i=+1]-E_\nu[X\mid\sigma_i=-1]}2
 \le F_i.
\]
Since \(\sigma_i\) is binary, this half-jump equals
\[
 a_i=\frac{\operatorname{Cov}_\nu(X,\sigma_i)}{1-m^2},
 \qquad 0\le a_i\le F_i,
 \qquad |\operatorname{Cov}_\nu(X,\sigma_i)|\le F_i(1-m^2).
 \tag{EG4}
\]
For \(X=\sigma_k\), the same assertion has upper bound \(G_{ki}\). Reference F and G always refer to the original zero-field law, not to an intermediate random field. This is the normalized arbitrary-field half-jump inequality, not just the weaker covariance-entry inequality.

Finite couplings and no direct pin at i give \(1-m^2>0\); no uniform lower bound on this variance is used. A target summand at i has half-jump one, consistent with \(G_{ii}=1\). Other pins of either sign are allowed.

The primary statement was reopened directly at [Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Section 1, (1.1), Theorem 1.1/(1.3). Its background field permits arbitrary real values and infinite signed pins. This theorem retains its original proof provenance already audited in CR; no withdrawn alternative appendix proof is used. The fresh read here is of the setup, theorem and its normalized single-pin consequence, not another complete audit of every section of DSS.

## 3. One binary channel and its Gaussian filter

Condition on any background observation O which excludes the channel at i. Put
\[
 m=E[\sigma_i\mid O],\qquad
 a=\frac{\operatorname{Cov}(X,\sigma_i\mid O)}{1-m^2},
 \qquad v=1-m^2.
\]
Binary regression gives
\[
 E[X\mid O,\sigma_i]=E[X\mid O]+a(\sigma_i-m).
\]
After any channel depending only on \(\sigma_i\), the additional target posterior energy, conditional on O, is \(a^2\) times the additional posterior energy for \(\sigma_i\). In particular the erasure increment is
\[
 \pi a^2v.
 \tag{EG5}
\]

For the Gaussian channel use the equivalent continuous observation
\[
 Y_t=t\sigma+B_t,\quad 0\le t\le s,
 \qquad m_t=E[\sigma\mid Y_{[0,t]}]
             =\tanh(\operatorname{atanh}(m)+Y_t).
\]
The terminal observation is sufficient, and \(Y_s/\sqrt{s}\) has law \(\sqrt{s}\sigma+Z\). The innovation
\[
 W_t=Y_t-\int_0^t m_u\,du
\]
is Brownian in the observation filtration: it is a continuous martingale with quadratic variation t. Applying Itô's formula to the displayed Bayes expression yields
\[
 dm_t=(1-m_t^2)\,dW_t.
 \tag{EG6}
\]
All coefficients are bounded. Thus the martingale and expectation passages below are legitimate without an unbounded stopping argument. If \(m=\pm1\), all gains are zero and the formulae extend directly.

Set \(M(s,m)=E(m_s-m)^2\). The Gaussian target increment is \(a^2M(s,m)\), and
\[
 M(s,m)=\int_0^s E f(m_t)\,dt,\qquad f(z)=(1-z^2)^2.
\]
The binary generator is \(Lf=(1/2)(1-z^2)^2f''(z)\). Since \(|f''|\le8\) on \([-1,1]\), \(|Lf|\le4\), and a second integration gives
\[
 |M(s,m)-sv^2|\le2s^2.
\]
At \(s=\pi/(1-\pi)\), \(\pi\le1/2\),
\[
 |\pi v-sv^2|\le\pi m^2+(s-\pi)\le\pi m^2+2\pi^2,
 \qquad 2s^2\le8\pi^2.
\]
Consequently
\[
 |\pi v-M(s,m)|\le\pi m^2+10\pi^2.
 \tag{EG7}
\]

## 4. An exact one-sided improvement

The best scalar linear predictor in the Gaussian channel already gives
\[
 M(s,m)\ge\frac{s v^2}{1+sv},
\]
because the observation variance is \(1+sv\) and its covariance with the spin is \(\sqrt{s}v\). Hence
\[
 \pi v-M(s,m)
 \le\pi v-\frac{s v^2}{1+sv}
 =\frac{\pi v m^2}{1+sv}\le\pi m^2.
 \tag{EG8}
\]
This holds for every \(\pi<1\), with no diagonal \(\pi^2\) term. With EG4 and EG7, the conditional target-energy difference of a single replacement is absolutely at most \(F_i^2(\pi m^2+10\pi^2)\), and erasure minus Gaussian is at most \(F_i^2\pi m^2\). These compare conditional energies under the same background, not pointwise data values in two sample spaces.

## 5. Hybrid backgrounds remain original Ising fields and pins

Fix i. At every \(j\ne i\), choose exactly one channel: its erasure channel of probability \(\pi_j\), or its Gaussian channel of precision \(s_j\). All channels are conditionally independent given spins. Let O be this remaining record.

Given any realization of O, the spin law is precisely the original ferromagnet with the revealed erasure pins and fields \(h_j=\sqrt{s_j}Y_j\) at Gaussian sites. The Gaussian likelihood is
\[
 \exp\{\sqrt{s_j}Y_j\sigma_j-s_j\sigma_j^2/2\},
\]
whose quadratic term is constant. Thus there is no extra pair coupling and no change in the zero-field reference G. Absence flags carry no spin information.

Reveal the other channels in any deterministic order. For predicting \(\sigma_i\), an erasure at j increases posterior energy by at most \(\pi_jG_{ij}^2\), by EG4--EG5. A Gaussian channel at j increases it by at most \(s_jG_{ij}^2\), since \(M(s,m)\le s\). The martingale variance decomposition adds these increases. The original mean of \(\sigma_i\) is zero. Therefore
\[
 E|E[\sigma_i\mid O]|^2
 \le\sum_{j\text{ erasure}}\pi_jG_{ij}^2
     +\sum_{j\text{ Gaussian}}s_jG_{ij}^2
 \le2\beta_i.
 \tag{EG9}
\]
There is only one channel type per j, not a simultaneous sum of two channels. The last inequality uses \(s_j\le2\pi_j\). The background excludes i; including its own Gaussian signal here would introduce a self-information term. Arbitrary signs of revealed spins and Gaussian fields are covered by EG4.

## 6. The complete experiment and its common linear benchmark

Order I and successively replace each erasure channel by its matched Gaussian channel. For an adjacent pair of hybrid experiments, remove the channel being changed and condition on their common remaining background O. Its unconditional distribution is the same in both experiments: the prior and all other channels are unchanged.

Apply EG7--EG8, average the background using EG9, then sum the adjacent differences. The exact coordinate-dependent bounds are
\[
 P_E-P_G\le2\sum_i\pi_iF_i^2\beta_i,
 \qquad
 |P_E-P_G|\le\sum_i\pi_iF_i^2(2\beta_i+10\pi_i).
 \tag{EG10}
\]
No optimizer estimate, exceptional event, independence between a and m, or factorization of their expectations is used. The pointwise bound \(|a|\le F_i\) is applied before averaging.

During current's first-pass review, the following sharper Gaussian-minus-erasure bound was suggested and then independently recomputed by the author and coordinator. From EG6,
\[
 M'(s)=E(1-m_s^2)^2\le E(1-m_s^2)=v-M(s),
\]
so \(M(s,m)\le v(1-e^{-s})\le sv\). Thus
\[
 a^2[M(s,m)-\pi v]\le F_i^2(s-\pi)=F_i^2\pi s
 \le2F_i^2\pi^2.
\]
The telescope improves EG10 to
\[
 \boxed{-\sum_i\pi_i s_iF_i^2\le P_E-P_G
             \le2\sum_i\pi_iF_i^2\beta_i,}
 \qquad
 -2\pi_*S_F\le P_E-P_G\le2\beta_2S_F.
 \tag{EG10a}
\]
The earlier conservative EG3 remains correct; this participation is not silently recast as an author-only discovery or as a fully non-participating review of EG10a.

Covariance Cauchy--Schwarz gives \(FF^T\preceq VG_I\). Congruence by \(\Pi^{1/2}\) and the rank-one operator norm yield
\[
 S_F=\|\Pi^{1/2}F\|^2\le\kappa V.
 \tag{EG11}
\]
This is an operator-norm bound, not a trace estimate. EG3 and its strengthening now follow.

For a relative comparison, both experiments contain the earlier SO/PS covariance-matched linear benchmark. Indeed the erasure coordinates \(\xi_i\sigma_i/\pi_i\) and Gaussian coordinates \(Y_i/\sqrt{s_i}\) both have covariance \(G_I+\Pi^{-1}-I\), and both have target covariance F. Their common optimal linear energy is
\[
 q=F^T(G_I+\Pi^{-1}-I)^{-1}F
  =v_F^T(I-\Pi+K)^{-1}v_F,
 \qquad v_F=\Pi^{1/2}F.
\]
As \(I-\Pi+K\preceq(1+\kappa)I\), one has
\[
 q\ge\frac{S_F}{1+\kappa},\qquad q\le\min\{P_E,P_G\}.
\]
If \(S_F>0\),
\[
 \boxed{\frac{|P_E-P_G|}{\min\{P_E,P_G\}}
       \le2(1+\kappa)\max\{\beta_2,\pi_*\}.}
 \tag{EG11a}
\]
If \(S_F=0\), EG4 and the sequential channel budgets give both energies zero; no \(0/0\) ratio is taken. Empty I and \(V=0\) likewise have zero scores. The complete finite result needs no spatial estimate.

## 7. A structural fact about Gaussian output, not a sufficiency proof

For the all-Gaussian experiment set \(S=\operatorname{diag}(s_i)\), and let p(y) be its Lebesgue density. Direct finite differentiation gives
\[
 \nabla^2\log p(y)=-I+S^{1/2}
       \operatorname{Cov}_{h=\sqrt S y}(\sigma_I)S^{1/2}.
\]
This conditional covariance is positive semidefinite. By FKG it has nonnegative entries, and DSS bounds every entry by \(G_I\). For every signed vector z, its weighted quadratic form is therefore at most
\( |z|^TS^{1/2}G_IS^{1/2}|z|\). With \(\kappa_s=\|S^{1/2}G_IS^{1/2}\|\),
\[
 -I\preceq\nabla^2\log p(y)\preceq-(1-\kappa_s)I.
 \tag{EG12}
\]
For \(\kappa_s<1\), the full Gaussian output law is uniformly strongly log-concave. This neither identifies the prior as Gaussian nor proves raw-spin polynomial approximation, finite smooth-record sufficiency, or a high-frequency information remainder. Coarse linear projections of Gaussian records generally introduce nonlocal quadratic spin terms. The local-field DSS argument cannot automatically be applied after such compression.

## 8. Actual critical lattice calibrations

The finite theorem allows any positive spin-linear target, which need not equal the profile defining the mask. For the actual critical free three-dimensional model, take
\[
 w_i=e^{-|i|^2/(2R^2)},\quad
 \lambda_R=\sum_iw_iG_\infty(0,i),\quad
 s_i=\frac{\alpha w_i}{\lambda_R},\quad
 \pi_i=\frac{s_i}{1+s_i}.
\]
The previously proved Gaussian Schur estimate gives
\(\|S^{1/2}G_\infty S^{1/2}\|\le\alpha\), because
\(\sum_jG_\infty(i,j)w_j\le\lambda_R\). Finite-free covariance domination preserves \(\kappa_H\le\kappa_{s,H}\le\alpha\) in every containing box, using these same fixed infinite-state mask parameters.

The infrared pointwise bound gives
\(\sup_i\sum_{j\ne i}w_jG_\infty(i,j)^2\le CR\). Therefore, on a tail with \(\lambda_R\ge\alpha_0\), uniformly for \(0<\alpha\le\alpha_0\),
\[
 \pi_*\le\frac\alpha{\lambda_R},\qquad
 \beta_2\le\frac{C\alpha R}{\lambda_R},
\]
\[
 -\frac{C\alpha^2V}{\lambda_R}
 \le P_E-P_G\le\frac{C\alpha^2VR}{\lambda_R},
 \qquad
 |P_E-P_G|\le\frac{C\alpha^2VR}{\lambda_R}.
 \tag{EG13}
\]
Here V may be the actual positive target's variance; finite-box versions use \(V_H\), or its infinite upper bound. On the original SQ radii, \(\lambda_R\ge cR^{3/2}\), giving error at most \(C\alpha^2VR^{-1/2}\). No Binder premise is needed.

Dividing by \(\alpha^3V\) instead gives \(CR/(\alpha\lambda_R)\). The displayed bound gives a vanishing cubic-scale error when \(\alpha\lambda_R/R\to\infty\); on SQ, \(\alpha\gg R^{-1/2}\) suffices. This bound does not establish such a comparison for arbitrary faster-vanishing strengths. In contrast, the relative posterior-energy error EG11a is at most \(C(1+\alpha)\alpha R/\lambda_R\), tending to zero on SQ for every bounded positive strength schedule.

For a fixed nonzero nonnegative smooth compact plane profile \(\rho\), use the original plane calibration
\[
 \lambda_R=\|\rho_R^{1/2}G_\infty^{\rm plane}\rho_R^{1/2}\|,
 \qquad s_i=\alpha\rho(i/R)/\lambda_R,
 \qquad\pi_i=s_i/(1+s_i).
\]
The same finite/infinite norm comparison gives \(\kappa\le\alpha\). The plane infrared square sum is at most \(C_\rho\log(2+R)\), so
\[
 \pi_*\le\frac{C_\rho\alpha}{\lambda_R},\quad
 \beta_2\le\frac{C_\rho\alpha\log(2+R)}{\lambda_R},\quad
 |P_E-P_G|\le\frac{C_\rho\alpha^2V\log(2+R)}{\lambda_R}.
 \tag{EG14}
\]
The same small-probability tail condition \(\max_i s_i\le1\) is understood. Whenever the previously established actual plane calibration \(\lambda_R/\log R\to\infty\) is used, EG14 vanishes after division by V for fixed bounded strengths, uniformly in positive targets. A sufficient condition for this displayed bound to vanish at cubic scale is \(\alpha\lambda_R/\log R\to\infty\). The growth theorem is an imported spatial input; the channel proof establishes the explicit error in EG14 without asserting any growth rate.

## 9. Outer, source, observation-window and scale limits

First fix a finite observation window, a finite positive source, and all \(\pi_i,s_i\). Exhaust free outer boxes. Finite spin atom probabilities converge. The erasure posterior score is a finite sum with positive atom denominators, hence converges.

For the Gaussian score write \(p_H(y)\) for the output density and \(n_H(y)\) for its target-first-moment density. Then
\[
 P_{G,H}=\int\frac{n_H(y)^2}{p_H(y)}\,dy.
 \tag{EG15}
\]
At these fixed finite supports they are finite mixtures of Gaussians with the same fixed means and covariance. They converge pointwise; \(|n_H|\le\|X\|_\infty p_H\), and \(p_H\) is bounded by the sum of that finite family of Gaussian densities. Dominated convergence proves score convergence without any bound on optimizer coefficients.

Next remove a positive summable source cutoff at fixed width. Its deterministic coefficient tail bounds \(\|X-X_L\|_\infty\); conditional expectation is an L² contraction in either experiment. Both posterior energies converge, and the finite positive source budgets have their corresponding limits.

Finally increase observation windows. Couple all erasure bits to one countable independent mask and all Gaussian coordinates to one countable independent noise family. For the Gaussian bulk profile at fixed width, \(\sum_i\pi_i<\infty\), so the erasure mask is almost surely finite. For Gaussian observations, the increasing coordinate sigma-fields give L² convergence of conditional expectations by the martingale convergence theorem. No assertion that Gaussian noise itself belongs to \(\ell^2\) is required. Uniform finite-window inequalities and convergent nonnegative budgets close EG10a--EG14 in the complete countable experiment. Only after these passages may width, the SQ subsequence where invoked, and a strength schedule vary:
\[
 \begin{gathered}
 \text{finite supports}\longrightarrow
 \text{free outer exhaustion}\longrightarrow\text{summable source}\\
 \longrightarrow\text{full observation window}\longrightarrow
 \text{scale/strength limit}.
 \end{gathered}
 \tag{EG16}
\]
For the compact plane profile the observation set is finite at each scale. No compression to finitely many macroscopic smooth records is part of these passages.

## 10. Attribution, actual reading scope and remaining gap

The new finite step is the single-channel replacement with hybrid backgrounds and its complete-energy telescope. EG10a includes current's review contribution as recorded above. The normalized pin inequality remains DSS; the rank-one calibration remains CR/PS; the common Gaussian/erasure linear benchmark remains peer SO and own PS; all spatial estimates retain their prior authorship.

Relevant immutable checkpoints are:

- DSS, arXiv:2107.09243v3, Section 1 and Theorem 1.1/(1.3), directly reopened in this continuation. The needed single-pin consequence was rederived above. Current also directly reopened its normalized calculation (3.1)--(3.2). The previous full original-proof audit is not represented as a new full read here.
- SL/CR at `039ece100963c83ee62a17f93c3b258c1e325609`; CR blob `a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433`. The earlier complete audit supplies normalized pin and rank-one provenance. PS's finite spectral derivation was fully reopened immediately before the new channel calculation; its borrowed finite mechanism remains credited to SL/Unit 2/DSS.
- Peer SO at `7836e7516166b4fda2a4a293a7bea261830cfa1e`, blob `ce911f807040958e116d17113ce1d529c4325006`, previously read completely. Its linear benchmark is reconstructed in EG11a; SO is not cited as already proving the full posterior-energy comparison.
- SQ at `995e3259167d8cbda3e8b6b28ae0d73178d0737a`, blob `77a199ed444beac95363118679e9e1748b455c94`, previously read completely with its review. GHSC2 at the same commit, blob `e6ef035f99f0058436c54cf3563d6a8c9a8a991e`, directly inspected through lines 1--105, supplies the actual Gaussian normalization. The source scopes used for the earlier SQ/Binder work are retained.
- The optional actual all-scale plane-growth statement is peer 3.3.2 AL1--AL5, `work/all-scale-linear-observation.md`, at `76bb137fbaa4b37527ad948e6eb10d8d02e0b08a`, blob `102fe470303792220415117903743aed5a73e852`. The full main and review were audited previously; the exact main was freshly fetched and its lines 1--190 reread here, including the susceptibility identity, translation/Cauchy plane comparison and all-scale consequence. Its susceptibility-growth input remains the original unit's blob `291f4e8547cb2201c2b0be9a8de993ea032d4d8b`, not a result of this channel argument. EG14 itself is an explicit error estimate independent of invoking that growth. No new full audit of the upstream susceptibility proof is asserted in this continuation.

The prior in the Gaussian experiment is still the actual Ising law, and all microscopic Gaussian observations remain present. The theorem compares complete posterior energies and optimal quadratic risks. It does not construct a coupling with \(E|M_E-M_G|^2\to0\), nor prove posterior-law, total-variation or Le Cam equivalence. Uniform energy comparison for a specified family of positive targets should not be renamed an equivalence of all statistical decisions.

It also does not prove finite smooth-record sufficiency, CP17, raw-degree Jackson, positive Binder amplitude, a full fixed-power spin law, or conformal covariance. In particular EG12 is not substituted for a high-frequency information estimate. The useful reduction is that the complete erasure-energy question can now be transferred to the full sitewise Gaussian channel at the displayed error and strength/scale order.
