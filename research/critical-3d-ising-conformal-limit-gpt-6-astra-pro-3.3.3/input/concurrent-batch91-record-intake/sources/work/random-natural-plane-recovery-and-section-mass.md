# Random natural-plane recovery and clipped section mass

> Batch 91 adoption: the frozen author body is preserved exactly below. See the [complete independent review](review-random-natural-plane-recovery-and-section-mass.md) and [source/adoption audit](../input/plane-recovery-and-markov-source-audit.md). Original freeze-time status statements remain historical.

2026-10-08 UTC. Unit Ising 3.3.3. Author: current_six_degree_continuation. New manuscript RLS, version 1; independent nonauthor review is pending. Root assigned the research direction and located existing sources, but supplied no new proof step in this manuscript. All earlier author/review objects remain unchanged.

The actual original spin field can be estimated from independently sampled physical parallel planes at fixed natural observation strength. Sampling and channel errors are both paid: the normalized mean-square error is at most \(C(1+\alpha^{-1})/M\) for \(M\) sampled planes on the existing SQ radii. The source remains the full original Gaussian. The sampling locations are independent of the spins; repeated locations retain independent observation copies of the same physical spins.

The existing true-output/current identity then gives a linear small-value tail for a clipped plane-occupation functional of the original ordered source-pair-plus-vacuum complete component. In particular, with arbitrarily high specified probability, that component has order \(R\) actual parallel sections, each carrying order \(\lambda_R^{\rm pl}\) Gaussian-weighted mass. None of these assertions assumes that the original fourth deficit tends to zero. None concerns the first-current native odd component or a response-weighted stopping law.

## 1. Original source, plane calibration, and probability space

Use the prescribed zero-field, nearest-neighbor critical free state \(\mu\) on \(\mathbb Z^3\). Write \(x=(s,u)\in\mathbb Z\times\mathbb Z^2\), and, for a fixed real \(R\ge1\), set
\[
 g_s=e^{-s^2/(2R^2)},\quad \zeta_u=e^{-|u|_2^2/(2R^2)},\quad
 w(s,u)=g_s\zeta_u,\quad W_1=\sum_sg_s,\quad W_2=\sum_u\zeta_u,
 \quad X=\sum_xw_x\sigma_x,\quad V=E_\mu X^2.
 \tag{RLS1}
\]
All these spin sums converge absolutely. Let \(G(x,y)=E_\mu\sigma_x\sigma_y\), and retain the original plane quantities
\[
 \Lambda=\|\sqrt\zeta\,G_P\sqrt\zeta\|,\quad
 q_u=\zeta_u/\Lambda,\quad
 A_s=\sum_u\zeta_u\sigma_{(s,u)},\quad K_0=E_\mu A_0^2,\quad
 D_R=\frac{W_1^2\Lambda W_2}{V}.
 \tag{RLS2}
\]
Here \(P=\{0\}\times\mathbb Z^2\), \(G_P(u,v)=G((0,u),(0,v))\). The operator is positive trace class, with finite trace \(W_2\), and \(\Lambda>0\). On a translated plane the restricted original weight is \(g_s\zeta\); its own spectral norm is \(g_s\Lambda\). Thus its naturally normalized physical rates are exactly \(q_u=\zeta_u/\Lambda\), independent of \(s\). This is not the unnormalized restriction \(w(s,u)/\Lambda\).

The same-SQ comparisons adopted from [PC6, PC9] and [NP2–5] are
\[
 V\asymp R^3\lambda_R,\quad
 \lambda_R=\sum_xw_xG(0,x),\quad
 \Lambda\asymp\lambda_R/R,\quad
 cR^{3/2}\le\lambda_R\le CR^2,\quad G*w\le\lambda_R.
 \tag{RLS3}
\]
Only the uniform consequences below require those existing SQ integer radii. The fixed-\(R\) identities are valid without claiming these comparisons at every real scale. Spectral positivity and Cauchy–Schwarz give
\[
 K_0=\langle\sqrt\zeta,(\sqrt\zeta G_P\sqrt\zeta)\sqrt\zeta\rangle
 \le\Lambda W_2,\qquad
 V=\sum_{s,t}g_sg_tE A_sA_t\le W_1^2K_0.
 \tag{RLS4}
\]
Translation invariance gives \(EA_s^2=K_0\); \(|EA_sA_t|\le K_0\). Consequently \(1\le D_R<\infty\) at fixed \(R\), and \(D_R\le D_*\) uniformly on the stated SQ tail, since \(W_1\asymp R\), \(W_2\asymp R^2\). No fourth-cumulant assumption is used.

Draw independent \(S_1,\ldots,S_M\) with
\[
 p_s=g_s/W_1,\qquad M\in\mathbb N.
 \tag{RLS5}
\]
Their entire ordered list is observed metadata and is independent of \(\sigma\sim\mu\). Conditional on this list, for every \(j\le M,u\in\mathbb Z^2\), use either original channel
\[
 Y^G_{j,u}=\sqrt{\alpha q_u}\,\sigma_{(S_j,u)}+N_{j,u},\qquad
 Y^E_{j,u}=(B_{j,u},B_{j,u}\sigma_{(S_j,u)}),\qquad
 \pi_u=P(B_{j,u}=1)=\frac{\alpha q_u}{1+\alpha q_u},
 \quad 0<\alpha<\infty .
 \tag{RLS6}
\]
All noises, respectively all flags, are independent across the copy/site labels \((j,u)\) and independent of spins and locations. If \(S_j=S_k\), the physical spins are the same, while the two channel noises or flags remain independent. No fresh spin field is sampled on a repeated plane. All erasure flags, including failures, belong to the record.

The per-plane inverse-channel estimators and their layer average are
\[
 \widehat A^G_j=\sum_u\zeta_u\frac{Y^G_{j,u}}{\sqrt{\alpha q_u}},\qquad
 \widehat A^E_j=\sum_u\zeta_u\frac{B_{j,u}\sigma_{(S_j,u)}}{\pi_u},
 \qquad \widehat X^C_M=\frac{W_1}{M}\sum_{j=1}^M\widehat A^C_j,
 \quad C\in\{G,E\}.
 \tag{RLS7}
\]
The single-plane estimator and its equal Gaussian/erasure noise covariance are the existing mechanism of [PC15–17]; they are not claimed as new here. We extend its finite-test calculation to this summable Gaussian test directly: conditional on spins and locations, each centered noise has variance
\[
 \frac1\alpha\sum_u\frac{\zeta_u^2}{q_u}
 =\frac{\Lambda W_2}{\alpha}.
 \tag{RLS8}
\]
For erasure, \((1-\pi_u)/\pi_u=1/(\alpha q_u)\) exactly. Finite coordinate sums form an \(L^2\)-convergent centered series in both experiments. Their signal sums converge absolutely. At fixed \(R,\alpha\), \(\sum_u\pi_u\le\alpha W_2/\Lambda<\infty\), so only finitely many erasure successes occur almost surely, although the record still includes every flag.

## 2. Exact sampling risk and the original posterior

Given the entire spin configuration, the \(A_{S_j}\) are independent samples from the same deterministic list, with conditional mean \(X/W_1\). This conditional independence is over the sampling locations, not an independence assertion about different planes of the spin field. The conditional channel errors are centered, are independent between copies given spins/locations, and have the constant variance in RLS8. All cross terms therefore vanish in the following exact calculation:
\[
 \boxed{\quad
 E_{\mu,S,N\ {\rm or}\ B}|\widehat X^C_M-X|^2
 =\frac{W_1^2K_0-V}{M}
       +\frac{W_1^2\Lambda W_2}{M\alpha},
 \qquad C\in\{G,E\}.
 \quad} \tag{RLS9}
\]
Indeed the sampling term conditional on spins is
\(M^{-1}\{W_1^2\sum_sp_sA_s^2-X^2\}\). Averaging gives its displayed value. The subtraction of \(V\) is retained, and is nonnegative by RLS4.

Let \(\mathcal O^C_{M,\alpha}\) be the complete channel record including \(S_1,\ldots,S_M\). The actual posterior is formed under this original joint experiment. Conditional projection and RLS4 imply
\[
 \boxed{\quad
 E\operatorname{Var}(X/\sqrt V\mid\mathcal O^C_{M,\alpha})
 \le \frac{D_R(1+\alpha^{-1})}{M}
 \le\frac{D_*(1+\alpha^{-1})}{M}
 \quad\hbox{on the same SQ.}
 \quad} \tag{RLS10}
\]
The bound may be replaced by its minimum with one. It is not a result for a matched Gaussian spin prior. For fixed \(\alpha>0\),
\(\lim_{M\to\infty}\sup_{R\ {\rm on\ the\ SQ\ tail}}
 E\operatorname{Var}(X/\sqrt V\mid\mathcal O^C_{M,\alpha})=0\).
The uniform finite-scale estimate pays any choice of \(M\); no growing-plane-count extension of VPR has been assumed.

This does not provide reconstruction at bounded total natural dose. If \(\alpha=T/M\), RLS10 gives only \(D_*(M^{-1}+T^{-1})\). The total expected physical precision mass is \(M\alpha W_2/\Lambda\), counting every observation copy. Increasing \(M\) at fixed \(\alpha\) increases that cost.

There is an exact signed-target version. Let deterministic real \(b(s,u)\) satisfy \(|b(s,u)|\le B w(s,u)\), with \(B<\infty\) independent of \(R\). Put \(X_b=\sum b\sigma\), \(A^b_s=\sum_u b(s,u)\sigma_{(s,u)}\), and replace RLS7 by
\[
 \widehat X^C_{b,M}
 =\frac1M\sum_{j=1}^M\frac1{p_{S_j}}
 \sum_u b(S_j,u)\widehat\sigma^C_{j,u},\qquad
 \widehat\sigma^G_{j,u}=Y^G_{j,u}/\sqrt{\alpha q_u},\quad
 \widehat\sigma^E_{j,u}=B_{j,u}\sigma_{(S_j,u)}/\pi_u .
 \tag{RLS11}
\]
Every \(p_s,q_u,\pi_u\) is positive; zero coefficients contribute zero. The same conditional calculation gives
\[
 E|\widehat X^C_{b,M}-X_b|^2
 =\frac1M\left\{\sum_s\frac{E[(A^b_s)^2]}{p_s}-EX_b^2\right\}
 +\frac1{M\alpha}\sum_{s,u}\frac{b(s,u)^2}{p_sq_u}
 \le\frac{B^2W_1^2\Lambda W_2}{M}(1+\alpha^{-1}).
 \tag{RLS12}
\]
Entrywise \(G\ge0\) gives \(E[(A^b_s)^2]\le B^2g_s^2K_0\); the noise sum is at most \(B^2W_1^2\Lambda W_2\). This proves the corresponding posterior bound with \(B^2D_R\) and the unchanged original denominator \(V\), including \(b=0\). For a fixed finite family of such targets, summing RLS12 pays their squared Euclidean reconstruction error; it does not assert simultaneous reconstruction of every microscopic spin.

## 3. Compact normal windows without changing the original target

Fix \(K\ge1\), \(I_{K,R}=\{s\in\mathbb Z:|s|\le KR\}\), and
\[
 W_{1,K}=\sum_{s\in I_{K,R}}g_s,\quad
 p_{K,s}=\frac{g_s\mathbf1_{I_{K,R}}}{W_{1,K}},\quad
 X_K=\sum_{s\in I_{K,R}}g_s A_s,\quad
 V_K=EX_K^2,\quad
 \eta_K(R)=E(X-X_K)^2/V .
 \tag{RLS13}
\]
Sample the \(M\) layers independently from \(p_K\), and use \(W_{1,K}\) in the estimator. Denote the result \(\widehat X^C_{M,K}\). Its mean given the full spin field is \(X_K\); its centered sampling/channel error is orthogonal to every square-integrable spin function, including \(X-X_K\). Hence there is no triangle-inequality factor:
\[
 \boxed{\quad
 \frac{E|\widehat X^C_{M,K}-X|^2}{V}
 =\eta_K(R)+\frac{W_{1,K}^2K_0-V_K}{MV}
     +\frac{W_{1,K}^2\Lambda W_2}{M\alpha V}
 \le\eta_K(R)+\frac{D_R(1+\alpha^{-1})}{M}.
 \quad} \tag{RLS14}
\]
The target and its variance remain the full original \(X,V\). In particular no source renormalization to \(X_K\) is made in later current statements.

The standard Gaussian coefficient tail and the inherited potential bound pay the leftover original target:
\[
 \eta_K(R)
 \le\frac{\lambda_R\sum_{|s|>KR,u}w(s,u)}{V}
 \le C e^{-cK^2}
 \quad\hbox{on the same SQ tail}.
 \tag{RLS15}
\]
The first inequality uses the positive coefficient tail and \(G*w\le\lambda_R\); the tail's own potential is smaller. Also \(W_{1,K}\ge cR\) for \(K,R\ge1\), so \(\sup_s p_{K,s}\le C/R\). The constants in these two estimates are independent of \(K\ge1\). Thus one may first choose a finite macroscopic window \(K\), then a finite number \(M\), with both fixed before the SQ scale limit; RLS14 pays the error explicitly.

## 4. The exact original-current inequality needed below

Let \(\mathcal Q_R\) be the existing [ID] law: choose ordered physical endpoints \(a,b\) with mass \(w_aw_bG(a,b)/V\), sample one current with boundary \(a\triangle b\) and an independent vacuum current on the same original domain, and retain their complete marked positive-union component \(C\), including internal integer counts if desired. The component is finite almost surely. Repeated endpoints retain their physical root, including an isolated root. This law is independent of the fresh original spin and channel experiment and of the sampled layer locations.

We use only the exact arbitrary-rate, fixed-radius identity already derived in [VPR27–30] from [NW], not VPR's small-error or hypothetical deficit-zero theorem. For any nonnegative summable physical rate array \(r\), at fixed \(R,\alpha\), let \(P_{0,\alpha,r}\) be the complete original Gaussian output and \(P_{C,\alpha,r}\) the genuine free-complement output with pure noise at deleted observed coordinates. Then
\[
 \begin{split}
 \frac{E\operatorname{Var}(X\mid Y_{\alpha,r})}{V}
 &= E_{\mathcal Q_R}\!\left[
 e^{-\alpha\sum_{i\in C}r_i}
 E_{P_{0,\alpha,r}}
 \left(\frac{dP_{C,\alpha,r}}{dP_{0,\alpha,r}}\right)^2\right]\\
 &\ge E_{\mathcal Q_R}e^{-\alpha\sum_{i\in C}r_i}.
 \end{split}\tag{RLS16}
\]
This exact inequality is not confined to a single plane: in the finite proof the channel enters only through \(h_i=\sqrt{\alpha r_i}y_i\) and the deleted-signal factor \(e^{\alpha\sum_{C}r_i/2}\).

For completeness, the source/component identity is \(V_H\mathcal Q_H(C)=W_w(C)a_C^2\), \(a_C=Z_{H\setminus C}(0)/Z_H(0)\), while the signed-field variance is \(\sum_C W_w(C)[Z_{H\setminus C}(h)/Z_H(h)]^2\). Insert the actual Gaussian likelihood ratio, whose deleted coordinates have zero signal, and average. At finite observers its density-square integrand has the integrable majorant
\(\varphi_I(y)\exp\{\alpha\sum_Ir_i/2+2\sum_I\sqrt{\alpha r_i}|y_i|\}\).
[ID]'s complete-current TV and genuine-complement finite-marginal convergence pass the free-volume limit at fixed \(R,I\); the summable source passes the target and normalizer. Increasing \(I\), the joint mean-one likelihood martingale has second moments at most \(e^{\alpha\sum_i r_i}\), by the finite identity. It therefore converges in joint \(L^2\); the deterministic rate tail pays the survival factors, and posterior projections converge in \(L^2\). This proves RLS16 for the complete record. The exponential anchor is finite only at fixed parameters and is never treated as a scale-uniform estimate. The physical source labels and diagonal terms have not been discarded.

For a fixed ordered plane list \(\mathbf s=(s_1,\ldots,s_M)\), set
\[
 r_{\mathbf s}(s,u)=n_{\mathbf s}(s)q_u,\qquad
 n_{\mathbf s}(s)=\#\{j:s_j=s\}.
 \tag{RLS17}
\]
Its total rate is \(M W_2/\Lambda<\infty\). The complete copied Gaussian record is equivalent to this aggregate physical channel together with independent ancillary standard Gaussians: at each physical site rotate the \(n_{\mathbf s}(s)\) independent coordinates so their common signal lies in the normalized all-ones direction. The other directions have zero signal under both the original and genuine deleted laws. This is a finite-dimensional rotation at each physical site, first on finite observers and then on the countable product. Thus duplicate layers count their rates, not new independent spins, and RLS16 applies conditional on every plane list. No identity for an erasure likelihood is needed below.

## 5. A clipped section functional under the unchanged original law

Define the natural occupation of each actual parallel section of \(C\) and its clipped sampling average by
\[
 m_s(C)=\sum_{u:(s,u)\in C}q_u,\qquad
 \rho_\alpha(C)=\sum_{s\in\mathbb Z}p_s(1-e^{-\alpha m_s(C)}).
 \tag{RLS18}
\]
The source law is still \(\mathcal Q_R\), not a law biased by \(\rho_\alpha\), the sampled planes or a stopping response. For each finite component, \(0<\rho_\alpha<1\). The entire section is used, with its full Gaussian tangential weights.

Because the locations are sampled independently of \(C\), conditional on \(C\)
\[
 E_S e^{-\alpha\sum_{j=1}^Mm_{S_j}(C)}
 =\left(\sum_sp_se^{-\alpha m_s(C)}\right)^M
 =(1-\rho_\alpha(C))^M .
\]
Apply RLS16 for each plane list and average, then use the actual estimator risk RLS9–10. This gives, simultaneously for every integer \(M\ge1\),
\[
 \boxed{\quad
 E_{\mathcal Q_R}(1-\rho_\alpha)^M
 \le\frac{D_R(1+\alpha^{-1})}{M}.
 \quad} \tag{RLS19}
\]
This is an ordinary moment in one fixed original current law. The auxiliary \(M\)-plane experiment proves the inequality; it does not change that law as \(M\) varies.

Put \(L_{\alpha,R}=8D_R(1+\alpha^{-1})\ge1\). For \(0<\epsilon\le1/4\), choose \(M=\lfloor(2\epsilon)^{-1}\rfloor\). Then \(M\ge(4\epsilon)^{-1}\) and \((1-\epsilon)^M\ge1-M\epsilon\ge1/2\). RLS19 gives the first bound below; for larger \(\epsilon\) it follows trivially by the displayed constant. Integrating the bound \(\min(1,L_{\alpha,R}\epsilon)\) gives the second:
\[
 \boxed{\quad
 \mathcal Q_R(\rho_\alpha\le\epsilon)
       \le L_{\alpha,R}\epsilon\quad(0<\epsilon\le1),
 \qquad
 E_{\mathcal Q_R}\rho_\alpha^{-p}
       \le\frac{L_{\alpha,R}^{\,p}}{1-p}\quad(0<p<1).
 \quad} \tag{RLS20}
\]
For the integration use
\(E\rho^{-p}=1+p\int_0^1 t^{-p-1}\mathcal Q_R(\rho<t)\,dt\)
and split at \(t=1/L_{\alpha,R}\). Thus both estimates are uniform on the same SQ for each fixed \(\alpha>0,p<1\). No assertion at \(p=1\), exponential negative moment, or native-component version is made.

There is a compact-window form in the identical full-source law:
\[
 \rho_{\alpha,K}(C)=\sum_s p_{K,s}(1-e^{-\alpha m_s(C)}),\qquad
 E_{\mathcal Q_R}(1-\rho_{\alpha,K})^M
 \le\eta_K(R)+\frac{D_R(1+\alpha^{-1})}{M},
\]
and therefore
\[
 \boxed{\quad
 \mathcal Q_R(\rho_{\alpha,K}\le\epsilon)
 \le 8D_R(1+\alpha^{-1})\epsilon+2\eta_K(R)
 \le 8D_*(1+\alpha^{-1})\epsilon+C e^{-cK^2}.
 \quad} \tag{RLS21}
\]
For \(\epsilon\le1/4\) use the same integer \(M\) and RLS14; for larger \(\epsilon\) the first term already exceeds one. At \(\epsilon=0\), the first displayed inequality with \(M\to\infty\) gives the stronger bound \(\mathcal Q_R(\rho_{\alpha,K}=0)\le\eta_K(R)\). No negative-moment conclusion is asserted for \(\rho_{\alpha,K}\), which can be zero.

## 6. Actual many-section consequence

Fix any failure probability \(0<\xi<1\), and take \(\alpha=1\). Choose \(K\ge1\) so that \(2\sup_R\eta_K(R)\le\xi/2\), using RLS15, then choose \(0<\epsilon\le1/4\) with \(16D_*\epsilon\le\xi/2\). On the same SQ tail, RLS21 gives
\(\mathcal Q_R(\rho_{1,K}>\epsilon)\ge1-\xi\).
For every component in this event,
\[
 \rho_{1,K}
 \le p_K\{s:m_s(C)>\epsilon/2\}+\epsilon/2 .
\]
Indeed \(1-e^{-m}\le m\le\epsilon/2\) outside that set, and is at most one inside it. Since \(\sup_sp_{K,s}\le C/R\), at least \(c_\xi R\) distinct integers \(s\), all satisfying \(|s|\le K_\xi R\), obey \(m_s(C)>\epsilon/2\). We have proved
\[
 \boxed{\quad
 \mathcal Q_R\!\left(
 \#\left\{s:|s|\le K_\xi R,\ 
       \sum_{u:(s,u)\in C}\zeta_u\ge c_\xi\Lambda\right\}
       \ge c_\xi R\right)\ge1-\xi .
 \quad} \tag{RLS22}
\]
Constants may be decreased to use the same \(c_\xi\) twice and absorb integer rounding. Since \(\zeta_u\le1\), every counted section contains at least \(c_\xi\Lambda\ge c_\xi'\sqrt R\) distinct physical vertices on the SQ tail. This is a weighted-mass assertion on actual sections of the complete sourced-plus-vacuum component. It does not assert that these vertices lie in a fixed transverse compact patch, belong to one first-color odd component, or carry a lower stopping-response amplitude.

## 7. Limit order and bounded source comparison

All identities are first at fixed \(R,M,\alpha\), with the original source and original plane norm. Finite spin/channel cylinders in free outer boxes converge to the prescribed \(\mu\); the absolutely summable source and the explicit finite noise variance give the full target and plane estimators in \(L^2\). Location truncations converge under their actual countable probability. For Gaussian-envelope targets in RLS12, dividing by \(p_s\) leaves signal coefficients bounded by \(BW_1\zeta_u\) and a uniformly finite fixed-\(R\) conditional noise variance, so this last truncation is harmless. No outer-box translation invariance is used: translation invariance enters only after the original state is obtained.

RLS16 separately pays the complete current and genuine-complement law by ID's TV construction, then the full observation by a likelihood martingale at fixed \(R\). The deterministic total-rate bound in RLS17 is independent of the layer positions and includes repetitions. Thus averaging over the full Gaussian layer law preserves the exact inequality. Only afterwards is RLS3 invoked on the same SQ. The quantitative bounds in RLS10 and RLS19 hold for every \(M\); their \(M\to\infty\) uses do not borrow a theorem stated only for a fixed number of planes. The compact-window corollary chooses \(K,\epsilon\) before the scale limit.

[PC] already provides the original plane channels, their natural spectral calibration, and the Gaussian/rational-erasure unbiased finite-test estimators. [VPR] already supplies the arbitrary-rate finite-current/true-output identity and the fixed-radius full-output passage. [ID] supplies the original complete marked-component law. These are credited inputs. The simple full-bulk linear-estimator MMSE tail is also old: [NPG15] expressly credits earlier AS29 and rederives it. No new claim is made for that bulk estimate or for elementary sampling, projection and negative-moment integration.

The fully read 3.3.8 [AM] proves conditional subGaussian elimination onto a hard microscopic grid, with residual \(\chi_r/\chi_R\), at one fixed physical observation scale. [BC] removes short FK clusters and replaces a small-cluster-color tail by a Gaussian with a retained random covariance matrix for a fixed joint probe list. Neither proof supplies the present independently sampled physical-layer experiment or its original-current clipped-section functional. Its random covariance tail is not converted to a deterministic Gaussian law here. The fully read defect [WT] couples complete physical-plane marginals of distinct signed-twist states in a logarithmically weighted Hamming cost; it is a different law and does not prove the present original critical noisy-plane estimate. This is a bounded source comparison, not a repository-wide or literature-wide novelty claim. Indexed search returned no results even for a known generic term and is not evidence of absence.

The published [NPC] extends natural-plane occupation to bounded modifiers of one plane; [VPR] and [MNP] compare actual output or native processes for that prescribed plane. Their marginal conclusions are not automatically a joint theorem for several translated planes. A finite-family extension would have to redo the common auxiliary-source, signed-resolvent and genuine-descendant bounds with constants depending on the family. That possible extension is not proved or used in this manuscript. RLS16 is only the exact general-rate identity, not such a vanishing-error extension.

The new application proved here is RLS9–22 with the exact original experiment and SQ normalization: actual random-layer reconstruction, its compact-window bias, and the clipped section-mass tail under \(\mathcal Q_R\). The arbitrary target envelope uses the original \(V\), not an unproved lower bound for another source variance. Every original physical source coincidence remains in \(\mathcal Q_R\). No current density is inferred merely from cylinder convergence, no output denominator is replaced by a matched Gaussian, and no conditional signed posterior is reset to a free state.

The first-current native odd set, the response-weighted late clock law, a scale-independent positive Binder or native floor, the absence of a Gaussianizing branch, fixed-power full-sequence normalization, non-Gaussian conformal invariance, and the original problem all remain open. The author earlier coauthored VPR and MNP and authored ID/IHR/CT; those historical roles are disclosed and provide no new independent-review vote. Root's role here is task/source navigation only. No mathematical program, numerical search, peer edit or publication operation was used. The four new exact author objects will be frozen as orphan blobs for a genuinely nonparticipating reviewer.

[PC]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-channel-trace-recovery-batch15.md
[NP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[VPR]: https://github.com/TheorySwampland/ising-model/blob/84be39b1ff138f463055724155c0ae7b0e2f6a8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-plane-deletion-resolvent-and-actual-output.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[NPG]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-process-globalization.md
[AM]: https://github.com/TheorySwampland/ising-model/blob/84be39b1ff138f463055724155c0ae7b0e2f6a8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md
[BC]: https://github.com/TheorySwampland/ising-model/blob/84be39b1ff138f463055724155c0ae7b0e2f6a8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md
[WT]: https://github.com/TheorySwampland/ising-model/blob/710d79ed85f41d0b3c3fd706532c90ae9441b417/research/critical-3d-ising-conformal-limit-defect/work/weighted-whole-plane-transport.md
[NPC]: https://github.com/TheorySwampland/ising-model/blob/84be39b1ff138f463055724155c0ae7b0e2f6a8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-plane-cubic-response-and-w3.md
[MNP]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/0a6e28318bba935bfc0a0f2c7211ebf7063d2205
