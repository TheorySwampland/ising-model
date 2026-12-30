# Batch 115 — exact scalar deletion bounds by source size and by graph structure

**Ising 3.3.2. 2026-10-12 UTC. Original non-Gaussian conformal scaling-limit target: OPEN.**

This batch adopts two different exact versions of the scalar full-hole proposal in WR46. [FS](../work/five-site-scalar-deletion-laplace-bound.md) permits arbitrary graphs with at most five distinct physical source sites. [CR](../work/cactus-raw-recursion-and-scalar-full-hole-laplace.md) permits arbitrary source cardinality on cactus graphs. Each has its own complete independent report and actual author acceptance: [FS record](../work/review-five-site-scalar-deletion-laplace-bound.md) and [CR record](../work/review-cactus-raw-recursion-and-scalar-full-hole-laplace.md).

## 1. One precisely normalized scalar target

Let H be a finite free zero-field ferromagnet with finite nonnegative couplings, f>=0 its original source, C any deterministic vertex set and D=H\setminus C with its true induced free couplings. Put X_f=sum_i f_i sigma_i, V_H=E_H X_f^2 and L_H(tf)=E_H exp(tX_f), with the same definitions using the literal restriction f_D on D. In the two stated regimes,

\[
 0\le \log L_H(tf)-\log L_D(tf_D)
 \le \frac{t^2}{2}\Delta,
 \qquad \Delta=V_H(f)-V_D(f_D),\quad t\in\mathbb R.
\]

The upper bound is equivalent to monotonicity under this deletion of the Gaussian gap B_H=t^2 V_H/2-log L_H. The original full source and full denominator are retained. In particular the squared Laplace ratio obeys (L_D/L_H)^2>=exp(-t^2 Delta). This is a lower bound for that ratio; it does not supply the inverse-loss upper bound in the original susceptibility current row.

| Adopted theorem | Graph restriction | Source restriction | Fixed infinite-volume passage |
| --- | --- | --- | --- |
| FS | Any finite ferromagnetic graph | At most five distinct physical sites | Same fixed finite support, any countable locally finite graph and fixed true hole, in its free state |
| CR | Cactus: edges and simple cycles glued at single vertices | Any nonnegative finite source | Fixed nonnegative ell-one source on a countable locally finite cactus, any fixed true hole, in its free state |

Both infinite holes and finite holes are allowed in these deterministic passages. They use local free-state convergence and source-tail bounds; neither introduces an infinite current law or performs a critical susceptibility sum. FS includes each fixed finite beta on the cubic lattice, including its specified critical free state. Its five-site premise remains in force at the limit. CR allows a full Gaussian restricted to a cactus subgraph of the cubic lattice, but not restoration of all cubic edges.

## 2. Why the five-site normalization closes

For u_i=tanh(tf_i), the exact physical-site activity is

\[
 L_H(tf)=\prod_i\cosh(tf_i)\,\mathcal A_J(u),\qquad
 \mathcal A_J(u)=\sum_{A:\,|A|\,\mathrm{even}}G_J(A)u_A.
\]

With at most five physical sites, only even sets of sizes zero, two and four occur. This is an exact identity at all t, rather than a Taylor truncation. The self-contained SB fourth-deficit coupling comparison pays the derivative of each four-point moment by pair derivatives times actual remaining pair correlations. Regrouping retains an inner sub-sum of the same positive full activity. Therefore partial_J log L<=t^2 partial_J V/2 with the exact coefficient.

Source deletion is a separate step. Finite nonnegative-field GHS gives partial_(f_i) B>=0, including repeated marks. First cut every edge incident to C while retaining all vertices; then remove the source on the isolated spins in that same cut graph. Zero-source isolated spins cancel exactly from the normalized Laplace transform. No all-order CJN coupling monotonicity is used.

Six distinct sites first require an additional raw derivative. FS21 identifies its exact residue as partial_J kappa_6(A)-sum_(Q subset A, |Q|=4) G(A\setminus Q) partial_J K_4(Q). A sixth-cumulant sign and a fourth-deficit derivative sign do not fix this residue. The old all-even Wick increment has a larger remaining Wick expression, which cannot replace the full activity denominator in this proof.

## 3. Why cactus graphs allow every source size

CR proves the stronger raw edge recursion

\[
 \partial_{J_e}G(A)\le
 \sum_{\{i,j\}\subset A}\partial_{J_e}G(i,j)G(A\setminus\{i,j\})
\]

for every even physical source set on a cactus. On a tree, independent edge signs give an exact covariance product. Choosing actual source marks beyond the first and last shared edge of the arbitrary probe path supplies one paying pair. The proof allows disconnected intersections of that path with the parity forest, source/probe collisions and zero couplings, without division by any edge product.

Cutting a cycle edge leaves a path, so the arbitrary-pair tree result applies. Restoring the edge multiplies every differentiated moment by the same explicit positive factor; GKS increases the remaining moments. At a true articulation vertex, source parity reduces the branch to an even correlation or one effective mark. The pointed raw current identity lifts that effective mark back to distinct actual source pairs, without duplication or a two-vertex-separator assumption. This proves the full cactus recursion.

The same positive-activity calculation now applies to every even set, and hence to arbitrary finite source cardinality. The fixed ell-one passage uses deterministic quadratic and exponential tails. The two-current comparison CR32, needed by one proposed general-graph route, remains unproved. Adding a third current would change its nonconnection event and is not a substitute.

## 4. Complete review, preserved history, and remaining work

Both complete manuscripts received new independent whole reviews by polarized_loss_route, with separate actual author reception. FS was formed by inverse_loss_frontier with root contributions. CR was formed by same_width_independent_review with root and inverse contributions. Those formation roles are not review votes. CR's one required correction specified the graph of a Gaussian example; all 35 displayed math blocks remained unchanged. The complete reports, exact source scopes, final accepted objects, actual acceptance records and reversible canonical edits are retained.

The [formation archive](../input/scalar-full-hole-formation/README.md) preserves FS's earlier finite proof, its later 120-case six-site exploration with every raw output, and CR's original version and revision. The exploration found no positive residue within that predetermined budget; it proves no universal claim and was not rerun for adoption. No historical no-program statement is extended beyond the stage it actually described.

[Batch114](https://github.com/TheorySwampland/ising-model/commit/388e0d5856a451fe6857237ffcade012a7a1a895) is published and its complete new bodies were read back. Its original susceptibility square-loss estimate and correct large-tail direction remain unchanged. New block-class and general-graph loss-relative candidates are separate ongoing work. The full Gaussian scalar comparison on the complete cubic graph, an original small-loss upper estimate, uniform inverse-loss upper control, a positive Binder floor, the fixed power/amplitude and full-law uniqueness, OS conditions and complete Mobius/SCT covariance remain unpaid.

Only the existing Ising 3.3.2 unit changes in this batch. All thirteen peer units and shared files are retained exactly at the actual remote parent. Actual publication and readback are reported only after the non-forcing main update succeeds.
