# Normalized hub occupation audit

Research date: 2026-10-08. The scaling calculation below independently checks a refinement of [two-hub-switching.md, equation (13)](two-hub-switching.md). It concerns the product-seed second-moment certificate, not the actual fourth cumulant.

## Finite switch

On a finite zero-field ferromagnetic Ising graph, set \(S=\{a,b,c,d\}\) and initially take six distinct marks. Switching on the all-connected event gives

\[
\begin{aligned}
T_{zw}
&:=G_{ab}G_{cd}\mathbb P^{ab,cd}(a,b,c,d,z,w\text{ connected})\\
&=G_S\mathbb P^{S,\varnothing}(a,b,c,d,z,w\text{ connected})\\
&\le G_S\mathbb P^{S,\varnothing}(z\leftrightarrow w)
=G_{zw}G_{S\triangle\{z,w\}}.
\end{aligned}
\tag{1}
\]

The final equality is pair-source switching. Clearing normalizers handles zero-coupling degeneracies. Source sets use symmetric difference for repeated marks; in particular \(T_{zz}=T_z\). Independently, \(T_{zw}\le\min\{Q_S/2,T_z,T_w\}\), where \(Q_S=-U_4(S)\).

## Normalized scale

Take \(w_i(x)=b_Rf_i(x/R)\) for the four fixed nonnegative smooth tests, each positive on a cube, with pairwise disjoint compact supports. Let \(\Omega_R\) be a hub window of diameter \(O(R)\). All quantities in this paragraph are spin moments of the prescribed critical free state on \(\mathbb Z^3\). Write

\[
F_i(z)=\langle M_i\sigma_z\rangle,\quad C_{ij}=\langle M_iM_j\rangle,
\quad V_i=C_{ii},\quad V_* =\sqrt{\prod_iV_i},\quad
D=-\kappa(M_1,M_2,M_3,M_4),
\]

\[
\chi_R=\sum_{x\in Q_R}G(x),\qquad B_{CR}=\sum_{x\in Q_{CR}}G(x)^2.
\]

The positive-cube variance estimate and MMS comparison used in [hub-current-bound.md](hub-current-bound.md) give

\[
\sup_zF_i(z)^2\le C\frac{\chi_R}{R^3}V_i,
\qquad C_{ij}\le\sqrt{V_iV_j},\qquad
\chi_R\le CR^2,\quad B_{CR}\le CR.
\tag{2}
\]

Set \(\alpha_R=\chi_R/R^3\). For the smeared bond response \(\mathcal F_{ij}\) and shifted fourth deficit \(Q_{ijk,z}\), the finite inequalities in the linked two-hub note imply

\[
0\le\mathcal F_{ij}(z,w)\le F_i(z)F_j(w)+F_i(w)F_j(z),
\qquad Q_{ijk,z}\le2C_{ij}F_k(z).
\]

Consequently \(\mathcal F_{ij}\mathcal F_{k\ell}\le C\alpha_R^2V_*\) and \(F_i(z)Q_{jk\ell,w}\le C\alpha_RV_*\). The hub sums obey

\[
\sum_{z,w\in\Omega_R}G(z,w)\le CR^3\chi_R,
\qquad\sum_{z,w\in\Omega_R}G(z,w)^2\le CR^3B_{CR}.
\tag{3}
\]

Apply these estimates to the independently audited finite response bound, equation (10) of the linked note. Fix \(R\), hence all finite source and hub sums, before taking a free-box exhaustion. Finite spin moments converge, so

\[
\boxed{
\limsup_{\Lambda\uparrow\mathbb Z^3}
\sum_{z,w\in\Omega_R}\mathcal T_{zw}^{\Lambda}
\le C\left[R^3B_{CR}D+\chi_R^2V_*\right].}
\tag{4}
\]

Here \(\mathcal T_{zw}^{\Lambda}\) is the four-source smear of the finite-box occupation mass. No limit of an individual nonlocal current connectivity event is assumed. If hubs are required distinct in the response bound, handle the diagonal by \(\sum_z\mathcal T_{zz}^{\Lambda}\le|\Omega_R|D^{\Lambda}/2\); its limit is absorbed in (4), since \(B_{CR}\ge1\).

## Certificate ceiling

The product seed satisfies

\[
L:=\sum_{z\in\Omega_R}\prod_iF_i(z)
\le C\frac{\chi_R^2}{R^3}V_*.
\tag{5}
\]

In each finite box, weighted Cauchy–Schwarz gives
\(2(L^{\Lambda})^2\le D^{\Lambda}\sum_{z,w}\mathcal T_{zw}^{\Lambda}\).
Pass using the finite-spin limits \(L^{\Lambda}\to L\), \(D^{\Lambda}\to D\), and the limsup bound (4). With

\[
\delta=D/V_*,\qquad \ell=L/V_*,\qquad A=R^3B_{CR},\qquad H=\chi_R^2,
\]

the resulting constraint is \(C(A\delta^2+H\delta)\ge2\ell^2\). Both \(A,H\) are positive. The best lower certificate obtained by solving this quadratic is

\[
\delta\ge r_R
:=\frac{\sqrt{H^2+8A\ell^2/C}-H}{2A}
=\frac{4\ell^2}{C\left(\sqrt{H^2+8A\ell^2/C}+H\right)}.
\tag{6}
\]

Therefore

\[
\boxed{
r_R\le\frac{2\ell^2}{CH}
\le C\frac{\chi_R^2}{R^6}
\le CR^{-2}.}
\tag{7}
\]

For comparison, pointwise switching gives \(Q(a,b,c,d)\le2G_{ab}G_{cd}\), hence \(D\le2V_*\). Closing (4) with this bound gives the simpler valid certificate

\[
D\ge\mathcal C_R
:=\frac{2L^2}{C(A+H)V_*},
\qquad
\frac{\mathcal C_R}{V_*}\le C\frac{\chi_R^2}{R^6}\le CR^{-2},
\tag{8}
\]

after enlarging the fixed constant \(C\). Bound (7) shows that the same ceiling already applies to the optimal quadratic solution, before this simplification.

The ceiling concerns the specified product seed and generic second-moment majorant. It does not upper-bound the actual second moment, the actual deficit \(D\), or a certificate using a stronger shifted-fourth-deficit seed. No nonlocal current-event limit is used.
