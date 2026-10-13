# Batch 042 — Quantitative mixed DLR identity for Gaussian dilation

**Ising 3.3.7 · 2026-10-13 UTC.** Authors: **root + audit033**. Sole full noncontributor reviewer: **peer032**. All eight sections, QMS1–39 and proofs received scoped **PASS**, actually read and accepted by both authors, without required revision. Publication is not asserted.

The original three-dimensional non-Gaussian conformal-limit problem remains **OPEN**.

## 1. The result and its precise increment over prior work

For the original critical zero-field nearest-neighbor free Ising state, take the exactly variance-normalized lattice Gaussian spin source \(Y_N\), its actual dilation derivative \(R_N=\partial_{\log N}Y_N\), and the normalized single-site DLR force \(T_N\) defined below. Uniformly for **every real \(N\ge1\)**,
\[
|\kappa_4(T_N,R_N,Y_N,Y_N)|\le C/N.
\]
Consequently, writing \(B_N=3-\mathbb EY_N^4\),
\[
\left|\partial_{\log N}B_N-
4\,\mathbb E[(T_N-Y_N)R_N(Y_N^2-1)]\right|\le C/N.
\]
There is no H2, scaling exponent, Gaussian tangent or density hypothesis. The force can be replaced by its conditional expectation given the **joint pair \((Y_N,R_N)\)**, without adding observation noise.

The new content is the mixed cubic identity, exact contact/jump correction and unsmoothed joint-force interface. The \(N^{-1}\) even-local rate, scalar Stein estimates, Gaussian spectral method, current response and integrable entropy error are prior achievements. The force has no proved sign or absolute-integrability bound; Binder convergence and positivity remain open.

## 2. Original physical law and exact normalization

Each unordered physical edge has exponent coefficient \(\beta_c\). With six neighbors per site,
\[
m_x=\tanh\!\left(\beta_c\sum_{z\sim x}\sigma_z\right),\quad
D_x=\sigma_x-m_x,\quad v_x=1-m_x^2,\quad \nu=\mathbb Ev_0,
\]
and \(\operatorname{sech}^2(6\beta_c)\le\nu\le1\). The instantaneous local even density is \(b_x=1-\sigma_xm_x\), with \(\mathbb Eb_x=\nu\) and \(|b_x|\le2\). It is not pointwise equal to \(v_x\).

For real \(N\ge1\), set
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
V_N=\mathbb E(w_N\cdot\sigma)^2,\quad
a_x=w_N(x)/\sqrt{V_N},\quad Y_N=a\cdot\sigma.
\]
Put \(q_x=|x|^2/N^2\), \(k_N=\frac12\partial_{\log N}\log V_N\), and \(r_x=(q_x-k_N)a_x\). Then \(R_N=r\cdot\sigma\) is the actual derivative of the same random source, and \(\mathbb E[Y_NR_N]=0\).

The force uses
\[
A_N=\sum_xw_N(x)^2,\quad S_N=A_N/V_N,\quad
d_N=\nu S_N,\qquad T_N=\frac{\sum_xa_xD_x}{d_N}.
\]
The denominator \(d_N>0\) may be small. Gaussian \(\ell^1\) summability gives bounded variables at each fixed scale, with no uniform bound on \(T_N\).

## 3. Uniform dilation moments and local-density fluctuations

Positive definiteness of the original two-point function gives a probability spectral measure \(\rho\) with
\[
V_N=\int|\widehat w_N(p)|^2\,\rho(dp),\qquad
\widehat w_N(p)=(2\pi)^{3/2}N^3
\sum_{\ell\in\mathbb Z^3}e^{-N^2|p+2\pi\ell|^2/2}.
\]
Every Poisson term is retained and nonnegative. Therefore \(\widehat w_{cN}\le c^3\widehat w_N\) for \(c\ge1\), and \(V_{cN}\le c^6V_N\). The Fourier derivative bounds \(\dot V_N\le6V_N\), while \(G,w_N,\dot w_N\ge0\) in real space give \(\dot V_N\ge0\). Thus
\[
0\le k_N\le3,\qquad V_{\sqrt2N}/V_N\le8
\]
at every positive real scale. This is an exact comparison, not an inference from an infrared upper bound.

The bound \(|r_x|\le Cw_{\sqrt2N}(x)/\sqrt{V_N}\) gives \(\operatorname{Var}R_N\le C\), using a positive-coefficient majorant. Finite GKS and Lebowitz inequalities, with parity-reduced repeated labels, then give
\[
\mathbb EY_N^4\le3,\quad
\mathbb E[R_N^2Y_N^2]\le C,\quad
0\le B_N\le2,\quad \|Y_N^2-1\|_2\le\sqrt2.
\]
The two signed \(r\)-coefficients are bounded absolutely before applying the positive-source four-point pairing bound.

The original-model infrared input is \(G(z)\le C(1+|z|)^{-1}\), in the \(d>2,\beta\le\beta_c\) scope of ADC v4 (5.36)–(5.37). The H2-independent finite two-switching part of own LES033 gives two cross-pair factors for separated even monomials. A finite signed Walsh expansion of \(b_x\), with bounded overlapping contacts handled separately, yields
\[
|\operatorname{Cov}(b_x,b_y)|\le C(1+|x-y|)^{-2}.
\]
No three-dimensional absolute summability is assumed. For signed \(p\), splitting at radius \(N\) gives
\[
\operatorname{Var}\!\left(\sum_xp_xb_x\right)
\le C\bigl[N\|p\|_2^2+N^{-2}\|p\|_1^2\bigr].
\]

Define \(\Gamma_1=\sum a_x^2b_x/d_N\) and \(\Gamma_r=\sum a_xr_xb_x/d_N\). The exact cancellation is
\[
\frac{a_x^2}{d_N}=\frac{e^{-q_x}}{\nu A_N},\qquad
\frac{a_xr_x}{d_N}=\frac{(q_x-k_N)e^{-q_x}}{\nu A_N}.
\]
Thus the possibly large \(V_N\) disappears algebraically. Gaussian lattice sums give \(A_N\asymp N^3\), bounded absolute \(\ell^1\) norms of both normalized weights, and squared \(\ell^2\) norms \(O(N^{-3})\). If \(h_N=\sum a_xr_x/S_N\), then
\[
\mathbb E\Gamma_1=1,\quad \mathbb E\Gamma_r=h_N,\qquad
\|\Gamma_1-1\|_2+\|\Gamma_r-h_N\|_2\le C/N.
\]
The rate is the old even-local mechanism, now applied with the exact mixed signed weights and denominator.

## 4. The mixed cubic identity and its contact terms

The single-site DLR calculation is
\[
\mathbb E[D_xF]=\mathbb E[v_x\delta_xF],\qquad
\mathbb E[b_xF]=\mathbb E[v_x(F_++F_-)/2].
\]
Write \(Y=U_x+a_x\sigma_x\), \(R=W_x+r_x\sigma_x\). Direct evaluation at \(\sigma_x=\pm1\) gives
\[
\delta_x(RY^2)=2a_xU_xW_x+r_x(U_x^2+a_x^2).
\]
Applying the second DLR identity to \(Y^2\) and \(RY\), then summing the first identity with coefficient \(a_x\), proves the exact formula
\[
\mathbb E[TRY^2]=\mathbb E[\Gamma_rY^2]
+2\mathbb E[\Gamma_1RY]
-2\frac{\sum_xa_x^3r_x}{S_N}.
\]
The coefficient two and its negative sign are discrete jump corrections, not a continuous chain rule.

The linear identities are \(\mathbb E[TY]=1\) and \(\mathbb E[TR]=h_N\). Since the sources are centered, \(\mathbb EY^2=1\) and \(\mathbb E[RY]=0\),
\[
\kappa_4(T,R,Y,Y)
=\operatorname{Cov}(\Gamma_r,Y^2)
+2\mathbb E[(\Gamma_1-1)RY]
-2\frac{\sum_xa_x^3r_x}{S_N}.
\]
The first two terms are \(O(N^{-1})\) by the preceding density and moment bounds. The last satisfies
\[
\left|\frac{\sum a_x^3r_x}{S_N}\right|
=\frac1{V_N}\frac{|\sum(q_x-k_N)e^{-2q_x}|}{A_N}
\le C/V_N\le CN^{-3},
\]
because \(V_N\ge A_N\ge cN^3\). This establishes the mixed cumulant estimate.

Only finite physical spin moments pass through free-box exhaustion. Source polynomials and density sums pass by deterministic \(\ell^1\) tails at fixed \(N\), keeping the original \(\nu,V_N,d_N\) fixed. No nonlocal current-event convergence or uniform-in-scale truncation claim is needed.

## 5. Joint force, sharp integrated error and convergence equivalence

Differentiation at the fixed original law gives \(\dot B_N=-4\mathbb E[R_NY_N^3]\). Consequently
\[
F_N:=\mathbb E[(T_N-Y_N)R_N(Y_N^2-1)]
=\kappa_4(T_N,R_N,Y_N,Y_N)+\dot B_N/4.
\]
The subtraction of \(1\) removes exactly \(h_N\), which need not vanish. Omitting it would leave an order-one contact.

The test \(R_N(Y_N^2-1)\) is measurable with respect to \((Y_N,R_N)\). Hence the force may be replaced by \(P_N=\mathbb E[T_N-Y_N\mid Y_N,R_N]\), without any density assumption. Conditioning only on \(Y_N\) does not suffice.

For all real \(M\ge N\ge1\),
\[
\left|B_M-B_N-4\int_N^M F_s\,\frac{ds}{s}\right|
\le C(1/N-1/M).
\]
The continuous unprojected expectation defines the integral without choosing conditional-expectation versions jointly in scale. The exact remainder \(\epsilon_N=\dot B_N-4F_N\) is absolutely integrable against \(dN/N\).

For a fixed starting scale, \(B_N\) therefore converges if and only if the **signed primitive** \(\int F_s\,ds/s\) converges. Its boundedness follows from \(0\le B_N\le2\). Neither boundedness nor this equivalence proves convergence or bounds total variation.

The new identities retain all aliases exactly. Their errors are the local-density \(O(N^{-1})\) fluctuation and \(O(V_N^{-1})\) jump; the old heat-flow alias correction is not a premise.

## 6. Source priority and actual reading boundary

The direct .3.2 comparison is fixed at commit **7ae1b559dda523210d29d6ce7c0ca5764bd082ad**. The complete [entropy/score note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-entropy-and-score.md), blob **543f20d59f014c964fbc96ef9c2c4fbc8fdf90af**, already contains the scalar cubic estimate and the fixed-noise formula
\[
\partial_t h_\varepsilon=j-k-
\mathbb E\operatorname{Cov}(T,R\mid Y+\varepsilon G_0)+\rho_\varepsilon,
\qquad \rho_\varepsilon\in L^1(dt).
\]
The present formula has a different observable and the unsmoothed joint projection. It does not claim the first integrable error.

The fixed variance/coercivity, signed-current response and signed-energy notes retain priority for exact Gaussian spectral analysis, native normalized connection response, and signed-gradient/raw-defect contraction, respectively. Own [spectral-bridge.md](../work/spectral-bridge.md) supplies the earlier scalar jump and instantaneous density; own [local-even-spin-scale.md](../work/local-even-spin-scale.md) supplies only LES13–18's assumption-free finite-current/Walsh part. The external IR source is [ADC v4](https://arxiv.org/html/1912.07973v4), not its four-dimensional triviality conclusion.

Audit033 actually read the whole fixed entropy, signed-current and signed-energy objects; its variance/SB complete reads and fresh adopted ranges, partial white-noise/smoothed-projection checks, and LES1–221 are specified in the handoff. Root separately read the whole entropy object and the necessary official ADC passage. Peer032 paid its own direct-source reads, precisely listed in review §2. No actor inherits another's source reading, pixels or old votes. All mathematics was hand-derived; only text and byte/hash tools were used.

## 7. Unpaid original objectives

There is no sign, decay or absolute-integrability bound for \(F_N\), uniform microscopic \(L^2\) bound for \(T_N\), scalar-to-joint projection replacement, or sign for the normalization drift. The old current and gradient comparisons remain unpaid.

Thus it does not establish H2, a positive limiting Binder defect, all-mesh covariance shape or law uniqueness, pure-power amplitude stabilization, full OS reconstruction or Möbius covariance. The narrow mixed interface is retained as a proved tool; it is not described as a drift-control breakthrough.

## 8. Frozen objects and completed review record

| Object | B / LF; Git blob |
| --- | --- |
| [Main](../work/quantitative-mixed-stein-dilation.md) | 25,269 /408; 4c52db4d0328a0b4608342136e6eb64f93589ae4 |
| [Complete review](../work/review-quantitative-mixed-stein-dilation.md) | 21,952 /186; e7cdc7408578accaab7d8cb32d6d5e2bf5b691d1 |
| [Final handoff](../msg/quantitative-mixed-stein-dilation.md) | 16,442 /112; 879662c30997c6ad869fff56e1bb93a0b110f896 |
| Preserved pre-handoff prefix | 13,744 /98; 2dbadfc534f6e3b905d21f0d45aaa1e3c304fa6b |

All four have 0 CR and a final LF. Full SHA-256 identities are in the handoff and review. Audit033 read the final whole main before the metadata/clock **02:46:04 UTC**, then the whole pre before **02:48:18**. Root separately read the whole main before **02:48:33** and pre before **02:49:11**.

Peer032's saved complete review readback and metadata preceded its clock **03:04:28**. Audit033 actually read review1–95/96–186, checked all three objects, and accepted at **03:05:15**; root independently read review1–100/101–186, checked the objects, and accepted at **03:05:31**. These are author acceptances, not extra review votes.

Only handoff LF99–112 was appended. Audit033 actually read that whole append, checked the exact original 98-line prefix and unchanged main/review, then obtained clock **03:06:32**. No future read of this report, commit or publication is pre-recorded here.

Peer032 separately reported an actual complete read of LF99–112, the final handoff/prefix98 and unchanged main/review identities, followed by clock **03:07:13**. This bounded acceptance check adds no vote and changes no file.
