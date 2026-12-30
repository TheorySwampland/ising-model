# Natural-plane cubic response and bounded-profile occupation in W3

> 第85批采用（2026-10-08 UTC）：NPC1–NPC23 已通过 review_native_initial_cost 的[完整独立非作者审稿](review-natural-plane-cubic-response-and-w3.md)。原同 SQ、原 Gaussian 源对加真空律和自然 plane 校准不变；三阶响应与固定上限确定速率族的 W3 结论仅在明确的亏损趋零条件下使用。冻结正文逐字保留；来源、引用映射及后冻结同行进展见[来源审计](../input/natural-plane-cubic-source-audit.md)。

2026-10-08 UTC. Unit Ising 3.3.3. Author: root. New manuscript NPC v1; a complete independent nonauthor review is required before adoption. The author developed the three-plane-slot response estimate and the positive cubic-moment argument after the VPR work. The designated future reviewer has so far received only published DE/OP/PH source-preparation tasks, not this unfrozen proof. Earlier author and reviewer objects are unchanged.

This note keeps the original critical state, SQ and ordered Gaussian-source pair-plus-vacuum law. It proves a naturally weighted third-response square bound of order delta to the power 2/65, and uses the exact general-rate cubic deletion identity to upgrade the natural-plane scalar occupation comparison to W3. Nonnegative deletion terms pay the cubic endpoint by a moment sandwich. No square moment of the deletion energy is used. Bounded deterministic modifiers of the natural plane are included with a fixed ceiling; they are not bounded modifiers of the original bulk rate.

The input credit is explicit: the discrete layer and natural-plane kernel belong to [NP] and [NPR], building on that unit's QT; the general-rate cubic identity and physical-label minimum bound belong to [DE] and [DER]; actual natural-plane output and genuine-descendant budgets belong to the already published [VPR] and [VPRR]. [OP] and [OPR] give the prior bounded-bulk-profile W3 and spatial law using MS cube uniform integrability. The newly read [PH] and [PHR] already give the four-slot auxiliary-source power 1/17 and the actual-to-matched-Gaussian Hermite obstruction. Their four-slot estimate overlaps a VPR intermediate step; this post-VPR reading does not change old freeze histories. The new three-slot estimate below is written in full.

## 1. Original quantities and the claims

Work on exactly the SQ integer radii and admitted fixed plane profiles of VPR: either a fixed nonzero nonnegative smooth compact profile on \(\mathbb R^2\), or \(\zeta(z)=e^{-|z|_2^2/2}\). Let \(P=\{0\}\times\mathbb Z^2\) and extend zeta_R by zero off P. All definitions below use the original full state, not a deleted-domain recalibration:
\[
 \begin{gathered}
 w_i=e^{-|i|_2^2/(2R^2)},\quad X=\sum_iw_i\sigma_i,\quad
 V=EX^2,\quad \lambda=(G*w)(0),\quad
 \delta=-\kappa_4(X)/(2V^2)\in[0,1],\\
 W_\zeta=\sum_{i\in P}\zeta_R(i),\quad
 \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|,\quad
 q_i=\zeta_R(i)/\lambda_\zeta,\quad
 \mu_i=\zeta_R(i)/W_\zeta,\quad \alpha=\lambda_\zeta/W_\zeta,\\
 V\asymp R^3\lambda,\quad cR^{3/2}\le\lambda\le CR^2,\quad
 G*w\le\lambda,\quad W_\zeta\asymp R^2,\quad
 \lambda_\zeta\asymp\lambda/R .
 \end{gathered} \tag{NPC1}
\]
Here q and mu vanish off P, mu is a plane probability, alpha is a covariance normalization, not observation strength. Each sum of rates is finite at fixed R. Constants may depend on the admitted profile and existing SQ constants.

The original law Q chooses ordered physical roots x,y with weights w_x w_y G_xy/V, then an original current of boundary x triangle y and an independent original vacuum current. C is their complete marked positive-union component. For x=y the physical root is retained. The complete infinite law and finite-box/source approximations are those of ID as used in VPR; C is finite almost surely. There is no auxiliary-source replacement of Q.

Fix a deterministic finite ceiling L>0. For every deterministic array 0<=r_i<=L on P, let q_i(r)=q_i r_i and use the same rates after deletion. Write
\[
 \begin{gathered}
 \Delta_C(i,j)=G_{ij}-G^{\,\mathbb Z^3\setminus C}_{ij},\quad
 K_r=\sqrt{q(r)}G\sqrt{q(r)},\quad
 B_{C,r}=\sqrt{q(r)}\Delta_C\sqrt{q(r)},\\
 M_r(C)=\sum_{i\in C}q_i r_i,\quad
 \Gamma_r(C)=\operatorname{Tr}B_{C,r}^{\,2},\quad
 \tau_r(C)=\operatorname{Tr}(B_{C,r}^{\,2}K_r),\\
 U(i,j,k)=-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)\ge0,\quad
 J_3(r)=\frac1{6V}\sum_{i,j,k}q_iq_jq_k r_ir_jr_k U(i,j,k)^2 .
 \end{gathered} \tag{NPC2}
\]
All tensor sums are ordered and include all repeated physical labels. The deleted spins are zero extended. Entrywise 0<=Delta_C<=G does not mean that Delta_C is positive semidefinite. The operator square B_{C,r} squared is positive, so 0<=tau_r<=L Gamma_r once ||K_r||<=L is checked below.

Use the original everywhere-positive bulk rate q_b=w/lambda only as coordinates. Put
\[
 \begin{gathered}
 K_b=\sqrt{q_b}G\sqrt{q_b},\quad
 u_i=\frac{w_i}{\sqrt{Vq_{b,i}}},\quad v=K_b^{1/2}u,\quad \|v\|=1,\\
 D_r=\operatorname{diag}(q(r)/q_b),\quad
 A_r=K_b^{1/2}D_rK_b^{1/2},\quad
 \nu_r(E)=\langle v,\mathbf1_E(A_r)v\rangle,\quad
 Z_r=\Lambda_r E_0,\quad \Lambda_r\sim\nu_r,\ E_0\sim\mathrm{Exp}(1)
 \text{ independent}.
 \end{gathered} \tag{NPC3}
\]
At fixed R, D_r is bounded by C_zeta L R. No bound independent of R is asserted for this diagonal multiplier. The bounded operator T_r=sqrt(D_r) K_b^(1/2) has T_r-star T_r=A_r and T_r T_r-star=K_r, so their nonzero norms agree. Thus ||A_1||=||K_1||=1 and 0<=A_r<=L A_1<=L I, with ||K_r||<=L. Also ||u|| squared=lambda sum(w)/V is finite and ||v|| squared=w transpose G w/V=1. The spectral probability nu_r lies in [0,L] and may have a zero atom. There is no simultaneous spectral coupling across different arrays.

**Theorem.** Uniformly over the original SQ tail and deterministic arrays in this fixed ceiling,
\[
 0\le J_3(r)\le C_\zeta L^3\delta^{2/65}.
 \tag{NPC4}
\]
Let H_r(t) be the normalized residual variance of the best linear predictor of X from the actual complete observations Y_i=sqrt(t q_i r_i) sigma_i+N_i, and let L_r(t)=E_Q exp(-t M_r). There are t_{zeta,L}>0 and C_{zeta,L}<infinity such that
\[
 0\le H_r(t)-L_r(t)\le C_{\zeta,L}t^2\delta^{1/68}
 \qquad(0\le t\le t_{\zeta,L},\ 0\le r\le L).
 \tag{NPC5}
\]
The signed-resolvent proof of this uniform extension of VPR is included; no Gaussian degradation of a merely damped likelihood estimate is used.

On any hypothesized branch of the SAME SQ with delta_R->0,
\[
 \begin{gathered}
 \sup_{0\le r\le L}
 W_3\big(\operatorname{Law}_{Q_R}M_r,\operatorname{Law}Z_r\big)\longrightarrow0,\\
 \sup_{0\le r\le L}E_{Q_R}[M_r\Gamma_r]\longrightarrow0,\qquad
 \sup_{0\le r\le L}E_{Q_R}\tau_r\longrightarrow0 .
 \end{gathered} \tag{NPC6}
\]
In particular the base natural-plane mass has cube uniform integrability along every such branch. A uniform finite third-moment bound alone would not establish this assertion. The suprema compare deterministic arrays; they do not admit a profile selected after seeing the current or the output. Neither the existence nor the impossibility of the collapse branch is proved.

## 2. One bulk slot and three plane slots

Set Z=X/sqrt(V), and for an integer normal displacement m let
\[
 T_m=\frac R{\sqrt V}\sum_z\zeta(z/R)\sigma_{(m,z)},\quad
 T^{(h)}=\frac1{2h+1}\sum_{m=-h}^hT_m,\quad
 \eta_3=-\kappa_4(Z,T_0,T_0,T_0)\ge0 .
 \tag{NPC7}
\]
NP's admitted profiles have the same-state estimates sup_m ||T_m||_6<=C and ||T_m-T_0||_2<=C(|m|/R)^(1/4) for |m|<=R. The sixth moments follow from the positive-source Wick bound and the stated second moments. Z and all positive averages T^(h) also have uniformly bounded sixth moments. No such small-variance sixth-moment estimate is applied to their signed difference.

For 0<=h<=R integer, the coefficients of T^(h) are bounded by C R/(h+1) times those of Z. For a compact profile this uses its fixed support and the lower Gaussian value on |m|<=R; for the specified Gaussian profile it is the exact tangential Gaussian factor and the bounded normal factor. Only the three plane slots are enlarged. Nonnegativity of the fourth-deficit kernel, including repeated labels, gives
\[
 0\le-\kappa_4(Z,T^{(h)},T^{(h)},T^{(h)})
       \le C\delta\left(\frac R{h+1}\right)^3,\qquad
 \eta_3\le C\left[
 \delta\left(\frac R{h+1}\right)^3+(h/R)^{1/4}\right].
 \tag{NPC8}
\]
To justify the second inequality, replace the three slots one at a time. Each difference term in the fourfold expectation is bounded by Holder with exponents 2,6,6,6. In each covariance product, the term containing the difference is bounded in L2 and the other covariance by the uniform second moments. Thus the cumulant difference is at most C||T_0-T^(h)||_2. At h=0 it is exactly zero.

For 0<delta<=1 take h=floor(R delta^(4/13)). Then h+1>=R delta^(4/13) and h/R<=delta^(4/13). The two terms give
\[
 0\le\eta_3\le C_\zeta\delta^{1/13}.
 \tag{NPC9}
\]
The microscopic h=0 case still has exactly zero approximation error and delta R cubed<=delta^(1/13). At delta=0, the h=0 coefficient comparison gives eta_3=0 directly. No R to the minus 1/4 remainder or extra scale subsequence has been introduced.

## 3. The three-query minimum has a better integrability margin

The physical-label inequality DE18, valid for all repetitions, states
0<=U(i,j,k)<=2 min(F_i G_jk,F_j G_ik,F_k G_ij), F=G*w. Define
\[
 b(i,j,k)=\frac{U(i,j,k)}{\lambda\alpha},\qquad
 \beta=\int b\,d\mu^{\otimes3}
       =\frac{V^2}{R^3\lambda\lambda_\zeta W_\zeta^2}\eta_3
       \le C_\zeta\delta^{1/13}.
 \tag{NPC10}
\]
The equality retains all three R/sqrt(V) factors from the plane slots and the single 1/sqrt(V) from Z. Its scalar prefactor is of order one by NPC1.

Let K(i,j)=max{1,(R/(1+|i-j|_infinity))^(3/2)} on P. The NP same-SQ spatial envelope gives G_ij<=C alpha K(i,j), and F_i<=lambda. Thus b<=C F_3, where F_3=min(K(i,j),K(i,k),K(j,k)). The plane atoms obey mu_i<=C R^(-2). For s>=1,
\[
 \mu^{\otimes3}(F_3>s)\le C_\zeta s^{-8/3},\qquad
 \int F_3^2\mathbf1_{\{F_3>s\}}\,d\mu^{\otimes3}
       \le C_\zeta s^{-2/3}.
 \tag{NPC11}
\]
Indeed F_3>s forces both j and k into the strict ball about i of radius R s^(-2/3)-1. If s>R^(3/2) this is empty. Otherwise its atom count is at most C(R s^(-2/3)) squared, including the center, so each conditional ball mass is at most C s^(-4/3). Conditional on i, j and k are independent under the product reference mu cubed; multiplication and averaging give the first inequality. This product reference is an integration device, not a claim of independence of current visits. Layer-cake gives the second inequality, with its s squared times the threshold tail retained. The argument applies equally to the Gaussian profile because its maximal atom has the same bound; no compactness of the measure support is needed here.

Split according to F_3<=s and F_3>s. On the first part b squared<=C s b; on the second b squared<=C F_3 squared. Hence
\[
 \int b^2\,d\mu^{\otimes3}
       \le C_\zeta[s\beta+s^{-2/3}]
       \le C_\zeta\delta^{2/65},
 \qquad s=\delta^{-3/65}\quad(0<\delta\le1).
 \tag{NPC12}
\]
For delta=0, the nonnegative integral beta is zero, so b=0 mu cubed almost everywhere and the conclusion follows directly. In particular all repeated-query diagonals are included throughout; no continuum diagonal has been discarded.

Finally q_i=mu_i/alpha gives the exact conversion
\[
 J_3(1)=\frac{\lambda^2}{6V\alpha}
             \int b^2\,d\mu^{\otimes3}
       \le C_\zeta\delta^{2/65},\qquad
 J_3(r)\le L^3J_3(1).
 \tag{NPC13}
\]
The coefficient lambda squared/(V alpha) is bounded above and below on SQ. This proves NPC4. The exponent is a sufficient bound, not a claim of optimality. The two-plane energy cutoff of NP and the present three-query minimum have different tail powers.

## 4. The cubic identity on the actual infinite natural-plane law

In a finite zero-field free graph, the arbitrary nonnegative-rate identities DE5–DE6 apply to X on both source sides and to the actual original ordered pair-plus-vacuum component:
\[
 \begin{aligned}
 E_Q M_r&=\langle v,A_rv\rangle,\\
 E_Q(M_r^2+\Gamma_r)&=2\langle v,A_r^2v\rangle,\\
 E_Q(M_r^3+3M_r\Gamma_r+6\tau_r)
   &=6\langle v,A_r^3v\rangle+6J_3(r).
 \end{aligned} \tag{NPC14}
\]
Here each finite formula uses its own source covariance V and the same prescribed query rates, not rates renormalized by that finite graph. The representation through a positive bulk coordinate system is simply the identity
Phi_k/V=F transpose D_q(r)(G D_q(r))^(k-1)F/V=<v,A_r^k v>. One may equivalently state the finite formulas through Phi_k, without any infinite operators.

We now justify NPC14 for the actual infinite law and these plane rates. This is an additional fixed-R passage, not a citation of DE's Gaussian-rate specialization. Fix R, r and a finite observer set I first. Take increasing free boxes, with the summable original source truncated inside them. Its coefficient tail is deterministic; covariance moments and all fourth expressions converge absolutely, and the source variances tend to the strictly positive original V. ID's complete marked-current approximation as used by VPR gives actual complete-record TV, including coincident physical roots. For any fixed finite C, the genuine-complement spin marginals converge on I. Thus the finite-current identities with q(r) restricted to I pass to the actual law. This is stronger than convergence of a single occupation scalar, and no random hole is replaced by an arbitrary favorable graph.

Next let I increase through all positive-rate sites. At this fixed R,
\[
 Q_*=\sum_i q_i r_i<\infty,\quad
 0\le M_r\le Q_*,\quad
 0\le\Gamma_r\le Q_*^2,\quad
 0\le\tau_r\le Q_*^3,\quad
 |U(i,j,k)|\le4\|w\|_1 .
 \tag{NPC15}
\]
The entrywise bounds 0<=G<=1 and 0<=Delta_C<=1 give the first three deterministic dominations and the nonnegative triple expansion of tau. The last bound follows by expanding the centered fourth cumulant. Rate tails pay every sum in NPC14; the bound on U pays its squared triple sum at fixed R. The source-potential chain sums are similarly bounded by ||w||_1 squared Q_* to the corresponding power. These dominate the limits under the actual Q, and finite-rank operators give the same scalar limits. This proves the full infinite identities with equality. The constants in NPC15 are not claimed uniform in R.

For the full operators, positivity of K_r and its norm bound give tau_r>=0 and tau_r<=L Gamma_r without any Loewner inequality for Delta_C. The physical-label minimum also gives the finite U3<=4 Phi3 inequality of DE, and the same dominated passage proves E_Q M_r cubed<=10 L cubed. Here the scalar spectral estimate Phi3/V=<v,A_r cubed v><=L cubed supplies the constant; no pointwise superharmonic inequality for this plane rate is assumed. This is a useful uniform bound; it is not yet cube uniform integrability and is not used as a substitute for the endpoint proof.

## 5. Uniform small-strength comparison for bounded plane modifiers

This section spells out the VPR extension needed when r changes with R. It does not apply a common degradation kernel to a damped base-plane bound. At a genuine finite free descendant H keep the coefficient array w and zero extend G_H; coefficients outside H then have no effect on its quadratic form. NP/VPR give uniformly
sum_j G_H(i,j)q_j<=C_zeta, and G_H w<=lambda. Since q(r)<=L q, for t<=t_{zeta,L} chosen so that C_zeta L t<=1/2, the Neumann expansion gives the signed effective source
\[
 f_{H,t,r}
 =w-t\sqrt{q(r)}(I+tK_{H,r})^{-1}\sqrt{q(r)}G_Hw,
 \qquad |f_{H,t,r}|\le a=w+B R\zeta_R1_P .
 \tag{NPC16}
\]
B is fixed after zeta,L and the small-strength interval are chosen. To see the pointwise bound, the first correction is at most t L lambda q, and every subsequent q(r)G_H factor adds at most C_zeta L. Their geometric sum is at most 2t L lambda q. As lambda/lambda_zeta<=C R, it is dominated by B R zeta. Zero-rate coordinates give zero correction without division.

For psi_t(G)=w transpose G w minus the optimally regressed quadratic term, a genuine zero-extended covariance G'=G-Delta has the exact reoptimization identity
\[
 \psi_t(G')-\psi_t(G)
 =-f_{t,r}^{\mathsf T}\Delta f_{t,r}
 -t(\sqrt{q(r)}\Delta f_{t,r})^{\mathsf T}
       (I+tK'_r)^{-1}(\sqrt{q(r)}\Delta f_{t,r}).
 \tag{NPC17}
\]
This is the finite quadratic identity reconstructed in VPR. Its use requires each actual covariance to be positive, not Delta to be positive semidefinite. The inverse has norm at most one.

Under VPR's separately defined double-vacuum deletion generator with rates q(r), the exact physical-label square identity gives
\[
 \begin{aligned}
 {\cal R}_{H,t,r}
 &\le\sum_{i,z}q_i r_i q_z r_z
                 E_z^{00}(\Delta_zF_{a,H,i})^2\\
 &\le L^2 V_{a,H}
             E_{\mathcal Q_{a,H}}\Gamma_{\mathrm{pl},H}
 \le C_{\zeta,L}V\delta^{1/68}.
 \end{aligned} \tag{NPC18}
\]
The first inequality uses entrywise Delta_z>=0 and NPC16 to bound the squared signed vector. B fixes one common positive source for every r,H,t in the admitted range. The last estimate is exactly VPR's original-V genuine-descendant result for that fixed enlarged source. If V_{a,H}=0, its undivided measure is zero. This auxiliary Q_{a,H} is confined to the remainder bound; the final target law remains the original Q_w.

The generator satisfies L psi_t=partial_t psi_t-t R_t. Positive semigroup Duhamel, with the original V denominator, yields
\[
 H_r(t)-L_r(t)
 =\frac1V\int_0^t(t-s)
          P_s^{\,r}{\cal R}_{\,t-s,r}\,ds
 \le C_{\zeta,L}t^2\delta^{1/68}.
 \tag{NPC19}
\]
All symbols in the finite equality are first the finite target/semigroup quantities. Fixed-R outer and source passage as in VPR, followed by the summable full-rate passage, gives the original infinite equality and bound. One can also pass the nonnegative remainder inequality before identifying the full actual-output split. The original-Q survival representation of P_t V is the arbitrary-rate marked identity of DS/ID used in VPR; it is not a redefinition of the sampled geometry.

For completeness, the actual output identity remains
\[
 H_r(t)-L_r(t)=
 [H_r(t)-E\operatorname{Var}(X/\sqrt V\mid Y_r(t))]
 +E_Q[e^{-tM_r}\chi^2(P_{C,r,t}\Vert P_{0,r,t})]\ge0 .
 \tag{NPC20}
\]
At fixed R,r,t, VPR's finite-observer proof and complete joint likelihood martingale apply with sum q(r)<=L sum q<infinity. The bound exp(t sum q(r)) is only a fixed-model L2 anchor. It identifies the true deleted output with zero signal/pure noise at removed sites relative to the true original output; it is not a critical likelihood estimate. Each nonnegative summand is therefore paid by NPC5. This completes that claim without an undamped likelihood contraction or an assumption of plane Gaussianity.

## 6. The cubic endpoint by positivity and moving spectral measures

Consider any branch with delta_R->0 and any deterministic sequence of arrays r_R in the fixed ceiling. From NPC14, E M_r<=L and E M_r squared<=2L squared, so the occupation laws are tight. The spectral probabilities on [0,L] are compact. For any joint convergent subsequence, write nu for the spectral limit and M for a weak occupation limit. The linear residual is exactly
\[
 H_r(t)=\int_{[0,L]}\frac{\nu_r(d\ell)}{1+t\ell},\qquad
 E e^{-tM}=\int_{[0,L]}\frac{\nu(d\ell)}{1+t\ell}
 \quad(0<t<t_{\zeta,L}).
 \tag{NPC21}
\]
The second equality follows from NPC5 and weak convergence of bounded continuous functions. A probability on nonnegative reals is determined by its Laplace transform on a nonempty open positive interval: analyticity on the positive half-plane extends the equality, and ordinary Laplace uniqueness identifies the law. Thus M has law Lambda E_0 with Lambda distributed as nu. Tightness and contradiction by bad subsequences give weak comparison uniformly over the arrays. No common eigenvectors, fixed nu_R, or exclusion of the zero atom is required.

It remains to pay the third moment. Along the same subsequence, compact spectral support gives E Z_r cubed=6 int ell cubed dnu_r ->6 int ell cubed dnu=E M cubed. The positive deletion terms in NPC14 and NPC4 give, while Portmanteau supplies the other inequality,
\[
 \begin{aligned}
 E M^3
 &\le\liminf_R E_Q M_{r_R}^3\\
 &\le\limsup_R E_Q M_{r_R}^3
 \le\lim_R[6\int\ell^3\,\nu_{r_R}(d\ell)+6J_3(r_R)]
 =E M^3 .
 \end{aligned} \tag{NPC22}
\]
Every term is finite. This proves actual third-moment matching, not merely a third-moment upper bound. Weak convergence and convergence of third moments imply cube uniform integrability: apply bounded truncations min(x cubed,K) and then let K increase. For Y=x cubed the inequality Y 1_{Y>2K}<=2(Y-K)_+ controls the tail by differences of moments. To pass to W3, couple nonnegative random variables by their quantiles on a common uniform variable. Weak convergence gives almost-everywhere convergence of the quantiles, and cube uniform integrability gives convergence in L3 by truncation. Apply this to the actual and comparison laws with their common weak limit. This proves W3 convergence along every such subsequence, hence uniformly over r by the same bad-array contradiction.

Finally the exact identity reads
\[
 3E_Q[M_r\Gamma_r]+6E_Q\tau_r
 =6J_3(r)+E Z_r^3-E_QM_r^3 .
 \tag{NPC23}
\]
Its left side is nonnegative, but the bare signed moment difference on the right is not assigned a sign. The already proved uniform W3 and uniform moment matching, together with NPC4, make the right side tend to zero uniformly. Each nonnegative deletion term therefore tends to zero, proving NPC6. No estimate of E Gamma_r squared appears in this proof, and no endpoint p=3/2 moment assertion for Gamma is needed.

For r=1, the preceding argument supplies the base cube uniform integrability that was not available in VPR. For every fixed L, M_r<=L M_1 then also transfers that integrability to the whole profile family. This is a consequence after the endpoint proof, not its premise. No quantitative W3 rate or quantitative bound for the weighted deletion terms is extracted from the qualitative Laplace uniqueness step.

## 7. Boundaries and source comparison

All scale conclusions require the same original SQ and, where stated, the hypothetical original delta-collapse branch. Natural r-arrays have a fixed ceiling relative to q_plane; their bulk-relative diagonal multipliers can grow like R. This is why OP's bounded-bulk-profile theorem cannot directly supply the result. OP's prior cube-integrability method and its general-rate identities remain credited, while NPC22 obtains the missing natural-plane endpoint through a different positive-identity argument.

PH11 and VPR already pay the four-slot source estimate with exponent 1/17. NPC8 instead has one original bulk slot and three layer slots, hence coefficient power three and exponent 1/13; the min of all three pair kernels then gives the 2/65 square-response exponent. Neither statement changes the fourth-order Hermite obstruction PH19: actual-to-own-matched-Gaussian approximation and actual-deleted-to-original comparison remain distinct. No matched Gaussian approximation of the full microscopic plane output is asserted.

The proof gives no hard-plane recovery, absolute all-strength estimate, zero-spectrum exclusion, simultaneous exponential coupling for noncommuting profiles, higher current moments, original positive native or capacity floor, original epsilon_T bound, or existence/contradiction of a delta-collapse branch. The full fixed-pure-power, all-real-mesh, non-Gaussian Schwartz mixed-moment OS/Mobius scaling-limit goal remains OPEN.

## Sources and actual reading boundary

The exact metadata ledger accompanies this manuscript. NP/NPR were already fully read in the earlier adopted plane work; this derivation additionally reread the normalization, layer and kernel ranges explicitly itemized there. VPR raw main/review were completely read by root during batch83, and their canonical versions add only the exact adoption banners. Root is a VPR coauthor, not its independent reviewer. DE371 LF and its complete review284 LF were newly fully read for this continuation, as were OP313 LF plus review186 LF and PH301 LF plus final review270 LF. Reading a peer review does not turn root into a new independent reviewer or inherit every source read named by that review.

No new external primary-paper search, mathematical program, enumeration, or checker execution was used. Fixed-source covariance inequalities, original-current construction and previously audited layer estimates are the declared retained inputs, not a claim to have freshly checked their entire primary ancestry. The finite general-rate DE identity is actually extended to these summable rates in Section 4. MNP, XC, current amplitude explorations and any replies to the Forum are not premises.

[NP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[NPR]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-natural-plane-deletion-moments-batch17.md
[DE]: https://github.com/TheorySwampland/ising-model/blob/f93465ecf39d2ed5e3d463e269f907ab161a1e03/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md
[DER]: https://github.com/TheorySwampland/ising-model/blob/f93465ecf39d2ed5e3d463e269f907ab161a1e03/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-review.md
[VPR]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-plane-deletion-resolvent-and-actual-output.md
[VPRR]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-natural-plane-deletion-resolvent-and-actual-output.md
[OP]: https://github.com/TheorySwampland/ising-model/blob/300c4364e98e4692ca8b12dc3c5463bdd2980fa1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/bounded-precision-occupation-spectral-mixtures.md
[OPR]: https://github.com/TheorySwampland/ising-model/blob/300c4364e98e4692ca8b12dc3c5463bdd2980fa1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-bounded-precision-occupation-spectral-mixtures.md
[PH]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/plane-heavy-source-and-hermite-obstruction.md
[PHR]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-plane-heavy-source-and-hermite-obstruction.md
