# Fourth-batch metric-to-field response handoff

Date: 2026-10-09. Author: /root/weyl_contact.
Main proof: [metric-field-response.md](../work/metric-field-response.md), MF1–MF25.
Status: author proof and exact local checks complete; [independent review](../work/review-metric-field-response.md) by /root/exchange_stress reconstructs and approves MF1–MF25. Main direction frozen. The author's readback added only the explicit clarification that even-anchor restriction uses the full μ translation family, not an e_3-invariance of ν. No old manuscript, shared index or other unit was modified; no commit or publication was performed.

The principal new statement is a weak-field equivalence for an actual smooth NN metric source:
\[
B_a=\sum_{\{x,x+e_i\}}q_i(a(x+e_i/2))\sigma_x\sigma_{x+e_i},
\qquad \sum_iq_i(z)=0 .
\]
Let M_a=E[B_a|all odd sites] and I_a=B_a−M_a. For every fixed overlapping Schwartz field product F_a, under the original field moments,
\[
|\mu(I_aF_a)|
\le C\bigl[|b_a|a^{-3/2}\sqrt{\log(2/a)}+b_a^2a^{-3}\bigr]\to0 .
\]
Hence the original pair-path linear response is Cov(M_a,F_a)+o(1). M_a remains the actual, explicit higher-spin predictor. It is not claimed to vanish.

For every bounded measurable |H_a(O)|≤1, the same estimate for
μ[I_aH_a exp(iΦ_a(f))] is unconditional and uniform in H_a. Arbitrary finite joint characteristic functions are included. At b_a=c a^{3−Δ}, 1/2<Δ<1, the two errors are a^{3/2−Δ}sqrt(log(2/a)) and a^{3−2Δ}.

The new source bound is for a six-neighbor spin-odd observable g that is odd under the two diagonal site reflections with normals e_i−e_j and e_i+e_j:
\[
\operatorname{Var}\sum_xc_xg_x
\le C_g\log(2+R)\sum_x|c_x|^2
\]
for arbitrary signed coefficients supported in a cube of diameter O(R). The two-coset/matrix slicing geometry is the one independently reviewed in the previous batch, but the final line kernel is now O(1/|n|), because every pairing of two odd spin groups has a cross-group pair. This costs a finite-support logarithm, not a global bounded covariance multiplier.

For the original innovation's field contact, g=(1−m²)(S_i−S_j). Exact flip integration by parts gives the one-field term bΣ f g and all k≥2 overlapping collisions with coefficient (−1)^{k+1}2^{k−1}b^k. The latter total O(b²a^{-3}). Actual midpoint errors are O(a) in a fixed odd Walsh basis; the general O(R²) odd-composite Schur bound pays them without a false pointwise volume estimate.

There is a finite nonlinear result for the genuine fixed-record action
\[
d\widehat\mu_{a,s}
=e^{sB_a-U_{a,s}}d\mu,\qquad
U_{a,s}=\sum_{x\in E}[\log\cosh(\beta H_x+sA_{a,x})-\log\cosh(\beta H_x)].
\]
Its odd marginal is exactly the original ν. The full physical pair law instead has odd marginal proportional to e^{U_{a,s}}ν; the two laws are explicitly distinguished.

Under this fixed-record action, all nonscalar conditional-field components can be removed with the same small bound. The surviving predictor is the cubic average
\[
\bar m_{s,x}=\frac16\sum_{\pi\in S_3}
\tanh\bigl(\beta H_x+s\sum_iq_i(ax)S_{\pi(i)}(x)\bigr).
\]
It lies in the explicitly listed four-dimensional cubic scalar odd sector (degrees 1,3,3,5). Parameter-dependent local functions are expanded into fixed reflection-character bases before using signed variance; no covariance stationarity is assumed for a varying source.

The characteristic derivative MF22 retains the actual bounded conditional-characteristic multiplier C_{a,s}. It does not multiply an uncontrolled scalar derivative by a merely small phase replacement. Tracelessness makes the scalar derivative zero at s=0, yielding
\[
|\widehat\mu_{a,s}[H_a e^{i\Phi_a(f)}]-\mu[H_a e^{i\Phi_a(f)}]|
\le C[|s|\epsilon_a+s^2|b_a|a^{-5/2}] .
\]
Thus a sufficient shrinking window is s_a=o(a^{(Δ−1/2)/2}). At a fixed nonzero parameter the scalar predictor is retained, and no field-invariance conclusion is asserted.

The exact [checker](../check/metric_field_response.py) and [JSON](../check/metric_field_response.json) pass with Fraction arithmetic throughout: ranks 13/4/9 and rank 9 of the transposition ranges; double-reflection odd rank 6; 192 reflection/flip tests; 64 cubic derivative cancellations; 64 scalar reconstructions; 512 complete overlap contact identities, including 128 pure-spin even-power cancellations; and 64 normalized kernels of a genuine seven-vertex free NN star. The finite anisotropic pair interpolation has nine distinct odd likelihood ratios, explicitly distinguishing it from fixed-record resampling. No finite check substitutes for the RP, IR or continuum estimates.

Prior peer decomposition/pressure files were reread at pinned baseline 3a3508a4335e81173eb42b3517cce6b2e4fddad2:
- [3.3.5 metric-pressure-response.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/metric-pressure-response.md), blob fcfc1420c0bf9fe2a6a4f53d795db6b4a767b267.
- [3.3.5 metric-predictor-response.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/metric-predictor-response.md), blob 84ebed7ba02a307205b3fb12d39a91d4fc56560d.

Their conditional projection is credited. Their pressure, critical-uniqueness and inherited stress-variance theorems are not premises. The remaining actual pair-response budget lies in M_a and its changing retained marginal, not in the contact already paid here.

