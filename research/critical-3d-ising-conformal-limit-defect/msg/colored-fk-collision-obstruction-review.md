# Independent review of the colored FK collision obstruction

Research date: 2026-10-08. This nonauthor review read the complete actual [source note](colored-fk-collision-obstruction.md), equations (1)–(15), including (7a). The reviewer did not suggest its independent-cluster collision mechanism. The result passes without a mathematical correction.

## Exact path calculation

The free zero-field Ising path has independent spin increments of mean \(t=\tanh\beta\). Multiplying increments from the two replicas gives the allocation chain with correlation \(t^2\). On an allocated monochromatic segment, free FK edges at Ising coupling \(2\beta\) are independent with opening probability \(2t/(1+t^2)\). Multiplying the monochromatic allocation probability by these opening probabilities gives \(\mathbb EA_{ab}^{\pm}=t^{|a-b|}/2\), including the stated normalization.

For \(x<y<z<w\), the ordinary four-spin moment cancels the uncrossed Wick term, and the two remaining products agree. This gives \(U_4=-2G(x,z)G(y,w)\) and the normalized deficit \(\delta_d=t^{2d}\), \(d=z-y\).

The source-conditioned cluster extension identity is exact because a path connection to a farther vertex contains every intermediate connection. Each needed extension tail is therefore \(t^r\). Independence is used only between the two separately sampled conditioned marginals. Splitting on the plus extension before it reaches the minus source interval gives \(J_d=t^d[1+d(1-t)]\). Every threshold used lies inside the finite path's two source intervals, so no infinite-chain limit or missing boundary term is involved. The two ratios in (7) and (7a), as well as the fixed-middle-vertex comparison, follow directly. The original jointly sampled colors remain disjoint; their law is never replaced inside an asserted switching identity.

## Independent source sum

The endpoint-pair laws in (8) each sum to one. Their factors of \(G/2\) from the colored connection event cancel against their respective normalizers. Independent summation consequently gives both formulas in (9), with no identified coordinates.

The ratio \(\delta_w/J_w\) is a weighted average of \(t^D/[1+(1-t)D]\), using nonnegative weights proportional to the collision integrand. Its monotonicity in \(D\) proves (10). The fixed smooth-profile specialization uses only ordered separated supports and \(d_{\min}\ge c/a\); it is explicitly a one-dimensional family. The point-source assertion about \(J_d^2\) is not silently extended to an arbitrary weighted \(J_w^2\).

## Redundant information

For any middle pivot \(v\), the total exponent in \(\prod_i G(x_i,v)\) is independent of \(v\). Expanding the four independent source sums proves (11), with factor \(-1/2\) relative to the fourth cumulant.

The allocation covariance in (12) has factor \(1/4\). Conditioning on a middle allocation bit separates the left and right Markov chains, including the cases where the pivot is an inner source endpoint. Since that bit has variance \(1/4\), the total-covariance identity gives exactly the factor \(4\) in (13). It accounts for the entire covariance at every such pivot. Thus summing unconditional pivot contributions repeats the same information; the conditional Doob identity is unaffected.

The overlap susceptibility in (14) follows by summing \(\tfrac14t^{2|u-v|}\). It is uniformly bounded in path length, while the specified influence-sum ratio is \(|B|/4\). Division by that susceptibility cannot give the rejected graph-uniform lower bound.

For pivots spaced by \(\ell\), the two geometric series in (15) bound the stated \(s_B\) and \(\eta_B\). The assumption \(t^{2\ell}\le(128N)^{-1}\) implies both strict numerical thresholds for every positive integer \(N\). The proposed distinct-profile star sum then equals \(N/2\) times the actual negative cumulant and fails for \(N>2\). This does not contradict the repeated-profile theorem, which retains additional source tuples and does not permit coefficientwise extraction of this term.

## Scope

The finite physical coupling and all weighted normalizations were reconstructed directly. No new literature assertion, numerical experiment, or critical three-dimensional conclusion was needed. The note rules out the stated graph-uniform independent-collision and unconditional additive-pivot substitutions. It leaves the original joint-color law, conditional reveal certificate, current switching identities, and estimates using additional three-dimensional geometry available.

## Canonical correspondence

The actual canonical [opposite-color cutset control note](../work/opposite-color-cutset-control.md) was read in full, and its obstruction section was compared against the complete source and this review. Equations (O1)–(O15), including (O7a), preserve the source equations (1)–(15) and (7a), their proofs, normalizations, and qualifications. The changes are equation-label prefixes, section levels, and relative links. This correspondence audit passes without a correction.

In particular, the canonical version keeps the distinction between the original disjoint joint colors and independent source-conditioned marginals; the complete finite-path extension calculation; both point-source collision ratios; all four independently summed endpoint laws; and the restriction of the smooth-profile example to the ordered one-dimensional path family. It does not extend (O7a) to an unproved weighted squared-collision statement.

The complete conditional separator calculation, bounded susceptibility obstruction, and sparse-pivot construction remain in (O11)–(O15). Their factors \(1/4\), \(4\), \(-1/8\), and \(N/2\), as well as both sparse-grid thresholds, agree with the audited source. The distinction from the valid repeated-profile theorem and the exact conditional Doob certificate is retained.

The shared introduction states that the positive result requires connected blocks compulsory for both source connections and that its explicit three-dimensional macroscopic certificate vanishes. It does not assert that a general collar has this property. The obstruction introduction and final scope retain the graph-uniform interpretation and do not claim a counterexample to three-dimensional critical non-Gaussianity. The shared footer links both complete sources and their separate reviews, describes the canonical file as preserving the proofs, and adds no mathematical claim.

The exact saved diff in [smooth-bulk-allocation.md](../work/smooth-bulk-allocation.md) adds one pointer paragraph. It states both the multiplicative cutset bound and the independent-collision/unconditional-pivot obstructions. It explicitly requires disjoint connected blocks compulsory for **both** source pairs, describes these as additional geometric conditions, and records the exponential area deterioration. It makes no automatic collar or critical-scale application.

The reviewer authored the positive cutset source, so the independent scope of this canonical audit is the obstruction section and the shared presentation just described. A separate nonauthor reviewer checks the positive section. No new mathematics, test, navigation change, or other repository edit was part of this correspondence review.
