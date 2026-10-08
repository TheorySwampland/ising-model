# Pinned-pattern line transfer review

Research date: 2026-10-08. The complete actual [source note](pinned-pattern-line-transfer.md) and [canonical theorem](../work/pinned-pattern-line-transfer.md), equations (1)–(21) in both files, were read independently. The review passes without a mathematical or scope correction. The canonical promotion changes only three dependency-link paths and the review-attribution paragraph; its mathematical statement and proof match the source.

## Positive-reference interface

The GHS input is confined to the ferromagnetic reference with nonnegative fields. Its finite-graph third-cumulant form is stated in [Lebowitz, *GHS and other Inequalities*, equation (1.8)](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). Increasing those fields decreases each truncated two-spin covariance, giving \(0\le\operatorname{Cov}_H(\sigma_x,\sigma_a)\le G_0(x,a)\).

The magnetization comparison in (6) has no factor proportional to the ghost strength \(H\). Monotonicity first bounds finite positive fields by hard plus pins. When one additional plus pin is imposed, the binary conditioning identity changes the magnetization by the previous truncated covariance divided by \(1+m(b)\). This denominator is at least one, and the covariance is at most \(G_0(x,b)\). Summing the pin increments gives \(m_H(x)\le\sum_{b\in A}G_0(x,b)\). Finite positive-field approximation justifies using the covariance comparison after preceding hard pins.

In the augmented positive graph, conditioning its free ghost to plus gives exactly this positive-field physical model. Thus \(G_J(x,g)=m_H(x)\), while \(G_J(x,a)=\operatorname{Cov}_H(\sigma_x,\sigma_a)+m_H(x)m_H(a)\). Equation (7) follows with \(m_H(a)\le1\). These are bounds on the actual normalized reference correlations, not replacements of a signed partition denominator.

## Signed pin and tail

For prescribed signs, the change \(\eta_x=\sigma_x\sigma_g\) transforms the finite signed-ghost model into the physical model with fields \(H\tau_b\) and an independent fair ghost. It preserves physical bond products. Consequently the covariance with the newly pinned spin is exactly the zero-field augmented covariance between \(\sigma_x\sigma_y\) and \(\sigma_a\sigma_g\).

The previously proved signed energy product theorem explicitly permits arbitrary finite graph couplings, zero couplings, and probe pairs that are not interaction edges. It therefore applies before sending \(H\) to infinity, even though the auxiliary ghost has high degree and its couplings exceed \(\beta_c\). Critical domination is required only for the physical reference propagators appearing after (7).

The newly pinned site \(a\notin A\) has no ghost edge. Its one-site physical conditional field remains bounded by \(6\beta\), even in the presence of all preceding signed pins. Thus \(1+\tau\mathbb E\eta_a\ge1-\tanh(6\beta)=c_0\), uniformly in \(H\). Equations (8)–(9) have the correct normalization and sign. Their bounds pass to hard pins because they are independent of \(H\).

At \(r\) previous pins and a source bond at longitudinal distance \(|j|\), the two mixed terms and the product term in (9) sum to \(2r(r+1)K^2/(c_0j^2)\). The exact identity

\[
\sum_{r=0}^{k-1}r(r+1)=\frac{k^3-k}{3}
\]

therefore gives \(C_k\) in (1) and (10). The first pin contributes zero, consistently with spin-flip symmetry; \(k=1\) is correctly identified as a trivial fair-spin observation. Passing finite free graphs to canonical conditional expectations is justified by the finite-energy lower bound for each fixed observed pattern.

Differentiating the log probability of an observed atom under a finite remote source gives exactly the conditional mean-minus-mean in (10). Infinite remote changes are passed through finite truncations and local stability, with no global density assertion. Both longitudinal tails contribute at most \(2/N\), and the physical amplitude increment contributes \(2\beta d\), giving \(B_k=4\beta C_k\) and the error \(B_kd/N\) in (12).

## Segment-to-homogeneous interface

The changed baseline in (13) is legitimate. The homogeneous \(\mu_s\) retains longitudinal reflection symmetry; finite transverse strips retain their usual physical transfer factorization. Both open-half amplitudes and the central average remain between \(s\) and \(t\), including when \(t<s\). Thus every field used in the mixed derivative remains admissible.

The three Fisher contributions in (14) have the displayed coefficients and sum to \(4L_N\). The affinity rectangle has the factor one half. Passing through fixed finite observations before exhausting the plane preserves these inequalities without transferring finite-width conditional independence to an infinite plane.

Exactly one endpoint of the affinity integral changes when \(\nu_{s\to t,N}^D\) is replaced by \(P_t^D\). The square root of that density change gives \(B_kd/(2N)\), rather than \(B_kd/N\), in (15). The stated preliminary optimization at \(N=\max\{1,\lceil B_k/d\rceil\}\) is valid for \(d>0\); the final score argument removes the resulting \(\log(1/d)\).

## Actual homogeneous derivative

For each fixed \(\theta\), (10) gives an absolutely convergent full-row series for the finite-observation score and the uniform tail \(B_k/N\). Dividing (12), with endpoint separation \(|v|\), by \(|v|\) leaves an error at most \(B_k/N\). The finite-source difference quotient then converges to \(\ell_{\theta,N}\). Its distance from the uniformly convergent series tends to zero as \(N\to\infty\), proving that the series is the derivative of the actual homogeneous atom probability.

Every finite partial sum is continuous in \(\theta\), by local canonical stability and strictly positive finite pattern probabilities. The tail is uniform in \(\theta\) and in the finitely many patterns, so the derivative is continuous. Endpoints retain their one-sided interpretation. No derivative of an inequality between Fisher information and a covariance certificate is taken.

The truncated score is measured under its matching homogeneous law and has norm at most \(2\sqrt{L_N}\) by (14). The tail is bounded in that same \(L^2\) space by its uniform norm. With \(N=N_k\), this gives (17) and \(\mathcal I_k\). The ceiling convention handles \(B_k<1\) and \(B_1=0\). Since \(N_k\le1+B_k=O((k+1)^3)\), the Fisher bound is logarithmic in the observation cardinality.

## Affinity, entropy, and scope

The square-root density derivative has squared norm \(I_D/4\), giving the Hellinger coefficient in (4). The all-strength logarithmic-affinity step is also valid: when \(F_kd^2\le1\), \(H^2\le1\) and \(-\log(1-H^2/2)\le H^2\); otherwise (15) at \(N_k\), \(d\le1\), and \(F_k\ge L_{N_k}\) give (18).

Finite energy bounds the observed log ratio by \(12\beta k\). The pointwise ratio of the Jeffreys and squared-Hellinger integrands is \(|z|\coth(|z|/4)\le|z|+4\). Therefore (19) gives exactly \((1+3\beta k)\mathcal I_kd^2\).

For (20), \(N_k\le(1+b_0)k^3\) in the raw inequality (15) gives the displayed constant and exponent \(12\beta^2K^2\). This explicit power is stronger than the rough power obtained by expanding \(\mathcal I_k\), and the distinction is maintained. For (21), \(k_n\le30n^2/(1+\log n)^2\) and \(\mathcal I_{k_n}=O(1+\log n)\) give the asserted inverse-logarithmic entropy bound uniformly over \(|t-s|\le1/n\), with no magnetization cutoff.

Both files correctly distinguish finite physical observations of the homogeneous canonical family from complete-plane or complete-slab laws. Neither positive full-plane overlap nor the complete-slab finite-segment logarithmic reverse-entropy target is inferred. The proof does not assume a global Radon–Nikodym derivative between homogeneous infinite-row states.

## Review result

All twenty-one equations, constants, limit orders, links, and scope statements in the actual source and canonical files pass. No source or canonical correction was made. The established signed energy theorem and finite-segment response results were inspected at their interfaces without rerunning their proofs or computations. This review created only the present report; no numerical scan, navigation edit, or commit was performed.
