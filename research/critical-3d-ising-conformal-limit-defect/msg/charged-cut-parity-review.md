# Review of charged-cut orbit and parity response

Research date: 2026-10-08. **Verdict: PASS.** Both complete mathematical manuscripts and the complete canonical condensation were read and reconstructed, including their finite normalizations, conditional kernels, examples, finite-window likelihoods, and critical limiting arguments. The exact two scoped pointer additions were also inspected. No mathematical correction remains.

## Reviewed source

The hashes identify the exact source snapshots read for this review.

| Source | SHA-256 |
| --- | --- |
| [charged-cut-orbit-response.md](charged-cut-orbit-response.md) | `be92c709710723a6194867ad6e913d0d0b5bc2616b95041e4507f991b9f4eca9` |
| [parity-gram-response.md](parity-gram-response.md) | `7d2ce09473a3fe04640abf6ee771027011da6e5b4789175f3d4cd56533e219a8` |

The first audit covers every equation (1)–(15) and (B1)–(B9), including the unnumbered interfaces and the final scope. The second covers every equation (1)–(26), the unnumbered source-kernel example and conditional-covariance identity, and the full critical construction. The original source-star normalization and collar-cut area inputs were checked in their cited canonical statements. An additional independent reader also read both complete sources and reached the same verdict.

During the review, the parity author made explicit that \(r_S=-\partial_u\log A_{R,\epsilon}\) is defined on \(A_{R,\epsilon}>0\) and extended by zero off that support. Its uses are under the source law. This resolves a definition issue exposed by the manuscript's own zero-amplitude example; no equation or proof changed. The revised convention is included in the reviewed hash.

## Prior contribution

Before this audit, the compact-contact lane and an independent child calculation examined a separate five-vertex induced path. That diagnostic has a negative averaged four-phase conditional derivative and a positive between-orbit covariance. It was communicated during exploration of possible orbit-sign obstructions. Neither reviewed source invokes that diagnostic or depends on its formulas. In particular, it is not evidence for the parity Gram theorem, its cooling likelihood, or either critical passage.

The present verdict comes from reading and reconstructing the actual source manuscripts. No source file, canonical file, navigation file, or prior review was edited as part of this audit. No script or numerical scan was used.

## Binary orbit average

The binary representative is well-defined: exactly one member of each half-turn pair has its anchor angle in \(\{0,\pi/2\}\). The cut energy changes sign under the half-turn, as does the original source observable, because precisely the first complete smear lies inside the cut. The conditional weights \(e^{\pm2\lambda X}\), conditional mean \(H_R\tanh(2\lambda X)\), and score \(2X\tanh(2\lambda X)\) in (B1)–(B3) follow with the stated factors of two.

The crucial averaging in (B4) uses the actual orbit law. Multiplying the pointwise derivative by its density \(\cosh(2X)/r_1\) leaves

\[
\mathbb E_{\widehat\pi_1}|\widehat F'_1|
=\frac{2}{r_1}\mathbb E_{\widehat\pi_0}
\bigl[|XH_R|\operatorname{sech}(2X)\bigr].
\]

The remaining factor is \(\operatorname{sech}(2X)\), not \(\operatorname{sech}^2(2X)\). The bound by \(\mathcal A_R/r_1\) is valid because \(2|X|\operatorname{sech}(2X)\le1\). It uses neither phase-uniform sampling at the endpoint nor independence between the source mode and the interface energy.

For each cut edge, comparison with its isolated Ising bond gives \(G_{J(s)}(e)\ge\tanh(sJ_e)\). Integrating the Ising partition derivative and squaring for the clock model yields

\[
r_1\ge\prod_{e\in B}\cosh^2J_e.
\]

This verifies (B5) with its actual-law normalization. It bounds only the averaged conditional contribution. It does not bound the full source derivative after the orbit law is differentiated.

## Original source normalization

The source mass is \(\mathcal A_R=\prod_i\sum_xw_{i,R}(x)\), with four independent endpoint sums. The retained pointwise source-star lower bound has three propagator factors. Applying the critical lower estimate \(G_c(x,y)\ge c(1+\|x-y\|_\infty)^{-2}\) to all three factors on the fixed bounded physical supports gives

\[
D_R(1)\ge cR^{-6}\mathcal A_R.
\]

This estimate is used only in the prescribed critical state after exhaustion at fixed \(R\). The source does not assert it uniformly near finite free boundaries. The common factor \(b_R\) cancels in \(\mathcal A_R/D_R\), and no source leg is fused or resampled.

The axis-line argument in the cited cut construction gives \(|B|\ge b_0R^2\) for every original distance-level cut. Combining this with (B5) verifies the absolute error \(CR^6e^{-cR^2}\) in (B8). Physical dilation differentiates \(\lambda\beta_c\), while tangent cooling differentiates the physical coupling at rate \(-a_c\); therefore the conversion factor is exactly \(\varkappa_c=a_c/\beta_c\). The factor two in the normalized covariance follows from \(D_R=2\langle F_R\rangle\).

The finite cut, source supports, anchor and inside set determine every variable used in these formulas. Their bounded local-tilt representation passes the averaged derivative and covariance through fixed-scale free exhaustion. Division occurs only after the positive limiting original deficit is identified.

Equation (B9) correctly sums the errors over \(M\asymp R\) disjoint cuts, giving \(CR^7e^{-cR^2}\). The response on the cut union is the sum of its edge contributions. The response on the full original window is only bounded below by that union response. No independence between the different orbit quotients is needed or claimed.

## Four-phase kernel and cylinder

The four conditional weights in (4) use \(A\cos\alpha-B_*\sin\alpha\). Summing the phase factor gives the numerator \(\sinh(2\lambda A)-i\sinh(2\lambda B_*)\) in (5). Taking its real part against \(C=a+ib\) produces \(a\sinh(2\lambda A)+b\sinh(2\lambda B_*)\), and the two hyperbolic-tangent modes in (6) have exactly the coefficients \(a+b\) and \(a-b\).

The prescribed cylinder is compatible with the original smears: its boundary sites are source-excluding, all of the first support is inside, and the other supports are disjoint and outside. It gives

\[
A=(m-d)\beta_c,\qquad B_*=d\beta_c,\qquad C=i\mathcal A_R.
\]

Thus the conditional mode is positive. If \(A\ge B_*>0\), the score subtracted from its logarithmic derivative is at least \(A\tanh(2A)\). The stated sufficient threshold \(A\ge6\) follows from \(B_*<2\), \(4\coth4<5\), and \(6\tanh12>5\). Equations (7)–(11) therefore exhibit a positive conditional mode with negative derivative, rather than merely a negative mode.

The one-site clock energy range is at most \(24\beta_c\), so the conditional probability bound \(\tfrac14e^{-24\beta_c}\) is valid. Successive conditioning gives the finite-cylinder probability in (12). Its orbit union has the same prescribed record values and remains a finite event at fixed \(R\). The size bound \(|T|=O(R^3)\) is appropriate, with no typicality claim.

The DLR kernel, or equivalently the finite-box kernel followed by a bounded local tilt, verifies the actual critical interpretation. Equations (13)–(15) retain the full score covariance. Neither the positive full response nor the pointwise cylinder sign is incorrectly transferred to a sign for either averaged term separately.

## Common parity normalization

The matched-parity coordinate map in the parity source has exactly two preimages per vertex. Uniform \(\epsilon\), followed by independent uniform \(a,b\in X_\epsilon\), therefore pushes forward to the two independent uniform clock copies with the factor \(2^{-|V|}\) in (4). The combined Gibbs interaction is \(4\sum_eJ_e\chi_e(a)\chi_e(b)\), so the displayed common parity law has the correct normalizer.

Every term in (5) is a rank-one real Gram matrix with a nonnegative coefficient. Absolute convergence permits summing these terms before normalization. Positive matrix entries supply the upper bound by \(W_\epsilon\) for vectors of absolute value at most one. This proves both \(0\le P_q\le1\) and \(0\le R_{q,e}\le1\) under one actual vacuum parity law; it does not divide individual Taylor sectors by potentially vanishing coefficients.

Changing a representative of \(q\bmod4\) multiplies the corresponding vector by a constant sign on \(X_\epsilon\), leaving the quadratic form unchanged. The trigonometric identities give the conditional meanings in (7). Independence is used only before conditioning on parity, so

\[
\operatorname{Cov}(f_q,g_e)=2\mathbb E_{\pi_J}R_{q,e},
\qquad \partial_{J_e}c_q=4\mathbb E_{\pi_J}R_{q,e}
\]

have the correct factors. The source does not treat the two clock copies as independent after their parity field has been fixed.

## Source law and entropy

The normalized source observable in the parity manuscript is \(F_R=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)f_{q_{\boldsymbol x}}\), whereas the orbit manuscript uses the corresponding unnormalized product of smears. Their means are consistently related by

\[
\bar c_R=\frac{D_R}{2A_R}.
\]

The four endpoint weights remain fixed and independently summed in (9)–(10). The assumption \(D_R>0\) is made where a normalized source law is used; the undivided kernel formulas do not need it.

The density \(P_R/\bar c_R\) defines a probability law, and its lift keeps the vacuum conditional law given parity. Hence the parity and lifted relative entropies are equal. Since \(P_R\le1\), their common value is at most \(\log(1/\bar c_R)\), as stated in (12).

The critical source-star lower bound gives \(\bar c_R(0)\ge cR^{-6}\), yielding \(6\log R+C\) only after the fixed-scale critical limit. At a cooled parameter, the bound remains

\[
\log\frac{2A_R}{D_R(0)}+L_R(u).
\]

Equation (14) does not turn this into \(O(\log R)\) without an upper bound for the thermal loss \(L_R(u)\). The parity law is correctly kept distinct from charged residues and collision-conditioned currents.

## Positive finite resummation and cooling

For equal endpoint parities, \(\chi_e\) takes values in \(\{-1,0,1\}\); for unequal parities it takes values in \(\{\pm1/\sqrt2\}\). Substituting these values verifies both finite edge expansions in (15). Their coefficients are nonnegative and their features are coupling-independent. Both vacuum and source amplitudes are therefore positive sums of common coefficient products with fixed squared feature amplitudes.

All five logarithmic tangent-cooling rates in (17) were checked. With \(c=\cosh(2J)\), they are

\[
0,\qquad 2c-c^{-1},\qquad 2c,\qquad c-c^{-1},\qquad c,
\]

and lie in \([0,2\cosh(2\beta_c)]\). Zero coefficients on absent edges are consistently omitted; finite cooling preserves the support of the positive feature sums.

For a window of \(m\) edges, an unnormalized source amplitude and its total normalization both have cooling ratios in \([e^{-D_cm|u-v|},1]\) when \(u\ge v\). Dividing these two ratios gives (18) with a single exponent \(D_cm|u-v|\), not twice that exponent. It gives the asserted mutual absolute continuity and both relative-entropy bounds for the same source-parity law across temperatures. It supplies no same-temperature source-to-response comparison or vacuum entropy estimate without the relevant normalizer.

## Singular response support

The four-mark path has the unique charged degrees \(1,2,1\), so its character and middle-edge tangent derivative in (19) are correct. The angle variables in the path calculation are uniform in the reference sum; the conditional Gibbs distribution then weights that sum by its edge kernel.

The identity
\(C_q(a)=(-1)^{\epsilon_1}\cos(3\alpha_1+2\alpha_2+\alpha_3)\)
gives exactly the two vanishing mechanisms in (20). On the odd-quarter middle sector, the source vector contains a middle sine factor. On the equal-parity middle sector, the response vector is odd in the middle angle. Separate evenness of the edge kernel kills the respective quadratic form.

Direct edge averaging verifies the positive middle response kernel in (21): the equal-parity edge factor is \(\sinh(4J)/(3+\cosh(4J))\), and the unequal-parity factor is \(\tfrac12\tanh(2J)\). The displayed all-zero-parity source kernel has middle factor \((\cosh(4J)-1)/(3+\cosh(4J))\), also positive. Every finite parity pattern has positive vacuum probability. The two normalized parity laws in the example are therefore genuinely mutually singular.

Equation (22) retains the response mass on \(\{P_R=0\}\). Its density term cancels \(P_R\) only on \(\{P_R>0\}\), and the path example places the entire middle-bond response in the remaining term. The critical entropy bound for the source law consequently cannot be used as a density bound for the full response kernel.

## Thermal interface and critical construction

In finite volume, differentiating the source and vacuum sums gives
\(\delta_R=\mathbb E_{\mu_{R,u}}r_S-\mathbb E_{\pi_u}r_0\).
The conditional mean of the four-replica energy is \(r_0\), and on the source support \(r_S-r_0=-\partial_u\log P_R\). Substitution proves (24) with both its energy-transport term and its conditional-kernel remainder. The factors \(a_e=t_e/(1-t_e^2)\) are the physical rates of the prescribed tangent cooling. No sign is asserted for the remainder.

The conditional-covariance derivation agrees: the Gibbs logarithmic cooling score is minus the four-replica energy, so \(-\partial_uP_R=\operatorname{Cov}(X_R,\mathcal E_W^{(4)}\mid\epsilon)\). The raw \(X_R\) is not required to be positive. The source-support convention for \(r_S\), and the fixed zero support of \(P_R\), avoid division by zero.

The critical construction uses actual regular conditional expectations, not an infinite Gram matrix. Testing the finite inequalities against nonnegative finite-parity cylinder functions, then taking local spin limits, proves \(0\le P_R,R_{R,e}\le1\) for the full parity field. A monotone-class argument extends the cylinder inequalities. This does not require pointwise convergence of finite-box conditionals given the entire parity configuration.

Equation (25) is valid because a parity event is invariant under exchanging the two clock copies. Its signed local numerator equals the numerator formed from \(X_R\), and Gram positivity makes the resulting cylinder measure nonnegative. Thus the finite measure inequalities in (18) pass first to cylinders and then to the actual full-field parity laws, without total-variation convergence of full finite-volume parity configurations.

The final amplitude argument in (26) was also reconstructed. Relative to the critical baseline parity law, put

\[
b_u(\epsilon)=\mathbb E_{\mathbb V_0}[L_u^{\rm raw}\mid\epsilon],
\qquad
a_u(\epsilon)=\mathbb E_{\mathbb V_0}[X_RL_u^{\rm raw}\mid\epsilon].
\]

In finite volume these are respectively \(W_\epsilon(u)/W_\epsilon(0)\) and \(A_{R,\epsilon}(u)/W_\epsilon(0)\). Their nonnegative cylinder measures therefore inherit the same coefficient-ratio bounds with a parameter-independent reference denominator. Local convergence passes those measure inequalities, which then pass to their conditional amplitudes. The nonzero support of \(a_u\) is fixed, both logarithmic cooling rates lie in \([0,D_cm]\) where defined, and \(b_u\) is strictly positive. In particular,

\[
P_R(\epsilon,u)=\frac{a_u}{b_u},\qquad
\mu_{R,u}(d\epsilon)=\frac{a_u}{\mathbb E_{\pi_0}a_u}\,\pi_0(d\epsilon).
\]

These relations justify the actual critical likelihood bound and the bounded logarithmic kernel derivative. Differentiation inside the conditional expectation is justified by the bounded smooth finite-window tilt. The argument retains the conditional-kernel term in the limit and never assigns a literal infinite-volume partition function to \(W_\epsilon\).

## Retained scope

The orbit theorem identifies the normalized cut response with a between-binary-orbit covariance up to an exponentially small absolute error. It does not provide a positive lower bound for that covariance or an upper bound for the full response. The parity theorem provides normalized nonnegative kernels, a positive auxiliary source law, a logarithmic entropy budget at the critical endpoint, and bounded same-source likelihoods under finite-window cooling. It keeps both singular response mass and the thermal conditional-kernel remainder.

No improved macroscopic endpoint lower bound, staircase entropy strengthening, or continuum fourth-amplitude conclusion is inferred from these statements. The final sources respect those limitations, and no unresolved correction remains.

## Final metadata audit

The two source manuscripts subsequently changed only their closing review-status paragraphs to record this completed review and the coordinating investigator's separate complete reading. Both exact final paragraphs were read and verified. They accurately distinguish prior input checks from the complete independent audit; no mathematical statement changed. The mathematical-snapshot hashes above remain recorded, and the final source-file hashes are:

| Source | Final SHA-256 |
| --- | --- |
| [charged-cut-orbit-response.md](charged-cut-orbit-response.md) | `3c9e0b30c4f70a417fec2343b4cf2d02e8f70b478a8df666d6fb53f84cdfe277` |
| [parity-gram-response.md](parity-gram-response.md) | `8dafd0074322c862049e1101b592e1b594d2bf863d334e8bf0f05ae71307373b` |

The final metadata check also passes, with no pending correction.

## Canonical integration audit

**Verdict: PASS.** The complete actual canonical note [charged-cut-parity-response.md](../work/charged-cut-parity-response.md), including all nineteen numbered equations and all prose, was read after integration. The exact scoped diffs in the two pointer files were inspected, together with their surrounding scope paragraphs. A further independent reader checked the normalized formulas and both pointer additions and reached the same verdict.

| Reviewed canonical or pointer file | SHA-256 |
| --- | --- |
| [charged-cut-parity-response.md](../work/charged-cut-parity-response.md) | `f415e137284fe6c769e9e125d9378bb75f83b1506e12dd3f7a494065ec87241c` |
| [cut-prefix-obstruction.md](../work/cut-prefix-obstruction.md) | `666c4ba0ea1c6d168d69a7d90c02bed3579a37b359a1717632791de33a800d57` |
| [clock-response-comparison.md](../work/clock-response-comparison.md) | `242b24689c1c2936c32651696449c3e246c4d6e710bc19e3294b226242e00f93` |

The canonical note consistently uses the normalized observable \(F_R=F_R^{\rm raw}/A_R\) in both representations, while retaining the unchanged physical deficit \(D_R=2A_R\bar c_R\). Thus \(|H|\le1\) removes the source-mass factor from the averaged within-orbit estimate (4), the normalized covariance in (5) is \(\varkappa_c\operatorname{Cov}/\bar c_R\), and the four-phase cylinder in (7) has \(C=i\). The separate cut-dilation mean \(c_{R,B}(\lambda)\), critical cooling coordinate, and tangent-response definition resolve the parameter conventions. Equations (1)–(7) retain the critical-only use of the source-star lower bound, the absolute exponentially small error, and the full-window inequality rather than an equality with the cut union.

Equations (8)–(12) preserve the twofold coordinate counting, common normalized parity law, nonnegative Gram kernels, factors in the source and bond-response identities, and the positive lifted source law. The \(6\log R+C\) entropy bound remains an endpoint statement. The cooled bound explicitly retains \(L_R(u)\), and the text correctly states that the staircase's loss lower bound cannot supply the missing upper bound.

Equations (13)–(15) retain the positive finite resummation, all five coefficient rates, support preservation, and the single-exponent same-source likelihood bound. Equations (16)–(18) preserve the singular path example, its positive complementary sectors, the response mass on \(\{P_R=0\}\), and the full conditional-kernel remainder. The source rate is explicitly restricted to positive support and extended by zero elsewhere.

The final critical construction and (19) retain the cylinder-based definition of the actual full-parity kernels, the raw conditional amplitudes, their positive-measure ratio bounds, and differentiation under a bounded finite-window tilt. They assume neither pointwise convergence of full-parity finite-box conditionals nor an infinite partition function. No singular mass, thermal remainder, or unproved endpoint strengthening disappears in the condensation.

The pointer diff contains exactly one added paragraph at the end of [cut-prefix-obstruction.md](../work/cut-prefix-obstruction.md) and one added paragraph before the review section of [clock-response-comparison.md](../work/clock-response-comparison.md). The first distinguishes the actual averaged orbit contribution from the minimum-degree interpolation certificate and preserves the missing positive covariance lower bound. The second preserves the distinction between the source entropy budget, singular response mass, and conditional-kernel remainder, including the full cooled thermal loss. Both links and their asserted scopes are correct; no other changes occur in those two diffs.

The canonical mathematical text and both scoped pointer additions pass without correction. This audit adds no proof, source modification, navigation edit, or commit.

## Final canonical metadata

The canonical note subsequently changed only its closing review-status sentence to record the completed integration audit and link to the section above. That exact final sentence was read and verified. The mathematical content and the source and pointer hashes remain unchanged. The final canonical SHA-256 is `7279dd007100b68fdeafd191070010c4912780a7a9df58c2826ecc5db3056a91`; the earlier canonical snapshot hash is retained in the integration audit. This final metadata check passes, and the review is complete.
