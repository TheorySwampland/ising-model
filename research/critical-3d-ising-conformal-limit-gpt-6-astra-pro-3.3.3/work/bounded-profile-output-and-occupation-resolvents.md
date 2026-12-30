# Bounded deterministic profiles: actual output and occupation resolvents

Adopted in Ising 3.3.3, batch 79, with the [complete independent nonauthor review](review-bounded-profile-output-and-occupation-resolvents.md). The frozen 393-LF manuscript is unchanged. All scale limits require the original same-SQ Binder-defect-zero hypothesis and a fixed deterministic multiplier ceiling. Moving scalar occupation laws and native upper bounds do not establish natural-plane recovery or a positive lower floor. [Exact sources and scope](../input/finite-profile-output-source-audit.md).

2026-10-08 UTC. Unit Ising 3.3.3. Authors: retained_profile_continuation and the coordinating root. This is a separate author candidate after DX76 and the frozen scalar AS manuscript. It requires a complete independent nonauthor review before adoption. Existing frozen manuscripts and all peer files remain unchanged.

The occupation-resolvent principle for several tests already belongs to the plain-pro manuscript [OR]. Its assumptions and its full occupation-measure conclusion are compared in Section 9. The new claim here is a uniform actual-output result on the original bulk calibration, assuming only the already specified same-SQ inputs and a branch with vanishing original Binder deficit. The deterministic multiplier may vary with the scale and may vanish. No continuum covariance limit, additional scale selector, or Gaussian replacement of the current/spin law is assumed.

## 1. Original model, experiment and theorem

Keep the original critical zero-field nearest-neighbor free Ising state on the cubic lattice and its prescribed SQ list of radii. Use
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
 \lambda=(G*w)_0,\quad q_i=w_i/\lambda,\quad
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad
 \delta_R=-\kappa_4(X)/(2V^2).
 \tag{FP1}
\]
The inherited bounds are \(W\asymp R^3\), \(G*w\le\lambda\), \(c_0\le r_R:=V/(\lambda W)\le1\), and the same-SQ estimates recorded in [DO]/[GE]:
\[
 G(i,j)\le C\frac{\lambda}{W}
       \max\{1,(R/(1+|i-j|_\infty))^{3/2}\},\qquad
 G(i,j)\le C/(1+|i-j|_\infty).
\]
All of \(q,\lambda,V,\delta_R\) retain the full original normalization. In particular \(Q_R^{\rm tot}:=\sum_iq_i=W/\lambda<\infty\) at each fixed \(R\).

Let \(\mathcal Q_R\) be the actual full summable-source ordered-pair-plus-vacuum current law constructed in [ID]. Its complete marked positive-union component has finite vertex set \(C\) almost surely. Endpoints have weights \(w_aw_bG(a,b)/V\), including repeated physical marks \(a=b\), and the two currents have sources \(a\triangle b\) and \(\varnothing\). The component law is independent of the new target spin/noise sample. It is not the one-current native law, an independent vacancy law, or an output escort.

For any deterministic diagonal operator \(D=\operatorname{diag}(d_i)\) with \(0\le D\le MI\), \(0\le M<\infty\), define
\[
 Y_{D,i}=\sqrt{d_iq_i}\,\sigma_i+Z_i,\quad
 \mathcal G_D=\sigma(Y_{D,i}:i\in\mathbb Z^3),\quad
 M_D(C)=\sum_{i\in C}q_id_i,\quad
 L_R(D)=E_{\mathcal Q_R}e^{-M_D}.
 \tag{FP2}
\]
The noises are independent standard Gaussians. Zero multipliers give independent pure noise. Deterministic choices may depend on \(R\), but not on the sampled current, native geometry, vacancy, target spins or outputs. An arbitrary coordinate subset is represented by setting its complement's multipliers to zero.

Write \(P_{0,D}\) for the full output law in FP2. Given \(C\), let \(P_{C,D}\) use the genuine zero-field free Ising state on \(\mathbb Z^3\setminus C\), original surviving couplings, and zero signals on \(C\). Section 3 constructs their likelihoods. Set
\[
 \Xi_C(D)=1+\chi^2(P_{C,D}\Vert P_{0,D}),\quad
 \mathcal E_R(D)=E_{\mathcal Q_R}[e^{-M_D}(\Xi_C(D)-1)],\quad
 \Delta_R(D)=\frac{P_G(D;X)-P_{\rm lin}(D;X)}V .
 \tag{FP3}
\]
Here \(P_G=E|E[X\mid\mathcal G_D]|^2\); \(P_{\rm lin}\) is the squared norm of projection onto the closed deterministic linear span of these same physical outputs. All target means are zero. Neither quantity uses a Gaussian spin prior.

On \(\ell^2(\mathbb Z^3)\) put
\[
 K=\sqrt q\,G\sqrt q,\quad 0\preceq K\preceq I,\quad
 u_i=\sqrt{\lambda w_i},\quad v=K^{1/2}u,\quad
 \|v\|^2=V,\quad A_D=K^{1/2}DK^{1/2},
 \quad H_R(D)=\frac{\langle v,(I+A_D)^{-1}v\rangle}{V}.
 \tag{FP4}
\]
The operator bound follows from the positive Schur vector \(\sqrt w\), first on finite restrictions and then by density. It is not a Loewner comparison of two domain covariances. For \(D\le MI\), let \(\nu_{R,D}\) be the spectral probability of \(A_D\) relative to \(v/\sqrt V\), supported on \([0,M]\). Define \(\rho_{R,D}=\operatorname{Law}(\Lambda_{R,D}E_0)\), where \(\Lambda_{R,D}\sim\nu_{R,D}\) and \(E_0\) is independent with exponential mean one.

**Theorem.** On any specified branch of the same SQ list with \(\delta_R\to0\), for every fixed \(0\le M<\infty\),
\[
 \begin{split}
 \zeta_R(M)&:=\sup_{0\le D\le MI}
       [\Delta_R(D)+\mathcal E_R(D)]\longrightarrow0,\\
 \sup_{0\le D\le MI}
 W_2\big(\operatorname{Law}_{\mathcal Q_R}(M_D),\rho_{R,D}\big)
       &\longrightarrow0 .
 \end{split}
 \tag{FP5}
\]
The suprema are over the deterministic arrays just specified. The exact identity is \(H_R(D)-L_R(D)=\Delta_R(D)+\mathcal E_R(D)\ge0\). A simultaneous probability law for the auxiliary variables \(\Lambda_{R,D}\) at different \(D\) is neither needed nor asserted. \(W_2\) is the ordinary quadratic Wasserstein distance for scalar nonnegative variables. Section 7 gives the actual joint Laplace-transform consequence for finitely many profiles. The theorem does not assert that a Binder-vanishing branch exists.

## 2. Anisotropic extension of the actual two-output bound

First fix finite genuine free induced domains \(H_0=H\), \(H_1=H\setminus C\), and a finite observed set \(I\). Extend spins by zero off each domain. Put
\[
 \xi^{(k)}_i=\sqrt{q_i}\,\zeta_i^{H_k},\quad
 K_k=E[\xi^{(k)}(\xi^{(k)})^{\mathsf T}],\quad
 0\preceq K_k\preceq I,\quad
 C_k(D)=I+\sqrt D K_k\sqrt D .
\]
Let \(p_{k,D}\) be the actual finite output density, \(g_{k,D}=N(0,C_k(D))\) its matched reference, and \(\nu_{k,D}=p_{k,D}/g_{k,D}\). Choose once and for all \(0<\beta\le\alpha_0\le1/64\) in [DO]. DO10/DO14 supply bounded \(e_R\), with \(e_R\to0\) on the specified branch, and
\[
 \|\nu_{k,\beta I}-1\|_{L^2(g_{k,\beta I})}^2
 \le\beta^3e_R,\qquad
 E_{g_{k,\beta I}}\nu_{k,\beta I}^{-4}\le L_\beta^4<\infty .
 \tag{FP6}
\]
These constants are uniform over genuine finite domains and observers. Inverse order four is permitted by \(4\alpha_0<1\). No prior after arbitrary hard conditioning is included in this input.

For \(0\le D\le tI\), \(0<t\le\beta/4\), the actual degradation is
\(Y_D=\sqrt{D/\beta}\,Y_{\beta I}+(I-D/\beta)^{1/2}N'\).
For each fixed domain, the same kernel maps its strong matched Gaussian reference to its weak matched reference. In their separate whitened coordinates its matrix is
\[
 M_k=C_k(D)^{-1/2}\sqrt{D/\beta}\,C_k(\beta I)^{1/2},
 \qquad \|M_k\|^2\le\rho_t:=t(1+\beta)/\beta
 \le65/256<1/3 .
 \tag{FP7}
\]
This is the noncommuting kernel already constructed in [SHF]. Its reverse reference conditional law has mean \(M_k^{\mathsf T}z\) and covariance \(I-M_k^{\mathsf T}M_k\). If \(T_{M_k}\) is that conditional expectation and \(\widehat\nu_{k,D}(z)=\nu_{k,D}(C_k(D)^{1/2}z)\), the exact density identity is \(\widehat\nu_{k,D}=T_{M_k}\widehat\nu_{k,\beta I}\). In particular Jensen for \(x^{-4}\), and invariance of the two Gaussian reference marginals, transfers FP6 to \(D\). It also supplies a uniform inverse second moment. No lower bound on a positive \(d_i\) is required.

The standardized strong likelihood has an \(L^2\) chaos expansion \(1+\sum_{n\ge4}f_n\). Degrees one and two vanish by matched mean and covariance, and odd degrees vanish by spin flip. The Gaussian kernel preserves degree and contracts its \(L^2\) norm by at most \(\|M_k\|^n\). The complete unconditional Gaussian hypercontractivity estimate [HC] therefore gives
\[
 \begin{split}
 \|\nu_{k,D}-1\|_{L^4(g_{k,D})}^2
 &\le\sum_{n\ge4}3^n\|T_{M_k}f_n\|_2^2\\
 &\le81\|M_k\|^8\sum_{n\ge4}\|f_n\|_2^2
 \le C_\beta t^4e_R,\\
 (E_{g_{k,D}}\nu_{k,D}^{-2})^{1/2},\quad
 (E_{g_{k,D}}\nu_{k,D}^{-4})^{1/4}&\le L_\beta .
 \end{split}
 \tag{FP8}
\]
For the full density, apply the chaos inequality to finite partial sums and their tails. The weighted tail tends to zero because \(3\|M_k\|^2<1\); its \(L^2\) limit is the actual weak density, so the partial sums also converge in \(L^4\). This uses all degrees, not a finite-polynomial substitute for the output. At \(D=0\) both densities are pure noise.

Let \(\mathcal B=K_0-K_1\) and \(\Gamma_{H,I}(C)=\|\mathcal B\|_{\rm HS}^2\). The original zero-field domain comparison is entrywise; \(\mathcal B\) need not be positive semidefinite. Nevertheless \(0\preceq K_k\preceq I\) gives \(\|\mathcal B\|\le1\), and
\[
 C_1(D)-C_0(D)=-\sqrt D\,\mathcal B\sqrt D,\quad
 \|C_1(D)-C_0(D)\|\le t,\quad
 \|C_1(D)-C_0(D)\|_{\rm HS}^2\le t^2\Gamma_{H,I}.
 \tag{FP9}
\]
Thus [DX]'s finite Gaussian difference lemma applies without changing its proof or commuting the two covariances. For explicitness, whiten by \(C_0(D)\), put \(E=C_0(D)^{-1/2}(C_1(D)-C_0(D))C_0(D)^{-1/2}\), and let \(g=\operatorname{Tr}E^2\le t^2\Gamma_{H,I}\). If \(h=g_{1,D}/g_{0,D}\), Gaussian integration of \(N(0,I+sE)/N(0,I)\) gives, for \(p=6,8\),
\[
 E h_s^p=\prod_j(1+se_j)^{(1-p)/2}
                    (1-(p-1)se_j)^{-1/2}\le e^{C_pg}
 \quad(0\le s\le1,\ t\le1/32).
\]
The logarithm of each factor has zero constant and linear terms and bounded second derivative on this interval. Differentiating the covariance segment gives \(h_s'=h_sL_s\), where
\(L_s=\tfrac12[z^{\mathsf T}(I+sE)^{-1}E(I+sE)^{-1}z-\operatorname{Tr}((I+sE)^{-1}E)]\).
Its Gaussian mean is \(-s\operatorname{Tr}((I+sE)^{-1}E(I+sE)^{-1}E)/2\), bounded by \(Cg\); its centered quadratic part has \(L^8\) norm at most \(C\sqrt g\). Minkowski, Hölder with orders eight and eight, and the displayed moments yield
\[
 \|h-1\|_{L^4(g_{0,D})}^2\le Ct^2\Gamma_{H,I}e^{C_Gt^2\Gamma_{H,I}},
 \qquad E_{g_{0,D}}h^6\le e^{C_Gt^2\Gamma_{H,I}} .
 \tag{FP10}
\]
This bound depends on the covariance difference, not on the full covariance's Hilbert–Schmidt square.

In the same physical output coordinates the true divergence is exactly
\[
 \chi^2(p_{1,D}\Vert p_{0,D})
 =E_{g_{0,D}}\frac{[h(\nu_{1,D}-1)-(\nu_{0,D}-1)+(h-1)]^2}{\nu_{0,D}} .
 \tag{FP11}
\]
The second and third terms are bounded by their \(L^4\) squares times the inverse-second-moment factor. For the first term, changing to \(g_{1,D}\) and applying Cauchy–Schwarz twice gives
\[
 E_{g_{0,D}}\frac{h^2(\nu_{1,D}-1)^2}{\nu_{0,D}}
 \le\|\nu_{1,D}-1\|_{L^4(g_{1,D})}^2
       (E_{g_{0,D}}h^6)^{1/4}(E_{g_{0,D}}\nu_{0,D}^{-4})^{1/4}.
\]
The inverse fourth moment therefore pays the actual denominator. Bounding the square of the three terms by three times their squared sum proves, in both directions,
\[
 \chi^2(p_{1,D}\Vert p_{0,D}),\quad\chi^2(p_{0,D}\Vert p_{1,D})
 \le C_\beta\{t^2\Gamma_{H,I}e^{C_Gt^2\Gamma_{H,I}}
       +t^4e_R(1+e^{C_Gt^2\Gamma_{H,I}})\}.
 \tag{FP12}
\]
For the reverse direction exchange the two genuine domains. Both satisfy FP6–FP8, and whitening by \(C_1(D)\succeq I\) gives the same FP9 bound. The external law of \(C\) is not changed.

Now draw \(C\) under the original \(\mathcal Q_{R,H}\), whose positive source is \(w|_H\). The [GE] theorem and [NW] first mean bound give, after a true free outer threshold \(H_0(R)\),
\[
 E_{\mathcal Q_{R,H}}[\Gamma_{H,I}1_{\{\Gamma_{H,I}>x\}}]\le Ce^{-cx},
 \qquad E_{\mathcal Q_{R,H}}\Gamma_{H,I}\le C\sqrt{\delta_H},
 \qquad V_H\ge V/2 .
\]
All observers use the original \(q\). This is the same original pair-plus-vacuum law, not an independent-vacancy or escort average. Integrating the tail bounded by \(\min(m,Ce^{-cx})\) gives \(E[\Gamma e^{\theta\Gamma}]\le C_\theta m^{1-\theta/c}\). Choose one \(t_*>0\) with \(t_*\le\beta/4\) and \(C_Gt_*^2\le c/2\). FP12 then yields
\[
 \sup_{\substack{0<t\le t_*\\0\le D\le tI}}
 t^{-2}E_{\mathcal Q_{R,H}}\chi^2(p_{1,D}\Vert p_{0,D}),\quad
 \sup_{\substack{0<t\le t_*\\0\le D\le tI}}
 t^{-2}E_{\mathcal Q_{R,H}}\chi^2(p_{0,D}\Vert p_{1,D})
 \le C_\beta(\delta_H^{1/4}+e_R).
 \tag{FP13}
\]
This includes a supremum over finite observers and finite deterministic multipliers. The outer threshold depends on \(R\); no uniform threshold as \(R\) varies is asserted. At fixed \(R\), full-source summability gives \(V_H\to V\) and \(\delta_H\to\delta_R\). Write \(\varepsilon_R=C_\beta(\delta_R^{1/4}+e_R)\to0\) for the resulting bound, enlarging a common constant when needed.

## 3. Every fixed bounded array: actual full-record construction

This section is valid for every fixed \(R\) and \(0\le D\le MI\), without a small-\(M\) restriction. In a finite observer let \(\eta_i=\sqrt{q_id_i}\,\zeta_i\). Every original or genuine deleted zero-field prior has \(E\eta=0\) and \(|\eta|^2\le MQ_R^{\rm tot}\). Its physical density satisfies
\[
 p(y)=\varphi_I(y)E e^{y\cdot\eta-|\eta|^2/2}
 \ge\varphi_I(y)e^{-MQ_R^{\rm tot}/2},\quad
 \int p^2/\varphi_I=E e^{\eta\cdot\eta'}\le e^{MQ_R^{\rm tot}} .
\]
Here \(\eta'\) is an independent copy. Consequently, for both orderings,
\[
 \int p_1^2/p_0,\quad \int p_0^2/p_1
 \le B_R(M):=e^{3MQ_R^{\rm tot}/2}.
 \tag{FP14}
\]
This is only a fixed-\(R\) existence and passage bound. It is not multiplied by any scale error.

For fixed \(R,I,D\), each density also lies between
\(\varphi_Ie^{-MQ_I/2}\) and \(\varphi_Ie^{\sqrt{MQ_I}|y|}\), \(Q_I=\sum_{i\in I}q_i\). Thus both density-square quotients have a common integrable Gaussian majorant independent of \(H,C\). For each fixed finite \(C\), [ID]'s genuine finite-hole passage yields pointwise finite-mixture convergence. Dominated convergence passes the ratios. Its complete marked-record total-variation convergence \(\mathcal Q_{R,H}\to\mathcal Q_R\), then bounded convergence on the countable component space, passes their averages exactly. This use of complete-record TV cannot be replaced by local current convergence. The bounded weight \(e^{-M_{D|I}(C)}\) passes as well.

Define the consistent actual joint measures
\(\mathsf P_{0,D}=\mathcal Q_R(dC)P_{0,D}(dy)\) and
\(\mathsf P_{1,D}=\mathcal Q_R(dC)P_{C,D}(dy)\).
Reveal all of \(C\) and then \(Y_{I_n}\), \(I_n\uparrow\mathbb Z^3\). The finite ratios \(D_n=p_{C,I_n,D}/p_{0,I_n,D}\) form a mean-one likelihood martingale under \(\mathsf P_{0,D}\). FP14 bounds its second moment independently of \(n\), so it converges in \(L^2\) to a mean-one density. The induced measure agrees with \(\mathsf P_{1,D}\) on every component event and finite output cylinder and therefore is that actual joint measure. The reverse argument gives mutual absolute continuity and finite reverse divergence. Disintegration identifies \(\Xi_C(D)\) for \(\mathcal Q_R\)-almost every \(C\).

In the small-multiplier range use FP13 instead of the coarse bound. The exact fixed-observer passage and the \(L^2\) martingale identity give
\[
 \sup_{\substack{0<t\le t_*\\0\le D\le tI}}
 t^{-2}\chi^2(\mathsf P_{1,D}\Vert\mathsf P_{0,D}),\quad
 \sup_{\substack{0<t\le t_*\\0\le D\le tI}}
 t^{-2}\chi^2(\mathsf P_{0,D}\Vert\mathsf P_{1,D})
 \le\varepsilon_R .
 \tag{FP15}
\]
Every fixed array is constructed first; common constants justify the displayed suprema afterwards. The construction uses physical-coordinate cylinders. It does not place an infinite Gaussian sample in \(\ell^2\), identify inconsistent finite whitenings, or infer complete likelihood convergence from pairwise marginals.

## 4. The exact current split and the noncommuting linear resolvent

At a finite \(H\), let \(W_{X_H}(C)\) be the internal connected ordered-source-pair-plus-vacuum current weight, \(a_C=Z_{H\setminus C}(0)/Z_H(0)\), and \(r_C(h)=Z_{H\setminus C}(h)/Z_H(h)\), using normalized spin partitions \(Z_A(h)=2^{-|A|}\sum_{\sigma_A}e^{\sum_{e\subset A}J_e\sigma_e+\sum_{i\in A}h_i\sigma_i}\). The inherited [NW] identities with the arbitrary physical rates \(q_id_i\) are
\[
 \operatorname{Var}_hX_H=\sum_CW_{X_H}(C)r_C(h)^2,\quad
 \mathcal Q_{R,H}(C)=W_{X_H}(C)a_C^2/V_H,\quad
 \frac{p_{C,D}}{p_{0,D}}
       =e^{M_{D|I}(C)/2}\frac{r_C(h)}{a_C},
 \quad h_i=\sqrt{q_id_i}Y_i .
 \tag{FP16}
\]
The signed-field identity is algebraic switching with absolute convergence; no signed-current probability is introduced. Squaring the likelihood retains both partition factors and yields
\[
 \frac{E\operatorname{Var}(X_H\mid Y_I)}{V_H}
 =E_{\mathcal Q_{R,H}}\big[e^{-M_{D|I}(C)}\Xi_{C,I}(D)\big].
 \tag{FP17}
\]
There is no small-strength restriction in this exact finite formula.

The fixed-observer right side passes by Section 3. For the left side, first truncate the full target at a finite \(J\). Its deterministic tail is bounded by \(\sum_{i\notin J}w_i\), uniformly over outer boxes. Conditional expectation is an \(L^2\) contraction; the squared prediction energies change by at most \(2W\sum_{i\notin J}w_i\). Finite-target finite-observer mixture convergence, then \(J\uparrow\mathbb Z^3\), passes the full target, with \(V_H\to V>0\). Next increase \(I_n\). Predictors converge in \(L^2\), \(D_n^2\to D_\infty^2\) in \(L^1\), and \(e^{-M_{D|I_n}}\to e^{-M_D}\) boundedly. These facts pass FP17 with equality for the actual full record.

For the linear side, the map \(a\mapsto a\cdot Y_D\) is defined by \(L^2\) limits of finite sums for \(a\in\ell^2\); its covariance is \(C_D=I+\sqrt D K\sqrt D\), bounded between \(I\) and \((1+M)I\). Its range is closed and equals the closed finite-coordinate linear span. Since the target/output covariance vector is \(\sqrt D Ku\),
\[
 \begin{split}
 P_{\rm lin}(D;X)&=\langle\sqrt D Ku,C_D^{-1}\sqrt D Ku\rangle,\\
 \frac{V-P_{\rm lin}(D;X)}V
 &=\frac{\langle v,(I+K^{1/2}DK^{1/2})^{-1}v\rangle}{V}=H_R(D).
 \end{split}
 \tag{FP18}
\]
To verify the second equality without covariance inverses or commutation, put \(B=\sqrt D K^{1/2}\) and use
\(I-B^*(I+BB^*)^{-1}B=(I+B^*B)^{-1}\), which follows by multiplication. Thus, for all fixed bounded \(D\),
\[
 H_R(D)-L_R(D)=\Delta_R(D)+\mathcal E_R(D)\ge0 .
 \tag{FP19}
\]
Nonnegativity of \(\Delta\) is the inclusion of the actual linear subspace in the actual output space. Nonnegativity of \(\mathcal E\) is the true likelihood-square identity.

The full-target part of [SHF], SHF22–SHF25, already allows arbitrary zero multipliers and observers not containing the target. For \(X/\sqrt V\), its weighted coefficient norm is \(\sum_i(w_i/\sqrt V)^2/q_i=\lambda W/V\le c_0^{-1}\). Hence FP15 and SHF give, uniformly in \(0\le D\le tI\), \(0<t\le t_*\),
\[
 0\le\mathcal E_R(D)\le t^2\varepsilon_R,\qquad
 0\le\Delta_R(D)\le C_\beta t^3e_R,\qquad
 0\le H_R(D)-L_R(D)\le t^2\varepsilon_R+C_\beta t^3e_R .
 \tag{FP20}
\]
The SHF target statement passed finite positive auxiliary rates to zero before passing actual scalar projections; no score on an unobserved target coordinate is being invented here.

## 5. Exact weighted first and second visits

For \(0\le F=\operatorname{diag}(f_i)\le I\), define \(M_F=\sum_iq_if_i1_{\{i\in C\}}\), \(B_F=K^{1/2}FK^{1/2}\), and \(h_i=(Gw)_i\). [NW], NW20–NW21, retains repeated physical labels and gives
\[
 E_{\mathcal Q_R}M_F
   =\frac{\sum_iq_if_i h_i^2}{V}
   =\frac{\langle v,B_Fv\rangle}{V}\le1 ,
 \tag{FP21}
\]
\[
 \begin{split}
 E_{\mathcal Q_R}M_F^2+E_{\mathcal Q_R}\Gamma_F(C)
 &=\frac{2\sum_{i,j}q_iq_jf_if_jh_iG(i,j)h_j}{V}
   =\frac{2\langle v,B_F^2v\rangle}{V},\\
 \Gamma_F(C)&=\sum_{i,j}q_iq_jf_if_j
          [G(i,j)-G^{\mathbb Z^3\setminus C}(i,j)]^2
          \le\Gamma(C),\qquad
 E_{\mathcal Q_R}\Gamma(C)\le C\sqrt{\delta_R}.
 \end{split}
 \tag{FP22}
\]
Here \(\Gamma(C)=\|\sqrt q(G-G^{\mathbb Z^3\setminus C})\sqrt q\|_{\rm HS}^2\). The right-side matrix order is \(u^*KFKFKu\). It is not obtained by commuting \(F,K\). The complementary covariance is zero on \(C\); the difference is entrywise nonnegative and is not assumed positive semidefinite.

These identities pass exactly at fixed \(R\). In finite free boxes use source \(w|_H\) and unchanged rates. [ID] passes the complete original component law in TV. For each fixed \(C\), spin covariances converge, while \(M_F\le Q_R^{\rm tot}\) and \(\Gamma_F\le(Q_R^{\rm tot})^2\) give fixed-scale dominating constants. Double sums converge by the summable \(q\), \(h_{H,i}\le\lambda\), and \(G_H\le1\); the variance denominator tends to \(V\). These constants are not claimed uniform in \(R\). The uniform mean estimate in FP22 is the inherited NW/GE estimate after this fixed-\(R\) passage. In particular \(EM_F^2\le2\), but this bound alone will not be used as uniform integrability.

## 6. Scalar-ray rigidity, uniform over all deterministic profiles

Let \(\nu_{R,F}\) be the spectral probability of \(B_F\) relative to \(v/\sqrt V\). It is supported on \([0,1]\). For an independent \(E_0\sim{\rm Exp}(1)\), put \(\rho_{R,F}=\operatorname{Law}(\Lambda_{R,F}E_0)\). The exact scalar-ray formulas are
\[
 H_R(sF)=\int_{[0,1]}(1+s\kappa)^{-1}\nu_{R,F}(d\kappa)
       =\int e^{-sx}\rho_{R,F}(dx),\quad
 L_R(sF)=E_{\mathcal Q_R}e^{-sM_F}.
 \tag{FP23}
\]
An atom at zero is allowed. This is a spectral probability for one chosen ray; no joint spectral representation across different \(F\)'s is asserted.

Take any sequence of radii on the specified branch and any deterministic profiles \(F_R\) between zero and \(I\). By FP21, the laws \(\mu_R=\operatorname{Law}(M_{F_R})\) are tight. The spectral probabilities \(\nu_{R,F_R}\) live on compact \([0,1]\). Extract a joint weakly convergent subsequence \(\mu_R\Rightarrow\mu\), \(\nu_{R,F_R}\Rightarrow\nu\). The map \(\kappa\mapsto E\phi(\kappa E_0)\) is bounded continuous, including at zero, for every bounded continuous \(\phi\). Thus \(\rho_{R,F_R}\Rightarrow\rho=\operatorname{Law}(\Lambda E_0)\). FP20, with \(D=sF_R\), shows that \(\mu,\rho\) have identical Laplace transforms on every \(0<s<t_*\).

For completeness this determines the laws. A Laplace transform of a probability on \([0,\infty)\) is real analytic around every \(a>0\): the power series for \(e^{-(a+h)x}\) is absolutely dominated by \(e^{-(a-|h|)x}\le1\) for \(|h|<a\). Equality on an open interval extends over \((0,\infty)\) by overlapping analytic neighborhoods. Equality at all positive integers, together with total mass, gives equality of all moments of the pushforwards by \(x\mapsto e^{-x}\) on \([0,1]\). Bernstein polynomial approximation identifies these compact probabilities, and the inverse map on \((0,1]\) identifies the original laws. Hence \(\mu=\rho\).

This proof applies to every chosen sequence \(F_R\), not only to samples of one fixed spatial function. A contradiction argument therefore gives
\[
 \sup_{0\le F\le I}
 d_{\rm BL}\big(\operatorname{Law}_{\mathcal Q_R}(M_F),\rho_{R,F}\big)\to0 .
 \tag{FP24}
\]
Here \(d_{\rm BL}\) is the bounded-Lipschitz metric. Otherwise profiles giving a fixed positive distance, chosen within a vanishing approximation to the supremum, would yield the preceding common subsequential limit. The subsequences are proof devices, not a new choice of the SQ list.

FP21 also gives the common bound \(1\) for the means represented in FP23. Their two Laplace transforms are therefore one-Lipschitz in \(s\ge0\). If for some fixed \(T<\infty\) uniformity failed over both \(F\) and \(s\in[0,T]\), choose bad \(F_R,s_R\) and a subsequence \(s_R\to s\). FP24 and the Lipschitz bounds force the difference to vanish at \(s_R\), a contradiction. Thus
\[
 \sup_{\substack{0\le F\le I\\0\le s\le T}}
       [H_R(sF)-L_R(sF)]\to0 .
 \tag{FP25}
\]
Every \(0\le D\le MI\), \(M>0\), is \(MF\) with \(0\le F\le I\). FP19 and FP25 prove the first assertion of FP5. For \(M=0\), \(H=L=1\) and both errors are zero.

There is also a uniform quadratic-moment upgrade. FP22 states precisely
\[
 E_{\rho_{R,F}}x^2-E_{\mathcal Q_R}M_F^2
       =E_{\mathcal Q_R}\Gamma_F\le C\sqrt{\delta_R}\to0 .
 \tag{FP26}
\]
On each common weak subsequence above, the reference second moments converge, since they equal \(2\int\kappa^2\,d\nu_{R,F}\). The actual second moments therefore converge to the same limiting moment. For each cutoff \(A\), weak convergence gives convergence of \(E\min(x^2,A^2)\); subtracting from the second moments controls \(E(x^2-A^2)_+\). Since \(x^21_{\{x>\sqrt2A\}}\le2(x^2-A^2)_+\), the actual squares are uniformly integrable along this subsequence. The reference squares are uniformly integrable because \(\Lambda_{R,F}E_0\le E_0\) in their defining coupling.

Weak convergence and these square tails imply \(W_2\) convergence to the common limit. One elementary proof uses inverse distribution functions on a common uniform variable: they converge almost everywhere at the usual continuity points, and the square tails make their differences converge in \(L^2\). The triangle inequality and the same bad-sequence argument give uniform \(W_2\to0\) over \(F\le I\). Scaling by \(M\) proves the second assertion of FP5. No third mass moment or exponential mass moment is required.

As a direct strength-homogeneous consequence, for every fixed \(0<M<\infty\),
\[
 \sup_{\substack{D\ge0\\0<\|D\|\le M}}\|D\|^{-2}\mathcal E_R(D)\to0,\qquad
 \sup_{\substack{D\ge0\\0<\|D\|\le M}}\|D\|^{-3}\Delta_R(D)\to0 .
 \tag{FP27}
\]
For \(\|D\|\le t_*\), use FP20 with \(t=\|D\|\). For \(t_*\le\|D\|\le M\), use FP5 and the fixed lower denominator. This does not divide any native initial term by a vanishing strength.

## 7. Finitely many profiles and the actual joint transform

Fix \(k<\infty\) and deterministic nonnegative bounded arrays \(f_{j,R}(i)\), with bounds \(L_j<\infty\) independent of \(R\). The case \(f_{j,R}(i)=f_j(i/R)\) is included. Put
\[
 m_{j,R}(C)=\sum_iq_if_{j,R}(i)1_{\{i\in C\}},\quad
 D_R(z)=\operatorname{diag}\!\left(\sum_{j=1}^kz_jf_{j,R}(i)\right),
 \quad z\in[0,\infty)^k .
 \tag{FP28}
\]
Then \(M_{D_R(z)}=\sum_jz_jm_{j,R}\), under the same actual single component \(C\). For every fixed compact \(K_0\subset[0,\infty)^k\), \(M_0=\sup_{z\in K_0}\sum_jz_jL_j<\infty\), and FP5 yields
\[
 \sup_{z\in K_0}\left|
 E_{\mathcal Q_R}e^{-\sum_jz_jm_{j,R}}
 -\frac{\langle v,(I+K^{1/2}D_R(z)K^{1/2})^{-1}v\rangle}{V}
 \right|\le\zeta_R(M_0)\to0 .
 \tag{FP29}
\]
It simultaneously bounds the two nonnegative actual posterior/damped errors at each such \(z\).

The actual vectors are tight because \(Em_{j,R}\le L_j\). Along any weakly convergent vector subsequence, their joint limiting Laplace transform is consequently the corresponding limit of the displayed resolvent functional. This does not assume that the finite-\(R\) function \(H_R(D_R(z))\) is itself a multivariate Laplace transform, or that the individual ray mixtures share a common independent exponential variable. It also does not assert one final vector law when the moving resolvents have no specified limit. The estimate FP29 nevertheless holds on the entire given SQ branch, without a final subsequence selector.

## 8. The same independent native record

Let \(U\) be the already constructed original marked-odd native geometry, sampled from its own ordered-source mixture followed by one sourced current. Keep all its metadata; its vertex set is \(S(U)\). It is independent jointly of \(C\) and of the new original target spins/noises. With \(\mathcal H=\sigma(U,\sigma_{S(U)})\), define
\(J_{{\rm nat},R}(D)=E|E[X\mid\mathcal H,\mathcal G_D]-E[X\mid\mathcal G_D]|^2\).
The existing signed-field comparison [NW], NW16, and the first two inequalities of [EH], EH15, apply to the physical rates \(q_id_i\). They give
\[
 \frac{J_{{\rm nat},R}(D)}V
 \le P(S\cap C\ne\varnothing)+\mathcal E_R(D)
 \le 2\delta_R-\delta_R^2+\mathcal E_R(D),\qquad
 \sup_{0\le D\le MI}\frac{J_{{\rm nat},R}(D)}V\to0
 \quad(M<\infty).
 \tag{FP30}
\]
Only the exact signed-field comparison and nonnegative likelihood split are used, not EH's small-time differential inequality. To pass its finite form, keep all independent metadata, increase the hard-pin cutoff, and then increase the Gaussian observer; both squared prediction energies have their own \(L^2\) projection limits, as recorded in [NG]. No monotonicity of their difference or change of the native-current coupling is assumed. FP30 supplies an upper bound under that actual independent experiment; it supplies no positive native lower bound.

## 9. Deduplication, scope and remaining gap

[OR], fully reread with its complete 20-line self-review, already identifies the Laplace functional of an entire restricted occupation measure and all its fixed mixed moments. It uses a fixed envelope exponent \(3/2<a<2\), convergence to a specified covariance kernel and source potential, and convergence with all mixed smooth moments to a specified Gaussian spin field. Its normalization is compact positive source and inverse susceptibility, and its finite colored-source law is carefully retained. OR's single-test spectral mixture includes a zero atom, and its text explicitly does not assert a common mixture for all tests. These mathematical conclusions and their attribution are preserved.

The present result neither replaces that stronger limiting-measure theorem nor claims a new occupation-resolvent idea. Its additional scope is: the original full Gaussian bulk source, its actual infinite pair-plus-vacuum law, the same borderline SQ envelope and vanishing original deficit without a fixed continuum kernel, a uniform anisotropic actual two-sided chi-square estimate near zero, and compact bounded-multiplier actual posterior/damped/native consequences. The scalar continuation mechanism is the same author-side mechanism in the separately frozen AS precursor, re-proved here for every possible deterministic profile sequence. AS is not an unproved premise of this proof, and its independent review is not counted as a review of this manuscript.

For a fixed macroscopic slab thickness \(\epsilon>0\), a bounded indicator or bounded profile supported in that slab is an admissible multiplier; no continuity is required. Every fixed finite profile height is allowed after the scale limit. This does not supply a bound uniform over heights growing with \(R\), or justify a simultaneous \(\epsilon=\epsilon_R\downarrow0\) accompanied by height \(1/\epsilon_R\). A height-one shrinking support is still allowed, but that observation has the original bulk precision and may carry vanishing information.

In particular [QT]'s specified nonzero compact smooth plane profile has \(\lambda_R^{\rm pl}\asymp\lambda_R/R\). Its natural physical precision, divided by \(q_i=w_i/\lambda_R\), has size \(\Theta(\alpha R)\) on the fixed compact profile. It is outside every fixed multiplier ceiling \(M\) at a fixed positive natural-plane strength. This theorem therefore does not pay the microscopic hard-plane recovery, its natural-plane budget, or a passage from a macroscopic slab to the full microscopic hard boundary.

No high-\(s\) uniform tail is inferred for profiles with zeros: the scalar full-bulk estimator that pays AS's large-strength tail need not observe the target through such a profile. No uniform-in-\(R\) vanishing of unweighted actual chi-square at arbitrary large multipliers is claimed. FP5's all-bounded-multiplier Gaussian-versus-linear statement is for the fixed positive source target \(X\); arbitrary nonlinear targets have not been inserted into its exact current identity. The original non-Gaussian conformal scaling-limit problem, the existence of a positive Binder floor, full real-scale field convergence and conformal covariance remain unresolved.

## 10. Source and contribution record

The companion ledger binds exact immutable source bytes, retained full readings and this round's targeted rereads separately. DO, DX, SHF, GE, ID, NW and EH are established inputs with their complete existing reviews retained; HC is the complete self-contained unconditional analytic section. No new primary-paper assertion, finite numerical search or current-count cutoff is used. OR and its explicitly self-authored review are source comparison, not a new independent review vote. QT and NG are used only in their stated calibration and actual projection scopes.

Root proposed the anisotropic DX composition and a finite multiprofile continuation question, initially by a multivariate normal-family route. This writer and root independently identified the simpler scalar-ray spectral continuation. Root supplied the uniform deterministic-profile strengthening and the weighted second-moment candidate; this writer independently reconstructed their operator order, true likelihood denominators, zero-rate handling, all fixed-scale passages, bad-profile compactness argument and moment upgrade, and wrote this manuscript. Both are new authors, not independent reviewers. Earlier authorship of DX/SHF/AS and this writer's earlier NG review and upstream IH roles are disclosed rather than counted as fresh validation. The earlier OR resolvent theorem and NW/GE visitation/tail results belong to their stated peer authors and reviews. No literature-wide priority claim is made.

[DO]: https://github.com/TheorySwampland/ising-model/blob/5758093a835ab5020583ea99371d5d2352730013/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/uniform-genuine-deletion-output-relative-entropy.md
[SHF]: https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/strength-homogeneous-fisher-and-subset-prediction.md
[DX]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-original-current-output-chi-square.md
[HC]: https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/matched-reference/hypercontractivity-source.md
[GE]: https://github.com/TheorySwampland/ising-model/blob/e877865c274d51c123ef5ff2a9bb1dfca9c6c24b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/static-exponential-covariance-deletion-tails.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[EH]: https://github.com/TheorySwampland/ising-model/blob/e877865c274d51c123ef5ff2a9bb1dfca9c6c24b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/true-likelihood-escort-covariance-bridge.md
[NG]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-native-prediction-gain.md
[OR]: https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-occupation-resolvent.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
