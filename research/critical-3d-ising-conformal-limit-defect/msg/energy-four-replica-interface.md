# Four-replica interface for the general signed energy bound

Research date: 2026-10-08. This note gives an exact all-graph coefficient formulation, a normalized fourth-Ursell criterion sufficient for a universal coefficient-two bound, and an explicit obstruction to a naive local Ginibre proof of that criterion. None of the unrestricted comparisons is proved here. No coefficient scan or other computation was performed.

**Resolved later on the same date.** The [general signed energy theorem](../work/signed-energy-product.md) proves the coefficient-one target and the normalized fourth-Ursell/current-phase comparison through a different finite-group clock representation. The interfaces and failed local Hadamard argument below are retained as a route record. In particular, the local counterexample remains valid; it does not apply to the clock character cone used by the successful proof.

## Target and scope

Let \(G=(V,E)\) be any finite graph with free spins and zero external field. Let \(\kappa_e\) be finite real couplings, and let \(J_e\ge|\kappa_e|\). For two edges \(xy\), \(uv\) with four distinct endpoints, put

\[
S_J(xy\mid uv)
=G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u).
\]

The target is

\[
\boxed{\qquad
|\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)|
\le C S_J(xy\mid uv),
\qquad}
\tag{1}
\]

with a graph-independent finite constant, ideally \(C=1\). The reference is the full positive graph. Bounds using signed-model propagators or a decoupled half graph are different assertions and are not substituted into (1).

It suffices to work with \(J=|\kappa|\): increasing the positive reference couplings increases every nonnegative factor on the right. Write \(\kappa_e=\eta_eJ_e\), with \(\eta_e\in\{\pm1\}\). A zero coupling can be assigned either sign.

## Exact FK polynomial

Define

\[
u_e=\frac{e^{2J_e}-1}{2}\ge0,
\qquad
t_e=\tanh J_e=\frac{u_e}{1+u_e}.
\]

For a vertex set \(A\), let

\[
F_A^\eta(u)
=2^{-|V|}\sum_{\sigma}\sigma_A
\prod_{e=ij}\left[1+u_e(1+\eta_e\sigma_i\sigma_j)\right].
\tag{2}
\]

Equivalently, if \(N_A^\eta(t)\) is the usual high-temperature source polynomial,

\[
F_A^\eta(u)=\prod_e(1+u_e)
N_A^\eta\left(\frac{u}{1+u}\right).
\tag{3}
\]

The physical partition function and normalized spin moments are

\[
Z_\kappa=2^{|V|}e^{-\sum_eJ_e}F_\varnothing^\eta,
\qquad
\langle\sigma_A\rangle_\kappa=
\frac{F_A^\eta}{F_\varnothing^\eta}.
\tag{4}
\]

The denominator is strictly positive for all finite \(u\ge0\): every factor in the spin sum (2) is either \(1\) or \(1+2u_e\).

For an edge subset \(H\subseteq E\), include isolated vertices when counting its components, and write

\[
b_1(H)=|H|-|V|+k(H).
\]

Call \(H\) balanced if every cycle in \(H\) has positive \(\eta\)-holonomy. On a balanced component choose \(g_i\in\{\pm1\}\) with \(\eta_{ij}=g_ig_j\) on its edges. Define \(\Psi_A^\eta(H)=0\) if some component meets \(A\) oddly. Otherwise set

\[
\Psi_A^\eta(H)=\prod_{i\in A}g_i.
\]

This sign is independent of the choice of root gauge in each component because all source counts there are even. With \(B_\eta(H)\) the indicator of balancedness,

\[
\boxed{\quad
F_A^\eta(u)
=\sum_{H\subseteq E}2^{b_1(H)}u_H
B_\eta(H)\Psi_A^\eta(H).
\quad}
\tag{5}
\]

Here \(\Psi\) may be defined as zero on unbalanced sets. To derive (5), an occupied edge contributes \(2u_e\) and requires \(\sigma_i\sigma_j=\eta_e\). A balanced occupied graph has \(2^{k(H)}\) compatible spin assignments. Their source sum vanishes unless every component has even source parity; otherwise it equals \(2^{k(H)}\Psi_A^\eta(H)\). The normalization in (2) yields the displayed cycle-rank factor.

For \(\eta=+\), balancedness is automatic and a two-source factor \(\Psi_{\{a,b\}}^+(H)\) is exactly \(\mathbf1_{\{a\leftrightarrow b\text{ in }H\}}\).

## Pointwise polynomial criterion

Put \(T=\{x,y,u,v\}\), and abbreviate a source pair by its two labels. Define

\[
\begin{aligned}
Q_{\eta,\epsilon}(u)
={}&(F_\varnothing^\eta)^2
\left(F_{xu}^+F_{yv}^++F_{xv}^+F_{yu}^+\right)\\
&+\epsilon(F_\varnothing^+)^2
\left(F_T^\eta F_\varnothing^\eta-F_{xy}^\eta F_{uv}^\eta\right),
\qquad \epsilon\in\{\pm1\}.
\end{aligned}
\tag{6}
\]

The coefficient-one assertion (1) is **equivalent** to the two pointwise inequalities

\[
Q_{\eta,+1}(u)\ge0,
\qquad Q_{\eta,-1}(u)\ge0,
\qquad u\in[0,\infty)^E.
\tag{7}
\]

Indeed, divide (6) by the strictly positive product \((F_\varnothing^\eta)^2(F_\varnothing^+)^2\). Each polynomial has degree at most four in each edge variable. Nonnegative coefficients would be a sufficient, stronger assertion than (7); pointwise positivity does not imply coefficientwise positivity.

Formula (5) makes the proposed coefficient injection precise. Fix an edge multiplicity vector \(d\in\{0,1,2,3,4\}^E\), and sum over four occupied graphs \(H_1,H_2,H_3,H_4\) such that

\[
\sum_{r=1}^4\mathbf1_{\{e\in H_r\}}=d_e
\quad\text{for every }e.
\]

The first two colors are positive-reference copies and the last two are signed copies. Write \(I_{ab}(H)=\mathbf1_{\{a\leftrightarrow b\text{ in }H\}}\). The coefficient of \(u^d\) in (6) is

\[
\begin{aligned}
\sum_{(H_1,\ldots,H_4):\,d}
&2^{\sum_{r=1}^4b_1(H_r)}B_\eta(H_3)B_\eta(H_4)\\
\times\big[&I_{xu}(H_1)I_{yv}(H_2)
+I_{xv}(H_1)I_{yu}(H_2)\\
&+\epsilon\big(
\Psi_T^\eta(H_3)
-\Psi_{xy}^\eta(H_3)\Psi_{uv}^\eta(H_4)
\big)\big].
\end{aligned}
\tag{8}
\]

A coefficient proof must preserve the total edge multiplicities and account for both the cycle-rank weights and balancedness of the signed colors. Positivity cannot be imposed on each fixed coloring separately. For example, take two disconnected positive edges \(xy\), \(uv\), put both in \(H_3\), and leave the other colors empty. For \(\epsilon=-1\), the bracket in (8) is \(-1\), although the full target polynomial is identically zero on this graph. Other colorings provide the necessary cancellation.

For comparison with the retained K4 certificate, (6) is exactly the high-temperature cleared-denominator polynomial after the substitution \(t=u/(1+u)\) and multiplication by \(\prod_e(1+u_e)^4\). No extra partition normalization is hidden in (8).

## A fourth-Ursell criterion

Define

\[
U_\kappa(x,y,u,v)
=\langle\sigma_x\sigma_y\sigma_u\sigma_v\rangle_\kappa
-G_\kappa(x,y)G_\kappa(u,v)
-G_\kappa(x,u)G_\kappa(y,v)
-G_\kappa(x,v)G_\kappa(y,u).
\]

The following comparison, if proved on arbitrary finite graphs, would suffice for the graph-uniform value \(C=2\):

\[
\boxed{\qquad
|U_\kappa(x,y,u,v)|\le -U_J(x,y,u,v).
\qquad}
\tag{9}
\]

Indeed, raw two-point domination gives

\[
|\operatorname{Cov}_\kappa(\sigma_{xy},\sigma_{uv})|
\le |U_\kappa|+S_J.
\]

Ferromagnetic Lebowitz and GKS imply

\[
0\le -U_J
=S_J-\operatorname{Cov}_J(\sigma_{xy},\sigma_{uv})
\le S_J.
\]

Together with (9), these prove (1) with \(C=2\). This is only a sufficient route; failure of (9) would not refute (1).

There is a paired-field formulation of the same missing estimate. Take independent replicas \(\sigma\) at \(J\) and \(\tau\) at \(\kappa\), and set \(s=(\sigma+\tau)/2\), \(d=(\sigma-\tau)/2\). For a fourth joint cumulant using one chosen component \(s\) or \(d\) at each of the four sites, independence and multilinearity give

\[
\operatorname{cum}_4(s/d\text{ at the four sites})
=\frac{U_J+(-1)^mU_\kappa}{16},
\tag{10}
\]

where \(m\) is the number of chosen \(d\)'s. Thus (9) is equivalent to nonpositivity of all these mixed fourth cumulants. Positivity of mixed raw moments in the paired system does not establish this cumulant sign.

## Exact local obstruction in the Hadamard representation

Take four independent replicas of the same signed Ising law. Apply the orthogonal Hadamard transform at each site and reverse the fourth transformed coordinate:

\[
\begin{pmatrix}a\\b\\c\\D\end{pmatrix}
=\frac12
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
-1&1&1&-1
\end{pmatrix}
\begin{pmatrix}\sigma^1\\\sigma^2\\\sigma^3\\\sigma^4\end{pmatrix}.
\tag{11}
\]

Its independent single-site base measure assigns mass \(1/16\) to each of the eight points \(\pm2e_i\), and mass \(1/16\) to each of the eight cube points in \(\{\pm1\}^4\) with \(abcD=+1\). Every raw monomial moment of this base is nonnegative. The interaction stays diagonal:

\[
\sum_{e=ij}\kappa_e
(a_ia_j+b_ib_j+c_ic_j+D_iD_j).
\tag{12}
\]

Replica independence gives the exact source identity

\[
\mathbb E_\kappa[a_xb_yc_uD_v]
=-\frac14U_\kappa(x,y,u,v).
\tag{13}
\]

However, the base does not have the general Ginibre comparison property needed to normalize the positive numerator argument. This fails even with the one-of-each source monomial \(M=abcD\):

\[
\mathbb E M=\frac12,
\qquad
\mathbb E a^4=\frac52,
\qquad
\mathbb E[Ma^4]=\frac12,
\qquad
\boxed{\operatorname{Cov}(M,a^4)=-\frac34.}
\tag{14}
\]

More generally,

\[
\operatorname{Cov}(M,a^{2r})
=\frac14-2^{2r-4},
\qquad r\ge1.
\tag{15}
\]

For \(r\ge2\) this is negative. The simpler failure \(\operatorname{Cov}(a^2,b^2)=-1/2\) also holds. Therefore a proof may not claim that an arbitrary positive interaction monomial has nonnegative covariance with the special source merely because all base raw moments are nonnegative.

These identities do **not** refute the restricted model (12) or comparison (9). The original graph interaction is identical and diagonal in the four replica coordinates; a term such as an isolated \(a^4\) tilt is outside that family. In fact, attaching a source-free zero-field graph at one boundary vertex produces a constant partial partition function for each original replica, by spin reversal. Hence such a one-boundary gadget cannot realize an arbitrary single-coordinate tilt. A successful argument would have to retain the grouped diagonal edge expansion rather than invoke monomial-by-monomial local Ginibre positivity.

Taking absolute values in the unnormalized expansion of (13) only gives a partition-ratio loss. If \(R_\kappa=Z_\kappa/Z_J\), the four-replica numerator comparison supplies at best \(|U_\kappa|\le R_\kappa^{-4}(-U_J)\) by this direct argument. It does not prove (9).

## Normalized current criterion

The two-current Ursell identity gives a sharper description of the missing normalization. For finite \(J\ge0\), let

\[
w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad
z_J=\sum_{\partial n=\varnothing}w_J(n).
\]

Let \(\mathcal C_T\) be the event that all four terminals of \(T=\{x,y,u,v\}\) are in one component of the union of two currents, and set

\[
I_J=
\sum_{\substack{\partial n_1=T\\\partial n_2=\varnothing}}
w_J(n_1)w_J(n_2)\mathbf1_{\mathcal C_T}.
\tag{16}
\]

For \(\kappa=\eta J\), define \(I_\kappa\) by the same absolutely convergent sum with signed weights. The exact switching identity is

\[
U_\kappa=-\frac{2I_\kappa}{z_\kappa^2},
\qquad
U_J=-\frac{2I_J}{z_J^2}.
\tag{17}
\]

This algebraic identity does not require assigning a probability law to signed current weights. Its positive version is, for example, the first current formula in [Aizenman–Duminil-Copin–Tassion–Warzel, arXiv:1801.04960v2, equation (1.5)](https://arxiv.org/pdf/1801.04960v2). Absolute convergence or polynomial continuation gives the signed identity.

When \(I_J>0\), normalize the positive summands in (16) to a law \(\nu_J^{\rm conn}\), and define the sign phase

\[
\chi_\eta(n_1+n_2)=\prod_e\eta_e^{n_{1,e}+n_{2,e}}.
\]

Then the proposed comparison (9) is exactly equivalent to

\[
\boxed{\qquad
\left|\mathbb E_{\nu_J^{\rm conn}}\chi_\eta\right|
\le\left(\frac{z_\kappa}{z_J}\right)^2.
\qquad}
\tag{18}
\]

The ratio on the right is the ordinary positive disorder ratio. If \(I_J=0\), the signed numerator is also zero because its absolute summands are bounded by those in (16), so no normalization of \(\nu_J^{\rm conn}\) is needed.

Equation (18) is a precise normalized source-screening target. Ordinary source switching and source monotonicity for increasing connectivity events do not bound the absolute expectation of this sign phase. Direct absolute values only give \(|I_\kappa|\le I_J\), and hence a loss \(R_\kappa^{-2}\) after (17).

Camia, Jiang, and Newman, [arXiv:2207.12247v2, Theorem 1 and Lemma 2](https://arxiv.org/pdf/2207.12247v2), state coupling monotonicity of alternating Ursell functions within the ferromagnetic cone and give an unnormalized derivative representation. Their statements and hypotheses were checked, but a later [independent source audit](cjn-source-qualification.md) confirms a counterexample to the constrained auxiliary assertion in Proposition 2(43). That counterexample does not disprove Theorem 1; it prevents this unit from treating the examined proof as a verified monotonicity input. No assertion here depends on that monotonicity. The paper does not state the signed comparison (9) or normalized phase inequality (18), and a sign bound on an unnormalized derivative numerator would not by itself remove the signed denominator.

## Remaining handoff

A graph-uniform proof of (7), a coefficient injection for the grouped sum (8), or the normalized screening estimate (18) would address the actual general problem. The later [clock proof](../work/signed-energy-product.md) now establishes (7) pointwise and (18), and proves the energy bound directly with coefficient one. It does not claim coefficientwise positivity of (8). None of these conclusions follows from the failed Hadamard argument or from dropping a signed partition normalization.

The proved comparison applies directly in finite free cubic volumes with \(|\kappa|\le\beta_c\), and ferromagnetic domain monotonicity replaces its reference factors by the full critical \(G_c\). The canonical theorem records the local-limit passage. The crucial successful step is normalized real-character domination on the four-state clock group, rather than another finite graph calculation.
