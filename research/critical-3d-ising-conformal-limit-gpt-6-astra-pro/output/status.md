# Research status

Updated 2026-10-03. The [fixed critical-lattice proposition](../input/problem.md) remains unresolved. Pure-power normalization, unique full field convergence, non-Gaussianity, and special conformal covariance have not been established by this unit. Auxiliary comparisons and method obstructions do not settle that conjunction.

## Latest: actual covariance control on an explicit field domain

For a finite zero-field ferromagnetic Ising model, independent matched replicas, and any selected vertex set, put `X_i=sigma_i sigma'_i`, `G_ij=E sigma_i sigma_j`, `C=G circ G`, `B=||C||`, and `T(h)=|h|^T C |h|`. The [determinant theorem](../work/overlap-determinant-stability.md) proves

\[
 T(h)<1\quad\Longrightarrow\quad
 \operatorname{Cov}_h(X)\preceq B\frac{1+2T(h)}{(1-T(h))^{5/2}}I.
\]

In particular `T(h)<=1/4` gives `Cov_h(X)<=4B I`. The proof uses the finite Ising upper Wick bound, a product of two Gaussian vectors, and explicit control of its tilted raw second moment. It covers arbitrary loops and mixed-sign fields in this domain. It also proves `E exp(z dot X) != 0` for `|z|^T C |z|<3/4`.

The [microscopic criterion](../work/even-channel-curvature-criterion.md) remains conditional at the scale needed for non-Gaussianity. Under its stated Coulomb-scale hypotheses, the newly proven uniform cube has radius of order `N^(-2)`, whereas that criterion uses `(log N)N^(-1/2)`. The gap is a factor of order `N^(3/2) log N`. Substituting the new theorem into the old criterion does not exclude a Gaussian branch.

## A genuine operator-norm obstruction, not merely an entrywise one

The [amplification certificate](../work/overlap-operator-amplification.md) proves `||C_h||-||C_0||>1/50` on the complete graph with 40 vertices, uniform `tanh J=9/400`, and uniform overlap field `tanh h=4/25`. The zero-field norm lies strictly between 1.420 and 1.422, while the tilted uniform Rayleigh quotient lies strictly between 1.442 and 1.444. These intervals are exact rational certificates from all 12341 occupancy states, not rounded numerical acceptance.

An explicit induced cubic-lattice graph with 129520 vertices and 40 observed terminals realizes the same failure using two finite positive coupling values. Its terminal covariance gap exceeds `11/1000`, by an analytic bad-event estimate and a complete neighbor/forest/contraction check. The construction is inhomogeneous and is not the target critical model. It disproves sharp constant-one domination on this wider class, not a larger-constant bound or a critical-model-specific shrinking-field estimate.

## Restored analytical and partition results

The four previously local-only batches are now published; their final restored root tree is exactly `2464c21c86e2d0c463e7b5b1411d0e4b472fbdef`, identical to the delivered proof package. The [publication mapping](../input/restored-batches-2026-10-03.json) records the new commit IDs and supersedes the historical unpushed wording in the earlier continuation record.

The [even-channel theorem](../work/even-channel-curvature-criterion.md) proves that all linear overlap tilts bounded by `L I` imply `I_e(s)<=8s^2 L^2 Var(M^2)` for full coordinate Gaussian observations at `sL<=1`. For nonnegative sources this gives `D_4/V^2 >= [A/(L V^2)]^2/128`, with `V=E M^2` and `A=sum_i F_i^4`. Its localized version only needs a field cube, but the required critical covariance estimate is not proved.

[Terminal compression](../work/terminal-compression-comparison.md) handles at most three active terminals exactly and composes on suitable block trees. The [partition-dilation criterion](../work/partition-dilation-balanced-squares.md) gives arbitrary-prior domination from a joint three-replica partition identity, with explicit positive weights for balanced squares and single-articulation block closure. [Overlapping-cycle certificates](../work/overlapping-cycle-obstructions.md) rule out that fully calibrated all-prior representation on two edge-sharing homogeneous squares at `0<tanh K<=1/3`; a separate nine-vertex homogeneous induced graph refutes coefficient-one double-current domination for a nonnegative source. Neither certificate is a critical-limit counterexample.

## Earlier results retained with their original scope

The [Gaussian-readout theorem](../work/gaussian-readout-admissibility.md) preserves the fourth-defect upper bound when the off-diagonal precision satisfies `Q_ij<=atanh(tanh(K_ij)^2)`. This criterion is exact on induced cubic graphs for posterior FKG and gives the sharp `N_active<=4 rank Q` obstruction. A noisy plaquette sum can violate the fourth-defect bound after inadmissible coarsening.

The [optimal completion](../work/optimal-gaussian-completion.md) retains a weak positive block average with the minimum `N/2` nonredundant Gaussian outputs and total precision `tau N/2` on the stated matching class. The extra microscopic contrasts are not controlled by convergence of the single macroscopic output.

The [weighted star and attachment bound](../work/weighted-star-tree-attachments.md), [five-response recursion](../work/tree-source-message-recursion.md), [tree/cycle comparison](../work/cycle-syndrome-information-comparison.md), and [noise sharpness/obstructions](../work/noise-percolation-sharpness.md) retain their stated finite-model scope. No general-tree source-profile information inequality is added by the latest results.

## Verification and remaining gap

The four restored checkers were rerun locally; every report matches the delivered report byte for byte. Both new standalone checkers were run and rerun with byte-identical reports. The determinant suite includes 224 repeated-label Wick checks, 42 rational covariance/Gaussian-block certificates, 168 raw-moment comparisons, and 14 complex-field checks. The amplification suite checks 16 direct-spin/occupancy identities, the full 12341-state certificate, and four induced cubic constructions, including the final 129520-vertex graph. See [determinant report](overlap-determinant-checks.json), [amplification report](overlap-operator-amplification-checks.json), and [self-review](../work/review-overlap-covariance.md).

Older baseline suites were not rerun in this continuation. The new evidence is exact local computation plus written proofs and self-review; no independent-agent, proof-assistant, or literature-wide novelty claim is made.

The remaining covariance route needs either control on the larger microscopic random-field scale, a less worst-case information estimate retaining field cancellations, or another route to non-Gaussianity. A coherent-field smallness bound cannot be relabeled as a volume-uniform full-observation theorem. The original continuum construction and special-conformal obligations remain separate. The predecessor and all repository paths outside this unit are unchanged.
