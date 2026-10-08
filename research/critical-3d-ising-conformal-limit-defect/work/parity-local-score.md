# A local parity score with bounded information loss

Research date: 2026-10-08. Four independent Ising replicas admit an exact local three-replica representation after their site parity is fixed. The parity marginal itself need not be a nearest-neighbor Markov field: a free four-cycle already supplies a strict counterexample. Nevertheless, for positive couplings bounded below, its actual thermal score is approximated in the matching parity law by an explicit local bond observable, with squared error bounded by a spatial \(\ell^2\) budget. The information lost by observing parity has the same bound.

The matching-law estimate uses the exact replica-order decomposition and the accepted critical signed energy comparison. The complete additions below prove every remainder moment with a quadratic moment-order bound at ferromagnetic backgrounds, then use the actual source density ceiling to transport the local-score error and the vacuum conditional variance. They also identify a nonpositive pair-covariance contribution to the mean kernel response, with a globally square-summable compensated error. Covariance summability alone supplies none of these stronger conclusions.

## Conditional representation and finite energy

On a finite free graph let \(Z_J=\sum_\sigma\exp(\sum_eJ_e\sigma_e)\), where \(\sigma_e=\sigma_x\sigma_y\) for \(e=xy\). Take four independent replicas and set
\[
p_x=\prod_{j=1}^4\sigma_x^{(j)},\qquad p_e=p_xp_y.
\]
For fixed \(p\), retain the first three spin configurations \(s^1,s^2,s^3\) and write \(\xi_e^j=s_x^js_y^j\). The fourth is uniquely determined by \(\sigma_x^{(4)}=p_xs_x^1s_x^2s_x^3\). Thus the exact finite marginal is
\[
\boxed{
\pi_J(p)=Z_J^{-4}
\sum_{s^1,s^2,s^3}
\exp\!\left[
\sum_eJ_e(\xi_e^1+\xi_e^2+\xi_e^3+p_e\xi_e^1\xi_e^2\xi_e^3)
\right].
}
\tag{1}
\]
There is no missing spin-count factor: the change of coordinates is bijective, and at \(J=0\) the right side is \(2^{-|V|}\). The exponent is local on the graph in these three hidden replica variables. Summing them is not a locality theorem for the marginal log density.

For \(|J_e|\le\beta_c\) on a cubic subgraph or in a canonical cubic state, condition first on all four physical configurations outside one vertex \(x\). The four remaining spins are conditionally independent with means \(\tanh h_x^j\), where \(|h_x^j|\le6\beta_c\). Their product has conditional mean \(\prod_j\tanh h_x^j\). Conditioning further down to the other parity spins therefore gives
\[
\boxed{
\frac{1-\tanh^4(6\beta_c)}2
\le\pi_J(p_x=\pm1\mid p_{\{x\}^c})
\le\frac{1+\tanh^4(6\beta_c)}2.
}
\tag{2}
\]
This is a bound on either conditional probability, almost surely, including conditioning on the entire exterior parity field. Finite partial conditioning satisfies it as well. It follows from the product DLR kernel, not from a Gibbs or Markov assertion about \(\pi_J\).

## Exact score and Hessian

Let \(\mathbb V_J=\mu_J^{\otimes4}\), let \(\mathscr P=\sigma(p_x:x\in\mathbb Z^3)\), and take finitely supported real edge fields \(d,f\). Write
\[
Y_e^{(j)}=\sigma_e^{(j)},\qquad m_e=\mu_JY_e,\qquad
T_d=\sum_ed_e\sum_{j=1}^4(Y_e^{(j)}-m_e),
\qquad C_{ef}=\operatorname{Cov}_{\mu_J}(Y_e,Y_f).
\]
The finite physical coupling change \(J\mapsto J+td\) has projected density
\[
\frac{d\pi_{J+td}}{d\pi_J}
=\frac{\mathbb E_{\mathbb V_J}[e^{tT_d}\mid\mathscr P]}
{\mathbb E_{\mathbb V_J}e^{tT_d}}.
\]
The finite-density formula defines every expression here; for an admissible critically dominated change it is the canonical changed parity marginal. The source is bounded, so differentiation at the origin gives the actual parity score
\[
\boxed{
S_d^\pi=\mathbb E_{\mathbb V_J}[T_d\mid\mathscr P],\qquad
I_\pi(d)=\mathbb E_\pi(S_d^\pi)^2,\qquad
V_d:=\operatorname{Var}_{\mathbb V_J}T_d
=4\sum_{e,f}d_ed_fC_{ef}.
}
\tag{3}
\]
The mixed log-density derivative likewise equals
\[
\boxed{
\left.\partial_t\partial_u
\log\frac{d\pi_{J+td+uf}}{d\pi_J}\right|_{t=u=0}
=\operatorname{Cov}_{\mathbb V_J}(T_d,T_f\mid\mathscr P)
-4\sum_{e,g}d_ef_gC_{eg}.
}
\tag{4}
\]
The conditional covariance in (4) is a random quantity. Its average, not its pointwise value, will receive the bound below.

## Replica-order remainder

Put \(\zeta_e^{(j)}=Y_e^{(j)}-m_e\), and define
\[
H_e=\prod_{j=1}^4Y_e^{(j)}-m_e^4
-m_e^3\sum_{j=1}^4\zeta_e^{(j)}
=\sum_{\substack{A\subset\{1,2,3,4\}\\|A|\ge2}}
m_e^{4-|A|}\prod_{j\in A}\zeta_e^{(j)}.
\tag{5}
\]
Each summand has zero mean. Two summands with different replica sets are orthogonal, even at different edges: some replica then occurs once and its factor is centered. Matching replica sets of size \(j\) give \(C_{ef}^j\). Consequently
\[
\boxed{
\begin{aligned}
\operatorname{Cov}(H_e,H_f)
&=6m_e^2m_f^2C_{ef}^2+4m_em_fC_{ef}^3+C_{ef}^4\\
&=C_{ef}^2[(C_{ef}+2m_em_f)^2+2m_e^2m_f^2],
\end{aligned}
\qquad
0\le\operatorname{Cov}(H_e,H_f)\le11C_{ef}^2.
}
\tag{6}
\]
The last bound uses \(|m_e|,|C_{ef}|\le1\). In particular the remainder has nonnegative two-point covariances even for signed backgrounds. It is also orthogonal to every centered observable of one replica alone, since every term in (5) contains at least one other centered replica factor.

The [actual-source sign analysis](parity-source-remainder-sign.md) proves a nonnegative remainder mean with an explicit nonlinear lower bound for every even character on trees, and gives a strictly positive four-cycle calibration. Its conditional-covariance and pendant construction also gives a negative mean with four distinct source marks on a strongly coupled noncubic graph. These finite results leave the original cubic critical source sign open.

Let \(\operatorname{dist}_\infty(e,f)\) mean minimum endpoint distance and \(K=K_{\rm IR}\ge1\). In every canonical zero-field background \(|J_e|\le\beta_c\), the accepted [signed energy product bound](signed-energy-product.md) and critical infrared bound imply
\[
|C_{ef}|\le\frac{8K^2}{(1+\operatorname{dist}_\infty(e,f))^2}.
\]
For zero separation use \(|C_{ef}|\le1\); otherwise the coefficient-one product theorem gives \(2K^2/\operatorname{dist}_\infty(e,f)^2\). It follows from (6) that
\[
0\le\operatorname{Cov}(H_e,H_f)
\le\frac{704K^4}{(1+\operatorname{dist}_\infty(e,f))^4}.
\]
The last kernel is summable over cubic edges. One explicit uniform constant is
\[
C_{\rm lat}=12+312\left(\frac{\pi^2}{6}-1\right),\qquad
C_H=704K^4C_{\rm lat}.
\]
Indeed at distance zero there are at most twelve incident edges; at integer distance \(r\ge1\), the two endpoint cubes have at most \(48r^2+4\) shell sites, hence at most \(288r^2+24\) incident edges. Divide by \((1+r)^4\) and bound both summands by their coefficient times \((1+r)^{-2}\). Schur's estimate, or \(2|a_ea_f|\le a_e^2+a_f^2\), gives
\[
\boxed{
\operatorname{Var}_{\mathbb V_J}\!\left(\sum_ea_eH_e\right)
\le C_H\sum_ea_e^2
}
\tag{7}
\]
for every finite real edge field \(a\). The same bound makes the centered sum well defined in \(L^2\) for every \(a\in\ell^2\), by finite-support completion. Equation (7) alone gives no exponential moment conclusion; the separate moment argument below supplies a stretched-exponential tail at ferromagnetic backgrounds.

## Local parity score and information loss

Now assume the actual physical background is ferromagnetic, with \(J_e\ge J_->0\) on the source support and \(J_e\le\beta_c\) everywhere. GKS comparison with one isolated bond gives \(m_e\ge\tanh J_-\) on that support. This covers the original critical state and every original finite-window cooling background with \(J_-=\beta_c/2\).

Define the explicit centered, parity-measurable local bond statistic
\[
Z_d=\sum_e\frac{d_e}{m_e^3}(p_e-m_e^4),
\qquad
H_{d/m^3}=\sum_e\frac{d_e}{m_e^3}H_e,\qquad
V_H=\operatorname{Var}H_{d/m^3}.
\]
Equation (5) gives \(Z_d=T_d+H_{d/m^3}\). Conditional expectation and conditional variance then prove
\[
\boxed{
\|S_d^\pi-Z_d\|_{L^2(\pi)}^2\le V_H,\qquad
0\le V_d-I_\pi(d)
=\mathbb E\operatorname{Var}(T_d\mid\mathscr P)
\le V_H
\le C_H\sum_e\frac{d_e^2}{m_e^6}.
}
\tag{8}
\]
The first difference is \(-\mathbb E[H_{d/m^3}\mid\mathscr P]\). Since \(Z_d\) is parity-measurable,
\[
T_d-\mathbb E[T_d\mid\mathscr P]
=-H_{d/m^3}+\mathbb E[H_{d/m^3}\mid\mathscr P].
\]
This proves the information-loss bound and the exact budget
\[
\|S_d^\pi-Z_d\|_2^2+[V_d-I_\pi(d)]=V_H.
\]
Thus the mean conditional covariance in (4) has a spatially bounded quadratic form:
\[
\mathbb E_\pi\operatorname{Var}(T_d\mid\mathscr P)
\le C_H\tanh(J_-)^{-6}\|d\|_2^2.
\]
There is no corresponding pointwise conditional bound asserted.

Orthogonality of the replica orders gives \(\operatorname{Cov}(T_d,H_{d/m^3})=0\). Therefore \(\operatorname{Var}Z_d=V_d+V_H\) and, because \(Z_d\) is observed, \(\operatorname{Cov}(S_d^\pi,Z_d)=V_d\). Projection onto this one local statistic sharpens (8):
\[
\boxed{
I_\pi(d)\ge\frac{V_d^2}{V_d+V_H},\qquad
V_d-I_\pi(d)\le\frac{V_dV_H}{V_d+V_H}\le V_H.
}
\tag{9}
\]
When both variances vanish, the quotient is interpreted as zero. This gives an explicit local statistic attaining the displayed fraction of the full four-replica information, not just an existence claim about conditional expectation.

For bounded coefficients on an \(O(R^3)\)-edge window, the squared score error and Fisher loss are \(O(R^3)\), while the score error itself is \(O(R^{3/2})\). A relative information-loss conclusion requires \(V_d\gg\|d/m^3\|_2^2\); no such critical growth lower bound is assumed. The coefficients \(m_e\) in \(Z_d\) are the actual background means and may depend on the global background.

The separate [conditional information floor](parity-conditional-information-floor.md#conditional-variance-theorem) proves \(\operatorname{Var}_{\mathbb V_J}(T_d\mid p)\ge c_*\|d\|_2^2\) almost surely, with \(c_*=e^{-88\beta_c}/18\), for each finitely supported real \(d\) and \(|J_e|\le\beta_c\). Its vacuum average therefore has the same \(\ell^2\) order as the upper bound in (8) in the positive-coupling regime used here. The pointwise lower bound also survives averaging under the unchanged original source parity law.

## A finite-cycle locality obstruction

The finite representation (1) does not make the parity marginal nearest-neighbor Markov. Consider the free four-cycle \(1-2-3-4-1\) with all couplings \(J>0\), including \(J=\beta_c\). Put \(t=\tanh J\), \(D=1+t^4\), and
\[
A=\left[\frac{t(1+t^2)}D\right]^4,\qquad
B=\left[\frac{2t^2}D\right]^4.
\]
The Ising high-temperature expansion gives adjacent spin correlation \(t(1+t^2)/D\), opposite spin correlation \(2t^2/D\), and four-spin moment \(2t^2/D\). Four-replica independence raises each moment to the fourth power. Fourier inversion therefore gives exactly
\[
16\pi_J(p)=1+
A(p_1p_2+p_2p_3+p_3p_4+p_4p_1)
+B(p_1p_3+p_2p_4+p_1p_2p_3p_4).
\tag{10}
\]
Condition on \(p_2=p_4=+1\). The four remaining unnormalized weights at \((p_1,p_3)=(++),(--),(+-),(-+)\) are
\[
1+3B+4A,\quad1+3B-4A,\quad1-B,\quad1-B.
\]
Their independence determinant is
\[
\boxed{
8(B+B^2-2A^2)
=\frac{16t^8(1-t^2)^4
(7+20t^2+42t^4+20t^6+7t^8)}
{(1+t^4)^8}>0.
}
\tag{11}
\]
All weights are positive because the original finite law is positive. Nonadjacent sites \(1,3\) are therefore conditionally dependent even after their separating physical neighbors are fixed. This rules out a nearest-neighbor Gibbs description of the parity marginal on that same graph. It does not rule out a longer-range Gibbs description, quasilocality of the full-lattice parity marginal, or an approximation such as (8).

## Higher-replica remainder moments and actual source transport

Research date: 2026-10-08. The higher-replica energy remainder has every spatially weighted moment with a uniform quadratic dependence on the moment order. Two auxiliary copies and the accepted allocation inequality convert the centered bond factors into raw-spin pairing diagrams; four pairing layers give a summable kernel in three dimensions. The actual source density ceiling then transports this remainder with allowance \(O(R^{3/2}\log^2R)\) at criticality, improving its separate \(O(R^2\log R)\) allowance.

The proof applies to the original ferromagnetic critical state and the original cooled backgrounds. It does not assume a Wick inequality for centered energy variables, infer ordinary exponential concentration from covariance summability, or lower-bound the full thermal response. The leading one-replica score is a different term.

### Actual field and theorem

Let \(\mu_J\) be a zero-field canonical cubic Ising law with \(0\le J_e\le\beta_c\). The same statements hold in finite free cubic subgraphs. Take four independent copies and write

\[
Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)},\qquad
m_e=\mu_JY_e,\qquad \xi_e^{(j)}=Y_e^{(j)}-m_e,
\]

\[
H_e=\sum_{\substack{A\subset\{1,2,3,4\}\\|A|\ge2}}
m_e^{4-|A|}\prod_{j\in A}\xi_e^{(j)},
\qquad H_a=\sum_ea_eH_e.
\tag{M1}
\]

This is the exact remainder in [the local parity score theorem](parity-local-score.md#replica-order-remainder). Initially \(a\) is a finite real edge field. Let \(K=K_{\rm IR}\ge1\), set

\[
k(e,f)=\frac{2K}{1+\operatorname{dist}_\infty(e,f)},\qquad
C_{\rm lat}=12+312\left(\frac{\pi^2}{6}-1\right),\qquad
\mathcal B=(2K)^4C_{\rm lat},
\tag{M2}
\]

where edge distance is minimum endpoint distance. Then for every even integer \(p\ge2\),

\[
\boxed{\quad
\|H_a\|_{L^p(\mu_J^{\otimes4})}
\le288\sqrt{\mathcal B}\,p^2\|a\|_2.
\quad}
\tag{M3}
\]

For every real \(p\ge2\), the same assertion holds with \(1152\) in place of \(288\). Constants are independent of support, free volume, and the particular nonnegative critically dominated background. Finite truncations consequently define \(H_a\) for every \(a\in\ell^2(E)\), with convergence in every finite \(L^p\).

### Symmetrization of two centered factors

For two independent physical copies define

\[
X_2(a)=\sum_ea_e\xi_e^{(1)}\xi_e^{(2)}.
\]

Add an independent copy of each of these replicas, write \(D_e^{(j)}=Y_e^{(j)}-Y_e^{(j')}\), and put \(\widetilde X_2(a)=\sum_ea_eD_e^{(1)}D_e^{(2)}\). Independence of the two auxiliary copies gives

\[
X_2(a)=\mathbb E\bigl[\widetilde X_2(a)\mid
\sigma^{(1)},\sigma^{(2)}\bigr],\qquad
\mathbb E|X_2(a)|^{2n}\le\mathbb E|\widetilde X_2(a)|^{2n}.
\tag{M4}
\]

This Jensen step centers the bond variables before a positive diagram bound is used. There is no assertion that centered bond moments themselves obey the Gaussian covariance pairing inequality.

For one independent Ising pair, set \(s_x=(\sigma_x+\sigma'_x)/2\), \(d_x=(\sigma_x-\sigma'_x)/2\), and \(\mathcal A=\{x:s_x\ne0\}\). Its bond difference is

\[
D_e=2(s_{e_-}d_{e_+}+d_{e_-}s_{e_+}).
\tag{M5}
\]

This is the accepted [two-layer allocation law](replica-localization.md#two-layer-theorem) with on-site coupling zero. Conditional on \(\mathcal A\), the two colors are independent zero-field ferromagnets on their induced graphs. The allocation law satisfies the FKG lattice condition. The [all-order color argument](line-moment-bound.md#folded-insertion) applies to any even number of insertions, with every touched vertex retained in its occupancy indicator, including even multiplicities.

Explicitly, each orientation term in a product of \(2n\) factors (M5) has \(2n\) factors of each color. Its conditional first-color moment is nonnegative and increasing in \(\mathcal A\), and its second-color moment is nonnegative and decreasing. Allocation FKG bounds their product expectation by the product of their marginal expectations. If a physical vertex is required in both colors the term vanishes; the bound remains valid. Odd color moments vanish, while repeated labels are treated by the occupancy indicators.

Expand either marginal color moment through \(s=(\sigma+\sigma')/2\) or \(d=(\sigma-\sigma')/2\), taking absolute values only after this expansion. The coefficient sum is one. Raw-spin moments on the two disjoint physical copies satisfy the accepted ferromagnetic Gaussian pairing inequality, with repeated labels allowed. Their pair functions are either the actual single-copy propagator or zero across copies, and are bounded by the critical propagator. Every selected endpoint pair from edges \(e,f\) is therefore bounded by \(k(e,f)\).

For the labelled pairing sum

\[
\mathcal W_k(e_1,\ldots,e_{2n})
=\sum_{\pi\in\mathcal P_2(2n)}
\prod_{\{r,s\}\in\pi}k(e_r,e_s),
\]

the orientation count \(2^{2n}\) and the coefficient \(2^{2n}\) in (M5) give the safe bound

\[
\boxed{\quad
0\le\mathbb E\prod_{r=1}^{2n}D_{e_r}
\le4^{2n}\mathcal W_k(e_1,\ldots,e_{2n})^2.
\quad}
\tag{M6}
\]

All comparisons use propagators at the original critically dominated physical couplings. The induced color coupling \(2J\) is not substituted into the critical infrared bound.

### Four pairing layers

The two difference fields in (M4) are independent. Expanding the even weighted power, replacing coefficient products by their absolute values, and using (M6) in each field gives

\[
\mathbb E|X_2(a)|^{2n}
\le4^{4n}\sum_{e_1,\ldots,e_{2n}}
\left(\prod_{r=1}^{2n}|a_{e_r}|\right)
\mathcal W_k(e_1,\ldots,e_{2n})^4.
\tag{M7}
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
\tag{M8}
\]

No positivity of \(k\) as an operator is needed. For each fixed edge, at distance zero there are at most twelve incident edges. At distance \(r\ge1\), the two endpoint cube shells give at most \(48r^2+4\) vertices and hence at most \(288r^2+24\) incident edges. Thus

\[
\sup_e\sum_fk(e,f)^4\le\mathcal B,
\qquad \mathcal Q_4(a)\le\mathcal B\|a\|_2^2.
\tag{M9}
\]

There are \((2n-1)!!\) pairings of \(2n\) labels. Equations (M7)–(M9) prove

\[
\mathbb E|X_2(a)|^{2n}
\le4^{4n}[(2n-1)!!]^4
(\mathcal B\|a\|_2^2)^n,
\qquad
\|X_2(a)\|_{2n}
\le16(2n)^2\sqrt{\mathcal B}\|a\|_2.
\tag{M10}
\]

The last step uses \((2n-1)!!\le(2n)^n\). The spatial gain comes from four raw-spin pairing layers: their Hölder reduction contains \(k^4\), which is summable in three dimensions.

### Remaining replica factors and tail

For a replica set \(A\) of size \(q\in\{2,3,4\}\), condition on any \(q-2\) of its replicas. The remaining two centered factors are exactly of the form (M10), with random coefficients bounded by \(2^{q-2}|a_e|\), since \(|\xi_e|\le2\). This gives, for even \(p\ge2\),

\[
\left\|\sum_ea_e\prod_{j\in A}\xi_e^{(j)}\right\|_p
\le16\,2^{q-2}p^2\sqrt{\mathcal B}\|a\|_2.
\tag{M11}
\]

The means in (M1) have absolute value at most one and are deterministic. Minkowski over the six size-two, four size-three, and one size-four terms costs the factor \(6+4\cdot2+1\cdot4=18\). This proves (M3). For real \(p\ge2\), choose the smallest even integer \(p'\ge p\); then \(p'\le2p\), proving the stated factor-four extension. Applying it to differences of finite truncations proves the \(\ell^2\) completion.

For \(A_a=1152\sqrt{\mathcal B}\|a\|_2>0\), Markov's inequality gives the explicit tail consequence

\[
\mathbb P(|H_a|\ge eA_ax^2)\le e^{-x},\qquad x\ge2.
\tag{M12}
\]

Thus a stretched exponential of \(\sqrt{|H_a|/\|a\|_2}\) is integrable with uniform constants. This statement does not assert an ordinary exponential bound at a scale proportional to \(\|a\|_2\). For a fixed finite support the observable is bounded, but that elementary fact gives no such uniform scale.

The proof starts in finite free subgraphs. The constants use only the canonical critical propagator. For every fixed finite edge set, local convergence and convergence of its actual means pass each finite moment inequality to the canonical law. This passage does not construct an infinite conditional allocation measure or interchange conditioning on an infinite allocation with a volume limit.

### Actual source-law transport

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
\tag{M13}
\]

One may take \(C=2592e\). The input is a density ceiling, not merely relative entropy \(D(\nu\Vert\mathbb V_J)\le\eta\).

For the original positive four-source parity law, use the actual lift from [the parity construction](charged-cut-parity-response.md#positive-source-law-and-entropy):

\[
L_R^{\rm src}=\frac{P_R(p)}{\bar c_R},\qquad
0\le P_R\le1,\qquad
\bar c_R=\frac{D_R}{2A_R}>0,
\qquad \eta_R=\log\frac1{\bar c_R}.
\tag{M14}
\]

This lift retains the vacuum conditional law given parity. At the original critical endpoint, the accepted source lower bound gives \(\eta_R\le6\log R+C\). For any family \(a=a^{(R)}\) supported on the original \(O(R^3)\)-edge window with \(\sup_R\|a^{(R)}\|_\infty<\infty\), (M13) therefore yields the following estimate, with \(C\) depending on that uniform bound:

\[
\boxed{\quad
\mathbb E_{\widehat\mu_R}|H_a|
\le C R^{3/2}(1+\log R)^2
=o(R^2\log R).
\quad}
\tag{M15}
\]

Every source weight, physical profile, and observation in this assertion is unchanged. At a cooled parameter the same proof uses its actual nonnegative background and retains \(\eta_R(u)=\eta_R(0)+L_R(u)\), where \(L_R(u)=\log[D_R(0)/D_R(u)]\) is the original thermal loss. The available fan cap can also be used, but (M15)'s logarithmic factor is specifically the critical endpoint statement.

For the local thermal-score application, let \(d\) be a finitely supported real edge field and retain the notation of [the local score theorem](parity-local-score.md#local-parity-score-and-information-loss):

\[
T_d=\sum_ed_e\sum_{j=1}^4\xi_e^{(j)},\qquad
Z_d=\sum_e\frac{d_e}{m_e^3}(p_e-m_e^4),\qquad
S_d^\pi=\mathbb E_{\mathbb V_J}(T_d\mid p).
\]

Statements (M16)–(M17) concern this finitely supported \(d\). The \(\ell^2\) completion of \(H_a\) does not by itself construct \(T_d\) for arbitrary \(\ell^2\) coefficients.

On backgrounds with \(m_e\ge m_->0\) on the source support, set \(a_e=d_e/m_e^3\). The exact decomposition is \(Z_d=T_d+H_a\), so \(S_d^\pi-Z_d=-\mathbb E(H_a\mid p)\). Since the source density in (M14) is parity-measurable and its lift preserves the conditional vacuum law, conditional Jensen and (M13) give

\[
\boxed{\quad
\|S_d^\pi-Z_d\|_{L^q(\mu_R)}
\le\|H_{d/m^3}\|_{L^q(\widehat\mu_R)}
\le C(q+\eta_R)^2\|d/m^3\|_2,\qquad q\ge1.
\quad}
\tag{M16}
\]

There is an exact source-weighted projection identity as well. Since \(Z_d\) is parity-measurable,

\[
\mathbb E_{\mathbb V_J}(H_a^2\mid p)
=(S_d^\pi-Z_d)^2+\operatorname{Var}_{\mathbb V_J}(T_d\mid p).
\]

Multiply this pointwise identity by the actual parity density and use (M13) at \(q=2\). This proves

\[
\boxed{\quad
\mathbb E_{\mu_R}\left[(S_d^\pi-Z_d)^2
+\operatorname{Var}_{\mathbb V_J}(T_d\mid p)\right]
=\mathbb E_{\widehat\mu_R}H_{d/m^3}^2
\le C\|d/m^3\|_2^2(1+\eta_R)^4.
\quad}
\tag{M17}
\]

The conditional variance in (M17) remains the one defined in the matching vacuum, now averaged under the actual source parity law. It is not asserted to be a conditional variance for a newly defined physical source Gibbs dynamics.

The original critical and cooled couplings have a uniform positive lower bound, hence so do these bond means by GKS. For the original bounded thermal coefficients, (M16) has the critical first-moment scale in (M15), and (M17) has bound \(CR^3(1+\log R)^4\). Equation (M16) also bounds the difference of the corresponding source-law means. Neither estimate reduces the separate allowance for the full one-replica thermal score \(T_d\) or proves a sign for the exact conditional-kernel term in the original thermal identity.

### Scope of the moment theorem

Two independent-replica symmetrizations provide the spatial cancellation; covariance summability alone would not prove (M3). A raw centered-energy Wick assertion is unnecessary. The allocation step here requires nonnegative physical couplings, so no extension to arbitrary signed backgrounds is included. The original physical critical and cooled models satisfy this requirement. Neither the all-moment bound nor the actual-source consequence identifies a new scaling limit, improves the full response bound by itself, or gives a nonzero continuum fourth amplitude.

## Cancellation in the mean parity kernel response

Research date: 2026-10-08. The mean conditional-kernel term in the original thermal identity is an explicit nonpositive pair-covariance contribution plus a spatially square-summable error. The new higher-replica moment theorem transports that error under the actual positive source law. On the original critical window its allowance is \(O(R^{3/2}\log^2R)\), smaller than the previous \(O(R^2\log R)\) allowance for the whole mean kernel term.

The improvement is one-sided for that term and two-sided for its stated compensated form. It does not give a sign without a further lower estimate, bound the two summands separately in \(\ell^2\), or improve the full thermal response by itself. The original four source weights, their independent sums, the physical background, the window, and the staircase remain fixed.

### Actual source and moment input

At one background on the original critical or cooling path, let \(\mathbb V_J=\mu_J^{\otimes4}\), let \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\), and let \(\pi_J\) be its parity marginal. All physical couplings lie in \([\beta_c/2,\beta_c]\). Retain the original deficit \(D_R>0\), source normalization \(A_R\), and Gram kernel \(P_R\) from [the positive parity construction](charged-cut-parity-response.md#positive-source-law-and-entropy). Its actual source law and vacuum-conditional lift have density

\[
\frac{d\mu_R}{d\pi_J}(p)
=\frac{d\widehat\mu_R}{d\mathbb V_J}
=\frac{P_R(p)}{\bar c_R},\qquad
0\le P_R\le1,\qquad
\bar c_R=\frac{D_R}{2A_R},\qquad
\eta_R=\log\frac1{\bar c_R}.
\tag{K1}
\]

Thus the lift preserves the vacuum conditional law given the entire parity field. Here \(\eta_R\) is the logarithm of the available density ceiling, not a replacement for the actual relative entropy. The two quantities need not be equal.

Write \(Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)}\), \(m_e=\mu_JY_e\), and

\[
H_e=\prod_{j=1}^4Y_e^{(j)}-m_e^4
-m_e^3\sum_{j=1}^4(Y_e^{(j)}-m_e),\qquad
H_a=\sum_ea_eH_e.
\]

The [new remainder moment theorem](../msg/replica-remainder-moment.md#actual-source-law-transport) proves, for every finite real edge field \(a\),

\[
\boxed{
\mathbb E_{\widehat\mu_R}|H_a|
\le\Gamma_R\|a\|_2,\qquad
\Gamma_R=C_*(\eta_R+2)^2.
}
\tag{K2}
\]

One permitted constant is \(C_*=288e\sqrt{\mathcal B}\), with \(\mathcal B=(2K_{\rm IR})^4[12+312(\pi^2/6-1)]\), as in that theorem. Its proof uses two centered replica factors, allocation FKG, and a four-pairing moment bound, followed by the actual density ceiling in (K1). Equation (K2) is not inferred from covariance summability or from a relative-entropy bound alone. It applies here because the physical background is ferromagnetic.

### Exact kernel identity

Define the physical logarithmic response, the source mean centered four-replica bond energy, and their difference by

\[
\ell_e=\partial_{J_e}\log D_R,\qquad
v_e=\mathbb E_{\widehat\mu_R}
\sum_{j=1}^4(Y_e^{(j)}-m_e),\qquad
k_e=\ell_e-v_e.
\tag{K3}
\]

The [thermal energy identity](charged-cut-parity-response.md#thermal-energy-interface), applied to a one-edge physical change, identifies \(k_e=\mathbb E_{\mu_R}[\partial_{J_e}\log P_R]\). This is a mean under the source law, with the logarithmic derivative taken on its positive support. The accepted bounded local-tilt construction defines it in the actual infinite state; no pointwise convergence of finite-volume conditionals is used. In particular, \(k_e\) is not a pointwise conditional-kernel derivative bound.

Let

\[
B_e=\sum_{\{ij\}\mid\{kl\}}
\operatorname{Cov}_{\mu_J}(M_iM_j,Y_e)
\operatorname{Cov}_{\mu_J}(M_kM_l,Y_e)\ge0.
\]

The sum contains the three unordered pairings of the four original independently smeared source observables. The [exact quartic identity](parity-spatial-response.md#exact-positive-remainder) says \(\Delta_e:=\mathbb E_{\mu_R}p_{e_-}p_{e_+}-m_e^4=m_e^3\ell_e+m_e^2B_e/D_R\). On the other hand, the defining replica decomposition of \(H_e\) gives \(\Delta_e=m_e^3v_e+\mathbb E_{\widehat\mu_R}H_e\). Subtracting these two exact identities proves

\[
\boxed{
\mathbb E_{\widehat\mu_R}H_e
=m_e^3k_e+\frac{m_e^2B_e}{D_R}.
}
\tag{K4}
\]

This step retains the vacuum-conditional source lift. It does not replace its mean by an unprojected signed clock-source insertion.

For a finite real field \(d\), define

\[
\mathcal K_d=\sum_ed_ek_e,\qquad
\mathcal B_d=\sum_e\frac{d_eB_e}{m_eD_R}.
\]

GKS gives \(m_e\ge m_-:=\tanh(\beta_c/2)>0\). Dividing (K4) by \(m_e^3\), summing, and using (K2) yield

\[
\boxed{
\mathcal K_d+\mathcal B_d
=\mathbb E_{\widehat\mu_R}H_{d/m^3},\qquad
|\mathcal K_d+\mathcal B_d|
\le\Gamma_R\|d/m^3\|_2
\le\Gamma_Rm_-^{-3}\|d\|_2.
}
\tag{K5}
\]

The coefficients in (K5) may have either sign. The term \(\mathcal B_d\) is nonnegative when \(d\ge0\). Consequently such tests obey the sharper one-sided mean-kernel estimate

\[
\boxed{\mathcal K_d\le\Gamma_R\|d/m^3\|_2.}
\tag{K6}
\]

No sign for \(\mathcal K_d\) follows from (K6).

### Global square-summable cancellation

The finite-test bound gives a global statement without an observation-volume factor:

\[
\boxed{
\left\|m^3k+\frac{m^2B}{D_R}\right\|_{\ell^2(E)}
\le\Gamma_R,\qquad
\left\|k+\frac{B}{mD_R}\right\|_{\ell^2(E)}
\le m_-^{-3}\Gamma_R.
}
\tag{K7}
\]

To justify exhaustion, put \(q_e=\mathbb E_{\widehat\mu_R}H_e\). For a finite edge set \(F\), choose the deterministic test \(a_e=q_e\mathbf1_F(e)\) in (K2). Then \(\sum_Fq_e^2\le\Gamma_R(\sum_Fq_e^2)^{1/2}\), so \(\sum_Fq_e^2\le\Gamma_R^2\). Exhaust the edge set, and use (K4). This proves summability before interpreting either infinite norm. The proof never subtracts two separately asserted \(\ell^2\) fields.

Since \(B_e\ge0\), the positive part \((k_e)_+=\max\{k_e,0\}\) is bounded pointwise by the absolute value of the compensated field in the second norm of (K7). Hence

\[
\boxed{
\|k_+\|_2\le m_-^{-3}\Gamma_R,\qquad
\#\{e:k_e>\lambda\}
\le\frac{m_-^{-6}\Gamma_R^2}{\lambda^2},
\quad\lambda>0.
}
\tag{K8}
\]

These are bounds for source-law means of conditional derivatives. They are not bounds for their pointwise positive parts before the source expectation.

### Original thermal window

For the unchanged tangent cooling, \(-\partial_uJ_e=a_e(u)\mathbf1_{W_R}(e)\), where \(a_e(u)=\tanh J_e(u)/(1-\tanh^2J_e(u))\). Let \(d_e=a_e(u)\mathbf1_{W_R}(e)\). The original response and the kernel term are

\[
\delta_R(u)=\sum_ed_e\ell_e,\qquad
\mathcal K_R(u)=\mathbb E_{\mu_{R,u}}[-\partial_u\log P_R]
=\mathcal K_d.
\]

The physical score \(T_d=\sum_ed_e\sum_j(Y_e^{(j)}-m_e)\) has source mean \(\sum_ed_ev_e\). Equation (K5) therefore gives the exact organized thermal identity

\[
\boxed{
\delta_R(u)
=\mathbb E_{\widehat\mu_{R,u}}T_d-\mathcal B_d+\varepsilon_R(u),
\qquad
\mathcal K_R(u)=-\mathcal B_d+\varepsilon_R(u),
\qquad
|\varepsilon_R(u)|\le\Gamma_R(u)\|d/m^3\|_2.
}
\tag{K9}
\]

There is no cooling-sign ambiguity: \(\delta_R=-\partial_u\log D_R=\sum_ea_e\partial_{J_e}\log D_R\), and the same positive coefficients multiply \(k_e\).

At criticality, \(\eta_R(0)\le6\log R+C\), and the bounded coefficients on the original \(O(R^3)\)-edge window satisfy \(\|d/m^3\|_2\le CR^{3/2}\). Thus

\[
\boxed{
\left|\mathcal K_R(0)+
\sum_{e\in W_R}\frac{a_cB_e}{m_eD_R}\right|
\le CR^{3/2}(1+\log R)^2
=o(R^2\log R),\qquad
\mathcal K_R(0)\le CR^{3/2}(1+\log R)^2.
}
\tag{K10}
\]

Also \(\|k_+\|_2\le C(1+\log R)^2\) on the entire edge set, not just the window. If an additional estimate makes \(\mathcal B_d\) dominate the error in (K9), then \(\mathcal K_R/\mathcal B_d\to-1\). Such domination is not established here.

At a cooled parameter, the same identities and estimates retain \(\eta_R(u)=\eta_R(0)+L_R(u)\), where \(L_R(u)=\log[D_R(0)/D_R(u)]\). The critical logarithmic allowance is not extended over the prescribed staircase by this argument.

### Scope of the kernel compensation

The new content is the exact compensation (K4)–(K5), its global \(\ell^2\) budget, the positive-part estimate, and the sharper upper allowance for the original mean conditional-kernel term. The full score mean in (K9) still has its separate \(O(R^2\log R)\) allowance at criticality. Neither \(\mathcal B_d\) nor that full score mean has a new adequate lower bound here, so their difference gives no improved full-response order or positive continuum fourth amplitude.

## Scope and provenance

Equations (1)–(11) retain the matching-law score theorem and finite-cycle obstruction. Equations (M1)–(M17) add the complete ferromagnetic remainder-moment proof and actual source transport using a bounded density ceiling; (M16)–(M17) retain finitely supported thermal fields. The source-weighted variance in (M17) is the matching-vacuum conditional variance averaged under the actual parity source, rather than Fisher information of a newly defined source family. Equations (K1)–(K10) give the exact mean-kernel compensation, its global \(\ell^2\) and positive-part bounds, and the sharper critical-window upper allowance.

The physical source profiles, independent source sums, window, and cooling staircase are unchanged. The transported remainder and compensated mean-kernel error are \(O(R^{3/2}\log^2R)\) at the critical endpoint. The separate full score mean still has its earlier allowance, so these estimates alone neither improve the full \(\delta_R\) order nor prove a sign for the mean kernel term or a nonzero continuum fourth amplitude. At cooled parameters the density ceiling retains the actual thermal loss. The signed-background covariance estimate (6)–(7) does not extend the ferromagnetic moment argument to signed backgrounds.

The separate [thermal information theorem](parity-thermal-information-transfer.md) combines these higher moments with the spatial score bound to control both directed entropy losses for finite perturbations. A single baseline conditional kernel reconstructs the full four-copy law from complete discrete parity, with vanishing total-variation error for sufficiently weak \(R^{-2}\) changes on \(O(R^3)\) edges. This does not concern reconstruction from continuum parity white noise, the positive source law, or the original cooling staircase.

The separate [source-family extension](parity-source-information-transfer.md) combines the transported remainder estimate with vacuum density control for the actual positive four-source lift. For sufficiently small fixed \(\varepsilon>0\), an initial segment of the original physical cooling of length \(\varepsilon R^{-2}\) admits reconstruction from complete parity through one critical vacuum conditional kernel, with both directed reconstruction KL divergences \(O(\varepsilon^2R^{-1}(1+\log R)^4)\) and total-variation error \(O(\varepsilon R^{-1/2}(1+\log R)^2)\). The source entropy gaps use their respective endpoint source laws, while both reconstruction directions use the same endpoint source parity law. This retains the original window and profiles and does not cover the prescribed staircase.

The local-score and orthogonal-projection consequences were reconstructed during development by the coordinating author, who contributed (9). The [complete original source](../msg/parity-local-score.md), [independent actual-file review](../msg/parity-local-score-review.md), and [original canonical promotion audit](../msg/parity-local-score-review.md#canonical-promotion-audit) retain that eleven-equation proof and its development record.

For the [seventeen-equation moment source](../msg/replica-remainder-moment.md), the `replica_diagram` branch proposed allocation symmetrization, the four-pairing Hölder reduction, and conditioning all but two replica factors. The `contact_skeptic` author independently reconstructed those steps, constants, and actual density transport. The coordinating author requested the general transported-moment formulation, and the `slice_markov` branch proposed the source-weighted projection consequence, which the source author reconstructed. A parallel `centered_energy_moment` investigation identified the limitation of centered-bond covariance Wick domination and independently found a Gaussian-chaos symmetrization route. The complete source, including its finite-support and uniform-coefficient qualifications, passed the [nonparticipating actual-file review](../msg/replica-remainder-moment-review.md).

For the [ten-equation kernel source](../msg/parity-kernel-cancellation.md), the coordinating author suggested combining the quartic identity with the local score decomposition. The source author and the `source_remainder` branch independently reconstructed the compensation, cooling signs, finite-test duality, and positive-part consequence. Its complete proof passed a separate [nonparticipating actual-file review](../msg/parity-kernel-cancellation-review.md). These derivations are development contributions; they are not presented as independent manuscript reviews.

This consolidation preserves both complete additions and their mathematical scope, with distinct M and K equation labels. The completed [nonauthor correspondence audit](../msg/parity-remainder-integration-review.md) passes all 38 equations, the complete source transfers, and the distinction between its contributor's development role and the separate nonparticipating proof reviews. No old proof, verifier, or numerical scan was rerun for the consolidation.
