# Gaussian-cylinder branch handoff

Unit Ising 3.3.10, batch 08. Author: root / Lacia.
Date: 2026-10-09 UTC.

- Main proof: [GC1–GC26](../work/gaussian-cylinder-response.md).
- Complete nonauthor review: [conditional_ward review](../work/review-gaussian-cylinder-response.md).
- Status: PASS; the author read the full review. The requested explicit
  statement that \(Z_a\) is deterministic and real was incorporated
  and read back. No mathematical correction was required.

## New proved estimate

For the actual CW insertion \(J=Z_aQ_{\rm tf}-A_K\), condition on all
original spins and remove its complete Gaussian degrees zero and one.
The remaining \(R_{\ge2}\) satisfies, for every fixed \(F\in C_b^2\)
of finitely many actual auxiliary sources and every bounded original-spin
record \(H\),
\[
 |E[H R_{\ge2}F(\mathbf Y_a)]|
 \le C_F b_a^2a^{-4}=O(a^{2-2\Delta})\to0 .
\]
The proof is uniform conditional on the entire original spin.
It uses no (M). The coefficient-mass argument also allows arbitrary
mesh-dependent \(\ell^1\) source arrays with bounded supremum norm,
without any conclusion about convergence of those physical fields.

For a fixed nonzero \(v\), the same complete remainder satisfies
\[
 c_va^{-5}\le E_\xi[R_{\ge2}^2\mid\sigma]
                         \le C_va^{-5}
\]
uniformly in \(\sigma\). The lower bound uses the old GS ordered-pair
projection after a second conditioning; the new conditional upper
bound follows from the actual gradient and Gaussian Poincaré identity.

## Method and attribution

Root derived the second-order cross-covariance interpolation route;
conditional_ward shared its independently differentiated actual Hessian
and the persistence of the GS projection after subtracting low degrees.
Root wrote the full finite-Gaussian-space proof, endpoint passage,
coefficient estimates, conditional upper bound and heat-smoothed
low-degree formula. The reviewer then reconstructed the full proof.
These roles are disclosed as nonauthor review with prior technical
exchange, not as a blind review.

The classical covariance differentiation is Price/Mehler, checked by
both author and reviewer against Voigtlaender's publisher version,
DOI 10.1007/s10959-020-01017-w. Root read Theorem 1, Corollary 1 and
its proof, and the whole Fourier proof in §4. The attempted arXiv v2
PDF fetch failed with DisabledError; the publisher HTML succeeded.
The reviewer independently reached the same publisher material after
a failed DOI redirect. Neither person claims to have read the older
Price, McMahon or textbook originals.

Own-unit GS was re-read in full by root; CW1–CW14 was re-read, with the
later score interfaces retained from their prior complete review.
CG's local exponential deconvolution is complementary and was not used
to prove GC. Root's separate complete CG review does not make either
argument depend on the other.

## Remaining object

GC26 retains the exact heat smoothing of both the degree-zero and
degree-one spin coefficients. Small source covariance cannot be
multiplied by an uncontrolled raw score to discard that smoothing.
For exponentials, the separate CG theorem gives the exact deconvolution.

No physical Gaussianity, stress improvement, common nonzero Ward
amplitude, vanishing signed SCT shell, or full scaling limit follows.
The critical task is the remaining signed original-spin response.
No numerical checker was run; the new risks were analytic and received
a complete independent derivation check.
