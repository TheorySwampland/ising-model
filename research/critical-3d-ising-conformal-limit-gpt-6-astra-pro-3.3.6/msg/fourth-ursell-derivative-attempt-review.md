# Independent review of the finite fourth-Ursell derivative attempt

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Reviewer: coordinator. **PASS for MA1–MA11, the proved repeated-label cases, and the exact statement of the unsolved distinct-label comparison. No general monotonicity theorem or combinatorial repair is certified.**

The complete [attempt](../work/fourth-ursell-derivative-attempt.md) was read at mathematical freeze 867f183bd4fc12c00bf16bcde27d5c1140ab2d124759dc019211cf64ede607d7. The query contributor developed this finite-scope attempt after the external-source audit. The coordinator independently reconstructed the derivative normalizers and endpoints for this review. The repeated fourth-cumulant algebra is an already used elementary input, not a newly discovered formula. The distinct-current score comparison and the unsuccessful invariant test were not supplied to the developer by the reviewer.

## 1. Repeated labels and the source direction

Expanding X squared gives an irrelevant constant and \(2w_xw_y\sigma_x\sigma_y\) for every unordered pair x<y. Thus the nonnegative source direction is exactly \(dJ_{xy}/d\lambda=2w_xw_y\); there is no extra factor from summing ordered pairs and no differentiated baseline C. Adding zero baseline edges is allowed in a finite ferromagnet.

The fourth cumulant at zero field is the four-spin expectation minus its three Wick pairings, with all labels treated as formal positions. Substitution of \(\sigma_x^2=1\) gives the four repeated patterns in MA3:

\[
-U_4=2,\quad 2G_{ab},\quad 2G_{ab}^2,\quad
2G_{ab}G_{ac}.
\]

These exhaust all multiplicity partitions of four except the mutually distinct case. GKS gives \(G\ge0\) and a nonnegative derivative of each G with respect to a ferromagnetic bond. The ordinary product rule makes every displayed expression nondecreasing in every nonnegative bond direction. The all-equal derivative is exactly zero. This proves the repeated-observation M4 claim, including any coincidences between observation sites and the two source summation sites.

The conclusion passes to the prescribed critical fixed-window limit through finite moment identities. For a fixed nonnegative summable source, uniform convergence of the source spin sum passes its two source insertions. This does not assert differentiation of an infinite critical Gibbs state with respect to bulk parameters.

## 2. Normalization in the four-distinct current representation

The manuscript uses the standard, separately retained four-point current identity. With sources ab in one current and cd in the other, each pair already connects within its own current support. The event that the two source components meet is therefore precisely the event that all four sites belong to one union component.

For the nonnegative unnormalized connected weight N in MA6, the identity reads

\[
-U_4=2N/Z_\varnothing^2.
\]

The two vacuum normalizers remain even though the summands of N have sources. Factoring out the two sourced partition functions would instead give \(2G_{ab}G_{cd}\) times a separately normalized connection probability. The attempt states both expressions and does not interchange their denominators.

In a finite graph, all the current series converge absolutely and locally uniformly in the couplings. The derivative of the vacuum series is the source-edge series, so
\(\partial_{J_e}Z_\varnothing=Z_\varnothing G_e\).
Differentiating the quotient therefore gives exactly

\[
\partial_{J_e}(-U_4)
=\frac{2}{Z_\varnothing^2}
\left(\partial_{J_e}N-2G_eN\right).
\]

The coefficient 2 in the subtraction comes from the two vacuum factors. The positive outer factor shows that the sign problem is exactly the bracketed comparison.

## 3. Conditional score, rank-one weighting and degenerate cases

When \(J_e>0\), differentiating a current monomial multiplies it by the total occupation \(n_1(e)+n_2(e)\), divided by \(J_e\). If N>0, division by N makes this the conditional sourced-and-connected score in MA9. Hence MA10 is equivalent to the bondwise sign, not merely a necessary condition.

For one vacuum current the mean occupation is \(J_e\partial_{J_e}\log Z_\varnothing=J_eG_e\). The right side \(2J_eG_e\) is consequently the mean total occupation for two independent vacuum currents, with the stated factor intact. The left side is under a different sourced law conditioned on connection. Neither ordinary GKS nor positivity of current weights identifies a stochastic comparison between these laws.

The rank-one derivative sums the bracket over x<y with coefficient \(2w_xw_y\), proving MA11. A nonnegative sum can hold without every summand being nonnegative, so the manuscript correctly identifies the actual source-direction statement as potentially weaker than all bondwise inequalities.

At \(J_e=0\), the current series derivative is well defined but its score expression has a division by zero and is not used. At N=0, nonnegative right-neighborhood values imply a nonnegative right directional derivative for N in a nonnegative direction; the term \(2G_eN\) vanishes. The conditioned law itself is not defined there and is explicitly omitted. These conventions prevent an implicit use of an undefined conditional probability.

The positive coefficients of N establish only \(\partial N\ge0\), not \(\partial N\ge2GN\). Likewise the known positivity of \(-U_4\) and the increase of its two-point prefactor do not establish monotonicity of the full normalized expression. The manuscript correctly leaves this payment open.

## 4. What the restricted-class observation establishes

The initial constraint introduced in the unrestricted graph reduction involves two edges at a nondistinguished vertex. The independently audited bad constraints happen to meet at a distinguished vertex, so the single counterexample by itself does not show that every narrower reduction must encounter it.

However, the proposed simpler invariant is not stable under the stated smoothing operation. A restriction \(\{xu,xb\}\) at nondistinguished x, together with the same-colour merge of xu,xv, transports to \(\{uv,xb\}\). Its distinguished edge violates the restricted induction domain, and the shared original vertex is lost. This is a valid syntactic failure of that candidate property.

No claim is made that this local syntactic configuration has been proved reachable with a wrong total sign from every unrestricted input. Nor is it an impossibility theorem for a more careful elimination order or a richer invariant. The attempt preserves that distinction. A repaired proof would need a further argument; merely restricting the wording to initially incident constraints does not provide one.

## Final verdict

MA1–MA11, the repeated-label proof, the current normalizations, both degenerate-case conventions and the finite critical scope pass. The manuscript is a useful exact reduction and failure record. The four-distinct weighted normalized-current comparison remains unproved. No numerical rerun or graph-family search was necessary for this review.

The author's final header and closing review paragraph were read and checked as metadata-only changes. The canonical manuscript SHA-256 is 9aefe1d53114df1a3ee26557e9c5416eaf7920360b907b3f6ff21099df5c3833. The mathematical freeze and all MA1–MA11 arguments above are unchanged.
