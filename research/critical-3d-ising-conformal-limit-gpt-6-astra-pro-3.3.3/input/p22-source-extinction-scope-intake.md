# P22 two-color extinction: scope intake for the original stopped-core gap

Unit: Ising 3.3.3. Read-only intake of Ising 3.3.1, fixed at commit \(\mathtt{270a51cc4d694e9473bfcdac0670a0fbf13ffb99}\). This is a source assessment and continuation record, not an additional independent review of P22.

**Finding.** P22 provides two exact response budgets in the same original SP stopping law, an explicit remaining-graph bridge factorization, and a genuine proof paying the critical unbounded response tail at every fixed source scale. It does not provide the original-\(G\) hard-pin energy bound required by SPC, a vanishing estimate for SPC's \(\varepsilon_T\), or a positive capacity/retained-potential mean for the actual stopped active pool. Its companion trial gives a useful denominator estimate while retaining the missing numerator explicitly.

## 1. Exact sources and what was read

The canonical prefix at the fixed commit is
\(\mathtt{research/critical\text{-}3d\text{-}ising\text{-}conformal\text{-}limit\text{-}gpt\text{-}6\text{-}astra\text{-}pro/}\).
The unit identifies itself as Ising 3.3.1; the unnumbered directory prefix is retained.

| Label | Relative path | Bytes / LF | Git blob |
|---|---|---:|---|
| SE | work/ns-two-color-source-extinction.md | 25,476 / 475 | 856a4607086825f041d1aa055ded9d78caf8a3f5 |
| KS | work/killed-source-critical-passage.md | 17,637 / 146 | 4a6364627a0be2342d4c55373f211c8c0470926e |
| EP | work/retained-boundary-trial-memo.md | 14,425 / 234 | 3f613283827d2ca6fde54197caef8c2266edbd60 |
| Review | work/review-p22-source-extinction.md | 19,953 / 188 | 23795c8355781932c98aec06ca78db2b1530dc34 |
| Frontier | work/continuation-frontier-p22-2026-10-08.md | 11,981 / 108 | 52427d3acbd43db6aa67fb99b94b8803772f0f5b |
| Review ledger | input/peer-audits/p22-math-review-identities.json | 15,724 / 315 | cfa454d0b5e914845d1ee590fab8f48006fd524a |

All six were fetched in full through the GitHub plugin. Exact UTF-8/Git identities were matched against the file response and the complete 4,825-entry tree. The actual commit object identifies tree \(\mathtt{03dcbb02a7eddbfcbdf0dc3a42f6e9d4911edad1}\); that exact untruncated tree was also retrieved and its entries matched the initial ref-based tree request.

All three mathematical manuscripts and the whole review were read, totaling 1,043 LF. Frontier 108 LF and review ledger 315 LF were also read completely. The ledger binds the same final SE/KS/EP blobs shown above; its historical “unpublished at review time” fields are not descriptions of the present fixed-commit state.

The earlier SP manuscript at this pin is still blob \(\mathtt{53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5}\), identical to the complete 278 LF source previously read for SPC. That prior read is reused honestly; it was not performed again in this intake. No new full read of the ADS paper, critical-rooted ancestry, diagnostic code, or diagnostic output is claimed. P22's own review and its source-depth declarations were read as such; they do not become this reader's primary-paper or checker audit.

## 2. Same law, with two different kinds of observables

SE uses the same original SP experiment: ordered marks with probability \(w_aw_bG_G(a,b)/V\), a sourced first current, an independent vacuum second current, and the deterministic synchronous parity query to the first time both original residual boundaries are empty. The shared query orders are fixed in advance. \(H_\beta\) and \(D_\beta\) are the actual residual graph and active pool from that experiment.

In particular there is no law mismatch between SE's final \((H_\beta,D_\beta)\) and the SP inputs to SPC. The distinction is between the observables. P22's response
\[
 R_{j,k}=\sum_{x,y}w_xw_y\,
 \frac{\mathcal Z_{S_{j,k}\triangle x\triangle y}(H_k)}
      {\mathcal Z_{S_{j,k}}(H_k)}
\]
uses the current's actual residual source set. For nonempty sources it is a nonnegative parity-partition ratio, not a variance or conditional prediction energy under a positive spin measure. Its denominator can be very small. The second color must retain its actual residual sources after each query; its initially vacuum state cannot be reset at later times.

SPC's missing quantity instead is
\[
 b_G=\frac1V E_\mu\mathscr P_G(A_\beta),
 \qquad
 \mathscr P_G(A)=E_G\!\left[E_G(X_w\mid\sigma_A)^2\right],
\]
with the original zero-field spin law on \(G\). The known SP budget controls the corresponding prediction in \(H_\beta\). SE does not equate either of these to \(R_{j,k}\).

## 3. What SE actually proves in the original probability space

The parity edge recurrence retains a nonnegative mass whenever an original completion denominator becomes zero but the source-shifted numerator remains positive. Keeping that mass as \(\mathcal L_{j,k}\), rather than canceling a \(0/0\) branch, gives
\[
 E[R_{j,k+1}\mid\mathcal F_k]=R_{j,k}-\mathcal L_{j,k}.
\]
The compensated processes are finite-horizon martingales on a finite graph. For connected initial \(G\), with \(\mathcal X_j=\sum_{k<\tau}\mathcal L_{j,k}\) and \(\ell_\beta=1-V_{H_\beta}(w)/V\), SE7–SE8 give
\[
 \frac{E_\mu\mathcal X_1}{V}=2-2\delta+E_\mu\ell_\beta,
 \qquad
 \frac{E_\mu\mathcal X_2}{V}=E_\mu\ell_\beta\le\delta.
\]
The first initial expectation is \(\langle X_w^4\rangle/V\); the second is \(V\). Repeated marks, including an immediately stopped \(a=b\) branch, retain their original mixture weights. On a disconnected initial graph, SE19–SE20 subtract
\[
 I_G/V=2\left(1-\sum_CV_C^2/V^2\right)
\]
from the first normalized budget. This correction concerns missing initial source mass. It vanishes for the connected initial critical boxes, without implying that terminal residual graphs are connected.

Only an edge that is a bridge of the **current remaining deterministic graph** contributes extinction. At such a bridge \(uv\), split into \(U,W\), the exact factors are
\[
 \mathcal L_j
 =2t^{\,1-2r_j}
   F_{U;B_{j,U}}(u)F_{W;B_{j,W}}(v),\qquad t=\tanh J,
\]
where \(r_j=|S_j\cap U|\bmod2\) and
\(B_{j,U}=(S_j\cap U)\triangle r_j\{u\}\), with the analogous \(W\) set. These source-inserted potentials keep all residual normalizers.

For the ordinary variance decrement \(\Delta_k\), SE13–SE15 give
\[
 \Delta_k=2tF_U(u)F_W(v)\le\mathcal L_{j,k}
 \quad\text{at a bridge},\qquad
 E\sum_{\mathrm{nonbridge}}\Delta_k
 =E\sum_{\mathrm{bridge}}(\mathcal L_{2,k}-\Delta_k).
\]
The GKS direction is a lower bound on source-inserted response, not an upper payment for it.

When both anchored source sets agree between colors on both sides, the loss ratio is one of \(t^2,1,t^{-2}\). Removing these matched bridges leaves the genuine bound
\[
 V^{-1}E\sum_{\mathrm{unmatched\ bridges}}\mathcal L_{1,k}
 \ge 2-(1+t^{-2})\delta.
\]
This is a positive **weighted response mass** on a vanishing-\(\delta\) sequence. No uniform upper bound on the weights or on their tails is given. It cannot be converted to a probability, a count of useful bridges, a spatial flux, or a retained-capacity mean without another estimate.

The analytic path family in SE21–SE24 directly calibrates this distinction under the complete original pair mixture: \(q_\beta\le C_t/(N+1)\) for every record and \(\delta_N\le C_t'/(N+1)\), while \(E\mathcal X_1/V\to2\). A single legal long-source pair has an exponentially large same-bridge response ratio and an exponentially small original pair weight. This is a general finite-graph obstruction to the strong inference from clock mass alone; it is not a three-dimensional critical counterexample.

## 4. KS pays a real fixed-scale tail, with the source change kept explicit

KS does more than cite total-variation localization of the original record. For fixed \(a,b,x,y\), it uses the changed two-current laws
\[
 P^{ab\triangle xy,\,0}
 \quad\text{or}\quad
 P^{ab,\,xy},
\]
but runs the same rule driven by the **original** nominal charges \((ab,0)\). It kills a changed-source trajectory upon its first originally infeasible branch. The changed source law is a proof device, not a substitute original experiment for evaluating \(q_\beta\).

Its fixed-prefix identity KS5 is
\[
 E_{P^{ab,0}}[1_{\{\tau>n\}}R_n^{(j)}]
 =\sum_{x,y}w_xw_y c_j(a,b;x,y)
   \widehat P_{abxy}^{(j)}(\text{alive after }n),
\]
where \(c_1=g(ab\triangle xy)/g(ab)\) and \(c_2=g(xy)\). The original-source-zero branches are exactly those removed by killing. The source-averaged coefficients become
\[
 \frac{w_aw_bw_xw_y}{V}g(ab\triangle xy),
 \qquad
 \frac{w_aw_bw_xw_y}{V}g(ab)g(xy),
\]
with finite total masses \(\langle X_w^4\rangle/V\) and \(V\).

The inherited critical double-vacuum result, finite-path parity tilts for fixed even sources, and finite local graph changes ensure that the relevant changed two-current components are finite. The nominal query can only visit incident edges of the finite odd components touching the original marks. Therefore the killed lifetime is almost surely finite. The summable coefficients make the displayed tail tend to zero. KS then identifies the limit of finite-volume drift expectations with the actual infinite-current cumulative drift; unbounded-response uniform integrability is not assumed.

The order is fixed physical marks/finite targets, genuine free outer boxes, full \(\ell^1\) Gaussian window at each fixed real scale, and only then a growing-scale question. There is no scale-uniform tilt constant, stopping-tail rate, or bound on the mean lifetime. The finite local deletion and bridge-feasibility tests stabilize at each fixed record.

This does not estimate SPC's three-current remainder. KS changes one of two currents and its source normalizer, while SPC retains the original sourced-plus-vacuum pair and adds a third independent sourced current sharing the original \(n_1\) in \(K_{13}\). Integrating away the vacuum, equating these laws, or applying KS's weighted tail as an original-\(\mu\) capture probability would change the experiment.

## 5. The actual stopped-pool trial and the still unpaid numerator

EP uses the legal record-measurable positive vector
\[
 a_\beta=1_{D_\beta\cap U}G_{H_\beta}w,\qquad
 S_\beta=\sum_{z\in D_\beta\cap U}(G_{H_\beta}w)(z)^2,\qquad
 T_\beta=V_{H_\beta}(a_\beta).
\]
The exact trial and Cauchy–Schwarz give
\[
 E q_\beta\ge\frac{(E S_\beta)^2}{V E T_\beta}.
\]
From the complete positive component \(K\) of the same original pair, EP uses only the valid inclusion \(D_\beta\subset\mathcal N_1(K)\) and its two-visit upper bound. With \(B_*=\Delta_*+1\), \(\tanh J_e\ge t_*>0\), it obtains
\[
 E T_\beta\le\frac{C_*}{V}
 \sum_{z,y\in U}G_G(z,y)^2F_G(z)^2F_G(y)^2,
 \qquad C_*=2B_*^2t_*^{-4}.
\]
This is a denominator upper bound. The first visit of the full \(K\), its macroscopic mass, or a bound on that denominator cannot replace the active-pool retained mass \(E S_\beta\).

The actual loss split is \(E S_\beta=\mathcal A_U-\mathcal L_U\), with
\[
 \mathcal L_U\le (2M_U/b_U)V\delta,\qquad
 M_U=\sup_UF_G,\quad b_U=\inf_Uw>0.
\]
For the stated centered \(O(L)\) Gaussian window and conditional \(\chi_{8L}\) comparisons, this costs a relative factor of order \(L^3\delta_L/\chi_{8L}\) against a candidate \(\chi_{8L}^3\) mass. Merely assuming \(\delta_L\to0\) does not pay it. The necessary retained mass and adequate bubble ratio remain separate premises.

EP12's repeated-source contribution is exact and positive,
\[
 E[q_\beta;a=b]=V^{-2}\sum_z w_z^2F_G(z)^2
 =\sum_z\rho(z)^2\asymp L^{-3}
\]
for the full critical Gaussian source. The last comparison uses the Gaussian convolution and its spectral positivity, not a critical exponent. This is a vanishing microscopic contribution; it is not a lower bound of constant order, and not an upper bound on the total capture.

The specifically cubic observation that a remaining bridge after finitely many edge removals cuts off a finite side is retained as a possible direction. The finite side's edge boundary lies in the queried set plus the bridge. P22 provides no quantitative conversion of its source-normalizer amplification into the terminal actual-pool capacity or energy.

## 6. Decision for Ising 3.3.3

P22 supplies a correctly normalized new clock and a proved critical no-loss identity that may support a future spatial truncation argument. It does not currently reduce the unpaid quantity in SPC8 or SPC12. A useful next proof would have to control the tails and spatial location of that clock in the original law, and then charge a positive part to the final retained potential or capacity. A weighted clock lower bound alone is insufficient.

The source intake records no newly closed positive native, capture, or thermal floor. It leaves the original-\(G\) \(b_G\), the unconditioned \(\varepsilon_T\), and the actual stopped-pool capacity/retained-potential lower input open. No additional independent-review vote is attached to this assessment; P22's own full nonauthor review remains the review of those manuscripts.
