# A square-root modulus for the local vacuum degree

Research date: 2026-10-08. The critical nonlinear prediction screen and the ordinary infrared bound give a quantitative homogeneous nearest-neighbor continuity estimate:
\[
0\le G_{\beta_c}^{\mathrm f}(0,e_1)
-G_{\beta_c-s}^{\mathrm f}(0,e_1)\le C\sqrt s.
\]
It upgrades the homogeneous coefficient in the queried-edge refund from qualitative continuity to \(\epsilon_c(\tau)\le C\sqrt\tau\). The proof uses a fixed finite separating shell, finite-box thermal interpolation, and an optimized box size. It assumes no summability of the infinite-volume energy covariance.

## Finite-cube boundary error

Work in the prescribed homogeneous nearest-neighbor critical free state on \(\mathbb Z^3\). Fix \(e=\{0,e_1\}\), and choose the standing infrared constant \(K_*\ge1\) so that
\[
G_c(x,y)\le\frac{K_*}{1+\|x-y\|_\infty}.
\]
For an integer \(L\ge2\), define
\[
\Lambda_L=\{z:\|z\|_\infty<L\},\qquad
\Gamma_L=\{z:\|z\|_\infty=L\}.
\tag{VM1}
\]
Both endpoints of \(e\) lie in \(\Lambda_L\). Deleting the finite vertex set \(\Gamma_L\) separates this cube from the remaining graph. The component containing \(e\) then has exactly the finite free Ising law on \(\Lambda_L\). The accepted [critical nonlinear vertex-deletion inequality](../work/boundary-prediction-deletion.md#nonlinear-deletion-bound) therefore gives
\[
0\le G_c(0,e_1)-G_{\Lambda_L,\beta_c}^{\mathrm f}(0,e_1)
\le P_{\Gamma_L}^c(0,e_1).
\]
The distances of \(0,e_1\) from \(\Gamma_L\) are respectively \(L\) and \(L-1\). The accepted [nonlinear prediction screen](../work/boundary-prediction-screen.md#nonlinear-prediction-screen) yields
\[
\boxed{
0\le G_c(0,e_1)-G_{\Lambda_L,\beta_c}^{\mathrm f}(0,e_1)
\le\frac{12K_*}{2L-1}\le\frac{12K_*}{L}.
}
\tag{VM2}
\]
Only a finite observed set is deleted. The equality with the free interior cube follows from the exact separation; it does not compare different infinite boundary conditions.

## Finite thermal derivative

For \(0\le\beta\le\beta_c\), write
\[
g_L(\beta)=G_{\Lambda_L,\beta}^{\mathrm f}(0,e_1).
\]
Finite-volume differentiation is exact:
\[
g_L'(\beta)
=\sum_{f=\{u,v\}\in E(\Lambda_L)}
\operatorname{Cov}_{\Lambda_L,\beta}^{\mathrm f}
(\sigma_0\sigma_{e_1},\sigma_u\sigma_v).
\tag{VM3}
\]
GKS makes each term nonnegative. The accepted four-spin Lebowitz inequality, including repeated labels, bounds it above by
\[
G_{\Lambda_L,\beta}^{\mathrm f}(0,u)
G_{\Lambda_L,\beta}^{\mathrm f}(e_1,v)
+G_{\Lambda_L,\beta}^{\mathrm f}(0,v)
G_{\Lambda_L,\beta}^{\mathrm f}(e_1,u).
\]
Each factor is at most the corresponding full critical covariance by coupling and domain monotonicity. Put
\[
r(e,f)=\min_{x\in\{0,e_1\},\,y\in\{u,v\}}
\|x-y\|_\infty.
\]
Every displayed pair distance is at least \(r(e,f)\), so
\[
0\le
\operatorname{Cov}_{\Lambda_L,\beta}^{\mathrm f}(\sigma_e,\sigma_f)
\le\frac{2K_*^2}{(1+r(e,f))^2}.
\tag{VM4}
\]
This bound also covers \(f=e\) and shared endpoints: the repeated-label inequality and \(G_c(x,x)=1\le K_*\) are valid there.

The number of lattice edges at distance \(r\) from the fixed edge \(e\) is at most \(C_0(r+1)^2\). Indeed, one of their endpoints lies in the radius-\(r\) vertex shell of the two-point set \(\{0,e_1\}\), whose cardinality is \(O((r+1)^2)\), and each such vertex has six incident edges. For \(f\in E(\Lambda_L)\), one has \(r(e,f)\le L-1\). Therefore (VM3)–(VM4) give the uniform finite-box bound
\[
\boxed{0\le g_L'(\beta)\le C_1K_*^2L,
\qquad 0\le\beta\le\beta_c.}
\tag{VM5}
\]
The linear growth in \(L\) is retained. No infinite energy susceptibility has been asserted finite.

## Homogeneous modulus

Take \(0<s\le\min\{\beta_c,1/4\}\). The homogeneous free correlation at \(\beta_c-s\) dominates its finite-cube value. Combining (VM2) with the integral of (VM5) gives, for every integer \(L\ge2\),
\[
\begin{aligned}
0\le G_c(0,e_1)-G_{\beta_c-s}^{\mathrm f}(0,e_1)
&\le G_c(0,e_1)-g_L(\beta_c-s)\\
&\le\frac{12K_*}{L}+C_1K_*^2sL.
\end{aligned}
\tag{VM6}
\]
Choose \(L=\lceil s^{-1/2}\rceil\), which is at least two. Then \(L^{-1}\le\sqrt s\) and \(sL\le\sqrt s+s\le2\sqrt s\). Hence
\[
\boxed{
0\le G_c(0,e_1)-G_{\beta_c-s}^{\mathrm f}(0,e_1)
\le C_2\sqrt s.
}
\tag{VM7}
\]
All constants depend only on the fixed critical model and its infrared constant. By translation and cubic symmetry the same bound holds at any nearest-neighbor edge.

## Queried-edge refund coefficient

Use the notation of [queried-edge-cost-refund.md](queried-edge-cost-refund.md#homogeneous-cooled-comparison):
\[
t(u)=t_ce^{-u},\quad
\beta(u)=\operatorname{arctanh}t(u),\quad
a(u)=\frac{t(u)}{1-t(u)^2},
\]
\[
v_c=2a_c[G_c(0,e_1)-t_c],\qquad
v_{\mathrm{hom}}(u)=2a(u)[G_{\beta(u)}^{\mathrm f}(0,e_1)-t(u)].
\]
Because \(-\beta'(u)=a(u)\le a_c\),
\[
0\le s(u):=\beta_c-\beta(u)\le a_cu.
\]
For sufficiently small fixed \(u_0>0\), (VM7) applies throughout \(0<u\le u_0\). Also \(0\le a_c-a(u)\le C_3u\) by the smooth formula for \(a\).

Let \(G_u=G_{\beta(u)}^{\mathrm f}(0,e_1)\). The homogeneous monotonicity already proved in the refund note gives \(v_c-v_{\mathrm{hom}}(u)\ge0\). Its exact algebraic expansion is
\[
\begin{aligned}
v_c-v_{\mathrm{hom}}(u)
={}&2a_c[G_c(0,e_1)-G_u]
+2[a_c-a(u)][G_u-t(u)]\\
&-2a_c[t_c-t(u)].
\end{aligned}
\]
Since \(0\le G_u-t(u)\le1\), dropping the final nonpositive term and applying (VM7) proves
\[
\boxed{
0\le v_c-v_{\mathrm{hom}}(u)\le C_4\sqrt u,
\qquad 0<u\le u_0.
}
\tag{VM8}
\]
Consequently the actual homogeneous refund coefficient satisfies
\[
\boxed{
0\le\epsilon_c(\tau)
=\frac1\tau\int_0^\tau
[v_c-v_{\mathrm{hom}}(u)]\,du
\le\frac{2C_4}{3}\sqrt\tau,
\qquad0<\tau\le u_0.
}
\tag{VM9}
\]
In particular the existing original-law refunded observer certificate strengthens to
\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+\mathcal K(\tau)}\tau
-\mathbb E_{\zeta_0}\mathfrak R_W(F)
-C\sqrt\tau\,\mathbb E_{\zeta_0}|F\cap W|
\right]_+.
}
\tag{VM10}
\]
Replacing the exact coefficient \(\epsilon_c\) by its larger explicit upper bound is in the required direction.

## Scope and verification

This is a local energy and vacuum-degree continuity estimate for approaching the critical coupling from below. Its application keeps the original profile family, normalization, thermal window, complete stopping law, and cooling staircase fixed. It supplies a rate for one coefficient; it does not by itself control the growing product \(\sqrt{\tau_R}\,\mathbb E|F\cap W_R|\), the retained-edge proxy, or the positivity of (VM10). It supplies no new critical exponent or positive continuum fourth deficit.

The research lead independently reconstructed the boundary and finite-derivative argument before this manuscript was written. A joint-source reviewer independently checked the finite shell distances and summation. The [complete actual-file review](thermal-vacuum-modulus-review.md) then passed (VM1)–(VM10), the finite-volume interfaces, the degree conversion, the integration factor, and the growing-window scope. It discloses that prior formula contribution. No numerical experiment, new peer input, navigation edit, or commit was used.
