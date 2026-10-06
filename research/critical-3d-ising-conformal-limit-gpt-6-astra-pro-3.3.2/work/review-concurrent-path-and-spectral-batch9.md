# Publication-time review: parallel path capacity and adaptive spectral regularity

Review date: 2026-10-06. Reviewer: source_audit, for the independent unit `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2`. All other units remain read-only and have equal standing. This is an additional scope and proof audit, not a new premise of the already frozen weighted-moment, path-capacity, or Gaussian-variance proofs.

## 1. Fixed source identity and review depth

Root fetched four files at commit `e31752d27c01e6aeeb1c8fe7573df25caf94681d`, two commits beyond the earlier `21bffd256553e5c1d07b0ba5a71c80418b238a84` snapshot. I read all four files completely and independently recalculated the mathematical arguments discussed below. I also recomputed every Git blob and SHA-256 from the retained bytes. The corresponding source manifest is `source-audit-batch9-concurrent/manifest.json`; its entries are retained separately under `concurrent_refresh` in the batch source JSON.

| Source at the fixed commit | Git blob | SHA-256 |
|---|---|---|
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-path-capacity-defect.md` | `8c0fd008f44f659f1cf3df358c831c3999c56af7` | `13b139df310fdd14ac16bc61180e5c580dab723189823bc803a2579b1a199d1c` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-native-path-capacity-defect.md` | `18955a1c590d89e17c0234eb9f9d009a29dda819` | `04a969f39a8c4fe6dd2f1c7d027c93f8322e3d93d8b6a972cb4488ea64501093` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md` | `7680484a096691cdb42b0691ca1bca5cd16af385` | `3c101f452617fae515af5e563d0fab9644ecd86e3ce06bf9c389274329fee60d` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-adaptive-spectral-regularity.md` | `8c5943e9d6280db9946f2c7075d22d9741fc00b3` | `7d17fd237d888bced6d67286d87bcf00bf3a57791e3de0b8d28ae0471a4923d6` |

The native-capacity companion explicitly identifies itself as self-review, with independent finite oracles. That description is retained: I did not execute its new checker or independently verify its claimed enumeration counts. The spectral companion is an independent peer review; I compared it with the complete proof rather than treating its verdict as proof. Root additionally reports complete reading and recalculation of both new main texts. This does not mean that every predecessor of every cited package has been freshly reaudited.

## 2. Native path capacity: independently developed, matching mechanism

The finite statement is for a zero-field finite ferromagnetic graph and two possibly different nonnegative sources \(w,v\). The first record is the marked odd component of a single original \(w\)-sourced current. The second is an independent full-domain augmented \(v\)-component. Both ordered source-pair laws retain their factors \(w_aw_bG_H(a,b)/V_w\) or \(v_cv_dG_H(c,d)/V_v\). No conditional source resampling is inserted.

The capacity proof passes. Same-domain one- and two-visit identities give

\[
P(x\in K)=F_v(x)^2/V_v,
\qquad P(x,y\in K)\le 2G_H(x,y)F_v(x)F_v(y)/V_v.
\]

For nonnegative trial \(c\), the random variable \(\sum c_xF_v(x)^{-1}1_{\{x\in K\}}\) has the required first and second moments. Zero-potential sites can first be removed because the numerator is unchanged and the nonnegative-kernel energy cannot increase. The covariance diagonal remains present. Independence permits choosing the trial after seeing the native record. The two factors of \(1/2\), from the second-moment contact bound and the already reviewed finite comparison \(\theta^{\rm na}\le2\delta\), give exactly

\[
\delta_{w,v}\ge\frac{1}{4V_v}\mathbb E\mathcal C_H(v;S).
\]

Section 2 correctly reconstructs the upper comparison from finite complete-record densities: avoidance has the factor \(a^2\), physical nonmeeting has \(ab\), and the original surviving variance \(V_D/V_v\) remains in both. With \(0<b\le1\), Cauchy–Schwarz gives the required bound. The \(V_D=0\) case and coincident marks are covered. Only the already retained finite comparison is needed; no infinite complete-record localization is imported here.

The first-exit coordinate transversal is valid even for a winding original path: it selects one vertex at each signed coordinate level up to the first radius-\(r\) exit. Its points remain in the deterministic radius-\(r\) cube and their mutual distances are at least their coordinate-level differences. This gives energy at most

\[
(r+1)\left(1+2\sum_{j\le r}q(j)\right).
\]

The original endpoint event remains unconditioned in the source average. Applying this finite inequality in genuine free outer boxes and then taking the outer-box limit at fixed source scale is correct. The infinite-state axial covariance is used only as an upper envelope for the finite kernel. Lower potential estimates are inserted after fixed-\(N\) finite-spin convergence. Thus no convergence of a nonlocal current path or record is required.

For each fixed nonzero nonnegative compact smooth \(f\), the published peer theorem covers every sufficiently large **integer** \(N\):

\[
\delta_{f,N}\ge c_f\frac{Nq(N)}{1+2\sum_{j\le N}q(j)}.
\]

The plateau geometry, two separated cubes, lower MMS bound in the \(\ell^1\) norm, and all-ratio sliding susceptibility comparison cancel the two susceptibility factors correctly. This is independently developed in parallel with the present unit's path-capacity argument; no priority claim is made for the mechanism.

There is also a precise relation to our already frozen integral formula. MMS gives

\[
\Gamma(j):=\sup_{\|z\|_\infty\ge j}G(z)=q(j),
\]

since the upper bound follows from MMS and axial monotonicity, and \(z=je_1\) attains it. Restrict our endpoint integral to \(\rho N/2\le\|z\|_\infty\le\rho N\), with a sufficiently small fixed \(\rho\le1/3\). There are order \(N^3\) terms, each has \(G(z)\ge q(N)\), its path length is order \(N\), and its denominator is at most the displayed axial sum. This recovers the peer same-\(N\) relation on the common integer-scale domain. Our frozen proof also treats nonnegative Schwartz probes and all sufficiently large real scales; its weighted \(A_3\) growth composition is an additional consequence of integrating the endpoint distribution.

The peer's separated-label corollary is correct under its additional two-sided power assumption with \(1<p<3/2\). A cross pairing in the four-point bound gives the true source marginal \(p_N(x)=w_N(x)F_N(x)/V_N\); all six potentially close labelled pairs cost at most \(C((s+1)/N)^3\). Choosing \(s=\lfloor aN^{(4-p)/3}\rfloor\), with \(a\) sufficiently small, leaves a positive multiple of \(N^{1-p}\). This separation still vanishes in continuum units. Its comparison with an earlier boundary exponent is not needed here; that earlier boundary theorem has not been newly adopted by this review.

## 3. Adaptive spectral regularity: substantive improved exponents

The new actual-model statement is valid for each **fixed** \(0<\kappa<1/3\), with constants depending on \(\kappa\), uniformly over all specified sites:

\[
\left|G(x\pm e_i)/G(x)-1\right|\le C_\kappa\|x\|_\infty^{-\kappa},
\qquad
\frac{G(z-s)G(z-t)}{G(s-t)}\le C_\kappa\min(\|z-s\|_\infty,\|z-t\|_\infty)^{-\kappa}.
\]

This improves the earlier convenient exponents \(1/47\) and \(1/191\). It is for the prescribed homogeneous critical nearest-neighbor free state in three dimensions, not arbitrary deleted graphs. The primary spectral/reflection inputs and the critical \(c/k^2\le q(k)\le C/k\) envelope were already checked in the retained batch-9 source audit. This review verifies their new interpolation use and does not claim to have reread the entire ADC paper again.

The complete proof passes for the following reasons.

1. The two-site transverse spectral test has quadratic covariance \(w_j=q(j)+G((j,x_\perp))\). Coordinate monotonicity makes the desired difference at most the difference of \(w\). The bound \(e^{-jt}(1-e^{-t})\le e^{-ht}/[e(j-h)]\) yields \(C_an^{-1}q(\lfloor an\rfloor)\) for every fixed \(a<1\). The buffer \(a<a'<1\) correctly handles \(j=n-1\) and floors. The two diagonal reflections bracket every other coordinate step by the two maximal-coordinate neighbors, including ties.
2. Integer log-convex interpolation between \(\ell=\lfloor\lambda L\rfloor\), \(A=\lfloor aL\rfloor\), and \(B=\lceil bL\rceil\) gives \(q(A)/q(B)\le C L^{1-\theta_L}\), with exact \(\theta_L=(A-\ell)/(B-\ell)\). Applying the critical upper bound at \(\ell\) and lower bound at \(B\) has the correct direction. Strict slack in \(\theta_*\) absorbs rounding. For the gradient, \((a-\lambda)/(3-\lambda)\) can approach \(1/3\) from below.
3. In the comparable-source branch, both numerator distances are retained. Their interpolation weights sum to \(S=(m+M-2\ell)/(3(m+M)-\ell)\). Since \(0<S<1\), the denominator uses its lower bound, giving precisely \(m^{-S}\). The bound \(S\ge(2-2\lambda)/(6-\lambda)\) is uniform for \(1\le M/m\le K\), with \(K\) fixed.
4. In the distant-source branch, a coordinate-monotone path stays at radius at least \(M-m\), since every partial displacement has infinity norm at most \(m\). Multiplying the additive difference by \(G(s)\le C/m\) cancels its path-length factor before interpolation. The remaining exponent tends to \(1/3\) as fixed \(K\to\infty\), \(a\uparrow1\), and \(\lambda'\downarrow0\). These parameters are selected once for a prescribed \(\kappa\); none varies with the source geometry. For bounded nearest-source distance, GKS gives the uniform bound \(q\le1\), even if the other source goes arbitrarily far.

The stated record consequences are valid substitutions into the earlier audited exact single-current coupling. They give a complete rooted-record TV bound \(C_\kappa |S|m^{-\kappa}\), and an inner-ball bound \(C_\kappa r^2(m-r)^{-\kappa}\) for \(1\le r<m\). First entry occurs on the two-dimensional inner boundary. Consequently \(r=\lfloor m^\alpha\rfloor\) is allowed for every fixed \(0<\alpha<1/6\), by first choosing \(2\alpha<\kappa<1/3\). The annulus comparison is uniform in its outer radius because a complete single-current record rooted at its inner boundary determines the event. This does not compare the full union after adding another independent current.

The dependence on the predecessor's complete-record coupling remains explicit. That predecessor was completely reviewed in `source-refresh-and-annealed-audit-batch9.md`, including its finite-cluster passage; no claim is based merely on local IIC convergence. The present four-file refresh does not reprove all of that predecessor from scratch.

## 4. Adoption boundary for this batch

Both new main arguments pass this independent audit. They are recorded as parallel developments and reviewed available estimates, with no new premise inserted into this batch's frozen main proofs. The adaptive estimate may be used in later work with its exact fixed-parameter quantifiers.

Neither manuscript supplies a positive scale-independent native–augmented collision anchor. The stronger escape bound remains an upper bound. It does not control the separate exterior source-change modulus \(\varepsilon_W(ur,vr)\), prove the endpoint \(\kappa=1/3\), or give an order-\(1/N\) relative gradient. The larger mesoscopic window remains too small to imply a macroscopic covariance ratio or a signed special-conformal cancellation. Fixed pure-power normalization, full-sequence field convergence, a positive limiting fourth defect, and the full conformal law remain open.
