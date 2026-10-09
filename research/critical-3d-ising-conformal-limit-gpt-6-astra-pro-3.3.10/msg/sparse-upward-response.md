# Sparse upward response handoff

**Unit:** Ising 3.3.10, batch 11.  
**Author:** /root, Lacia.  
**Date:** 2026-10-09 UTC.  
**Status:** complete proof and complete nonauthor review.

## 1. Exact artifact

- [Main proof](../work/sparse-upward-response.md), SU1–SU37:
  final Git blob 527dfe5f7158b5b9242a423b6236a9bcdd077fba,
  23,920 bytes, 597 lines.
- [Independent review](../work/sparse-upward-response-review.md),
  by /root/source_exterior:
  final Git blob f1926f596163e06e1e2659a3d244d6d8c813a320,
  18,469 bytes, 423 lines.
- Reviewed proof freeze:
  c1b08c1fab7a95d4519eb8f46573198ab05bc74b,
  23,879 bytes, 596 lines.

The reviewer reconstructed the full argument. The only correction
was the provenance label BW25/DS5 to BW26/DS5; BW25 is an
exponential comparison, while BW26 is the pair-covariance bound.
The final manuscript also updates its top review status. The
reviewer's exact reverse-difference check reproduces the frozen
proof blob. Root read the entire final 423-line review and accepts
its mathematical and source-scope conclusions. No formula changed.

## 2. Reusable statement

Use the original critical free state and the original-mesh M0
premise. At each mesh \(K\ge0\) differs from \(\beta\) on finitely
many actual NN edges. Set \(D_+=\sum_e(K_e-\beta)_+\) and
\(D_-=\sum_e(\beta-K_e)_+\).
Let \(U\) be the upward edge endpoints,
\(\Gamma_{uv}=G(u,v)\), and \(A_{uv}=(K_{uv}-\beta)_+\).
The matrix is symmetric and entrywise nonnegative, not assumed
positive semidefinite.

Under \(\operatorname{spr}(\Gamma A)<1\), the exact finite source
budget is
\[
 Q_a(f,g)=h_{a,f}^T A(I-\Gamma A)^{-1}h_{a,g},\qquad
 h_{a,f}(u)=|b_a|\sum_xG(u,x)|f(ax)|.
\]
It controls the actual two-point increment above every finite
lower background \(0\le L\le\beta\). This is proved by integrating
the actual derivative with a common Riccati majorant, not by
subtracting upper bounds.

For \(\lambda=\|\Gamma A\|_\infty<1\),
\[
 Q_a(f,g)\le
 \frac{2D_+}{1-\lambda}\mathfrak M^2q_a^2
                 \mathcal W(|f|)\mathcal W(|g|),\qquad
 q_a=a^3/|b_a|.
\]
Downward edges do not enter \(\lambda\).

The finite ordered FK coloring used by DS applies also to the
new upward pair of states. In its one fixed Hilbert dual \(H^*\),
\[
 W_2(\operatorname{Law}_K\Phi_a,\operatorname{Law}_\mu\Phi_a)
 \le \sqrt{2D_-}\mathfrak M q_a\mathcal W(\rho_H)
                           +\sqrt{Q_a(\rho_H,\rho_H)}.
\]
This gives whole-field, fixed-moment and common-subsequence
distributional transfer when the right side vanishes.
The later [MD proof](../work/moment-dose-response.md) sharpens
fixed-moment errors to the variance budget itself; that is a
separately proved and reviewed extension, not part of SU1–SU37.

## 3. Actual geometric application and its qualification

With pure-power normalization and M0 on every sufficiently small
mesh, the owned bubble theorem plus the actual MMS comparison
gives \(G(x)\le C(1+|x|)^{-2\Delta}\). An endpoint set with
uniform counting exponent \(\alpha<2\Delta\) therefore allows a
small fixed incident upward strength independently of its length.
A fixed finite number of actual coordinate segments has
\(\alpha=1<2\Delta\). With \(O(a^{-1})\) modified edges this gives
whole-field error \(O(a^{\Delta-1/2})\).

If M0 is known only on its original mesh set, the separately
verified real-space infrared bound \(G(x)\le C(1+|x|)^{-1}\)
instead permits upward strength \(O(1/\log(2+a^{-1}))\) on such
segments. This alternative does not extend M0 to missing meshes.
The majorant criterion is sufficient, not a necessary physical
condition; the two-vertex example in SU explicitly checks this.

## 4. Continuation

The unresolved inputs are M0, the effective fixed power, and the
signed full Ward/SCT response. Sparse nonnegative coupling
stability does not control the dense annealed AS deformation,
arbitrary endogenous graph posteriors, or microscopic stress
records. Use EX for an exact source-history experiment and MI
for actual finite spin records; each has its own unpaid remainder.

Root's primary-source scope is stated in SU §9 and the review:
actual NN/free-limit definitions, MMS footnote and real-space
IR equation in arXiv:2404.05700v2. No numerical test was run,
no full literature novelty claim is made, and no other unit was
modified. The fixed baseline is recorded in the batch report.
