# Tilted-plane response handoff

Research date: 2026-10-08. Task baseline: `fcbc54b1158766e99e813e2e27d6570357ec0639`. The proved result and complete derivation have been promoted to [tilted-plane-response.md](../work/tilted-plane-response.md).

## Established result

For the complete central physical plane, the finite segment's Fisher information satisfies

\[
I_N(\theta)\le4L_N,
\qquad
L_N=\beta_c^2\left[1+\frac{4\pi^2}{3}K_{\rm IR}^2+8K_{\rm IR}^2\log(2N)\right],
\qquad0\le\theta\le1.
\]

Conditional independence of the two halves and their equality under reflection are used only on finite transverse strips. The resulting exact score identity pairs energies in opposite halves, so the signed energy product bound applies uniformly in the tilted background. Passing finite observed sets and then exhausting the plane proves the canonical Fisher inequality.

For every pair of admissible amplitudes,

\[
\mathcal A(P_s,P_t)\ge e^{-L_N(t-s)^2/2},
\qquad
\operatorname{TV}(P_s,P_t)\le\sqrt{1-e^{-L_N(t-s)^2}},
\qquad s,t\in[0,1].
\]

The finite-strip affinity is exactly a mixed physical partition ratio, with left amplitude \(s\), right amplitude \(t\), and central amplitude \((s+t)/2\). Its logarithm is controlled by a rectangular integral of mixed energy covariances. Only the inequality is asserted for the canonical complete-plane law; the infinite-plane conditional factorization is not assumed. The amplitude in these statements changes physical rung couplings within the established critical dominated interval. At the literal unit-strength endpoints \(s=0,t=1\), the bound gives affinity at least a positive model constant times \((2N)^{-4\beta_c^2K_{\rm IR}^2}\), or equivalently an \(O(\log N)\) Rényi divergence of order one half.

## Remaining scope

* A complete slab \([-h,h]\) at nonzero tilt has unequal source lengths on the two sides of either boundary plane. Reflection through \(z=\pm h\) consequently does not give the same conditional half-source expectation. The unperturbed stationary boundary-variance identity cannot simply be reused. No new uniform \(O(h+\log N)\) tilted-slab Fisher theorem is claimed.
* Uniform projected Fisher and the affinity lower bound do not alone bound either relative entropy. The marginal family is not an exponential family with a fixed plane-measurable score. The earlier \(N\theta^4\log N\) sufficient entropy condition has not been improved here.
* No fixed-amplitude positive overlap after \(N\to\infty\), infinite-plane Markov identity, or continuum defect theorem is asserted.

## Review

The root agent independently read and reconstructed the new mathematics and approved the constants, mixed-source central overlap, rectangle identity, and canonical inequality-only scope. The notation is consistently \(u_t=e^{tE_0/2}g_t\) in the canonical proof. The further independent [written-file review](tilted-plane-fisher-review.md) passed all new formulas, constants, admissibility checks, and limit passages. The zero-amplitude results were used without rerunning their checks. No navigation or commit was made by this branch.
