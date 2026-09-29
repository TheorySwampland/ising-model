# Conditional quantitative current mixing in dimension three

Written 2026-09-29 for the exact critical zero-field nearest-neighbor free Ising state in [the problem](../input/problem.md). This is a conditional deduction from the archived current-mixing proof, with independent review recorded below; no novelty claim is made. Assume two-sided comparability

\[
c_0(1+|z|)^{-p}\le G(z)\le C_0(1+|z|)^{-p},\qquad 1<p\le3/2.
\tag{H}
\]

This is stronger than the unconditional hypothesis in Panis's Theorem 2.5. It need not have a quantitative error in an asymptotic equivalence. Write \(q=p-1\).

## Theorem

There are constants \(C,N_0\), depending on (H), such that with

\[
A_p=\frac{1728p^2}{q^7},\qquad N\ge N_0,\quad n^{A_p}\le N,
\tag{1}
\]

the three conclusions of Panis Theorem 2.5 hold at \(\beta_c\), with error

\[
\min\{1,Cs[\log(N/n)]^{-1/2}\}.
\tag{2}
\]

The constant and exponent are deliberately nonoptimal. Here the law is a product of \(s\) independent currents, each with either one source pair \(x_i\in\Lambda_n,y_i\notin\Lambda_N\), or no sources. The events may depend jointly on all current counts. The three conclusions mean approximate independence of inner and outer events, approximate independence of the inner restriction from the outer source positions, and approximate independence of the outer restriction from the inner source positions. In particular, the single-current IIC convergence is uniform on the full sigma-field of edges inside \(\Lambda_n\), with the same bound. The rate is derived below; it is not the unconditional three-dimensional theorem quoted from the literature.

The inner event uses edges with both endpoints in \(\Lambda_n\); the outer event uses edges with both endpoints outside \(\Lambda_N\). The bounds are uniform over these events and over replacement sources \(x_i'\in\Lambda_n\), \(y_i'\notin\Lambda_N\), with the stated factor \(s\) for the current count.

## Primary input

[Panis, arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2#S5), [archived TeX](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex):

* Theorem 2.5, lines 354–372: the three mixing and source-independence conclusions.
* Section 5 regular-scale definition and abundance theorem, lines 938–953. With any fixed \(\gamma>2\), there are at least \(c\log_2(M/m)\) regular scales between \(m\) and \(M\) when \(m^\gamma\le M\). The constants are uniform at \(\beta_c\), where \(\xi=\infty\).
* Separated regular-scale selection, lines 973–980: retain a fixed positive fraction of the scales so consecutive annular radii differ by at least the constant in P4.
* Concentration of U, lines 989–999: for one sourced current, \(E(U-1)^2\le C/|\mathfrak K|\). The statement also works for a fixed number of additional sourceless currents, which do not enter U.
* Backbone chain rule, lines 680–689: \(P^{ab}(v\in\Gamma)\le G(a-v)G(v-b)/G(a-b)\).
* Good-event switching and the mixture formula, lines 1002–1028 and 1103–1121.
* Source comparison and closure, lines 1123–1165, especially P2 comparison of the normalized mixture weights, and the second application at the smaller outside scale.

[Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), abbreviated ADC, [archived TeX](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex):

* Lemma 6.7 (label `lem:G`), lines 1794–1825, splits a sourced crossing into a backbone crossing and a remaining sourceless crossing. Its equation `eq:aahaha` bounds the latter by the sum of squared two-point functions between the two annular boundaries. This is the mechanism to reuse with (H); do not use the numerical powers printed for dimension four.
* The same sourceless estimate appears at lines 908–913, label `eq:bound sourceless`.
* Panis gives the backbone-conditioned graph deletion and squared-correlation domination at lines 795–809, labels `eq: bound C(s,t)` and `eq: proof localisation f2 (2)`.
* ADC Appendix A.2, discussion immediately after Proposition A.3, lines 2168–2169, explicitly identifies the second-moment concentration argument as an inverse-logarithmic limitation and says an unproved higher-step visit estimate could improve it to a polynomial rate.

## Annular estimate

For any deterministic graph obtained by deleting edges, let \(P_D^\emptyset\) be its sourceless current law. Adding an independent sourceless current on that same graph and switching gives

\[
P_D^\emptyset[v\leftrightarrow w]
\le P_D^{\emptyset,\emptyset}[v\leftrightarrow w]
\le G_D(v,w)^2\le G(v-w)^2.
\tag{3}
\]

On a finite deleted graph the middle inequality is equality by switching. For an infinite deleted graph, first restrict the connection path to a finite box, take the free-volume limit in the finite-graph bound, and then increase the path box; this gives the displayed inequality, which suffices. The last inequality is GKS, not a claim of stochastic monotonicity for the current itself. Consequently, for \(b\ge2a\),

\[
P_D^\emptyset[\operatorname{Ann}(a,b)\text{ crossed}]
\le\sum_{v\in\partial\Lambda_a,w\in\partial\Lambda_b}G(v-w)^2
\le C a^2b^{-2q}.
\tag{4}
\]

The estimate is uniform in the deleted graph. It therefore survives conditioning on a backbone and then averaging: the unexplored current is sourceless on the graph with the explored edges deleted. The explored even edges are incident to backbone vertices, so a unit enlargement of the splitting radii handles them; all displayed estimates tolerate these fixed changes.

Use the notation of Panis's good-event proof: \(x\in\Lambda_n\), \(u\in\mathbb A_y(2^k)\subset\operatorname{Ann}(m,M)\), and \(y\notin\Lambda_N\). Let \(n\ll r\ll m\ll M\ll R\ll N\). Then

\[
P^{uy}[\operatorname{Ann}(n,m)\text{ crossed}]
\le C\bigl(r^2m^{-p}+n^2r^{-2q}\bigr).
\tag{5}
\]

Indeed, either the backbone reaches \(\partial\Lambda_r\), whose probability is bounded by

\[
\sum_{v\in\partial\Lambda_r}
\frac{G(u-v)G(v-y)}{G(u-y)}\le C r^2m^{-p},
\]

or an unexplored sourceless part crosses \(\operatorname{Ann}(n,r)\), which is bounded by (4). The ratio \(G(v-y)/G(u-y)\) is uniformly bounded by the definition of \(\mathbb A_y\), since \(r\ll m\) and \(M\ll N\).

Likewise,

\[
P^{xu}[\operatorname{Ann}(M,N)\text{ crossed}]
\le C\bigl(M^pR^{-2q}+R^2N^{-2q}\bigr).
\tag{6}
\]

The backbone term is

\[
\sum_{v\in\partial\Lambda_R}
\frac{G(x-v)G(v-u)}{G(x-u)}
\le C R^2R^{-2p}M^p.
\]

If the backbone stays inside \(\Lambda_R\), a remaining sourceless part must cross \(\operatorname{Ann}(R,N)\), giving the second term by (4). The lower half of (H) is used only to bound \(G(x-u)^{-1}\le CM^p\) in this step. An already sourceless current is easier, using (4) directly.

## Scale choice and mixture error

Set

\[
\nu=\frac{q^3}{48},\quad
\alpha=\frac{q^2}{6p},\quad
b=3\alpha=\frac{q^2}{2p},\quad
\rho=\frac{q^2}{24},\quad
\tau=\frac q2,\quad
\kappa=\frac{q^3}{24}.
\tag{7}
\]

For now suppose \(n\le N^\nu\). Put \(T_N=\lceil N^\alpha\rceil\) and choose integer radii

\[
m=2T_N,\quad M=\lfloor N^b\rfloor,\quad
r=\lceil N^\rho\rceil,\quad R=\lfloor N^\tau\rfloor.
\tag{8}
\]

They satisfy all required strict separations for sufficiently large \(N\). The factor two in \(m\) makes every mixture source strictly outside \(\Lambda_{T_N}\), which will remove a boundary issue in the nested comparisons. The four terms in (5)–(6) have the following exponents of \(N\):

\[
\begin{array}{c|c}
r^2m^{-p}&2\rho-\alpha p=-q^2/12\\
n^2r^{-2q}&2\nu-2q\rho=-q^3/24\\
M^pR^{-2q}&bp-2q\tau=-q^2/2\\
R^2N^{-2q}&2\tau-2q=-q
\end{array}
\tag{9}
\]

All are at most \(-\kappa\). The bad good-event probability is therefore \(O(sN^{-\kappa})\). The abundance theorem, with for example \(\gamma=5/2\), gives

\[
|\mathfrak K|\ge c_p\log N\asymp_p\log(N/n),
\]

because \(b=3\alpha\) and removing scales to enforce P4 spacing costs only a constant fraction.

For one sourced current, concentration and good-event switching now give a probability kernel \(\delta_N(u;x,y)\), supported on regular \(u\) with \(m\le|u|\le M\), such that

\[
\left|P^{xy}[E\cap F]-\sum_u\delta_N(u;x,y)P^{xu}[E]P^{uy}[F]\right|
\le h(N),\qquad h(N)=C_p(\log N)^{-1/2},
\tag{10}
\]

uniformly for \(n\le N^\nu\), all sources and all the permitted events. The polynomial good-event term has been absorbed in \(h\). Taking either event to be the full space is allowed. The same formula holds for one sourced current plus one independent sourceless current, with only a fixed change of constant; this will suffice for the sourceless singleton below.

## Quantifier nesting

The scale condition must be strengthened twice to get arbitrary-source mixing. Merely establishing (10) does not finish the theorem.

1. If \(y,y'\) both lie in regular scales outside \(\Lambda_N\), P2 gives

   \[
   \sum_u|\delta_N(u;x,y)-\delta_N(u;x,y')|\le C M/N.
   \]

   Both kernels are close to the same normalized weights proportional to \(G(x-u)\), scale by scale. Taking \(F=\Omega\) in (10) twice yields regular-source independence with error \(C_ph(N)\), whenever \(n\le N^\nu\).

2. For arbitrary \(y,y'\notin\Lambda_N\), use (10), now with \(n\le N^{\alpha\nu}\). Every mixture source \(u\) is regular and satisfies \(|u|\ge m=2T_N\). Step 1, applied with outside cutoff \(T_N\), compares all \(P^{xu}[E]\) to one regular reference source \(z\) outside \(\Lambda_{T_N}\), because \(n\le N^{\alpha\nu}\le T_N^\nu\). Comparing both mixtures to this same reference yields

   \[
   |P^{xy}[E]-P^{xy'}[E]|\le C_ph(N),
   \qquad n\le N^{\alpha\nu}.
   \tag{11}
   \]

   The rate is unchanged in form because \(h(T_N)\le C_p h(N)\). A regular reference source exists, by abundance at arbitrarily large critical scales.

3. For full mixing, assume \(n\le N^{\alpha^2\nu}\). In (10), use (11) at outside cutoff \(T_N\) to replace every \(P^{xu}[E]\) by \(P^{xy}[E]\), with error \(C_ph(N)\). This is justified since \(n\le N^{\alpha^2\nu}\le T_N^{\alpha\nu}\), and both compared outer sources lie strictly outside that cutoff. Taking \(E=\Omega\) in (10) shows

   \[
   \left|\sum_u\delta_N(u;x,y)P^{uy}[F]-P^{xy}[F]\right|\le h(N).
   \]

   Combining these two estimates yields full mixing. There is no need to compare \(P^{uy}[F]\) individually to \(P^{xy}[F]\) using a theorem at inner cutoff \(M\); such an application would fail the chosen scale condition.

4. Independence of the outside event from \(x\) follows directly from (10) with \(E=\Omega\): for any \(x,x'\in\Lambda_n\), P2 at regular \(u\) implies

   \[
   \sum_u|\delta_N(u;x,y)-\delta_N(u;x',y)|\le Cn/m.
   \]

   The terms \(P^{uy}[F]\) are unchanged. This only needs the original \(n\le N^\nu\), hence is valid under the stronger final condition.

Finally, \(\alpha^2\nu=q^7/(1728p^2)=1/A_p\), as claimed. Increase \(N_0\) so all nested cutoffs exceed the lower thresholds and all required strict scale separations hold. The use of \(T_N\) and \(m=2T_N\) preserves the stated endpoint condition \(n^{A_p}\le N\).

## Current count

The preceding proof establishes the sourced singleton estimate. The sourceless singleton estimate follows by running the same proof with one auxiliary sourced current and one sourceless current, then choosing E and F to depend only on the sourceless current. Source motion of the auxiliary current is irrelevant to these marginals. Equivalently, one can prove a direct polynomial bound by switching two sourceless currents, but that extra derivation is unnecessary here.

The linear dependence on s does not require concentration of a product of s random variables. For each current i let \(\mu_i\) be the joint law of its inner and outer restrictions, and let \(\nu_i=\mu_i^{\rm in}\otimes\mu_i^{\rm out}\). The product current law is \(\bigotimes_i\mu_i\). Telescope from \(\bigotimes_i\mu_i\) to \(\bigotimes_i\nu_i\), replacing one factor at a time. For fixed values of all other coordinates, the indicator of an event E of the full inner vector is an indicator of a measurable set of the remaining inner coordinate, and the same holds for F of the outer vector. The singleton mixing bound applies to those two sections. Each replacement therefore costs at most \(h\), so the total cost is at most \(sh\), even for events jointly depending on all currents. This uses independence between currents and makes no claim that singleton alpha-mixing implies total variation closeness of a joint pair to its product law.

For either source-independence assertion, the singleton event-uniform bound is a total variation bound on the appropriate one-sided restriction. Standard product telescoping again costs at most s times that bound. These estimates can be capped by 1.

## Growing odd observable consequence

Let \(O=\sum_{A\text{ odd}}c_A\sigma_A\). Choose parity-insertion edge sets \(F_A\subset E(\Lambda_n)\) with \(\partial F_A=A\triangle\{0\}\), and set

\[
K_O=\sum_A|c_A|t^{-|F_A|},\qquad t=\tanh\beta_c.
\]

The insertion function \(\Psi_O=\sum_Ac_A\Psi_{F_A}\) satisfies \(|\Psi_O|\le K_O\); its IIC expectation is \(\lambda_O\), hence \(|\lambda_O|\le K_O\). The [local odd projection note](local-odd-projection.md) gives the exact insertion identities. Applying the event-uniform estimates above to bounded functions by layer-cake integration gives, for \(D=O-\lambda_O\sigma_0\),

\[
|E[D_0D_x]|\le C K_O^2 G(x)[\log(|x|/n)]^{-1/2}
\tag{12}
\]

when \(|x|/2\ge N_0\) and \(n^{A_p}\le |x|/2\). The translation of the insertion near x must lie outside the chosen outer cutoff; taking \(N=|x|/2\) handles this once \(|x|\gg n\). At all distances the parity-insertion domination gives \(|E[D_0D_x]|\le4K_O^2G(x)\).

For a family \(O_a\), radius \(n_a\), and constant \(K_a\), take \(L=a^{-1}\) and split covariances at \(R=L^\zeta\), with fixed \(0<\zeta<1\). If \(n_a^{A_p}\le R/2\), (12) gives the plane or bulk estimate

\[
\operatorname{Var}\left(a^{D-p/2}\sum_{z\in\mathbb Z^D}f(az)(O_{a,z}-\lambda_{O_a}\sigma_z)\right)
\le C_fK_a^2\left[L^{-(1-\zeta)(D-p)}+(\log L)^{-1/2}\right],
\tag{13}
\]

for \(D=2\) (plane) or \(D=3\) (bulk), with the embedding understood. Thus the residual tends to zero in L2 whenever \(K_a=o((\log L)^{1/4})\) and the stated support condition holds. No higher-moment convergence is claimed uniformly for this growing family.

For a monomial with a chosen insertion set of length \(\ell_a\), \(K_a=t^{-\ell_a}\); a sufficient quantitative condition is \(\ell_a\le c\log\log L\) for any \(c<1/(4|\log t|)\), together with support separation. For arbitrary uniformly bounded odd functions on a plane box of side \(n_a\), Walsh Cauchy–Schwarz and a spanning tree give \(K_a\le\exp(Cn_a^2)\), so \(n_a^2=o(\log\log L)\) is sufficient; for a bulk box use \(n_a^3=o(\log\log L)\).

The rate does not control a full boundary regression with arbitrary growing complexity, nor does it give the \(o(a^2)\) residual needed after multiplying by a lattice Laplacian factor. The [local composite note](composite-response.md) gives an exact DLR residual whose amplified \(L^2\) norm diverges and explains why finite local coupling derivatives also miss the macroscopic thermal response. The hypothesis (H), with \(p>1\), is essential to the decay in (4). At \(p=1\) that argument loses its outer-radius decay. Nothing in this proof uses Ursell-function coupling monotonicity.

## Review

The independent reviewer `thermal_current_search/weighted_af_check` read the complete derivation and primary source passages and passed the annular decomposition, graph-deletion domination, all four exponents, concentration, and the growing-observable estimates. A second source-based reviewer independently passed the normalized-kernel comparison, the two nested source-independence uses, and the optional current-count tensorization. The first reviewer requested weakening the infinite-deleted-graph equality in (3) to an inequality with the finite-path limit argument; that correction is incorporated above. The same reviewer subsequently read the durable theorem statement and passed the explicit doubled inner radius and nested-cutoff correction, including the endpoint of the support condition. Exact rational arithmetic also checked the exponent ordering and identities at representative p values. No claim is made about near-critical uniformity or a polynomial mixing rate.
