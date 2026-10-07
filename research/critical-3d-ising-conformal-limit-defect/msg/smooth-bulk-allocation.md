# Smooth bulk allocation bridge

To the research lead, 2026-10-08. Full derivation: [smooth-bulk-allocation.md](../work/smooth-bulk-allocation.md). No commit was made.

## Exact relation

Use the same-volume free **undefected** ferromagnet, folded across a reflection plane. For four nonnegative half-space sources \(A_i\) and their mirrors \(B_i\), set \(S_i=(A_i+B_i)/2\), \(D_i=(A_i-B_i)/2\). Conditional color second moments give

\[
\mathfrak D_{ij|kl}
=-\operatorname{Cov}_{\rm alloc}(F_{ij},G_{kl})
=-\kappa(S_i,S_j,D_k,D_l)\ge0.
\]

Keeping all reflected connected terms and summing six partitions yields

\[
4\sum_{|P|=2}\mathfrak D_{P|P^c}
=K_{12}+K_{13}+K_{14}-3K_\varnothing,
\qquad
-\kappa(A_1,A_2,A_3,A_4)\ge\frac43\sum\mathfrak D.
\]

For identical profiles, \(-\kappa_4(A_f)\ge8\mathfrak D_f\).

## Quantitative certificate

Each deficit is at least

\[
\frac{\tanh^4(2\beta)}
{4\cosh^2(6\beta)\,q_6^2}
\sum_i\mathbb E[
\mathbb E(\mathcal C_i^{ab}(\mathcal A\setminus i)\mid\text{past})
\mathbb E(\mathcal C_i^{cd}(\mathcal A^c\setminus i)\mid\text{past})],
\]

where \(q_6=[(1+\tanh2\beta)^6+(1-\tanh2\beta)^6]/2\). Each \(\mathcal C_i\) sums two separated source-to-neighbor FK connections in a free induced color graph. Four source coordinates remain independently summed; the right side contains no original bulk fourth cumulant.

The proof combines the allocation Doob martingale, conditional FKG, exact pivot addition, GKS, and the Edwards–Sokal four-mark partition. The conditional product is essential; replacing it by unconditional influences is false.

Four disjoint colored paths give a positive finite certificate. Its elementary finite-energy bound is exponential in path length and gives no nonzero critical-scale limit. The diagonal contact lower bound scales as \(a^{9-4\Delta_\sigma}\to0\); it is explicitly excluded as a macroscopic argument.

## Scope

Fixed smooth tests are retained exactly by reflection about physical \(x_1=1/2\) and meshes \(a_N=(2N+1)^{-1}\). The remaining estimate is collective two-color FK connection overlap at critical scale.

The twist and ordinary bulk have different rung fields. Allocation FKG does not justify substituting twist deficits or assuming deficit monotonicity. The separate [smooth bond-response bridge](../work/smooth-bulk-response.md) is linked as a complementary route.

Independent reviews passed the six-partition algebra, all signs and constants, reveal conditioning, star expansion, and general four-source connector bound. The actual-file review also passed; its path-corollary clarifications were adopted by excluding coincident source/connector labels and using deterministic half-graph boundary counts. The fixed-reflection mesh identity and volume limsup were checked independently. Primary Lebowitz and Gaussian-inequality sources were inspected. No bulk non-Gaussian limit is claimed.
