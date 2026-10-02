# Normalized current occupation and the restart obstruction

Written 2026-09-29. The normalization in the [all-graph visitation identity](current-visitation-identity.md) gives uniform first and second occupation moments for a sourceless double-current component. A higher-moment argument cannot use a bound uniform over arbitrary exploration records: one count query on a nearest-neighbor cycle can force an arbitrarily long residual path, even inside the conditioned four-source ensemble. A separate obstruction occurs in the exact critical three-dimensional model. A single-site test has deterministic normalized occupation, while the positive covariance-potential estimate in the [exploration likelihood](current-exploration-likelihood.md) diverges with the critical bubble. The true defect ratio is identically one in this example.

These results do not disprove unconditional exponential integrability of normalized occupation under the weighted four-source law. They show why such integrability alone would not control the full exploration potential, and why a restart proof must retain the probability or source weight of its record.

The later [full source-component estimate](current-source-occupation.md) proves all-order moments and exponential integrability for nonnegative occupation weights in a two-source weighted-smear mixture, with the scale determined by their covariance-square quadratic form. On the actual quadratic selector, it gives uniform exponential control of a spatial covariance potential. It neither gives a universal bound for the normalized occupation (1) on every graph nor covers the connection-conditioned four-source ensemble or arbitrary residual records below.

## Sourceless occupation bound

Work first on any finite free zero-field ferromagnetic Ising graph. Write \(G(x,y)=\langle\sigma_x\sigma_y\rangle\), choose \(f\ge0\), \(f\not\equiv0\), and define

\[
F_x=\sum_yG(x,y)f_y,\qquad
a_x=\begin{cases}f_x/F_x,&f_x>0,\\0,&f_x=0.\end{cases}
\tag{1}
\]

Let \(C_r^0\) be the component of \(r\) in two independent sourceless currents, and put \(S_r=\sum_xa_x\mathbf1_{\{x\in C_r^0\}}\). Then

\[
\boxed{E_0S_r\le1,\qquad E_0S_r^2\le2.}
\tag{2}
\]

The constants do not depend on the graph, couplings, root, or positive test.

To prove this, restrict matrices to \(I=\{x:f_x>0\}\), and set

\[
B_{xy}=\sqrt{a_x}\,G(x,y)\sqrt{a_y},\qquad
z_x=\sqrt{f_xF_x}.
\]

The positive vector \(z\) satisfies \(Bz=z\). The matrix \(B\) is symmetric and positive semidefinite because \(G\) is a spin covariance matrix. Its nonnegative entries and positive eigenvector therefore imply

\[
\|B\|_{\ell^2\to\ell^2}=1.
\tag{3}
\]

GKS gives \(G(x,y)\ge G(x,r)G(r,y)\), hence \(F_x\ge G(x,r)F_r\). If \(F_r>0\), the exact switching identity yields

\[
E_0S_r=\sum_xa_xG(r,x)^2
\le\frac1{F_r}\sum_xf_xG(r,x)=1.
\tag{4}
\]

If \(F_r=0\), every \(G(r,x)\) with \(f_x>0\) vanishes, so \(S_r=0\) almost surely.

The double-visit bound of Aizenman–Duminil-Copin, Appendix A.2 of [arXiv:1912.07973v4](https://arxiv.org/abs/1912.07973v4), applied with coincident source endpoints \(r,r\), gives

\[
P^{\varnothing,\varnothing}(r\leftrightarrow x,y)
\le2G(r,x)G(x,y)G(y,r).
\tag{5}
\]

Its finite-volume proof uses switching and GKS and applies to the present finite graph, including repeated vertices. For the vector \(b_x=\sqrt{a_x}G(r,x)\), equations (3)–(5) give

\[
E_0S_r^2\le2b^{\mathsf T}Bb\le2\|b\|_2^2
=2E_0S_r\le2.
\tag{6}
\]

The primary source is locally available in the [archived TeX](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex), at the proposition labeled `prop:3`, equations `eq:prop2b`–`eq:prop3b`. Immediately after that proposition, the authors state that their proof “does not extend to \(k>2\).” This is a statement about that proof, not an impossibility theorem for higher moments or a claim about every subsequent result.

For clarity, an all-order tour inequality

\[
P^{\varnothing,\varnothing}(r\leftrightarrow x_1,\ldots,x_k)
\le\sum_{\pi\in\mathfrak S_k}
G(r,x_{\pi(1)})\prod_{j=1}^{k-1}G(x_{\pi(j)},x_{\pi(j+1)})
G(x_{\pi(k)},r)
\tag{7}
\]

would imply \(E_0S_r^k\le k!\,b^{\mathsf T}B^{k-1}b\le k!\) and \(E_0e^{\theta S_r}\le(1-\theta)^{-1}\) for \(0\le\theta<1\). Equation (7) for arbitrary \(k\ge3\) is not established here. Even that sourceless conclusion would require another argument to control the connection-conditioned four-source component.

## One query defeats uniform restart

Fix any finite coupling \(\beta>0\), including \(\beta=\beta_c(\mathbb Z^3)\), and write \(\tau=\tanh\beta\), \(K_\tau=(1+\tau)/(1-\tau)\). Let the graph be a simple cycle with \(L\) vertices and \(L\) edges, each of coupling \(\beta\), and set \(f\equiv1\). Arbitrarily long such cycles are nearest-neighbor subgraphs of \(\mathbb Z^3\); this statement uses the cycle graph, rather than the full surrounding lattice.

For two vertices at cyclic distance \(d\),

\[
G(d)=\frac{\tau^d+\tau^{L-d}}{1+\tau^L},\qquad
F_x=K_\tau\frac{1-\tau^L}{1+\tau^L}\le K_\tau.
\tag{8}
\]

Start with two sourceless currents. Choose one edge \(e=\{u,v\}\), query both counts, and observe the record

\[
n_e=1,\qquad m_e=0.
\]

After deleting the queried edge, the remaining graph is a path from \(u\) to \(v\). The residual sources are \(uv\) in the first current and empty in the second. Every edge of that path must have odd first-current count. Thus the first current alone connects all \(L\) vertices. Only \(u,v\) were exposed by the query, but the weighted mass among the other vertices is now deterministically at least

\[
\sum_{x\ne u,v}a_x\mathbf1_{\{x\in C_u^0\}}
\ge\frac{L-2}{K_\tau}.
\tag{9}
\]

The observation has strictly positive probability. In the current normalization,

\[
Z_{C_L}^{\varnothing}=(\cosh\beta)^L(1+\tau^L),\qquad
P^{\varnothing,\varnothing}(n_e=1,m_e=0)
=\frac{\beta\tau^{L-1}}{\cosh^2\beta\,(1+\tau^L)^2}.
\tag{10}
\]

Indeed, the remaining first-current edge sums are \((\sinh\beta)^{L-1}\), and the second-current sums are \((\cosh\beta)^{L-1}\). Replacing the normalizing \(F_x\) by the residual path's \(F_x\) does not repair (9), since its row sum is also at most \(K_\tau\).

This record also occurs within the weighted four-source connection-conditioned law \(Q^{\mathcal E}\) of the visitation note. First condition on the source-label tuple \((u,u,u,u)\), which has positive probability because \(f_u=1\). Its parity sources are empty, the connection event is automatic, and the conditional current law is precisely \(P^{\varnothing,\varnothing}\). The subsequent one-edge record gives (9).

Consequently there is no graph-uniform bound for the conditional first moment, factorial moments, or a positive exponential moment of the remaining normalized occupation that holds for every admissible source tuple and count record. This is an obstruction to that particular source-stable restart hypothesis. The record in (10) is exponentially rare in \(L\), so the argument neither contradicts (2) nor disproves an unconditional exponential bound under \(Q^{\mathcal E}\). A valid iteration could still charge the rarity of records or retain their residual source partition ratios.

## Critical bubble obstruction to potential control

Now use the exact nearest-neighbor model in a finite free box \(\Lambda_M\subset\mathbb Z^3\), with all original couplings \(K_e=\beta_c\). Take the test \(f=\delta_0\). Then

\[
M_f=\sigma_0,\qquad \chi=1,\qquad U=2,\qquad
Q_K^{\mathcal E}=P_K^{\varnothing,\varnothing},\qquad
\sum_x\frac{f_x}{F_x}\mathbf1_{\{x\in C\}}=1
\quad\text{almost surely}.
\tag{11}
\]

Thus the positive-test occupation has every exponential moment, uniformly in both boxes and couplings.

Fix \(0<s<\beta_c\), choose \(N<M\), and weaken all edges contained in \(\Lambda_N\) by \(s\). Write \(q_e=s\) on these edges and zero elsewhere. The exploration note's positive covariance potential is

\[
\mathcal V_K(C;q)=\sum_eq_e\min\!\left\{
G_K(a,b),\ \sum_{x\in C}G_K(a,x)G_K(b,x)
\right\},\qquad e=\{a,b\}.
\tag{12}
\]

For each \(v\in\Lambda_{N-1}\), choose \(e(v)=\{v,v+e_1\}\). These are distinct changed edges. On \(v\in C\), the summand with \(x=v\) in (12) equals \(G_K(v,v+e_1)\), so the minimum equals that same number. GKS comparison with the single edge gives \(G_K(v,v+e_1)\ge\tanh\beta_c\). Therefore

\[
\mathcal V_K(C;q)\ge s\tanh\beta_c\,|C\cap\Lambda_{N-1}|,
\]

and exact double-current switching followed by Jensen yields

\[
\boxed{
E_{Q_K^{\mathcal E}}e^{2\mathcal V_K(C;q)}
\ge\exp\!\left[
2s\tanh\beta_c\sum_{v\in\Lambda_{N-1}}
G_{\Lambda_M,\beta_c}(0,v)^2
\right].}
\tag{13}
\]

First send \(M\to\infty\) at fixed \(N,s\), using free-volume convergence of each spin correlation. Then send \(N\to\infty\). The right side diverges because the critical three-dimensional bubble is infinite, by Duminil-Copin–Panis, [arXiv:2404.05700v2, Theorem 1.8](https://arxiv.org/abs/2404.05700v2), also in the [archived source](../input/arxiv/2404.05700v2/source/mainv3.tex) under `thm: divergence bubble`. In particular,

\[
\lim_{N\to\infty}\liminf_{M\to\infty}
E_{Q_{K,\Lambda_M}^{\mathcal E}}e^{2\mathcal V_{K,\Lambda_M}(C;q)}
=\infty.
\tag{14}
\]

No global infinite-current event is passed through a local weak limit in this argument. Only finite sums of finite-volume spin correlations are taken to their limit.

Under the additional two-sided candidate power \(G_{\beta_c}(0,v)\asymp(1+|v|)^{-p}\), the exponent in the lower bound (13), after exhausting \(M\), has order \(sN^{3-2p}\) for \(1<p<3/2\), and order \(s\log N\) for \(p=3/2\). These are statements at fixed \(s>0\). This example does not show divergence for the shrinking weakening \(s_N\) used in a macroscopic thermal comparison.

## Exact cancellation retained by the likelihood

The true fourth defect for the test in (11) is \(U_J=2\) at every coupling vector. In particular, \(U_L/U_K=1\) in every finite box, even while (14) holds for the upper bound that drops the negative count term.

The mean cancellation can also be seen edge by edge. For arbitrary positive couplings in a finite box, set \(C=C_0^0\), \(R=V\setminus C\), and

\[
\Delta(C;e)=G_V(a,b)-\mathbf1_{\{a,b\in R\}}G_R(a,b).
\]

The sourceless component-factorization identity, or the first identity (6) in the visitation note polarized in its test, gives

\[
E_0\Delta(C;e)=G_V(0,a)G_V(0,b).
\tag{15}
\]

Since the derivative of \(\log U_J\) is zero, the exact score identity in the exploration note gives, for each edge separately,

\[
E_0\left[(n_e+m_e)\mathbf1_{\{e\subset C\}}\right]
=2J_eG_V(0,a)G_V(0,b).
\tag{16}
\]

Thus along \(J(t)=K-tq\), the positive domain term and the negative count term have exactly equal expectations:

\[
E_0\left[2\sum_eq_e\Delta(C;e)\right]
=E_0\left[\sum_e\frac{q_e}{J_e(t)}(n_e+m_e)
\mathbf1_{\{e\subset C\}}\right]
=2\sum_eq_eG_{J(t)}(0,a)G_{J(t)}(0,b).
\tag{17}
\]

At \(t=0\), this common expectation diverges in the same fixed-\(s\), growing-box limit: for the selected edges above, GKS gives \(G(0,v+e_1)\ge\tanh\beta_c\,G(0,v)\). The cancellation is therefore material, rather than a uniformly bounded correction. Equations (15)–(17) concern expectations; they do not assert cancellation for each realized component or establish uniform integrability of its likelihood.

The all-graph visitation bound remains useful on a broad positive-test region, and an unconditional factorial-moment estimate there remains an open route in this investigation. A thermal conclusion would additionally need control of excursions outside that region, spatially weighted occupation adapted to (12), or cancellation in the signed likelihood score. Neither a bound uniform over arbitrary residual source records nor a deduction from positive-support exponential moments alone supplies that missing step. The macroscopic broad-smear, shrinking-weakening problem and strict non-Gaussianity remain unresolved.

## Verification

The cycle record and critical bubble lower bound were independently checked before drafting by the existing `boundary_cumulant_search` and `local_lambda_derivative` collaborators, respectively. The root coordinator and `boundary_cumulant_search` independently read the complete written proof and passed equations (1)–(17), including source conditioning, the order of finite-volume limits, and the distinction between expected and pathwise cancellation. Inline math delimiters and local links were checked after the formatting repair.
