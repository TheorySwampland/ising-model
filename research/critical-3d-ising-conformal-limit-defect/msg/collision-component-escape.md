# Collision component escape and a critical set law

Research date: 2026-10-08. The new result is [work/collision-component-escape.md](../work/collision-component-escape.md). All four original nonnegative smooth separated source profiles remain unchanged, and the state is the prescribed homogeneous critical free state.

For every finite mark set \(B\), complete sourcefree vacuum records give

\[
Q\,\nu(K\cap B\ne\varnothing)
\le2\left[C_{12}H_{34}(B)+C_{34}H_{12}(B)
-\mathbb E^{00}(\Delta_BC_{12}\Delta_BC_{34})\right].
\]

The new interface is exact before the final subevent inequality: avoiding \(B\) by every component carrying a physical source label has unnormalized mass \(\mathbb E^{00}[C_{12}^DC_{34}^D]\). No current association or quartic coupling monotonicity is used.

Combining this with the peer's one-pair reflected screen and retaining one pair covariance in each source-star lower bound proves

\[
\boxed{
\nu_{R,\mathrm{crit}}(K\not\subseteq\Lambda_L)
\le\min\left\{1,\frac{24K_{\mathrm{IR}}}{Lm_R^2}\right\}
\le\min\{1,CR^4/L\},\qquad L\ge2C_0R+1,
}
\]

where \(m_R=\min_{|v|_\infty\le2C_0R}G_{\mathrm{crit}}(v)\ge cR^{-2}\). The critical lower bound is applied after outer exhaustion. The \(R^4\) power comes from exact cancellation of a retained pair covariance; separately using an infrared upper bound for it would lose one additional power.

This estimate also constructs the critical component-set law in the displayed formula. For every fixed finite connected \(K\),

\[
\frac{Z_{\Lambda\setminus K}}{Z_\Lambda}
=\left\langle e^{-\beta_c\sum_{e:e\cap K\ne\varnothing}\sigma_e}\right\rangle_\Lambda
\]

converges through a bounded local spin observable. Each component-set atom therefore converges. The escape estimate gives tightness over finite sets, so the limiting atoms have total mass one and the free-box component-set laws converge in total variation. Internal current colors are not asserted to converge. For \(0<p<1\), the radius has moment at most \(C_p(R+m_R^{-2})^p\le C_p'R^{4p}\).

For a separating slab with clocks of rate \(1/\ell\), truncation to transverse radius \(L\) changes the full-slab contraction to

\[
\limsup_{\Lambda}
\frac{\mathbb E Q_{D_t^\Lambda}}{Q_R}
\le e^{-t}+CR^4/L.
\]

Thus \(L=R^{4+\varepsilon}\) retains contraction with error \(O(R^{-\varepsilon})\). This is a finite source-excluding experiment whose physical diameter grows with \(R\). It does not prove localization on a fixed macroscopic window, superlinear compact occupation, or a positive fourth-cumulant amplitude.

The peer dependency is restricted to [white-source-occupation.md, (7)–(10)](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen) and its [reflected-current-screen.md](../../critical-3d-ising-conformal-limit/work/reflected-current-screen.md) proof. Their exact revision and hashes are recorded in the canonical note. No white-tangent hypothesis or neighboring unproved monotonicity claim is adopted. No numerical scan was run.

The independent [actual-manuscript review](collision-component-escape-review.md) passed the complete proof and both peer screen dependencies, including the constants, order of limits, total-variation construction, fractional-moment bound, and slab truncation. The reviewed canonical SHA-256 is ab859ab430c42b4024d1df2d6037ff13a5ed89a5217aff4df9cb2178469fd5b5.
