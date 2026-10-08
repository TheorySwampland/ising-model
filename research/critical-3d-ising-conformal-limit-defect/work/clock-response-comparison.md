# Connected four-leg response from clock comparison

Research date: 2026-10-08. The established [normalized four-state clock comparison](signed-energy-product.md) controls the connected four-leg response under a local bond change. This note gives a sharp positive logarithmic derivative bound, a uniform signed derivative bound, and an exact deletion identity with a positive sequential budget. All partition normalizations remain present. These finite statements require no continuum limit or general-order Ursell theorem.

## Setup

Let \(G=(V,E)\) be a finite graph, with free boundary, zero field, and finite real dimensionless couplings \(L\). Fix four finite nonnegative weight functions and write

\[
M_i=\sum_xw_i(x)\sigma_x,
\qquad
Q_L=-\operatorname{cum}_L(M_1,M_2,M_3,M_4).
\tag{1}
\]

The weights remain fixed when couplings change. Their supports may be disjoint, but this is not required. A four-tuple of individual spins is included by taking point weights; labels may repeat. The normalized signed comparison gives

\[
|Q_\kappa|\le Q_J,
\qquad J\ge|\kappa|.
\tag{2}
\]

Here \(J\) is nonnegative. For \(e=uv\), write \(D_e=\partial/\partial L_e\), \(E_e=\sigma_u\sigma_v\), and \(G_e=\langle E_e\rangle_J\). An absent pair can be added as an edge with zero coupling. Every derivative is evaluated at the displayed background; no assumption that a neighborhood of a boundary point remains in the comparison box is needed.

## Local derivative

For all \(J\ge|\kappa|\), including \(J_e=0\),

\[
\boxed{
|D_eQ_\kappa|\le D_eQ_J+4G_eQ_J.
}
\tag{3}
\]

The positive derivative satisfies \(D_eQ_J\ge0\). If \(J_e>0\), the stronger undivided estimates are

\[
\boxed{
0\le D_eQ_J
\le2(\coth J_e-G_e)Q_J,
\qquad
|D_eQ_\kappa|
\le2(\coth J_e+G_e)Q_J.
}
\tag{4}
\]

Thus, when \(Q_J>0\),

\[
0\le D_e\log Q_J
\le2(\coth J_e-G_e)
\le\frac4{\sinh(2J_e)}.
\tag{5}
\]

To prove these statements, first use individual source spins. In the associated four-state clock model, let

\[
c_p(L)=\langle\cos(p\cdot\theta)\rangle_L^{\rm clk},
\qquad
p=\sum_{i=1}^4\mathbf1_{x_i},
\qquad
q=\mathbf1_u-\mathbf1_v.
\]

The exact replica identities are \(Q_L=2c_p(L)\) and \(c_q(L)=\langle E_e\rangle_L\). The clock exponent contains \(2L_e\cos(q\cdot\theta)\), so

\[
D_ec_p(L)
=c_{p+q}(L)+c_{p-q}(L)-2c_p(L)c_q(L).
\tag{6}
\]

Apply normalized character comparison \(|c_r(\kappa)|\le c_r(J)\) to the three terms on the right. Recombining them into the positive derivative gives (3), including its factor \(4G_eQ_J\). Positive clock covariance follows from the same finite-group product-of-differences positivity used in the established comparison, and gives \(D_eQ_J=4\operatorname{Cov}^{\rm clk}_J(\cos(p\cdot\theta),\cos(q\cdot\theta))\ge0\).

For the quantitative upper bound, delete only \(e\) from the positive background and denote expectations there by a subscript \(0\). Set

\[
t=\tanh J_e,
\quad
m=G_0(u,v),
\quad
f=\cos(p\cdot\theta),
\quad
g=\cos(q\cdot\theta),
\quad
h=\cos(2q\cdot\theta).
\]

Since \(g\in\{-1,0,1\}\), the exact four-state identity is

\[
e^{2J_eg}=\cosh^2J_e(1+2tg+t^2h).
\]

The deleted-edge replica law gives \(\langle g\rangle_0=m\), \(\langle h\rangle_0=m^2\). Consequently

\[
\boxed{
c_p(J_e)=\frac{a+bt+ct^2}{(1+mt)^2},
\quad
a=\langle f\rangle_0,
\quad b=2\langle fg\rangle_0,
\quad c=\langle fh\rangle_0.
}
\tag{7}
\]

All three coefficients are nonnegative: products of real cosine characters are positive linear combinations of cosine characters, whose positive-reference expectations are nonnegative. This uses the stated character algebra, not an arbitrary coordinate-monomial positivity assumption.

For \(P(t)=a+bt+ct^2>0\), coefficient positivity gives \(tP'(t)\le2P(t)\). Also \(G_e=(m+t)/(1+mt)\ge t\). Hence

\[
D_e\log Q_J
=(1-t^2)\left[\frac{P'(t)}{P(t)}-\frac{2m}{1+mt}\right]
\le\frac{2(1-t^2)}{t(1+mt)}
=2(\coth J_e-G_e).
\tag{8}
\]

This proves (4)–(5). If \(J_e>0\) and \(Q_J=0\), all coefficients in (7) vanish, so \(D_eQ_J=0\); (3) then proves \(D_eQ_\kappa=0\). At \(J_e=0\), use (3), since a zero positive deficit can acquire a nonzero first derivative when an absent edge is introduced.

For the four finite smearings in (1), sum the individual-spin formulas with their nonnegative weights. The denominator in (7) is common to all source tuples, so the weighted numerator remains a quadratic with nonnegative coefficients. Equations (3)–(8) retain their constants without a source-mass factor.

## Finite weakening and current intensity

If only \(e\) is weakened from \(J_e\) to \(K_e\in(0,J_e]\), let \(s=\tanh K_e\) and retain the deleted-edge correlation \(m\). The quadratic numerator satisfies \(P(s)\ge(s/t)^2P(t)\), so

\[
\boxed{
\left[\frac{s}{t}\frac{1+mt}{1+ms}\right]^2Q_J
\le Q_K\le Q_J.
}
\tag{9}
\]

The factor refines the simpler lower bound \((s/t)^2Q_J\); its limiting value at \(K_e=0\) is zero. Applying that simpler estimate successively proves, for a finite set of weakened edges \(W\) with \(0<K_e\le J_e\),

\[
Q_K\ge Q_J\prod_{e\in W}
\left(\frac{\tanh K_e}{\tanh J_e}\right)^2.
\tag{10}
\]

This is a finite local stability estimate, not a lower bound uniform in the size of a growing window.

For four distinct source vertices \(T\), let \(I_J\) be the positive double-current sum with sources \((T,\varnothing)\), restricted to all four sources lying in one union component. Suppose \(I_J>0\), and normalize this sum to a probability law \(\nu_J^{\rm conn}\). If \(z_J\) is the sourceless current partition sum, then \(Q_J=2I_J/z_J^2\). Thus, for \(J_e>0\),

\[
\mathbb E_{\nu_J^{\rm conn}}(n_{1,e}+n_{2,e})
=J_e[D_e\log Q_J+2G_e],
\]

and (5) yields

\[
\boxed{
2J_eG_e
\le\mathbb E_{\nu_J^{\rm conn}}(n_{1,e}+n_{2,e})
\le2J_e\coth J_e.
}
\tag{11}
\]

The term \(2G_e\) restores the exact vacuum normalization; it cannot be omitted. The upper bounds (5) and (11) are sharp: on a tree with two hubs joined by \(e\) and two source leaves attached to each hub, with leaf-edge tangents \(r_1,\ldots,r_4\),

\[
Q_J=2r_1r_2r_3r_4\tanh^2J_e,
\qquad G_e=\tanh J_e.
\]

Equation (11) controls local current multiplicity even under the rare source-connection conditioning. It does not bound the geometry or spatial size of that connected component.

## Deletion response

Return to the four fixed smearings and a positive baseline \(J\). Write

\[
C_{ij}=\langle M_iM_j\rangle_J,
\quad
c_{ij}=\operatorname{Cov}_J(M_iM_j,E_e)\ge0,
\quad
B_e=\sum_{\{ij,kl\}}c_{ij}c_{kl},
\]

where the sum runs over the three pairings of the four labels. The sign follows from GKS and the nonnegative weights. A change \(J_e\mapsto J_e+\lambda\) has the exact normalized binary coordinate

\[
r=\frac{\tanh\lambda}{1+G_e\tanh\lambda}.
\]

Every raw spin moment is affine in \(r\). Expanding the fourth cumulant therefore gives

\[
\boxed{
Q_{J+\lambda e}=Q_J+rD_eQ_J+r^2B_e.
}
\tag{12}
\]

In particular, the linear coefficient contains the full connected subtraction:

\[
D_eQ_J
=-\operatorname{Cov}_J(M_1M_2M_3M_4,E_e)
+\sum_{\{ij,kl\}}(c_{ij}C_{kl}+C_{ij}c_{kl}).
\]

Let \(J^{e,-}\) flip the sign of \(e\), and \(J^{e,0}\) delete it. For \(J_e>0\), put

\[
R_e=\frac{\tanh(2J_e)}{1-G_e\tanh(2J_e)},
\qquad
p_e=\frac{t}{1-tG_e},
\qquad
\gamma_e=\frac{p_e}{R_e}
=\frac{1+t^2-2tG_e}{2(1-tG_e)}.
\tag{13}
\]

The flip coordinate is \(-R_e\), while deletion has coordinate \(-p_e\). By (2), \(Q_{J^{e,-}}\le Q_J\), so (12) gives the strengthened positive derivative bound

\[
D_eQ_J\ge R_eB_e.
\tag{14}
\]

Define the normalized two-leg flip response

\[
\Delta_e^-C_{ij}
=\langle M_iM_j\rangle_J
-\langle M_iM_j\rangle_{J^{e,-}}
=R_ec_{ij}\ge0.
\]

Eliminating the derivative between the deletion and flip versions of (12) gives the exact identity

\[
\boxed{
Q_J-Q_{J^{e,0}}
=\gamma_e(Q_J-Q_{J^{e,-}})
+\gamma_e(1-\gamma_e)
\sum_{\{ij,kl\}}\Delta_e^-C_{ij}\,\Delta_e^-C_{kl}.
}
\tag{15}
\]

Ferromagnetic comparison gives \(t\le G_e<1\), hence \((1-t)/2\le\gamma_e\le1/2\) and \(\gamma_e(1-\gamma_e)\ge(1-t^2)/4\). The first term in (15) is nonnegative. Therefore

\[
\boxed{
Q_J-Q_{J^{e,0}}
\ge\frac{\operatorname{sech}^2J_e}{4}
\sum_{\{ij,kl\}}\Delta_e^-C_{ij}\,\Delta_e^-C_{kl}.
}
\tag{16}
\]

At \(J_e=0\), both sides vanish; (16) needs no division by \(R_e\). Combining (4) and (14) also gives a local product bound

\[
R_e\sum_{\{ij,kl\}}c_{ij}c_{kl}
\le2(\coth J_e-G_e)Q_J
\qquad(J_e>0).
\tag{17}
\]

For a finite sequence of distinct deleted edges \(e_1,\ldots,e_m\), apply (16) in the successive positive backgrounds \(J^{(k)}\). If \(0\le J_e\le\beta_c\), telescoping and \(Q_{J^{(m)}}\ge0\) prove

\[
\boxed{
\sum_{k=1}^m\sum_{\{ij,kl\}}
\Delta_{e_k}^{-,(k-1)}C_{ij}\,
\Delta_{e_k}^{-,(k-1)}C_{kl}
\le4\cosh^2\beta_c\,Q_J.
}
\tag{18}
\]

The superscript \((k-1)\) matters: every response is measured in the current depleted background. This theorem gives no replacement by responses in the original graph and no assertion that a response survives a growing deletion sequence.

## Higher connected response

Fix an integer \(n\ge0\) and a list of extra response edges \(e_1,\ldots,e_n\), with repetitions allowed. Assume \(J_{e_r}>0\) for every edge in the list. Let \(\left\{\begin{smallmatrix}m\\k\end{smallmatrix}\right\}\) be a Stirling number of the second kind, and define

\[
A_m=\sum_{k=1}^m
\left\{\begin{matrix}m\\k\end{matrix}\right\}(k-1)!,
\qquad
A_1=1,\quad A_2=2,\quad A_3=6.
\]

Then the normalized four-leg response obeys

\[
\boxed{
|D_{e_1}\cdots D_{e_n}Q_\kappa|
\le
2^nA_{n+1}Q_J
\prod_{r=1}^n\coth J_{e_r}.
}
\tag{19}
\]

More directly, for two probe energies \(E_{xy}=\sigma_x\sigma_y\), \(E_{uv}=\sigma_u\sigma_v\), the full higher connected energy cumulant satisfies

\[
\boxed{
\begin{aligned}
&|\operatorname{cum}_\kappa
(E_{xy},E_{uv},E_{e_1},\ldots,E_{e_n})|\\
&\qquad\le
2^nA_{n+1}
\left(\prod_{r=1}^n\coth J_{e_r}\right)
\bigl[G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u)\bigr].
\end{aligned}
}
\tag{20}
\]

Probe pairs and response edges may overlap or repeat. Only the reference couplings of the extra differentiated edges must be positive. In particular, \(n=0\) reproduces the established energy covariance envelope. The two propagator products in (20) retain their spatial positions, with no graph-volume or partition-ratio factor.

Here is a direct proof which also gives a smaller constant. Write \(g_e=\cos(q_e\cdot\theta)\), \(h_e=\cos(2q_e\cdot\theta)\), and \(t_e=\tanh J_e\). Multiplying the exact positive edge weight from (7) by a power of \(g_e\) gives, after removing its common \(\cosh^2J_e\) factor,

\[
\begin{array}{c|ccc}
 &1&g_e&h_e\\ \hline
m=0&1&2t_e&t_e^2\\
m\text{ odd}&t_e&1+t_e^2&t_e\\
m>0\text{ even}&(1+t_e^2)/2&2t_e&(1+t_e^2)/2.
\end{array}
\tag{21}
\]

This follows from \(g_e^3=g_e\) and \(g_e^2=(1+h_e)/2\). Each row is coefficientwise bounded by its first row times

\[
L_e(m)=
\begin{cases}
1,&m=0,\\
\coth J_e,&m\text{ odd},\\
(1+\coth^2J_e)/2,&m>0\text{ even}.
\end{cases}
\tag{22}
\]

For an arbitrary cosine character \(f_p\), the uniform product measure integral of \(f_p\) times any product of real cosine characters is nonnegative: expansion into complex characters has nonnegative coefficients, and every character integral is zero or one. Thus coefficientwise replacement in (21), edge by edge, is legitimate after integration against all the other positive edge weights. It proves

\[
0\le
\left\langle f_p\prod_e g_e^{m_e}\right\rangle_J
\le
c_p(J)\prod_eL_e(m_e).
\tag{23}
\]

Normalized character comparison and the cosine product-to-sum formula also give

\[
\left|
\left\langle f_p\prod_e g_e^{m_e}\right\rangle_\kappa
\right|
\le
\left\langle f_p\prod_e g_e^{m_e}\right\rangle_J.
\tag{24}
\]

No positive sign is assumed for individual coordinate monomials in a different replica representation.

Let \(F_m=\sum_{k=0}^m k!\left\{\begin{smallmatrix}m\\k\end{smallmatrix}\right\}\), with \(F_0=1\). For a subset \(I\subseteq[n]\), let \(m_e(I)\) count its occurrences of edge \(e\), and put

\[
\mathcal B_n(J;e_1,\ldots,e_n)
=\sum_{I\subseteq[n]}F_{n-|I|}
\prod_eL_e(m_e(I)).
\tag{25}
\]

Differentiation of a normalized clock expectation gives

\[
D_{e_1}\cdots D_{e_n}c_p(\kappa)
=2^n\operatorname{cum}^{\rm clk}_\kappa
(f_p,g_{e_1},\ldots,g_{e_n}).
\]

In the cumulant partition formula, designate the unique block containing \(f_p\); its other labels form \(I\). Bound that block by (23)–(24), and every remaining block moment by one since \(|g_e|\le1\). Summing the absolute cumulant coefficients for partitions of the remaining labels gives exactly \(F_{n-|I|}\). Therefore

\[
|D_{e_1}\cdots D_{e_n}c_p(\kappa)|
\le2^n\mathcal B_n\,c_p(J).
\tag{26}
\]

Since \(L_e(m)\le\coth^mJ_e\) and \(\coth J_e\ge1\), the distinguished-block partition count yields

\[
\mathcal B_n
\le A_{n+1}\prod_{r=1}^n\coth J_{e_r}.
\tag{27}
\]

Using \(Q=2c_p\) proves (19), also with the improved constant \(\mathcal B_n\). Nonnegative finite four-leg smearings preserve the inequality by multilinearity.

For (20), use the already established exact clock identity

\[
\operatorname{Cov}_L(E_{xy},E_{uv})
=c_{p_-}(L)-c_{p_+}(L),
\qquad
p_\pm=\mathbf1_x+\mathbf1_y
\pm(\mathbf1_u+\mathbf1_v).
\]

The corresponding positive sum is
\(c_{p_-}(J)+c_{p_+}(J)=G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u)\).
Differentiate the difference \(n\) times. On the Ising side these derivatives are exactly the joint energy cumulant displayed in (20); on the clock side (26) bounds the two terms by their positive sum. This proves (20), again with \(\mathcal B_n\) replacing the cruder constant in (27).

At the homogeneous critical reference, the constants in (19)–(20) depend only on the fixed derivative order and \(\beta_c\). They give no summation control over the positions of the extra response edges, since those positions enter these estimates only through their local coupling constants. They do not establish a third derivative or analyticity of an infinite line pressure.

Subsequent estimates add spatial information with different scopes. The [positive three-energy theorem](spatial-energy-response.md) gives the sharp sum of eight three-propagator cycles; its general signed pointwise extension remains open. The [signed line-continuity theorem](line-response-continuity.md) first gave a logarithmic operator modulus. The later [signed row theorem](signed-spatial-third-response.md) proves double summability, a Lipschitz covariance bound, and the actual third softened-pressure derivative by a finite outward-reference and complex-parameter argument. The [four-charge flow theorem](four-charge-flow.md) supplies an active-source-edge probability in the positive fourth-deficit derivative bound and passes that event to an actual critical internal-flow law. None of these statements establishes unrestricted three-dimensional response summability.

## Critical passage and scope

For fixed finite source weights, a fixed finite response edge set, and a fixed finite deletion window, every spin response above is a function of finitely many spin moments and bounded local tilt factors. The [canonical critical convergence](thermodynamic-limit.md) therefore passes the undivided spin-response identities and inequalities to the infinite cubic model and its admissible signed coupling fields. Derivatives there are defined by the analytic local tilt, whose explicit moment formula agrees with the finite-volume derivative; no infinite partition function is differentiated. Equation (11) is stated for the finite-volume normalized current law; no identification with an infinite-volume all-connected conditioning is required or asserted.

At the homogeneous reference \(J_e=\beta_c\), equation (4) has a uniform local constant, and (16) has coefficient \(\operatorname{sech}^2\beta_c/4\). These retain the four original source weights and their connected deficit. A lower bound on a signed local derivative would therefore imply a lower bound on the positive four-leg deficit, while (18) limits the cumulative normalized pair response during deletion.

The estimates do not supply that macroscopic derivative lower bound, prevent screening by depletion, or establish a continuum non-Gaussian limit. In particular, the local current-intensity estimate is distinct from a spatial occupation or escape estimate.

The [positive parity representation](charged-cut-parity-response.md#common-parity-kernel) gives normalized nonnegative source and bond-response kernels under one actual four-Ising parity law. The resulting auxiliary source law has critical entropy at most \(6\log R+C\) and a bounded finite-window cooling likelihood. Its bond response can have mass where the source kernel vanishes, and its exact thermal derivative retains a separate conditional-kernel term alongside energy transport. Neither that singular mass nor the remainder is removed by the source entropy bound; the cooled entropy estimate also retains the full thermal loss.

## Review

The derivative and deletion derivations were independently audited in [the derivative review](../msg/clock-derivative-bound-review.md) and [the bond-response review](../msg/four-leg-bond-response-review.md). The [synthesis review](../msg/clock-response-comparison-review.md) audits the final canonical file and the all-order response derivation. Detailed source notes record [the derivative](../msg/clock-derivative-bound.md), [the deletion](../msg/four-leg-bond-response.md), and [the higher response](../msg/clock-higher-response-bound.md). No finite scan or general-order literature claim is used.
