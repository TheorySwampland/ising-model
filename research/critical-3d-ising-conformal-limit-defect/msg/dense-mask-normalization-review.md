# Dense mask normalization review

Research date: 2026-10-08. **Verdict: PASS.** The complete actual source [dense-mask-normalization.md](dense-mask-normalization.md), equations (1)–(23), was read and reconstructed. The physical annealing identity, block fluctuation argument, parity local limit, central normalization, density estimate, and retained boundary term all pass. The final pressure paragraph explicitly defines \(c_1=t^2\operatorname{sech}^4(6\beta)/(1+t)^2\).

## Exact physical law

Every summand \(H_I\) uses the original full flip \(2\beta X_j\), and each finite mask closes back to the original complete sign field outside its support. The pointwise identity \(1+e^{2\beta X}=2\cosh\beta\,e^{\beta X}\) proves both normalizations in (3) with the displayed powers of two.

Under the joint law (5), summing the masks gives precisely the finite zero-seam block law \(\nu_n\). Its selected coupling is zero on \(1,\ldots,n\) and remains \(-\beta\) on both exterior half-lines. In particular the proof does not replace this physical law by the stationary midpoint state or assume exact centering.

Conditioning on the spins gives independent signs with probabilities \(e^{\beta\epsilon X_j}/(2\cosh\beta)\), hence conditional mean \(tX_j\). These signs label the original geometric masks; no correlation inequality for a new mask Gibbs model is invoked.

## Midpoint block mean, variance, and central limit

The stationary midpoint has zero mean by the actual line-exchange symmetry. Its positive longitudinal spectrum and the signed energy comparison give \(0\le C_{\rm mid}(r)\le2K^2/r^2\). At zero mean, the two-spin feature estimate gives the stronger local lower bound \(C_{\rm mid}(1)\ge t^2\). Thus both constants in \(1+2t^2\le\chi_{\rm mid}\le1+4K^2\zeta(2)\) are correct.

Comparing a block row with the stationary midpoint changes only the two exterior half-lines by coupling increment \(-\beta\). All interpolating fields remain admissible. The covariance bound contributes \(2\beta K^2\) times the two inverse-square tails at that row. Summing over the \(n\) block rows counts each distance with multiplicity \(\min(n,r)\) on each side, giving exactly

\[
|\nu_nS_n|
\le4\beta K^2\sum_{r\ge1}\frac{\min(n,r)}{r^2}
\le4\beta K^2(H_n^{\rm harm}+1).
\]

The finite-free-volume calculation followed by the remote-row exhaustion is justified by the bounded observed variable, canonical continuity, and the summable comparison tail.

For each fixed lag, observations far from both block ends agree locally with the stationary midpoint specification. The signed boundary comparison is uniform in the anchor, so averaging over anchors and then enlarging the retained margin gives the stationary covariance contribution. The diagonal bound one and the uniform inverse-square off-diagonal bound permit summation over lags. This proves the variance limit in (10).

Under a block tilt \(uS_n\), the interior coupling is \(u\), so the path is admissible for \(|u|\le\beta\). The established absolute anchored third-cumulant sum bounds the third log-moment derivative by \(C_3n\). At \(u=s/\sqrt n\), its Taylor remainder is \(O(C_3|s|^3/\sqrt n)\), as in (11). The mean term vanishes by (9), and the quadratic term converges by (10). Uniform variance gives tightness; the estimates at twice each fixed real argument give uniform exponential integrability and identify every subsequential limit by its Gaussian moment generating function. Thus the stated physical block central limit is justified.

## Mask Fourier calculation and local limit

Conditional total expectation and variance give both identities in (13), including the contribution \(n(1-t^2)\). Consequently

\[
v=1-t^2+t^2\chi_{\rm mid},\qquad
1+2t^4\le v\le1+4t^2K^2\zeta(2).
\]

For \(|u|<\pi/2\), the factor \(\cos u+itX_j\sin u\) has modulus \(r(u)\) and argument \(X_j\arctan(t\tan u)\). This proves the exact identity (15). The physical block central limit and the elementary small-\(u\) expansions give the limiting characteristic function \(e^{-vs^2/2}\).

The modulus of every conditional factor is independent of \(X_j\). Its product therefore gives (16) on the entire real line, without a comparison estimate for mask correlations. On the growing inversion interval,

\[
|s|\le\pi\sqrt n/2,\qquad
|\varphi_{M,n}(s/\sqrt n)|
\le\exp[-2\operatorname{sech}^2\beta\,s^2/\pi^2].
\]

After zero extension outside that inversion interval, dominated convergence gives the stated \(L^1\) convergence. The Fourier inversion factor is \(1/\pi\), because the lattice span is two. The limiting density is therefore \(2/\sqrt{2\pi v}\), not the span-one value. Bounding the inverse-transform error by the \(L^1\) error makes (17) uniform in the matching-parity integer \(m\).

## Occupancy normalization and density

The weighted mask marginal is \(H_I/Z_n\). Hence the exact ratio of the uniform fixed-occupancy average to the uniform all-mask average is \(\mathbb Q_n(M_n=m)/B_n(m)\), as in (18).

For \(|m|\le R\sqrt n\), the binomial local-limit denominator is uniformly bounded below by a positive \(R\)-dependent multiple of \(n^{-1/2}\). The additive local limits therefore give the uniform ratio in (19). Both distributions have span two, and those factors cancel. The Gaussian exponent is \(m^2(1-v^{-1})/(2n)\), with the positive sign shown in the source. At \(m=0\), this yields \(v^{-1/2}\); the explicit bounds in (20) are positive and strictly below one because \(v\ge1+2t^4>1\).

Given the physical spins, disagreement indicators on disjoint adjacent mask pairs are independent and each has success probability at least \(p_0=\operatorname{sech}^2\beta/2\). The full internal kink count dominates their sum. Conditional Bernoulli coupling followed by the standard lower-tail exponential estimate gives \(\exp[-Lp_0/8]\) in (21), uniformly in the spins. Averaging preserves it. Dividing by the central occupancy probability, bounded below at order \(n^{-1/2}\), gives (22). Thus the partition-weighted contribution has linearly many actual internal kinks both before and after a central occupancy constraint.

## Pressure and remaining limitation

The strict midpoint pressure bound gives \(\tau>\log\cosh\beta\), so \(\rho=\tau-\log\cosh\beta>0\). The midpoint source has coefficient norm \(\beta\) per row, hence its packet endpoint bound has coefficient \(2\beta^2K^2\). Combining this with the exact factor \((\cosh\beta)^n\) proves (23) with its stated sign.

The central ratio theorem fixes a finite prefactor relative to the exact \(A_n\), while the possible \(O(\log n)\) boundary term in \(A_n\) remains explicit. The proof does not assert a constant asymptotic for \(e^{\rho n}A_n\). The single full interval lies at the extreme occupancy \(m=n\), outside the central local-limit regime. Nothing here proves finiteness or divergence of its isolated self-cost \(c_n\), and the source preserves that distinction.
