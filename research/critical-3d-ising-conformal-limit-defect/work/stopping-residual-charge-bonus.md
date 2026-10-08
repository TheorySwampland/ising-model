# Charged-cut response and the residual-charge bonus

Research date: 2026-10-08. A complete cut carrying nonzero clock charge has a strictly positive logarithmic response, bounded below by its charge and total coupling. This gives an unconditional critical-endpoint response of at least \(cR e^{-CR^2}\) in the original source-excluding thermal collar. The bound is very small; it does not place the previously proved large mean-value response at that endpoint.

For the charge-stopping exploration, the same estimate gives a positive contribution from every residual charge whose remaining star lies in the fixed response window. Packing these contributions strengthens the endpoint certificate from any adapted prefix, including first source joining. In the existing two-port example it turns a negative prefix certificate into a positive value approaching the full response. The four original profiles, their coefficients, and the response window remain unchanged.

## Charged cut

First use a finite free zero-field graph \(H\) with nonnegative couplings \(J_e\), tangents \(t_e=\tanh J_e\), and a feasible charge \(q:V(H)\to\mathbb Z/4\mathbb Z\). Let

\[
c_q(H)=\frac{\Psi_q(H)}{\Psi_0(H)}
=\langle\cos(q\cdot\theta)\rangle_{\rm clk}>0,
\qquad
\delta_q(e;H)=t_e\partial_{t_e}\log c_q(H)\ge0,
\quad h(0)=0,\ h(1)=h(3)=1,\ h(2)=2.
\tag{1}
\]

Here \(\Psi_q\) is the residue-flow partition function with divergence \(-q\), as in the [query-response theorem](stopping-query-response.md). For a finite edge set \(W\), write \(\delta_q(H;W)=\sum_{e\in W\cap E(H)}\delta_q(e;H)\). The nonnegative edge responses follow from the established finite clock covariance inequality.

For any vertex set \(U\), let \(B=\partial_H U\) be its **complete** remaining edge boundary, and set

\[
Q_U=\sum_{v\in U}q(v)\pmod4,\qquad S_B=\sum_{e\in B}J_e.
\]

When \(Q_U\ne0\),

\[
\boxed{\delta_q(H;B)\ge h(Q_U)\operatorname{sech}^4 S_B.}
\tag{2}
\]

No connectivity assumption on \(U\) or independence of branches is required. Completeness of the cut is essential.

To prove (2), put \(f_q=\cos(q\cdot\theta)\), \(g_e=\cos(\theta_a-\theta_b)\), and let \(Z(J)\) be the clock normalizer with uniform reference measure. Its unnormalized covariance is

\[
N_e(J):=Z(J)^2\operatorname{Cov}_J(f_q,g_e)
=\frac12\mathbb E_{\theta,\phi\ \mathrm{unif}}
\left[(f_q(\theta)-f_q(\phi))(g_e(\theta)-g_e(\phi))
e^{2\sum_fJ_f[g_f(\theta)+g_f(\phi)]}\right].
\tag{3}
\]

Every Taylor coefficient in the nonnegative couplings is nonnegative by the [four-state Ginibre lemma](signed-energy-product.md#positivity-on-the-four-state-group): the integrand has two minus factors and any number of repeated plus factors.

Scale precisely the cut couplings to \(\lambda J_e\), \(0\le\lambda\le1\), and write \(c(\lambda)=\langle f_q\rangle_{J(\lambda)}\). At zero, independent global clock rotation on \(U\) gives \(c(0)=0\). If \(Q_U=2\), multiplying by a cut character gives total charges \(2\pm1\), so also \(N_e(0)=0\) for each \(e\in B\). The nonnegative series therefore gives
\(N_e(\lambda)\le\lambda^{h(Q_U)-1}N_e(1)\).

In the cut-removed Ising law, flipping every spin in \(U\) preserves the noncut energy and reverses the cut energy \(X=\sum_{e\in B}J_e\sigma_a\sigma_b\), with \(|X|\le S_B\). Pairing these configurations replaces their cut weight by \(\cosh(\lambda X)\). Since \(\cosh x/\cosh(\lambda x)\) increases with \(|x|\), the Ising normalizer ratio is at most \(\cosh S_B/\cosh(\lambda S_B)\). The clock normalizer is the square of the Ising normalizer. Consequently

\[
0\le c'(\lambda)
\le\lambda^{h(Q_U)-1}\cosh^4S_B\,c'(1),
\qquad
\sum_{e\in B}J_e\partial_{J_e}\log c_q(H)
\ge h(Q_U)\operatorname{sech}^4S_B.
\tag{4}
\]

The second inequality follows by integrating \(c\), using \(c(0)=0\), and only then dividing by \(c(1)>0\). Finally,
\(t_e\partial_{t_e}=[t_e/(1-t_e^2)]\partial_{J_e}\),
\(t_e/(1-t_e^2)=\tfrac12\sinh(2J_e)\ge J_e\), and all character derivatives are nonnegative. This proves (2), including zero-coupling edges. The interpolation is only a proof device; it does not replace the original response experiment.

For any finite family of complete cuts \(B_\alpha\subseteq W\), weights \(\lambda_\alpha\ge0\) satisfying \(\sum_{\alpha:e\in B_\alpha}\lambda_\alpha\le1\) may be used to sum their floors. This follows directly from nonnegativity of each edge response.

## Residual-star packing

Suppose now \(H\) is a cubic subgraph with \(J_e\le\beta_c\). At a residual vertex \(v\), let \(K_v\) be its full remaining star, \(S_v=\sum_{e\in K_v}J_e\), and
\(A_v=\sum_{e\in K_v}\mathbb E_{\nu_H^0}h(r_e)\).
Call \(v\) eligible when \(q(v)\ne0\) and \(K_v\subseteq W\). The star case of (2) and charge conservation give

\[
\delta_q(H;K_v)\ge b_v
:=\max\{h(q(v))\operatorname{sech}^4 S_v,\ h(q(v))-A_v\},
\qquad
\operatorname{sech}^4S_v\ge\varepsilon_0:=\operatorname{sech}^4(95/48)>0.
\tag{5}
\]

The last inequality uses the retained \(\beta_c\le95/288\) and degree at most six. Set \(b_v=0\) off the eligible set. Define

\[
\mathcal B_W(H,q)=
\max\left\{\sum_v\lambda_vb_v:
0\le\lambda_v\le1,\ \lambda_v=0\text{ off the eligible set},\quad
\lambda_u+\lambda_v\le1\text{ for every }uv\in E(H)\right\}.
\tag{6}
\]

Every counted star lies in \(W\), and the constraints prevent counting an edge response more than once. The finite optimization therefore satisfies

\[
\boxed{
0\le\mathcal B_W(H,q)\le\delta_q(H;W)\le2|W|,
\qquad
\mathcal B_W(H,q)\ge\frac12\sum_v b_v
\ge\frac{\varepsilon_0}{2}\sum_{v\ \mathrm{eligible}}h(q(v)).
}
\tag{7}
\]

The half-sum follows by choosing the heavier of the two lattice parity classes. Any set of eligible vertices with no edge between its members gives the stronger direct sum of its \(b_v\)'s.

There is also a degree-only refinement. If \(d_v=|K_v|\), single-spin conditioning and the exact vacuum edge mean give

\[
A_v\le\mathfrak a_{d_v}(t_c),\qquad
\mathfrak a_d(t)=\frac{2dt}{1-t^2}
[\tanh(d\operatorname{arctanh}t)-t].
\tag{8}
\]

For heterogeneous incident couplings, the individual upper bound is
\(2t_e\tanh(S_v-J_e)/(1+t_e\tanh(S_v-J_e))\), which increases in each incident coupling. This proves (8) by replacing them with \(\beta_c\). The detailed proof gives the following certified star floors:

| Residual charge | Remaining degree | Response floor |
| --- | --- | --- |
| Odd | At most two | \(3/5\) |
| Odd | At most three | \(573/36673>1/65\) |
| Two | At most four | \(6/17\) |

In particular \(\mathcal B_W\ge N_{\rm odd}/130+3N_2/17\), where the two counts use the last two degree classes and eligibility. These refinements retain the original window.

## Strengthened prefix certificate

Keep the four original weights \(w_{i,R}(x)=b_Rf_i(x/R)\), with nonnegative nonzero smooth profiles of disjoint compact support. For the fixed-window tangent cooling \(t_e(u)=t_e(0)e^{-u\mathbf1_{\{e\in W\}}}\), write
\(\delta(u)=-\partial_u\log D_u\), where \(D_u\) is their unchanged mixed fourth deficit.

At any almost surely finite adapted query prefix \(\sigma\le N\), let
\(H_\sigma=G\setminus F_\sigma\), retain its residual charge \(q_\sigma\), and put

\[
S_\sigma(u)=T_{\sigma,W}-[M(G,u)-M(H_\sigma,u)].
\]

The [bounded query martingale](stopping-query-response.md#bounded-query-martingale) gives
\(\delta(u)=\mathbb E[S_\sigma(u)+\delta_{q_\sigma}(H_\sigma,u;W)]\).
Thus the new quantitative certificate is

\[
\boxed{
\delta(u)\ge
\left[\mathbb E S_\sigma(u)+\mathbb E\mathcal B_W(H_\sigma,q_\sigma;u)\right]_+
\ge
\left[\mathbb E S_\sigma(u)+
\frac{\varepsilon_0}{2}\mathbb E\sum_{v\ \mathrm{eligible}}h(q_\sigma(v))\right]_+.
}
\tag{9}
\]

All expectations use the same four-profile law at the displayed parameter. First source joining is an allowed prefix. Complete charge stopping has zero bonus. A residual charge may come from a neutral excursion, so its positive contribution is always retained together with the signed \(S_\sigma\).

These estimates hold in the actual critical record law at fixed \(R\), finite \(W\), and finite cooling. At a fixed prefix, finite edge deletion and cooling give local spin limits. First pass the undivided character inequality; the finite-completion argument then supplies a positive limiting character. The finite eligible neighborhoods and packing constraints stabilize, and their local weights converge. The bounds \(|S_\sigma|\le2|W|\), \(\mathcal B_W\le2|W|\), and established record convergence pass the averages. No expected query-count bound or global infinite residual-flow law is used.

## Endpoint in the unchanged thermal collar

Retain exactly the \(P,\eta,\Omega,W_R\) of the [thermal-shell theorem](fourth-monotone-response.md#fixed-source-excluding-geometry): \(P\) is a bounded finite union of closed cubes containing source support \(K_1\) in its interior and excluding the other three supports; all supports are at distance at least \(10\eta\) from \(\partial P\); and
\(\Omega=\{x:\operatorname{dist}_\infty(x,\partial P)<3\eta\}\).

For large \(R\), let \(A_0=RP\cap\mathbb Z^3\), \(g(x)=\operatorname{dist}_1(x,A_0)\), \(A_k=\{g\le k\}\), and \(K=\lfloor\eta R\rfloor\). Every original endpoint tuple has total charge one in every \(A_k\), \(0\le k\le K\): source 1 is inside \(A_0\), while the others remain at distance at least \(10\eta R\) from \(RP\).

The complete cuts \(B_k=\partial_{\mathbb Z^3}A_k\) join distance levels \(k,k+1\), so are pairwise edge-disjoint. Their midpoints have distance at most \(k+1/2\) from \(R\partial P\). At \(k=0\) the edge itself crosses that boundary; at \(k\ge1\) its level-\(k\) endpoint is outside \(RP\) and at boundary distance at most \(k\). Hence every \(B_k\) lies in the unchanged \(W_R\).

All cut endpoints belong to \(A_{K+1}\), of size at most \(C_0R^3\). Thus

\[
\sum_{k=0}^K|B_k|\le3C_0R^3.
\]

Among the \(K+1\ge\eta R\) cuts, at least half have size at most \(C_1R^2\), where \(C_1=6C_0/\eta\). Sum (2) over those cuts before mixing endpoints. Their net charge is one, giving

\[
\boxed{
\delta_R(0)\ge\frac{\eta R}{2}
\operatorname{sech}^4(\beta_cC_1R^2)
\ge cR e^{-CR^2}.
}
\tag{10}
\]

First work in a free outer box containing all sources and \(A_{K+1}\), so these are also complete cuts there. Multiply the undivided inequalities by the original nonnegative endpoint weights and sum. At fixed \(R\), local spin moments and window derivatives pass to the prescribed critical state; only then divide by the positive limiting deficit. Neither source coefficients nor the thermal window are changed.

For the physical weakening response \(\mathcal R_R(s)=-Q_R'(s)\) of the thermal theorem, \(D_R=Q_R\) and \(a_c=t_c/(1-t_c^2)\). Since tangent cooling has \(J'_e(0)=-a_c\),

\[
\boxed{\frac{\mathcal R_R(0)}{Q_R(0)}
=\frac{\delta_R(0)}{a_c}\ge cR e^{-CR^2}.}
\tag{11}
\]

This is an unconditional endpoint floor for the original four-profile problem. It does not show that the large response at some softened parameter occurs at zero, or supply a positive continuum fourth amplitude.

## Strict finite gain

Use the already audited [two-port rectangle](../msg/stopping-two-port-calibration.md), with its four fixed source leaves, critical tangent \(t=t_c\), cycle length \(n\), and unchanged cycle window. Put
\(p=t^{n-4}/(1+t^{n-4})\) and \(C_n=2nt^n/(1+t^n)\).
Stop after the four forced spokes and the first long-arc edge. The raw certificate is
\(\mathbb E S_\sigma=2p-C_n<0\) when \(nt^4>1\).

The remaining graph is a path with zero vacuum degree. If the queried residue is \(k\), the residual charges at the two deleted-edge endpoints and the far hub are \((2+k,-k,2)\). Their \(h\)-values sum to four for every \(k\). These charge centers are pairwise nonadjacent in the remaining graph and their full stars lie in \(W\), so the exact packing equals four. Therefore

\[
\boxed{\mathbb E[S_\sigma+\mathcal B_W]=4+2p-C_n>3
\quad\text{when }C_n<1.}
\tag{12}
\]

Its gap from the full response is \(2(n-5)p\to0\) as \(n\to\infty\) at fixed \(t_c\); the ratio tends to one. Even the degree-count refinement makes the raw negative certificate positive for sufficiently large \(n\). This is a strict finite improvement, with no typicality or source-scale assertion about the full critical lattice.

The [complete derivation](../msg/stopping-residual-charge-bonus.md) and [independent review](../msg/stopping-residual-charge-bonus-review.md) record the proof and its audit scope. The remaining problem is a useful source-scale average of the signed prefix cost and residual contribution; the present endpoint lower bound is exponentially small. No numerical scan, source retuning, shared-navigation edit or commit was used.

The subsequent [cut and prefix obstruction](cut-prefix-obstruction.md) bounds every positive batching of the minimum-degree, exact-normalizer interpolation certificates by the same area-exponential order in the original collar. Its separate fixed-source two-port example shows that the signed cost can almost cancel the residual bonus under a legal joining policy even without a neutral articulation. Neither result upper-bounds the actual full-lattice response or optimizes the query policy.
