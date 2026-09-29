# Symmetry forced by the proposed limit

Status: conditional deductions from the precise target, not a construction of its limit. Written 2026-09-29.

Write \(\Delta\) for the proposed exponent and \(\Phi_a\) for the exact field in [the problem](../input/problem.md). This note assumes convergence in law in \(\mathcal S'\) with the fixed pure-power normalization and, where moments are used, the stipulated moment convergence. It does not assume conformal invariance to prove dilation covariance.

## Dilation

For \(\lambda>0\), put \(f_\lambda(x)=f(x/\lambda)\). Directly from the lattice sum,

\[
\Phi_a(f_\lambda)=\lambda^{3-\Delta}\Phi_{a/\lambda}(f).
\]

This identity holds jointly for any finite family of tests, on the same spin probability space. Full convergence as \(a\downarrow0\) therefore implies

\[
(\Phi(f_{1,\lambda}),\ldots,\Phi(f_{k,\lambda}))
\overset{\mathrm{law}}=
\lambda^{3-\Delta}(\Phi(f_1),\ldots,\Phi(f_k)).
\]

With the required moment convergence, the same equality holds for every mixed moment. If the moment kernel is smooth off the diagonal, its restriction there satisfies \(S_n(\lambda x_1,\ldots,\lambda x_n)=\lambda^{-n\Delta}S_n(x_1,\ldots,x_n)\). Without a full limit, the identity relates the limit along \(a_j\) to the potentially different limit along \(a_j/\lambda\); it does not make either limit scale invariant.

## Translation

Let \(b\in\mathbb R^3\) and choose \(b_a\in a\mathbb Z^3\) with \(|b-b_a|\leq\sqrt3a\). Lattice translation invariance gives equality in law between \(\Phi_a(f(\cdot+b_a))\) and \(\Phi_a(f)\), jointly for any finite family. The mean-value theorem and a uniform Schwartz lattice-sum estimate yield the deterministic bound

\[
\begin{aligned}
|\Phi_a(f(\cdot+b))-\Phi_a(f(\cdot+b_a))|
&\leq c a^{3-\Delta}|b-b_a|
\sum_x\sup_{|h-b|\leq\sqrt3a}|\nabla f(ax+h)|\\
&\leq C_{f,b}a^{1-\Delta}\longrightarrow0.
\end{aligned}
\]

Here \(\Delta<1\) is essential to this particular short proof. Slutsky's theorem proves continuous translation invariance of the limiting finite-dimensional laws. The law of a random tempered distribution is determined by these evaluations. Moment invariance follows from equality in law and the assumed finite moments.

## Exact lattice symmetry

The free critical state has spin-flip symmetry and invariance under signed coordinate permutations. These pass directly to the limit. In particular all odd mixed moments vanish, and the limiting law is invariant under the cubic orthogonal group. This is a finite group; its invariance does not prove invariance under all rotations. Neither dilation nor translation establishes special conformal covariance.

## Two-point contact term

Assume also the target's off-diagonal covariance \(S_2(x,y)=|x-y|^{-2\Delta}\). Translation invariance writes the full covariance as a distribution \(K(x-y)\). The Riesz kernel \(K_0(z)=|z|^{-2\Delta}\) is locally integrable because \(2\Delta<3\), defines a tempered distribution, and is homogeneous of degree \(-2\Delta\).

The difference \(D=K-K_0\) is supported at \(z=0\). A distribution supported at a single point is a finite linear combination of derivatives of the Dirac delta. Each \(\partial^\alpha\delta_0\) is homogeneous of degree \(-3-|\alpha|\). Dilation covariance forces \(D\) to have degree \(-2\Delta\), which matches none of these degrees. Linear independence of the powers of \(\lambda\) in the scaling identity forces every coefficient to vanish. Consequently the target determines the full smeared covariance, including at coincident points:

\[
\mathbb E[\Phi(f)\Phi(g)]
=\int_{\mathbb R^3}\int_{\mathbb R^3}
f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy.
\]

This argument does not automatically exclude all higher-point partial-diagonal contributions. Such a conclusion needs additional estimates, for example the Ising pairing bound together with control of the limiting covariance.

## Uniqueness of exponent and normalization

Suppose two choices \((c_1,\Delta_1)\), \((c_2,\Delta_2)\) both give nonzero limits with the required moment convergence. At every mesh,

\[
\Phi_a^{(2)}=\frac{c_2}{c_1}a^{\Delta_1-\Delta_2}\Phi_a^{(1)}.
\]

If the exponents differ, label them so that \(\Delta_1>\Delta_2\). Tightness of each evaluation of \(\Phi_a^{(1)}\) makes every evaluation of \(\Phi_a^{(2)}\) tend to zero in probability, contradicting its nonzero limit. Thus \(\Delta_1=\Delta_2\). If both two-point coefficients are one, their limiting covariances differ by \((c_2/c_1)^2\), so positivity of the constants forces \(c_1=c_2\).

## Consequence for the research plan

Full convergence with the specified normalization already contains dilation invariance. The independent missing symmetry questions are restoration of arbitrary rotations and covariance under inversion or special conformal transformations. This reduction supplies no evidence that the requisite full limit or normalization exists.
