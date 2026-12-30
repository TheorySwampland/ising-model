# Batch 109 — exact original source-averaged component deletion

Ising 3.3.2. Date: 2026-10-12 UTC. **Original target: OPEN.**

This batch adopts [ND](../work/source-averaged-component-deletion-loss.md) and its [complete independent review with actual continuation-author acceptance](../work/review-source-averaged-component-deletion-loss.md). It proves an exact comparison between the full variance lost upon deleting a single current's marked component and the already known mean loss for the component augmented by an independent vacuum current. The original pair prior is kept throughout. The result holds on arbitrary finite ferromagnetic graphs and passes to the actual critical nearest-neighbor free state on Z3 with every fixed nonnegative summable source.

## 1. The result, with its actual probability law

Let w >= 0 be nonzero, M_w = sum_x w_x sigma_x,

\[
 V=E M_w^2,\qquad K=3V^2-E M_w^4,\qquad
 \delta=K/(2V^2).
\]

Draw the ordered pair (a,b) with probability w_a w_b G(a,b)/V, sample its original current n, and independently sample one original vacuum current n0. Retain the root when a=b. Let C_nat be the root's odd-edge component, C_bare its positive-count component in n, and C_union its positive-count component in n+n0. For each component use the complete induced-hole loss

\[
 \Delta(C;w)=V-E_{H\setminus C}\left(\sum_{x\notin C}w_x\sigma_x\right)^2.
\]

This is the actual free hole with the original remaining couplings. It includes the loss of source sites and the change in correlations between surviving sites. Writing B_rho = E Delta(C_rho;w), the theorem is

\[
 \boxed{ B_\rho=\frac{K+R_\rho}{3V}\quad(\rho=\mathrm{nat,bare}),\qquad
 \frac23\delta V\le B_{\mathrm{nat}}\le B_{\mathrm{bare}}
 \le B_{\mathrm{union}}=\delta V. }
\]

The nonnegative remainder R_rho is E M_w^4 times the probability that all four marked occurrences lie in one component of a single current sampled with the original four-mark prior. That prior is proportional to the product of four w coefficients times their true four-spin correlation. It is a different experiment from the pair-plus-vacuum experiment. Repeated physical sites remain marked occurrences even when source parity cancels. The exact range is 0 <= R_nat <= R_bare <= K/2.

The union equality B_union = K/(2V) is the earlier EFNR23/NW19 identity, explicitly credited in ND. The coefficient two thirds also occurred in P32's earlier direct native-pair intersection theorem. The new quantity here is the single component's full induced-hole variance mean, with its exact single-four-current remainder; the old coefficient is not claimed as new.

## 2. Why the full deletion loss admits this identity

On the event that the marked component is exactly C, its probability factors into a connected inside current and a vacuum current on H\C. The cut counts are zero for positive support, and the cut parity edges are absent for odd support. Each representation uses its own exterior partition. Multiplying by the actual hole variance cancels that same exterior vacuum partition.

The remaining inside pair current and outside variance-pair current join into one four-source current. Its marked components have an even number of occurrences each. They therefore contain either all four occurrences or two plus two. Exactly one of the three formal pairings matches a two-plus-two component partition. Summing against the same four source coefficients makes the three pairing masses equal and gives

\[
 3V E V_{H\setminus C_\rho}(w)=E M_w^4-R_\rho.
\]

Subtraction proves the displayed mean identity. The coupled inclusions C_nat subset C_bare subset C_union and entrywise ferromagnetic domain comparison give the ordered losses. No positive-semidefinite order for the deletion matrix, fixed-endpoint three-pair symmetry or projection lower certificate is used.

## 3. Critical complete components, actual holes, and full sources

The infinite-volume argument first derives each finite integer-count atom from the local spin law. A finite parity-path toggle gives a positive lower source normalizer and a summable factorial count majorant. Local current convergence therefore retains all positive even counts and gives finite-edge total variation.

For a fixed pair, P331's actual positive sourced-plus-vacuum reflected screen is applied on common even tori, with every companion fixed plane retained. At fixed marks its exit bound tends to zero using the adopted critical decay. Repeated marks give the corresponding double-vacuum bound. The separate four-source remainder needs an additional proof: a finite path set carrying its source parity changes no count law outside that set, with an explicit finite source-dependent density cost. Opening those finitely many path edges bounds escape by a finite sum of double-vacuum escapes. This pays complete-component finiteness for the four-source law as well.

Finite component atoms are cylinder events, and their limiting countable law has mass one on finite records. This upgrades the local convergence to total variation of complete component records. For every fixed finite hole, GKS exhaustion defines the actual free hole covariance. Nonnegative summable source coefficients dominate the remaining pair sums; a finite high-mass set of component records then passes the full loss expectation.

The exact source-cutoff probabilities are V(w1_S)/V(w) and E M_(w1_S)^4 / E M_w^4 under their respective priors. They restore a full nonnegative summable source, including every fixed full Gaussian. The same proof at each fixed subcritical beta uses finite susceptibility for the pair-union component and the same separate four-source toggle. The limit order is fixed source first, then evaluation at varying scales. No source-uniform path constant or simultaneous thermal positive-component hole-loss rate is asserted.

## 4. What the mean bridge settles and what remains

For the original same-profile pair law, a positive scale-uniform mean native loss is equivalent, up to the displayed constants, to a positive Binder deficit. Likewise delta tending to zero is equivalent to each normalized component mean tending to zero; Markov then gives convergence of the loss to zero in that same probability law. The theorem pays this precise conversion without supplying either positive lower premise.

The preserved [tree comparison](../input/fixed-pair-tree-deletion-comparison-formation.md) explains why the endpoint condition matters. A fixed-coupling finite nearest-neighbor comb and a sparse nonnegative profile with unit weights at both endpoints have an unbounded fixed-pair union/bare loss ratio. That selected pair has a very small mass in the actual source mixture, so it does not contradict the theorem. The same record proves a positive comparison for exact Gaussian profiles on its restricted tree family; neither finite calculation decides the full critical Gaussian lattice law.

For the actual root-susceptibility row, ND retains the density

\[
 p=\mathbf1_{\{a=0\}}\frac{V}{\chi(\beta)w_0w_b}.
\]

The endpoint factor 1/w_b is unbounded for the full Gaussian. With r=Delta/C_* and the actual rooted inverse row J, Holder gives the lower estimate

\[
 J\ge\lambda_*^{-1}\sqrt{\frac{2C_*w_0}{K}}
       \left(\sum_y w_y^{1/3}G_\beta(0,y)\right)^{3/2}.
\]

This calculation is lower-directed and follows from the old union mean. It does not supply the missing inverse-loss upper estimate or transfer the same-profile theorem unchanged to a rooted susceptibility law. A positive critical Binder floor, fixed normalization exponent and amplitude, full scaling-law uniqueness and the complete non-Gaussian OS/Mobius/SCT hierarchy remain open.

## 5. Review, bounded provenance, and publication boundary

geometry_bridge and even_source_review/bare_union_obstruction formed the finite factorization convergently; the latter preserved the [complete formation proof](../input/component-deletion-factorization-formation.md). deletion_author wrote the complete continuation manuscript and source/critical/inverse-row arguments. Root participated in formation. A separate deletion_independent_review then checked the entire frozen manuscript and its direct sources and returned PASS with no required correction. The continuation author read and accepted that full report. Root subsequently read the full main, independent report, acceptance and both supporting formation records. The canonical review preserves the original independent report and acceptance verbatim and an exact reversible editorial map.

Verification was analytic. Artifact hashes, source retrievals and exact text reversal bind the proofs and reviews; no simulation, graph search, count truncation or formal theorem checker was used. The cited deeper critical uniqueness, reflection and infrared/sliding inputs retain their disclosed adoption scope.

[Batch108](https://github.com/TheorySwampland/ising-model/commit/9f6c133f041bc4d9560aed6e8f6f53a9d59c2bd9) was published and its complete EN/PC proofs and review read back at that actual commit. This batch writes only the existing Ising 3.3.2 directory. Peer units and shared repository files remain read-only. The present report accompanies its candidate tree; publication is claimed in chat only after the actual non-forced ref update and exact published-body readback.
