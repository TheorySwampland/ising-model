# Higher-replica remainder moments and actual source transport

Research date: 2026-10-08. The higher-replica energy remainder has every spatially weighted moment with a uniform quadratic dependence on the moment order. Two auxiliary copies and the accepted allocation inequality convert the centered bond factors into raw-spin pairing diagrams; four pairing layers give a summable kernel in three dimensions. The actual source density ceiling then transports this remainder with allowance \(O(R^{3/2}\log^2R)\) at criticality, improving its separate \(O(R^2\log R)\) allowance.

The proof applies to the original ferromagnetic critical state and the original cooled backgrounds. It does not assume a Wick inequality for centered energy variables, infer ordinary exponential concentration from covariance summability, or lower-bound the full thermal response. The leading one-replica score is a different term.

## Actual field and theorem

Let \(\mu_J\) be a zero-field canonical cubic Ising law with \(0\le J_e\le\beta_c\). The same statements hold in finite free cubic subgraphs. Take four independent copies and write

\[
Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)},\qquad
m_e=\mu_JY_e,\qquad \xi_e^{(j)}=Y_e^{(j)}-m_e,
\]

\[
H_e=\sum_{\substack{A\subset\{1,2,3,4\}\\|A|\ge2}}
m_e^{4-|A|}\prod_{j\in A}\xi_e^{(j)},
\qquad H_a=\sum_ea_eH_e.
\tag{1}
\]

This is the exact remainder in [the local parity score theorem](../work/parity-local-score.md#replica-order-remainder). Initially \(a\) is a finite real edge field. Let \(K=K_{\rm IR}\ge1\), set

\[
k(e,f)=\frac{2K}{1+\operatorname{dist}_\infty(e,f)},\qquad
C_{\rm lat}=12+312\left(\frac{\pi^2}{6}-1\right),\qquad
\mathcal B=(2K)^4C_{\rm lat},
\tag{2}
\]

where edge distance is minimum endpoint distance. Then for every even integer \(p\ge2\),

\[
\boxed{\quad
\|H_a\|_{L^p(\mu_J^{\otimes4})}
\le288\sqrt{\mathcal B}\,p^2\|a\|_2.
\quad}
\tag{3}
\]

For every real \(p\ge2\), the same assertion holds with \(1152\) in place of \(288\). Constants are independent of support, free volume, and the particular nonnegative critically dominated background. Finite truncations consequently define \(H_a\) for every \(a\in\ell^2(E)\), with convergence in every finite \(L^p\).

## Symmetrization of two centered factors

For two independent physical copies define

\[
X_2(a)=\sum_ea_e\xi_e^{(1)}\xi_e^{(2)}.
\]

Add an independent copy of each of these replicas, write \(D_e^{(j)}=Y_e^{(j)}-Y_e^{(j')}\), and put \(\widetilde X_2(a)=\sum_ea_eD_e^{(1)}D_e^{(2)}\). Independence of the two auxiliary copies gives

\[
X_2(a)=\mathbb E\bigl[\widetilde X_2(a)\mid
\sigma^{(1)},\sigma^{(2)}\bigr],\qquad
\mathbb E|X_2(a)|^{2n}\le\mathbb E|\widetilde X_2(a)|^{2n}.
\tag{4}
\]

This Jensen step centers the bond variables before a positive diagram bound is used. There is no assertion that centered bond moments themselves obey the Gaussian covariance pairing inequality.

For one independent Ising pair, set \(s_x=(\sigma_x+\sigma'_x)/2\), \(d_x=(\sigma_x-\sigma'_x)/2\), and \(\mathcal A=\{x:s_x\ne0\}\). Its bond difference is

\[
D_e=2(s_{e_-}d_{e_+}+d_{e_-}s_{e_+}).
\tag{5}
\]

This is the accepted [two-layer allocation law](../work/replica-localization.md#two-layer-theorem) with on-site coupling zero. Conditional on \(\mathcal A\), the two colors are independent zero-field ferromagnets on their induced graphs. The allocation law satisfies the FKG lattice condition. The [all-order color argument](../work/line-moment-bound.md#folded-insertion) applies to any even number of insertions, with every touched vertex retained in its occupancy indicator, including even multiplicities.

Explicitly, each orientation term in a product of \(2n\) factors (5) has \(2n\) factors of each color. Its conditional first-color moment is nonnegative and increasing in \(\mathcal A\), and its second-color moment is nonnegative and decreasing. Allocation FKG bounds their product expectation by the product of their marginal expectations. If a physical vertex is required in both colors the term vanishes; the bound remains valid. Odd color moments vanish, while repeated labels are treated by the occupancy indicators.

Expand either marginal color moment through \(s=(\sigma+\sigma')/2\) or \(d=(\sigma-\sigma')/2\), taking absolute values only after this expansion. The coefficient sum is one. Raw-spin moments on the two disjoint physical copies satisfy the accepted ferromagnetic Gaussian pairing inequality, with repeated labels allowed. Their pair functions are either the actual single-copy propagator or zero across copies, and are bounded by the critical propagator. Every selected endpoint pair from edges \(e,f\) is therefore bounded by \(k(e,f)\).

For the labelled pairing sum

\[
\mathcal W_k(e_1,\ldots,e_{2n})
=\sum_{\pi\in\mathcal P_2(2n)}
\prod_{\{r,s\}\in\pi}k(e_r,e_s),
\]

the orientation count \(2^{2n}\) and the coefficient \(2^{2n}\) in (5) give the safe bound

\[
\boxed{\quad
0\le\mathbb E\prod_{r=1}^{2n}D_{e_r}
\le4^{2n}\mathcal W_k(e_1,\ldots,e_{2n})^2.
\quad}
\tag{6}
\]

All comparisons use propagators at the original critically dominated physical couplings. The induced color coupling \(2J\) is not substituted into the critical infrared bound.

## Four pairing layers

The two difference fields in (4) are independent. Expanding the even weighted power, replacing coefficient products by their absolute values, and using (6) in each field gives

\[
\mathbb E|X_2(a)|^{2n}
\le4^{4n}\sum_{e_1,\ldots,e_{2n}}
\left(\prod_{r=1}^{2n}|a_{e_r}|\right)
\mathcal W_k(e_1,\ldots,e_{2n})^4.
\tag{7}
\]

Fix four pairings \(\pi_1,\ldots,\pi_4\). Apply Hölder with four equal exponents to their products, in the finite measure with mass \(\prod_r|a_{e_r}|\). Each resulting fourth-power sum factors over the \(n\) disjoint pairs of its pairing. Consequently, with

\[
\mathcal Q_4(a)=\sum_{e,f}|a_ea_f|k(e,f)^4,
\]

one obtains

\[
\sum_{e_1,\ldots,e_{2n}}\prod_r|a_{e_r}|
\prod_{j=1}^4\prod_{\{r,s\}\in\pi_j}k(e_r,e_s)
\le\mathcal Q_4(a)^n.
\tag{8}
\]

No positivity of \(k\) as an operator is needed. For each fixed edge, at distance zero there are at most twelve incident edges. At distance \(r\ge1\), the two endpoint cube shells give at most \(48r^2+4\) vertices and hence at most \(288r^2+24\) incident edges. Thus

\[
\sup_e\sum_fk(e,f)^4\le\mathcal B,
\qquad \mathcal Q_4(a)\le\mathcal B\|a\|_2^2.
\tag{9}
\]

There are \((2n-1)!!\) pairings of \(2n\) labels. Equations (7)–(9) prove

\[
\mathbb E|X_2(a)|^{2n}
\le4^{4n}[(2n-1)!!]^4
(\mathcal B\|a\|_2^2)^n,
\qquad
\|X_2(a)\|_{2n}
\le16(2n)^2\sqrt{\mathcal B}\|a\|_2.
\tag{10}
\]

The last step uses \((2n-1)!!\le(2n)^n\). The spatial gain comes from four raw-spin pairing layers: their Hölder reduction contains \(k^4\), which is summable in three dimensions.

## Remaining replica factors and tail

For a replica set \(A\) of size \(q\in\{2,3,4\}\), condition on any \(q-2\) of its replicas. The remaining two centered factors are exactly of the form (10), with random coefficients bounded by \(2^{q-2}|a_e|\), since \(|\xi_e|\le2\). This gives, for even \(p\ge2\),

\[
\left\|\sum_ea_e\prod_{j\in A}\xi_e^{(j)}\right\|_p
\le16\,2^{q-2}p^2\sqrt{\mathcal B}\|a\|_2.
\tag{11}
\]

The means in (1) have absolute value at most one and are deterministic. Minkowski over the six size-two, four size-three, and one size-four terms costs the factor \(6+4\cdot2+1\cdot4=18\). This proves (3). For real \(p\ge2\), choose the smallest even integer \(p'\ge p\); then \(p'\le2p\), proving the stated factor-four extension. Applying it to differences of finite truncations proves the \(\ell^2\) completion.

For \(A_a=1152\sqrt{\mathcal B}\|a\|_2>0\), Markov's inequality gives the explicit tail consequence

\[
\mathbb P(|H_a|\ge eA_ax^2)\le e^{-x},\qquad x\ge2.
\tag{12}
\]

Thus a stretched exponential of \(\sqrt{|H_a|/\|a\|_2}\) is integrable with uniform constants. This statement does not assert an ordinary exponential bound at a scale proportional to \(\|a\|_2\). For a fixed finite support the observable is bounded, but that elementary fact gives no such uniform scale.

The proof starts in finite free subgraphs. The constants use only the canonical critical propagator. For every fixed finite edge set, local convergence and convergence of its actual means pass each finite moment inequality to the canonical law. This passage does not construct an infinite conditional allocation measure or interchange conditioning on an infinite allocation with a volume limit.

## Actual source-law transport

Let \(\nu\) be a probability law on the four physical replicas with density \(L\) to \(\mathbb V_J=\mu_J^{\otimes4}\), and assume

\[
0\le L\le e^\eta,\qquad \mathbb E_{\mathbb V_J}L=1,\qquad \eta\ge0.
\]

For any real \(q\ge1\) and even integer \(p\ge q\), Hölder gives

\[
\|H_a\|_{L^q(\nu)}\le e^{\eta/p}\|H_a\|_{L^p(\mathbb V_J)}.
\]

For \(p>q\), use the density exponent \(p/(p-q)\) and \(\mathbb E L^{p/(p-q)}\le e^{\eta q/(p-q)}\); the case \(p=q\) follows directly from the density ceiling. Choose the smallest even \(p\ge\max\{2,q+\eta\}\). Then \(p\le q+\eta+2\le3(q+\eta)\) and \(e^{\eta/p}\le e\). For the first moment alone, the slightly sharper choice \(p\ge\max\{2,\eta\}\) gives

\[
\boxed{\quad
\|H_a\|_{L^q(\nu)}\le C\sqrt{\mathcal B}\,(q+\eta)^2\|a\|_2,
\quad q\ge1,
\qquad
\mathbb E_\nu|H_a|
\le288e\sqrt{\mathcal B}\,(\eta+2)^2\|a\|_2.
\quad}
\tag{13}
\]

One may take \(C=2592e\). The input is a density ceiling, not merely relative entropy \(D(\nu\Vert\mathbb V_J)\le\eta\).

For the original positive four-source parity law, use the actual lift from [the parity construction](../work/charged-cut-parity-response.md#positive-source-law-and-entropy):

\[
L_R^{\rm src}=\frac{P_R(p)}{\bar c_R},\qquad
0\le P_R\le1,\qquad
\bar c_R=\frac{D_R}{2A_R}>0,
\qquad \eta_R=\log\frac1{\bar c_R}.
\tag{14}
\]

This lift retains the vacuum conditional law given parity. At the original critical endpoint, the accepted source lower bound gives \(\eta_R\le6\log R+C\). For any family \(a=a^{(R)}\) supported on the original \(O(R^3)\)-edge window with \(\sup_R\|a^{(R)}\|_\infty<\infty\), (13) therefore yields the following estimate, with \(C\) depending on that uniform bound:

\[
\boxed{\quad
\mathbb E_{\widehat\mu_R}|H_a|
\le C R^{3/2}(1+\log R)^2
=o(R^2\log R).
\quad}
\tag{15}
\]

Every source weight, physical profile, and observation in this assertion is unchanged. At a cooled parameter the same proof uses its actual nonnegative background and retains \(\eta_R(u)=\eta_R(0)+L_R(u)\), where \(L_R(u)=\log[D_R(0)/D_R(u)]\) is the original thermal loss. The available fan cap can also be used, but (15)'s logarithmic factor is specifically the critical endpoint statement.

For the local thermal-score application, let \(d\) be a finitely supported real edge field and retain the notation of [the local score theorem](../work/parity-local-score.md#local-parity-score-and-information-loss):

\[
T_d=\sum_ed_e\sum_{j=1}^4\xi_e^{(j)},\qquad
Z_d=\sum_e\frac{d_e}{m_e^3}(p_e-m_e^4),\qquad
S_d^\pi=\mathbb E_{\mathbb V_J}(T_d\mid p).
\]

Statements (16)–(17) concern this finitely supported \(d\). The \(\ell^2\) completion of \(H_a\) does not by itself construct \(T_d\) for arbitrary \(\ell^2\) coefficients.

On backgrounds with \(m_e\ge m_->0\) on the source support, set \(a_e=d_e/m_e^3\). The exact decomposition is \(Z_d=T_d+H_a\), so \(S_d^\pi-Z_d=-\mathbb E(H_a\mid p)\). Since the source density in (14) is parity-measurable and its lift preserves the conditional vacuum law, conditional Jensen and (13) give

\[
\boxed{\quad
\|S_d^\pi-Z_d\|_{L^q(\mu_R)}
\le\|H_{d/m^3}\|_{L^q(\widehat\mu_R)}
\le C(q+\eta_R)^2\|d/m^3\|_2,\qquad q\ge1.
\quad}
\tag{16}
\]

There is an exact source-weighted projection identity as well. Since \(Z_d\) is parity-measurable,

\[
\mathbb E_{\mathbb V_J}(H_a^2\mid p)
=(S_d^\pi-Z_d)^2+\operatorname{Var}_{\mathbb V_J}(T_d\mid p).
\]

Multiply this pointwise identity by the actual parity density and use (13) at \(q=2\). This proves

\[
\boxed{\quad
\mathbb E_{\mu_R}\left[(S_d^\pi-Z_d)^2
+\operatorname{Var}_{\mathbb V_J}(T_d\mid p)\right]
=\mathbb E_{\widehat\mu_R}H_{d/m^3}^2
\le C\|d/m^3\|_2^2(1+\eta_R)^4.
\quad}
\tag{17}
\]

The conditional variance in (17) remains the one defined in the matching vacuum, now averaged under the actual source parity law. It is not asserted to be a conditional variance for a newly defined physical source Gibbs dynamics.

The original critical and cooled couplings have a uniform positive lower bound, hence so do these bond means by GKS. For the original bounded thermal coefficients, (16) has the critical first-moment scale in (15), and (17) has bound \(CR^3(1+\log R)^4\). Equation (16) also bounds the difference of the corresponding source-law means. Neither estimate reduces the separate allowance for the full one-replica thermal score \(T_d\) or proves a sign for the exact conditional-kernel term in the original thermal identity.

## Scope and provenance

Two independent-replica symmetrizations provide the spatial cancellation; covariance summability alone would not prove (3). A raw centered-energy Wick assertion is unnecessary. The allocation step here requires nonnegative physical couplings, so no extension to arbitrary signed backgrounds is included. The original physical critical and cooled models satisfy this requirement. Neither the all-moment bound nor the actual-source consequence identifies a new scaling limit, improves the full response bound by itself, or gives a nonzero continuum fourth amplitude.

The `replica_diagram` branch proposed the allocation symmetrization, four-pairing Hölder reduction, and the improvement obtained by conditioning all but two replica factors. The `contact_skeptic` author independently reconstructed those steps, constants, and the actual density transport before writing this source. The coordinating author requested the general transported-moment formulation (13), and the `slice_markov` branch proposed the source-weighted projection consequence (17), which the source author reconstructed. A parallel `centered_energy_moment` investigation identified why ordinary centered-bond covariance Wick domination is not an available substitute and independently found a Gaussian-chaos symmetrization route. These are development contributions, not independent actual-file reviews. The completed [nonparticipating full review](replica-remainder-moment-review.md) passes all seventeen equations, including the explicit uniform-coefficient and finite-thermal-support qualifications.

The [canonical local-score consolidation](../work/parity-local-score.md#higher-replica-remainder-moments-and-actual-source-transport) preserves this complete proof with labels (M1)–(M17), as checked by the separate [correspondence audit](parity-remainder-integration-review.md). No old proof, test, numerical scan, or verifier was rerun for this addition.
