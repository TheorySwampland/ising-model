# Independent review: current occupation and complement response

Unit **Ising 3.3.9**, batch 04. Reviewer: root / Lacia, not the author of the reviewed manuscript. Research date: 2026-10-09, Asia/Shanghai.

Reviewed in full: [deletion-geometry.md](../work/deletion-geometry.md) and its [handoff](deletion-geometry.md). The final manuscript has SHA-256 `fe1b25afb57a59fbc2b7762742fbbfd199d15e9a566b7ecc82315dd887cb2c7b`, Git blob `6588e76bc55a0061e3d1ac96c1085ee57b11a698`, and 25,881 bytes. The final handoff has SHA-256 `559f54be798acab0f4ca38ee862fe81ba1e69eec1162d042eec50f8d22d39ad1`.

**Disposition: DG1–DG33 pass within their stated scope.** The actual-model occupation estimate and its connected-tube refinement are new scale controls. They exclude direct source mass as a positive-amplitude mechanism under the specified original current law. They do not prove a positive complement response or non-Gaussian amplitude.

## 1. The original law is retained

The finite graph has free boundary and pair couplings, the source weights are nonnegative, and the source-pair law is exactly

\[
\pi(a,b)=w_aw_bG_{ab}/V,
\qquad V=w^TGw.
\]

The first current has sources \(a\triangle b\); the independent second current is sourceless. The component \(K\) belongs to their total current. Repeated physical marks are retained even if their source parity cancels. The marginal of the first mark is \(p_a=w_a(Gw)_a/V\).

The review reconstructed the switching map for DG5 before summing over marks. Conditional on a total current, distinguishable edge copies make the path-color flip an involution with equal weights. The changed allocation \((b\triangle z,a\triangle z)\) supplies its own connection to \(z\). Empty paths, coincident marks, and vanishing unnormalized source partitions preserve the identity. Thus

\[
G_{ab}P^{a\triangle b,\varnothing}(z\in K)=G_{az}G_{bz},
\qquad Q(z\in K)=F_z^2/V
\]

have no omitted reweighting or connection denominator. An analogous equality for the first-current component alone is not claimed.

## 2. Uniform scale estimates

The two Jensen lower bounds in DG8 follow with probability weights \(w_z/W\); the upper bounds follow from \(F_z\le F_*\). In particular,

\[
J_H=\frac{\sum_z w_zF_z^3}{V^2},\qquad
\frac{V}{W^2}\le J_H\le\frac{F_*^2}{V}.
\]

For the original source \(f(x/N)\), the adopted, already reviewed boundary-scale estimates give \(V_N\asymp_f N^3\chi_{\lceil N\rceil}\), \(W_N\asymp_f N^3\), and \(\chi_n\le Cn^2\). GKS and fixed-ratio sliding control give \(F_{H,z}\le C_f\chi_n\) in the fixed expanded source window. The previously proved boundary error supplies a fixed inner cube whose variance is at least \(V_N/2\). Every larger genuine free restriction of the original nearest-neighbor graph then satisfies \(V_N/2\le V_{N,H}\le V_N\).

Both sides of DG2 follow with constants uniform in those outer graphs. No lower bound \(\chi_n\gtrsim n^{3/2}\), susceptibility exponent, regular-scale selection, or infinite marked-current construction is used. A requested scope clarification was incorporated before freezing: arbitrary extra or strengthened couplings outside the source cube are not permitted in the critical-scale statements.

## 3. Source erasure and graph deletion

For deterministic \(A\), the quadratic expansion gives

\[
\operatorname{Dir}(A)=2\sum_Aw_zF_z-\sum_{A\times A}w_zw_tG_{zt},
\qquad Vp(A)\le\operatorname{Dir}(A)\le2Vp(A).
\]

The complement term has the correct nonnegative sign by free-domain GKS. Substitution into the previously reviewed complete-component deletion identity gives the exact DG13 and the directed two-sided error DG14. The microscopic lower bound \(K_4\ge2J_H\) is valid but tends to zero at the proved scale; it is not reported as a fixed Binder bound.

The review also independently derived the factor \(1/2\) in the real-field source-erasure estimate. With \(w_s=w\mathbf1_{A^c}+s w\mathbf1_A\), the nonnegative-ray GHS bound is applied to \(G w_s\), not to the larger vector \(Gw\) at every interpolation point. Therefore

\[
\log L_H(h;w)-\log L_H(h;w\mathbf1_{A^c})
\le h^2\int_0^1\sum_Aw_z(Gw_s)_z\,ds
=\frac{h^2}{2}\operatorname{Dir}(A).
\]

Both normalized pressure ratios in DG16 lie in \((0,1]\) for real \(h\ge0\). The square remains inside the original \(Q\) expectation. Factoring the ratio and using \(1-e^{-x}\le x\) gives DG19–DG21, with error at most \(2t^2J_H\). The first-current version loses the square and has error at most \(t^2J_H\); its domination uses the actual coupling \(T\subseteq K\). These arguments do not provide a complex-ratio estimate across zeros.

## 4. Connected padding

For a nearest-neighbor connected \(K\) meeting \(B_r(z)\), either all of \(K\) lies in \(B_{2r}(z)\), so the retained first mark is there, or a path crossing the annulus contributes at least \(r\) distinct occupied vertices. This proves the event bound DG23 without an assumption on typical path length.

The first term pays \(O(r^3)/r\) times the exact occupation bound. The second uses the correct marginal \(p\le C_f/N^3\). Consequently

\[
E_Qp(K^{[r]})\le C_f\left(\frac{r^2\chi_n}{N^3}+\frac{r^3}{N^3}\right)
\]

is uniform for integer \(1\le r\le N\), and tends to zero for \(r=o(\sqrt N)\). The manuscript correctly applies this only to source erasure on the tube. The exact current deletion formula is not valid for an arbitrary padded set merely because it contains \(K\).

## 5. A root proposal rejected during review

An early root proposal attempted to lower-bound deletion loss by the Gaussian linear predictor \(F_A^TG_A^{-1}F_A\). The author independently caught the reversed comparison before adoption. Conditioning on \(\sigma_A\) produces arbitrary mixed boundary fields, so the applicable DSS covariance maximum gives

\[
E\operatorname{Var}(M\mid\sigma_A)\le V_{H\setminus A}(w).
\]

Thus deletion is the predictor variance **minus** a nonnegative conditional-covariance suppression, as in DG27. The lower bound on predictor variance points the wrong way for the proposed conclusion. The review checked both dimer calibrations algebraically: with \(\tanh J=1/2\) and source \((1,1)\), deletion equals \(2\), whereas the linear predictor equals \(9/4\); with source only on the surviving vertex, deletion equals zero and the predictor equals \(1/4\). Hence even a general positive prefactor cannot repair the desired lower comparison.

This rejected proposal is retained as a failure record. No capacity lower bound is a premise of the accepted results.

## 6. Two-point occupation and limit order

The review reconstructed both path flips in DG30–DG31, including repeated labels. The additional all-four-connected indicator must remain after the second flip. Dropping it and applying the four-point upper bound produces the extra \(G_{zt}^2\) term in DG32. A pure bound by \(G_{zt}F_zF_t/V\) is not established. Combining an unproved removal of that term with the rejected predictor comparison would create two independent gaps.

For fixed real \(N\), the source has finitely many values and its spin moments converge under free outer exhaustion. The varying normalized field converges as well. The expectation \(J_H\) is a finite sum of convergent correlations. These facts justify the directed liminf/limsup interval in DG33; they do not prove convergence of the nonlocal deleted graph, or even of the complement expectation at a fixed \(N\). Only after the outer bounds are stated is \(N\) taken to infinity. The interval width then vanishes.

## 7. Verification boundary

The final revision corrected inline math delimiters and two spacing commands, clarified distinguishable-coloring weights, and restricted the actual-model graph scope. The core displayed formulas were unchanged. The root inspected the revised sections after independently checking the original full argument.

The prior GG8/GR17 deletion proof, finite GHS and DSS inputs, and batch-03 boundary/sliding estimates retain their existing source audits. No claim of a fresh full-paper review is made for those dependencies. The current peer 3.3.4 source-prior localization was read by the author for intake only and is not a premise here. No old calibration was rerun; the new steps are finite analytic identities and deterministic inequalities with explicit checks above.

The next genuine input is a positive lower estimate for the surviving complement covariance or pressure response under this exact original current law. The current manuscript locates that input and rules out several inadequate replacements; the complete conformal-limit target remains unresolved.
