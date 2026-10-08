# Independent review of the full-window retained cost

Review date: 2026-10-08. The research lead read the complete saved [source manuscript](full-window-retained-cost.md), including (F1)–(F13), (F11a), (F11b), and the random-seed likelihood paragraph, after the argument had been developed and written. This reviewer did not develop the clipped domain, the retained-cost fraction, or the refund consequence. The separately linked [development audit](full-window-retained-cost-review.md) is correctly distinguished from this review.

**Verdict: PASS.** The proof removes the boundary-strip error for the unchanged original window and yields a strictly positive fraction of the actual entropy term. It also makes the query-refund remainder negligible relative to the retained mean. It does not determine the sign of the compensated certificate. The checked source has git blob hash `38e0f6d252be440d4f26368c5ee9736c3b64cb44`; a later provenance-link update would not change the mathematics assessed here.

## Original collar and clipped domain

The accepted original collar is the open sup-norm neighborhood of a finite union of bounded rectangular faces. Taking that neighborhood face by face expresses exactly the same collar as a finite union of open product boxes. Each constituent has positive side lengths, and its closure remains within the source-excluding closed collar. Thus at large fixed source scale every dilated coordinate interval contains the required consecutive lattice sites. No enlargement or replacement of the response window is made.

For a target edge whose midpoint lies in one selected product box, its two transverse coordinates already lie in their open intervals. In the edge direction, an interval of length greater than one containing the midpoint must contain at least one endpoint. The selected endpoint therefore exists even at a corner. The integer endpoints \(L_j,U_j\) in (F2) treat open faces correctly, including integral face coordinates.

For an allowed coordinate \(v_j\), clipping \(v_j-1\) to \([L_j,U_j-d_j+1]\) yields an interval of \(d_j\) sites that contains \(v_j\). The complete vertex box lies in the original constituent. Internal edge midpoints also lie there by convexity. If the other endpoint of the target edge lies outside this vertex box, it differs in only one coordinate and is attached to the corresponding boundary face; its unique neighbor in the box is the chosen endpoint. Hence the additional target edge is a genuine pendant, and the domain contains at most \(75+1=76\) edges.

There are precisely two strict interior vertices in the \(4\times3\times3\) vertex box. Every edge incident to either is internal, and the pendant cannot touch either. Deleting the two interior vertices leaves a connected boundary graph. A possible pendant adds a leaf to that connected graph. The fixed physical source gap also covers the pendant tip, which lies within one lattice step of its attachment.

## Conditional completion and policy

After conditioning the finite full flow outside the domain, the original tuple, and the independent seed, the internal weight is exactly the product of \(t_c^{h(r)}\) over its edges with the forced divergence. The two protected vertices have neither source charges nor exterior incident edges, so their forced charges are zero. Feasibility makes the sum of all other forced charges zero modulo four. Routing those charges on a boundary spanning tree yields an admissible configuration with every edge incident to the protected vertices equal to zero.

The selected completion has weight at least \(t_c^{152}\), while the total weight of all feasible assignments is at most \(4^{76}\). This proves the uniform conditional probability \(\kappa_*\) with the stated direction of both inequalities. The original endpoint coefficient is constant under the conditioning and cancels.

The event of first entry into the domain is exterior-measurable: with identical exterior data and seed, two internal completions produce the same policy history and stopping decision until the first internal query. Once an inactive-interior completion occurs, neither protected vertex ever acquires residual charge; incident queries from a neighbor reveal only zero. Since the policy selects an edge from a vertex of nonzero residual charge, their common edge cannot be queried. This argument respects all later policy decisions and retains queried zeros in the record. It does not claim that a completed record can be modified while ignoring its earlier zero-query constraints.

## Ambient plaquette and overlap

The internal edges of the rectangular vertex box are connected by adjacency through elementary plaquettes inside it. A pendant edge shares an ambient elementary plaquette with a perpendicular box edge at its attachment. The fourth vertex can lie outside the response window. This is allowed by the accepted retained-boundary definition: only the retained response edge must lie in the window, and its queried witness and the other plaquette edges need not. The finite outer box contains the required one-step neighborhood, so the plaquette is physically present when applying the local deletion-loss floor.

On an entered inactive-interior domain, a plaquette-adjacency path from a queried edge to the unqueried protected edge supplies a distinct retained response edge in that domain. This gives (F5), with the entry probability bounded below by the probability that the original target edge itself is queried.

Relative to the target's positive anchor, the domain fits in the \(8\times5\times5\) vertex support stated in (F6). For each of three orientations, a fixed vertex permits at most 200 possible anchors. If a fixed edge belongs to a domain, either chosen endpoint of that edge belongs to its vertex support, so the 600 bound is valid without an extra factor of two. Summing the indicators of domain intersections with the retained boundary is at most 600 times the number of distinct retained boundary edges. This proves (F7).

The same support gives 600 classes of vertex-disjoint domains by orientation and anchor residues. Translating by eight sites in the long direction, or five in a transverse direction, makes the respective integer intervals disjoint. The pendant remains inside this support. The constants used for expectation overlap and for independent-block packing therefore agree.

## Actual law and entropy fraction

At fixed \(R\), both counts in (F7) are bounded by the original finite window size. The accepted total-variation passage of complete records therefore suffices. For randomized policies, the same independent seed can be added before applying the stabilized record map. No conditional law on an infinite exterior flow is needed.

The accepted local plaquette loss gives exactly

\[
\mathbb E\mathcal M^{\rm ret}_{W_R}
\ge c_\square\mathbb EB^\square_{W_R}
\ge \frac{c_\square\kappa_*}{600}\mathbb EN_W.
\]

The refined observer dominates this retained loss. The exact record entropy identity has the sign stated in (F9):

\[
S=\mathbb ET-\frac1\tau\int_0^\tau\mathbb E\mathcal M(u,F)\,du.
\]

Here \(T\le2N_W\), while the integrated queried-edge contribution is at least \(\bar v_c(\tau)N_W\). Consequently \(S\le(2-\bar v_c)\mathbb EN_W\), precisely as used. The source's fourth-deficit monotonicity and nonnegativity of relative entropy give \(S\ge0\). Since \(0<\bar v_c<1\), all divisions and the weaker factor \(1/1200\) are valid.

The random-seed explanation also passes. At a fixed tuple and complete record, the policy's compatibility factor depends on the seed and exposed values but not on the cooling parameter. Its likelihood ratio consequently depends on the record alone. Marginalizing the seed preserves the ratio, and the joint and marginal record entropies are equal. Thus (F10) concerns the actual entropy term of the original policy, including a randomized one.

At the prescribed staircase the accepted thermal loss makes \(S>0\) eventually, and \(\bar v_c(\tau_R)\to v_c\). Dividing the same actual-law inequality proves (F11a). This is a lower fraction of the full actual entropy term, not merely its guaranteed logarithmic lower scale.

With \(d_*=c_\square\kappa_*/600>0\), (F8) gives \(\mathbb EN_W\le d_*^{-1}\mathbb E\mathcal M^{\rm ret}\). Multiplication by \(\epsilon_c(\tau_R)\to0\) proves (F11b) and the relative little-oh statement. The established upper modulus \(C\sqrt{\tau_R}\) can replace the smaller coefficient by the identical comparison. Positivity needed to form the ratios follows from (F10). There is no uncancelled boundary-strip term.

## Exponential moment and scope

Conditioning outside all domains of one class gives independent internal constrained flows, because the domains have disjoint vertex sets. Their crossing edges belong to the conditioned exterior. At the first entry to a fresh domain, its identity is predictable from this exterior and the blocks already revealed to the analysis. The policy still sees only its ordinary query history. Each newly revealed domain succeeds with conditional probability at least \(\kappa_*\).

The bounded stopped exponential supermartingale from the accepted block-reveal argument therefore applies with \(a_\lambda^*=-\log(1-\kappa_*+\kappa_*e^{-\lambda})\). Successful domains in the class supply distinct retained edges, and the class's queried target count is at most its number of entered domains. Hölder over the 600 classes gives exactly (F12). Boundedness at fixed window permits the original-law passage. On the event in (F13), its exponent at \(\lambda=1\) is at least \(\theta_*n\), proving the stated tail. No conditional binomial law is used.

The new floor excludes \(o(S)\) retained loss along the actual staircase. It does not exclude an upper fraction strictly between this positive constant and one, and it proves neither sign for the compensated bracket. The joint probability statement compares two quantities on the same record; it is not a probability comparison with the deterministic expectation-based quantity \(S\). These scope distinctions are stated accurately. No old numerical check or verifier was rerun for this audit.
