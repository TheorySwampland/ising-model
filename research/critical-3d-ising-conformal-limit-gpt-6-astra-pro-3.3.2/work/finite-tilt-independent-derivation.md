# Independent finite-tilt response derivation and review

Adoption record: this independently written scratch derivation is retained in research batch 18 as mathematical provenance. The separate [final-file review](review-finite-tilt-endpoint-response.md) checks the completed main manuscript and its repaired general score-domain condition. The labels in this derivation belong to this file and differ from those in the main proof.

Research date: 2026-10-07. Task: root's proposed all-order endpoint response operator for Ising unit 3.3.2. Repository evidence read at main `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`. This is scratch mathematics, not a review of a final published manuscript. The root proposal has been independently reconstructed below. The centered `1/M` improvement and its positive remainder were derived in this reviewer branch and sent to root for an independent check. No existing unit file was edited.

## 1. Precise model and fixed-source domain

Let the base law be a finite zero-field Ising ferromagnet with finite nonnegative pair couplings, or the prescribed infinite critical free state on Z3. Let `f >= 0`, nonzero; in the infinite case assume `f in ell1`. Put

\[
X=\sum_u f_u\sigma_u,\qquad \mathbb E_0X^2=1,\qquad
M(t)=\mathbb E_0e^{tX}=\mathbb E_0\cosh(tX),\qquad
L(t)=\log M(t).
\]

At every fixed source X is bounded by `||f||_1`. The tilted expectation is the literal bounded-density change of the original zero-field law,

\[
\mathbb E_t F=\frac{\mathbb E_0[Fe^{tX}]}{M(t)}.
\]

No uniqueness of a separately constructed nonzero-field Gibbs state is needed. Write `G=C_0` and `C_t=Cov_t(sigma)` with the actual field-dependent means subtracted.

The covariance lower bounds in sections 2–3 need only simultaneous symmetry `(X,Y) -> (-X,-Y)`, bounded X, and `Y in L2`. They do not require ferromagnetism, source positivity, variance-one normalization, or a cumulant-sign theorem. Those Ising hypotheses enter the separate covariance upper bounds and endpoint interpretation.

## 2. Full-space replica lower bound

For any signed linear spin observable Y, take independent base replicas `(X_1,Y_1),(X_2,Y_2)`. Exactly,

\[
\operatorname{Var}_tY
=\frac{\mathbb E_0[(Y_1-Y_2)^2e^{t(X_1+X_2)}]}{2M(t)^2}
=\frac{\mathbb E_0[(Y_1-Y_2)^2\cosh(t(X_1+X_2))]}{2M(t)^2}.
\tag{FT1}
\]

The second equality uses simultaneous spin flip of both replicas. Since cosh is at least one,

\[
\boxed{\operatorname{Var}_tY\ge M(t)^{-2}\operatorname{Var}_0Y.}
\tag{FT2}
\]

The pre-existing DSS-derived positive-field Loewner theorem, used only for nonnegative f, separately gives `C_t <= G` for real t (negative t by spin flip). GHS or that upper bound integrated along the source ray gives `M(t) <= exp(t^2/2)`. Consequently

\[
\boxed{e^{-t^2}G\preceq M(t)^{-2}G\preceq C_t\preceq G.}
\tag{FT3}
\]

This is a quadratic-form statement for all signed linear tests, not a promotion of an entrywise inequality to Loewner order.

There is an inverse-free formulation on the fixed zero-field spin covariance Hilbert space: complete finite linear spin combinations modulo their zero-variance null space, with inner product `Cov_0`. The tilted covariance form defines a bounded positive operator R_t satisfying

\[
e^{-t^2}I\preceq R_t\preceq I,\qquad
\|R_t^{-1}\|\le e^{t^2}.
\tag{FT4}
\]

This neither constructs nor inverts an infinite lattice matrix G. For all actual variance-one nonnegative Gaussian sources and `|t| <= Z`, the constants are uniform in the source scale.

## 3. A sharp stronger bound on the centered source-orthogonal space

Assume additionally

\[
\mathbb E_0[XY]=0.
\tag{FT5}
\]

The tilted mean of Y need not be zero. It will be retained in the proof. Define

\[
H_t(Y)=\mathbb E_0[Y^2(\cosh(tX)-1)]\ge0.
\tag{FT6}
\]

The elementary pointwise inequality

\[
|\sinh u-u|\le\cosh u-1\qquad(u\in\mathbb R)
\tag{FT7}
\]

follows for `u >= 0` from `e^{-u} >= 1-u`, and then from parity for negative u. By FT5,

\[
\mathbb E_0[Y\sinh(tX)]
=\mathbb E_0[Y(\sinh(tX)-tX)].
\]

Applying FT7 and weighted Cauchy–Schwarz gives

\[
\begin{aligned}
|\mathbb E_0[Y\sinh(tX)]|^2
&\le \bigl(\mathbb E_0[|Y|(\cosh(tX)-1)]\bigr)^2\\
&\le H_t(Y)\,[M(t)-1].
\end{aligned}
\tag{FT8}
\]

Now simultaneous spin-flip symmetry gives

\[
\operatorname{Var}_tY
=\frac{\operatorname{Var}_0Y+H_t(Y)}{M(t)}
-\frac{\mathbb E_0[Y\sinh(tX)]^2}{M(t)^2}.
\]

Using FT8, the complete finite-tilt result is

\[
\boxed{
\operatorname{Var}_tY
\ge\frac{\operatorname{Var}_0Y}{M(t)}
+\frac{H_t(Y)}{M(t)^2}
\ge\frac{\operatorname{Var}_0Y}{M(t)}.
}
\tag{FT9}
\]

In the variance-one positive-source Ising setting this implies the uniform lower bound `exp(-t^2/2) Var_0(Y)` on this centered space. No assertion that the entire covariance matrix satisfies `C_t >= G/M(t)` is made; the source direction X generally does not satisfy FT5. A single spin demonstrates the distinction: its tilted variance is `sech^2 t = M(t)^{-2}`.

The weaker intermediate bound derived during the review was

\[
\operatorname{Var}_tY\ge
\left[M(t)^{-1}-\frac{(M(2t)-1)/2-M'(t)^2}{M(t)^2}\right]
\operatorname{Var}_0Y.
\]

It used ordinary Cauchy–Schwarz after projecting sinh onto X. FT9 supersedes it and should be used in the main manuscript. Keeping the weaker expression is unnecessary.

### Reflection-odd special case

If a spatial symmetry preserves the base law and X while reversing Y, then `E_tY=0` for all real t. In that case the exact second-moment formula directly gives the still stronger identity

\[
\operatorname{Var}_tY
=\frac{\operatorname{Var}_0Y+H_t(Y)}{M(t)}
\ge\frac{\operatorname{Var}_0Y}{M(t)}.
\tag{FT10}
\]

The actual Gaussian gradient observables have this symmetry. The actual Gaussian radial scale derivative is spatially even, so its application uses FT9, not an unjustified claim of zero tilted mean.

## 4. Actual endpoint realization and all-order operator

Retain the original variance-one endpoint measures

\[
\pi(u,v)=f_uf_vG_{uv},\qquad
\nu(u)=f_u(Gf)_u.
\tag{FT11}
\]

Work on the support `f_u > 0`, equivalently `nu(u) > 0`, so all displayed denominators are positive. Define

\[
(Kr)(u)=\sum_v\frac{f_vG_{uv}}{(Gf)_u}r(v),\qquad
(K_t r)(u)=\sum_v\frac{f_vC_t(u,v)}{(Gf)_u}r(v).
\tag{FT12}
\]

For bounded finite probes `Y_r = sum f_u r(u) sigma_u`,

\[
\langle r,K_ts\rangle_\nu=\operatorname{Cov}_t(Y_r,Y_s).
\tag{FT13}
\]

The old partner-operator argument gives `0 <= K <= I` and `K1=1`. Existing positive-field Loewner order gives `0 <= K_t <= K`; existing DSS entrywise domination gives nonnegative entries of `K-K_t`; finite-field FKG separately gives nonnegative entries of K_t. These are distinct uses of the correlation inequalities.

For `z > 0`, put

\[
A_z=K-\frac1z\int_0^z K_t\,dt,\qquad A_0=0,
\tag{FT14}
\]

and extend evenly to negative z. A weak operator integral is sufficient. At each fixed bounded source the forms are norm-continuous on compact t intervals by bounded-density differentiation and Cauchy–Schwarz, so the integral may also be realized in operator norm. No uniform bound on this norm derivative as the source scale grows is required or asserted.

The operator is positive semidefinite and entrywise nonnegative, and FT2 yields

\[
0\preceq A_z\preceq b_f(z)K,\qquad
b_f(z)=1-\frac1z\int_0^zM(t)^{-2}dt
\le1-\frac1z\int_0^ze^{-t^2}dt<1.
\tag{FT15}
\]

For the centered subspace `L2_0(nu)`, FT9 gives the sharper bound

\[
\boxed{
\langle r,A_zr\rangle_\nu
\le b_{*,f}(z)\langle r,Kr\rangle_\nu-\mathcal E_z(r),
}
\tag{FT16}
\]

where

\[
b_{*,f}(z)=1-\frac1z\int_0^zM(t)^{-1}dt
\le1-\frac1z\int_0^ze^{-t^2/2}dt<1,
\quad
\mathcal E_z(r)=\frac1z\int_0^z\frac{H_t(Y_r)}{M(t)^2}dt\ge0.
\tag{FT17}
\]

Only the quadratic form is restricted to centered r. The full operator A_z generally does not preserve that subspace.

The complete row and scalar mass identities are

\[
(A_z1)(u)=1-\frac{m_u(zf)}{z(Gf)_u},\qquad
q_f(z):=\langle1,A_z1\rangle_\nu
=1-\frac{L'(z)}z.
\tag{FT18}
\]

Indeed `K_t1 = (d/dt)m_u(tf)/(Gf)_u`, with `m_u(0)=0`. All source orders are retained in these exact magnetization/covariance expressions; no higher mixed-cumulant signs or exchange of an uncontrolled Taylor series is involved.

## 5. Exact compression convention and factor

Let `Jr(u,v)=r(u)+r(v)`. The prior pair metric is

\[
\|Jr\|_\pi^2=2\bigl(\|r\|_\nu^2+\langle r,Kr\rangle_\nu\bigr).
\tag{FT19}
\]

Its lower bound makes the centered range `H=J L2_0(nu)` closed. Define the new operator on this range by the explicit quadratic form

\[
\boxed{\langle Jr,\mathcal A_z Js\rangle_\pi
=2\langle r,A_zs\rangle_\nu.}
\tag{FT20}
\]

Then the exact estimate is

\[
\boxed{0\preceq\mathcal A_z\preceq\tfrac12 b_{*,f}(z)I.}
\tag{FT21}
\]

If the form in FT20 omitted its factor two, the resulting bound would be `b_*/4`. This convention needs to be fixed in the main manuscript rather than left implicit.

More strongly, writing `A_r=||r||_nu^2` and `B_r=<r,Kr>_nu`, FT16 gives

\[
\boxed{
\frac{b_{*,f}(z)}2\|Jr\|_\pi^2
-\langle Jr,\mathcal A_zJr\rangle_\pi
\ge b_{*,f}(z)(A_r-B_r)+2\mathcal E_z(r)\ge0.
}
\tag{FT22}
\]

The first positive term is the original pair Dirichlet form, and the second is the actual positive spin insertion. This is the full-tilt counterpart of the previous fourth-order compression gap. Consequently `(I-mathcal A_z)^{-1}` exists with norm at most `1/(1-b_*/2) < 2`. As before, this is a static inverse and supplies no actual scale transition.

### Small-tilt match

With `mu4=E_0X^4`,

\[
b_{*,f}(z)=\frac{z^2}{6}+\frac{\mu_4-6}{120}z^4+O_f(z^6),
\quad
\mathcal E_z(r)=\frac{z^2}{6}\mathbb E_0[X^2Y_r^2]+O_f(z^4)\|r\|_\nu^2.
\tag{FT23}
\]

At fixed f, expansion of the actual tilted covariance gives

\[
\langle r,A_zs\rangle_\nu
=\frac{z^2}{6}D(f,f,fr,fs)+O_f(z^4)\|r\|_\nu\|s\|_\nu.
\tag{FT24}
\]

Thus, with the prior fourth-current compression T whose form is `2D`,

\[
\mathcal A_z=\frac{z^2}{6}T+O_f(z^4),\qquad
\|\mathcal A_z\|\le\frac{z^2}{12}+O_f(z^4).
\tag{FT25}
\]

The leading term of FT22 is exactly `z^2/6` times the old gap `(A_r-B_r)+2E[X^2Y_r^2]`. This fixes the normalizing factors. These fixed-source expansions are justified by bounded X. An operator-norm expansion uniform in the physical source scale has not been asserted.

### Sharp finite calibration

For two independent spins, take `f=(1,1)/sqrt(2)` and `r=(1,-1)`. Then

\[
X=(\sigma_1+\sigma_2)/\sqrt2,\quad
Y=(\sigma_1-\sigma_2)/\sqrt2,\quad
XY=0,\quad K=I,
\]

\[
M(t)=\cosh^2(t/\sqrt2),\qquad
\operatorname{Var}_tY=\operatorname{sech}^2(t/\sqrt2)=M(t)^{-1}.
\tag{FT26}
\]

Here both positive terms in FT22 vanish. The centered additive range is one-dimensional, so

\[
\boxed{
\|\mathcal A_z\|=\frac12\left[1-\frac{\sqrt2}{z}\tanh(z/\sqrt2)\right]
=\frac12b_{*,f}(z).
}
\tag{FT27}
\]

This proves the coefficient in FT21 cannot be uniformly improved over the stated finite ferromagnet/source class when b_* retains the exact M. It is not a critical-lattice example or a non-Gaussian limiting certificate.

## 6. Infinite completion and the actual Gaussian scale

For `r in L2(nu)`, finite truncations define `Y_r` in the original spin L2 because `0 <= K <= I`. At fixed f, bounded X makes the tilted density bounded on each compact real tilt interval, so the same truncations converge in tilted L2. All tilted means, covariances and the H_t forms pass. To preserve exact centering, replace a truncation r_n by `r_n - <1,r_n>_nu`; its product with f is still summable, and it converges to centered r in L2(nu). This proves FT9 and FT16–FT22 on the completed centered space without an extra fourth-moment hypothesis on Y_r.

The finite-volume passage preserves the original infinite-volume source normalization. Use truncated f and the same original scalar prefactor; their finite-volume variances need not equal one. The fundamental inequalities FT1–FT2 and FT9 are valid at every variance. Free-volume convergence and ell1 source tails pass them to the original fixed f, after which its actual variance equals one. For the uniform exponential upper bound one can use the finite variances tending to one; no hidden redefinition of the source occurs. The pre-existing DSS and GHS inputs pass by the same bounded-density argument.

For every actual real Gaussian scale,

\[
f_N(u)=\frac{e^{-|u|^2/(2N^2)}}{\sqrt{V_N}},\qquad
a_N(u)=|u|^2/N^2-\tfrac12\partial_{\log N}\log V_N,
\]

the prior Gaussian calculation gives `a_N in L2_0(nu_N)`. Hence FT16–FT22 apply to the actual radial scale direction. Uniform inequalities depend only on z, not on `||f_N||_1`; this latter norm was used only to justify each fixed-source passage.

At each actual Gaussian scale K is compact, if a strict fixed-scale norm assertion is useful. Its kernel relative to nu is

\[
k(u,v)=\frac{G_{uv}}{(Gf)_u(Gf)_v},\qquad
\|K\|_{HS}^2\le\left[\sum_u\frac{f_u}{(Gf)_u}\right]^2.
\tag{FT28}
\]

Since `(Gf)_u >= f_0 G(0,u)` and a nearest-neighbor path gives `G(0,u) >= (tanh beta_c)^{|u|_1}`, Gaussian decay makes the last sum finite at each N. Entrywise domination bounds A_z's Hilbert–Schmidt norm by K's; alternatively `0 <= A_z <= K` implies compactness. The centered compression is compact. For actual Gaussian f, all pi(u,v)>0; the Dirichlet term in FT22 is strictly positive for every nonzero centered r when z is nonzero. Compactness then yields `||mathcal A_z|| < b_*/2` at each fixed N,z. There is no uniform improvement below b_*/2 as N diverges. Generic ell1 sources need not have compact K: on infinitely many independent spins K=I.

## 7. Exact scale flow, useful bound, and novelty boundary

The scalar flow itself already appears in the existing `positive-tilt-radial-response.md`, section 5, PR20–PR22:

\[
\partial_\tau\log M_N(z)=z^2\operatorname{Cov}_{\nu_N}(q_N,\rho_{N,\cdot}(z)),\qquad
\rho_u(z)=\frac{m_u(zf_N)}{z(Gf_N)_u}.
\]

Since `A_z1=1-rho` and `<a_N,1>=0`, its operator reformulation is exactly

\[
\partial_\tau\log M_N(z)=-z^2\langle a_N,A_z1\rangle_{\nu_N}.
\tag{FT29}
\]

This is an existing all-order scalar flow expressed through a newly controlled operator; it should not be reported as a newly closed evolution equation. The new statement is the all-order positive operator, sharp centered covariance/coercivity and compression theorem, including its exact remainder and factor match.

The operator does give a useful full-tilt Cauchy estimate. Let `B_a=<a_N,K a_N>` and `D_N(z)=z^2-zL_N'(z)`. Positive semidefiniteness plus FT16 gives

\[
\boxed{
|\partial_\tau L_N(z)|^2
\le z^4 b_{*,f_N}(z)B_a q_{f_N}(z)
=z^2b_{*,f_N}(z)B_a D_N(z).
}
\tag{FT30}
\]

Scalar Lee–Yang with fourth defect `B_N=3-E X_N^4` yields

\[
\frac{B_Nz^2}{6(1+z^2\sqrt{B_N/12})}
\le q_{f_N}(z)\le\frac{B_Nz^2}{6}.
\tag{FT31}
\]

Indeed `q=2z^2 sum_j a_j^2/(1+a_jz^2)`, `B_N=12 sum_j a_j^2` and `sup a_j <= sqrt(B_N/12)`. The possible Gaussian factor cancels. All quantities use the original normalization.

A stronger defect-size consequence can be recovered from the **existing** uniform envelope theorem UC11. If a nonnegative u dominates both f and `|fa_N|`, then

\[
\langle a_N,A_za_N\rangle\le\frac{z^2}{6}\mathfrak q(u)^4.
\]

The old broadened-Gaussian envelope has `mathfrak q(u)^4 <= C B_N`; combine with FT31 and PSD Cauchy to get `|partial_tau log M_N(z)| <= C |z|^4 B_N` for real z. This uses retained UC input and creates no new positive Binder anchor or integrable scale bound.

Neither FT21 nor FT30 gives a dissipative sign, a summable forcing, a true scale transition, a fixed pure-power variance amplitude or full-field convergence. The old periodic two-spin source-curve example remains compatible with all these finite-tilt statements. The actual Gaussian source is fixed and may have additional structure, but that structure must be proved to control its signed primitive.

## 8. Reading and dependency record

Fully read and used: `work/fourth-cumulant-matrix-and-field-comparison.md` (DSS maximum-at-zero, Hessian, pinning Schur equivalence and augmented-graph Loewner proof); `work/centered-endpoint-contraction.md` (completed domain, exact AC15 gap and nonconvergence calibration); `work/inverse-covariance-real-tilt.md` sections 1–3 (the complementary covariance-loss lower bound); `work/uniform-real-tilt-cumulant-control.md` sections 1–4 and relevant scalar formulas (envelope upper bound and prior all-order cumulant magnitude); `work/positive-tilt-radial-response.md` sections 1 and 5 (existing exact full-order scalar flow); `work/endpoint-resolvent-interface.md` section 1 and the metric portion of section 2 (existing K,W and pair metric).

The parent source itself is Ding–Song–Sun, *A New Correlation Inequality for Ising Models with External Fields*, arXiv:2107.09243v3, Corollary 1.3. The old unit file reconstructs the additional matrix theorem through a two-pin graph; the present lower-bound proof does not rely on an external unproved matrix result. The mathematical novelty statement above is relative to these inspected unit files, not an external priority claim. No critical simulation or numerical test was used. FT26–FT27 are exact finite algebra, and the new centered hyperbolic proof is completely displayed.
