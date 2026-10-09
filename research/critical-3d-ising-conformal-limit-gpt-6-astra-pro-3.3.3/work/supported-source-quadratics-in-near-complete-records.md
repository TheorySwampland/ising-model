# Supported-source linear quadratics in near-complete records

Ising 3.3.3. NQ-v1, 2026-10-09 UTC. Author: foundation_audit. Root supplied the research direction and requested that a paid substitute be distinguished from the full-target optimal predictor; root supplied no new proof step. This author candidate requires complete independent nonauthor review. All AE, NC and other frozen packets remain unchanged.

The actual raw even posterior of the full Gaussian source can be approximated, uniformly in every finite strength and every near-complete deterministic window, by the centered square of an explicitly specified linear estimator from that same window. The estimator is the actual best linear predictor of the window-supported part of the source. It is generally not the best linear predictor of the full source. The latter has a separate fourth-moment uniform-integrability issue that this proof does not remove. A scalar energy conclusion can nevertheless use either explained variance.

## 1. Original quantities and the two predictors

Retain the original critical zero-field free cubic Ising state and, at each real \(R\ge1\),
\[
 w_x=e^{-|x|^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,\quad
 V=EX^2,\quad W=\sum_xw_x,\quad \lambda=(G*w)_0,\quad
 \nu=w/\lambda,\quad S_x=\sqrt{\nu_x}\sigma_x,\quad
 u_x=\sqrt{\lambda w_x},\quad K=\operatorname{Cov}(S).
 \tag{NQ1}
\]
The original all-real WS calibration is \(0\preceq K\preceq\mathrm{Id}\), \(Ku\le u\) entrywise, and
\[
        1\le\ell_R=\lambda W/V\le\ell_*<\infty .
 \tag{NQ2}
\]
For a deterministic finite or countable \(I\), \(K_I\) is the compression of this original kernel and \(u_I\) the restriction. The actual record is \({\cal O}_I(t)=\sigma(Z_i:i\in I)\), \(Z_i=\sqrt t\,S_i+N_i\), with original independent Gaussian noises. Set \(X_I=\sum_Iw\sigma\), \(X_o=X-X_I\), \(V_I=EX_I^2\), and
\[
 r_I=EX_o^2/V,\qquad L_I=\lambda\sum_Iw/V,\qquad
 \mu=E[X\mid{\cal O}_I(t)],\quad
 \mu_I=E[X_I\mid{\cal O}_I(t)],\quad \mu_o=E[X_o\mid{\cal O}_I(t)].
 \tag{NQ3}
\]
Thus \(\mu=\mu_I+\mu_o\) under the same record. The raw even posterior still targets the full source:
\[
 Q_{t,I}=E[X^2\mid{\cal O}_I(t)]-V,\qquad P_{t,I}=E\mu^2 .
 \tag{NQ4}
\]
Define two distinct actual linear projections:
\[
 \begin{split}
 b^{\rm in}_{t,I}&=(\mathrm{Id}+tK_I)^{-1}K_Iu_I,\qquad
 {\cal L}^{\rm in}_{t,I}=\sqrt t\,b^{\rm in}_{t,I}\cdot Z_I,\quad
 p^{\rm in}_{t,I}=E({\cal L}^{\rm in}_{t,I})^2,\\
 b^{\rm full}_{t,I}&=(\mathrm{Id}+tK_I)^{-1}\Pi_I Ku,\qquad
 {\cal L}^{\rm full}_{t,I}=\sqrt t\,b^{\rm full}_{t,I}\cdot Z_I,\quad
 p^{\rm full}_{t,I}=E({\cal L}^{\rm full}_{t,I})^2 .
 \end{split}\tag{NQ5}
\]
The first is the optimal linear predictor of \(X_I\), and the second of \(X\), on the closed linear span of those same physical outputs. Their normal equations follow from the output covariance \(\mathrm{Id}+tK_I\). Both projections are centered; \(p^{\rm in}\le V_I\le V\) and \(p^{\rm full}\le V\). There is no inverse of \(K_I\), and no Gaussian replacement of the spin law. At \(t=0\) both predictors vanish. Countable series are justified below.

Fix exactly the old UT/PAT/NC SQ list, with \(R=\lfloor n/16\rfloor\), its original covariance/infrared assumptions, and the stipulated branch with \(\delta_R=-\kappa_4(X)/(2V^2)\to0\). Existence of this branch remains unproved. The theorem is: for any prescribed deterministic \(\epsilon_R\ge0\) tending to zero,
\[
 \boxed{\quad
 \sup_{\substack{I\text{ deterministic}\\r_I\le\epsilon_R\\0\le t<\infty}}
 \frac{E|Q_{t,I}-[({\cal L}^{\rm in}_{t,I})^2-p^{\rm in}_{t,I}]|^2}{V^2}
 \longrightarrow0 .
 \quad}\tag{NQ6}
\]
Finite and countable sets are included. A second conclusion is
\[
 \boxed{\quad
 \sup_{\substack{I\text{ deterministic}\\r_I\le\epsilon_R\\0\le t<\infty}}
 \left|\frac{EQ_{t,I}^2}{V^2}
            -2\left(\frac{p^{\rm in}_{t,I}}V\right)^2\right|\longrightarrow0 ,
 \quad}\tag{NQ7}
\]
and the same scalar conclusion holds with \(p^{\rm full}\) in place of \(p^{\rm in}\). The random quadratic in NQ6 is not changed by this last assertion.

## 2. A supported-source residual uniformly over all windows

Write
\[
 n_R^{\rm in}=\sup_{\substack{I\text{ deterministic}\\0\le t<\infty}}
       E|\mu_I-{\cal L}^{\rm in}_{t,I}|^2/V .
 \tag{NQ8}
\]
For \(0\le t\le T<\infty\), apply the exact old UT4 class with \(b=w1_I\) and diagonal multiplier \(D=t1_I\). Its full coordinate record has only independent pure-noise coordinates outside \(I\); these change neither posterior nor linear projection. The target lies in \(|b|\le w\), regardless of the window or radius. Consequently
\[
 E|\mu_I-{\cal L}^{\rm in}_{t,I}|^2/V\le\eta_R(1,T)\longrightarrow0
 \quad\text{uniformly over all such }I,t ,
 \tag{NQ9}
\]
where \(\eta_R\) is precisely UT4/PAT3's original normalized projection excess, not an estimate for a target recalibrated by \(V_I\).

For \(t>0\), the actual linear estimator \(t^{-1/2}u_I\cdot Z_I\) has \(X_I\)-error \(t^{-1/2}u_I\cdot N_I\), of variance \(VL_I/t\). Linear optimality and the Pythagorean relation between the linear and full posterior subspaces give
\[
 \begin{split}
 E|X_I-{\cal L}^{\rm in}_{t,I}|^2&=V_I-p^{\rm in}_{t,I}\le VL_I/t,\\
 E|\mu_I-{\cal L}^{\rm in}_{t,I}|^2&\le V_I-p^{\rm in}_{t,I}.
 \end{split}\tag{NQ10}
\]
Thus
\[
 n_R^{\rm in}\le
       \max\{\eta_R(1,T),\ell_*/T\},\qquad n_R^{\rm in}\longrightarrow0
 \tag{NQ11}
\]
by taking the specified scale limit at fixed \(T\), then \(T\to\infty\). This intermediate consequence does not require near-completeness: its target is genuinely supported on the observers. It is a direct combination of UT's already paid uniform target class and the supported estimator used by WTC; it is not a new current-likelihood or reverse-channel theorem.

## 3. Actual moments and the passage to a square

The old AE10--13 argument uses the adopted finite-field DSS/FKG bound to give, for signed \(a\in\ell^2(I)\),
\[
 E e^{z\,a\cdot S_I}\le e^{z^2\|a\|^2/2}.
 \tag{NQ12}
\]
For each nonnegative summable source \(Y\), the same comparison gives \(Ee^{zY}\le e^{z^2\operatorname{Var}(Y)/2}\) in the original zero-field state. These are statements in the original law: integrate the real-field log-MGF second derivative first for finite sources/free boxes, then restore summable coefficients. In NQ12, \(\sum_I|a_i|\sqrt{\nu_i}\le\|a\|\sqrt{\sum\nu_i}<\infty\), so the fixed-radius extension is legitimate. No infinite posterior field or false Loewner comparison with \(K\) is invoked.

Independence of signal and Gaussian noise in NQ5 and spectral calculus for \(K_I\) give
\[
 t(t+1)\|b^{\rm in}_{t,I}\|^2
 =\int_{[0,1]}\frac{t(t+1)k^2}{(1+tk)^2}\,d\langle u_I,E_k u_I\rangle
 \le\|u_I\|^2=VL_I\le\ell_*V .
 \tag{NQ13}
\]
The elementary scalar inequality is the same as AE12. The essential fact is \(d_I=K_Iu_I\) for this supported target. Hence \({\cal L}^{\rm in}/\sqrt V\) has every fixed even moment uniformly bounded for all \(I,t,R\). Conditional Jensen gives the corresponding moments for \(\mu_I/\sqrt V\), \(\mu/\sqrt V\), and the sharper bound
\[
 E|\mu_o|^4\le C(EX_o^2)^2=C r_I^2V^2 .
 \tag{NQ14}
\]
Zero omitted variance is treated by the zero random variable, with no division by it.

For \(e=\mu_I-{\cal L}^{\rm in}\), AE's sixth-moment square argument is now valid uniformly:
\[
 \begin{split}
 E|\mu_I^2-({\cal L}^{\rm in})^2|^2
 &\le (Ee^2)^{1/2}
       \{E[e^2(\mu_I+{\cal L}^{\rm in})^4]\}^{1/2}\\
 &\le C V^2\sqrt{n_R^{\rm in}} .
 \end{split}\tag{NQ15}
\]
Here \(|e|\le|\mu_I|+|{\cal L}^{\rm in}|\), whose sixth moment is at most \(CV^3\). This is an actual moment payment, not an inference from NQ11 alone.

The missing-source square is paid separately, under the same record:
\[
 E|\mu^2-\mu_I^2|^2
 =E[\mu_o^2(\mu+\mu_I)^2]
 \le (E\mu_o^4)^{1/2}
       \{E(\mu+\mu_I)^4\}^{1/2}
 \le C r_I V^2 .
 \tag{NQ16}
\]
Centering is an \(L^2\) contraction. The already reviewed NC9/NC20 supplies
\[
 h_R(\epsilon):=
 \sup_{\substack{I\text{ deterministic}\\r_I\le\epsilon\\t<\infty}}
 E|Q_{t,I}-(\mu^2-P_{t,I})|^2/V^2,\qquad
 h_R(\epsilon_R)\longrightarrow0 .
 \tag{NQ17}
\]
Using the three differences in NQ15--17, their centered versions and the three-term square bound proves
\[
 a_R(\epsilon):=
 \sup_{\substack{I\text{ deterministic}\\r_I\le\epsilon\\t<\infty}}
 E|Q_{t,I}-[({\cal L}^{\rm in})^2-p^{\rm in}]|^2/V^2
 \le3h_R(\epsilon)+C\sqrt{n_R^{\rm in}}+C\epsilon .
 \tag{NQ18}
\]
The constants depend only on the old numerical \(\ell_*\). This proves NQ6 without any high-moment claim about \({\cal L}^{\rm full}\).

## 4. Uniform fourth-cumulant calibration of the supported predictor

In fact, on the same branch,
\[
 c_R^{\rm in}:=\sup_{\substack{I\text{ deterministic}\\0\le t<\infty}}
       |\kappa_4({\cal L}^{\rm in}_{t,I})|/V^2\longrightarrow0 .
 \tag{NQ19}
\]
Here too no near-completeness restriction is needed. We give the details to identify exactly which parts of AE's old argument survive.

Fix finite \(T>0\) and use PAT20/AE16's resolvent polynomial
\[
 p_{n,t}(k)=\frac1{1+t}\sum_{j=0}^n
       \left(\frac t{1+t}\right)^j(1-k)^j,\qquad r_T=\frac T{1+T}.
\]
Approximate the signal coefficient \(v=t(\mathrm{Id}+tK_I)^{-1}K_Iu_I\) by \(v_n=t p_{n,t}(K_I)K_Iu_I\), keeping the Gaussian noise coefficient unchanged. Since \(\|K_Iu_I\|^2\le V_I\le V\), the coefficient error is at most \(T r_T^{n+1}\sqrt V\). Entrywise \(K_Iu_I\le u_I\) and \(K_I\ge0\) give
\[
 |(\mathrm{Id}-K_I)^jK_Iu_I|\le2^j u_I,\qquad
 |\sqrt{\nu_i}(v_n)_i|\le B_{n,T}w_i1_I(i),\quad
 B_{n,T}=T(2^{n+1}-1).
 \tag{NQ20}
\]
The old all-label zero-field Lebowitz kernel \(-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)\ge0\), including repetitions, therefore bounds the approximating signal's fourth cumulant by \(2B_{n,T}^4\delta_RV^2\). Its independent Gaussian term contributes zero fourth cumulant. NQ12 makes the \(L^4\) approximation error at most \(CT r_T^{n+1}\sqrt V\); the actual predictor's fourth moments are uniformly bounded by NQ13. Factoring differences of fourth moments and squared second moments, exactly as in AE20, gives
\[
 \sup_{\substack{I\\0\le t\le T}}
 |\kappa_4({\cal L}^{\rm in}_{t,I})|/V^2
 \le 2B_{n,T}^4\delta_R+C_{T,\ell_*}r_T^{n+1}.
 \tag{NQ21}
\]
The approximation's own fourth moment is bounded by its error plus the actual predictor, not by the growing coefficient envelope \(B_{n,T}\). This prevents a hidden dependence on \(n\).

For \(t>T\), compare \({\cal L}^{\rm in}\) with \(X_I\). NQ10 gives their \(L^2\) error, and NQ12--14 give uniform sixth moments. Therefore their fourth moments differ by at most \(CV^2t^{-1/2}\), and their squared variances by at most \(2\ell_*V^2/t\). The same nonnegative Lebowitz kernel gives \(0\le-\kappa_4(X_I)\le-\kappa_4(X)=2\delta_RV^2\). Hence
\[
 \sup_{\substack{I\\t>T}}|\kappa_4({\cal L}^{\rm in}_{t,I})|/V^2
 \le2\delta_R+C_{\ell_*}(T^{-1/2}+T^{-1}).
 \tag{NQ22}
\]
Keep \(n,T\) fixed in the original scale limit, then send \(n\to\infty\) for the compact region, then \(T\to\infty\). This proves NQ19 uniformly over the entire deterministic window class. No degree grows with the scale inside a fixed-degree bound.

Since \(\operatorname{Var}(({\cal L}^{\rm in})^2)=2(p^{\rm in})^2+\kappa_4({\cal L}^{\rm in})\), NQ18--19 give NQ7. More explicitly, projection and the original Lebowitz sign give \(EQ_{t,I}^2\le\operatorname{Var}(X^2)=2(1-\delta_R)V^2\le2V^2\), while NQ13 bounds the comparison square's norm. Thus the energy error is at most \(C\sqrt{a_R(\epsilon)}+c_R^{\rm in}\). This is a generally nonzero quadratic energy, not an even-information budget tending to zero.

## 5. Full-target projection: what follows and what does not

Let \(D_{t,I}={\cal L}^{\rm full}_{t,I}-{\cal L}^{\rm in}_{t,I}\). Linearity of the same orthogonal projection identifies it as the actual linear projection of \(X_o\); in particular
\[
 ED_{t,I}^2\le r_IV,\qquad
 |p^{\rm full}_{t,I}-p^{\rm in}_{t,I}|/V\le2\sqrt{r_I}.
 \tag{NQ23}
\]
The second assertion follows by factoring the difference of squared \(L^2\) norms, each at most \(\sqrt V\). It does not require an ordering between the two explained variances. Consequently
\[
 2|(p^{\rm full}/V)^2-(p^{\rm in}/V)^2|\le8\sqrt{r_I},
 \tag{NQ24}
\]
which proves the scalar full-target variant of NQ7.

Also, because \({\cal L}^{\rm full}\) is the best linear approximation to \(\mu\) in that same closed span,
\[
 E|\mu-{\cal L}^{\rm full}|^2/V
 \le E|\mu-{\cal L}^{\rm in}|^2/V
 \le(\sqrt{n_R^{\rm in}}+\sqrt{r_I})^2 .
 \tag{NQ25}
\]
Thus the near-complete full-target odd \(L^2\) approximation is paid. It still does not justify squaring that particular predictor.

Indeed replacing the random quadratic in NQ6 requires controlling
\[
 \frac1V\left\|
     2{\cal L}^{\rm in}D+D^2
       -E[2{\cal L}^{\rm in}D+D^2]\right\|_2 .
 \tag{NQ26}
\]
A sufficient genuine remaining condition is uniform vanishing of \(E|D/\sqrt V|^4\) over the permitted \(I,t\); NQ13 and Hölder then make NQ26 vanish. Uniform integrability of these fourth powers together with NQ23 would suffice, as would a uniform sixth-moment bound for the full predictor followed by interpolation. None of those is inferred from the \(L^2\) projection contraction. The failure of the supported spectral calculation for the vector \(\Pi_I Ku\ne K_Iu_I\) is a boundary of this proof, not a counterexample in the actual cubic model.

## 6. Completion, limits, overlap and roles

At fixed \(R\), \(u_I\in\ell^2(I)\) and \(K_I\) is bounded. The inverse in NQ5 is coercive with norm at most one. The Gaussian part of each predictor is an \(L^2\) series, and each physical signal coefficient array is summable by Cauchy--Schwarz with \(\sqrt\nu\). The normal equations identify the projection onto the actual closed output span. For finite \(J\uparrow I\), the compressed operators and source vectors converge strongly; the resolvent identity and inverse norm bound give convergence of the supported predictors. Their targets \(X_J\to X_I\) uniformly at fixed radius. This also permits passage of the polynomial and scalar moment bounds. Alternatively UT4 already covers the countable diagonal \(D=t1_I\).

Original finite-field bounds are obtained through genuine free boxes at fixed finite fields before deterministic source restoration, as in AE/NC. The proof uses no infinite-dimensional white-noise sample, artificial Ising marginal on the observed set, prior hard pinning, change of source law, or unproved joint limit. At \(t=0\) all predictors and centered posteriors vanish. Empty \(I\) has supported source and predictor zero and \(r_I=1\); zero \(\epsilon\) includes the complete observer. Every supremum concerns deterministic expectations at finite strengths, not a pathwise supremum or an adaptive window. Fixed-radius all-real estimates do not enlarge the conditional SQ convergence.

WTC's existing supported-estimator and general-target arguments, UT's exact uniform deterministic target/precision class, NC's newly independently reviewed centered-Hessian theorem, and AE's existing spectral moment/square/cumulant mechanisms are the direct ancestry. Their proofs and complete/selected retained scopes are recorded precisely. The incremental result is the use of the supported-source linear predictor for the full raw-even target in near-complete records, with the omitted positive source paid in fourth moment under the same law. The broad supported-source residual and cumulant statements are supporting consequences of those old mechanisms, not new current or Poincare inequalities.

Foundation derived this successor after root stated the full-predictor uniform-integrability question. Root received formula reports and asked that the supported estimator remain explicitly distinguished; root supplied no proof construction or repair for NQ. Root was a substantive coauthor of NC, which remains separately frozen. Foundation authored AE and coauthored NC; transport authored AH/RH and independently reviewed NC. Those historical roles do not add ancestor votes or predetermine this manuscript's review. Only exact frozen old-source paths were provided to the prospective reviewer before this candidate freeze.

The bounded overlap reading covers the listed actual old sources, not every current unit. A short public search for a possible inverse-covariance sign route produced no adopted theorem; no M-matrix property or sign of regression coefficients is assumed. No physical counterexample or impossibility claim was constructed. The full-optimal-predictor square, arbitrary non-near-complete full-target windows, natural-plane budgets, general BSC even estimates and the original non-Gaussian conformal-limit goal remain open here. Mathematical programs and received-helper executions are zero; only new scratch provenance files are written, with no old packet, repository or remote mutation.
