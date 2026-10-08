# Review of the inhomogeneous row limit

Research date: 2026-10-08. Verdict: **PASS** for the actual [inhomogeneous signed-row source note](inhomogeneous-row-limit.md), equations (1)–(24), including covariance localization, positivity of limiting susceptibility measures, distribution-space tightness and classification, mixed moments, and joint entire Laplace convergence.

This review accepts the existing canonical-state construction, signed covariance and coercivity bounds, weighted diffuse-score theorem, and deterministic Hermite-space facts as explicit inputs. It checks their use in the new source and the new arguments in full. No old proof or numerical test was rerun.

## Covariance localization

The constants in (2)–(4) agree: \(1+2L\zeta(2)=1+2\pi^2K^2/3=A\). Absolute summability is uniform even though the individual covariances and row susceptibilities may have either sign.

The sampling estimate (11) follows by comparing each sampled value with the function on its adjacent cell and using the fundamental theorem of calculus. Cauchy–Schwarz on each cell gives (12), with its factor \(N^{-2}\). Telescoping in \(\ell^2\), or the triangle inequality against the original sequence, gives the two alternatives in (13).

Equation (14) is exact. The two squared terms in its right side both equal the susceptibility pairing, by covariance symmetry. The cross term is the variance. Rearrangement is justified because

\[
\sum_{i,j}|C_N(i,j)|[d(i)-d(j)]^2
\le4A\|d\|_2^2.
\]

After reducing to positive displacements, the half in (14) cancels the two orientations. For \(1\le n\le N\), the first bound in (13) contributes \(L\|f'\|_2^2/N\). The remaining displacements contribute at most \(4LR_{N,f}^2/N\). Substitution of (11) gives

\[
\frac{L}{N}\left[8\|f\|_2^2+(1+8N^{-2})\|f'\|_2^2\right]
\le\frac{Q(f)}N.
\]

Thus (15)–(16) have the stated constants. The analogous bilinear identity followed by Cauchy–Schwarz against the absolute covariance envelope gives (17). No positivity of the covariance entries is used. The symmetric difference is the reason the error is \(O(N^{-1})\), rather than an error obtained from only one first difference.

## Susceptibility measure

The bound \(|\chi_N(i)|\le A\) gives uniform total variation on every compact interval and hence vague sequential precompactness of these signed Radon measures. Equation (18) follows from the Riemann-sum limit for continuous compactly supported tests. It implies that every limit has a density \(a\) with \(|a|\le A\).

The lower bound on that density is not inferred from the signs of the finite row sums. Instead, the accepted quadratic-form coercivity, the localization error, and the sampling Riemann sum give (19). Smooth compactly supported functions are dense in local \(L^2\); since the density is already bounded, testing their squares proves \(c/2\le a\le A\) almost everywhere. This correctly distinguishes signed finite susceptibilities from a positive limiting covariance measure.

The lattice tail estimate (20) is valid uniformly for \(N\ge1\). On the positive half-line, the decreasing majorant can be summed by an integral starting at \(\lfloor NR\rfloor/N\); its shifted lower endpoint is at least \(R\) after the extra one in \(1+|x|\). The negative half-line gives the factor two. Uniform tails and a compact cutoff therefore extend vague convergence to Schwartz tests, including every product needed in the covariance limit.

## Hilbert-space limit

The Hermite exponent convention is explicit. With \(\|e_n'\|_2^2=n+1/2\), the sampling and covariance bounds give

\[
\mathbb E|\mathsf Z_N(e_n)|^2
\le2A[1+N^{-2}(n+1/2)]
\le3A(n+1).
\]

Weighting by \((n+1)^{-4}\) and applying Tonelli yields exactly \(3A\zeta(3)\) in (22). Thus the coefficient vector belongs to \(\mathcal H_{-2}\) almost surely. Hermite expansion in the Schwartz topology identifies that vector with the distribution originally defined in (6); this is not merely a construction of a possibly different coefficient process. Coordinate measurability suffices for the separable Hilbert-valued random variable.

The compact embedding \(\mathcal H_{-2}\hookrightarrow\mathcal H_{-3}\), together with Markov's inequality, proves tightness in the latter Hilbert space. Along a vague susceptibility limit, the weights of every fixed Schwartz test have bounded square norm, vanishing supremum norm, and the variance identified by (15) and (20). The accepted scalar theorem therefore applies to every finite real linear combination. This gives the joint Gaussian evaluations with covariance (9).

The isonormal construction of \(\mathsf W_a\) is well posed because \(a\) is bounded and positive. It defines \(\mathsf W(\sqrt a\,f)\) as an \(L^2\) Gaussian process evaluation, without multiplying a pathwise tempered distribution by a rough function. Its coefficient variances are at most \(A\), yielding \(A\zeta(4)\) for the expected squared \(\mathcal H_{-2}\) norm. Finite Hermite-coordinate laws determine a probability law on the separable Hilbert space, so tightness identifies every subsequential limit. The continuous embedding into the strong dual \(\mathcal S'\) gives the stated distribution convergence.

## Moment and Laplace passage

The concentration inputs quoted in the source agree with [weighted line response](../work/weighted-line-response.md). At \(|\lambda|=(2H(d))^{-1}\), one has \(|\lambda|r(d)\le1/2\), and the logarithmic moment bound is at most \(1/8\). Combining both signs gives the stated bound on \(\mathbb E e^{|X_d|/(2H(d))}\). The elementary exponential estimate for powers and \(H(d)\le2Bq\|d\|_2\) then give exactly the constant \(K_m\) in (23).

Minkowski applied in \(L^m\) to the weighted squared coefficients gives

\[
\left(\mathbb E\|\mathsf Z_N\|_{\mathcal H_{-2}}^{2m}\right)^{1/m}
\le K_m^{1/m}
\sum_n(n+1)^{-4}R_{N,e_n}^2
\le K_m^{1/m}3\zeta(3).
\]

Monotone convergence passes from finite sums to the norm, proving (24). Since each Schwartz evaluation is continuous on \(\mathcal H_{-2}\), these bounds give uniform integrability of every fixed mixed product. The joint Gaussian law passes to the pairing formula (10) and the odd-moment limit. They also supply the higher moments needed for convergence of every finite positive moment of the \(\mathcal H_{-3}\) norm under (8).

For a finite test family, the diffuse-score bounds give uniform exponential moments at every fixed parameter, and Hölder gives the corresponding bound for the sum of absolute evaluations. Joint weak convergence therefore passes each complex exponential. A slightly larger exponential parameter absorbs coordinate factors and bounds its parameter derivatives, giving local equicontinuity and uniform convergence on compact complex sets. The same margin treats all exponentially weighted mixed polynomial moments.

## Classification and scope

The necessity argument uses precompactness of the susceptibility measures and the already proved subsequential Hilbert-space convergence. If the complete sequence of field laws converges in \(\mathcal S'\), every vague measure cluster point must produce that same Gaussian law. The law determines quadratic pairings, polarization determines bilinear pairings, and a smooth compactly supported function equal to one on the other test's support recovers every smooth compactly supported measure pairing. Distinct susceptibility measures therefore cannot have the same limiting field law. Uniqueness of the vague cluster point proves convergence of the complete susceptibility sequence.

No correction is required. The theorem classifies actual subsequential limits of the deterministic background array; it does not construct backgrounds realizing every bounded positive intensity. The source correctly excludes random-background mixtures, bulk-spin Gaussianity, displacement-field identification, and transfer-state overlap claims.
