# A normalized four-leg bond-response bound

Research date: 2026-10-08. This note uses the established [four-state clock comparison](../work/signed-energy-product.md), including normalized signed fourth-cumulant domination. It derives a finite bond-response lower bound for the connected four-leg observable itself. The derivation is binary reweighting and exact cumulant algebra; no additional correlation comparison, finite scan, or general cumulant monotonicity theorem is assumed.

## Setup

Work on a finite zero-field Ising graph with free boundary and nonnegative couplings \(J\). Let

\[
M_i=\sum_x w_i(x)\sigma_x,\qquad i=1,2,3,4,
\]

where the four finite weight functions are nonnegative and held fixed while a coupling changes. Pairwise disjoint supports may be imposed to retain four distinct spatial legs; the identities below do not fuse any of them. Put

\[
Q_J=-\operatorname{cum}_J(M_1,M_2,M_3,M_4)\ge0.
\]

Fix one edge \(e=uv\), write \(E=\sigma_u\sigma_v\), and define baseline quantities

\[
g=\langle E\rangle_J,\qquad
C_{ij}=\langle M_iM_j\rangle_J,\qquad
c_{ij}=\operatorname{Cov}_J(M_iM_j,E)\ge0.
\]

The last sign follows by expanding the nonnegative weights and applying GKS to each spin-product covariance. Let

\[
D_e=\frac{\partial Q_J}{\partial J_e},\qquad
B_e=c_{12}c_{34}+c_{13}c_{24}+c_{14}c_{23}\ge0.
\tag{1}
\]

All derivatives are finite-volume derivatives with the external weights fixed.

## Exact one-bond coordinate

Change only \(J_e\) to \(J_e+\lambda\), where \(\lambda\) may be positive or negative. For any observable \(O\),

\[
\langle O\rangle_{J+\lambda e}
=
\frac{\langle O\rangle_J+
\tanh\lambda\,\langle OE\rangle_J}
{1+g\tanh\lambda}
=
\langle O\rangle_J+r\,\operatorname{Cov}_J(O,E),
\]

with

\[
r=\frac{\tanh\lambda}{1+g\tanh\lambda}.
\tag{2}
\]

The denominator is positive because \(|g|<1\) at finite couplings and \(|\tanh\lambda|<1\). In particular, every raw moment is affine in \(r\).

Zero field makes each \(\langle M_i\rangle\) vanish. Expanding

\[
Q=-\langle M_1M_2M_3M_4\rangle+
C_{12}C_{34}+C_{13}C_{24}+C_{14}C_{23}
\]

therefore gives the exact quadratic identity

\[
\boxed{\qquad
Q_{J+\lambda e}=Q_J+rD_e+r^2B_e.
\qquad}
\tag{3}
\]

Indeed, the linear coefficient equals the derivative in \(\lambda\) at zero because \(r'(0)=1\); the quadratic coefficient is precisely (1). Explicitly,

\[
D_e=
-\operatorname{Cov}_J(M_1M_2M_3M_4,E)
+\sum_{\{ij,kl\}}
(c_{ij}C_{kl}+C_{ij}c_{kl}),
\tag{4}
\]

where the sum has the three pairings of the four labels.

## Derivative lower bound

Let \(J^{e,-}\) replace \(J_e\) by \(-J_e\), and set

\[
R_e=\frac{\tanh(2J_e)}{1-g\tanh(2J_e)}\ge0.
\tag{5}
\]

A sign flip corresponds to \(r=-R_e\). The normalized signed cumulant comparison, summed with the four nonnegative weight functions, gives

\[
|Q_{J^{e,-}}|\le Q_J.
\tag{6}
\]

In particular \(Q_{J^{e,-}}\le Q_J\). Inserting \(r=-R_e\) into (3) proves, when \(J_e>0\),

\[
\boxed{\qquad
D_e\ge R_e B_e.
\qquad}
\tag{7}
\]

At \(J_e=0\), continuity from positive \(J_e\) gives \(D_e\ge0\). Thus the same signed comparison supplies both ordinary positive coupling monotonicity of \(Q\) and its quantitative strengthening (7).

For four individual spins, the established clock identity writes \(Q=2\langle\cos(\theta_1+\theta_2+\theta_3+\theta_4)\rangle\). Hence \(D_e=4\operatorname{Cov}_{\rm clock}(\cos(\theta_1+\theta_2+\theta_3+\theta_4),\cos(\theta_u-\theta_v))\). Equation (7) is a normalized lower bound on this positive clock covariance in terms of products of two Ising energy responses.

More generally, for a weakening whose coordinate is \(r=-s\), \(0\le s\le R_e\), equations (3) and (7) give

\[
Q_J-Q_{J+\lambda e}
=sD_e-s^2B_e
\ge s(R_e-s)B_e.
\tag{8}
\]

This interval includes deletion and continues through to the full sign flip. It does not assert monotonicity of \(Q\) throughout the signed interval: it compares each intermediate value to the original positive endpoint.

## Exact deletion/flip decomposition

Write \(J^{e,0}\) for deletion of the edge and define the normalized two-leg sign-flip responses

\[
\Delta_e^- C_{ij}
=
\langle M_iM_j\rangle_J
-\langle M_iM_j\rangle_{J^{e,-}}
=
R_e c_{ij}\ge0.
\tag{9}
\]

Put \(t=\tanh J_e\). The deletion coordinate is \(-p_e\), where

\[
p_e=\frac{t}{1-tg},
\qquad
\gamma_e=\frac{p_e}{R_e}
=\frac{1+t^2-2tg}{2(1-tg)}.
\tag{10}
\]

For \(J_e>0\), \(t\le g<1\) by ferromagnetic coupling monotonicity, so

\[
\frac{1-t}{2}\le\gamma_e\le\frac12.
\tag{11}
\]

Using (3) at deletion and at the sign flip eliminates \(D_e\) and yields

\[
\boxed{
\begin{aligned}
Q_J-Q_{J^{e,0}}
&=\gamma_e\bigl(Q_J-Q_{J^{e,-}}\bigr)\\
&\quad+\gamma_e(1-\gamma_e)
\sum_{\{ij,kl\}}
\Delta_e^- C_{ij}\,\Delta_e^- C_{kl}.
\end{aligned}
}
\tag{12}
\]

This is an equality between normalized finite-volume quantities. The first term is nonnegative by (6). Moreover \(\gamma_e(1-\gamma_e)\ge(1-t^2)/4\), so

\[
\boxed{
Q_J-Q_{J^{e,0}}
\ge
\frac{1-\tanh^2J_e}{4}
\sum_{\{ij,kl\}}
\Delta_e^- C_{ij}\,\Delta_e^- C_{kl}.
}
\tag{13}
\]

At \(J_e=0\), both deletion and sign-flip responses vanish, so (13) remains valid without dividing by \(R_e\).

The left side of (13) is a change in the connected fourth cumulant with the four original legs, not the cumulant alone and not a covariance of fused local sources. The right side retains two separately normalized two-leg responses. A sign-flipped microscopic bond is exactly the local closed-twist insertion already used in the unit's bulk-response construction.

For an actual critical bond \(J_e=\beta_c\), the coefficient is the volume-independent constant \(\frac14\operatorname{sech}^2\beta_c\). The local sign-flip partition ratio is already contained in (9); no global defect normalization occurs.

## Finite deletion budget

Let \(e_1,\ldots,e_m\) be distinct edges, and delete them in that order. Let \(J^{(0)}=J\) and \(J^{(k)}=J\) with \(e_1,\ldots,e_k\) deleted. For each step define \(\Delta_{e_k}^{-,(k-1)}C_{ij}\) in the current positive background \(J^{(k-1)}\). Telescoping (13) gives

\[
\begin{aligned}
Q_J-Q_{J^{(m)}}
\ge
\sum_{k=1}^m
\frac{1-\tanh^2J_{e_k}}4
\sum_{\{ij,kl\}}
\Delta_{e_k}^{-,(k-1)}C_{ij}\,
\Delta_{e_k}^{-,(k-1)}C_{kl}.
\end{aligned}
\tag{14}
\]

Every summand is nonnegative. If \(0\le J_e\le\beta_c\), then \(Q_{J^{(m)}}\ge0\), so

\[
\boxed{
\sum_{k=1}^m\sum_{\{ij,kl\}}
\Delta_{e_k}^{-,(k-1)}C_{ij}\,
\Delta_{e_k}^{-,(k-1)}C_{kl}
\le4\cosh^2\beta_c\,Q_J.
}
\tag{15}
\]

This is a normalized finite-window bound with no interaction-error term. Its price is explicit: the response at each step belongs to the successively depleted background. No monotonicity claim permits replacing these by responses in the original background. Quantitatively preventing that depletion from screening the four-leg response remains a further task.

## Limit and scope

For a fixed finite collection of sources and a fixed finite edge window, the already established critical local convergence and finite insertion identity pass (3), (7), and (12)–(15) to the canonical infinite-volume state. The same passage applies to fixed finite lattice smearings with every source normalization contained in the weights.

These statements do not assert a mesh-uniform positive lower bound, survival of a response under a growing sequence of deletions, or non-Gaussianity of a continuum limit. They provide an exact higher-response interface and a positive sequential budget from the now-proved normalized signed fourth-cumulant comparison.
