# Separated vector source review

Research date: 2026-10-08. **PASS.** The actual written [source derivation](separated-vector-source-response.md), equations (1)–(20), was read and reconstructed. The result is an \(O(\varepsilon_a^2)\) mixed logarithmic partition bound for the actual signed source laws, under pointwise nonoverlap and \(\varepsilon_a\log(e/a)\to0\). At contact amplitude it is \(O(a)\). The proof does not require a positive gap between the closed supports or uniformly bounded coefficient square mass.

## Actual law and common comparison

The four coefficients in (5) reproduce the fixed baseline-normalized vector exactly. Their slice absolute sum is \(2b\varepsilon_a F(ai)\), and their fixed-mesh absolute summability makes the Hamiltonian bounded and continuous. Thus the existing bounded-tilt and inverse-tilt argument gives the actual unique source Gibbs law, even when a coupling points outward. Uniform local tails of that fixed-mesh Hamiltonian also justify the stated free-box passage. No infinite-volume enhanced positive comparison state is required.

For the weighted potential, the near part of the kernel sum is bounded by \(1+2\log(L+1)\). If \(|k-i|>L=\lfloor1/a\rfloor\), then \((1+|k-i|)^{-1}\le a\). The cellwise sampling estimate for the absolutely continuous \(F\) gives the far contribution \(\|F\|_1+a\|F'\|_1\), including the displayed coefficient \(2b\varepsilon_a\). The same argument applies to \(G\).

The positive envelope \(c_a=S|d_a^f|+T|d_a^g|\) dominates every real signed source field in the selected rectangle. Under (8), the accepted scalar comparison gives endpoint propagators at most \(2Bh\). The two crossing products in the signed energy envelope then sum to \(8B^2h^2\). Multiplying the two slice coefficient sums produces exactly \(32b^2B^2\varepsilon_a^2\) in (10). This includes shared endpoint copies and coincident energy labels.

The source law, rather than the auxiliary reference, is passed through the fixed-mesh free-box limit. All source sums in the covariance calculation are absolutely convergent at that mesh. The argument therefore does not silently impose the bounded-square-mass hypothesis of the Gaussian limit theorem.

## Nonoverlap and the difference form

The absolute-value profiles are in \(W^{1,1}\cap H^1\), with continuous representatives and almost-everywhere derivatives, so all sampling and difference estimates apply. For \(n\le L\), the squared difference estimate contributes at most \(\|H'\|_2^2\). For \(n>L\), the sampled-square bound gives \(16\|H\|_2^2+4\|H'\|_2^2\). This proves the exact stated \(M(H)=16\|H\|_2^2+5\|H'\|_2^2\).

At every sampled point, \(F_iG_i=0\). Expanding one product of differences gives

\[
\sum_i(F_{i+n}-F_i)(G_{i+n}-G_i)
=-\sum_i(F_{i+n}G_i+F_iG_{i+n}).
\]

Summing positive displacements therefore counts each ordered pair \(i\ne k\) once, proving (13) without an extra factor. Cauchy–Schwarz in the weighted difference Hilbert space bounds its absolute value by \(\sqrt{\mathcal Q_a(F)\mathcal Q_a(G)}\). Since \(F,G\ge0\), replacing \((i-k)^{-2}\) by the smaller \(h(i-k)^2\) yields (14). The diagonal term is zero. This is why touching boundaries are permitted; no positive separation was used.

The separate positive-gap bound (15) follows from \(h(i-k)\le a/\delta\) on every nonzero source product. It is an optional geometric form of the same comparison, not a hypothesis needed for (14).

## Partition response and stronger source

At fixed mesh, bounded sources justify exact real differentiation for all amplitudes. The mixed derivative of (16) is the actual tilted covariance, and both axis values vanish. Integrating the covariance envelope over the oriented rectangle gives the mixed logarithm and both first-derivative estimates in (18), for either sign of each source amplitude. The derivative in one source is exactly its score-expectation change when the other source is added; no sign is inferred.

For one source, the canonical covariance error is \(O_f(\varepsilon_a^2)\). The quantitative bundle remainder is \(O_{f,S}(\varepsilon_a^3/a)\) on each fixed real interval. After multiplying by \(a/\varepsilon_a^2\), these give \(O_{f,S}(a+\varepsilon_a)\), as stated in (19). The condition \(\varepsilon_a\log(e/a)\to0\) is sufficient for the required expanding real interval even when \(\varepsilon_a^2/a\) diverges. The example \(\varepsilon_a=a^{1/4}\) consequently has a diverging one-source normalization but a vanishing mixed interaction.

The \(O(a)\) contact-amplitude result is a spatial response statement beyond the separate Gaussian contact limits. Subtracting their individual remainder estimates would not give (18).

## Compactness and scope

Dividing (18) by \(\varepsilon_a^2\) gives uniform boundedness and equicontinuity on every fixed real rectangle. Arzelà–Ascoli and a countable rectangle exhaustion supply a locally uniform subsequential limit. The mixed derivatives are uniformly bounded by (10) and (14), so weak-star compactness in local \(L^\infty\), followed by integration against a test function, identifies a bounded mixed distributional derivative of the limit. The baseline half-turn gives the exact simultaneous sign symmetry \((s,t)\mapsto(-s,-t)\), which passes to that limit.

These conclusions do not identify the limit with its Hessian at zero. They also do not imply a bilinear or unique interaction, a nonzero coefficient, a sign, or complex-parameter compactness. The amplitude condition excludes fixed nonvanishing microscopic sources and displacement-strength sources. All these restrictions are explicit in the actual manuscript.

The full written derivation passes without a requested correction. No numerical calculation, prior proof rerun, navigation edit, or commit was needed for this review.
