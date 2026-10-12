# Clock comparison: independent review

Review date: 2026-10-08. The proposed finite-group proof passes independent algebra review. It proves the coefficient-one signed energy covariance comparison on every finite zero-field Ising graph with free boundary, for arbitrary finite real couplings \(\kappa\) and reference couplings \(J_e\ge|\kappa_e|\). No numerical scan or test was used.

## Finite-group positivity

Let \(N=|V|\) and let \(\theta,\phi\) be independent uniform elements of \((\tfrac\pi2\mathbb Z/2\pi\mathbb Z)^V\). For integer character vectors \(p_j\), put \(f_j(\theta)=\cos(p_j\cdot\theta)\). Choose any plus or minus sign for each of \(L\) factors, with \(m\) minus signs.

Use \(a,b\in(\mathbb Z/8\mathbb Z)^V\) with matching coordinatewise parity and set

\[
\theta=\frac\pi4(a+b),\qquad \phi=\frac\pi4(a-b).
\]

There are \(32\) permitted pairs per vertex. The map to a pair of clock spins is onto with exactly two preimages per vertex: its kernel is \(\{(0,0),(4,4)\}\). Consequently uniform measure on the permitted pairs pushes forward to the required uniform clock-pair measure, with multiplicity \(2^N\).

For a parity vector \(\varepsilon\in\{0,1\}^V\), define

\[
A_\varepsilon=
\sum_{a\equiv\varepsilon\pmod2}
\prod_{j:\,+}\cos\!\left(\frac\pi4p_j\cdot a\right)
\prod_{j:\,-}\sin\!\left(\frac\pi4p_j\cdot a\right).
\]

The cosine addition identities give the exact formula

\[
\mathbb E_0\prod_{j=1}^L[f_j(\theta)\pm f_j(\phi)]
=\frac{2^L(-1)^m}{32^N}\sum_\varepsilon A_\varepsilon^2.
\]

Inversion \(a\mapsto-a\) preserves each parity class and multiplies the summand defining \(A_\varepsilon\) by \((-1)^m\). Every \(A_\varepsilon\) therefore vanishes when \(m\) is odd. When \(m\) is even, the displayed expression is nonnegative. This proves the needed mixed-sign positivity, including the even-order torsion issue in the half-angle change of variables.

## Normalized comparison

Write \(V_e(\theta)=\cos(\theta_i-\theta_j)\) and let the clock Gibbs exponent be \(2\sum_e\kappa_eV_e\). For any cosine character \(f\), the numerator of \(\langle f\rangle_J\pm\langle f\rangle_\kappa\), after multiplying by the two positive clock partition functions, is

\[
\mathbb E_0\left[(f(\theta)\pm f(\phi))
\exp\left\{\sum_e(J_e+\kappa_e)(V_e(\theta)+V_e(\phi))
+\sum_e(J_e-\kappa_e)(V_e(\theta)-V_e(\phi))\right\}\right].
\]

All expansion coefficients are nonnegative since \(J_e\pm\kappa_e\ge0\). Every integrated term is nonnegative by the preceding identity. The series is absolutely convergent on the finite state space. Thus

\[
|\langle f\rangle_\kappa|\le\langle f\rangle_J.
\]

This is a normalized comparison; no partition-ratio factor is omitted.

## Ising consequence

For two independent Ising replicas with the same couplings, set

\[
z_x=e^{-i\pi/4}\frac{\sigma_x+i\tau_x}{\sqrt2}
=\frac{\sigma_x+\tau_x+i(\tau_x-\sigma_x)}2=e^{i\theta_x}.
\]

This bijects each replica-spin pair with a uniform four-state clock spin and converts the two-replica interaction exactly to \(2\kappa_{xy}\cos(\theta_x-\theta_y)\).

Put \(\alpha=\theta_x+\theta_y\), \(\beta=\theta_u+\theta_v\). Direct multiplication gives

\[
\sin\alpha=-\frac{\sigma_x\sigma_y-\tau_x\tau_y}2,
\qquad
\cos\alpha=\frac{\sigma_x\tau_y+\tau_x\sigma_y}2.
\]

Replica independence consequently yields

\[
\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)
=\langle\cos(\alpha-\beta)\rangle_\kappa
-\langle\cos(\alpha+\beta)\rangle_\kappa,
\]

whereas the sum of these two clock expectations in the positive reference equals

\[
2\langle\cos\alpha\cos\beta\rangle_J
=G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u).
\]

Applying normalized cosine comparison to both characters and then the triangle inequality proves the coefficient-one bound. These identities remain valid for shared or repeated endpoints; a degenerate probe \(x=y\) has zero covariance. Separately, expanding \(\operatorname{Re}(z_xz_yz_uz_v)\) gives \(-U_4^\kappa/2\), so the same comparison also proves \(|U_4^\kappa|\le-U_4^J\).

## Attribution scope

The argument has the mixed-sign positivity structure associated with Ginibre's general Griffiths framework. The [publisher record for Ginibre (1970)](https://link.springer.com/article/10.1007/BF01646537) was inspected, but the checked primary endpoints exposed only the abstract, not Example 4. This review therefore does not claim direct verification of that example's wording. The complete finite-group argument above supplies the needed positivity independently and does not rely on CJN's auxiliary proposition, ferromagnetic current connectivity, or a numerical certificate.
