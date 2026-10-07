# Review of covariance interpolation and physical reflection localization

Research date: 2026-10-08. This records the independent derivation of the root agent's proposed argument, now written in [segment-slice-decoupling.md](../work/segment-slice-decoupling.md). The principal conclusion is valid: at fixed normalized amplitude \(|t|\le1/4\), a finite geometric segment source with \(\theta_N=t/L_N\) has a complete physical-plane marginal converging to the original one in total variation, affinity, and both entropy directions.

## Covariance interpolation

Let \(X_\pm=2\beta L_N^{-1}\sum_{k=1}^N a_{\pm k}\), with the same notation as the theorem. Allocation association applies to both increasing half sums, while longitudinal reflection makes their laws equal. The already proved energy product bound gives

\[
0\le r_N:=\operatorname{Cov}(X_+,X_-)
\le\frac{\log(2N)}{16(\pi^2/3-1)(2N+1)}<1.
\]

The half-segment Laplace scale is \(N/(2N+1)\), not one: thus \(\mathbb E e^{\pm X_+}\le\sqrt2\). For the nonnegative Hoeffding kernel \(K\), its total mass is \(r_N\), and

\[
C(t):=\operatorname{Cov}(e^{tX_+},e^{tX_-})
=t^2\int e^{t(x+y)}K(x,y)\,dx\,dy.
\]

At \(s=\operatorname{sgn}(t)/2\), Cauchy–Schwarz yields \(C(s)\le\sqrt2\); hence the corresponding weighted kernel mass is at most \(4\sqrt2\). Hölder with exponent \(p=2|t|\) gives

\[
C(t)\le t^2r_N^{1-2|t|}(4\sqrt2)^{2|t|}
\le2\,2^{1/4}t^2\sqrt{r_N}.
\]

This derivation covers negative \(t\) because the two derivatives in the covariance formula have the same sign. It needs no symmetry of the energy law. At each fixed \(N\), the variables are bounded, so Fubini proves the covariance formula directly; an unbounded-variable limit is optional.

## Physical plane

The physical site reflection-positive algebra includes the shared plane \(z=0\). Its established \(L^2\) extension therefore permits the test function \(\mathbf1_E(F-g)\), where \(E\) is any complete-plane event, \(F\ge0\) is a half-space \(L^2\) observable, and \(g=\mathbb E[F\mid\mathscr P]\). Since reflection fixes the plane,

\[
\mathbb E[F(F\circ\vartheta)\mid\mathscr P]\ge g^2
\quad\text{almost surely}.
\]

Taking square roots gives the exact physical affinity estimate

\[
\mathcal A(Q_F,P_0)\ge
\frac{\mathbb EF}{\sqrt{\mathbb E[F(F\circ\vartheta)]}}.
\]

The separate reflection-positivity reviewer checked this localization independently and confirmed that no conditional independence or infinite transverse Markov property is assumed. The shared-plane inclusion is essential; reflection positivity stated only on the open half-space would not alone justify this test.

For \(F=e^{tX_+}\), centering gives \(\mathbb EF\ge1\). If \(\varepsilon=C(t)\), the pair-tilt bounds are \(\mathrm{TV}\le\sqrt\varepsilon\) and \(1-\mathcal A\le\varepsilon/2\). The central variable \(Y=2\beta a_0\) has range length \(4\beta\). Its bounded exponential tilt has either entropy direction at most \(2\beta^2\theta_N^2\). Pinsker and the Hellinger triangle inequality then give

\[
\mathrm{TV}(P_{\theta_N,N},P_0)
\le\sqrt\varepsilon+\beta|\theta_N|,
\qquad
1-\mathcal A(P_{\theta_N,N},P_0)
\le\varepsilon+2\beta^2\theta_N^2.
\]

## Entropy

For the actual physical density \(R\), the existing Laplace theorem gives \(\mathbb E R^2\le C_2=(1-4t^2)^{-1/2}\). If \(d=\mathrm{TV}(P_{\theta_N,N},P_0)>0\), Jensen under \((R-1)_+dP_0/d\) yields

\[
\operatorname{Ent}(P_{\theta_N,N}\mid P_0)
\le d[1+\log(C_2/d)].
\]

Conditional Jensen yields \(-\log R\le|\theta_N\ell_N|+\log M_N\). Using \((1-R)_+^2\le(1-R)_+\), the reverse direction is

\[
\operatorname{Ent}(P_0\mid P_{\theta_N,N})
\le d(1+\log M_N)+|\theta_N|\sqrt{I_N}\sqrt d.
\]

Both estimates and all constants were independently checked by the energy-moment reviewer as well. The second direction uses the previously established complete-plane Fisher estimate; the first does not. Both entropies therefore vanish, uniformly in the stated bounded interval of normalized amplitudes.

## Scope

The proof is an actual-state theorem about the complete physical spin slice. It improves the previous fixed-amplitude remainder at \(\theta_N\asymp N^{-1/2}\). It does not prove a unit-strength long-segment overlap, a fixed nonzero coupling-amplitude result, or a comparison of the two entire translated straight-line ground states. It uses no central limit theorem. The written-theorem audit is recorded separately in [segment-slice-decoupling-review.md](segment-slice-decoupling-review.md).
