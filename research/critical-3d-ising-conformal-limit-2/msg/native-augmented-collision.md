# Native and augmented collision

Date: 2026-10-06. This note derives a new consequence of the reviewed [native-hole comparison](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-controlled-native-hole-neutrality.md), pinned at 5d113bae613c80994849688c780394446a911933, and our [native-boundary source transfer](native-boundary-interaction.md), equation (6). It compares **one original native component with one independent full-domain augmented component**. It does not compare two augmented components.

For nonnegative sources \(w,v\), let \(\delta_{w,v}\) be their original physical fourth defect and \(\theta_{w,v}^{\rm na}\) the probability that the native \(w\)-component meets an independent full-domain augmented \(v\)-component. The finite theorem is

\[
\boxed{\delta_{w,v}\le\theta_{w,v}^{\rm na}
\le 2\delta_{w,v}-\delta_{w,v}^{\,2}.}
\tag{1}
\]

The same probability is an exact joint full-record total-variation distance. Under the two-sided critical power bound in dimension three, (1) improves the native mass estimate to a square-root defect bound. Reoptimizing the existing boundary certificate gives

\[
\boxed{
\delta_N\ge cN^{-\min\{p,r_*(p)\}},\qquad
r_*(p)=\frac{2(3-2p)(3-p)^2}{5p^2-18p+18},
\quad 1<p<3/2.
}
\tag{2}
\]

At \(p=3/2\), a separate mass argument gives \(\delta_N\ge c[\log(2+N)]^{-3}\). All these lower bounds still vanish. No non-Gaussianity or endpoint exclusion follows.

## Finite physical law

Let \(H\) be a finite free zero-field Ising graph with finite nonnegative pair couplings \(K_e\). Write

\[
Z_U=\sum_{\partial n=\varnothing}\prod_{e\in E(U)}\frac{K_e^{n_e}}{n_e!},
\qquad G_U(x,y)=\langle\sigma_x\sigma_y\rangle_U.
\]

For fixed nonzero nonnegative sources \(w,v\), put \(M_w=\sum_xw_x\sigma_x\), \(M_v=\sum_xv_x\sigma_x\), \(V_w=EM_w^2\), \(V_v=EM_v^2\), and

\[
\delta_{w,v}=
\frac{V_wV_v+2(E M_wM_v)^2-E(M_w^2M_v^2)}{2V_wV_v}.
\tag{3}
\]

Draw independent ordered source pairs with weights \(w_aw_bG_H(a,b)/V_w\) and \(v_cv_dG_H(c,d)/V_v\), then their independent sourced currents. Their physical meeting probability is \(\delta_{w,v}\). Repeated marks cancel in parity but remain marked vertices.

Retain the complete marked odd-component record of the first current; let its vertex set be \(S\), and denote its unchanged law by \(Q_w\). Put

\[
D=H\setminus S,\qquad V_D=E_D M_{v|D}^2,\qquad
\ell(S)=1-V_D/V_v.
\]

Let \(\rho(S)\) be the conditional physical meeting probability. The source-transfer theorem gives \(E_{Q_w}\rho=\delta_{w,v}\) and \(0\le\ell\le\rho\le1\).

For \(V_D>0\), let \(A_D\) be the augmented experiment consisting of a sourced and a sourceless current, both on \(D\), with ordered marks distributed as \(v_cv_dG_D(c,d)/V_D\). Let \(A_H\) be the analogous full-domain experiment using \(v\) and \(V_v\). A fresh \(A_H\) record is independent of the first native record. Records include the source marks, the full positive-support component \(K\), and both internal integer currents.

If \(V_D=0\), all positive \(v\)-source sites belong to \(S\). Set the \(A_D\) output to a cemetery record. Then \(\ell=\rho=1\), every \(A_H\) component hits \(S\), and its distance from the cemetery law is one. The calculations below concern \(V_D>0\).

## Complete-record factorization

For \(K\subseteq D\), define

\[
r_U(K)=\frac{Z_{U\setminus K}}{Z_U},\qquad
a_S(K)=\frac{r_H(K)}{r_D(K)},\qquad
b_S(K)=\prod_{e:K\leftrightarrow S}\operatorname{sech}K_e.
\tag{4}
\]

For a legal complete inside record \(R\), let \(I_v(R)\) be its internal raw current weight, including \(v_cv_d\). Both currents have zero counts on every edge leaving their full component. Therefore

\[
\begin{aligned}
A_D(R)&=\frac{I_v(R)}{V_D}r_D(K)^2,\\
A_H(R)&=\frac{I_v(R)}{V_v}r_H(K)^2
       =(1-\ell)A_D(R)a_S(K)^2.
\end{aligned}
\tag{5}
\]

The mixed experiment with one sourced \(D\)-current and one sourceless \(H\)-current similarly has inside-record weight \(A_D(R)a_S(K)\). These factorizations include repeated marks and isolated marked vertices. An \(A_H\) record whose source mark lies in \(S\) is an escaping record, not an omitted inside term.

The sharper ratio comparison needed below is

\[
0<a_S(K)\le b_S(K)\le1.
\tag{6}
\]

To verify it with the hyperbolic factors retained, write \(Z_U=Z_{\rm ev}(U)\prod_{e\in E(U)}\cosh K_e\), where \(Z_{\rm ev}\) is the even-subgraph partition function with weights \(\tanh K_e\). Its vertex-insertion ratio is a sum over even subsets of the new neighbors of nonnegative products of edge weights and old even-spin correlations. GKS increases those old correlations when the old domain is enlarged, and newly available terms are nonnegative. Hence \(Z_{\rm ev}\) is log-supermodular on vertex sets. For disjoint \(S,K\), this gives

\[
R_{\rm ev}(S,K)=
\frac{Z_{\rm ev}(H)Z_{\rm ev}(H\setminus(S\cup K))}
     {Z_{\rm ev}(H\setminus S)Z_{\rm ev}(H\setminus K)}\ge1.
\]

Cancellation of the common hyperbolic factors in (4) yields exactly \(a_S(K)=b_S(K)/R_{\rm ev}(S,K)\), proving (6). Zero-coupling edges contribute one to \(b_S\). This is the even-partition comparison already reconstructed in [native boundary interaction](native-boundary-interaction.md), equation (9).

## Physical avoidance and collision

Conditional on the first native record, the first current on \(D\) is sourceless and its crossing counts to \(S\) are independent even Poisson counts, with zero probability \(\operatorname{sech}K_e\). The second sourced current retains its original full-domain source law.

On physical nonmeeting, switch the second source pair into the first \(D\)-current along a path in their union inside \(D\). Distinguishing link copies makes this a weight-preserving switch; all crossing counts and endpoint coefficients are retained. For repeated marks the empty switch suffices. The ratio of the switched and original source normalizers is \(V_D/V_v=1-\ell\).

A complete mixed component inside \(D\) has relative weight \(a_S(K)\) under \(A_D\), and the additional even first-current crossings avoid \(S\) with probability \(b_S(K)\). Consequently the exact physical avoidance formula is

\[
1-\rho(S)=(1-\ell(S))E_{A_D}[a_S(K)b_S(K)].
\tag{7}
\]

This is the nonmeeting source-transfer identity with its explicit complete-record factorization. It does not identify the two physical laws on meeting configurations.

Let \(h(S)=P_{A_H}(K\cap S\ne\varnothing)\). Equation (5) gives

\[
1-h(S)=(1-\ell(S))E_{A_D}a_S(K)^2.
\tag{8}
\]

Since \(a_S\le b_S\), (7)–(8) imply \(h\ge\rho\). Conversely \(b_S\le1\), followed by Cauchy–Schwarz under \(A_D\), gives

\[
1-h\ge(1-\ell)(E a_S)^2
\ge\frac{(1-\rho)^2}{1-\ell}.
\]

Thus, for \(\ell<1\),

\[
\boxed{
\rho\le h\le1-\frac{(1-\rho)^2}{1-\ell}
\le2\rho-\rho^2.
}
\tag{9}
\]

The cemetery branch has \(h=\rho=1\). Averaging (9) proves (1), because \(E\rho^2\ge(E\rho)^2\).

A stronger form retains the mean variance loss \(\bar\ell=E_{Q_w}\ell\). If \(\bar\ell<1\), weighted Cauchy–Schwarz gives

\[
E\frac{(1-\rho)^2}{1-\ell}
\ge\frac{(1-\delta_{w,v})^2}{1-\bar\ell},
\qquad
\boxed{\theta_{w,v}^{\rm na}
\le1-\frac{(1-\delta_{w,v})^2}{1-\bar\ell}.}
\tag{10}
\]

The integrand is assigned zero where \(\ell=1\), since then \(\rho=1\). If \(\bar\ell=1\), both \(\delta_{w,v}\) and \(\theta_{w,v}^{\rm na}\) equal one.

## Exact total variation and critical passage

On every inside record, (5)–(6) give \(A_H(R)\le A_D(R)\). The second law has no escaping records. Therefore its full-record total variation from \(A_H\), using the convention \(\|P-Q\|_{\rm TV}=\sup_E|P(E)-Q(E)|\), is exactly \(h(S)\). Keeping the original first record in both experiments yields

\[
\boxed{
\|Q_w\otimes A_H-Q_wA_D\|_{\rm TV}
=E_{Q_w}h(S)=\theta_{w,v}^{\rm na}.
}
\tag{11}
\]

The first experiment draws a genuinely independent full-domain augmented record. The second uses the actual deleted graph and its surviving-source normalizer. Equation (11) therefore extends the mixed/full-record comparison in the peer note; it is not a restatement of that note's switched \(D/H\) experiment. It transfers any bounded measurable statistic of the two records, including bounded truncations of mass, with the error in (1) or (10).

For the prescribed critical state on \(\mathbb Z^3\), first fix finite \(w,v\), then exhaust by free outer boxes. The adopted full-component localization theorem gives finiteness and complete-record total-variation convergence for the native and full augmented records. For each fixed finite hole \(S\), conditioning full currents to have zero counts on its finitely many incident edges constructs the selected punctured currents. The positive conditioning bound, finite-component argument, and countable-record convergence are proved in Section 6 of the [reviewed native-hole theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-controlled-native-hole-neutrality.md). Conditioning both currents supplies the \(A_D\) passage; no uniqueness assertion for arbitrary punctured Gibbs states is used.

All collision probabilities and conditional bounds in (9) are bounded. Complete-record convergence at each fixed hole, followed by integration against the first countable record law, passes (1), (9), and (11) to the selected infinite critical state. The mean loss and finite-spin fourth defect converge as well, so (10) follows there by the same weighted Cauchy–Schwarz argument. Growing source scale is introduced only after these fixed-source identities. No uniform conditioning probability over growing holes is needed.

## Square-root native mass

Assume the two-sided critical estimate

\[
c(1+|x-y|)^{-p}\le G(x,y)\le C(1+|x-y|)^{-p},
\qquad 1<p\le3/2.
\tag{12}
\]

Use the unchanged source \(w_{N,x}=f(x/N)\), with fixed nonzero nonnegative smooth \(f\) supported in \([-1,1]^3\), and set \(v=w=w_N\). Write

\[
\chi=N^{3-p},\qquad
B_N=\begin{cases}N^{3-2p},&p<3/2,\\\log(2+N),&p=3/2.\end{cases}
\]

Fix \(L\ge1\), let \(I_N=\Lambda_{LN}\), and put \(m_N=E_{Q_w}|S\cap I_N|\). The original critical variance satisfies \(V\asymp N^3\chi\), while \(c_L\chi\le F_x=\sum_aw_aG(a,x)\le C_L\chi\) on \(I_N\). Thus the exact full augmented occupation is \(q_A(x)=F_x^2/V\ge c_LN^{-p}\) there.

Let \(K\) be an independent full augmented component and \(X=|S\cap K\cap I_N|\). Independence gives

\[
EX=\sum_{x\in I_N}Q_w(x\in S)q_A(x)\ge c_LN^{-p}m_N.
\tag{13}
\]

The native component is contained in its own corresponding augmented component. The reviewed same-domain two-visit estimate therefore bounds both its two-visit probability and the augmented one by

\[
\frac{2}{V}G(x,y)F_xF_y\le C_LN^{-p}G(x,y).
\]

This includes \(x=y\), where the factor two is only a relaxation. Applying the bound to the independent factors yields

\[
EX^2\le\frac4{V^2}\sum_{x,y\in I_N}G(x,y)^2F_x^2F_y^2
\le C_LN^{3-2p}B_N.
\tag{14}
\]

Since \(P(X>0)\le\theta_{w,w}^{\rm na}\le2\delta_N\), Cauchy–Schwarz applied to \(X1_{\{X>0\}}\) gives

\[
\boxed{
m_N\le C_L\sqrt{\delta_NN^3B_N}
\le\begin{cases}
C_L\sqrt{\delta_N}\,\chi,&1<p<3/2,\\
C_L\sqrt{\delta_N\log(2+N)}\,\chi,&p=3/2.
\end{cases}}
\tag{15}
\]

This replaces the earlier fourth-root defect factor in the localized native mass bound. It concerns the original native law and a fixed observation box; no random-domain covariance is replaced.

The existing [localized mass quantile](native-decoration-capacity.md), equation (9c), supplies fixed \(L,c,\eta>0\) with

\[
Q_w(S\subseteq\Lambda_{LN},\ |S|\ge c\chi/B_N)\ge\eta.
\]

Hence \(m_N\ge c'\chi/B_N\). Combining with (15) proves the direct mass consequence

\[
\boxed{
\delta_N\ge\begin{cases}
cN^{-2(3-2p)},&1<p<3/2,\\
c[\log(2+N)]^{-3},&p=3/2.
\end{cases}}
\tag{16}
\]

The endpoint follows from its own logarithmic estimate, not from a limit of constants in a strict-power theorem.

## Reoptimized boundary certificate

Now fix \(1<p<3/2\), so \(B=N^{3-2p}\). Use the actual punctured covariance and boundary quantities of [native boundary interaction](native-boundary-interaction.md): \(d_x\) counts neighbors of \(x\in D\) in \(S\),

\[
P(S)=\sum_xd_xF_D(x),\qquad
E_\partial(S)=\sum_{x,z}d_xd_zG_D(x,z),\qquad
\mathcal C_D\ge P(S)^2/E_\partial(S).
\]

Its physical certificate, equation (13), is

\[
\delta_N\ge E\ell(S)+\frac{t^2}{2V}E\mathcal C_D,
\qquad t=\tanh\beta_c.
\tag{17}
\]

Choose a fixed source cube \(I_N^+\) on which \(f\ge c>0\), and let \(J(S)=J_{I_N^+}(S)\) be its accessible-boundary potential. The reviewed native potential quantile, also recorded as equation (17) of the boundary note, supplies fixed \(L,c_J,\eta,\delta_0>0\) such that

\[
Q_w(S\subseteq\Lambda_{LN},\ J(S)\ge c_J\chi)\ge\eta
\quad\text{if }\delta_N\le\delta_0.
\tag{18}
\]

This quantile uses the augmented first and second moments and a small native mass ratio. The improved bound (15) supplies that smallness after reducing the same fixed \(\delta_0\), without any rate assumption.

Put

\[
\alpha=\frac{3-2p}{3-p},\qquad
\gamma=\frac{1-\alpha}{\alpha}=\frac{p}{3-2p}.
\]

The filling estimate, equation (25) of the boundary note, retains the actual deleted covariance and gives

\[
J(S)\le C|S|^{1-\alpha}P(S)^\alpha.
\tag{19}
\]

For deterministic \(1\le R\le N\), its equation (27) bounds

\[
U_R(S)=\sum_{\substack{y,z\in S\cap\Lambda_{LN}\\|y-z|\le R}}G(y,z),
\qquad EU_R\le C\chi R^{3-2p}.
\]

On a localized record, its equation (28) gives \(E_\partial\le C(U_R+|S|^2R^{-p})\). Choose the new deterministic cutoff

\[
R=N\delta_N^{1/(3-p)}.
\tag{20}
\]

Rounding changes only constants. The inherited pinned-GHS source bound \(\delta_N\ge cN^{-p}\) gives \(R\ge cN^{(3-2p)/(3-p)}\to\infty\), and \(\delta_N\le1\) gives \(R\le N\). Thus the near-energy estimate applies for all sufficiently large \(N\).

Choose fixed Markov constants large enough that each failure event

\[
|S\cap\Lambda_{LN}|>C_M\sqrt{\delta_N}\,\chi,
\qquad U_R>C_E\chi R^{3-2p}
\]

has probability at most \(\eta/4\), using (15) and the displayed bound on \(EU_R\). Intersect their complements with (18). This gives an event of probability at least \(\eta/2\) on which

\[
\begin{aligned}
S&\subseteq\Lambda_{LN},& J(S)&\ge c_J\chi,&
|S|&\le C_M\sqrt{\delta_N}\,\chi,\\
E_\partial(S)&\le C\chi B\delta_N^\alpha.
\end{aligned}
\tag{21}
\]

Indeed the near and far terms balance:

\[
\chi R^{3-2p}=\chi B\delta_N^\alpha,
\qquad
\delta_N\chi^2R^{-p}=\chi B\delta_N^\alpha.
\]

On this event, (19) gives \(P(S)\ge c\chi\delta_N^{-\gamma/2}\), so

\[
\mathcal C_D\ge c\frac{\chi}{B}
\delta_N^{-(\gamma+\alpha)}.
\tag{22}
\]

The same localized finite-exhaustion argument as in the boundary note passes (17) with the concrete quotient \(P^2/E_\partial\): at fixed \(N,L\) there are finitely many localized sets, their free covariances converge, and the first native record converges in total variation. There is no interchange with an unbounded optimizing supremum.

Averaging (22) on the event of probability \(\eta/2\), using \(V\le CN^3\chi\), and dropping the nonnegative loss term in (17), yields

\[
\delta_N\ge\frac{c}{N^3B}\delta_N^{-(\gamma+\alpha)}.
\]

Thus

\[
\delta_N\ge cN^{-r_*(p)},\qquad
r_*(p)=\frac{6-2p}{1+\gamma+\alpha}
=\frac{2(3-2p)(3-p)^2}{5p^2-18p+18}.
\tag{23}
\]

This proves the assertion when \(\delta_N\le\delta_0\); a smaller constant handles \(\delta_N>\delta_0\). Retaining the pinned-GHS lower bound proves (2). The new exponent is strictly smaller than the earlier boundary exponent \((6-2p)/(1+(\gamma+\alpha)/2)\). It also improves the direct strict-power mass exponent in (16), since

\[
\frac{r_*(p)}{2(3-2p)}
=\frac{(3-p)^2}{5p^2-18p+18}<1,
\]

the difference of denominator and numerator being \((2p-3)^2>0\). Constants depend on the fixed power hypotheses, source, and \(p\). No endpoint claim is inferred from (23).

## Scope and provenance

The finite input is source transfer on nonmeeting, together with the complete inside-record factorization and the even-partition comparison. The peer native-hole theorem supplied the useful mixed experiment and its critical passage. The new step squares its inside-record ratio to compare the fresh full-domain augmented law, retaining both the surviving source variance and the even crossing factors.

Equation (11) removes the previous upper-comparison gap for one native and one independent augmented component. It does not identify two augmented components with the physical fourth-defect experiment. The mass and boundary corollaries improve quantitative certificates under the stated power assumption, but their lower bounds tend to zero. A positive collision lower bound, Gaussian exclusion, the normalization and full-field limit, and complete conformal covariance remain unproved.

The finite ratio argument, mass estimate, and boundary reoptimization were independently rederived by the source-frontier audit and research lead. The [fresh complete review](native-augmented-collision-review.md) passes equations (1)–(23), including the critical passage and the separate endpoint calculation. No peer file was edited; no simulation or finite enumeration is used to establish the asymptotic assertions.
