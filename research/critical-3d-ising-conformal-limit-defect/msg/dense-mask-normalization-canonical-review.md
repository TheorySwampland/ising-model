# Canonical dense mask normalization review

Research date: 2026-10-08. **Verdict: PASS.** The complete actual canonical file [dense-mask-normalization.md](../work/dense-mask-normalization.md), equations (1)–(17), and the saved pointer in [dense-kink-pressure.md](../work/dense-kink-pressure.md) were read against the [reviewed source](dense-mask-normalization.md), equations (1)–(23), and its [completed independent audit](dense-mask-normalization-review.md). The consolidation preserves the proved result and its scope. No mathematical correction is required.

## Physical average and fluctuation

The averages in (1) retain the uniform combinatorial denominators \(2^n\) and \(\binom{n}{(n+m)/2}\), while every summand remains the actual full-strength ratio \(H_I\). The exact annealing identity (2) has the same factors \((2\cosh\beta)^n\) and \((\cosh\beta)^n\) as the source.

The joint law in (3) gives precisely the physical zero-seam block with two minus exterior half-lines. The canonical note does not replace that block by the stationary midpoint state or assume exact centering. Its conditional mask signs have the probabilities and means in (4), without imposing a Gibbs specification on the mask variables.

The stationary inverse-square estimate is explicitly restricted to \(r\ge1\). The midpoint symmetry, local feature bound, and positive longitudinal spectrum give the same susceptibility interval \(1+2t^2\le\chi_{\rm mid}\le1+4K^2\zeta(2)\). Summing the two remote half-line comparisons gives the coefficient \(4\beta K^2\) in (6), retaining the possible \(O(\log n)\) mean.

The fixed-lag local-agreement argument and uniform inverse-square majorant preserve the variance limit (7). The third-cumulant estimate applies to the actual block tilt, whose interior coupling is \(u\in[-\beta,\beta]\). Its \(C_3n\) derivative bound gives the \(O(|s|^3/\sqrt n)\) remainder in (8). Tightness and the doubled-argument exponential bound justify the stated moment-generating-function passage and central limit.

## Parity local limit and exact ratio

Conditional total variance gives \(v=1-t^2+t^2\chi_{\rm mid}\) and the same bounds \(1+2t^4\le v\le1+4t^2K^2\zeta(2)\). The factorization (10) is the exact conditional mask characteristic function; the damping (11) is independent of the spin configuration.

The final saved wording explicitly names the zero-extended factors

\[
\varphi_{M,n}(s/\sqrt n)
\mathbf1_{\{|s|\le\pi\sqrt n/2\}}
\]

in the \(L^1\) convergence step. It is the characteristic factor, not the full \(m\)-dependent inversion integrand, that converges to the Gaussian factor. The dominating Gaussian and the span-two inversion give the factor \(2/\sqrt{2\pi v}\) in (12), uniformly on the matching-parity lattice.

The weighted mask marginal \(H_I/Z_n\) gives the exact quotient in (13). On every fixed central range, the binomial denominator is bounded below at order \(n^{-1/2}\), so the two local limits justify the uniform ratio (14). The span-two factors cancel, and the exponent \(m^2(1-v^{-1})/(2n)\) has the correct sign. The balanced factor and both explicit bounds in (15) agree with the source; its strict upper bound below one follows from \(v\ge1+2t^4>1\).

## Density and boundary term

The disjoint adjacent-pair argument preserves conditional independence and the uniform probability lower bound \(p_0=\operatorname{sech}^2\beta/2\). Its Bernoulli lower-tail estimate yields the first bound in (16). Dividing by the central occupancy probability from (12) gives the stated \(C_R\sqrt n\) prefactor in the conditional bound. Thus the density conclusion concerns the partition-weighted masks contributing to the two averages, not a deterministic fixed geometry.

The pressure paragraph defines \(c_1\) explicitly and retains the strict midpoint-pressure gap. The source norm is \(\beta\) per row, so the packet endpoint coefficient in (17) is \(2\beta^2K^2\). The finite occupancy factor is normalized by the exact all-mask average \(A_n\); the possible \(O(\log n)\) boundary correction is not replaced by a constant asymptotic.

The canonical note explicitly distinguishes these annealed sums from one fixed excursion. The fully shifted interval has extreme occupancy \(m=n\), outside the central regime in (14). Its self-cost \(c_n=-\log H_{\{1,\ldots,n\}}\) remains open as to finite limiting cost versus divergence. No statement about that limit, an infinite-width overlap, or a retuned source strength is added in the promotion.

## Saved pointer

The actual diff in [dense-kink-pressure.md](../work/dense-kink-pressure.md) contains exactly one added paragraph, after the existing dilute-normalization pointer and before the bare zigzag section. It links the canonical dense-mask note, describes an annealed balanced-occupancy factor and linearly many weighted kinks, retains the exact all-mask denominator, and explicitly leaves the large-length single-interval cost unresolved. The pointer accurately states the proved scope and adds no new claim.
