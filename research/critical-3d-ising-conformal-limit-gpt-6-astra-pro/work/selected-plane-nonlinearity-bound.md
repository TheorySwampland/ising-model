# An original-defect bound for complete plane prediction on selected critical scales

Research date: 2026-10-08. Unit: Ising 3.3.1. Original obligation investigated: O3. The complete original O1–O5 target remains open.

This note reconstructs and generalizes a quantitative implication in the **actual critical nearest-neighbour free Ising state on \(\mathbb Z^3\)**. On an unconditionally existing unbounded sequence of susceptibility-selected scales, a small fourth defect of one fixed positive bulk source makes its entire nonlinear advantage from independent plane erasures small. The comparison includes the complete microscopic mask and every revealed spin. It holds uniformly on any fixed bounded observation-strength interval.

A publication-time refresh found a concurrent unit-2 theorem with the same core mechanism and a stronger modulus on another unconditionally selected class. The result below is retained for its general admissible-exponent and bounded nonuniform-rate formulation and independent proof audit. It is not a claim to first establish original-defect control of the actual plane posterior. The stronger result and the consequent change of frontier are recorded in Section 9.

The proof uses the [finite vacuum-clearing resolvent theorem](vacuum-clearing-resolvent.md), a signed resolvent envelope, a near/far four-point budget, and an exact discrete slab average. It assumes neither a fixed covariance power law, a Gaussian tangent, nor strong Hilbert–Schmidt convergence. It proves no positive nonlinear advantage. That missing sign-and-size input remains an actual non-Gaussianity obstruction. See the [independent review](review-selected-plane-nonlinearity-bound.md) and [source record](../input/sources/selected-plane-nonlinearity-bound.json).

## 1. Model, scales, and the statement

All moments without a finite-box subscript are in the specified infinite critical free state. Put

\[
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},\qquad
 \chi_N=\sum_{|x|_\infty\le N}G(x).
 \tag{SP1}
\]

Fix \(1<\alpha<2\). Call an unbounded sequence of integer scales admissible if, with constants independent of its \(N\),

\[
 \frac{\chi_r}{\chi_N}\le K_0(r/N)^\alpha\quad(1\le r\le N),
 \qquad
 \chi_{\lceil L N\rceil}\le K_L\chi_N
 \quad\hbox{for every fixed }L\ge1.
 \tag{SP2}
\]

Write

\[
 p=3-\alpha\in(1,2),\qquad
 \gamma=\frac{2-p}{2}=\frac{\alpha-1}{2}>0.
 \tag{SP3}
\]

These are bounds at selected scales, not a claim that the covariance has exponent \(p\). Section 2 proves the existence of such a sequence for **each fixed \(1<\alpha<3/2\)** in the actual model, using critical bubble divergence. For \(\alpha\ge3/2\), existence is not asserted.

Fix a nonzero \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\). The source and its original normalizer are

\[
 w_N(x)=f(x/N),\quad M_N=\sum_x w_N(x)\sigma_x,\quad
 V_N=\langle M_N^2\rangle,\quad
 D_N=-\kappa_4(M_N),\quad
 \delta_N=\frac{D_N}{2V_N^2}.
 \tag{SP4}
\]

For large \(N\), \(V_N>0\), and \(0\le\delta_N\le1\): the lower bound is Lebowitz's inequality, and \(\langle M_N^4\rangle\ge V_N^2\) gives the upper bound. No target, coupling, or source coefficient is chosen after a record is observed.

Let \(U\subset\mathbb R^2\) be a fixed bounded box and let \(\vartheta\ge0\) be a fixed bounded profile supported there; a smooth compact profile is sufficient. Set

\[
 \Pi_N=\{(0,z):z\in\mathbb Z^2,\ z/N\in U\},\quad
 a_N=N/\chi_N,\quad
 r_{N,z}=a_N\vartheta(z/N),\quad A_N=\operatorname{diag}(r_{N,z}).
 \tag{SP5}
\]

Rates are zero off \(\Pi_N\). At strength \(t\ge0\), reveal each plane spin independently with probability \(1-e^{-t r_{N,z}}\), independently of the Ising law. Let \(B\) be the entire mask, and define the following unnormalized explained variances.

* \(P_N(t)=\mathbb E[\mathbb E(M_N\mid B,\sigma_B)^2]\) is the true posterior energy.
* \(L_N^{\rm mask}(t)\) is the energy of the best linear predictor whose coefficients can depend on the complete mask.
* \(L_N^{\rm fix}(t)\) is the energy of the best linear predictor with deterministic coefficients on the variables \(\mathbf1_{\{z\in B\}}\sigma_z\).
* \(L_N^{\rm G}(t)=V_N-q_t^{A_N}(G)\) is the Gaussian resolvent benchmark of the **same actual covariance**, as defined in (VR1) of the finite theorem.

In the last expression only the finitely many coordinates in the source support and \(\Pi_N\) are needed. It is a finite covariance matrix of the infinite state; an infinite covariance inverse is not used.

For a finite free box \(H\) containing those coordinates, let \(D_t^H\) be its double-vacuum remainder after the independent exponential plane marks. The rates in (SP5) keep the infinite-state \(\chi_N\) fixed. Define

\[
 {\cal E}_{N,H}(t)
   =q_t^{A_N}(G_H)-\mathbb E V_{w_N}(D_t^H)\ge0,
 \quad
 \overline{\cal E}_N(T)
   =\limsup_{H\uparrow\mathbb Z^3}\ \sup_{0\le t\le T}
                 {\cal E}_{N,H}(t).
 \tag{SP6}
\]

The limsup can be taken along any increasing free-box exhaustion. It is deliberately not a claim that the entire infinite current-clearing history has a unique law.

**Theorem.** For every fixed \(T<\infty\), every admissible sequence (SP2), and all sufficiently large \(N\) in it,

\[
 \boxed{\frac{\overline{\cal E}_N(T)}{V_N}
  \le C_T\left[
       \delta_N^{\,\gamma^2/(4+\gamma)}
       +N^{-\gamma^2}\right].}
 \tag{SP7}
\]

The constant depends on the fixed profiles, boxes, \(\alpha,K_0\), and the required fixed-factor constants in (SP2), but not on \(N,t\), the finite box, or a realized mask. Moreover,

\[
 L_N^{\rm G}(t)\le L_N^{\rm fix}(t)
 \le L_N^{\rm mask}(t)\le P_N(t),
 \tag{SP8}
\]

\[
 \boxed{\sup_{0\le t\le T}
       \frac{P_N(t)-L_N^{\rm G}(t)}{V_N}
 \le C_T\left[
       \delta_N^{\,\gamma^2/(4+\gamma)}
       +N^{-\gamma^2}\right].}
 \tag{SP9}
\]

Consequently the same upper bound controls both normalized nonlinear advantages \(P_N-L_N^{\rm mask}\) and \(P_N-L_N^{\rm fix}\). By orthogonal projection the latter equals
\(\mathbb E|\mathbb E(M_N\mid B,\sigma_B)-\widehat M_N^{\rm fix}|^2\).
This is an expected prediction-risk statement, not total-variation convergence of the full record or convergence of a random posterior process.

For a concrete unconditional choice take \(\alpha=7/5\). Then \(p=8/5\), \(\gamma=1/5\), and there is an unbounded selected sequence with

\[
 \frac{\overline{\cal E}_N(T)}{V_N},\quad
 \sup_{0\le t\le T}\frac{P_N(t)-L_N^{\rm G}(t)}{V_N}
 \ \le C_T\bigl(\delta_N^{1/105}+N^{-1/25}\bigr).
 \tag{SP10}
\]

These deliberately nonoptimal exponents give a vanishing modulus, not a useful numerical critical amplitude.

## 2. Why the required scales exist

The primary lattice inputs are MMS, the critical infrared upper bound, and Duminil-Copin–Panis Theorem 1.8, which gives
\(\sum_xG(x)^2=\infty\) in dimension three. MMS averaging implies

\[
 G(x)\le q(|x|_\infty),\quad q(r)=G(re_1)
 \le C\chi_r/r^3\quad(r\ge1),\qquad
 \chi_n\le C n^2.
 \tag{SP11}
\]

For the middle bound, \(q(r)\le G(x)\) throughout an inner cube with \(|x|_1\le r\); average there. Constants absorb the first few radii.

Let \(\rho_\chi=\limsup_{n\to\infty}\log\chi_n/\log n\). If \(\rho_\chi<3/2\), choose \(\rho_\chi<b_0<3/2\). Eventually \(\chi_n\le n^{b_0}\). Equation (SP11), summed over dyadic shells, then gives
\(\sum_xG(x)^2\le C+C\sum_k2^{k(2b_0-3)}<\infty\), a contradiction. Hence

\[
 3/2\le\rho_\chi\le2.
 \tag{SP12}
\]

Here is the existing two-power selector, with its range made explicit. Fix \(\alpha<\rho_\chi\) and \(b>2\), for example \(b=5/2\). Choose integers \(T_j\to\infty\) with \(\chi_{T_j}/T_j^\alpha\to\infty\), sufficiently large at each step. Maximize over all positive integers \(n\)

\[
 \frac{\chi_n}{n^\alpha+T_j^{\alpha-b}n^b}.
 \tag{SP13}
\]

The maximum exists because the ratio tends to zero as \(n\to\infty\). Its value at \(T_j\) diverges, whereas for each fixed bounded set of \(n\) the ratio remains bounded. Thus a maximizing \(N_j\) can be chosen with \(N_j>j\), and a subsequence is strictly increasing. Put \(s_j=(N_j/T_j)^{b-\alpha}\). Maximality gives, for every integer \(r\ge1\),

\[
 \frac{\chi_r}{\chi_{N_j}}
 \le \frac{(r/N_j)^\alpha+s_j(r/N_j)^b}{1+s_j}.
 \tag{SP14}
\]

For \(r\le N_j\) this is at most \((r/N_j)^\alpha\). For fixed \(L\ge1\) and \(r=\lceil L N_j\rceil\), it is at most \((L+1)^b\). This proves (SP2) with fixed constants whenever \(\alpha<\rho_\chi\), in particular for each \(1<\alpha<3/2\).

The selector is reused from [selected bubble/source scales](selected-bubble-source-scales.md), Section 4. Its old application required \(\alpha>3/2\) to control a **three-dimensional squared** kernel. That stronger application and its bubble estimates are not imported at the present \(\alpha\). Plane smoothing below needs only \(\alpha>1\).

## 3. Covariance, variance, and plane translation bounds

Fix a sufficiently large macroscopic displacement box once and for all. From (SP2) and (SP11), including \(x=0\),

\[
 \frac{N^3}{\chi_N}G(x)
 \le C_L\left(\frac{1+|x|_\infty}{N}\right)^{-p}
 \quad (|x|_\infty\le L N).
 \tag{SP15}
\]

For \(1\le |x|\le N\) use the inner bound. For \(|x|\ge N\) use the fixed-factor outer bound. At zero, (SP2) with \(r=1\) gives \(\chi_N\ge cN^\alpha\), which is precisely the needed diagonal estimate.

The additive lattice gradient established from the positive transverse transfer representation and MMS is

\[
 |G(x+e_i)-G(x)|
 \le \frac{16}{m}q(\lfloor m/4\rfloor),
 \qquad m=|x|_\infty\ge2.
 \tag{SP16}
\]

The proof and the passage from subcritical transfer spectra to the critical **free** state are reconstructed in Section 3 of [the fourth-defect norm note](defect-norm-spatial-converse.md). Only that gradient proof is used; its stronger Hilbert–Schmidt compactness theorem and its \(\alpha>3/2\) premise are not. Combining (SP16) with (SP15) bounds the gradient by \(C\chi_N N^{p-3}(1+|x|)^{-p-1}\) in the required fixed box.

The following estimates will be used repeatedly:

\[
 c_f N^3\chi_N\le V_N\le C_f N^3\chi_N,\qquad
 \sup_{u\in\Pi_N}(G w_N)(u)\le C_f\chi_N,
 \tag{SP17}
\]

\[
 \sup_{u\in\Pi_N}\sum_{v\in\Pi_N}G(u-v)
 \le C\,\chi_N/N.
 \tag{SP18}
\]

For the variance upper bound and the middle bound in (SP17), sum \(G\) over a fixed enlargement of the compact source. For the variance lower bound, a bounded number of integer translates of the positive plateau of \(w_N\) covers the block \([-N,N]^3\). Positivity and the \(L^2\) triangle inequality compare its variance to \(V_N\). The block has at least \(cN^3\) ordered pairs with every displacement of sup norm at most \(N\), so its variance is at least \(cN^3\chi_N\). All translations here are in the same original infinite stationary state. For (SP18), (SP15) and a two-dimensional shell sum give
\(\sum_{v\in\Pi_N}G(u-v)\le C\chi_N N^{p-3}N^{2-p}=C\chi_N/N\).
The diagonal is included and obeys the same bound.

Choose \(g\in C_c^\infty(\mathbb R^2)\), \(g\ge0\), with \(g\ge1\) on \(U\). Put

\[
 \Phi_N(f)=\frac{M_N}{\sqrt{N^3\chi_N}},\qquad
 T_N^m(g)=\frac{\sum_z g(z/N)\sigma_{(m,z)}}{\sqrt{N\chi_N}}.
 \tag{SP19}
\]

Uniformly for integers \(1\le |m|\le N\),

\[
 \mathbb E|T_N^m(g)-T_N^0(g)|^2
 \le C_g(|m|/N)^{2-p},\qquad
 \sup_m\mathbb E|T_N^m(g)|^2\le C_g.
 \tag{SP20}
\]

Here is a direct verification of the first assertion. Translation invariance expands the difference variance as

\[
 \frac{2}{N\chi_N}\sum_{z,z'}g(z/N)g(z'/N)
                 [G(0,z-z')-G(m,z-z')].
 \tag{SP21}
\]

The number of weighted pairs at a fixed displacement is at most \(C_gN^2\), and their displacement has size at most \(C_gN\). For \(|z-z'|\le |m|\), bound the absolute bracket with (SP15). For \(|z-z'|>|m|\), telescope (SP16) along the normal direction. The respective displacement sums are bounded by

\[
 C\chi_NN^{p-3}|m|^{2-p},\qquad
 C\chi_NN^{p-3}|m|
       \sum_{\substack{R\ge |m|\\R\ {\rm dyadic}}}R^{1-p}
 \le C\chi_NN^{p-3}|m|^{2-p}.
 \tag{SP22}
\]

The far sum converges because \(p>1\); the near sum includes zero and uses \(p<2\). Multiplying by \(N/\chi_N\) proves (SP20). The case \(m=0\) is zero. The uniform plane variance follows from (SP18) on the fixed larger support of \(g\). This is the selected-scale counterpart of the conditional plane-trace estimate in Ising 3.3.5; no pure-power premise from that note is assumed.

## 4. A deterministic signed envelope for every bounded strength interval

For every finite free box \(H\) and every induced remainder \(D\subset H\), extend its covariance \(C_D\) by zero. It is PSD, and \(0\le C_D(x,y)\le G(x-y)\) entrywise by GKS. These are the only random-domain properties used in this section.

Let \(A=A_N\) and \(K_D=A^{1/2}C_D A^{1/2}\), restricted to \(\Pi_N\). For \(0\le s\le T\),

\[
 h_s=(I+sAC_D)^{-1}w_N
     =w_N-sA^{1/2}z_s,\quad
 z_s=(I+sK_D)^{-1}A^{1/2}C_Dw_N.
 \tag{SP23}
\]

There is a constant \(b_T>0\), independent of \(N,H,D,s\), such that

\[
 |h_s|\le \widetilde W_N,\qquad
 \widetilde W_N(x)=w_N(x)+b_TN\,g(z/N)\mathbf1_{\{x_1=0\}}.
 \tag{SP24}
\]

It is important here that \(h_s\) can be signed. A Neumann series proves this only at small strength; the following smoothing argument gives every fixed \(T\).

Equip the plane grid with measure \(\mu_N=N^{-2}\) times counting measure, restricted to a fixed box containing \(U\). As an integral kernel in this measure, \(K_D\) is bounded in absolute value by
\(Ck_N(u-v)\), where

\[
 k_N(z)=\frac{N^3}{\chi_N}G(0,z)
             \mathbf1_{\{|z|\le C N\}}.
 \tag{SP25}
\]

For each fixed \(1<r<2/p\), (SP15) gives
\(\|k_N\|_{L^r(\mu_N)}\le C_r\). The single diagonal term contributes at most \(CN^{pr-2}\), so it has not been discarded. Discrete Young's inequality, with \(\eta=1-1/r>0\), therefore gives the uniform gain

\[
 \|K_Dv\|_{q'}\le C_r\|v\|_q,\qquad
 1/q'=1/q-\eta\ge0.
 \tag{SP26}
\]

Use zero extension outside the finite patch to apply the convolution inequality. Bounded rate profiles are absorbed by their two square-root multipliers.

Set \(L_N=\sqrt{a_N}\chi_N=\sqrt{N\chi_N}\). By (SP17), the right-hand side \(A^{1/2}C_Dw_N/L_N\) is uniformly bounded in \(L^\infty\). PSD of \(K_D\) gives
\(\|(I+sK_D)^{-1}\|_{2\to2}\le1\). Starting from this \(L^2\) bound, apply
\(z_s=b-sK_Dz_s\), where \(b=A^{1/2}C_Dw_N\), and (SP26) finitely many times. Each step reduces the reciprocal integrability exponent by \(\eta\). Once \(1/q\le\eta\), choose \(r_{\rm last}=q/(q-1)\le r\); its kernel norm is bounded as well, and Young gives \(L^\infty\). Constants may grow with \(T,p\), but the number of steps is fixed and independent of \(N,D\). Hence
\(\|z_s\|_\infty\le C_T L_N\).
Equation (SP23) now yields
\(|h_s-w_N|\le C_T\sqrt{a_N}L_N\mathbf1_{\Pi_N}
=C_TN\mathbf1_{\Pi_N}\), proving (SP24). Choose \(b_T\ge1\) large enough.

This argument uses a two-dimensional \(L^r\) bound with \(r>1\). It uses neither positivity of an inverse covariance nor a three-dimensional squared-kernel bound.

## 5. The mixed budget reduces to a thin-plane fourth defect

Write, in the original infinite state,

\[
 \widetilde H_N(u,v)
 =-\kappa_4(M_{\widetilde W_N},M_{\widetilde W_N},\sigma_u,\sigma_v),
 \qquad
 d_N=\frac{D(\widetilde W_N)}{V_N^2}.
 \tag{SP27}
\]

Nonnegative four-point coefficients and (SP17)–(SP18) give

\[
 0\le\widetilde H_N(u,v)\le
 2(G\widetilde W_N)(u)(G\widetilde W_N)(v)\le C_T\chi_N^2,
 \qquad V(\widetilde W_N)\le C_TN^3\chi_N.
 \tag{SP28}
\]

For the first upper inequality, expand the cumulant:
\(\widetilde H_N=2F_uF_v-\operatorname{Cov}(M_{\widetilde W_N}^2,\sigma_u\sigma_v)\);
GKS makes the covariance nonnegative. The plane part of each \(F\) is at most \(b_TN\) times a plane row sum. The variance estimate follows by summing the two bulk/plane terms and their cross term.

Since \(\widetilde W_N\ge b_TN\) on \(\Pi_N\), coefficientwise nonnegativity also gives

\[
 \sum_{u,v\in\Pi_N}\widetilde H_N(u,v)
 \le \frac{D(\widetilde W_N)}{b_T^2N^2}.
 \tag{SP29}
\]

Apply (VR5) with the all-state envelope (SP24). First keep \(N\) fixed and exhaust \(H\). Every original mixed moment on its right has finite support and converges to the corresponding infinite-state moment. The factor \(G_H\) converges as well. The same envelope works for every box and every \(t\le T\). Thus

\[
 \overline{\cal E}_N(T)
 \le \frac{T^2}{2}\sum_{u,v\in\Pi_N}
         r_{N,u}r_{N,v}G(u-v)\widetilde H_N(u,v).
 \tag{SP30}
\]

The finite theorem uses annealed mixed contraction to reach this **original** budget. No deterministic fourth-defect monotonicity under domain deletion is used.

For \(N^{-1}\le\varepsilon\le1\), split the sum at \(|u-v|=\varepsilon N\). In the near part use (SP28), (SP15), the \(O(N^2)\) roots, the two-dimensional shell count, and \(r_{N,u}\le C N/\chi_N\). After division by \(V_N\asymp N^3\chi_N\), this gives at most
\(C_T(\varepsilon^{2-p}+N^{p-2})\).
In the far part, \(G(u-v)\le C(\chi_N/N^3)\varepsilon^{-p}\); use (SP29). Therefore

\[
 \frac{\overline{\cal E}_N(T)}{V_N}
 \le C_T\left[\varepsilon^{2-p}
                   +\varepsilon^{-p}d_N+N^{p-2}\right].
 \tag{SP31}
\]

For \(0<d_N\le1\), choose
\(\varepsilon=\min(1,\max(N^{-1},\sqrt{d_N}))\). If \(d_N<N^{-2}\), the far term is at most \(N^{p-2}\). The case \(d_N=0\) uses \(\varepsilon=N^{-1}\). For \(d_N\ge1\), use
\(0\le{\cal E}_{N,H}(t)\le V_{N,H}\), which follows from \(0\le q_t(C_H)\le V_{N,H}\) and \(V(D)\ge0\). This proves

\[
 \frac{\overline{\cal E}_N(T)}{V_N}
 \le C_T\left[d_N^\gamma+N^{-2\gamma}\right].
 \tag{SP32}
\]

The quantity \(d_N\) still refers to the thin-plane envelope. The next section is what reduces it to the original \(\delta_N\).

## 6. Exact discrete slab averaging preserves the original source

Put

\[
 X_N=\Phi_N(f)+b_TT_N^0(g)
       =\frac{M_{\widetilde W_N}}{\sqrt{N^3\chi_N}}.
 \tag{SP33}
\]

For an integer \(1\le m\le N\), define the exact average

\[
 Y_{N,m}=\Phi_N(f)+\frac{b_T}{2m+1}
                  \sum_{j=-m}^m T_N^j(g).
 \tag{SP34}
\]

Equation (SP20) and the \(L^2\) triangle inequality give

\[
 \|X_N-Y_{N,m}\|_2\le C_T(m/N)^\gamma.
 \tag{SP35}
\]

There is no continuum integral or Riemann-sum error in this average. Both \(X_N\) and \(Y_{N,m}\) are nonnegative-source linear functionals of the same original Ising field. Their variances are uniformly bounded, by (SP28), translation invariance, and Minkowski. The ordinary positive-source sixth-moment bound
\(\mathbb E M^6\le15(\mathbb E M^2)^3\) gives uniform sixth moments. Consequently expansion of \(X^4-Y^4\), followed by Cauchy–Schwarz and Hölder, and the analogous variance comparison imply

\[
 |D(X_N)-D(Y_{N,m})|
 \le C_T\|X_N-Y_{N,m}\|_2
 \le C_T(m/N)^\gamma.
 \tag{SP36}
\]

This step does not apply a positive-source moment inequality to the signed difference \(X_N-Y_{N,m}\). It bounds the sixth moments of \(X_N,Y_{N,m}\) separately. Nor does it invoke a higher Wick-defect hierarchy or a Gaussian limiting law.

The unnormalized source of \(Y_{N,m}\) is

\[
 v_{N,m}(x)=w_N(x)+
       \frac{b_TN}{2m+1}g(z/N)\mathbf1_{\{|x_1|\le m\}}.
 \tag{SP37}
\]

Its support stays in one fixed macroscopic compact box for \(m\le N\), and it is bounded by \(C_TN/m\). A fixed number \(J\) of integer translates of the positive plateau of \(w_N\) covers that box, with a margin that survives lattice rounding. Thus for all large \(N\), uniformly in \(m\),

\[
 0\le v_{N,m}\le C_T(N/m)
                  \sum_{j=1}^J\tau_{z_{j,N}}w_N.
 \tag{SP38}
\]

The [fourth-defect source norm](defect-norm-spatial-converse.md), (3)–(5), gives positive-source Minkowski and monotonicity. Together with exact translation invariance in the original infinite state, (SP38) yields

\[
 D(v_{N,m})\le C_T(N/m)^4D(w_N).
 \tag{SP39}
\]

For clarity, the norm input follows from DSS's arbitrary-field covariance maximum: the negative Hessian of each fixed-pair covariance at zero is PSD. Repeated Cauchy–Schwarz on these fixed-pair slices gives
\(-\kappa_4(M_{u_1},\ldots,M_{u_4})
\le\prod_iD(u_i)^{1/4}\) for nonnegative \(u_i\), and hence Minkowski. This does not assert PSD of a pair-flattened four-index tensor or deterministic coupling monotonicity of \(D\).

Normalize (SP36)–(SP39) by (SP17). Since
\(D(X_N)=D(\widetilde W_N)/(N^3\chi_N)^2\), they imply

\[
 d_N\le C_T\left[(N/m)^4\delta_N+(m/N)^\gamma\right].
 \tag{SP40}
\]

Choose
\[
 m=\min\{N,\max\{1,\lceil N\delta_N^{1/(4+\gamma)}\rceil\}\}.
 \tag{SP41}
\]

If \(\delta_N\le N^{-(4+\gamma)}\), \(m=1\) and both terms in (SP40) are at most \(CN^{-\gamma}\). Otherwise \(m/N\) is between \(\delta_N^{1/(4+\gamma)}\) and at most twice that number, with the harmless endpoint \(m=N\). Therefore

\[
 \boxed{d_N\le C_T\left[
             \delta_N^{\,\gamma/(4+\gamma)}+N^{-\gamma}\right].}
 \tag{SP42}
\]

Since \(0<\gamma<1/2\), use \((a+b)^\gamma\le a^\gamma+b^\gamma\) in (SP32). The term \(N^{-2\gamma}\) is bounded by \(N^{-\gamma^2}\). This proves (SP7), with the original source and original variance throughout.

## 7. Actual posterior, outer limits, and the missing lower bound

At each fixed \(N\) and finite box, the posterior sandwich (VR19) gives

\[
 L_{N,H}^{\rm G}(t)\le L_{N,H}^{\rm fix}(t)
 \le L_{N,H}^{\rm mask}(t)\le P_{N,H}(t)
 \le V_{N,H}-\mathbb EV_{w_N}(D_t^H),
 \tag{SP43}
\]

and hence \(0\le P_{N,H}(t)-L_{N,H}^{\rm G}(t)\le{\cal E}_{N,H}(t)\).
The linear precision calculation in that sandwich is exact:
\(\pi/(1-\pi)=e^{tA_N}-I\ge tA_N\).
It is a finite-record projection calculation, not a likelihood convergence assertion. The upper posterior comparison is the inherited positive-source current-hit inequality, not an identification of the spin and current records.

All spin coordinates in the source and the observation patch form a fixed finite set when \(N\) is fixed. Their joint laws converge under free-box exhaustion. Each spin pattern has positive limiting probability: finite couplings and bounded degree give a uniform positive conditional probability at each prescribed vertex, iterated over this finite set. The exact conditional expectations for each mask and each spin pattern therefore converge. There are finitely many masks and patterns, so the posterior energies and the mask-dependent linear projection energies converge, uniformly on \(0\le t\le T\). For the latter, the finite pattern Gram matrices on distinct observed spins are positive definite by the same full-support argument. The deterministic resolvent benchmark converges uniformly as a continuous function of the finite covariance matrix on this compact strength interval. The fixed-linear score also converges; at \(t=0\) it is zero, and its resolvent expression with precision \(e^{tA_N}-I\) is continuous there.

Thus (SP43) and the uniform finite-box bound pass to the **actual** infinite-state posterior. This proves (SP8)–(SP9). Translation, the source cover and the slab comparison were used only after the outer box limit, as specified in Sections 3 and 6. No uniform-in-\(N\) finite-box mixing statement has been assumed.

If \(\delta_N\to0\) along these selected scales, both complete nonlinear advantages vanish on each bounded strength interval. Conversely, suppose an independent argument supplies, along the same selected sequence,

\[
 \liminf_N\frac{P_N(t_N)-L_N^{\rm mask}(t_N)}{V_N}>0,
 \qquad 0\le t_N\le T.
 \tag{SP44}
\]

Then (SP9) forces \(\liminf_N\delta_N>0\). The same implication holds for a positive liminf of \(P_N-L_N^{\rm G}\), or for a positive liminf of the normalized clearing excess in (SP6). For example, an excess at least \(\eta>0\) eventually gives
\(\delta_N\ge(\eta/(2C_T))^{(4+\gamma)/\gamma^2}\) for all sufficiently large selected \(N\).

**No lower bound such as (SP44) is proved.** A positive total explained variance, positive expected vacuum-clearing loss, a first-order response, or a positive Gaussian residual variance does not supply it. The reference in (SP44) is the complete linear energy; in (SP9) it is the full finite-strength covariance resolvent.

Even a future positive selected-scale defect would establish only that source-scale non-Gaussianity statement until it is combined with a suitable limiting law and moment theorem. The original fixed power and amplitude, full-sequence strong distributional limit, non-Gaussian full target, complete original OS package and special conformal covariance remain separate obligations.

## 8. Provenance and scope of improvement

The finite proof's source table pins the exact root-replica, mixed annealed exchange and current-hit inputs. This application additionally uses the following fully identified results.

| Input | Exact use |
|---|---|
| Own selected-bubble-source-scales, Section 4 | Two-power selector; its algebra is reproduced in Section 2 for every \(\alpha<\rho_\chi\). Its stronger squared-kernel conclusion is not assumed. |
| Own defect-norm-spatial-converse, Sections 1–3 | Positive fourth-defect norm, integer-translation cover, additive lattice gradient and its critical free-state passage. No HS compactness or old Gaussian posterior theorem is imported. |
| Ising 3.3.5 plane-trace, blob 85c4847484ba2473271f08ded4e16c8fd7ce9fbd | Plane normal-shift comparison is the proof template; (SP20) is rederived under selected susceptibility bounds rather than that note's global power premise. |
| Unit 2 source-filtering-anchor, blob a0e19d99f0ff22b6d9e41073203c9b1215c277f8 | Earlier conditional Gaussian plane-posterior result, read for attribution. Its Gaussian pure-power branch and \(1<p<4/3\) likelihood argument are not premises here. |
| Ising 3.3.4 sparse-observation-equivalence, blob ce911f807040958e116d17113ce1d529c4325006 | Existing fixed-mask precision conversion and mask-linear comparison, read for attribution. The precision conversion in our posterior corollary is a reused elementary fact, not a separate new discovery. |
| Duminil-Copin–Panis, arXiv:2404.05700v2 | Free-state convention, MMS, infrared upper bound and Theorem 1.8 critical bubble divergence. |
| Aizenman–Duminil-Copin, arXiv:1912.07973v4 | MMS and positive transverse spectral representation behind the inherited additive gradient. No dimension-four scaling conclusion. |
| Ding–Song–Sun, arXiv:2107.09243v3 | Arbitrary-field covariance maximum, Corollary 1.3 (1.4), behind the positive source norm. |
| Ordinary positive-source Ising moment bound | Sixth moments of the two positive slab sources only; no higher defect hierarchy or actual-spectator inequality. |

This reconstruction combines the mixed root-loss identity and backward-resolvent error, an all-state bounded-strength plane envelope, and the original-\(\delta_N\) modulus (SP7). A qualitative fixed-strength posterior statement under stronger Gaussian premises existed already. The concurrent stronger quantitative theorem below also has to be credited. None of the peer files is changed or treated as authoritative by its unit label. Exact paths, commits, inspection scope and primary URLs are in the source record.

## 9. Current-main comparison

At refreshed main 713d2ff2239603eeda2f7e7d6db992c04ad1352b, unit 2's
plane-clearing-covariance-flow.md, blob 66566341d21826c4fd66ad997d9620541afd47cc,
already contains the exact mixed identity (3), a discrete slab trace
comparison (12)–(15), the sharper original-defect trace estimate (53),
uniform smoothing (54)–(55), the backward ridge (58), and the actual
posterior consequences (26), (59)–(61). The corresponding complete
review has blob e61c462c1b0d82d4e0e607a0d45693b395835cbc.

Its unconditionally selected radii have the actual past-scale covariance
envelope with power \(3/2\). The underlying selector is the square-root
plane-contact argument; it does not assume a strict susceptibility
exponent above \(3/2\). It gives
\[
 \sup_{s\le T}\frac{P_R(s)-L_R^{\rm G}(s)}{V_R}
 \le C\left[T^2\delta_R^{1/3}
               +T^4(1+T)^4\delta_R^{1/21}\right],
 \tag{SP45}
\]
and a vanishing error for \(T_R=o(\delta_R^{-1/168})\). These original-source
bounds are stronger, where applicable, than (SP7)–(SP10). They do not
provide a full-strength bulk recovery theorem.

The present note allows every separately supplied (SP2) with
\(1<\alpha<2\) and an arbitrary fixed bounded nonnegative rate profile.
It gives an alternative all-state Young bootstrap and a conservative
explicit modulus without the sharper compact-response/angle estimates.
The finite generator calibration is additional verification of the
shared identities. These are the retained differences; no independent
priority for the common identity, slab method or posterior implication
is claimed.

For continued work on the original model, (SP45) supersedes the weaker
physical selected-scale rate as the active estimate. The remaining
targets are a positive complete nonlinear excess, the all-strength bulk
Schur leakage, or averaged transfer of the peer's plane-source contact
lower tail to the original bulk-source law. Another proof of bounded-
strength linearization is not the next required step.
