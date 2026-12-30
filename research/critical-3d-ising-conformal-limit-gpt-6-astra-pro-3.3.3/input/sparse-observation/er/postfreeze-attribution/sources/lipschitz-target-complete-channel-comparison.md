# Complete erasure--Gaussian energy comparison for Lipschitz targets

Adopted in Ising 3.3.3, batch 48, after the [complete review with its preliminary-overlap disclosure](review-lipschitz-target-complete-channel-comparison.md). Peer 3.3.5 previously published PI3–PI5 for Lipschitz functions of a positive scalar target and NPR4–NPR5 for signed-vector positive-envelope pin contraction; the [exact prior intersection](../../../../finite-strength-general-targets/peer-pi-overlap.md) is credited. This manuscript writes the weighted spin-Lipschitz, Euclidean-envelope and complete two-channel application used here. Its frozen mathematical body is unchanged.

2026-10-08 UTC. Ising 3.3.3. New scratch author: old-unit investigator, following the coordinator's requested extension of the published positive-target EG mechanism. This manuscript supplies the target-envelope extension and its full original-record limits. It does not import any new Gaussian latent-deconvolution manuscript. Complete independent review is required before adoption.

The ordered-coupling idea is the already published BL mechanism. The binary channel replacement, its one-sided sharpening and the original Gaussian-source square budget retain EG/GLM authorship. Neither the finite replacement mechanism nor DSS is claimed new. The new scope is a general Lipschitz function of finitely many signed linear observables, with an explicit common positive-source normalization.

## LG1. Finite statement with a weighted spin envelope

Let \(\mu\) be a finite zero-field free pair-Ising ferromagnet with finite nonnegative couplings. Write \(G_{xy}=E_\mu\sigma_x\sigma_y\). Suppose a deterministic real function \(\Phi\) on its spin configurations satisfies
\[
 |\Phi(\sigma)-\Phi(\tau)|\le\sum_x b_x|\sigma_x-\tau_x|,
 \qquad b_x\ge0.                                      \tag{LG1}
\]
Define the positive envelope source \(Z_b=\sum_xb_x\sigma_x\), its variance \(V_b=EZ_b^2\), and \(A_i=E[Z_b\sigma_i]=\sum_xb_xG_{xi}\). Let \(I\) be a finite observation set and \(0\le\pi_i\le1/2\), \(s_i=\pi_i/(1-\pi_i)\). Omit zero-probability coordinates. Observe either the complete original erasure record, including all flags, or all Gaussian coordinates:
\[
 \mathsf E=(B,\sigma_B),\quad B_i\ \hbox{independent Bernoulli}(\pi_i);
 \qquad
 \mathsf G=(\sqrt{s_i}\sigma_i+N_i)_{i\in I}.            \tag{LG2}
\]
The noises and flags are independent of the original spins. Put
\[
 U=\Phi-E_\mu\Phi,\quad
 P_\bullet(\Phi)=E|E[U\mid\mathsf\bullet]|^2,\quad
 S_b=\sum_i\pi_i A_i^2,\quad
 \beta_i=\sum_{j\ne i}\pi_jG_{ij}^2,\quad
 \beta_*=\max_i\beta_i,\quad \pi_*=\max_i\pi_i,
\]
\[
 \kappa=\|\Pi^{1/2}G_I\Pi^{1/2}\|,\qquad
 \Pi=\operatorname{diag}(\pi_i).
\]
The finite theorem is
\[
 \boxed{\quad
 -\sum_i\pi_i s_i A_i^2
 \le P_E(\Phi)-P_G(\Phi)
 \le2\sum_i\pi_i A_i^2\beta_i ,
 \quad}                                               \tag{LG3}
\]
and consequently
\[
 |P_E(\Phi)-P_G(\Phi)|
 \le2\max\{\pi_*,\beta_*\}\,S_b
 \le2\max\{\pi_*,\beta_*\}\,\kappa V_b.                  \tag{LG4}
\]
Constants added to \(\Phi\) change neither side. The difference between the two uncentered squared posterior means equals the same displayed difference, since their common prior mean squared cancels. There is no positivity, oddness or monotonicity assumption on \(\Phi\), and no complexity restriction on either predictor.

## LG2. Normalized half-jump for arbitrary fields and signed pins

Fix any background external field and any common pin pattern away from site \(i\), with no pin at \(i\). Let \(\nu_+\) and \(\nu_-\) be the spin laws with the additional pin \(\sigma_i=+1\) and \(-1\). They admit an ordered coupling \(\sigma^+\ge\sigma^-\) coordinatewise. One finite proof runs the same heat-bath site updates and uniforms in both chains. Ferromagnetic couplings make each update probability increasing in the neighboring spins. Common fields and mixed-sign common pins do not alter this monotonicity. Starting from ordered states and taking a stationary joint subsequential limit gives the required coupling of the finite irreducible unpinned chains.

The original DSS Theorem 1.1, applied to a nonnegative perturbation infinite only at \(i\), gives
\[
 0\le\frac{E\sigma_x^+-E\sigma_x^-}{2}\le G_{xi}.         \tag{LG5}
\]
Its comparison field on the right is zero, on the same original graph; spin flip makes that right half-jump exactly \(G_{xi}\). Common signed pins are allowed in the background field. At \(x=i\) the bound is \(1=G_{ii}\).

Using LG1 inside this ordered coupling proves
\[
 \left|\frac{E_{\nu_+}\Phi-E_{\nu_-}\Phi}{2}\right|
 \le\frac12\sum_x b_x E(\sigma_x^+-\sigma_x^-)
 \le A_i.                                             \tag{LG6}
\]
If \(m=E_\nu\sigma_i\) and \(v=1-m^2>0\), binary regression identifies this half-jump with
\[
 a_i=\frac{\operatorname{Cov}_\nu(\Phi,\sigma_i)}{1-m^2}.
                                                               \tag{LG7}
\]
No lower bound on \(v\) is needed. If a degenerate background fixes the spin, all its channel gains vanish and it may be omitted. Reference \(G,A_i\) always belong to the original zero-field law, not a randomly tilted one.

The primary setup and Theorem 1.1/(1.3) of Ding--Song--Sun, arXiv:2107.09243v3, were freshly opened directly at https://arxiv.org/html/2107.09243v3 (introduction and statement, 2026-10-08 UTC). They allow arbitrary real background fields and signed infinite pins, with finite background field at the site receiving the infinite perturbation. This is the original normalized theorem already used in EG/BL, not the withdrawn alternative appendix argument. A new full audit of its primary proof is not claimed here.

## LG3. One binary site channel for an arbitrary target

Condition on a background record \(O\) excluding the channel at \(i\). It consists of erasure channels or Gaussian channels at other sites. It changes the spin prior only to real fields and signed pins: the Gaussian likelihood is proportional to \(\exp(\sqrt{s_j}y_j\sigma_j)\), because \(\sigma_j^2=1\); absent erasure flags are spin independent. Hence LG6 applies for every such background realization.

With \(m=E[\sigma_i\mid O]\), \(a\) as in LG7, binary regression gives
\[
 E[\Phi\mid O,\sigma_i]=E[\Phi\mid O]+a(\sigma_i-m).
\]
Any extra channel using only \(\sigma_i\), with noise conditionally independent of the remaining spins, therefore increases the target posterior energy by \(a^2\) times its increase for \(\sigma_i\). The erasure gain is \(\pi a^2(1-m^2)\).

For the Gaussian channel, use \(Y_t=t\sigma_i+B_t\). Its posterior is
\[
 m_t=\tanh(\operatorname{atanh}m+Y_t),\qquad
 dm_t=(1-m_t^2)\,dW_t,
\]
where \(W_t=Y_t-\int_0^t m_u\,du\) is the innovation Brownian motion. The terminal observation is sufficient and is equivalent to precision \(s\). Write
\[
 M(s,m)=E(m_s-m)^2,\qquad v=1-m^2.
\]
Itô isometry gives \(M'(s)=E(1-m_s^2)^2\). Since
\[
 E(1-m_s^2)=v-M(s),
\]
one has \(M'(s)\le v-M(s)\), and therefore \(M(s,m)\le v(1-e^{-s})\le sv\). All coefficients are bounded, so these expectation identities need no unbounded stopping argument.

The scalar linear predictor in the same Gaussian channel has energy \(sv^2/(1+sv)\), giving the opposite bound. At \(s=\pi/(1-\pi)\),
\[
 M(s,m)-\pi v\le (s-\pi)v\le\pi s,
\]
\[
 \pi v-M(s,m)
 \le\pi v-\frac{sv^2}{1+sv}
 =\frac{\pi v m^2}{1+sv}\le\pi m^2.                    \tag{LG8}
\]
Multiplication by \(a^2\le A_i^2\) yields both replacement directions. The target may have a nonzero mean; the common background mean cancels from the orthogonal martingale energy increment.

## LG4. Complete finite telescope and its envelope budget

For the remaining hybrid background, reveal the other channels in any deterministic order. Apply the normalized spin half-jump bound with target \(\sigma_i\) at each step. An erasure channel at \(j\) contributes at most \(\pi_jG_{ij}^2\); a Gaussian one contributes at most \(s_jG_{ij}^2\). Since \(s_j\le2\pi_j\), zero prior magnetization and martingale orthogonality give
\[
 E|E[\sigma_i\mid O]|^2\le2\sum_{j\ne i}\pi_jG_{ij}^2
 =2\beta_i.                                           \tag{LG9}
\]
There is exactly one channel at each \(j\); the estimate does not count simultaneous Gaussian and erasure observations. The current site \(i\) is excluded.

Replace channels one at a time. Adjacent experiments share the same remaining background law. Apply LG8 with the pointwise target bound LG6, then average using LG9, then sum the adjacent energy differences. This proves LG3. No independence between the random slope \(a\) and magnetization \(m\) is asserted or needed.

Covariance Cauchy--Schwarz on the original positive envelope source gives
\[
 AA^\top\preceq V_bG_I.
\]
After congruence by \(\Pi^{1/2}\), the left side is rank one with operator norm \(S_b\). Hence \(S_b\le\kappa V_b\), proving LG4. This is not an entrywise-to-Loewner inference. It does not bound the error by the possibly much smaller variance of the nonlinear target.

## LG5. Lipschitz functions of signed vector observables

Let \(m\) be finite, let \(v_{j,x}\) be deterministic signed coefficients, and let \(N>0\) be a deterministic normalization. Define
\[
 T_j=N^{-1}\sum_xv_{j,x}\sigma_x,\qquad
 \Phi=F(T_1,\ldots,T_m),
\]
where \(F:\mathbb R^m\to\mathbb R\) is globally \(L\)-Lipschitz for the Euclidean norm. It may in particular be bounded Lipschitz. The exact spin envelope
\[
 b_x=\frac{L}{N}\left(\sum_{j=1}^m v_{j,x}^2\right)^{1/2}
                                                               \tag{LG10}
\]
satisfies LG1, by the Euclidean triangle inequality. This avoids an unnecessary factor \(m\) from summing separate coordinate Lipschitz constants. More generally another declared norm uses the corresponding coefficient-vector norm in LG10.

If \(|v_{j,x}|\le C_j w_x\), \(N=\sqrt{V_w}\), and \(V_w=E(\sum_xw_x\sigma_x)^2\), write
\[
 B=L\left(\sum_j C_j^2\right)^{1/2}.
\]
Then \(0\le b_x\le Bw_x/\sqrt{V_w}\) and \(V_b\le B^2\), using \(G_{xy}\ge0\). The same estimate holds uniformly in finite free boxes if \(V_w\) is the prescribed infinite-state variance and their covariance is dominated entrywise by the infinite one. Thus no normalization by \(\operatorname{Var}F(T)\) or a signed source variance is substituted.

## LG6. Actual SQ bulk calibration

Now use the prescribed infinite critical free nearest-neighbor Ising law on \(\mathbb Z^3\), the same SQ list, and
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 \lambda=\sum_xw_xG(0,x),\quad V_w=E(\sum_xw_x\sigma_x)^2.
\]
Keep exactly the full original mask with \(\pi_x=s_x/(1+s_x)\), \(s_x=\alpha w_x/\lambda\), and \(0<\alpha\le\alpha_0\le1\). Since \(\lambda\ge1\), \(\pi_x\le1/2\). The Gaussian experiment uses these same complete sitewise precisions.

The Gaussian-source Schur bound is \(\kappa\le\alpha\). Published GLM9--GLM10, on this same SQ sequence and including every diagonal and all source tails, give
\[
 \max\{\pi_*,\beta_*\}
 \le C\alpha\min\left\{\frac R\lambda,
       \frac{\lambda(1+\log R)}W\right\}
 \le C\alpha\frac{\sqrt{1+\log R}}R.                    \tag{LG11}
\]
Consequently, for \(T_j=X_{v_j}/\sqrt{V_w}\), \(|v_{j,x}|\le C_jw_x\),
\[
 \boxed{\quad
 |P_E(F(T))-P_G(F(T))|
 \le C L^2\left(\sum_jC_j^2\right)\alpha^2
       \frac{\sqrt{1+\log R}}R .
 \quad}                                               \tag{LG12}
\]
The sharper negative side separately gives
\[
 P_E(F(T))-P_G(F(T))\ge
 -C L^2\left(\sum_jC_j^2\right)\alpha^2/\lambda.
                                                               \tag{LG13}
\]
No Binder-vanishing assumption enters this theorem. The targets may overlap every observation site. The estimate is uniform over deterministic coefficient arrays and Lipschitz functions with the displayed common envelope, including scale-dependent choices obeying it. Fixed finite smooth macro sources are examples. There is no claim for data-dependent coefficients or observation-adaptive targets.

## LG7. Finite volume, source and full-record limits

At fixed \(R,\alpha\), first fix finite observation support \(I\) and finite source support \(J\) for all target coordinates. Put both in a containing finite free graph. Keep \(w,\lambda,V_w\) equal to the prescribed infinite-state quantities. The finite theorem applies with its own zero-field covariance; domination by the infinite covariance gives the uniform envelope budget \(V_{b,H}\le B^2\), \(\kappa_H\le\alpha\), and the infinite spatial upper bounds for \(\pi_*,\beta_*\).

Exhaust the free outer boxes at those fixed supports. All spin atom probabilities and target values converge. The erasure posterior energy is a finite atom sum with positive limiting denominators. For the Gaussian channel it is \(\int n_H(y)^2/p_H(y)\,dy\); the target is bounded on its finite spin support, and the Gaussian mixture has a fixed finite collection of means. The estimate \(n_H^2/p_H\le C_{I,J,R}p_H\), with uniform Gaussian tails and local positivity of the limiting density, passes the energies. Centering by \(E\Phi\) also converges.

Next remove \(J\) at fixed width and \(I\). Global Lipschitz continuity gives the deterministic bound
\[
 |\Phi_J-\Phi|
 \le\frac{L}{\sqrt{V_w}}\sum_{x\notin J}
             \left(\sum_jv_{j,x}^2\right)^{1/2}
 \le\frac{B}{\sqrt{V_w}}\sum_{x\notin J}w_x\longrightarrow0.
                                                               \tag{LG14}
\]
Conditional expectation is an \(L^2\) contraction, so both posterior energies converge. A globally Lipschitz but unbounded \(F\) is harmless here: at each fixed width its argument ranges over a deterministic bounded set because the original source coefficients are summable.

Finally increase observation windows to the full original record. All mask bits are coupled to the same independent Bernoulli family, and Gaussian noises to the same independent Gaussian family. The increasing observation sigma-fields give \(L^2\) convergence of the centered target posterior by the martingale projection theorem. In the erasure experiment \(\sum_x\pi_x<\infty\), so its mask is also almost surely finite; this does not permit dropping absence flags from its definition. No \(\ell^2\)-valued Gaussian-noise assumption is made.

The finite inequalities pass using their uniform full deterministic budgets. Only after these fixed-width passages is \(R\) varied along SQ. For each positive strength schedule bounded by the stated \(\alpha_0\), LG12 tends to zero; after division by \(\alpha_R^3\), its displayed error tends to zero if \(\alpha_R R/\sqrt{1+\log R}\to\infty\). Fixed \(\alpha>0\) is included. No converse or necessity for that schedule is asserted.

## LG8. Exact scope and sources

This is a comparison of complete posterior energies, equivalently optimal quadratic risks for each specified target. It supplies no coupling of posterior random variables, total variation comparison of posterior kernels, Le Cam equivalence, or automatic transfer of arbitrary losses. Even uniformity over a Lipschitz target class does not identify joint laws of the two posterior measures. It also does not construct retained-measurable finite tests or prove the original plane CP17.

Inputs read for this derivation: published EG's complete finite mechanism through EG11a was freshly read, retaining its earlier full audit and complete countable-limit conventions; published BL1--BL14 and its ordered-coupling proof were freshly read; GLM9--GLM13 and its same-SQ scope were freshly reread, retaining my complete earlier independent GLM review. Primary DSS's setup and normalized theorem were directly reopened as stated in LG2, not newly reproved. Exact saved source identities accompany this manuscript.

The finite target extension, its Euclidean coefficient envelope and explicit normalized nonlinear-target application are written out here. Original EG/GLM positivity restrictions are not silently reinterpreted as already containing this theorem. Independent review should check LG6 under arbitrary signed pins, the two adjacent-channel directions, the vector-norm constant and the ordered limits before adoption. No existing author file or other unit has been modified.
