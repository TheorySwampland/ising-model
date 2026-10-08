# Review of the parity isolation ensemble cap

Research date: 2026-10-08.

**Verdict: PASS.** The complete actual manuscript [parity-isolation-ensemble-cap.md](parity-isolation-ensemble-cap.md), including all ten numbered equations and every scope qualification, was read and independently reconstructed. Its reviewed SHA-256 is `f4a2cec471ababcc3eb246eaa71f7541e468ab4244dfd612945bc02c1af6da75`.

The result is a cap on sums of the particular scalar uniform-isolation certificates. It does not upper-bound the exact retained Gram sectors, an ensemble with a better shared normalizer, or the actual thermal response. The counting proof requires no new graph calibration, numerical scan, or external theorem.

## Incident weight

Equations (1)–(3) use the same scalar weight as the source-fan and two-hub response-tree insertions. Their coefficient and outside-amplitude definitions were checked against the actual [fan source](parity-fan-support.md#local-insertion-bound) and [response-tree source](parity-tree-response-floor.md#local-isolation).

For a tree with \(L\) edges, its vertex set has \(L+1\) vertices. In the full cubic lattice, summing the six incidences at each vertex counts every internal edge twice and every crossing edge once. Therefore

\[
|I(S)|=6|S|-|E(S)|\ge3|S|=3(L+1).
\]

The internal set \(E(S)\) includes ambient chords, not just the chosen tree edges. The inequality follows from \(|E(S)|\le3|S|\). It would not be justified by the same identity for an arbitrary truncated graph near its boundary; the manuscript correctly requires each fixed tree and all its incident edges to lie inside the finite outer box before passage to the actual state.

With every relevant coupling in \([\beta/2,\beta]\), the tree factors are at most \([\sinh(2\beta)/2]^L\), while the isolation exponential is at most \(e^{-2\beta|I(S)|}\). Their product gives exactly (3). Combining this with a factor five per path step yields

\[
q_\beta=\frac54(e^{-4\beta}-e^{-8\beta})
=\frac54x(1-x)\le\frac5{16},
\qquad x=e^{-4\beta}\in(0,1).
\]

Thus (4) is valid for every \(\beta>0\), with no estimate of the numerical critical coupling. The separate use of the upper and lower coupling bounds is conservative but valid uniformly on the original cooling interval.

## Arm count and separation

For a fixed oriented response probe and fixed labeled source tuple, the four positive arm lengths sum to \(L-1\). Their composition count is \(\binom{L-2}{3}\), with no such tree when the total length is too small. Each arm has at most five initial choices because the central edge is excluded, and at most five choices at each subsequent nonbacktracking step. Their product is \(5^{L-1}\). Discarding endpoint, self-avoidance, and disjointness constraints enlarges the count, so (5) is an upper bound. The finite number of assignments of labels to hubs and of probe orientations changes only its constant.

For a rooted source fan, the three positive lengths sum to \(L\), giving \(\binom{L-1}{2}\) compositions. The product of the arm counts is \(6^3 5^{L-3}\). This proves the \(CL^2 5^L\) bound in (6). Each admissible labeled tree is represented by its three or four arms, so no uncounted family of branchings enters either estimate.

The original physical supports are compact and pairwise separated. The closure of the fixed thermal collar is also separated from every support, as verified in the actual [thermal geometry](../work/fourth-monotone-response.md#fixed-source-excluding-geometry). Positive-weight source tuples therefore require fan length at least a fixed multiple of \(R\). A probe in \(W_R\) has its rescaled midpoint in that collar; moving to either endpoint costs only \(O(R^{-1})\), so each response arm must also span a fixed macroscopic distance. Decreasing the common positive constant gives \(L\ge\ell_R=\lceil\eta R\rceil\) for both tree classes. Unrestricted wandering outside the window does not weaken this lower bound and is already included in the path count.

For \(k=2,3\), writing \(L=\ell_R+j\) bounds the tail by

\[
\sum_{L\ge\ell_R}L^kq_*^L
\le (\ell_R+1)^kq_*^{\ell_R}
\sum_{j\ge0}(j+1)^kq_*^j
\le C(R+1)^kq_*^{\ell_R},
\qquad q_*=5/16.
\]

This verifies both estimates in (7), including convergence of the sums over all finite arm geometries. The source tuples are averaged with the unchanged probability weights \(\omega_R\), whose sum is one. There is no additional factor counting lattice source endpoints.

## Critical normalization

Equation (8) retains the actual critical normalization \(4a_c/\bar c_R\), the original tuple law, and the appropriate opposite-parity probability. The previously proved critical source-star estimate gives \(\bar c_R\ge cR^{-6}\) only after fixed-scale passage to the actual critical state. The window has \(|W_R|\le CR^3\). Hence multiplying the response estimate in (7) by the normalization and the window count gives

\[
\mathcal C_R^{\rm iso}
\le CR^6R^3(R+1)^3q_*^{\ell_R}
\le C'e^{-c'R},
\]

which is precisely (9). The parity probability is bounded by one, and every allowed coefficient is in \([0,1]\). The same argument applies when that coefficient depends on the parity record, since its product with the indicator still has expectation at most one. Multiplying or dividing by the fixed positive \(a_c\) gives the stated physical-response version.

The manuscript does not assume that arbitrary coefficients define a valid Gram packing. It intentionally bounds the larger sum in which all coefficients are one; every valid packing or convex average within the stated class is therefore covered. The source-fan sum has no response normalization and keeps the \((R+1)^2\) prefactor.

All unnormalized scalar estimates are uniform for the original couplings throughout \(0\le s\le\beta_c/2\). The normalized exponential cap is asserted only at criticality. Neither a logarithmic cooled entropy bound nor a polynomial cooled lower bound for \(\bar c_R\) is inserted. No source profile, window, tangent coordinate, or normalization is changed.

## Exact sector and limit

Equation (10) is the exact retained finite-volume Gram sector: select feature one on the tree, feature zero on every other incident edge, and retain the complete outside vacuum feature sum. The squared source overlap supplies \(4^{-L}\); for a response tree it supplies the same factor times the opposite-parity indicator. The coefficient factors and outside ratio agree with the actual insertion proofs.

The two coarse comparisons give \(\mathcal Q_T\ge p_T\), not the reverse. Consequently an upper bound on sums of \(p_T\) cannot upper-bound sums of \(\mathcal Q_T\). The manuscript keeps this direction explicit and leaves ensembles that preserve a better outside normalizer or combine features before isolation outside the theorem's scope.

The scalar sums and their summable envelopes are defined directly from the full-lattice geometry and couplings. Their bound requires no limit of an infinite outside partition function and no interchange involving an infinite sum of retained normalized sectors. The critical source normalization is used only in the established actual state at fixed scale. Thus the limiting and normalization scopes remain valid.

The complete manuscript passes without correction. This review introduces no proof-source edit, canonical edit, navigation change, or commit.

## Canonical backlink

The [canonical transport limitation](../work/parity-spatial-response.md#transport-limitation) now links the complete isolation proof with its coarse-certificate scope retained. The [independent integration review](parity-spatial-response-integration-review.md) verifies that correspondence and the metadata-only transition to the final source hash. The mathematical snapshot recorded above remains unchanged.
