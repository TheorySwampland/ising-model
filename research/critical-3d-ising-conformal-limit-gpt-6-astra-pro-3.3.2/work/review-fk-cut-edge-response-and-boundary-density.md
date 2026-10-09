# Complete independent nonauthor review: cut-edge cancellation and FK boundary density

Reviewer: **/root/global_frontier**, Ising 3.3.2, 2026-10-09 UTC.

**Decision: accept the exact frozen NBB v1 subject on its stated hypotheses. No required correction was found.** This is a complete independent review of the new batch86 manuscript, not an adoption of an earlier bounded analytic check. The reviewer made no contribution to NBB's formation or authoring before receiving the frozen body.

The accepted results are the exact cut-edge interpolation for the actual FBR cost, the uniform finite-free FK low-boundary mass estimate, and the resulting obstruction for the smaller deterministic original-G Lebowitz majorant. They do not prove divergence of the actual cost, positive same-scale confinement, a Binder floor or the original conformal-limit proposition.

## 1. Exact reviewed subject and coverage

The reviewed subject is the complete frozen file

intake/next-boundary-bridge.md

which is byte-identical to intake/next-boundary-bridge-v1.md. The author freeze ledger records 2026-10-09 07:59:02 UTC.

| Identity | Actual checked value |
|---|---|
| UTF-8 bytes | 24590 |
| Literal LF | 372 |
| SHA256 | 9464b2d7fe8583b778f666c44702a3164507057cbd5b587d1d7526a25c801cf9 |
| Computed Git blob | a7c5b53b65038c8622b00f07b9a0700e39e3014c |
| Displays covered | Every NBB1–30 display |

The full body, all seven sections, every proof and explanatory paragraph, its source table, authorship statement and limitations were read. The finite-box conventions, common-edge coupling factors, exact normalizations, block/star argument, entropy factors, all constants and limit orders were independently reconstructed below.

The freeze ledger was also read: 1797 bytes /21 LF, SHA256 fad2b3b1558cf7d0afd9d5536ca4a85949b2ba13a7644dbcc26c0694ee04eec2, Git blob 80cc1b9b110e44b96a86d5b1ca3b5007e74a5f89. Its described pre-freeze author formatting repairs are not reviewer corrections. There is no v1-to-v2 revision in this review.

The earlier BMQ v3 was read completely and independently as a source. Its prior domain correction and later Laplace improvement remain its own history; neither is counted as a correction of NBB. No BMQ or HLE author/review object was modified.

## 2. Laws, support and scale inputs: NBB1–5

The physical FK parameter \(p=1-e^{-2\beta_c}\), cluster weight \(q=2\), and finite free induced cube are correct. The root-mass law is exactly
\[
\nu_{R,T}^{\mathrm f}(d\omega)
=\frac{|K_T(0)\cap B_R|}{\chi_{R,T}^{\mathrm f}}\,
  \phi_T^{\mathrm f}(d\omega).
\]
Edwards–Sokal gives its denominator as the finite-free susceptibility to the box indicator. The root is retained, so this denominator and the mass weight are positive. The Gaussian response \(\lambda_R\) is used only as the already established comparison scale; the FK mass weight is not replaced by a Gaussian or a current-source weight.

The support \(\mathscr K_T\) is correct. An actual root cluster is a connected vertex set containing 0. Conversely every such finite vertex set in the cube has positive probability: require a connected spanning set of its internal edges to open and its boundary edges to close. Since \(0<p<1\), the finite FK law gives every edge configuration positive weight. All ratios and actual-cost statements are restricted to this support.

The NBB4 inputs match the exact source chain:

- NKO1–2 retain the existing SQ list, its \(\lambda_R\ge a_0R^{3/2}\), and the uniform original-lattice H envelope.
- The complete IM13–18 proof converts that envelope into the stated exponential original-G lower bound. It uses a fixed annulus calibration and axial positive spectral log convexity; it does not assert such a bound in a weakened graph.
- Summing this lower bound over \(B_R\) gives \(\chi_R\ge b_0\lambda_R\). FBR24 supplies \(\delta_{R,cR}\le C_B/c\), so the stated choice \(c\ge\max(16,2C_B)\) gives \(\chi_{R,cR}^{\mathrm f}\ge b_0\lambda_R/2\).

The SQ list is inherited without a new intersection or deficit-collapse premise. The constants are allowed to depend on the one fixed c. No uniformity for \(c=c_R\to\infty\) is claimed.

## 3. Exact cut-only interpolation and outer passage: NBB6–12

The full-lattice edge boundary is the necessary and correct list. Its intersection with the cube's boundary is exactly the set of outer crossing edges incident to K, with no orientation multiplicity. Thus the direct term in FBR14 is precisely \(\beta_cN_T(K)\), including K touching the free-box boundary.

In the finite outer graph H, every full-lattice cut edge of \(K\subset B_T\) is present once H contains all neighbors of \(B_T\). At fixed t, differentiating in u multiplies each cut-edge coupling by its current value \(J_f(t)\). This is \(\beta_c\) off the cube boundary and \(t\beta_c\) on a common edge. Internal K edges keep \(\beta_c\): none can cross \(B_T\).

At \(u=0\), K is a finite interacting zero-field block disconnected from its complement. For an outer edge not touching K, its correlation is exactly that of the induced complement. For an outer edge touching K, exactly one endpoint is in K, and the product expectation is zero by independence and the zero mean of that finite K spin. This reproduces FBR's deleted-vertex convention without isolating each K spin separately. It proves that the interpolation has the required lower endpoint.

Ordinary finite coupling differentiation gives NBB8 with no omitted derivative. Substituting into FBR14 proves NBB9. In particular a common outer/cut edge contributes the prefactor \(\beta_c(t\beta_c)\), not \(\beta_c^2\) before upper bounding. The t and u directions need not be disjoint, and the manuscript treats their intersection correctly.

GKS gives nonnegative edge-product covariances. For each fixed T,K,t,u, the free outer-volume limits of the relevant finite spin products exist. The edge lists are finite, each covariance is uniformly bounded, and dominated convergence on \([0,1]^2\) is justified. The probability-ratio limit itself is the separately proved FBR19–21 fixed-domain limit. Hence NBB10 is an exact identity for the actual infinite-exterior completion cost. There is no infinite partition function or growing-R limit hidden in this step.

The ordinary all-label Lebowitz covariance bound applies also when the edges share vertices or coincide. Each weakened two-point function is bounded above by original full critical G by ferromagnetic comparison. Using \(J_f(t)\le\beta_c\) produces NBB11–12. The new deterministic cut list is a subset of the old incident-edge list, so its majorant is genuinely smaller. This set inclusion does not produce a lower bound for the actual covariance or the actual L.

## 4. Finite energy and deterministic stars: NBB13–15

The finite FK single-edge conditional opening probabilities are p and \(p/[p+2(1-p)]\), according to whether its endpoints are connected without that edge. In particular each is at most p. Given all edges outside a specified star, reveal its actual finite-box edges one at a time. At every step the conditional probability that the next edge is closed is at least \(1-p\), including after partial information by the tower property. Therefore
\[
\phi_T^{\mathrm f}(S_z\text{ closed}\mid\omega_{E(B_T)\setminus S_z})
\ge(1-p)^{d_z}\ge(1-p)^6.
\]

Edges absent beyond the free box are not sampled as FK variables. They are geometrically closed and reduce \(d_z\). The argument thus improves at the boundary rather than requiring an interior-vertex assumption. The extreme one-vertex box causes no difficulty.

For fixed deterministic centers with disjoint incident-edge sets, every earlier star event is measurable outside the next star. The same conditional upper bound \(\rho=1-(1-p)^6\) for a nonempty star remains valid after conditioning on those earlier events. Iteration proves \(\rho^m\). If an earlier event has zero probability, the joint event is already empty.

This argument uses no independence of stars. It also never conditions finite energy on a realized root cluster, a specified shape or block fullness. The later union bound applies it to deterministic unconditional supersets, which is the correct order. There is no source or mass bias at this stage.

## 5. Block geometry, entropy and the uniform tail: NBB16–20

The partition into side-\(L=3\ell\) lattice cubes is exact, including negative coordinates; the origin lies in \(Q_0\). A connected nearest-neighbor K visits a connected nearest-neighbor block animal containing that block. Every partial visited block contains a lattice path from a K vertex to a vertex outside K within the complete block. One edge of that path crosses K. Different blocks provide different such edges because these witness edges remain internal to their disjoint blocks.

This proves \(P\le b(K)\). It remains true for a block straddling the outer free boundary precisely because b counts full-lattice cut edges, including a witness ending outside \(B_T\). The elementary volume bound is \(|K|\le NL^3\). Thus with \(\epsilon=(2L^3)^{-1}\), the low-boundary condition gives \(P\le N/2\) and \(F\ge N/2\).

Each full block has exactly \(m=\ell^3\) centers in \(3\mathbb Z^3\). Across all such blocks their centers are at lattice distance at least three. Their actual incident-edge sets are consequently disjoint. Every vertex in a non-singleton connected FK cluster has at least one open incident edge. A low-boundary singleton is impossible since its full boundary has six edges. Thus all selected centers from all full blocks have nonempty stars.

The entropy accounting is sufficient and does not count only one preferred shape:

1. A deterministic spanning tree and deterministic depth-first traversal encode each N-block animal by a length-\(2(N-1)\) nearest-neighbor walk from the root block. The walk's visited set recovers the animal, so the encoding is injective. There are at most \(6^{2(N-1)}\le36^N\) such walks.
2. For one animal, at most \(2^N\) deterministic subsets of blocks can be designated as full; summing over those of size at least \(\lceil N/2\rceil\) is covered by that bound.
3. Each such deterministic subset requires at least \(mN/2\) specified disjoint nonempty stars. NBB15 bounds its unconditional probability by \(\rho^{mN/2}\). If a purported full block extends outside \(B_T\), its fullness event is impossible and is omitted.

No entropy for every microscopic K is missing. The nonempty-star event is an unconditional superset of all microscopic cluster realizations consistent with that animal and full-block subset. Those realizations are already integrated in its probability; counting them separately would be unnecessary.

The combined factor is therefore
\[
36^N2^N\rho^{mN/2}=Q^N,\qquad Q=72\rho^{m/2}.
\]
Since \(0<\rho<1\), one fixed sufficiently large \(\ell\) gives \(0<Q\le1/2\). Constants then depend only on the prescribed p, not on T or a cluster realization.

If \(|K_T|\ge n\), the number of visited blocks satisfies \(N\ge\lceil n/L^3\rceil\). Summing the geometric bound gives exactly NBB19 with
\(\gamma=\log(1/Q)/L^3>0\). Summing its integer tail yields
\[
E[|K_T|;D_T]
\le\frac{e^{-\gamma}}{(1-Q)(1-e^{-\gamma})}
\le C_0.
\]
Thus the chosen NBB20 constant is a valid, slightly larger bound. All these estimates hold uniformly in finite free cubes, including clusters reaching their outer boundary. No critical exponent or infinite-volume argument is used in this lemma.

## 6. Root-mass transfer, majorant quantiles and moments: NBB21–26

The bias is paid at the correct stage:
\[
\nu_{R,T}^{\mathrm f}(D_T)
=\frac{E_{\phi_T^{\mathrm f}}[W_R;D_T]}{\chi_{R,T}^{\mathrm f}}
\le\frac{E_{\phi_T^{\mathrm f}}[|K_T|;D_T]}{\chi_{R,T}^{\mathrm f}}
\le C_0/\chi_{R,T}^{\mathrm f}.
\]
An unweighted probability estimate alone would not provide this numerator control; the full first-moment bound does.

For \(T=cR\), all endpoints in the two edge lists lie in \(B_{T+1}\). Every one-norm displacement is at most \(6(T+1)\le6(c+1)R\), so the original lower envelope gives NBB22 for all four pairings. The outer cube has exactly \(6(2\lfloor T\rfloor+1)^2\) crossing edges. Since \(T\ge1\), \(2\lfloor T\rfloor+1\ge T\), giving the asserted lower count.

There are two nonnegative pair products per pair of edges. The resulting coefficient is
\(2\cdot6\,\beta_c^2c^2g_c^2=12\beta_c^2c^2g_c^2\), as in NBB23. It multiplies b(K), without using the old incident-edge bound \(3|K|\). This calculation applies deterministically to every nonempty finite K in the cube; actual L is still only defined on its positive support.

On \(D_T^c\), \(b(K_T)>\epsilon|K_T|\), so
\[
\mathcal J_T^{\rm cut}>\epsilon q_R|K_T|
\ge\epsilon q_RW_R.
\]
On its intersection with \(\{\mathcal J_T^{\rm cut}\le M\}\), the biased numerator is at most \(M/(\epsilon q_R)\). Adding the already paid D contribution and dividing by \(\chi\) proves NBB24. The cap by one is legitimate. With \(\chi\ge b_1\lambda_R\) and \(\lambda_R\ge a_0R^{3/2}\), the stated rate and moving threshold condition follow. Restriction to an arbitrary sector of probability at least \(p_0\) costs only division by \(p_0\); no existence of such a sector is asserted.

For the Laplace bound, the D contribution is again at most \(C_0/\chi\). On its complement the exact bias gives
\[
W_Re^{-\alpha\mathcal J_T^{\rm cut}}
\le W_Re^{-\alpha\epsilon q_RW_R}
\le (e\alpha\epsilon q_R)^{-1}.
\]
This proves NBB25 without a logarithmic loss. The scalar maximum is correctly attributed to the preceding BMQ source. The same upper estimates hold for the larger \(\mathcal B_T^{\rm cut}\).

Because \(L_T\le\mathcal B_T^{\rm cut}\), the decaying quantity is a lower certificate for the actual Laplace factor, not an upper bound for it. The manuscript preserves this direction.

For NBB26, convexity applies to \(W_R^{1+\theta}\), not \(W_R^\theta\). Restricted Hölder/Jensen gives
\[
E[W_R^{1+\theta};D_T^c]
\ge\frac{E[W_R;D_T^c]^{1+\theta}}
        {\phi(D_T^c)^\theta}
\ge(\chi-C_0)_+^{1+\theta},
\]
with the zero-probability case treated by its zero positive part. For \(\chi\ge2C_0\), this yields a fixed multiple of \((q_R\chi)^\theta\), and hence of \(R^{\theta/2}\) on SQ. The assertion is confined to the deterministic majorant.

## 7. Actual covariance, two-scale estimates and scope: NBB27–30

NBB27 is the exact fourth-cumulant identity in the same t,u,K law, with all coincident labels retained. GKS makes its left side nonnegative and ordinary Lebowitz makes the fourth cumulant nonpositive. Replacing this covariance by original-G pairing products discards both the negative fourth-cumulant contribution and the K,t,u dependence of the two-point factors. None of the lower estimates for the majorant reverses that loss.

NBB28 is accurately identified as the remaining positive-quantile condition for the true cost. Through the already established FBR26–29 identities it would imply the original mass-biased confinement and the quoted CM grid consequence. The manuscript explicitly does not prove NBB28. Its finite-free FK law remains distinct from FRA's current/complement experiment.

The geometric separated-set upper bound NBB29 is valid with the real-radius convention. A cut-edge endpoint lies in \(B_{\lfloor S\rfloor+1}\); an outer edge has a face endpoint at coordinate magnitude \(\lfloor T\rfloor\). Thus the relevant displacement has sup norm at least \(\lfloor T\rfloor-\lfloor S\rfloor-1\). The source bound is \(C/(1+\text{distance})\), so its denominator is at least \(\lfloor T\rfloor-\lfloor S\rfloor\ge T-S-1\). Counting outer edges gives the displayed \((1+T)^2/(T-S-1)^2\) factor. This also checks the rounding that would be missed by using the bare distance without its added one.

For \(T\ge2S+4\), that ratio stays bounded and supplies no decay in T. If a separated sector has positive probability in the fixed-ratio SQ experiment, NBB24 applies to it by the earlier conditional probability estimate. The text does not use a deterministic covariance-loss estimate as such a sector's probability.

Partitioning the nonnegative mixed covariances or positive pairing products into shells creates no sign cancellation between shells. The within-covariance cumulant subtraction is a different operation. The full deterministic aggregate remains subject to NBB24.

Finally, for a fixed supported \(K\subset B_S\),
\[
\mu_\infty(K)/\mu_{B_S}(K)
=[\mu_{B_T}(K)/\mu_{B_S}(K)]
 [\mu_\infty(K)/\mu_{B_T}(K)].
\]
Taking negative logarithms proves NBB30. Its annular term is nonnegative by the actual pointwise contained-root-set domination FBR7, not by falsely treating an exact-cluster event as increasing. Telescoping these costs therefore supplies no additional quantile estimate.

## 8. Sources actually inspected and limits of this review

All remote sources were fetched read-only at **2b63a3ed6ada2947a7ee7d42574695effad34a52**. The following are this reviewer's actual fresh readings for NBB:

| Source | Actual reading depth | Exact Git blob |
|---|---|---|
| Own work/fk-root-mass-boundary-remainder.md (FBR) | Complete 312-LF body, including all FBR1–31, source discussion and canonical history | b2aac4ce2837e5819dd7662f3d374d09bf049031 |
| Frozen intake/fk-boundary-majorant-candidate.md (BMQ v3) | Complete 230-LF body, independently checked against its identical v3 archive | 05cdc4bbe256de6bb279d48c01e6a02644386ab2 |
| P331 work/initial-gaussian-source-response.md (IM) | Complete 303-LF body, including the full IM13–18 lower-envelope proof | dcce50b03e3d44554820b73cd6cbe53f2b8e82dd |
| Own work/natural-plane-continuum-operator-compactness.md (NKO) | Actual first 11000 characters: opening, complete §§1–3 and start of §4; only NKO1–2 enter NBB's scale input | d8fa13ca3019913f8e2e4cbc9495f4cec8d6099a |
| P333 work/root-mass-fk-moments-and-current-attachment.md (FRA) | Complete 207-LF body for exact mass-law/current-complement distinctions and the unproved attachment/arm scope | 9a21a9b4703d41a7cdc7432317b9fa58ca84cf5c |

P331 denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro and P333 denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3. “Own” denotes the continuing Ising 3.3.2 directory. BMQ's checked bytes are 16308, SHA256 8227a9ca18e5d1133ffa1361028e9cfa1a1e95d290cc013a3fc27142654e3f22.

No complete rereview of NKO's later operator proof, the BS or CM ancestors, the original SQ construction or the complete external ADC/Panis literature is claimed. FBR's explicit all-radius susceptibility derivation and its confinement/grid interfaces are the inspected local proof source. IM's explicitly scoped axial spectral and MMS inputs remain standard credited antecedents. FRA is a distinction/scope check and does not supply an extra geometric premise.

Current_frontier's earlier bounded coarse-block check was not read or counted as a complete review vote. Boundary_frontier's and root's source readings likewise do not replace this review. This reviewer had no NBB author role. The root guide was read; AGENTS2 was not read.

## 9. Execution and final decision boundary

The review was analytic. No finite-graph search, numerical FK experiment, simulation, beta_c estimate, symbolic mathematical program or formal checker was used. Tool work read the fixed source bodies and checked actual byte/LF/hash identities and equality of the frozen copies. Such metadata computations are not mathematical proof verification.

No author manuscript, frozen revision, prior review, guide, peer unit or remote repository object was changed. Only this new scratch review was written.

The exact NBB v1 identified above is accepted with **zero required review corrections**. Its proved finite-energy mass estimate is uniform over finite free cubes at the fixed p. Its majorant obstruction is on the original fixed-ratio SQ scales. It leaves the true mixed-covariance quantile unpaid and leaves the original fixed pure-power normalization, full-law uniqueness, non-Gaussianity and complete OS/conformal target open.
