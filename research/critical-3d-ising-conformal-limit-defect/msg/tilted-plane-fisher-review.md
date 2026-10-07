# Tilted-plane Fisher review

Review date: 2026-10-08. Independent actual-file audit of [the canonical tilted-plane theorem](../work/tilted-plane-response.md) passes. The established signed energy product bound and finite-width physical-slice construction are inputs. This review checks the new nonzero-amplitude identities, constants, normalization, and infinite-plane passage; it does not assume an infinite-plane Markov property or a projected exponential-family identity.

## Fisher identity

On a finite transverse strip, the finite source preserves the conditional independence of the two open longitudinal halves given the central physical slice. Its reflection symmetry gives the same conditional mean \(g_\theta\) for the two half-sources. Conditional independence then proves exactly

\[
\operatorname{Var}_\theta g_\theta
=\operatorname{Cov}_\theta(H_+,H_-),
\qquad
\operatorname{Cov}_\theta(E_0,g_\theta)
=\operatorname{Cov}_\theta(E_0,H_+).
\]

The projected score is \(E_0+2g_\theta-\mathbb E_\theta B\), so its variance is precisely equation (6). The signed energy comparison applies to the actual inhomogeneous tilted background at every \(\theta\in[0,1]\); stationarity after tilting is unnecessary. The off-diagonal source covariance constant is \(8\beta^2K^2\). Consequently the central variance, twice-central cross contribution, and opposite-half contribution are bounded respectively by

\[
4\beta^2,
\qquad
\frac{16\pi^2}{3}\beta^2K^2,
\qquad
32\beta^2K^2\log(2N).
\]

Their sum is exactly \(4L_N\). The elementary double sum follows, for example, by counting pairs with \(j+k=n\): it is at most \(\sum_{n=2}^{2N}1/n\le\log(2N)\).

## Mixed partition identity

The parameter pair \((s,t)\) assigns actual admissible rung amplitudes \(s,t,(s+t)/2\) to the two open halves and the center. Therefore the uniform energy bound applies throughout the entire square \([0,1]^2\), including points off the diagonal.

Conditional half-factorization gives the normalized plane density \(u_t^2/Z(t,t)\). Multiplying its square roots gives exactly \(Z(s,t)/\sqrt{Z(s,s)Z(t,t)}\) at finite transverse width. The central source is split in half in each derivative, so

\[
F_{st}=\operatorname{Cov}_{s,t}(H_-+E_0/2,H_++E_0/2)
\]

has upper absolute bound \(L_N\), with central contribution \(\beta^2\), total central-half contribution \((4\pi^2/3)\beta^2K^2\), and half-half contribution \(8\beta^2K^2\log(2N)\). There is no omitted partition normalization.

Reflection symmetry gives \(F(s,t)=F(t,s)\). Integrating the mixed derivative over the parameter square consequently yields the stated exact expression for \(-\log\mathcal A\) and the bound \(L_N(t-s)^2/2\). This does not require a sign for \(F_{st}\) at individual off-diagonal points. The standard inequality \(\operatorname{TV}\le\sqrt{1-\mathcal A^2}\) then gives equation (9) with the stated constants.

## Limit and scope

At fixed source size and fixed parameters, a finite plane observation has a finite probability table obtained by a bounded local tilt. Local convergence passes this table and its parameter derivative; finite energy keeps every observed configuration positive. Conditional-expectation contraction gives its Fisher bound. Exhausting the plane then passes the Fisher estimate by \(L^2\) convergence of the bounded-source conditional scores.

For affinity and total variation, data processing first transfers the strip estimate to each finite observation. Local convergence passes those finite probabilities. Exhaustion of the observation gives the full-plane bound using likelihood martingales; the bounded finite-source density makes the asserted \(L^1\) and square-root \(L^2\) convergence valid.

The finite-strip affinity equality is correctly not promoted to an infinite-plane equality. Neither the complete-slab extension at nonzero amplitude nor a logarithmic relative-entropy bound follows from this argument. The note identifies the missing tilted-slab conditional-variance step and does not import it. Endpoint derivatives, finite source size, and the lack of a fixed-amplitude positive limiting overlap are also correctly scoped.

No test, scan, navigation edit, or commit was performed.

## Canonical promotion

The promoted canonical file was read after the original audit. It retains the reviewed argument, makes the folded source sites explicit, and adds the immediate unit-strength corollary (12a). Setting \(s=0,t=1\) in the affinity bound gives the prefactor \(\exp[-\beta^2(1+4\pi^2K^2/3)/2]\) and the power \((2N)^{-4\beta^2K^2}\), exactly as displayed. The stated distinction between this polynomial lower bound and a positive limiting overlap is correct. Inline mathematics in this review was repaired; no earlier mathematical claim changed.
