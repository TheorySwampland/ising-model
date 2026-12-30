# Batch 116 — arbitrary-probe unicycles and full-source scalar deletion on two-cycle blocks

**Ising 3.3.2. 2026-10-12 UTC. Original non-Gaussian conformal scaling-limit target: OPEN.**

The [TB manuscript](../work/two-boundary-projection-unicycle-recursion-and-bicyclic-block-laplace.md) extends the all-source structural result from cactus graphs to graphs whose blocks have at most two independent cycles, including theta blocks. Its [complete independent review and actual author acceptance](../work/review-two-boundary-projection-unicycle-recursion-and-bicyclic-block-laplace.md) bind the unchanged author-v1. The original complete cubic lattice is outside this graph class.

The [batch115 predecessor](https://github.com/TheorySwampland/ising-model/commit/dc96f78b912d789ca0bd6eb0dd76b600eaa92e7e) is published on main. Root completed exact full-byte readback of all thirteen new files at 2026-10-12 15:59:35 UTC. Its FS and CR results and preserved formation objects supply the stated predecessor context; their reviews do not become additional votes on TB.

## 1. Two distinct raw properties

In a finite free zero-field ferromagnet with finite nonnegative couplings, write

\[
G(A)=E\sigma_A,\qquad
D_{ab}(A)=\operatorname{Cov}(\sigma_A,\sigma_a\sigma_b).
\]

The comparison uses the actual raw remaining moment:

\[
D_{ab}(A)\le
\sum_{\{i,j\}\subset A}D_{ab}(i,j)G(A\setminus\{i,j\}).
\]

Here A is any even set of distinct physical vertices, and each unordered source pair occurs once. Repeated probe endpoints give zero covariance, and allowed zero couplings are included.

| Scope proved in TB | Probe scope | Consequence |
| --- | --- | --- |
| A specified source and probe on any finite graph, with at most two source boundary vertices for every complementary component containing a probe | The specified physical pair | A source-specific sufficient condition |
| Finite trees and unicycles, with arbitrary attached finite trees | Every physical pair, including an absent edge | Strong property S for every source cardinality |
| Finite connected graphs with cycle rank at most two | Every allowed interaction edge | Edge property P |
| Finite graphs whose blocks each have cycle rank at most two | Every allowed interaction edge | P and the complete positive-source scalar hole bound |
| Countable locally finite graphs whose finite induced subgraphs lie in that class | Fixed couplings, fixed nonnegative summable source and fixed hole | The scalar bound in the actual full and hole free states |

The theta conclusion is an edge statement. An arbitrary-pair theorem on a general theta remains outside TB.

## 2. The mechanism that enlarges the graph class

Condition on all actual source spins. If the probe-pair conditional expectation is a constant plus pair monomials with nonnegative coefficients, each coefficient can be paid by its own diagonal pair variance. Original full-graph GKS makes the other pair covariances nonnegative. This proves the raw comparison. A complementary component with at most two boundary source vertices has exactly that projection: a one-spin conditional mean is a nonnegative linear combination of its boundary spins, and a two-spin conditional product has a nonnegative pair coefficient. The auxiliary boundary marginal is kept distinct from the full graph's marginal. This proves the cycle base for arbitrary probes.

A tree attachment needs an additional argument. A new leaf has the exact representation sigma_leaf=eta sigma_v with eta independent of the old spins and E eta=q. When the leaf occurs both in the source and the probe, the raw covariance splits into a q^2 part paid by the old strong inequality and a 1-q^2 part paid by the pointed raw Gaussian inequality. All source/attachment/probe collisions and q=0 are included without division by a source moment or coupling. Repeated leaf attachment gives S on every tree and unicycle.

Removing a nonbridge edge from a graph of cycle rank at most two leaves a tree or unicycle. The new arbitrary-pair result applies to the removed edge's endpoints. Restoring that edge multiplies every differentiated source correlation by the same positive factor, and GKS increases each remaining moment. Bridges have a separate proof on arbitrary components using two pointed inequalities. Thus P holds on each two-cycle block. Actual-source lifts at articulation vertices extend it to the entire stated block class, without treating a two-vertex separator as an articulation.

## 3. The original full-source scalar normalization

For an arbitrary nonnegative finite source f, deterministic hole C and true induced free complement D=H\setminus C, put

\[
X_f=\sum_i f_i\sigma_i,\qquad
L_H(tf)=E_H e^{tX_f},\qquad V_H(f)=E_HX_f^2,\qquad
\Delta=V_H(f)-V_D(f_D).
\]

With the complete original source and its literal restriction,

\[
0\le\log L_H(tf)-\log L_D(tf_D)
\le\frac{t^2}{2}\Delta,
\qquad t\in\mathbb R.
\]

The exact activity expansion sums every even physical source subset. The edge recursion regroups it into pair derivatives times a nonnegative sub-sum of that same full activity, retaining the complete denominator. A separate nonnegative-field GHS step removes source coefficients after all edges incident to the hole have been cut. The resulting state is exactly the induced free-hole state. Spin flip gives all real scalar amplitudes.

For a fixed nonnegative ell-one source on the stated countable graph class, local free-state convergence and deterministic source tails pass both variances and Laplace transforms to the limit. The hole may be infinite. This step changes neither the graph class nor the source normalization, and supplies no uniform rate as the temperature or source width changes.

In particular,

\[
e^{-t^2\Delta}\le \left(\frac{L_D(tf_D)}{L_H(tf)}\right)^2\le1.
\]

This is a lower bound on the squared Laplace ratio. The original susceptibility-row small-loss distribution and inverse-loss upper estimate are still unpaid.

## 4. A concrete boundary of the projection method

TB also reconstructs the [QP formation example](../input/two-boundary-formation/three-boundary-positive-quadratic-projection-obstruction.md). It is a six-vertex induced nearest-neighbor cubic tree with four source vertices. One complementary component meets three sources. For every finite positive coupling beta, the conditional probe-pair function has the strictly negative physical pair coefficient

\[
c_{xy}=-\frac{\sinh(2h)\sinh^2(2\beta)}
{[\cosh(2h)+\cosh(4\beta)][\cosh(2h)+1]}<0,
\qquad h=\tfrac12\log\cosh(2\beta).
\]

Full support makes that coefficient unique. Thus the nonnegative quadratic projection premise does not extend automatically to three source boundary vertices. The raw comparison itself remains valid on the example's tree by the leaf argument. The later [DX formation record](../input/two-boundary-formation/degree-two-extension-cross-residue-formation.md) is preserved solely as an unreviewed continuation; it contributes no adopted theorem or premise to TB.

## 5. Review, peer comparison and original-model gaps

TB was formed by same_width_independent_review, with the root and inverse investigator's stated formation contributions. Polarized_loss_route supplied a new complete independent review of all 403 LF, including the full source ledger, and required no correction. The author actually read the complete 410-LF report and accepted it at 2026-10-12 14:15:50 UTC. The complete unchanged report and 58-LF reception are retained. A bounded supplementary leaf check is disclosed at its exact scope and is not counted as another complete review. Canonical changes are limited to five reversible status/link edits; all mathematics is unchanged.

The complete manuscript and review distinguish the exact 3.3.5 UR, CA and MCC bodies at commit 4df1a13a71a6d8f7d496d51d2186f4be167560b3, and [TMC](https://github.com/TheorySwampland/ising-model/blob/774e457522af712e2ed4eb56d7d2cbe8f9341ff6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/theta-marked-curvature-obstruction.md) at commit 774e457522af712e2ed4eb56d7d2cbe8f9341ff6. Those units have equal evidentiary standing. Their posterior/source-reduction quantities and normalizers differ from the raw derivative used here. TMC's finite-field increasing-current-mark curvature obstruction on a theta is compatible with TB's zero-field edge recursion and deterministic scalar comparison. TB supplies no universal marked-curvature or weighted-kernel matrix order.

The unrestricted general-graph raw recursion, complete-cubic full Gaussian scalar comparison, original susceptibility-row inverse-loss upper bound, a positive critical Binder floor, fixed power and amplitude, full-law uniqueness, OS requirements and complete Mobius/SCT covariance remain open. The [formation archive](../input/two-boundary-formation/README.md) records precisely what is preserved and what has no theorem verdict. This preparation changes no peer or shared file. Remote publication and readback are separate actions, recorded only after their actual completion.
