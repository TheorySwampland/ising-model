# Parity site contact limit review

Review date: 2026-10-08. Verdict: **PASS**. The complete actual [parity-site-contact-limit.md](parity-site-contact-limit.md), equations (P1)–(P18), was read and independently reconstructed. A second independent reader also checked the complete source and agreed. Neither reviewer authored or edited the target. The reviewed mathematical snapshot has SHA-256:

    31510ff301ca0cd66309b562dc0be5bf07997cb277a279e0d6c79b4f67ef5d19

The source author applied one requested hypothesis clarification: the optional generalized stationary-state statement now explicitly retains spin-flip symmetry. The actual critical free state already has that property, so the main theorem and its proof did not change.

## Statement and moment bound

The field is the sitewise product of four independent samples from the fixed homogeneous critical free state. Replica independence gives its two-point function \(G^4\), every even correlation \(M_{2n}^4\), and zero odd correlations. The critical upper bound makes \(B=\sum_zG(z)^4\) finite in three dimensions, while the term at zero gives \(B\ge1\). Thus the variance of the claimed white noise is finite and strictly positive.

The inherited pairing and GKS inequalities are used in their stated finite-label forms, including repeated labels. The lower inequality in (P4) applies to any fixed pairing, not to the sum of all pairings; the later proof correctly avoids making that stronger assertion.

For (P6), expand the fourth power of the pairing upper bound. In each fixed tuple of four matchings, distribute the absolute weight product equally among the four Hölder factors. Raising one color factor to the fourth power then leaves a product over disjoint pairs with kernel \(G^4\). Its full position sum is the \(n\)-th power of \(\sum_{x,y}|w_xw_y|G(x-y)^4\). Hölder gives that same power for the whole colored tuple, and there are \([(2n-1)!!]^4\) tuples. The convolution estimate yields exactly (P6), including its constant and the arbitrary real weights.

The same estimate for differences of finite truncations makes the sum Cauchy in every fixed \(L^{2n}\) when \(w\in\ell^2\). For Schwartz samples it agrees with the absolutely convergent lattice sum. This proves (P7) without asserting exponential concentration.

## Diagram squeeze

Every connected component of the union of four colored perfect matchings contains an even number of labels, since each color restricts to a perfect matching within that component. A two-label component forces the same pair in all four colors. Consequently a nonidentical matching tuple has at most \(n-1\) components. If all diagram edges have length at most \(L\), one root per component and a spanning tree give at most \(C_{n,L}N^{n-1}\) configurations; bounding every propagator by one is sufficient.

For one specified long edge, place its indicator in its own color factor before applying four-factor Hölder. The marked color contributes at most
\[
(NB_{>L})(NB)^{n-1},
\]
and each other color contributes at most \((NB)^n\). Taking the four fourth roots gives precisely
\[
N^nB^{\,n-1/4}B_{>L}^{1/4}.
\]
The union bound over \(4n\) labeled edges proves (P9)–(P10). The edge may also occur in other colors; assigning the indicator to one chosen occurrence remains valid. No independence between spatial pairs or mixing theorem is used.

For a compact nonnegative test, the scaled short-diagram error is \(O(a^3)\) at fixed \(L\), since \(N_a=O(a^{-3})\). The remaining long-edge allowance is a constant times \(B_{>L}^{1/4}\). Taking \(a\downarrow0\) first and \(L\to\infty\) second makes every nonidentical diagram vanish.

The identical tuples number exactly \((2n-1)!!\). Their position sums factor into \(V_a(f)^n\). At each fixed displacement the Riemann sum tends to \(\int f^2\); Cauchy–Schwarz bounds it by \(A_a(f)\), uniformly in the displacement. Summability of \(G^4\) therefore proves (P11) and the Gaussian upper moment bound.

The lower domains are disjoint across different pairings: a label's paired partner is within distance \(L\), while every label outside that pair is more than \(2L\) away. A different pairing cannot satisfy both conditions. Thus the proof may sum the separate GKS lower bounds over those domains without overcounting. Removing the inter-pair separation condition produces the \(n\)-th power of the truncated covariance sum. A violation joins two close pairs into a bounded cluster; its count is at most \(C_{n,L}N_a^{n-1}\). The bounded weights and \(a^{3n}\) normalization again make the error vanish.

This proves the lower line of (P12) with \(B_{\le L}\), and then the exact Gaussian moments after \(L\to\infty\). Repeated labels cause no problem: they are allowed throughout, and a coincidence between different retained pairs belongs to the removed close-cluster error. Uniform higher moments give uniform integrability for subsequential scalar limits. Gaussian moment determinacy then identifies the scalar law. The characteristic-function remainder explanation in the source has the correct factorial scale.

## Test extension

For each fixed moment order, finitely many evaluations at nonnegative parameter values determine the coefficients of the moment polynomial in \(t_1,\ldots,t_k\). Thus the scalar compact nonnegative result determines all joint compact nonnegative moments. Positive and negative parts of a signed compact continuous test stay within that class. This gives all signed joint moments and every real linear-combination limit, which establishes the joint Gaussian law.

The one-dimensional sampling estimate used in (P13) follows by comparing a grid value with values in its adjacent interval and applying the fundamental theorem of calculus and Cauchy–Schwarz. Iterating in three coordinates gives the factor eight and the derivatives indexed by \(\{0,1\}^3\), with factors \(a^{2|\alpha|}\). Smooth compact cutoffs of a Schwartz function converge in all these derivative norms. Applying (P7) to cutoff differences therefore gives uniform approximation in every fixed \(L^{2n}\). Hölder and product telescoping pass every mixed moment to Schwartz tests. No claim of joint Gaussianity is inferred merely from vanishing cross covariance.

## Distribution topology

The tensor weight \(w_{\boldsymbol n}=\prod_j(n_j+1)\) is used consistently. Rapid Hermite coefficient decay of a Schwartz test makes its positive weighted coefficient norm finite; the same norm is uniformly bounded on each bounded Schwartz set. Cauchy–Schwarz then proves continuity of \(\mathscr H_{-3}\to\mathcal S'\) for the strong dual topology.

For the compact inclusion, the ratio of the squared \(\mathscr H_{-3}\) and \(\mathscr H_{-2}\) coefficient weights is \(w_{\boldsymbol n}^{-2}\). Outside the coordinate cube of side \(M\), this is at most \((M+2)^{-2}\). Finite-coordinate compactness and this uniform tail bound prove the claimed compact embedding.

The Hermite derivative norm gives
\[
a\sum_je_n(aj)^2\le2[1+a^2(n+1/2)]\le3(n+1).
\]
Tensor factorization yields \(A_a(E_{\boldsymbol n})\le27w_{\boldsymbol n}\). Summing \(w_{\boldsymbol n}^{-4}27Bw_{\boldsymbol n}\) gives exactly \(27B\zeta(3)^3\) in (P15). Tonelli proves almost-sure membership in \(\mathscr H_{-2}\); coordinate measurability in this separable sequence space gives a Borel random variable. Hermite approximation in the Schwartz topology identifies that sequence with the original distribution.

The compact embedding and Markov inequality prove tightness in \(\mathscr H_{-3}\). The finite Hermite-coordinate laws have covariance \(B\delta_{\boldsymbol m,\boldsymbol n}\) and are jointly Gaussian in the limit. Their countable coordinates determine a unique Borel law on this Hilbert space. The independent normal coefficient sequence belongs to \(\mathscr H_{-2}\), with expected squared norm \(B\zeta(4)^3\), so it supplies that law. This establishes full-mesh convergence, rather than only subsequential convergence.

Minkowski applied in \(L^n\) to the nonnegative series for the squared Hilbert norm, followed by (P7), gives exactly (P16). The double-factorial constant is raised to the fourth power after the \(n\)-th power is restored. Higher uniform moments, together with \(\|\cdot\|_{\mathscr H_{-3}}\le\|\cdot\|_{\mathscr H_{-2}}\), give uniform integrability of every fixed positive \(\mathscr H_{-3}\)-norm power. Convergence of those norm moments follows from Hilbert-space weak convergence and continuity of the norm.

## Raw composite and scope

The scaling conversion in (P17) is exact:
\[
a^{3-4\Delta}\sum_xp_xf(ax)
=a^{3/2-4\Delta}\mathsf P_a(f).
\]
For \(\Delta>3/8\) the prefactor diverges. A nonzero real Schwartz test has limiting variance \(B\int f^2>0\). The shrinking-interval argument and the absence of an atom at zero in this limit prove (P18). This is escape from every bounded scalar interval and hence actual non-tightness, stronger than divergent variance alone.

The result concerns the vacuum parity site field and this particular unsubtracted four-replica composite. It establishes no source-law transport, parity-bond energy limit, short-range energy fluctuation estimate, or Gaussianity of the original spin field. It leaves separately renormalized products and off-diagonal four-point observables open. The original four smooth source legs have not been replaced in any response theorem, and the complete original bulk goal remains unresolved.

The new diagram argument, test extension, topology, and raw-composite conclusion pass without a remaining correction. Accepted older inequalities and deterministic Hermite interfaces were used in their recorded scope; no old proof, verifier, numerical scan, or test was rerun. Only this review file was written, with no source, canonical, navigation edit, or commit by the reviewers.

## Canonical promotion audit

Verdict: **PASS**. The actual source-to-canonical comparison was read for [the complete canonical theorem](../work/parity-site-contact-limit.md). All eighteen equations, hypotheses, proof paragraphs, limit orders, and scope statements agree with the reviewed source. The differences consist only of three destination-relative work links and the source, review, and canonical-backlink footer text. An additional independent reader checked the same actual correspondence and agreed. The mathematical proof was not rerun.

The completed-review paragraph and canonical backlink in [the source](parity-site-contact-limit.md) were read in their saved form. Both accurately describe the two complete source reviews. The canonical footer retains those reviews and links the full source.

The exact diff in [parity-response-control.md](../work/parity-response-control.md) contains one opening paragraph. Its Gaussian conclusion is explicitly for the vacuum parity site field, with all Schwartz moments. Its raw-composite non-tightness statement is restricted to that composite at the original proposed field powers. It distinguishes the source parity law and thermal bond response, and infers neither a Gaussian original spin limit nor source-law transport. The pointer and all destination links match the canonical result.

The reviewed promotion snapshots have these SHA-256 values:

| File | SHA-256 |
| --- | --- |
| [Canonical theorem](../work/parity-site-contact-limit.md) | 3302dc8a9260d38c755955cbd5f347deca21d311f6aa6dc2c5b05f979f441670 |
| [Source with backlink](parity-site-contact-limit.md) | 0dc55d6c4b6eaac2397d0dca70e6c0a43eccd46a14633bb81a4dd6139e78eb01 |
| [Opening pointer](../work/parity-response-control.md) | e4c00a5e92fcafeb420bf46f27c1e39ab3351275546365ec5a4f71f3d3cecfe6 |

No correction remains. This addendum changes only the existing review file; it adds no proof, source or canonical edit, navigation change, or commit.
