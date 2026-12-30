# Root review of the exact Gaussian variance and contact response

Date: 2026-10-06. Reviewed proof: [gaussian-variance-spectral-coercivity.md](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md), SHA256 `db85feb96916ba75e8ed983c94f9773faa3cdcd54129d8922a4ca80f12f4abf9`. The research lead read the complete draft, recomputed its derivatives and constants, and checked the final bounded-ratio simplification and half-open torus convention. The mathematical assertions pass. A separate complete independent review is retained in [review-gaussian-variance-coercivity-full-sequence.md](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-variance-coercivity-full-sequence.md).

## Exact representation and scale derivatives

The covariance spectral measure is positive and has mass one; it need not have a density. Gaussian Poisson summation, with every index retained, gives

\[
F(s)=\frac{V_{\sqrt s}}{(2\pi)^3s^3}
=\int\sum_{a,b\in\mathbb Z^3}e^{-sE_{a,b}(p)}\rho(dp),
\qquad E_{a,b}=\frac{|p+2\pi a|^2+|p+2\pi b|^2}{2}.
\]

The pushed-forward positive measure is locally finite because a bounded energy interval permits only finitely many lattice index pairs, uniformly on the spectral torus. A smaller positive exponential parameter controls all energy derivatives. Consequently this is an exact Laplace representation at every positive real scale. The prefactor, the double Poisson index, and the convention \(\partial_t=2s\partial_s\), with \(t=\log N\), give

\[
k=3-u,\qquad \dot u=2(u-v),\qquad \dot k=2(v-u),\qquad (\log F)''(s)=v/s^2.
\]

Here \(u\) and \(v\) are the mean and variance of \(sE\) under the normalized tilted measure. Nonnegative source weights and covariances imply that the raw variance increases. Thus \(0\le u\le3\), and, exactly for \(0<m\le T\), \(F(m)/F(T)\le(T/m)^3\). In particular the uniform energy-moment bound requires only the factor eight at the half scale. This final simplification correctly removes a susceptibility comparison from that step.

## Positive curvature and the precise midpoint factor

The native all-ratio sliding estimate and the Gaussian spatial sum give \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\) and \(F(T)/F(s)\le C(T/s)^{-1/2}\) for every \(T\ge s\ge s_0\). One sufficiently large fixed ratio \(R^2\) therefore makes the auxiliary normalized Laplace overlap at most one half. With \(W=e^{-(R^2-1)sE/2}\), this implies

\[
\operatorname{Var}W\ge\frac34\mathbb EW^2
=\frac34\frac{F(R^2s)}{F(s)}\ge\frac34R^{-6}.
\]

The last inequality is in the correct direction and follows from raw-variance monotonicity. The Lipschitz variance bound then yields \(v\ge d_0>0\), uniformly at all sufficiently large real scales. Applying midpoint convexity to \(\log F+d_0\log s\) and restoring the factor \(s^3\) produces exactly

\[
V_L\le\sqrt{V_NV_M}\left(\frac{L^2}{NM}\right)^{3-d_0},
\qquad L^2=(N^2+M^2)/2.
\]

There is no missing multiplicative constant. The bound \(u\ge d_0\) uses the future differential inequality: if \(u<d_0\) once, \(\dot u\le2(u-d_0)\) eventually forces \(u<0\), a contradiction. Also \(\partial_s[(u-d_0)/s]=-(v-d_0)/s^2\le0\). Neither calculation supplies a sign for \(v-u\).

## The actual spin coupling and the alias correction

The proof represents the auxiliary overlap and the actual common-configuration spin covariance by two different unit-vector families in one Hilbert space. The squared difference of those vectors equals the nonnegative integral displayed in equation (5.3). Nonzero Poisson indices have energy at least \(\pi^2\), uniformly even if the covariance measure charges a torus face. The physical diagonal contribution gives \(F(s)\ge cs^{-3/2}\), so normalization of the exponentially small tails is harmless. The resulting error is uniform for every ratio \(M/N\ge1\).

Pointwise Cauchy--Schwarz gives the additional direction: the actual overlap is at least the auxiliary overlap. Hence the exponential error is signed as stated. The infinitesimal calculation retains the conditional variance of the two independent Poisson indices. Its exact coefficient is \(s^2/2\):

\[
v_N=\|\dot Y_N\|_2^2+rac{s^2}{2}\mathbb E_p\operatorname{Var}_{\pi_{s,p}}A.
\]

The second term is nonnegative and exponentially small. This verifies the positive bounded dilation speed of the actual coupled variables. A positive speed in this specified coupling is not a claim about failure of convergence in law.

## All-scale theta sign and its contact normalization

The root investigator directly opened [NIST DLMF, equations (20.5.3) and (20.5.4)](https://dlmf.nist.gov/20.5). At zero argument and \(q=e^{-\pi^2N^2}\in(0,1)\), their quotient is the squared product used in the proof. Its logarithmic terms and their derivatives converge absolutely and uniformly on every compact interval of positive \(N\). Differentiation gives precisely the factor \(8\pi^2N\) in equation (6.2a), with positive sign.

The parity decomposition of the Gaussian spatial center therefore proves that \(V_N/\mathcal A_N\) strictly increases for every real \(N>0\). A nearest-neighbor covariance is positive, so strictness is not lost when the sum is differentiated. The exact DLR identity \(\mathbb E[D_x\sigma_y]=\kappa\mathbf1_{x=y}\), contracted against the source and its derivative, verifies both \(\mathbb E[T_NY_N]=1\) and

\[
\mathbb E[T_N\dot Y_N]=j_N-k_N
=-\frac12\partial_t\log(V_N/\mathcal A_N)<0.
\]

In particular the denominator \(\kappa b_G(N)\mathcal A_N\) in the amplified score is correct. The exponent \(j_N=3/2+O(e^{-cN^2})\) is a lattice-volume quantity. It is not the unknown critical normalization exponent.

## Decision and remaining estimate

The proof establishes native variance curvature, a strict three-scale inequality, actual overlap bounds, and a signed DLR contact at all positive scales. It uses the dimension-three sliding infrared theorem, not the source paper's four-dimensional Gaussian-limit theorem. No unreviewed IIC or assumed power law enters. The homogeneous example \(F(s)=Cs^{-\alpha}\) has \(u=v=\alpha\), correctly showing that strict curvature is compatible with exact scaling. The unknown limiting exponent, the centered amplitude integral, and full spin-law convergence remain unresolved. The analytic review required no additional numerical tests.

## Quantitative continuation reviewed separately

The root also read and recomputed [gaussian-contact-quantitative-lower-bound.md](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-contact-quantitative-lower-bound.md), SHA256 `7dfc01bc25a28d527105956dc8e7bb2740a35c58bc02f9fb8f879bfd99a9d47e`. The exact differentiated parity formula has nonnegative terms \(M_{2,N}/(4N^2\overline H_N)\) and \((\dot r_N/2r_N)P_N/\overline H_N\). The shell count and infrared upper bound give inner mass at most \(C_0(1+R)^2\). At \(\overline H_N\ge8C_0\), the choice \(R^2=\overline H_N/(8C_0)\) gives an outside half-mass and therefore \(M_{2,N}\ge\overline H_N^2/(16C_0)\). The stated constant \(1/(64C_0)\) in the contact lower bound is correct. No integer radius or assumption \(R\le N\) is needed.

The existing susceptibility theorem is explicitly credited and its all-real consequence follows by flooring. The statements \(N^{2/3}(k_N-j_N)\to\infty\) and \(N^{2/3}(k_N-3/2)\to\infty\) pass. The lower bound need not stay above a fixed positive constant. The final text also correctly distinguishes this weakness from a claim that the response could tend to zero along the whole sequence: such convergence would contradict the already proved polynomial growth of \(\overline H_N\) after integrating \(\partial_t\log\overline H_N=2(k_N-j_N)\). The unknown critical center and its amplitude integral remain uncontrolled. The [second independent review](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-contact-quantitative-lower-bound.md) reaches the same verdict.
