# Offcritical susceptibility and native global mass

Date: 2026-10-06. Author: Lacia, source route. Under the critical power envelope stated below, the instantaneous susceptibility inequality yields a quantitative global variance drop. Combining it with [native-component-laplace.md](native-component-laplace.md) gives a positive lower quantile of the original single sourced parity component: order \(N^p\) for \(1<p<3/2\), and order \(N^{3/2}/\log N\) at \(p=3/2\). The result controls total component mass, without spatial localization or a positive meeting probability.

## Assumption and conclusion

Use the nearest-neighbor zero-field ferromagnetic Ising model on \(\mathbb Z^3\), with coupling \(\beta\) on each unordered edge and its infinite-volume free state. Write
\[
G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta,\qquad
\chi_\beta=\sum_xG_\beta(x),\qquad
B_\beta=\sum_xG_\beta(x)^2.
\]
Assume, for some fixed \(1<p\le3/2\),
\[
G_{\beta_c}(x)\le C(1+|x|)^{-p},
\qquad
\sum_xG_{\beta_c}(x)=\infty.
\tag{1}
\]
The exploration's two-sided pure power \(G_{\beta_c}(x)\asymp(1+|x|)^{-p}\) implies both conditions.

For sufficiently small \(\delta>0\),
\[
\boxed{
\chi_{\beta_c-\delta}\le
\begin{cases}
C\delta^{-(3-p)/p},&1<p<3/2,\\
C\delta^{-1}\log(1/\delta),&p=3/2.
\end{cases}}
\tag{2}
\]
Now let \(w_N\ge0\) be a nonzero finitely supported source and assume constants independent of \(N\) such that
\[
\|w_N\|_2^2\le C_wN^3,\qquad
V_c(w_N):=\sum_{a,b}w_{N,a}w_{N,b}G_{\beta_c}(b-a)
\ge v_wN^{6-p}.
\tag{3}
\]
These bounds hold for \(w_{N,x}=f(x/N)\), with a fixed nonzero nonnegative compactly supported smooth \(f\), under the two-sided critical power.

Let \(Q_{w_N}^{\mathrm{odd}}\) be the original infinite critical sourced parity law: select ordered endpoints with weights \(w_{N,a}w_{N,b}G_{\beta_c}(b-a)/V_c(w_N)\), sample the parity graph of that sourced current, and retain the complete occupied component \(C\) of the marked first endpoint. Repeated endpoints retain their marked component. There exist \(c,\eta>0\), independent of sufficiently large \(N\), such that
\[
\boxed{
Q_{w_N}^{\mathrm{odd}}\bigl(|E(C)|\ge c\,m_N\bigr)\ge\eta,
\qquad
m_N=
\begin{cases}
N^p,&1<p<3/2,\\
N^{3/2}/\log N,&p=3/2.
\end{cases}}
\tag{4}
\]
Since the cubic degree is six, the same conclusion holds for vertex mass after replacing \(c\) by \(c/3\).

## Instantaneous susceptibility inequality

The finite local input is equation (2) of [native-response-scope-review.md](native-response-scope-review.md), whose reconstruction keeps both bridge orientations. It is valid on a free finite graph with arbitrary nonnegative couplings:
\[
2F_z^2\le2\sum_aw_aF_aG_{za}^2+
\beta\sum_{\{x,y\}}J_{xy}(G_{zx}^2+G_{zy}^2)
\operatorname{Cov}(M_w^2,\sigma_x\sigma_y).
\tag{5}
\]
Here the more general notation \(K_{xy}=\beta J_{xy}\) permits a translation-invariant summable coupling, while the subsequent mass theorem uses nearest-neighbor \(J=1\).

The resulting exact lower-order inequality is
\[
\boxed{\quad
\beta B_\beta\chi_\beta'
\ge\chi_\beta(\chi_\beta-B_\beta).
\quad}
\tag{6}
\]
In particular, the bubble in (6) is the bubble at the same subcritical \(\beta\), not a critical supremum.

For the finite torus check, take \(w\equiv1\), so \(F_z=\chi\), \(V=|\Lambda|\chi\), and
\[
T_x=\sum_yJ_{xy}\operatorname{Cov}(M^2,\sigma_x\sigma_y)
=2\chi'.
\tag{7}
\]
The last equality follows from translation invariance and
\(\sum_xT_x=2V'=2|\Lambda|\chi'\).
Thus the last term in (5) is \(2\beta B\chi'\), while its first term is \(2\chi B\), proving (6).

The infinite-volume argument does not require a uniform critical torus bound. Fix \(\beta<\beta_c\). Subcritical finiteness and exponential decay for finite-range Ising are standard consequences of sharpness; see [Duminil-Copin–Tassion, Theorem 2.1](https://arxiv.org/pdf/1502.03050). Differentiation gives the absolutely convergent identity
\[
\chi_\beta'=
\sum_b\sum_{\{x,y\}}J_{xy}
\operatorname{Cov}_\beta(\sigma_0\sigma_b,\sigma_x\sigma_y).
\tag{8}
\]
Indeed, Lebowitz and translation invariance bound this nonnegative sum by \(L\chi_\beta^2\), where \(L=\sum_yJ_{0y}\). To justify differentiation through the infinite sum, choose \(\beta<\beta'<\beta_c\). The pair-product Lebowitz bound with \(G_{\beta'}\) is a summable majorant for the finite-volume derivatives throughout a neighborhood of \(\beta\). Finite-volume differentiation, followed by dominated convergence, gives (8) and its local continuity.

First pass (5), for any fixed finite source, from free boxes to the subcritical infinite state. GKS bounds finite-box two-point functions by \(G_\beta\), and Lebowitz gives a summable majorant for the edge sum. Next take \(w_R=\mathbf1_{\Lambda_R}\), increasing to one. Set
\[
C_{xy}
=\sum_{a,b}
\operatorname{Cov}_\beta(\sigma_a\sigma_b,\sigma_x\sigma_y).
\]
GKS makes every summand nonnegative, and Lebowitz gives
\[
0\le C_{xy}\le2\chi_\beta^2.
\tag{9}
\]
Consequently the source covariance increases to \(C_{xy}\); \(F_z\to\chi_\beta\); and the first sum on the right of (5) tends to \(\chi_\beta B_\beta\). Translating the first source \(a\) to zero and counting both edge orientations gives
\[
\sum_yJ_{xy}C_{xy}=2\chi_\beta'.
\tag{10}
\]
The edge term therefore tends to \(2\beta B_\beta\chi_\beta'\), proving (6). All rearrangements are justified by nonnegativity and (9).

For comparison, [Kamijima–Sakai, Proposition 2.3 and (2.5)](https://arxiv.org/pdf/2501.06592v2) display the related zero-transverse-field bound
\((1+\beta LB)\chi'\ge L\chi^2-2LB\chi\).
Their notation \(B\) in Section 2 is a critical limsup. Equation (6) is derived directly from the local finite inequality, so no substitution of \(B_\beta\) into that critical notation is assumed.

## Bubble estimate and integration

GKS and (1) give \(G_\beta\le G_{\beta_c}\). For \(R\ge1\) and \(1<p<3/2\),
\[
\begin{aligned}
B_\beta
&\le\sum_{|x|\le R}G_{\beta_c}(x)^2
+\sup_{|x|>R}G_{\beta_c}(x)\sum_xG_\beta(x)\\
&\le C R^{3-2p}+CR^{-p}\chi_\beta.
\end{aligned}
\tag{11}
\]
With \(R=\chi_\beta^{1/(3-p)}\), this yields
\[
B_\beta\le C\chi_\beta^q,\qquad
q=\frac{3-2p}{3-p}<1.
\tag{12}
\]
At \(p=3/2\), the same split with \(R=\chi_\beta^{2/3}\) gives
\[
B_\beta\le C(1+\log\chi_\beta).
\tag{13}
\]

For completeness, \(\chi_\beta\to\infty\) as \(\beta\uparrow\beta_c\) follows from (1) and continuity from below of the critical free two-point function. The latter follows by commuting two suprema:
\[
G_{\beta_c}(x)
=\sup_HG_{H,\beta_c}(0,x)
=\sup_H\sup_{\beta<\beta_c}G_{H,\beta}(0,x)
=\sup_{\beta<\beta_c}G_\beta(x),
\tag{14}
\]
where finite-volume continuity and GKS justify the middle equality. Monotone convergence then applies to the sum over \(x\).

Equations (12)–(13) imply \(B_\beta/\chi_\beta\to0\). Hence, for some \(\beta_0<\beta_c\), (6) gives
\[
\chi_\beta'\ge
\frac{\chi_\beta^2}{2\beta_cB_\beta}
\qquad(\beta_0\le\beta<\beta_c).
\tag{15}
\]
In the power case, integrate
\(\chi'\ge c\chi^{2-q}\) up to \(\beta_c\):
\[
\chi_\beta^{-(1-q)}
\ge c(1-q)(\beta_c-\beta).
\tag{16}
\]
Since \(1-q=p/(3-p)\), this proves the first line of (2).

At the endpoint, put \(H(t)=(\log t+2)/t\), so
\[
-H'(t)=\frac{1+\log t}{t^2}.
\]
Equations (13) and (15) imply
\[
\frac{\log\chi_\beta+2}{\chi_\beta}
\ge c(\beta_c-\beta).
\tag{17}
\]
As \(H\) is decreasing for \(t\ge1\), inversion gives the second line of (2), after increasing the constant.

## Deterministic global attenuation

Set \(t_c=\tanh\beta_c\). Attenuate every edge by the same high-temperature factor
\[
s=1-\varepsilon,\qquad
t_s=s\,t_c,\qquad
\beta_s=\operatorname{arctanh}(s\,t_c).
\tag{18}
\]
For small \(\varepsilon>0\),
\[
c_0\varepsilon
\le\beta_c-\beta_s
\le C_0\varepsilon.
\tag{19}
\]
This is the actual attenuation of the Laplace theorem, rather than an assumed identification of \(s\) with the coupling.

For the unchanged source, the row-sum bound on the covariance operator gives
\[
V_{\beta_s}(w_N)
\le\chi_{\beta_s}\|w_N\|_2^2.
\tag{20}
\]
It follows from (2), (3), and (19) that, for \(1<p<3/2\), choosing
\[
\varepsilon_N=A N^{-p}
\]
gives
\[
\frac{V_{\beta_{s_N}}(w_N)}{V_c(w_N)}
\le C A^{-(3-p)/p}.
\tag{21}
\]
Here \(A\) is fixed first and \(N\) is sufficiently large afterwards. At \(p=3/2\), choose instead
\[
\varepsilon_N=A N^{-3/2}\log N.
\]
Then
\[
\frac{V_{\beta_{s_N}}(w_N)}{V_c(w_N)}
\le\frac{C}{A},
\tag{22}
\]
because \(\log(1/(\beta_c-\beta_{s_N}))\le C\log N\) for each fixed \(A\) and large \(N\).

Choose \(A\) large enough that the right side of (21) or (22) is at most \(1/8\). This is the certified global variance drop.

## Original-law quantile and infinite passage

Fix \(N\), its unchanged source, and \(s_N=1-\varepsilon_N\). In every sufficiently large free outer box \(H\),
\[
V_{H,\beta_c}(w_N)\ge\tfrac12V_c(w_N),
\qquad
V_{H,\beta_{s_N}}(w_N)\le V_{\beta_{s_N}}(w_N).
\]
Therefore the finite global attenuation ratio is at most \(1/4\). The all-edge case of [the finite Laplace comparison](native-component-laplace.md#finite-laplace-comparison) gives, under the original critical sourced parity law,
\[
\mathbb E_{Q_{H,w_N}^{\mathrm{odd}}}
s_N^{|E(C)|}\le\frac14.
\tag{23}
\]
Let
\[
k_N=\left\lfloor\frac1{4\varepsilon_N}\right\rfloor.
\]
For large \(N\), \(-\log s_N\le2\varepsilon_N\), so
\(s_N^{k_N-1}\ge e^{-1/2}>1/2\).
Markov's inequality applied in the decreasing direction therefore gives
\[
Q_{H,w_N}^{\mathrm{odd}}(|E(C)|\ge k_N)
\ge1-\frac{1/4}{s_N^{k_N-1}}
\ge\frac12.
\tag{24}
\]

The event in (24) is a cylinder event for fixed \(N\). A rooted connected occupied graph has at least \(k_N\) edges exactly when it contains a connected rooted subgraph with \(k_N\) edges. Every such subgraph lies within graph distance \(k_N\) of the root. Thus the event is determined by finitely many edge parities in the \(k_N\)-neighborhood of the finite source support.

The finite-source current weak limits recorded in [native-pairing.md](native-pairing.md#passage-to-actual-infinite-currents) therefore pass (24) to the actual infinite critical sourced parity law. The endpoint mixture is finite at fixed \(N\), and its correlation weights and normalization converge. This passage does not need a component escape bound or an absence-of-infinite-component assertion, since the threshold event itself is local.

Finally \(k_N\ge(8\varepsilon_N)^{-1}\) for large \(N\), proving (4) with \(\eta=1/2\). The limit order is fixed source scale and threshold, then outer volume, then \(N\to\infty\).

## Scope

The new conclusion is a global quantile under the original single sourced parity law, with the original source weights and repeated-endpoint convention. For \(1<p<3/2\), its scale \(N^p\) is smaller than the local susceptibility scale \(N^{3-p}\). At the endpoint it retains a logarithmic loss. It neither locates this mass in a prescribed macroscopic region nor controls how two independent native components overlap.

The complete proof passes the independent algebra, source-law, and infinite-limit audit in [native-offcritical-mass-review.md](native-offcritical-mass-review.md). Its conditional global scope is unchanged.

A subsequent [localization corollary](native-localized-mass.md), with its [own review](native-localized-mass-review.md), combines (4) with the independently audited critical free-box escape theorem. For sources supported in \(\Lambda_N\), one fixed sufficiently large \(L\) gives probability at least one-quarter that the entire original component stays in \(D_{LN}\) and has the mass in (4). The genuine free-box law has the same mass quantile. This removes the spatial-localization gap through an additional theorem; the global proof above and its power assumptions remain unchanged. Positive meeting is still unproved.
