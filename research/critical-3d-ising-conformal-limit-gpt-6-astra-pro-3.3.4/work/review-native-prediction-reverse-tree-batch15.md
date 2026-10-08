# Independent review of the sharp tree reverse prediction bound

2026-10-08 UTC. Reviewer: boundary15. Author: native15. **PASS for RT1--RT18 at the corrected v2 identity below.** The entire 182-LF author v1 was read and each mathematical step was independently reconstructed. The entire v2 was then read and its sole sentence replacement was verified against the exact frozen v1. One necessary terminal-connectivity clarification was requested by this reviewer and made by the author; no displayed formula or other text changed. This review also gives a narrowly delimited approval of the same clarification in TC v2 to v3. It does not replace fusion15's complete review of TC v2.

Reviewed [RT author](native-prediction-reverse-tree-batch15.md), v2: **13,605 UTF-8 bytes / 182 LF; SHA-256 d6c41599d0b57e64470261a6bcd54c0a810517620374d19f27904374a3c601b1; Git blob 89a8e019e8df056f0010b063d4f0e2edad2b0efb.** The original v1 is preserved as 13,602 bytes / 182 LF; SHA-256 b7dd2a76d051463eaa6bc38b921f10e93fee3e71846cb15c0d85f179491efdc4; Git blob f38dad09157893d5fa024ac3d4d0debabe160155. The scratch source ledger is `boundary15-tree-review-sources.json`.

## 1. Outcome, roles and exact finite law

The accepted result is the graph-uniform comparison

\[
 q_t(B)\le p_t(B)\le2q_t(B)
 \tag{RRT1}
\]

on every finite forest with finite nonnegative Ising couplings, zero field and free boundary. Here p is the hitting probability in the positive union support of two independent original integer vacuum currents. The quantity q is the squared norm of the optimal linear spin predictor from the finite nonempty set B. It is not a resampled cluster probability or a conditional source law. The same estimate holds for trees of passive two-terminal cells with all marked root and observation sites at their junctions. A separate observed-separator argument establishes it on every graph admitting the specified separator of at most two observed sites, including a simple cycle with any nonempty observed set.

The author derived the recursions and their proof after root asked whether a reverse bound or a tree-capacity direction could help. This reviewer supplied neither the question to native15 nor a derivation, proof draft or proposed constant before the freeze. The reviewer earlier authored the separate PC/PR plane-channel work and, after the TC and RT derivations, read the late peer TR work and wrote its separate intake. That intake supplies useful corroborating cell context; it was not an input supplied by this reviewer to native15's RT proof. Root's authorship of TC and complete review of FH, and fusion15's complete review of TC, retain their separate roles.

Finite spin atom probabilities are strictly positive. Therefore every Gram matrix for distinct retained observed spins is positive definite: a nonzero linear combination of those spins cannot vanish on all spin configurations. The projection energy satisfies 0 at most q at most 1. This supplies every inverse and the strict inequality needed in the recursion, including zero edge couplings. Observed vertices in other connected components may be discarded from the root's projection because the zero-field component marginals are independent.

## 2. The two exact recursions require no equal-branch assumption

The pruning reduction was checked for both observables. A current path from the root toward a descendant observed site must first hit its nearest observed ancestor. For the spin projection, let a be that ancestor and j an observed descendant. The conditional mean of sigma_j given the root side of the tree is G(a,j) sigma_a. Thus the residual sigma_j minus G(a,j) sigma_a is orthogonal to sigma_t, sigma_a and every observed spin outside the subtree below a. Residuals within that subtree may correlate with each other; their whole span remains orthogonal to the retained minimal observations and to the root. They add no root prediction. This justifies pruning all observed descendants without assuming independent residuals within each pruned subtree.

For an unobserved root, the remaining observed set is an antichain. On a tree each sourceless edge-parity configuration is empty. Each single current consequently factors into independent even counts on the edges. For an edge of coupling J, the probability that both even counts vanish is cosh(J) to the power minus two. Its double-current support is therefore open with probability tanh(J) squared. These events are independent across edges. This proves RT3 from the actual current law, including closed zero-coupling edges.

The spin recursion is also exact. Attaching a zero-field tree through one child does not change the standalone child-subtree marginal: summing the external tree produces a constant independent of that child's spin. If G_i is the observation Gram matrix in branch i, u_i the covariance with its child, and v_i=tau_i u_i, then

\[
 v_i^{\mathsf T}G_i^{-1}v_i=\tau_i^2q_i=:r_i<1.
 \tag{RRT2}
\]

The strict upper bound follows from q_i at most one and the finite coupling tau_i less than one. Conditional independence of distinct branches given sigma_t, together with their odd conditional means v_i sigma_t, gives exactly the block matrix in RT6. Its diagonal blocks G_i-v_i v_i transpose are positive definite. Applying the finite rank-one inverse identity first within each block and then to the global rank-one update gives

\[
 v^{\mathsf T}D^{-1}v=\sum_i\frac{r_i}{1-r_i}=:S,
 \qquad q=\frac{S}{1+S}.
 \tag{RRT3}
\]

No branch covariance was replaced by a scalar mean-field approximation. Different depths, couplings, numbers of observations and child Gram matrices are all retained. Empty branches contribute zero. An observed child supplies p_i=q_i=1; the separate observed-root convention p=q=1 is legitimate when it occurs as a recursive boundary case.

## 3. The factor-two induction and its sharpness

For the lower comparison, p_i at least q_i implies p at least one minus the product of 1-r_i. Writing u_i=r_i/(1-r_i), the inequality product_i(1+u_i) at least 1+sum_i u_i proves p at least S/(1+S). This independently reconstructs the tree lower bound without relying on an unproved converse to HP.

For the upper comparison, S at least one makes 2q at least one. If S is smaller than one, every u_i is smaller than one and every r_i is smaller than one half. The branch inequality tau_i squared p_i at most 2r_i then gives RT7 with nonnegative factors. For two nonnegative variables of sum less than one,

\[
 \frac{1-u}{1+u}\frac{1-v}{1+v}
 =\frac{1-w}{1+w},\qquad
 w=\frac{u+v}{1+uv}\le u+v.
 \tag{RRT4}
\]

The map (1-z)/(1+z) decreases. Combining variables successively keeps every partial sum below one, proving RT8 for any finite number of unequal branches. It follows that p is at most 1-(1-S)/(1+S)=2q. The argument includes zero branches and S=0. In particular it has no degree-dependent prefactor, depth accumulation or assumption that the individual r_i are equal.

The sharpness family also checks exactly. For the b-ary tree with tau squared equal to 1/b, the Gram recursion is

\[
 q_{n+1}=\frac{q_n}{1+(b-1)q_n/b},
 \qquad \frac1{q_n}=1+\frac{b-1}{b}n.
 \tag{RRT5}
\]

The corresponding current recursion decreases strictly from one to zero. Taylor expansion gives the quadratic coefficient (b-1)/(2b), with the sign and factor two stated in RT13. Taking reciprocal increments and then Cesaro averages proves n p_n tends to 2b/(b-1), while n q_n tends to b/(b-1). Thus p_n/q_n tends to two. All graphs in this sequence are finite, have maximum degree at most b+1 and the same finite positive coupling arctanh(1/sqrt(b)). No infinite-tree limiting law is needed for the finite-family sharpness assertion.

This is the critical branching parameter of the vacuum-support percolation for these trees. It identifies neither the cubic Ising critical coupling nor a three-dimensional scaling amplitude.

## 4. Cell reduction, actual deletions and the requested correction

For a finite two-terminal zero-field cell, integrating its interiors gives a strictly positive factor depending only on the product of the two terminal spins. The effective edge tangent is the terminal covariance rho, with 0 at most rho less than one. Multiplication of these factors on a quotient tree preserves the entire junction spin marginal and hence q for observations at junctions.

The separate current argument is essential. Every interior vertex has even degree in a global vacuum current. Within each cell its two terminal parities are therefore equal. The cells carrying odd terminal parity would form an even subgraph of the quotient tree, so there are none. Conversely, arbitrary cellwise vacuum currents concatenate to a global vacuum current. Factorial weights prove independence of the cell restrictions, separately for the two original colors. Singleton switching within each cell then gives terminal connection probability rho squared. Independent cell-connection events on the unique quotient paths preserve p as well as q. Loops wholly inside a cell cause no difficulty.

The quotient-tree hypothesis is used at the parity step. On a cyclic quotient, nonempty even cell-boundary sectors can occur. They cannot be replaced by independent rho-squared bonds. The late [TR intake](../input/batch-15-cell-trace-intake.md) records the more general exact two-color parity-and-support trace on arbitrary quotient graphs; that broader trace does not remove the branching hypothesis from RT3--RT8.

For deterministic vertex deletions, first retain the actual surviving junctions and each actual surviving cell graph. A cell with two surviving terminals remains a two-terminal cell with its recomputed covariance; it may split internally. Pieces meeting only one surviving junction give spin-flip-invariant constants when their interiors are integrated, and pieces meeting none give scalar constants. The physical surviving junction is retained, including an isolated target. These reductions preserve the junction current partition as well as the spin marginal. No new coupling is imported from the undamaged graph.

There was one necessary correction in RT v1. Its sentence said that a damaged cell being disconnected implied zero terminal correlation and zero terminal connection probability. Whole-graph disconnectedness is insufficient. For example, a positive-coupling edge joining the two terminals can survive together with an isolated interior vertex; the terminal covariance remains tanh(J), and their double-vacuum connection probability remains tanh(J) squared. The relevant condition is that the two terminals lie in different components. At the reviewer's request, native15 replaced the sentence with:

> If damage disconnects its two surviving terminals, their correlation and connection probability are zero.

This is correct: the spin components are independent at zero field, and no support path can join distinct deterministic components. The exact v1-to-v2 byte replacement has been independently checked, as has equality of the canonical v2 with its frozen snapshot. Every other byte, all RT1--RT18 displays and all proofs are unchanged. This correction repairs the inference stated in that sentence; it leaves the main cell reduction and all conclusions valid.

For a complete-component deletion starting from a junction, a still stronger fact holds. If both terminals of a cell survive, no vertex of that cell could have belonged to the deleted component, since its first entrance would pass through a deleted terminal. Hence such a cell is entirely unchanged by that particular deletion. When a terminal is deleted, the remnants have at most one surviving junction. This explains why the exact clearing step is compatible with the general deterministic-deletion statement. Complete components include both zero crossing counts; revealing a partial trace without that boundary information would not supply the same fresh vacuum law.

### Limited TC v2-to-v3 approval

The same issue appeared in the previously frozen [TC author](two-terminal-cell-vacuum-loss-batch15.md) v2 as the sentence `A disconnected cell has u_e=0.` Root replaced only that sentence by `If the two retained terminals are disconnected, u_e=0.` The exact v2-to-v3 byte comparison and equality with both saved snapshots were independently checked. The current TC v3 is **15,562 bytes / 156 LF; SHA-256 44fe911f84460d1a3a58d4b4f2e50f6c0d80cab5a53d0d7dd0b19b9cec43ce42; Git blob bce53796e10d747594c1498ff013dc2577227b35.** Its v2 was 15,538 bytes / 156 LF; SHA-256 c9a0e0aabc317fdbdd31081d191263d0990fdafea8d24d338b9e1d0b73a1de92; Git blob bdb1fdde41286bbc1d34773984cb91d9ef5df507.

TC explicitly allows components inside a cell containing neither terminal, so this clarification is materially needed at the literal wording level. The new condition is valid for TC5 and its subsequent reduction. **The v3 clarification is approved; the complete TC v2 audit remains fusion15's [review](review-two-terminal-cell-vacuum-loss-batch15.md).** Its corresponding discussion of a disconnected cell must be read with terminal-disconnectedness as the condition. That original review remains unchanged at SHA-256 40c778689cedc8eb07330c23fd594523498e55b3f08a7b9a9a659b526a9a723f. This supplement does not relabel the original reviewer or silently rebind that review to a different author identity. The late intake v1 also retains its explicit original TC v2 binding.

## 5. The first-hit lower mean is valid and sharp within the class

The [FH author](native-first-hit-prediction-cost-batch15.md) was refreshed through line 230, including all definitions and finite interfaces used here; the complete 86-LF [root FH review](review-native-first-hit-prediction-cost-batch15.md) was also read. At a reached step, the actual residual domain is the original graph minus previously revealed failed complete components. The whole target set B remains because failure means that the removed component avoids B. The next seed, p_i and q_i are measurable before reading its component. The exact complement factorization leaves original independent double-vacuum currents on that domain.

Induced subgraphs of a forest are forests. A tree of cells remains in the reduced class after the actual deletions when every original port is a junction. Applying the accepted comparison to each reached domain therefore gives

\[
 \frac12\sum_{i\text{ reached}}p_i
 \le\sum_{i\text{ reached}}q_i
 \le\sum_{i\text{ reached}}p_i.
 \tag{RRT6}
\]

The first-success indicators are disjoint, and their conditional means at the reached trials are p_i. Thus the expectation of the stopped sum of p_i is exactly h_H(A,B). Taking expectations proves RT16 with its stated constants. No replacement of the actual residual covariance by the original covariance is used. The cost itself can exceed one; the argument bounds its mean by h and retains the already proved factorial upper moments. It does not require the cost to be a function of the initial stopping record alone.

The factor one half in RT16 is sharp as an immediate additional consequence of the already checked RT14 family. Choose A to be its singleton root and B to be its leaves. The first-hit experiment has exactly one reached step, so L=q_n and h=p_n. Consequently L/h tends to one half. This is a review-time corollary of the frozen theorem; it was not supplied to the author as an ingredient of the proof.

For the original NS law on a finite forest, deleting its queried edges still leaves a forest, and the residual physical ports are ordinary vertices. On the already-joined branch the cost and conditional hit probability both equal one, which is compatible with the lower factor one half. On every unjoined record, RT16 applies to that record's actual remainder. Averaging under the original source law gives RT17, since the original mean of the conditional bridge probability is delta_w. There is no extra collision conditioning, denominator or favorable-record reweighting.

For a general original graph, the statement is restricted to records satisfying the actual graph and junction conditions. No positive probability for that record class has been established. This restriction cannot be bypassed by pruning cross-connections: no monotonicity of the ratio p/q under such changes has been proved.

The absence of a uniform positive Binder amplitude in the entire finite-forest class can be made literal. On an edgeless forest with m unit source weights, the m spins are independent, V=m and the fourth cumulant is -2m. Thus delta_w=1/m. The family has the accepted cost comparison while its normalized bridge probability tends to zero. This clarifies the author's scope warning without imposing any behavior on the original fixed cubic critical model.

## 6. The observed small-separator and cycle branch is valid

Assume S is contained in B, has at most two elements and separates the root from B minus S. Every support path from t to B first hits S, so p_t(B)=p_t(S). The finite Ising spatial Markov property gives the equality of conditional predictors stated by the author. Global spin flip makes the predictor an odd function of the spins in S. On one or two spins, every odd function is linear; the only possible nonconstant odd monomials are the individual spins. Hence the exact conditional predictor belongs to the linear span over S, and the linear projection from all of B is unchanged.

For two distinct observed separator sites, the finite Gram matrix has off-diagonal entry c in [0,1). The exact inverse gives the expression in RT18. Its lower comparison follows directly from

\[
 \frac{a^2+b^2-2cab}{1-c^2}
 -\frac{a^2+b^2}{1+c}
 =\frac{c(a-b)^2}{1-c^2}\ge0.
 \tag{RRT7}
\]

Singleton switching and the union bound give p_t(S) at most a squared plus b squared, hence p_t(B) at most (1+c)q_t(B) at most 2q_t(B). A singleton S gives exact equality p=q. An empty S means the root component is disjoint from B, giving p=q=0. The general lower bound is the adopted finite HP bound; the reverse part here needs only finite Markov, symmetry, Gram algebra and singleton switching.

In a simple cycle, traverse each arc from the unobserved root to its first observed vertex. The resulting one or two vertices form the required observed separator. This covers unequal positive or zero couplings and arbitrary nonempty B. The requirement that S lie in B is essential for the projection equality: conditioning on an unobserved graph separator would define another prediction problem. The argument makes no assertion for every graph of small treewidth or every cyclic quotient.

## 7. Source depth, validation and remaining research gap

The complete RT v1 and v2 were read and RT1--RT18 were reconstructed analytically, including all degenerate finite cases needed above. The v2-only revision and TC v3-only revision were verified by exact byte substitution, not by a text-diff summary alone. No numerical test or floating-point simulation is used as evidence for either theorem.

Fresh FH reading for this review was lines 1--230 of its 309-LF canonical at SHA-256 18010da37662466f1f0bb63762fb6434063017f3f79c87dde930c53de8318151, plus its entire 86-LF root review at SHA-256 cc429da01d47a962588eee1b8b0271dfd77cb3799dbdb46dfde0d5f9cd459106. This review uses the finite FH1--FH11 and NS interface FH17--FH19. It does not claim a new full audit of FH's later refinements or its primary-source limiting ancestry. HP and NS remain explicitly adopted upstream results where named; their whole manuscripts were not freshly read for this RT review. The tree lower bound and the new reverse comparisons were proved independently here from the author text.

The complete TC v2 and its complete fusion15 review were read in the preceding late TR intake, and their identities are preserved there. The current TC v3 was checked as the sole exact sentence revision; Section 2 and the relevant deletion argument were refreshed. The peer TR author and its complete review had been read in full at fixed commit `def3e59209a2b214d30e7fe92f1e980481352aa0`, blobs `abd75794581275475c4b39fe74952b3bd88520b4` and `49cf045dcd07810cf5a6ee9d656f406f0ed1011f`, respectively. The intake records that fixed-source proof reconstruction and its bounded adoption of older coefficient certificates. Neither those coefficient arrays nor their generators were newly replayed in this review. The scratch ledger records these exact source identities and each actual reading range.

The result closes the reverse prediction comparison for the stated finite architecture and makes the first-hit mean comparable to its bridge probability there, with sharp constants. The unrestricted finite-graph reverse question, a positive original critical mean, control of the true NS remainder geometry, a uniform nonzero fourth amplitude, the prescribed pure-power full scaling limit and complete conformal covariance remain open. No extra continuum subsequence, changed source law or vanishing-width plane surrogate enters this finite result.
