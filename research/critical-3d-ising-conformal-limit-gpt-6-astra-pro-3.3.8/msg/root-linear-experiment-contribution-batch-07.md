# Linear statistic and magnetic experiment loss

Unit Ising 3.3.8, batch 07, 2026-10-09 UTC. Mathematical contributor:
root. This is a contribution to retained07's developing complete proof,
not a nonauthor review. Root proposed the centered-residual Holder
argument; retained07 independently checked its crucial distinction
between the outer marginal parameter and the inner conditional tilt.
The final combined proof still requires a complete nonauthor review.

## 1. General centered experiment

Let X and T be real k-dimensional random vectors on a standard Borel
probability space (Omega,mu_0), with E X=E T=0. Put R=X-T. Assume the
actual joint Laplace bounds

\[
 E_0e^{v\cdot X}\le e^{v^TVv/2},\qquad
 E_0e^{v\cdot R}\le e^{v^TEv/2},\quad v\in\mathbb R^k,  \tag{L1}
\]

where V,E are finite positive semidefinite matrices. No independence,
Gaussian law, or conditional subGaussian assertion is assumed.
The observation is the whole finite vector T. Define

\[
 d\mu_\theta=\frac{e^{\theta\cdot X}}{Z_\theta}d\mu_0,
 \quad \pi_\theta=\operatorname{Law}_{\mu_\theta}(T),
 \quad U(T)=E_0[X\mid T],\quad r=X-U(T).                \tag{L2}
\]

Jensen gives Z_theta>=1 and
E exp(v dot U)<=exp(v^TVv/2). Since
r=R-E_0[R|T], conditional Jensen and ordinary Cauchy--Schwarz give

\[
 E_0e^{v\cdot r}
 \le\{E_0e^{2v\cdot R}E_0e^{-2v\cdot E_0[R\mid T]}\}^{1/2}
 \le e^{2v^TEv}.                                     \tag{L3}
\]

Thus r has joint subGaussian proxy 4E. This global estimate does not
claim the same bound at every realized T.

## 2. The distinct-parameter conditional covariance estimate

For a real parameter s put a_s(T)=E_0[exp(s dot r)|T]. Conditional
centering yields a_s>=1. The conditional law under mu_s is
exp(s dot r)/a_s times the original conditional law. For every real v,

\[
 \operatorname{Var}_{\mu_s}(v\cdot X\mid T)
 \le E_0[(v\cdot r)^2e^{s\cdot r}\mid T].              \tag{L4}
\]

The density of pi_theta relative to pi_0 is
e^(theta dot U)a_theta/Z_theta. Therefore Holder with three equal
exponents, followed by conditional Jensen, proves

\[
 E_{\pi_\theta}\operatorname{Var}_{\mu_s}(v\cdot X\mid T)
 \le
 (E_0 e^{3\theta\cdot U})^{1/3}
 (E_0 e^{3\theta\cdot r})^{1/3}
 (E_0 (v\cdot r)^6 e^{3s\cdot r})^{1/3}.              \tag{L5}
\]

For a centered subGaussian scalar W with proxy b, the elementary
Chernoff tail bound gives
E|W|^12<=2(2b)^6 Gamma(7)=92160 b^6. The last factor in L5, by
Cauchy--Schwarz and L3, is consequently bounded by

\[
 (E|v\cdot r|^{12})^{1/6}(Ee^{6s\cdot r})^{1/6}
 \le4(92160)^{1/6}(v^TEv)e^{12s^TEs}.                 \tag{L6}
\]

If v^TEv=0 then v dot r=0 almost surely, so the same statement is
valid without any nonsingularity assumption. With C_0=4(92160)^(1/6),
the first two factors from L1--L3 give the matrix inequality

\[
 \boxed{\quad
 E_{\pi_\theta}\operatorname{Cov}_{\mu_s}(X\mid T)
 \preceq C_0\exp\{\tfrac32\theta^TV\theta
                  +6\theta^TE\theta+12s^TEs\}\,E.
 \quad}                                                     \tag{L7}
\]

The outer measure is pi_theta, while the conditional covariance is
under mu_s. Equating those two parameters before integrating the
conditional KL would be an invalid shortcut. L7 is uniform when the
displayed parameter quadratic forms are bounded.

## 3. Fisher information and two-parameter KL

The full score is X-E_mu_theta X. The observed score is its mu_theta
conditional mean given T. Differentiation is justified by the joint
exponential moments, first on compact parameter sets. Conditional
variance decomposition gives exactly

\[
 I_X(\theta)-I_T(\theta)
 =E_{\pi_\theta}\operatorname{Cov}_{\mu_\theta}(X\mid T)
 \preceq C_0e^{\frac32\theta^TV\theta+18\theta^TE\theta}E.
                                                               \tag{L8}
\]

For eta,theta the chain rule for relative entropy gives the nonnegative
loss

\[
 \mathcal L(\theta,\eta)
 =D(\mu_\theta\Vert\mu_\eta)
  -D(\pi_\theta\Vert\pi_\eta)
 =E_{\pi_\theta}D(K_\theta(T)\Vert K_\eta(T)),          \tag{L9}
\]

where K_s is the actual conditional law at parameter s. The conditional
log partition function has Hessian Cov_mu_s(X|T). Its integral Taylor
remainder from theta to eta yields, with d=eta-theta and s_t=theta+td,

\[
 \mathcal L(\theta,\eta)
 =\int_0^1(1-t)\,E_{\pi_\theta}
    [d^T\operatorname{Cov}_{\mu_{s_t}}(X\mid T)d]dt.
                                                               \tag{L10}
\]

All integrands are nonnegative. Thus monotone truncations and L7 pay
the expectation/integral passage. Convexity of s^TEs along the segment
then gives

\[
 \boxed{\quad
 0\le\mathcal L(\theta,\eta)
 \le\frac{C_0}{2}
 e^{\frac32\theta^TV\theta+6\theta^TE\theta
       +12\max\{\theta^TE\theta,\eta^TE\eta\}}
 (\theta-\eta)^TE(\theta-\eta).
 \quad}                                                     \tag{L11}
\]

The endpoint difference remains quadratic. Exchanging theta and eta
gives the corresponding reverse loss. These inequalities do not
assert that either full divergence becomes small when the residual
budget vanishes: their difference from the observed divergence does.

## 4. A single parameter-independent reconstruction kernel

Let K_0(t,domega)=mu_0(domega|T=t), and reconstruct
hat(mu)_theta=pi_theta K_0. This is one original-state conditional
kernel for every parameter. It is a mathematical disintegration, not
an assertion of an efficient sampler or independent free cells.

Forward chain rule gives
D(mu_theta||hat(mu)_theta)=E_pi_theta D(K_theta||K_0).
The reverse divergence equals E_pi_theta D(K_0||K_theta). For the
second expression the external marginal is still pi_theta, even though
the first conditional-law endpoint is zero. Applying L7 to the two
integral Taylor remainders therefore proves both bounds

\[
 \boxed{\quad
 D(\mu_\theta\Vert\widehat\mu_\theta),\quad
 D(\widehat\mu_\theta\Vert\mu_\theta)
 \le\frac{C_0}{2}
 e^{\frac32\theta^TV\theta+18\theta^TE\theta}\,
 \theta^TE\theta.
 \quad}                                                     \tag{L12}
\]

Absolute continuity follows directly from the positive exponential
densities. L7 supplies finite expectations for both conditional KL
expressions. Pinsker then bounds total variation by the square root
of half either displayed bound.

## 5. Original Ising application and precise dependence

Interface07 is developing the original-state harmonic grid operator
R_r. For a fixed finite real-source family a_i, it constructs
T_i=sigma(R_r a_i), X_i=sigma(a_i), with all original grid dependencies
retained, and a complete joint Gaussian domination bound for X-T:

\[
 E_{ij}=\beta_c^{-1}
 \langle (a_i)_{C_r},(-\Delta_{D_r})^{-1}(a_j)_{C_r}\rangle.
                                                               \tag{L13}
\]

That result, its Laplacian convention, infinite-free passage and l1
extension must be verified before L13 is adopted. Root independently
suggested the same Dirichlet construction after interface07 had
identified the IR route; the common contribution will be disclosed in
that manuscript. This note does not certify that developing input.

For a fixed finite family of Schwartz sources normalized by the existing
Gamma_L, an upper matrix V=C_f Id follows from the original signed-source
Laplace bound and a positive Schwartz envelope. The Dirichlet Poincare
bound, once L13 is paid, gives ||E||<=C_f r^2/chi_floor(L). Hence the
finite-dimensional *linear* boundary statistic retains the magnetic
experiment on every compact parameter set when r^2/chi_floor(L)->0.
The conditional mean P_r X remains a different useful statistic, with
retained07's sharper conditional covariance theorem.

For two nearby real physical scales, place their two source vectors in
the same finite family and use the same actual grid. If the residual
Dirichlet energy of their source difference is bounded by
C(r^2/chi_floor(L))|log(M/L)|^2, L11 retains exactly that squared
increment. The required source derivative bound must be quoted with
its real-scale interval and fixed reference; no estimate for unbounded
scale ratios is silently inferred.

## 6. Evidence boundary

The argument uses only the stated joint Laplace bounds, conditional
expectation, Holder, Jensen, the elementary Chernoff moment integral,
and exact exponential-family/entropy identities reconstructed above.
No mathematical program was run. L7 and L12 are concentration-transfer
statements, not critical mixing or convergence theorems. A reconstruction
kernel may still carry all difficult scale dependence. Vanishing
information loss therefore does not prove a full-sequence field law,
fix an amplitude, or establish non-Gaussianity.
