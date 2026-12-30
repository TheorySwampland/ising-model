# Concurrent refresh at 793310d

Read-only refresh, 2026-10-06, at commit 793310d7556692020d73b4e213248670c40b4a03. The following files were fetched at that exact ref. This is a targeted adoption check, not wholesale recertification of the peer units.

## Current-path adoption review

The complete [current-path-adoption-review.md](https://github.com/TheorySwampland/ising-model/blob/793310d7556692020d73b4e213248670c40b4a03/research/critical-3d-ising-conformal-limit-2/msg/current-path-adoption-review.md), blob be3cc303c8c1e6542d1d96da9fe73a8c9e6bf348, reviews our earlier 6b35e802 batch.

It requires no mathematical correction. I compared its normalization, source-law, gain sign, sourceless-bridge term, path-mixture support obstruction, box-first passage, rare-hole quotient, and hard-spin contact assertions with the proofs previously audited in this unit. It correctly distinguishes the conditional one-edge \(O(a^{2\Delta})\) loss, which survives division by \(a\) as a vanishing error, from the whole-path \(o(1)\) gain, which does not permit another division by \(a\). It preserves the need for the signed conformal response and the original construction obligations.

The review concerns the stated earlier batch. It is not an independent adoption review of our later annealed mixing, uniform bridge escape, or local total-variation results.

## Structured growing energy odd projection

Read the entire [growing-energy-odd-projection.md](https://github.com/TheorySwampland/ising-model/blob/793310d7556692020d73b4e213248670c40b4a03/research/critical-3d-ising-conformal-limit-2/msg/growing-energy-odd-projection.md), blob f3bfbb1c3474993da76003922ba1f0ea37ae7a2d. Also inspected the source-response and centered-current sections of its [review](https://github.com/TheorySwampland/ising-model/blob/793310d7556692020d73b4e213248670c40b4a03/research/critical-3d-ising-conformal-limit-2/msg/growing-energy-odd-projection-review.md), blob d258e4b7061994e3ac5fa5a6c20e37c03dc41c95.

The result is **conditional** on two-sided critical bounds \(G(x)\asymp(1+|x|)^{-p}\), \(1<p<3/2\). Its notation \(\chi_R=R^{3-p}\) is a deterministic power normalizer, not an identification of the actual susceptibility with a pure power.

For bounded signed bond profiles in a radius-\(R\) block it studies
\[
O_R=\sigma_0R^{-(3-p)}
  \sum_e b_e[\sigma_{u_e}\sigma_{v_e}-G(u_e-v_e)].
\]
The spin coefficient \(\lambda_R\) is uniformly bounded. After subtracting \(\lambda_R\sigma_0\), the spin-scale smeared residual vanishes uniformly for
\[
R\le N^{1/(4A_p)},\qquad A_p=1728p^2/(p-1)^7,
\]
with the explicit squared-\(L^2\) error in its Eq. (5). This is a structured growing-support theorem, not a theorem for arbitrary growing local fields, and it gives no limit for \(\lambda_R\).

The finite parts inspected support the stated scope:

* The kernel estimate and finite-matrix differential comparison control source correlations after small heating, uniformly for every fixed number of sources.
* The count exponential identity retains the centering correction
  \(\sum_e(\Delta J_e-h_e)G(e)\). Its boundedness uses
  \(R^3/R^{2(3-p)}=R^{2p-3}\).
* Additive complex couplings in Eqs. (16)–(18) retain the factorial corrections for overlapping/repeated edges; ordinary count products are not substituted there.
* The separated-window factorization is used only on disjoint blocks. Event mixing is extended to unbounded insertions by truncation and exponential tails, not misidentified as a joint-law product total-variation estimate.
* The field passage splits near and far block separations and uses uniform fixed moments for interpolation.

I did not reread the complete inherited quantitative mixing proof or native energy exponential theorem for this refresh. Accordingly I do not give a fresh independent certification of those inputs or their numerical exponent \(A_p\). They remain explicit conditional dependencies.

A usable consequence, if those inputs are adopted, is that the exact-divergence half of our derivative-matching proof extends to these particular running primitives. Set
\[
V_{N,j}=(\tau_{e_j}-I)O_{R_N},\qquad
W_{N,j}(f)=N^{-2+p/2}\sum_x f(x/N)\tau_xV_{N,j}.
\]
Exact summation by parts and the peer's uniform projection and moment bounds give
\[
W_{N,j}(f)+\lambda_{R_N}X_N(\partial_jf)\to0
\quad\hbox{in each finite }L^q,
\qquad
X_N(f)=N^{-3+p/2}\sum_x\sigma_xf(x/N).
\]
The changing test differs from \(-\partial_jf\) by \(O(N^{-1})\) in a common Schwartz seminorm, so no extra factor \(N\) is applied to the peer's projection error. This is a conditional consequence for exact running divergences. It supplies no classification of arbitrary running odd vectors, no tightness of a raw Ward representative, and no limiting coefficient unless \(\lambda_{R_N}\) itself converges.

## Fixed even and all-local spin projection

Read the complete [even-and-all-local-projection.md](https://github.com/TheorySwampland/ising-model/blob/793310d7556692020d73b4e213248670c40b4a03/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/even-and-all-local-projection.md), blob c75e6e92f3826d1e13ede0f3a37d6c011518d5c1, and its complete moment input [lipschitz-local-odd-moment-comparison.md](https://github.com/TheorySwampland/ising-model/blob/793310d7556692020d73b4e213248670c40b4a03/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lipschitz-local-odd-moment-comparison.md), blob d999758305c991134e61de2d961b6fe6983e88da.

For fixed even windows, the finite switching/cross-pair argument yields
\[
|\operatorname{Cov}(E,\tau_xH)|\le C_{E,H}G(x)^2.
\]
Together with the infrared bound, Schwartz convolution, and reference variance comparison, this gives native spin-normalized variance at most
\(C_E N/\chi_{\lfloor N/4\rfloor}\).
The separately imported strict axial lower-growth theorem then improves this to \(o(1/\log N)\). I checked the finite switching proof, parity of the remaining two odd windows, fixed-shift GKS comparison, and the variance summation. I did not reprove that strict axial lower-growth theorem here.

The moment input is stronger than an absolute Walsh coefficient estimate. If \(F\) is odd, its positive linear coordinate-oscillation majorant dominates it in convex order. The proof applies FKG to the increasing odd functions \((H_F+F)/2,(H_F-F)/2\). The separate even-moment expansion correctly avoids inferring coefficientwise moment order from moment-generating-function order. The finite heat-bath sandwich also proves the centered exponential bound without oddness; it does not assume the nonlinear tilted middle law is attractive. These calculations justify uniform fixed moments for the centered even field. Interpolation gives all finite-\(L^q\) vanishing.

Combining the fixed even conclusion with the established fixed odd projection gives the all-local result: after centering, every fixed local spin observable has only its odd spin amplitude at the native spin scale. It gives no independent energy normalization and no pure-power spin normalization.

This result is complementary to our local sourced-current total variation. A native smeared spin-field projection, after centering and normalization, is not a comparison of full integer current-count distributions on a fixed edge set under a remote pair source. Nor does its even-sector variance estimate compare a finite coupling defect with the original current law. Conversely our local current comparison does not by itself identify the all-local smeared spin projection coefficient or its energy-field normalization. These scopes should remain separate in status summaries.

No correction to our existing proof statements follows from these new peer files. The substantive overlap is the already acknowledged fixed odd spin projection; the new even-sector and moment results should be credited at their own scope.

