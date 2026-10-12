# Physical allocation cost and Gaussian query occupation

Ising 3.3.4. AGO-v2 author candidate, 2026-10-12 UTC. Proof formation: /root/explore_occupation developed the allocation-cost cancellation, original occupation transfer, first-moment bounds, fine-eligibility cutoff and final Cauchy--Schwarz refinement. Root assigned the direction, supplied source navigation and stopping/truncation scope checks, and subsequently proposed using the existing first-current attachment support to pay the entire low-cost attachment and combine it with the local high-cost bound. This latter composition is joint proof formation. Neither participant is an independent reviewer. The exact earlier pre-support candidate is preserved separately; its supersession is author development, not a review repair. No independent review or adoption is claimed. All pre-existing repository objects remain unchanged. The original non-Gaussian conformal-limit problem is OPEN.

The new result pays an original allocation cost at the natural Gaussian clock scale. For the actual attachment allocation \(\mathfrak a_\lambda=m_\lambda\omega_\lambda/\varpi_\lambda\), each of the three physical fees satisfies
\[
 \mathcal X\!\left(w_R(z_k)\mathfrak a_k\right)
 \le 12c_R\lambda_R\le36\lambda_R,\qquad X=C,K,E.
\]
The actual CCL occupation with the same query-origin weight has that bound as well. This is an original-source, all-real-\(R\) first moment, with no likelihood-cap factor. On the same completed sample, a positive attachment witness gives an original root-to-target-ball path. That support fact and the first moment yield the entire spatially restricted attachment bound
\[
 \mathcal C(F)\le
 \sqrt{12c_R\lambda_Re^{s^2/2}\,
 E_P[Z_{0,R}\mathbf1_{\{K\cap B_L\ne\varnothing\}}]}
 \quad\text{if }0\le F_k\le\mathbf1_{\{|z_k|_2\le sR\}}.
\]
This bound requires no protected-cell eligibility. Spatial coverage and its vanishing scale balance remain unproved. A separate general conditional-hit estimate preserves the earlier fine-cell route for observation sets that need not be the attachment target.

## 1. Exact original objects and adopted interfaces

Fix the actual critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\), with unit coupling and a real \(R\ge1\). Retain
\[
 w_z=e^{-|z|_2^2/(2R^2)},\quad
 X_R=\sum_z w_z\sigma_z,\quad
 V_R=EX_R^2,\quad F_R(z)=E(X_R\sigma_z),\quad
 \lambda_R=F_R(0),\quad c_R=EX_R^4/V_R^2=3-2\delta_R.
 \tag{AGO1}
\]
The original Gaussian convolution contract gives \(0\le F_R(z)\le\lambda_R\), and \(1\le c_R\le3\). No unknown critical exponent is assigned a value.

The original full probability \(P=P_R^{\rm full}\) draws generating ordered marks with \(w_aw_bG_0(a,b)/V_R\), independent currents of sources \((a\triangle b,\varnothing)\), and an independent ordered target pair with the same pair prior. Keep all four physical slots, including repetitions. Keep the unchanged nominal two-color NS policy, its common pre-separation stop \(T\), CR observation \(\nu\le T\), ordinary \(P\)-completion, initial event \(\mathcal A\), cap \(\Lambda>1\), and existing retained and Far masks. Let \(z_k\) be the original vertex at which query \(k\) originates.

The other probability used below is precisely the proper four-source law
\[
 Q_R(a,b,x,y)=\frac{w_aw_bw_xw_y\,g_0(a\triangle b\triangle x\triangle y)}
                   {c_RV_R^2},\qquad
 (n_1,n_2)\mid(a,b,x,y)\sim
 P_G^{a\triangle b\triangle x\triangle y,\varnothing}.
 \tag{AGO2}
\]
It runs the same nominal initial-source rule \((a\triangle b,\varnothing)\) up to the same common stop. It is not the pair-pair original law and not a separation-conditioned probability with a similarly named letter. No future \(P\)-completion is assigned the \(Q_R\) law.

Use the exact AEV2–6 and CCL8–13 symbols at a supported positive heavy-fee index \(\lambda\in\mathscr I_+\). In particular the heavy first answer is \(\eta\), \(0\le m_\lambda\le1\), \(0\le\omega_\lambda\le1\), \(0\le r_\lambda<1\), and
\[
 \begin{gathered}
 h_\lambda=L_kq_{1-\eta}(1-r_\lambda),\\
 h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1}),\qquad
 h_k^+=\mathbf1_{\{\lambda_k\in\mathscr I_+\}}h_k,\\
 0\le\sum_kh_k^+\le\sum_kh_k
       \le Z_{0,R}:=\mathbf1_{\mathcal A}\min\{\xi,\Lambda\}.
 \end{gathered}
 \tag{AGO3}
\]
On a supported actual heavy answer \(h_k^+=h_\lambda\); on the opposite answer it is zero. Excluded fee nodes have \(h_k^+=0\) but may have positive original \(h_k\). Every divided term below is defined as zero off its supported positive domain before division.

The coarse information \(\mathcal G_\lambda^{2,q1}\) contains the full actual second current and every queried first-current count, including the current edge, but not the unread first current. The exact completion has independent unread first factor \(\alpha_\lambda=P_D^A\), and the other factor retains the actual second-answer mixture, its true source, and all queried magnitudes. With the unchanged test probability \(\mathfrak t_\lambda(n_1)\), the AEV fee densities are
\[
 d_C=\omega\mathfrak t/\varpi,\quad
 d_K=c_\lambda\mathfrak t/\varpi,\quad
 d_E=\mathbf1_{\{c_\lambda>1/2\}}(\omega d_K-1)_+,\quad
 \bar d_X=E_{\alpha_\lambda}d_X\le1,\quad d_E\le d_C.
 \tag{AGO4}
\]
Here \(c_\lambda\) is AEV's connection-allocation coefficient, distinct from the scalar \(c_R\). None of the unaveraged \(d_X\) is asserted bounded by one. For every bounded nonnegative coarse-measurable \(\phi_\lambda\), AEV6, by rescaling if its bound exceeds one, gives
\[
 \mathcal X(b\phi)
 =E_P\sum_k h_k^+m_kb_k\bar d_{X,k}\phi_k,\qquad
 0\le b_k\le1\text{ original predictable}.
 \tag{AGO5}
\]
Each unweighted fee is at most \(J_{0,R}^{\rm FJA}=\sum_\lambda\mathcal W_\lambda|\mathfrak d_\lambda|\le3\). Its coefficient still contains all four Gaussian weights, \(G_0(x,y)\), \(s_2/s'\), \(t^{n_k+1}\zeta^2\), and \(L_km_k\). AGO5 is the adopted exact restoration of that coefficient, not its deletion.

Finally LC3–4 supplies the proper stopped density
\[
 \mathcal R_k=\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
                   {G_0(x,y)g_{H_k}(S_{1,k})},\qquad
 \frac{d(c_RQ_R)^T}{dP_R^T}=\mathcal R_T,\qquad
 L_k\le\mathbf1_{\mathcal A}\mathcal R_{k\wedge\nu}.
 \tag{AGO6}
\]
Only \(k<\nu\) is used when comparing \(L_k\) with \(\mathcal R_k\). The corrected stopped-index convention of LC-v2 and the supported-loss correction of AEV-v2 are retained. We do not reuse their historical v1 formulations.

## 2. The actual allocation cost and its occupation

Define the nonnegative predictable allocation cost
\[
 \mathfrak a_\lambda=\frac{m_\lambda\omega_\lambda}{\varpi_\lambda},
 \qquad
 \rho_\lambda=\frac{(1-r_\lambda)\omega_\lambda}{\varpi_\lambda}\in[0,1].
 \tag{AGO7}
\]
CCL's allocation contract supplies the interval for \(\rho\). At \(\varpi=0\) both terms are zero by its established null convention. On the positive domain,
\[
 \mathfrak a_\lambda\le\frac{m_\lambda}{1-r_\lambda},\qquad
 h_k^+\mathfrak a_k
 =\mathbf1_{\mathscr I_+}\mathbf1_{\{\eta_{1,k}=\eta_k\}}
      L_kq_{1-\eta_k}m_k\rho_k .
 \tag{AGO8}
\]
The right side is at most the alive density \(L_k\) on that actual supported heavy answer. The cost is not assumed bounded, and no inverse-hit factor has disappeared from its definition.

Let \(f:\mathbb Z^3\to[0,\infty)\) be deterministic. Define the extended nonnegative occupation
\[
 \mathscr O_R(f)=E_P\sum_{k<\nu}h_k^+\mathfrak a_kf(z_k).
 \tag{AGO9}
\]
This quantity may a priori be infinite. Every full-sample restriction \(0\le B_k\le1\), including CCL's finer exterior eligibility, can be inserted inside the sum and only decrease it. For CCL's actual \(\Omega_R\), the exact identity is
\[
 \Omega_R(f)
 =\sum_{k<\nu}h_k^+\mathfrak a_k\,b_k^{\rm pre}
                  f(z_k)\mathbf1_{\mathscr E_k};
 \qquad \Omega_R(1)=\Omega_R\text{ of CCL14}.
 \tag{AGO10}
\]
Indeed its coefficient \(1_{\rm heavy}L_km_kq_{\rm op}\rho_k\) is exactly AGO8. This is a pathwise identity on the original completed \(P\) sample. The event \(\mathscr E_k\) is not declared predictable.

For an unbounded nonnegative fee score, use the monotone extension of AEV's finite measure. Applying AGO5 to
\(\phi_k^{(n)}=\min\{n,f(z_k)\mathfrak a_k\}\), then increasing \(n\), gives
\[
 \mathcal X\bigl(b\,f(z_k)\mathfrak a_k\bigr)
 =E_P\sum_kh_k^+m_kb_k\bar d_{X,k}f(z_k)\mathfrak a_k
 \le\mathscr O_R(f),\qquad X=C,K,E.
 \tag{AGO11}
\]
Each equality at finite \(n\) uses only coarse data. Both sides increase, so Tonelli and monotone convergence apply before finiteness is proved. A further arbitrary completed restriction in \([0,1]\) may be removed by positivity before this argument. No connected-versus-attachment ordinary correction is used for this unbounded score.

## 3. A predictable transfer and the natural Gaussian first moment

At a fixed live pre-answer prefix, every coefficient in AGO8 is fixed, except its actual first-answer indicator. Therefore
\[
 E_P[h_k^+\mathfrak a_k f(z_k)\mid\mathcal F_k^T]
 =\mathbf1_{\{k<\nu\}}\mathbf1_{\mathscr I_+}
   L_kp_{\eta_k}q_{1-\eta_k}m_k\rho_k f(z_k)
 \le\mathbf1_{\{k<\nu\}}L_k f(z_k).
 \tag{AGO12}
\]
The actual second-answer probabilities sum to one; its current is not replaced. Forced or excluded branches contribute zero on the left. The actual heavy probability \(p_\eta\) belongs to \(P\); it was integrated before the subsequent density transfer.

Use AGO6 on the predictable right side, first with bounded horizons and bounded \(f\). It gives
\[
 \begin{split}
 \mathscr O_R(f)
 &\le E_P\sum_{k<\nu}L_k f(z_k)
 \le E_P\sum_{k<\nu}\mathcal R_k f(z_k)\\
 &=c_RE_{Q_R}\sum_{k<\nu}f(z_k)
 \le c_RE_{Q_R}\sum_{k<T}f(z_k).
 \end{split}
 \tag{AGO13}
\]
Nonnegative horizon and \(f\)-truncation limits then establish the extended inequality as written. We changed measure only for a function of the current pre-answer stopped prefix. Any fine eligibility, auxiliary future score, or full \(P\)-current restriction was discarded before this change of measure. The original \(P\)- and \(Q_R\)-complete root components are never identified.

The adopted OQ4 and OQ6–10 establish the following bounds for exactly this proper law and nominal policy, with \(\Delta=6\):
\[
 \begin{gathered}
 E_{Q_R}\!\left[\sum_{k<T}w_R(z_k)\mid x,y\right]\le2\Delta\lambda_R,\\
 E_{Q_R}\sum_{k<T}f(z_k)
       \le\frac{6\Delta}{c_RV_R}\sum_zf(z)F_R(z)^2 .
 \end{gathered}
 \tag{AGO14}
\]
The first retains the true target-conditioned denominator
\(D_{xy}=E(X_R^2\sigma_x\sigma_y)\). The second uses the proper four-source sum and its three-part first-root pairing upper bound. The old proofs include nonnegative finite witnesses and the fixed-\(R\) full-source passage; no whole-component convergence from bare local TV is added here.

Combining AGO9–14 proves the two original-cost bounds:
\[
 \boxed{\begin{aligned}
 \mathscr O_R(w_R)&\le2\Delta c_R\lambda_R\le36\lambda_R,\\
 \mathcal X\bigl(b\,w_R(z_k)\mathfrak a_k\bigr)
 &\le2\Delta c_R\lambda_R,\qquad X=C,K,E,\\
 E_P\Omega_R(w_R)&\le2\Delta c_R\lambda_R .
 \end{aligned}}
 \tag{AGO15}
\]
These are three separate fee bounds, not a bound for their sum with the same constant. They hold for every real \(R\ge1\), for the existing original cap and stop, without H, IP-H, a Binder-collapse family, an initial \(L^p\) estimate, or a finite unweighted mean lifetime. The coefficient contains no factor \(\Lambda\).

The more spatially resolved consequence is
\[
 \boxed{\quad
 \mathscr O_R(f),\
 \mathcal X(b\,f(z_k)\mathfrak a_k),\
 E_P\Omega_R(f)
 \ \le\ \frac{6\Delta}{V_R}\sum_zf(z)F_R(z)^2 .
 \quad}
 \tag{AGO16}
\]
Thus at a single deterministic site the upper mass is at most
\(6\Delta\lambda_R^2/V_R\le48\Delta\delta_R\), using the already adopted \(q_*\le8\delta_R\). Summing this estimate over all sites is not asserted finite. The Gaussian factor in AGO15 cannot be dropped on the full lattice.

There is also a target-dependent version which preserves the correct marginal. For every nonnegative function \(B(x,y)\), the same proof, retaining \(B\) until OQ8, gives
\[
 \mathcal X\bigl(b\,w_R(z_k)\mathfrak a_k B(x,y)\bigr),\
 E_P\sum_kh_k^+\mathfrak a_kw_R(z_k)B(x,y)B_k
 \le2\Delta c_R\lambda_RE_{q_R^{\rm tar}}B,\qquad0\le B_k\le1,
 \tag{AGO17}
\]
where \(q_R^{\rm tar}(x,y)=w_xw_yD_{xy}/(c_RV_R^2)\). This target marginal is not replaced by the original pair prior \(\pi_R\). Infinity is permitted when the displayed target expectation diverges.

## 4. The high-cost tail and bounded-cost CCL occupation

Markov's inequality on each original fee measure, using AGO15, gives for \(H>0\)
\[
 \boxed{\quad
 \mathcal X\{\mathfrak a_kw_R(z_k)>H\}
 \le\min\{J_{0,R}^{\rm FJA},\,2\Delta c_R\lambda_R/H\},
 \qquad X=C,K,E .
 \quad}
 \tag{AGO18}
\]
A predictable mask or additional completed restriction may be inserted on the left and then dropped. This is a fee tail of the weighted predictable cost, not a probability statement for a new sampling law.

For comparison, clipping \(\mathfrak a\) itself at \(H\) yields the actual pathwise CCL fact
\[
 0\le\Omega_R^{\le H}(1)
 :=\sum_kh_k^+\mathfrak a_k b_k^{\rm pre}
                 \mathbf1_{\mathscr E_k}\mathbf1_{\{\mathfrak a_k\le H\}}
 \le H Z_{0,R}.
 \tag{AGO19}
\]
No such bound with fixed \(H\) is claimed for the untruncated \(\Omega_R\). In particular the proved first moment of \(\Omega_R(w_R)\) gives neither an \(L^q(P)\), \(q>1\), norm for \(\Omega_R(1)\) nor a norm for a normalized completed law.

If the current query origin satisfies \(|z_k|_2\le sR\), then \(w_R(z_k)\ge e^{-s^2/2}\), and AGO18 implies
\[
 \mathcal X\{\mathfrak a_k>H,\ |z_k|_2\le sR\}
 \le \frac{2\Delta c_R\lambda_Re^{s^2/2}}H .
 \tag{AGO20}
\]
For a deterministic finite set \(D\), AGO16 gives the alternative bound
\[
 \mathcal X\{\mathfrak a_k>H,\ z_k\in D\}
 \le\frac{6\Delta}{HV_R}\sum_{z\in D}F_R(z)^2 .
 \tag{AGO21}
\]
Neither formula asserts that the actual exploration remains in its specified spatial region.


## 5. Original attachment support and the entire low-cost fee

Write \(B_L=Q_L(x)\cup Q_L(y)\), where \(Q_L\) is the original integer target cube, \(L\ge0\). On the actual complete \(P\) sample define
\[
 \mathsf H_L=\{K\cap B_L\ne\varnothing\},\qquad
 M_L=E_P[Z_{0,R}\mathbf1_{\mathsf H_L}],
 \quad K=K_a\cup K_b.
 \tag{AGO22}
\]
The repeated generating pair has no nominal query. For a supported distinct generating pair, the adopted ordinary two-source law joins the two roots, so this union also equals either root component. These are actual complete positive-support components, containing every positive even as well as odd count. They are not the auxiliary test union.

**Support lemma.** At every actual supported heavy completion, with the established null conventions,
\[
 \boxed{\quad
  0\le\mathfrak t_k(n_1|D_k)
  \le\mathbf1_{\mathsf H_L}
  \le\mathbf1_{\mathsf{Bad}_L},
  \qquad
  \mathsf{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\}.
 \quad}
 \tag{AGO23}
\]
Here and below inequalities between full-sample quantities hold outside the common null set for the countable legal histories and ordered marks.

To check the support without confusing pre- and post-sources, let \(O_k\) contain old queried edges whose actual parity answer was odd in at least one color. OQ's original NS induction roots every nontrivial component of \(O_k\) at \(a\) or \(b\), and every queried origin lies in that rooted graph with its root singletons. The old first source is exactly
\(S_{1,k}=a\triangle b\triangle\partial\eta_{1,F_k}\).
Consequently every vertex of \(S_{1,k}\) belongs to the old rooted genealogy: a non-root source must touch an old queried odd first-color edge. No arbitrary unread vacuum vertex is admitted as a new source.

Let the current heavy first answer be \(\eta\), and \(e_k=\{u,v\}\), with one endpoint the original query origin. Its actual post-source is
\(A=S_{1,k}\triangle\eta\{u,v\}\).
If \(\eta=0\), then \(A=S_{1,k}\). If \(\eta=1\), the restored actual first-current multiplicity of \(e_k\) is odd and strictly positive, so both endpoints attach to the old rooted query origin through this same known edge. In either case every vertex of \(A\) is root-connected in
\[
 J_k^{2,q1}
 =\operatorname{supp}_+(N_2)
     \cup\operatorname{supp}_+(N_1|_{F_k\cup\{e_k\}})
 \subset\operatorname{supp}_+(N_1+N_2).
\]
This argument holds separately for either simultaneous actual second answer and all its queried magnitudes. It does not require the newly created endpoint to have belonged to the pre-answer genealogy.

P57's exact definition is
\(\mathfrak t_k(n_1)=P_D^C(\mathcal B^+\cap T_L\mid n_1)\).
The test union \(U_{\rm aux}\) is formed using sources \((A,C)\), but \(T_L\) requires a finite path using only this same physical remaining first current, inside \(U_{\rm aux}\), from \(A\cap U_{\rm aux}\) to \(B_L\). If the original completion is outside \(\mathsf H_L\), no first-current path from any \(A\)-vertex to \(B_L\) can exist, because the preceding known path would join it to an original root. Thus every test filling has \(T_L=0\), and \(\mathfrak t=0\). Empty \(A\) also gives zero. This proves AGO23 by \(0\le\mathfrak t\le1\).

No auxiliary \(C\) is substituted for the actual second source, and \(U_{\rm aux}\) is not identified with \(K\). P57 already records the stronger old-source persistence consequence at LF405, with its inherited finite-component source-parity justification. The proof just given uses the direct post-source path definition and original query genealogy; it does not assert that stronger old-source statement or add a new parity theorem.

For every bounded nonnegative full-current score \(F\), CCL's exact restored attachment is
\[
 \mathcal C(F)
 =E_P\sum_k h_k^+\mathfrak a_k
                  \mathfrak t_k(n_1|D_k)F_k .
 \tag{AGO24}
\]
By monotone extension the same identity holds for all nonnegative scores. Applying AGO23 at an allocation cutoff \(H>0\) gives the entire attachment estimate
\[
 \boxed{\quad
 \mathcal C(F\mathbf1_{\{\mathfrak a\le H\}})
 \le H E_P\!\left[
       \mathbf1_{\mathsf H_L}\sum_kh_k^+F_k
                       \mathbf1_{\{\mathfrak a_k\le H\}}\right]
 \le H M_L,\qquad0\le F_k\le1 .
 \quad}
 \tag{AGO25}
\]
No visibility, nonsplit, fine exterior eligibility, capacity threshold or activation lower bound is required for this inequality. It is an upper bound for the original fee on its whole low-cost sector.

The already adopted ordinary root-hitting bound gives
\[
 M_L\le\Lambda P(\mathsf{Bad}_L)
 \le\Lambda b_R(L),\qquad
 b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
 \tag{AGO26}
\]
One may retain \(M_L\) itself instead of losing its correlation with the original initial common mass \(Z_{0,R}\). A separately proved \(Z_{0,R}\le B_0\) would replace \(\Lambda\) by \(B_0\); no such extra bound is imposed here.

## 6. The attachment square-root bound

For clarity define a measure \(\vartheta_R\) on the disjoint union of the original completed sample with the query index. It is not the previously named ordinary pair probability \(\mu\):
\[
 \int g\,d\vartheta_R
 :=E_P\sum_{k<\nu} h_k^+\mathfrak t_k(n_1|D_k)g_k,
 \quad g\ge0 .
\]
The factor \(h_k^+=\mathbf1_{\mathscr I_+}h_k\) retains the original supported-index restriction; all other branches have zero mass. It is finite, since \(\vartheta_R(1)\le M_L\le\Lambda\). AGO24 says
\(\mathcal C(g)=\int\mathfrak a\,g\,d\vartheta_R\). In particular the already proved **fee** first moment in AGO15 is the following second moment in this specific measure:
\[
 \int \mathfrak a^2w_R(z_k)\,d\vartheta_R
   =\mathcal C(\mathfrak a w_R)
   \le K_R,\qquad K_R=2\Delta c_R\lambda_R.
\]
This identity does not give a second moment for raw CCL occupation, nor for a new probability density. Both sides use the identical original allocation coefficient.

Cauchy--Schwarz in \(\vartheta_R\), with the established nonnegative truncations when needed, yields
\[
 \boxed{\quad
 \mathcal C(F)^2
 \le K_R\int \frac{F_k^2}{w_R(z_k)}\,d\vartheta_R
 \quad(0\le F_k\le1).
 \quad}
 \tag{AGO27}
\]
An infinite right side is allowed. The Gaussian weight is positive at every actual lattice query origin. One can first truncate the two square-integrable factors and the index horizon; monotone convergence gives the displayed extended bound. For the applications below both right-hand factors are finite.

For any bounded completed restriction supported on the specified query-origin region, this proves
\[
 \boxed{\quad
 0\le F_k\le\mathbf1_{\{|z_k|_2\le sR\}}
 \quad\Longrightarrow\quad
 \mathcal C(F)
 \le\min\{J_{0,R}^{\rm FJA},
       \sqrt{2\Delta c_R\lambda_Re^{s^2/2}M_L}\}.
 \quad}
 \tag{AGO28}
\]
Any original predictable mask, deep-activation, invisible, nonsplit or other full-current restriction may be included in \(F\). The estimate covers that whole spatial sector, without a fine-eligibility premise. A direct low/high split also gives
\(\mathcal C(F)\le H M_L+K_Re^{s^2/2}/H\) by AGO20 and AGO25. It retains separate cutoff information, while AGO28 has the smaller constant.

A sufficient balance for this local bound to vanish is
\[
 \lambda_Re^{s_R^2/2}M_L\longrightarrow0;
 \quad\text{a stronger explicit sufficient condition is}\quad
 \lambda_Re^{s_R^2/2}\Lambda b_R(L)\longrightarrow0 .
 \tag{AGO29}
\]
Neither condition has been proved. In particular \(\delta_R\to0\), even at the previously used logarithmic \(L\), gives no unspecified rate that compensates for \(\lambda_R\), the original cap, or a growing spatial radius. Conversely, if such a spatially restricted attachment has mass at least \(\varepsilon>0\), then
\[
 M_L\ge
 \frac{\varepsilon^2}{2\Delta c_R\lambda_Re^{s^2/2}} .
 \tag{AGO30}
\]
This is a necessary finite-scale source-weighted hit cost, not a theorem asserting positive attachment mass.

Two further forms use the same proof:
\[
 \boxed{\begin{aligned}
 \mathcal C(\sqrt{w_R(z_k)})&\le\sqrt{K_R M_L},\\
 \mathcal C(F)&\le
 \sqrt{\frac{6\Delta M_L}{V_R}\sum_{z\in D}F_R(z)^2}
 \quad\text{if }0\le F_k\le\mathbf1_{\{z_k\in D\}},
 \end{aligned}}
 \tag{AGO31}
\]
where \(D\) is any finite deterministic site set. The second line uses
\(\int\mathfrak a^2\mathbf1_{\{z_k\in D\}}d\vartheta_R
 =\mathcal C(\mathfrak a\mathbf1_{\{z_k\in D\}})\)
and AGO16. It retains the actual covariance variation in space. The first is a weighted fee statement on the full lattice, not removal of a spatial weight from that fee.

The excess fee satisfies the same bounded-score attachment estimates since \(d_E\le d_C\). For the connected fee apply the existing ordinary comparison
\(\mathcal K(F)\le\mathcal C(F)+t^{-2}\ell_R\)
**once to the final bounded restriction**. No such comparison was used for the unbounded scores of AGO11–18 or AGO27's moment input. When assembling several paid sectors, first bound their union for \(C\), then add only the existing single ordinary correction. No unweighted spatial-tail fee estimate is provided by AGO28 or AGO31.

## 7. General fine-exterior occupation under a source cutoff

This separate conditional-hit consequence retains the earlier CCL direction for an arbitrary observation set \(U=U(x,y)\), finite for each original ordered target pair and fixed across the indices of that sample. It is not needed to prove AGO23–31. Put
\[
 \mathsf H_U=\{K_a\cap U(x,y)\ne\varnothing\},
 \qquad M_U=E_P[Z_{0,R}\mathbf1_{\mathsf H_U}].
 \tag{AGO32}
\]
At each actual post-heavy, simultaneous-two-answer prefix choose CCL's finite unread vertex-disjoint cell family before inspecting its fillings. All earlier and just-queried edges are excluded. Let \(\mathscr R_k\) be its complete exterior field, and \(\mathscr E_k\) an exterior-measurable event for which the original conditional kernel satisfies
\[
 \mathscr E_k\ \Longrightarrow\
 E_P[\mathbf1_{\mathsf H_U}\mid
        \text{that post-answer prefix},\mathscr R_k]\ge p>0
 \quad\text{with deterministic }p .
 \tag{AGO33}
\]
CCL's strong guard and a nonempty \(B_k\cap U\) suffice with
\(p=p_\dagger=1-\operatorname{sech}\beta_c/(1+\tanh^2\beta_c)\):
choose its first point in a fixed order and apply CCL4. The selection is exterior-measurable. A positive capacity threshold implies nonemptiness, but its numerical value is not needed for this consequence.

At a cutoff \(H\), dropping the attachment score \(\mathfrak t\le1\) gives
\[
 \begin{split}
 \mathcal C(b\mathbf1_{\mathscr E}\mathbf1_{\{\mathfrak a\le H\}})
 &\le E_P\sum_kh_k^+\mathfrak a_k b_k
               \mathbf1_{\mathscr E_k}\mathbf1_{\{\mathfrak a_k\le H\}}\\
 &\le\frac Hp E_P\sum_kh_k^+b_k\mathbf1_{\mathscr E_k}
       \mathbf1_{\{\mathfrak a_k\le H\}}
 E_P[\mathbf1_{\mathsf H_U}\mid\text{post-prefix},\mathscr R_k]\\
 &=\frac Hp E_P\!\left[\mathbf1_{\mathsf H_U}
       \sum_kh_k^+b_k\mathbf1_{\mathscr E_k}
                       \mathbf1_{\{\mathfrak a_k\le H\}}\right]\\
 &\le (H/p)M_U,\qquad0\le b_k\le1\text{ original predictable}.
 \end{split}
 \tag{AGO34}
\]
Every coefficient in each conditional integration is measurable in its own post-prefix and exterior. The equality is a sum of separate disintegrations, not a claim that these exterior fields form a filtration. Both actual answers, all count factors and the original four marks are restored. No future first-current score was held fixed while resampling a cell.

Combining this low sector with AGO20, then optimizing \(H\), proves
\[
 \mathcal C(b\mathbf1_{\mathscr E}\mathbf1_{\{|z_k|_2\le sR\}})
 \le\min\{J_{0,R}^{\rm FJA},
       2\sqrt{K_Re^{s^2/2}M_U/p}\}.
 \tag{AGO35}
\]
If \(M_U=0\), take \(H\to\infty\); otherwise use the positive minimizing cutoff. Finite deterministic \(D\) has the analogous coefficient from AGO21. For \(U=B_L\), the stronger support-based AGO28 already applies to the entire spatial sector, without \(\mathscr E\) or \(p\). General protected-cell coverage and unweighted full-space CCL occupation remain open.

## 8. Relation to the new peer333 spin and component results

The new source-cost proof uses CCL, AEV, LC-v2 and OQ as direct mathematical contracts; the support composition also uses P57's exact path definition and original root genealogy, with NPR as a full-read cross-check of the actual source kernel. The following recently published peer results were read to choose the route and to test possible shortcuts; they are not premises of AGO7–35.

CMS gives a lower certificate \(E[U^2\mid N]\ge(C_N/V_R)^2\) in the actual complete-current physical kernel. QAC and ACM give quantitative selected-spin anti-concentration and a positive full-Gaussian response on a stipulated collapse family with an actually bounded completed density and positive mass. These directions cannot be reversed to bound the original CCL occupation or a native prediction surplus. In particular the original CCL \(\Omega_R\), after deleting its hit score, was not known to satisfy their fixed bounded-density hypothesis.

MCE and its complete review give uniform exponential moments of the raw component-square certificate, its \(d_R\log(e/d_R)\) refinements, and bounds under actual \(L^q(P)\), \(q>1\), densities. They do not control an arbitrary first-moment-bounded occupation. AGO15 provides an \(L^1\) bound with a query-origin Gaussian weight, which is a different hypothesis. It neither supplies the higher density norm required by MCE nor dominates capacity by that raw certificate.

For an elementary probability calibration of that last logical point, let \(n\ge2\), let \(E_n\) have probability \(1/n\), and set
\[
 X_n=(\log n)\mathbf1_{E_n},\qquad J_n=n\mathbf1_{E_n}.
\]
Then \(EX_n=(\log n)/n\to0\), \(Ee^{X_n/4}=1-1/n+n^{-3/4}\le2\), and \(EJ_n=1\), while \(E[J_nX_n]=\log n\to\infty\). Thus a small first moment and a uniform exponential moment for a certificate, together with an \(L^1\) density budget, cannot alone bound their selected product. This is a two-atom analytic calibration, not an Ising or NS realization, not a counterexample to any peer theorem, and not a refutation of the original scaling limit.

An initially considered route was to infer an original \(E_P[\xi\cdot\text{complete clock}]\) bound from LC's \(2160/B^2\) late-loss estimate. That inference is not used: LC controls losses after an observed first hit and then changes law, rather than identifying the full \(\xi\)-weighted \(P\) clock with a \(Q_R\) clock. AGO12–13 instead uses the correct current-prefix domination \(L_k\le\mathcal R_k\), after removal of all hidden completion restrictions. The source ledger preserves this rejected shortcut and its replacement.

## 9. Limits, attribution and final candidate scope

Every argument is made on the already constructed original critical full-Gaussian law at a fixed real \(R\). CCL owns the critical finite-cell full-exterior disintegration and protected-core geometry; AEV/P57 owns the actual physical coefficient, coarse projection and supported-loss convention; LC/FD/CR owns the proper prefix density and alive domination; OQ/NS and its stated switching/Gaussian ancestors own the actual proper-\(Q_R\) origin occupation. Their assumptions, proof qualifications and version histories remain attached.

The new combination is the explicit cancellation in \(h^+\mathfrak a\), the resulting original physical cost and CCL occupation bounds at scale \(\lambda_R\), the entire low-cost attachment payment using existing original root support, its Cauchy--Schwarz square-root estimate, and the separate general finite-cell conditional-hit cutoff. Root's support/cutoff suggestion was received after the earlier fine-eligibility candidate and is credited as proof formation. It is not a new switching theorem, a new critical-current construction or a claim of priority over all repository files. No current author supplies an independent vote.

Unbounded scores are reached only through nonnegative truncations. Nonlocal completed root events are evaluated in the constructed original law; no such event is passed through bare local TV. Cells and target observation sets are finite at each conditional use, and are selected before their unread interiors. Supported conditional kernels are used before mixing actual histories and both original pair priors. Zero-source denominators and excluded fees are set to zero before division. Repeated generating roots have no nominal queries; repeated targets have zero mismatch. Forced nonseparating queries can contribute to the dominating clock but not the loss. The target-separating answer remains excluded.

The source-cost first moment is now paid with its stated Gaussian weight, and the whole attachment in each stated spatial region has the new bound. Fine eligible-record coverage remains a separate open condition for the general capacity/occupation route; it is no longer a condition of AGO28. Unweighted full-space occupation, higher density norms, unweighted spatial-tail payment, the scale balance in AGO29, the remaining deep-activation fee, positive original non-Gaussian amplitude and all fixed-power/full-real-mesh/OS-clustering/Möbius-SCT requirements remain OPEN. No mathematical program, numerical experiment, simulation, enumeration or formal proof checker was used. Only self-authored metadata programs were executed. This whole candidate, its sources, all numbered and unnumbered arguments and every limit require a separate complete nonauthor review before adoption.
