# Physical slice response report

The canonical proof is [work/physical-slice-response.md](../work/physical-slice-response.md). The conditional-color investigation did not prove the desired finite-amplitude full-spin affinity bound. It did produce an actual physical-slice Fisher estimate and resolve the straight bond-energy susceptibility at the geometric endpoints.

## Actual energy susceptibility

In the folded state, allocation association and reflection give

\[
C_V(n)=\frac{v^2}{2}[A(n)+B(n)],\qquad A(n),B(n)\ge0,
\]

where \(A(n)\) is the covariance of one physical plaquette bond energy, represented by the allocation variable \(\alpha_q\). Hence

\[
A(n)\le\frac{2C_V(n)}{v^2}\le\frac{4K_{\rm IR}^2}{n^2},
\qquad
\chi_A\le1+\frac{4\pi^2}{3}K_{\rm IR}^2.
\]

The same covariance occurs at the completely translated straight endpoint. Thus the energy susceptibility at the endpoints is now finite by folding and association, beyond what the earlier parameter-integrated theorem alone supplied. This does not assert endpoint twice differentiability of the infinite-line pressure.

The previously proved positive-measure decomposition gives the reverse bound \(C_V(n)\le v^2A(n)\). Thus \(C_V(n)/v^2\le A(n)\le2C_V(n)/v^2\), and every nonnegative longitudinal weighted sum is comparable. In particular the unresolved second inverse-gap moment is finite for the energy source if and only if it is finite for the vector. This identifies a legitimate inward coupling path for the same finiteness problem, without asserting differentiability of its thermodynamic limit.

## Actual physical slice information

Tilt the canonical state by the finite-segment score

\[
\mathcal B_N=2\beta_c\sum_{k=-N}^N\alpha_q(k),
\qquad \mu_{\theta,N}\propto e^{\theta\mathcal B_N}\mu_0.
\]

For \(\theta=1\), this displaces the segment by one step. Observe the **complete physical spin plane** \(z=0\). Its Fisher information at \(\theta=0\) satisfies

\[
\boxed{\quad
\mathcal I_N\le4\beta_c^2
\left[1+\frac{8\pi^2}{3}K_{\rm IR}^2
+16K_{\rm IR}^2\log(2N)\right].
\quad}
\]

The finite-strip identity is

\[
\mathcal I_{N,W}=4\beta_c^2\int
\left(1+2\sum_{k=1}^N\lambda^k\right)^2d\rho_{A,W}(\lambda).
\]

Its expanded covariance sum is bounded uniformly in transverse width. Holding \(N\) and a finite observed set fixed first, local convergence transfers the estimate; exhausting the observed plane uses an \(L^2\) conditional-expectation martingale. No unproved infinite-plane Markov kernel is needed.

For each fixed \(N\), the actual slice entropy and affinity have quadratic expansions

\[
D(P_{\theta,N}\|P_{0,N})=\tfrac12\mathcal I_N\theta^2+O_N(|\theta|^3),
\qquad A(P_{\theta,N},P_{0,N})=1-\tfrac18\mathcal I_N\theta^2+O_N(|\theta|^3).
\]

The Taylor remainder is not uniform in \(N\). These are logarithmic bounds on an infinitesimal **full-spin** response, not a finite-amplitude logarithmic entropy theorem or a Perron-overlap lower bound.

## Orientation entropy that survives projection

Given the allocation on the entire finite graph, the retained spin \(s=\sigma\) has the field-independent color kernel

\[
K_\alpha(s)\propto e^{\sum_{ab}J_{ab}(1+\alpha_a\alpha_b)s_as_b}.
\]

Thus full-configuration entropy and affinity equal their complete-allocation versions. For an observed slice, however, the exact decomposition is

\[
J(P_0^D,P_1^D)=J(p_0,p_1)+\mathcal R_D,
\]

where \(\mathcal R_D\) is the allocation-weighted relative entropy between the two conditional orientation kernels at the same observed allocation. An exact free \(2\times2\times2\) cube proves \(\mathcal R_D>0\) under the restricted literal step shift. Conditioning only the slice's allocations therefore does not retain the full kernel's field independence.

There is nonetheless a useful uniform same-field bound. If allocations differ on \(U\subset D\), flipping \(\tau_U\) gives

\[
J(K_{h,D}^{\alpha},K_{h,D}^{\alpha'})
\le4\beta_c|\partial_HU|\le24\beta_c|U|.
\]

Averaging over the existing allocation coupling yields an \(O(\log R)\) bound for that conditional response. Its two kernels have the same field, so it does not control the field-induced residual \(\mathcal R_D\).

Exterior spin-flip symmetry gives a separate actual finite-window bound,

\[
J(P_0^D,P_1^D)
\le2\sum_{a\in D}|h_a^1-h_a^0|
+2\log\cosh(2\beta_c|\partial_HD|).
\]

For a slice, the longitudinal cut faces make this grow with the observed window. It does not lift the allocation affinity bound uniformly in \(y\).

## Direction retained

The trace of color-FK clusters on the observed slice, together with its allocation, supplies a common reconstruction kernel for the physical spins. This gives data processing in the correct direction. The missing cost concerns changes of that trace partition, rather than just allocation disagreements. Its annealed two-site connectivity is already bounded by the normalized bulk propagator, but a suitable bound on partition changes in coupled color domains remains unproved.

The independently checked [physical color-coupling obstruction](color-coupling-obstruction.md) also shows that even on the exact restricted step geometry, an ordered allocation coupling cannot generally preserve every physical pair whose allocation stays unchanged. A valid lift must permit additional orientation changes.

## Review

The endpoint covariance inequality, square-strip scope, Fisher constant, finite-observation limit, and full-plane martingale limit were independently audited and cross-checked. The conditional entropy constants, exact cube kernel, chain rule, and exterior bound received separate checks. Both reviewers approved the final written formulas; explicit finite-free scope clarifications were incorporated. The reverse covariance comparison additionally uses the already reviewed positive-measure decomposition. No commits were made.
