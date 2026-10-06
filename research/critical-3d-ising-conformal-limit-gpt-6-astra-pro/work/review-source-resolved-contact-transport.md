# Self-review: source-resolved transport

Ising 3.3.1. Research date: 2026-10-07. Baseline `ddff5bbf64b1068af6b1abfe727342a64bf02927`. This is self-review of the complete manuscript with separately implemented finite spin/current and primal/dual computations. It is not independent-agent, external-referee or proof-assistant certification.

## Source conditioning and fixed-channel factorization

The decisive change from the prior certificate is that the two source-pair labels are sampled independently with the original G-weighted probabilities, and each cluster marginal CONDITIONAL ON BOTH labels remains its original fixed-pair sourced-plus-vacuum law. Marking an averaged component without imposing those conditional laws is not sufficient. No observation-dependent change to the source distribution occurs.

Complete-component factorization gives the fixed-pair coefficient B_ab(S), which vanishes unless both marks lie in S. It is positive and includes every integer count, not an alternating approximation. The switched pair's marginals are Q_ab(S) G_(H minus S)(c,d)/G_H(c,d) and the reversed counterpart, not source-averaged variance ratios. On deleting a repeated mark, the numerator is zero even though its parity set would cancel. GKS supplies marginal domination only for the actual free induced graph. The mass 1-p is the fixed-channel switching identity. The residual completion has exact conditional marginals and contact at most p; it is not a new physical-current coupling.

All normalized channels require G_ab G_cd>0. Zero channels carry no source mass. Their symmetric-minorant contribution is zero; finite independent-component factorization makes D4 zero in these cases. The p=0 and p=1 branches are handled without a singular expression.

## Transport dual, source contraction and pairing

The rectangular Hall formula uses a left family and its DISJOINTNESS neighborhood in a potentially different right support. It does not inherit the prior same-law reduction to an intersecting left family. Feasible middle arcs have capacity two, above total possible flow. A maximum real flow exists; its residual-cut proof does not assert termination of an irrational augmenting algorithm. The exact checker uses rational augmenting paths and separately verifies flow, cut and completed-coupling marginals.

For the source-star bound, Q_ab contains its mark a with probability one, and Q_cd visits a with probability G_ca G_ad/G_cd. Source contraction cancels the correct denominator and produces sum_a w_a F_a^3/V^2. This gives an all-graph domination, not a finite nonviolation. It needs no GHS or DSS premise.

For pairing optimization, each product 2G_ab G_cd c_ab|cd is separately bounded by the SAME symmetric D4. Taking the maximum before the original four-label contraction is therefore valid. Merely choosing a different channel but keeping its old probability denominator would be invalid. Both resolved functionals are homogeneous quartic numerators divided by the actual source variance squared; their coefficients use full fixed-pair cluster distributions, not only the two-point matrix.

## Exactness and its limitation

Every repeated-label channel is exact: either the pairs share a compulsory mark, or the aa|bc event has its entire physical probability equal to the other cluster's visit to a. Forests have compulsory source paths and a unique connector; hitting its endpoint on the other compulsory path gives exactly product tanh(K_e)^2. Off-connector branches cannot bypass it. These are analytic arguments, not extrapolations from the seven fixtures.

Planar disk-boundary exactness concerns the PAIRING-OPTIMIZED minorant. Alternating source paths must intersect, and the current identity fixes D4. The square explicitly has a strict gap without that optimization. Four arbitrary interior planar vertices are excluded. Three-dimensional projection does not preserve certified intersection.

K4 is an essential negative control. Only the complementary endpoint pairs can avoid each other in their fixed-source supports; this computes its transport optimum without relying on a flow solver. Exact high-temperature enumeration supplies z,h,z4, and the all-t gap factors into a positive expression. The source-averaged gap contains exactly 24 distinct-label terms. The weak-coupling ratio one half concerns that channel, not the common-source observable whose repeated labels still contribute. No subdivision preserving the augmented contact law is asserted.

## Observation and source-uniform stability

A certified observation may lose actual contacts but cannot invent them. Approximate-law bounds require admissibility on the full observation alphabet, not only observed states. The one-marginal Lipschitz constant is one for the zero-one cost. Fixed source weights cost 2 sum lambda e; approximating those weights requires additional control.

The joint marked-law argument supplies that control without conditioning on rare labels. In the unnormalized Hall formula each test is bounded in absolute value by the other label's mass. Summing the absolute differences gives an L1 channel-array bound; changing both joint laws costs 4 times probability TV. Summing the three pairing permutations costs at most another factor three. Zero-mass labels are allowed. No asserted optimality of 4 or 12 enters.

For actual free deletion, every internal complete marked record is one-sided dominated by the smaller graph record. Summing gives TV equal to escape with both endpoint normalizers correct. The imported critical localization is specifically the FULL augmented component in the mixed-buffer manuscript, not merely its native odd subcomponent. Its finite reflected screen and full-current cylinder passage were reread. The reflected boundary measure is squared; the relevant ratio inequality is averaged, not pointwise for signed boundary fields. Six screens lie on one common torus, uniqueness identifies the spin limits, and first escape is a finite-edge event. The original variance lower bound and sliding infrared bound give the stated uniform error. No plus-arm rate or critical exponent is imported.

The new Lipschitz theorem therefore transfers the source-resolved optimizer to a genuine finite free buffer with errors 4rho or 12rho. A positive critical certificate ABOVE that error is still missing. Taking finite spin moments in outer free boxes proves the stated lower implication without postulating convergence of optimizers or infinite-current total variation. The order is fixed source scale, outer limit, then any source-scale assertion. The constants in the inherited buffer theorem remain symbolic and unoptimized.

## Executed evidence and maintenance

The original current oracle is hash-checked before import and remains unchanged. Direct spins on every induced subset independently verify current correlations and both switched marginals. All fixed-channel transport values are obtained from raw two-current component laws rather than from p or D4. The checker verifies 426 feasible channels, 387 repeated-label channels, 817 disjoint-subcoupling entries, 32 distinct-law abstract Hall problems and three source-preserving hidden-vertex deletions. It checks the all-source hierarchy and all ordered quadruple minorants, and includes a disappearing source channel. Full K4 source polynomials are checked by integer subset enumeration and coefficient identities, not numerical interpolation.

Exploratory code initially used only normalized per-channel stability. The final joint-law proof and checker retain changing pair masses and hence need no inverse rare-source factors. No failed equality is suppressed: K4 strictness, the square's pairing improvement and independent-spin mixing loss are retained. Verification counts concern these finite experiments, not the critical continuum limit. The general topology and buffer statements rest on complete proofs and their stated dependencies.

Only five new Ising 3.3.1 files are intended for this batch. Other research units, inherited checkers and repository instructions are read-only. Ordinary Git transport failed DNS. Full-checkout consistency and central generated views are unrun, not replaced by a partial inventory or a weakened check. The distinct previously blocked batch is not retried. Actual publication and byte-level verification are recorded separately after execution.
