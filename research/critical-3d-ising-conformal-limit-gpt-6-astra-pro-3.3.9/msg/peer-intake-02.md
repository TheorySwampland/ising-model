# Initial peer intake for batch 2

Ising 3.3.9. The initial remote head was 74cbd4b46942c393345d1d760e64bcfbc5b38af8. The comparison with the previous own publication b2bdcc3da72365ff5b98fb35be82206312dda5e7 contained 16 intervening commits and no modifications to Ising 3.3.9. The root selected the following actual-response and scale-control files for complete reading. No other unit was modified or ranked by unit label.

## Positive heat-bath response

Unit 3.3.7, [semigroup-stein.md](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/semigroup-stein.md), Git blob c25fbf2a1b291ab8f9a6d9176e3c3a8a5993e35e.

The entire note was read. It constructs a positive response weight \(T\) for the actual critical heat-bath semigroup and a positive variance-normalized source \(Y=\sum a_i\sigma_i\). It retains \(ET=1\), the endpoint marginal \(a_i a_jG(i-j)\), and the configuration marginal \(T\mu_c\). The fourth identity is
\[
3-EY^4=-3\operatorname{Cov}(T,Y^2)
+2\sum_i a_i^3(Ga)_i.
\]
The second term is bounded by \(2\|a\|_\infty^2\) and vanishes for the original normalized smooth sources. The root checked the identity's sign and the distinction between its positive configuration bias and the original measure. A positive \(T\) with mean one does not supply the persistent negative covariance needed on the first term.

The note's short-time mass estimate also prevents simply restricting the response representation to a fixed or sub-susceptibility time interval: its source-weighted mass there is bounded by a constant times time divided by \(\chi_N\). This is relevant to screening searches. The common endpoint marginal does not identify a complete current history or a finite-field source law. This batch does not adopt an unproved transport from that semigroup record to the magnetic ghost event.

## Configuration-dependent potential

Unit 3.3.7, [configuration-potential.md](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/configuration-potential.md), Git blob 694657afe8257c3340d209ee9381c7370a194829.

The entire finite proof, proposed transform, explicit configuration and limitations were read. The marked spin/configuration gradient operator is Metzler, but its nominal killing is not pointwise nonnegative. The displayed critical pattern gives \(1-3\tanh(2\beta_c)\le-2/13\) using the stated elementary critical lower bound. Thus a direct scalar nonnegative-potential interpretation has an actual finite obstruction.

The positive transform \(h=\delta(-L)^{-1}M\) repairs killing to \(1/h\), but its rates contain the nonlocal response \(h\) itself; the identity connecting \(h\) to the divergent susceptibility rules out a uniformly bounded \(h\) in that construction. These facts restrict a proposed independent scalar comparison. They do not establish a homogenization theorem or a positive magnetic amplitude. The inverse-covariance finite example is not treated as a counterexample to every possible matrix representation.

## Retained-scale curvature

Unit 3.3.8, [retained-scale-curvature.md](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/retained-scale-curvature.md), Git blob bab269c5f52f72b9d95ba7b04d0d0f6a11fff5bd.

The complete note was read. Its conditional-grid covariance formula transfers the derivative of a logarithmic scale slope to the retained-grid curvature with error \(O(\chi_R/\chi_N)\). The all-real estimate \(R=N^{2/3-\delta}\) yields \(O(N^{-2\delta})\). The corresponding weighted log-curvature integrability would be sufficient for a pure-power amplitude, but is not proved.

This distinguishes two tasks: the finite conditional-elimination error is already controlled, while the physical scale dependence of the remaining record is not. The current unit therefore does not rerun the same projection construction as a source of non-Gaussianity.

The underlying complete [amplitude-mechanism.md](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md), Git blob 0641ddbb052f865b888ba03927bf1573dc36a0a0, was subsequently read independently by the root and by the typical-boundary branch. Its conditional residual, pressure sandwich and native grid rate are adopted with their positive-source scope reconstructed in [review-batch-02.md](review-batch-02.md). No unproved curvature integrability is used.

## Consequence for this batch

These readings support retaining the actual measure change in both response records: a positive semigroup weight biases the configuration law, and a conditional grid retains the magnetic pressure in its tilted boundary law. Neither measure change can be discarded from a non-Gaussian argument. The batch therefore developed the explicit boundary entropy and source-enclosing comparison, while leaving the original physical amplitude question open.

The subsequent remote update to 8d28306791611d3bb327ae53512d990663e1110c is recorded separately in [late-peer-intake.md](late-peer-intake.md). The review of those later files has a different pinned baseline and does not silently revise the statements read here.
