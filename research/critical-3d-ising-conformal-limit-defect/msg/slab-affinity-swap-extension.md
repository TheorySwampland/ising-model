# Unrestricted slab affinity from a positive transfer estimate

Research date: 2026-10-08. Baseline: `b444987a37356be98330f050861fc3360ba8e2fd`. This note checks and sharpens the transfer argument proposed by the lattice-response branch. It proves an unrestricted bound

\[
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le C\bigl[h+(t-s)^2\log(2N)\bigr],
\qquad s,t\in[0,1],\quad0\le h<N.
\]

The thickness cost in this preliminary estimate is not quadratic in \(t-s\). Nevertheless, it gives a nontrivial complete-slab overlap at literal unit strength, including a polynomial lower bound in segment length for each fixed slab thickness. The subsequent [pressure-cancellation extension](slab-affinity-extension.md), which uses this estimate in its large-increment regime, now proves the full quadratic thickness bound and has passed [independent written review](slab-affinity-extension-review.md). Neither proof infers an unrestricted exponential-affinity estimate from Fisher information alone.

## Exact half-source vector

Work first on a finite transverse strip with its longitudinal ends removed. Let \(T_0\) be the symmetric positive definite original physical transfer matrix, \(T_0\psi_0=\lambda_0\psi_0\), and \(\|\psi_0\|_2=1\). The source on one slice is the diagonal observable \(E=2\beta\alpha_q\), taking values \(\pm2\beta\). Define

\[
M_\theta=e^{\theta E/2},\qquad
T_\theta=M_\theta T_0M_\theta,
\qquad v_\theta=M_\theta\psi_0,
\qquad a_\theta(k)=T_\theta^k v_\theta.
\tag{1}
\]

The endpoint factor \(M_\theta\) in \(v_\theta\) is required. Indeed, the source on \([-N,N]\) multiplies the stationary path weight by \(e^{\theta E}\) on each of its \(2N+1\) slices; writing its internal steps with \(T_\theta\) leaves half of the source weight at each endpoint. Consequently

\[
Z_\theta(N)
=\lambda_0^{-2N}\|a_\theta(N)\|_2^2,
\qquad
P_{N,0,\theta}(x)
=\frac{a_\theta(N,x)^2}{\|a_\theta(N)\|_2^2}.
\tag{2}
\]

For \(n=N-h\), \(m=(s+t)/2\), and pointwise
\(u=\sqrt{a_s(n)a_t(n)}\), the exact complete-slab affinity is

\[
\boxed{\quad
\mathcal A(P_{N,h,s},P_{N,h,t})
=\frac{\langle u,T_m^{2h}u\rangle}
{\|a_s(N)\|_2\|a_t(N)\|_2}.
\quad}
\tag{3}
\]

This follows by taking square roots of the two slab path weights. The geometric mean of the two central step kernels is exactly \(T_m\) entrywise. No geometric-mean inequality is being used in place of equality here.

## Width-independent norm growth

All entries of \(T_\theta\) are positive. Since \(E\in[-2\beta,2\beta]\),

\[
T_\theta v_\theta
=M_\theta T_0e^{\theta E}\psi_0
\in
\left[\lambda_0e^{-2\beta\theta}v_\theta,
\lambda_0e^{2\beta\theta}v_\theta\right]
\tag{4}
\]

componentwise. Applying \(T_\theta^k\) preserves the inequalities. In particular, for every \(k\ge0\),

\[
\boxed{\quad
\lambda_0e^{-2\beta\theta}
\le\frac{\|a_\theta(k+1)\|_2}{\|a_\theta(k)\|_2}
\le\lambda_0e^{2\beta\theta}.
\quad}
\tag{5}
\]

There is no transverse-width-dependent lower eigenvalue in this estimate. It also avoids a separate Rayleigh-quotient or moment-log-convexity argument for the lower growth bound.

## Positive transfer and scalar interpolation

By symmetry in the two amplitudes, assume \(s\le t\), and write \(d=t-s\). Then

\[
T_m(x,y)\ge e^{-\beta d}T_s(x,y).
\]

Positive matrix multiplication gives \(T_m^{2h}\ge e^{-2\beta dh}T_s^{2h}\) entrywise. Suppose \(h\le N/2\), so \(n\ge h\). Self-adjointness and Cauchy–Schwarz with test vector \(a_s(n-h)\) give

\[
\begin{aligned}
\langle u,T_m^{2h}u\rangle
&\ge e^{-2\beta dh}\|T_s^hu\|_2^2\\
&\ge e^{-2\beta dh}
\frac{\langle u,a_s(n)\rangle^2}
{\|a_s(n-h)\|_2^2}.
\end{aligned}
\tag{6}
\]

Put \(A_s=\|a_s(n)\|_2\), \(A_t=\|a_t(n)\|_2\), and

\[
\mathcal A_n=
\frac{\langle a_s(n),a_t(n)\rangle}{A_sA_t}.
\]

For positive unit vectors \(a,b\), Hölder gives

\[
\sum_xa_xb_x
=\sum_x(a_x^{3/2}b_x^{1/2})^{2/3}(b_x^2)^{1/3}
\le\left(\sum_xa_x^{3/2}b_x^{1/2}\right)^{2/3}.
\]

Therefore

\[
\langle u,a_s(n)\rangle^2
\ge A_s^3A_t\mathcal A_n^3.
\tag{7}
\]

Insert (7) into (6) and divide by the denominator of (3). The norm-growth bounds (5) imply

\[
\frac{A_s^3A_t}
{\|a_s(n-h)\|_2^2\|a_s(n+h)\|_2\|a_t(n+h)\|_2}
\ge e^{-(6\beta s+2\beta t)h}.
\tag{8}
\]

The powers of \(\lambda_0\) cancel exactly. Since \(2\beta d+6\beta s+2\beta t=4\beta(s+t)\), the result is

\[
\boxed{\quad
\mathcal A(P_{N,h,s},P_{N,h,t})
\ge e^{-4\beta(s+t)h}\mathcal A_n^3,
\qquad 0\le h\le N/2.
\quad}
\tag{9}
\]

The same formula holds when \(s>t\), by testing the smaller-amplitude transfer matrix instead. At \(h=0\), it is a weaker but valid version of the exact plane affinity.

## Actual slab consequence

The short-plane theorem, uniformly on each finite strip, gives

\[
\mathcal A_n\ge e^{-L_nd^2/2},
\qquad
L_n=\beta^2\left[1+\frac{4\pi^2}{3}K_{\rm IR}^2
+8K_{\rm IR}^2\log(2n)\right].
\]

Consequently,

\[
\boxed{\quad
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le4\beta(s+t)h+\frac32L_nd^2,
\qquad h\le N/2.
\quad}
\tag{10}
\]

For \(h>N/2\), the affinity of the observed slab is at least the full-model affinity. The latter is the midpoint partition ratio for the finite bounded source. Its second derivative is bounded by \(C_E(2N+1)\) throughout the admissible amplitude interval. Hence

\[
\boxed{\quad
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le\frac18C_E(2N+1)d^2
\le\frac18C_E(4h+1)d^2.
\quad}
\tag{11}
\]

Equations (10)–(11) give the stated unrestricted \(C[h+d^2\log(2N)]\) bound. For the actual unit shift \((s,t)=(0,1)\) and \(h\le N/2\), (9) and the plane theorem give explicitly

\[
\mathcal A(P_{N,h,0},P_{N,h,1})
\ge
e^{-4\beta h}
\exp\left[-\frac{3\beta^2}{2}
\left(1+\frac{4\pi^2}{3}K_{\rm IR}^2\right)\right]
(2n)^{-12\beta^2K_{\rm IR}^2}.
\tag{12}
\]

These are complete physical-spin slab bounds. To pass them to the canonical infinite state, fix the source and a finite observed slab set, apply data processing at finite width, and take the local Gibbs limit. Increasing the observed set then passes affinity by conditional likelihood martingale convergence. The matrix identity (3) itself is asserted only at finite width.

## Scope

The finite-strength bound (10) has an amplitude-independent thickness cost at a nonzero baseline. It does not by itself settle the sharper \(Cd^2[h+\log(2N)]\) bound; that bound is proved by the subsequent pressure-cancellation extension linked above. Neither result improves the established relative-entropy window. For small \(d^2[h+\log(2N)]\), the already proved Fisher bound retains a direct local estimate. No positive limiting overlap of entire translated straight lines is inferred.

The transfer proposal, exact endpoint normalization, and scalar interpolation were independently checked in communication with the lattice-response branch. This note records the sharper pointwise norm-growth proof and its constants. No navigation or commit was made.
