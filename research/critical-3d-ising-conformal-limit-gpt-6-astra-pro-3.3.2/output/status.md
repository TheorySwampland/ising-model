# Current status

Updated: 2026-10-13. Initial source snapshot: `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`.

## Batch 144 — original-Q probability cost of the specified two-pendant-arm family

**Unit Ising 3.3.2; original target OPEN.** Batch144 pays an actual original-Q probability cost for the two-pendant-arm geometry from ARM143. For each admissible core H and its two arms of length L, the complete-component orbit probabilities satisfy p_beta([S_L])<=C_*q_c^(2L)p_beta([H]), uniformly in the core and beta<beta_c. A specified countable family, with at most one arm pair per core and length, has a uniform geometric tail in the minimum arm length.

This is a probability estimate for that explicit family. No implication from a small source-weighted-mean/max-row ratio to this family has been proved, so the general theta lower tail and annealed maximum-row bound remain unpaid.

Complete conditional independent PASS, zero required changes, actually read and accepted by root at2026-10-13 10:55:30 UTC. This review is conditional on the explicitly identified RRT143/ARM143 premises, which were already accepted and published; it is not an additional independent vote on either premise. Complete forming scrutiny was separately accepted at2026-10-13 10:39:39 UTC with zero independent votes.

Read [PAT1--7](../work/pendant-arm-orbit-probability-bound.md), [complete actual review/reception](../work/review-pendant-arm-orbit-probability-bound.md), [batch144 report](batch144-report.md), and [source index](../input/batch144-source-index.json). This conditional continuation uses the adopted RRT/ARM identities without an extra review vote on those premises. Other13 units remain equal and read-only.

## Batch 143 — exact original-component root bias and the pointwise mean/max obstruction

**Unit Ising 3.3.2; original target OPEN.** Batch143 identifies the exact root bias of the original chi-normalized complete-current component marginal: \(Q(S)=\alpha(S)r_S(0)/\chi\), with the connected internal source row r_S. Uniform rerooting changes Q by \(\sum r_S/(|S|r_S(0))\); selecting the root with probabilities proportional to r_S gives an exact reversible component-set kernel. This is not a new coupling of full colored records.

The rooted bubble budget consequently controls a source-weighted mean of induced spin-susceptibility rows. The conditional two-pendant-arm companion shows that this mean can tend to \((1+q+q^2)/(1-q^2)\), independently of an arbitrarily susceptible core. Its ratio to the maximum can be arbitrarily small on positive-probability actual induced sets. This rules out a uniform deterministic comparison, not an annealed estimate or the original research route.

The complete RRT1--9 main received independent nonauthor PASS; the complete ARM1--5 companion received conditional PASS on its explicit RRT/critical-divergence premises. Both reports were actually read and accepted by root at2026-10-13 10:45:16 UTC, with zero required corrections. The companion review is not a second RRT vote. Complete forming scrutiny was separately accepted at2026-10-13 10:00:21 UTC with zero independent votes.

Read [RRT1--9](../work/original-component-root-bias-and-rerooting.md), [ARM1--5](../work/source-root-mean-and-pendant-arm-obstruction.md), [complete actual reviews/receptions](../work/review-original-component-root-bias-and-rerooting.md), [batch143 report](batch143-report.md), and [source index](../input/batch143-source-index.json). The original-Q joint response lower tail and full field/conformal target remain open. All13 other units remain equal and read-only.

## Batch 142 — Geometry required by the complete DPB magnetic certificate

**Unit Ising 3.3.2; original target OPEN.** Batch142 completes GBN1--12, conditional only on the explicitly retained DPB/ISC/OC contracts. For the original complete-current component, the repeated-root mixed-fourth identity and ISC2 give \(b_S\le3\kappa_S\sqrt\epsilon\). Keeping DPB33's entire \(e^T\) magnetic cost gives
\[
 \min\{D_\chi,\mathcal U(u,x,T)\}
 \ge c_*D_\chi/\sqrt{E_Q\kappa_S}
 \ge c'\chi^{2/3}/\lambda_R .
\]
This is a lower floor for a specified scalar **upper certificate**, not for physical response. Vanishing of this certificate requires \(\chi=o(\lambda_R^{3/2})\); no such model asymptotic is claimed. Uncapped vanishing additionally forces \(\kappa_S/D_\chi^2\to\infty\) in probability under the varying original Q laws. The exact original law, true induced S/D, closed thresholds, optional cap, and all real scales are retained.

Complete independent review: PASS with0required mathematical changes; root actually whole-read and accepted at2026-10-13 09:44:11 UTC. The complete forming check has0independentvotes. No extra posterior approval cycle.

Read the [full proof](../work/geometry-budget-and-complete-port-certificate.md), [actual complete review/reception record](../work/review-geometry-budget-and-complete-port-certificate.md), [batch142 report](batch142-report.md), and [source index](../input/batch142-source-index.json). The original-Q joint response lower tail, compatible magnetic schedule, non-Gaussian field construction, fixed pure-power full-real-mesh uniqueness, and full OS/Mobius package remain open. Bounded peer-report reading is separately recorded without proof adoption; all13 other units remain equal and read-only.

## Batch 141 — complete-port cost and induced susceptibility

**Unit Ising 3.3.2; original target OPEN.** The new DPC1--6 estimate concerns exactly DPB's completed-cost amplitude \(b_S=P_S/[C_R(1+2L_S)]\), keeping all index diagonals, genuine cut edges, the true induced complement and the full Gaussian. It gives
\[
 b_S\le\min\{V_\beta(w_R)/(2C_R),\,3\chi_\beta(F_0^\beta)^2/C_R\}.
\]
The separate ISC1--6 companion retains the actual induced susceptibility \(\kappa_S=\max_{p\in S}\sum_{u\in S}G_S(p,u)\), and the already paid critical Gaussian/GT5 bounds give
\[
 b_S\le\min\{1/2,A_*\kappa_S/R\}.
\]
Full induced paths have \(b_S=O(R^{-1})\), uniformly in their length and subcritical temperature. The pointwise event inclusion under original \(Q\) pays no probability for those holes. These are ceilings for this certificate, not for actual deletion response or a sharper alternative normalizer; \(b_S\to0\) alone does not rule out a growing magnetic amplitude.

Complete independent DPC review and separate conditional ISC review both PASS with zero mathematical changes. Root actually read and accepted the complete reports at07:46:58 and08:20:26 UTC. ISC is not a second DPC vote. Exact raw objects and later receptions remain separate historical records; canonical changes are status/source/reception prose only, with no added posterior gate.

[Batch141 report](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch141-report.md), [DPC proof](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-port-diagonal-cost-ceiling.md), [ISC companion](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/internal-susceptibility-and-complete-port-amplitude.md), [complete reviews/receptions](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-complete-port-diagonal-cost-ceiling.md), and [source index](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch141-source-index.json).

No original-Q amplitude lower tail or compatible magnetic schedule is paid. Binder amplitude, pure-power normalization, unique full-real-mesh non-Gaussian field and full OS/Mobius hierarchy remain OPEN; the paid conditional field-law-to-Schwartz transfer is unchanged. Earlier batch137/138/140 completions and their actual receptions remain in place. Only this unit may change; other13 units are equal and read-only.

## Batch 140 — filled-deletion ceilings and the original-Q consequence

**Original target remains OPEN.** Batch140 proves a pointwise ceiling on the CFR137 forest lower certificate and combines it with paid original-Q occupation moments. For finite S, let A be the finite complement cavities and B=S union A. With the full Gaussian and critical C_R unchanged,
Gamma_S/C_R<=2 sum_A w_R/W_(2,R), and J_S=(T_S+Gamma_S)/C_R<=min(1,2 sum_B w_R/W_(2,R)).
A direct filled-set projection proof gives |B|<=|S|^(3/2), hence J_S<=min(1,2|S|^(3/2)/W_(2,R)). Its coefficient2 improves the preserved v1 coefficient4.

Under the unchanged original Q, composition with the existing PH/OC moments gives E_Q J_S<=min(1,2^(7/4)chi^(3/2)/W_(2,R)) and Q(J_S>=t)<=min(1,2chi^2[2/(tW_(2,R))]^(4/3)). OC11 already has stronger occupation moments; those are not claimed as new. All nu bounds retain D_chi. The sufficient condition chi(beta_R)=o(R^2) is not asserted at fixed s. The ceiling is on a lower certificate, not the full true response: a finite square has zero certificate and positive exterior response.

[Batch140 report](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch140-report.md) · [Pointwise proof](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/component-forest-cavity-mass-ceiling.md) · [Original-Q companion](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/component-forest-original-current-moment-ceiling.md) · [Complete reviews and actual receptions](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-component-forest-cavity-mass-ceiling.md) · [Source index](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch140-source-index.json).

The entire exact FCM v2 main and the separate exact Q v2 conditional consequence received complete independent PASS reports and actual root acceptance; the companion review is not a second main vote. Raw v1/v2 and actual source depths are preserved. [CFR137's later posterior identity/scope receipt](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/cfr137-posterior-reception-20261013.md) is recorded without rewriting its historically pending publication state. Missing local134--136 bodies are not reconstructed or adopted.

The next substantive gap is an adequate original-Q lower tail of the complete boundary-potential response b_S=P_S/[C_R(1+2L_S)], with a compatible magnetic schedule. No positive Binder floor, fixed pure power, unique all-real-mesh non-Gaussian field law or OS/Mobius hierarchy follows. Other13 units remain equal and read-only.

## Batch 137 — exact component-forest exterior restoration

**Adopted scope:** [CFR137](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/component-forest-exterior-restoration.md) proves the exact shared-graph component-forest variance gain, complete unchanged component marginals, unique-path covariance products and an additive adjacent subscore. One independent nonforming PASS and actual author acceptance are complete; the single supplementary posterior identity/scope check is pending at this assembly. The finite four-cycle limits the formula, and the fixed-hole/summable-source passage is proved. The [complete batch report](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch137-report.md) and [review](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-component-forest-exterior-restoration.md) preserve exact scope. This is not an original-current forest-frequency or response-amplitude theorem; the original problem remains **OPEN**.

The [actual later SLW138 posterior receipt](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/slw138-posterior-reception-20261013.md) is included in this commit; it passes only the two named original blobs and does not rewrite batch138's historical pending state or add a mathematical vote. Batch138's deterministic logarithmic window remains adopted. Batch numbers are research identities, so137 follows138 in publication order. The unreviewed FCM140 cavity-mass ceiling is a separate next candidate; its conclusions are not adopted by this batch. Missing local134--136 originals are not reconstructed or published. Only Ising3.3.2 is modified; all thirteen other units retain equal standing.

## Batch 138 — classical susceptibility control pays the logarithmic window

**Original target: OPEN. Unit remains Ising 3.3.2.** [Batch138](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch138-report.md) records the completely independently reviewed and actually author-accepted [SLW1--16](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/susceptibility-controlled-logarithmic-window.md). The classical bound chi(beta)<=C(beta_c-beta)^(-2), credited to Aizenman--Fernandez and derived from the printed same-beta differential inequality, gives D_chi<=36C lambda/s^2. With H=1+log(lambda)+2log^+(1/s) and ell=1+ceil(2H/a), the full numerical error is bounded by A_0(3+2/a)^2H^2/lambda+36C exp(-2)/lambda.

For fixed positive s and the original critical Gaussian lambda_R=C_R/W_R, the accepted GT divergence and upper bound give ell_R->infinity, ell_R^2/lambda_R->0, D_chi exp[-a(ell_R-1)]->0 and ell_R/R->0 on all real R. The same-beta normalizer is retained. This pays a susceptibility/window premise, not an original-current event theorem, sufficient response amplitude, Binder floor or the full fixed-power/unique/Schwartz/OS/Mobius limit.

The [complete review and actual reception](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-controlled-logarithmic-window.md) give one nonforming mathematical vote; a supplementary posterior record check remains pending actual receipt. Batches134--136 remain unpublished at their recorded offline recovery boundaries. CFR137 and SCW139 are separate candidates, not silently adopted here. The SCW139 prior-source note preserves the already stronger old critical growth contract; its coarse linear lower bound is not counted as a new growth payment.

## Batch 133 status — completed-cost fourth-defect response bridge adopted

**Original proposition: OPEN.** The [batch133 report](batch133-report.md) adopts the unchanged mathematics of DPB1–33 and all unnumbered arguments. The true final main has 579 LF; the complete independent report has 329 LF, actual author acceptance 367 LF, and the single posterior verification 74 LF. `/root/dpb133_independent_review` supplies the sole complete nonforming mathematical vote. Root and the original writer remain coforming authors with zero independent votes. Their actual full reception and the exact frozen source identities are retained separately.

The new finite identities and inequalities are

\[
N_2=P-U/2,\quad U\le\sqrt{2K_D}\,L,\quad
\frac dC\ge\frac{[b-\sqrt\varepsilon/2]_+}{\sqrt2},\quad
E_Q L\le72\tanh^2(\beta)\chi D_3,
\qquad b=\frac{P}{C(1+2L)}.
\]

The same completed cost controls both the fourth error and the legal multiport partition normalization. Full ordered diagonals and repeated marks remain in the cost. The actual finite first-moment limit uses a summable endpoint and cut-label majorant, not only a uniform expectation bound. Same-beta currents and sources, critical external normalization, the full Gaussian, vacuum-root conventions and the original endpoint measure all retain their meanings.

The bounded logarithmic magnetic row gives, for u>=2, x>0 and the displayed admissible same-beta parameters,

\[
\frac1{1+s+\delta_Ru^2/3}
\le q_R(s,u)
\le D_\chi\left[Q\{b\le\sqrt\varepsilon/2+x\}
+\frac{e^{T_0}\sqrt\pi\,2^{1/4}}{2u\sqrt x}\right],
\qquad \varepsilon u^4/6\le T_0.
\]

The amplitude sector's probability, the needed original-law joint boundary-response lower tail and a compatible growing-field schedule remain unpaid. A first moment of the cost and a conditional nested-current survival estimate do not supply these missing facts. No true inverse-row lower bound, full tensor positivity, signed-field ray monotonicity, critical decay rate or solved original limit is inferred. The previously paid conditional field-law-to-Schwartz-mixed-moments transfer remains at its established scope. PBR and other successors are separate research and are not retroactively part of this batch. [Batch132](https://github.com/TheorySwampland/ising-model/commit/225578a181cadb71cdc2db20cbd36c9e7a555488) has complete eight-body remote readback.

## Batch 132 status — exact nested response and quantified local-source cost adopted

**Original proposition: OPEN.** The [batch132 report](batch132-report.md) adopts unchanged MN main733, the complete nonforming review609, actual author acceptance233 and reviewer verification129. The actual sole reviewer is `/root/inverse_loss_frontier/mn_independent_review`; the formerly planned reviewer has no MN vote. Root and inverse_loss_frontier remain coformers. Root's actual complete reception is separately retained.

The polarized fourth-cumulant identity is an explicit use of the accepted ND19 source contract. The new decomposition resolves the true two-port numerator into a positive mixture over ordered port pairs and complete currents in the same induced complement:

\[
N_2=A_2E_\Pi\mathcal R\ge\tau A_2\Pi(\mathcal R\ge\tau),
\qquad 0\le\mathcal R\le1.
\]

All nested partition ratios and endpoint weights remain present. The original outer current law is unchanged, and no independence between its touch, port cost, amplitude or survival factors is assumed. Fixed-hole full-source and actual finite original-row passages are proved with their own domination, including repeated labels and vacuum channels.

Zero-cut and singleton-source scores satisfy the actual response direction \(h\le d\). Within the stated family, a score using at most \(k_R\) source sites obeys the finite source budget, which implies

\[
\mathcal J\le\mathcal B_h
 =D_\chi E_Q\sqrt{\frac{C_R}{T+h}},\qquad
\mathcal B_h^2\ge c_s\frac{R}{2+A_R},
\qquad h\le A_RF_0|S|.
\]

The first inequality additionally requires \(h\le d\), equivalently \(T+h\le\Delta\); the displayed growth lower bound concerns \(\mathcal B_h\) itself. The singleton family has bounded \(A_R\) and hence \(\mathcal B_h\ge c_s\sqrt R\). For the stated larger-region family, a bounded certificate requires \(k_R=\Omega(R)\). This does not prove an actual inverse-row lower bound or exclude an admissible growing magnetic budget. Same-beta deletion, critical external normalization, the full Gaussian and full original measure mass stay exact. The genuine nested survival/boundary-amplitude lower tail and original conformal-limit target remain open; the previously paid conditional Schwartz mixed-moment transfer remains paid. [Batch131](https://github.com/TheorySwampland/ising-model/commit/ecc41f912480a80a4c0854db777fcfdfccc799b3) has full eight-body remote readback.

## Batch 131 status — one squared boundary cost and its actual original-row moment adopted

**Original proposition: OPEN.** The [batch131 report](batch131-report.md) adopts the unchanged PH mathematical subject: final main579, full nonforming independent review403, actual author acceptance223 and subsequent reviewer verification107. Root's new complete final-review reception is an actual coauthor action; root and geometry remain formation authors, and the sole complete independent reviewer is microscopic_response_independent_review. All canonical changes are disclosed status/source-link literals.

For the actual index-zero matrices, the legal scalar cut and shared MP denominator give

\[
E_\partial=\tfrac12(\|A_0\|_F^2+\|B_0\|_F^2),\qquad
c_\partial=\frac{e^{-1/2}N_2}{1+2E_\partial}\le d_{H,S},\qquad
\mathcal J\le\nu\sqrt{\frac{C_R}{T+c_\partial}}.
\]

The trace proof uses singular-value operator norms and Frobenius Cauchy–Schwarz, with every zero, repeated-mark and nilpotent case included. The full nonnegative summable-source fixed-hole passage and the genuine finite original inverse-row limit hold at fixed parameters. The deletion remains at the same subcritical beta; only \(C_R\) is critical.

Writing \(q=\tanh\beta\), \(D_3=\sum_zg_\beta(z)^3\), the original probability obeys

\[
E_QE_\partial\le72q^2\chi D_3,
\qquad D_3\le K_A[1+\log(1+\chi)],
\qquad Q(E_\partial>L)\le\min\{1,72q^2\chi D_3/L\}\quad(L>0).
\]

The actual finite-volume first moments converge by an explicit endpoint-prefactored majorant; a mere uniform first-moment bound is not used as uniform integrability. The loss event still requires joint control of the touch and \(N_2\) small values after this cost bound. No scale-uniform inverse estimate, useful joint magnetic remainder, Binder floor or original conformal-limit solution is inferred. The previously paid conditional field-law-to-Schwartz-moments transfer stays paid. [Batch130](https://github.com/TheorySwampland/ising-model/commit/cf09d8c9e46da446d1a0f46d942821e50f7dd16e) has eight complete remote body readbacks; all other units retain equal standing and are unchanged by this batch.

## Batch 130 status — one shared multiport normalizer adopted

**Original proposition: OPEN.** The [batch130 report](batch130-report.md) adopts the unchanged MP mathematical subject: raw main373, full nonforming independent review199, actual author acceptance188 and subsequent reviewer verification74. Root's actual complete mathematical reception133 is preserved separately. The eight canonical main changes concern only status and source-link literals.

For reduced actual cut transmissions, nonnegative symmetric matrices \(A,B\) have index diagonal zero. The full joint normalizer and response satisfy

\[
1\le\mathfrak D(t)\le e^{\mathscr L(t)},\qquad
\mathscr L(t)=\frac12\sum_{k\ge1}\frac{\operatorname{Tr}((AB)^k)}{k},\qquad
d_{H,S}(f)\ge e^{-\mathscr L(t)}N_2(t;f).
\]

The strict condition is \(\rho(AB)<1\); no PSD or diagonalizability hypothesis is inserted. For admissible base transmissions \(q\), \(\gamma=(1+\rho(A_0B_0))^{-1/2}\) gives legal actual cut couplings and \(c_{\rm loop}=\gamma^2e^{-\mathscr L_\gamma}N_2(q;f)\le d_{H,S}(f)\). Thus \(\Delta\ge T+c_{\rm loop}\), and the same complete-current, original susceptibility measure gives \(\mathcal J\le\mathcal B_{\rm loop}\). The root bound \(T\ge1\), fixed-component convergence and actual endpoint majorant justify that passage for the full Gaussian source.

The two-edge denominator and the distinct-component specialization are rederived inside MP. The unreviewed OR286 formation is preserved only with its stated role. The sole all-order adopted input is labelled fixed-coupling raw Wick domination, including repeated marks; its normalized-clock source contract remains explicit. The MP reviewer's partial OC390–477 reading is not relabelled as whole-source reading.

MP17–18 reduce small loss to large loop cost, excessive spectral reduction or a small joint response numerator under the actual original probability. They do not bound those probabilities or the required bottom-tail integral. The original non-Gaussian conformal scaling-limit problem and the joint magnetic remainder remain open. [Batch129](https://github.com/TheorySwampland/ising-model/commit/b79dd10d2fb27aa85c3d0ee7203e7c1dc2c58397) has eight complete remote body readbacks; all other units retain their equal standing and are unchanged by this batch.

## Batch 129 status — distinct-component collective restoration adopted

**Original proposition: OPEN.** The [batch129 report](batch129-report.md) adopts final [CS1–9](../work/distinct-complement-components-collective-restoration.md). For one actual cut edge \(p_i a_i\) into each of distinct genuine complement components \(D_i\), put \(t_i=\tanh J_i\) and \(F_i=\langle\sigma_{a_i}X_i\rangle_{D_i}\). A common graph calculation proves

\[
d_{H,S}\ge\sum_{i\ne j}t_it_jG_S(p_i,p_j)F_iF_j.
\]

The sum is ordered and has no additional factor two. The finite maximum over choices defines \(c_S\), with \(\Delta_S\ge T_S+c_S\). Fixed finite holes, stabilized true complement classes and nonnegative summable sources pass to the infinite hole. The original complete-current mixture, physical root and \(\chi/\lambda_R\) mass then give \(\mathcal J\le\nu\sqrt{C_R/(T_S+c_S)}\).

For \(M\ge1\), write \(p_M=Q\{m(S)\le M\}\). Conditional Jensen gives the restricted certificate lower bound \(D_\chi p_M^{3/2}\sqrt{C_R}/[F_0\sqrt{2+M(M-1)p_M}]\), with the zero-mass case handled separately. A positive lower bound on \(p_M\) would give a cost of order \(\sqrt R/M\); that hypothesis is unpaid. Fixed finite component atoms have vanishing original mass by the endpoint constraint and \(\lambda_R\to\infty\). These results supply no actual inverse-row lower bound and no same-block multiport theorem.

One required author scope correction is resolved in the final183-LF author-v2: distinct blocks remain conditionally independent given S with multiple ports, but their normalized conditional tilts change, so the one-edge argument does not generally extend. Both author versions and the separate single-CR reviewer repair remain exactly recoverable. The full corrected report260, actual author acceptance191 and reviewer verification81 are preserved verbatim. Root's actual124-LF mathematical reception and subsequent47-LF document reception add no vote. The final five-file package has six reversible status/link edits, ten unchanged displays,52 source objects,57 aliases,24 new raw records and three exact reader spans. All sixteen ORX path contracts now recover from the actually published [batch128](https://github.com/TheorySwampland/ising-model/commit/dc81d8e3c44b9c5ca8157ebb80fe4b46fd362e2d); its earlier preparation wording stays historical.

The original small-loss inverse integral, uniform inverse row, Binder floor, fixed pure-power normalization, full real-mesh uniqueness and complete non-Gaussian conformal/OS/clustering hierarchy remain open. The conditional field-law-to-required-Schwartz-moments transfer remains paid. Fresh-main publication preserves the other thirteen units, shared files and undeclared own-unit files.

## Batch 128 status — maximum two-cut-edge certificate obstruction adopted

**Original proposition: OPEN.** The [batch128 report](batch128-report.md) adopts [ORX1–10](../work/maximum-two-cut-edge-certificate-scale-obstruction.md). Under the original row, \(0\le b_S\le2F_0^2\) and \(E_QT_S\le2F_0^2\). The resulting exact certificate inequality is

\[
\mathcal B\ge\frac{D_\chi\sqrt{C_R}}{2F_0}
\ge\frac{D_\chi\sqrt R}{\rho\sqrt{32Le^{3/2}}}
\ge\frac{\sqrt R}{s\sqrt{32Le^{3/2}}}.
\]

Every constant and normalization is retained on the all-real fixed-\(s\) tail. The proof supplies the finite susceptibility derivative bound with coefficient six, local absolute continuity, free critical passage and \(D_\chi\ge1/s\). A certificate using any \(0\le h_S\le A_RF_0^2\) has the corresponding denominator \(\sqrt{8Le^{3/2}(2+A_R)}\); boundedness requires \(2+A_R=\Omega(R)\). This is a restriction on that expression and score class. It gives no lower bound on actual \(\mathcal J\), no permission to sum individually compared scores, and no original small-loss estimate.

The sole complete nonformer reviewer is microscopic_response_independent_review; inverse_loss_frontier formed ORX and actually accepted the full report. The later reading-sequence clarification and separate supplemental acceptance remain in chronological order as unchanged complete originals. Root's actual127-LF mathematical reception and subsequent39-LF document reception preserve their distinct scopes, with no extra vote. All five raw reader bodies, five reversible main edits, twenty displays,38 source objects,51 aliases and four immutable carriers are checked. OR286 remains unreviewed context and is not a premise. Root did not run the packager's assembler or inherit whole source-ancestor readings.

The original inverse-row bound, Binder floor, fixed pure-power normalization, full real-mesh uniqueness and full non-Gaussian conformal/OS/clustering hierarchy remain open. The conditional field-law-to-required-Schwartz-moments transfer remains paid. [Batch127](https://github.com/TheorySwampland/ising-model/commit/489b36996c61652e8de386bb74502abaa15f3ec9) has complete remote readback; the fresh-parent publication preserves all other units, shared files and undeclared own-unit files.

## Batch 127 status — original susceptibility-row fifth occupation moment adopted

**Original proposition: OPEN.** The [batch127 report](batch127-report.md) adopts [OF1–28](../work/original-susceptibility-row-fifth-occupation-moment.md) with a complete independent PASS, actual coauthor acceptance and the reviewer's later verification. The accepted finite F5 theorem is used with constant-source rates \(q_i=1/\chi_\beta\), weights \(w_i=1\) and \(F_i=\chi_\Lambda(i)\). GKS verifies the finite hypotheses. The rooted source law uses \(G_\Lambda(0,y)/\chi_\Lambda(0)\), including the physical root and all positive even current counts. The original infinite-volume row therefore satisfies

\[
E_Q(N/\chi_\beta)^5\le C_5,
\qquad C_5=(73368+259\cdot10^{12})/16.
\]

Bounded fifth truncation and monotone convergence transfer this upper bound. The proof supplies uniform integrability and actual finite-volume moment convergence for powers strictly below five; fifth-moment convergence is not inferred. A quadratic covariance-energy functional consequently has actual moment convergence below order \(5/2\), including its second moment. Pointwise changing finite-component observables obey the stated growth conditions. Profile convergence under one fixed infinite-volume law through degree five is kept separate from changing-volume fifth-moment convergence.

Every rescaling retains its susceptibility or Gaussian source cost, and the original row mass remains \(D_\chi=\chi/\lambda\). At fixed positive \(\beta\) and finite Gaussian scale, the reverse density of the joint Gaussian endpoint/component law has infinite moments of every order greater than one. This concerns the joint law and does not assert component-marginal density divergence. The original small-loss tail, inverse-row estimate and Binder floor remain unpaid. Fixed pure-power normalization, full real-mesh uniqueness and the full non-Gaussian OS/clustering/Mobius hierarchy remain open; the conditional field-law-to-required-Schwartz-mixed-moments implication remains paid.

Root and geometry_bridge formed OF; even_source_review supplied the single complete nonformer review. Root has now actually received all1510LF of the final review367, source ledger119, source index457, review freeze174, actual coauthor acceptance189, acceptance freeze132 and reviewer verification72. The actual99-LF root reception binds this reading without adding an independent vote. Earlier full OF formation and direct FTD/F5 source readings remain their own recorded acts. Canonical preparation preserves the original proof, review and actual reception bodies and explicitly maps status/link changes and reused sources. Document identities and archive reconstruction are not new whole readings of every source ancestor.

[Batch126](https://github.com/TheorySwampland/ising-model/commit/b8cbfc36d31b0a551570f10b459fee0027ed3ecc) has complete remote readback. Publication checks the fresh main parent and preserves the other thirteen units, shared files and all undeclared own-unit files.

## Batch 126 status — original-current capacity and hitting windows adopted

**Original proposition: OPEN.** The [batch126 report](batch126-report.md) adopts [OC1–48](../work/original-current-energy-capacity-and-hitting-windows.md) after a complete nonauthor PASS, actual coauthor acceptance and the reviewer's subsequent actual verification. With \(B=\sum_xG(0,x)^2\), the original probability has \(Q\{N\ge\chi/2,\ \mathcal E\le32\chi B\}\ge1/16\), and this event has \(\operatorname{cap}_G(S)\ge\chi/(128B)\). The fixed-subcritical infrared/MMS argument proves \(B\le K\sqrt\chi\). Full-Gaussian energy windows retain \(F_0,F_2,B_w,W\) explicitly; no asymptotic pure power is assumed. Equilibrium charges and two-current intersections give only their specified hitting and overlap probabilities under their explicit laws.

The true deletion loss satisfies \(\Delta_S\ge F_0\sum_{x\in S}w_x^2\ge F_0\operatorname{cap}_{G,w}(S)\), hence the stated mean and positive-mass lower windows. The boundary likelihood and prediction decomposition are proved for each fixed finite hole and full summable source. The residual conditional-variance term has no asserted favorable sign. Capacity-based response amplification and the small-loss inverse integral remain open. An event of probability \(1/16\), an expectation lower bound, or an auxiliary certificate lower bound cannot control the complementary inverse tail. The conditional field-law-to-required-Schwartz-moments implication remains paid; Binder, fixed pure-power normalization, full real-mesh uniqueness and the full non-Gaussian OS/clustering/Mobius hierarchy remain unproved.

The original477-LF main, complete509-LF independent report, actual119-LF root coauthor acceptance and actual78-LF reviewer verification retain their exact identities. Root and the writer are OC formation authors; packaging adds no independent vote. Root's actual earlier complete proof/review/acceptance readings remain their original acts. The new editorial reception covers the complete193-LF report, all characters of the116-LF source index, manifest290, readback50, added wrapper88, literal map162, diff32, archive header11, packager reading record95 and assembly audit118. Fourteen reversible status/link substitutions preserve all48 display and271 inline mathematical blocks. Forty mapped source objects,64 source aliases, six immutable carriers and three reader spans are checked as documents. No new whole semantic reading of every archived ancestor or of the391-LF preparation script is claimed; that script is not executed by root. Primary bulk text stays omitted. The existing actual root acceptance is the mathematical reception.

[Batch125](https://github.com/TheorySwampland/ising-model/commit/43a6c9219f7bd51e2b5a1a23efffd75574daa7ad) has complete remote readback. Publication checks the fresh main parent and preserves the other thirteen units, shared files and every undeclared own-unit file.

## Batch 125 status — original-current occupation and one joint certificate window adopted

**Original proposition: OPEN.** The [batch125 report](batch125-report.md) adopts [OT](../work/original-occupation-moments-and-matching-certificate-window.md). The actual original probability is \(Q=\chi^{-1}\sum_yG(0,y)P^{\varnothing,0\triangle y}\), and the finite measure remains \(\nu=(\chi/\lambda)Q\). Its complete physical-root component has \(E_QN=\chi\), \(E_QN^2\le2\chi^2-\chi B\), and the full-Gaussian touch mean at most \(2F_0^2\). Countable summable label bounds pay actual finite-volume first and second moments. The event \(N\ge\chi/2,\ T/C_R\le32F_0^2/C_R\) has original mass at least \(D_\chi/16\), paying MD33 for these thresholds.

The finite degree-six susceptibility bound proves \(D_\chi\ge1/s\). Hence \(J_{\rm touch}\ge c_s\sqrt R\). With \(q_R=\min\{1,32F_0^2/C_R+K_\beta W/[\lambda(1+(\chi/2)^{2/3})]\}\), the matching certificate satisfies \(J_{\rm match}\ge D_\chi[1+(q_R^{-1/2}-1)/16]\). Its divergence requires the additional displayed scale input; no critical exponent or pure power is established. The order \(J\le J_{\rm match}\le J_{\rm touch}\) remains essential. No certificate lower bound, low-touch event or occupation moment supplies the unpaid true inverse-loss upper estimate.

The raw524-LF main, complete332-LF independent report, actual164-LF sole-author acceptance and actual81-LF reviewer verification are unchanged. Root is the sole formation author; its completed author acceptance is the mathematical reception. Packaging adds no independent vote. Root's new editorial read covers the complete206-LF report, all2867 LF of the new source index in consecutive1–480/481–960/961–1440/1441–1920/1921–2400/2401–2867 segments, manifest454, packager ledger129, manifest-readback68, all8 canonical replacements, full76-LF diff, all91 new reader lines and the entire archive header. The previous personally completed proof/review/acceptance readings remain their original acts. The document-only verification checks64 mapped originals,114 bindings,89 actor-scope pointers, all3 current reader spans and the exact8-step inverse. Three earlier published carriers supply29 exact JSON members without recursive copying. ADC's primary text remains omitted; OSMP has an explicit one-terminal-LF restoration. No fresh semantic reading of every mapped ancestor or new mathematical vote is claimed.

The real joint small-loss tail, scale-adequate response upper cost, positive Binder floor, fixed pure-power amplitude/exponent and full unique non-Gaussian OS/clustering/Mobius hierarchy remain open. The conditional field-law-to-required-Schwartz-moments transfer remains paid. Capacity and fifth-moment follow-ups are not OT premises. [Batch124](https://github.com/TheorySwampland/ising-model/commit/d7aad22846483ec9fbb38654e55f32421440c4bb) has complete remote readback. Publication uses the actual fresh main parent and preserves the other thirteen units and every undeclared own-unit file.

## Batch 124 status — positive clock spectrum and square-root defect comparison adopted

**Original proposition: OPEN.** The [batch124 report](batch124-report.md) adopts [CK](../work/clock-spectrum-and-square-root-defect-deletion-bound.md). A positive clock comparison measure has total mass exactly \(\Delta\), and complementary positive kernels split this mass into normalized Laplace and Gaussian-deficit gaps. The proved ordered inequality \(\sqrt{K_1}-\sqrt{K_0}\le\sqrt{3\pi}\Delta\) passes to actual fixed vertex holes and summable sources. The original row gives \(\sqrt\epsilon-\sqrt{\epsilon_C}\le\sqrt{3\pi/2}\,r_C\) and \(S_6\le12\nu(r^2)+4\sqrt{6\pi}\sqrt\epsilon\,\nu(r)\). No positive-moment inequality is converted into an inverse-moment bound.

The frozen600-LF main has the complete322-LF independent report, actual167-LF author acceptance, actual54-LF reviewer verification and actual146-LF root reception, all retained unchanged. Root's new editorial reading covers report211 LF, final index1293 LF in complete successive character spans, manifest278 LF, map47 LF, full diff81 LF, wrapper-added90 LF, header9 LF, packager ledger64 LF and manifest-readback receipt109 LF. All9 status/link replacements preserve36 display and90 inline expressions. All38 indexed original documents and62 declared paths (57 actual files and5 source-name aliases) resolve exactly, including4 current raw reception spans,7 old published-member spans and the full7-step DL inverse. Root freshly fetched13 fixed-pin source bodies/carriers and compared their complete UTF-8 contents with the preserved originals. These identity operations add no new mathematical source-reading claim or independent vote.

The squared-Laplace-ratio estimate is a lower bound with the actual full denominator. An upper fourth-loss estimate cannot be substituted into its positive correction to create a stronger lower bound. The required original loss tail, joint loss/cardinality estimate, positive Binder floor, fixed pure-power amplitude and unique all-real-mesh non-Gaussian conformal/OS/clustering/Möbius package remain open. PML, MD and OT are not CK mathematical inputs. [Batch123](https://github.com/TheorySwampland/ising-model/commit/462b7549abcd3e884526f2bce83735e16363dd64) has complete remote readback; publication uses the actual fresh main parent and preserves all other units.

## Batch 123 status — reciprocal matching bound adopted

**Original proposition: OPEN.** The [batch123 report](batch123-report.md) adopts [MD](../work/matching-cost-dilution-upper-bound.md). The actual vacuum parity and fresh deleted-FK matching cost obey \(M_C\le K_\beta\|f\|_1^2/(1+|B(C)|)\le K_\beta\|f\|_1^2/(1+|C|^{2/3})\), where \(K_\beta=500e^{12\beta}(1+\tanh^4\beta)/\tanh^4\beta\). The proof includes conditional plaquette histories, original positive even counts, boundary neighbourhood requirements, fixed-hole limits and the original endpoint sum. Peer PMB5–7/PMB9 and PW6–8 receive substantive credit at their actual later pin; the original formation record remains unchanged.

The frozen770-LF manuscript has a complete306-LF independent report, actual219-LF coauthor acceptance and actual93-LF reviewer verification, with PASS and zero required mathematical revisions. The actual153-LF root reception and149-LF identity guard are preserved exactly. Root's new editorial reading covers report157 LF, index192 LF including all long lines, manifest449 LF, literal map469 LF, wrapper-added71 LF, document report105 LF and all12 archive outer fields. The19 status/link edits preserve all33 display and278 inline expressions. All64 archived bodies,87 present original paths plus4 historical extracted-member aliases, four old archive members and four complete raw reception spans are checked by document operations. Root coordinates reception and publication; no new independent vote is added.

The MD joint-event mass and any scale assumption that makes its matching certificate useful are separate unpaid inputs at this batch. A lower bound for \(J_{\rm match}\) is not a lower bound for \(J\). The true original-measure deletion-loss tail, positive Binder floor, fixed pure-power normalization, and unique full-mesh non-Gaussian conformal/OS/clustering/Möbius target remain open. [Batch122](https://github.com/TheorySwampland/ising-model/commit/e294524bac94a08eba8a95aebb31375137c06ab3) has complete remote readback; publication uses the actual fresh main parent and preserves every other unit.

## Batch 122 status — complete-current matching bridge adopted

**Original proposition: OPEN.** The [batch122 report](batch122-report.md) adopts [PML](../work/complete-current-deletion-parity-matching-bridge.md), with the finite matching theorem credited to peer Ising 3.3.8 PM. The new exact interface is \(L_{K_C}(f1_{C^c})=d_C\), \(\Delta_C=T_C+d_C\ge T_C+M_C\), followed by full-source fixed-hole and original strict-subcritical current limits. The direction \(D_\chi\le J\le J_{\rm match}\le J_{\rm touch}\) and the mass term in the layer integral are retained.

The frozen 636-LF author manuscript has a complete 279-LF independent report, actual 218-LF author acceptance and actual 84-LF reviewer verification, with PASS and zero required corrections. Root's complete coformer reception is preserved unchanged as72 LF plus its15 LF guard. Root now actually read all new report284 LF, index1577 LF (clipped displays repaired), manifest480 LF, wrapper-added66 LF, full62 LF main diff and13 LF container header. The11 canonical status/link edits preserve every25 display and181 inline expression; all56 archived original paths and all three raw review/acceptance/verification spans are exact. Root is a coformer and coordinating receiver, not a new independent vote.

The original joint small-loss tail, a scale-effective susceptibility upper mass estimate, true field-dependent response upper bound, positive Binder floor, fixed pure-power normalization and unique full-mesh non-Gaussian conformal/OS/clustering/Möbius package remain open. No matching-certificate lower bound is reversed into a true inverse-loss lower bound. [Batch121](https://github.com/TheorySwampland/ising-model/commit/4c14d330620cd5d8a42b44c25f04377767e7d44c) has complete remote readback; publication uses the actual fresh main parent and preserves every other unit.

## Batch 121 status — original-measure small-loss estimates and a growing head adopted

**Original proposition: OPEN.** The [batch121 report](batch121-report.md) adopts [GT](../work/growing-component-small-loss-and-finite-amplitude-hybrid.md): complete connected geometry, strict-range quadratic small-loss and truncated inverse estimates, the actual M saturated remainder, the D joint row, and a growing finite-amplitude head of mass at most \(A\lambda_R^{-1/2}\). The all-real scale and threshold/root atoms are retained, and all current counts and induced-hole source terms remain in the original law.

The complete 614-LF main has an independent 446-LF final report, an actual 103-LF author acceptance at 17:03:00 UTC and a subsequent 43-LF reviewer verification at 17:09:24 UTC. Root retained whole main/author-ledger reading and now actually read those three complete records, the 317-LF review source ledger and review freeze. The canonical main has only three reversible status/link changes with all 38 displays and inline mathematics unchanged. Root's formation role and bounded source reception provide no additional independent vote.

GT28 obstructs the specified five numerical fees, with only a positive floor after total-mass capping. It does not cover the optional alternative remainder minimum or reverse an upper bound into an actual lower bound. The remaining restricted inverse/joint rows, a scale-uniform susceptibility-mass bound, positive Binder floor, pure-power normalization, unique full-mesh non-Gaussian law and full conformal/OS/clustering/Möbius package remain open. [Batch120](https://github.com/TheorySwampland/ising-model/commit/e723ef71713ae8484b56ef911fda5ffdca3ded3a) is published and fully read back; actual peer advances are preserved by rebuilding on fresh main.

## Batch 120 status — separate certificate and actual-response obstructions adopted

**Original proposition: OPEN.** The [batch120 report](batch120-report.md) adopts the exact separately reviewed [RV](../work/dss-root-variance-certificate-finite-energy-floor.md) and [MO](../work/actual-localized-response-microscopic-obstruction.md) bodies. RV gives a finite-energy floor for one upper variance certificate; MO proves an actual unweighted-response integral lower bound of order sqrt(C_R)/lambda_R >= c sqrt(R), with the same obstruction for optimized layer cakes and fixed finite joint exclusions. The coefficient of MO's actual diagonal is 1/lambda_R. No inequality is reversed into divergence of J or a lower bound on the actual small-loss event.

Root retained complete RV 270/407/110-LF and MO 360/330/104-LF main/report/acceptance readings; the earlier clipped MO acceptance was recovered in full. Root now also read the complete MO reception verification 39 LF, both source ledgers 100/239 LF, every new wrapper passage and reversible map, and all 311 LF of the combined report, with its clipped second-half display repeated completely. The additional complete GFR main/review 335/220 LF and VE main/review 397/253 LF include the corrected Fourier factor. These are receiving/adoption acts, without another independent vote or a new whole-primary AD/DSS audit. Identity checks preserve all seven raw report/reception/ledger objects and all mathematical displays under five RV and three MO status/link edits.

The true root-touching inverse cost and singleton calculation retain their relative scope. A sufficiently strong joint cardinality/loss remainder, Binder floor, pure-power normalization, unique full-mesh non-Gaussian field and conformal/OS/Mobius package remain unpaid. [Batch119](https://github.com/TheorySwampland/ising-model/commit/3c981e22bf05d7edd743811f451065a16d0f712d) is published and fully read back; its actual peer-advanced parent remains preserved. All thirteen peers and shared files are retained.

## Batch 119 status — homogeneous and original-profile inverse estimates adopted

**Original proposition: OPEN.** [HU](../work/homogeneous-deletion-loss-inverse-half-row.md) and [EG](../work/endpoint-confinement-and-original-inverse-loss-bound.md), each with its separate complete review and actual author acceptance, are adopted at the scope in the [batch119 report](batch119-report.md). HU's homogeneous loss is an absolutely summable kernel difference for each fixed finite hole and strictly subcritical coupling. Its inverse-half bound has constant 2/sqrt(pi), but applies to a larger loss than the original Gaussian one.

EG supplies a true source-weighted inverse estimate, then pays the endpoint density only when a strict small-loss event confines its path. The complementary sector retains the full original row mass. Its original J upper bound keeps W_R/sqrt(C_R) and D_chi sqrt(W_R/(R rho)), without a bounded replacement of any factor. Sufficient small-deficit scaling, the joint cardinality/loss remainder, Binder floor and the complete non-Gaussian conformal package remain unpaid. The complete revisions and actual receiving history are preserved. [Batch118](https://github.com/TheorySwampland/ising-model/commit/7edd8b1ecb3760067093e6484b29196999666fca) is published with its full body readbacks; all thirteen peers and shared files are retained.

## Batch 118 status — exact arbitrary-graph scalar deletion adopted

**Original proposition: OPEN; former unit-factor scalar full-hole proposal: PAID.** [CP](../work/clock-positive-integral-scalar-deletion-bound.md), its [complete independent report and actual author acceptance](../work/review-clock-positive-integral-scalar-deletion-bound.md), and the [batch118 report](batch118-report.md) prove and delimit the new result. An exact positive integral of log Phi establishes coupling/source order of the normalized Gaussian gap, yielding the full-source scalar comparison on arbitrary finite ferromagnetic graphs and the fixed ell-one free-state/true-hole passage.

The original full Gaussian ratio square is at least exp(-u^2 r) for every finite amplitude. Its unchanged susceptibility measure therefore has exact all-amplitude small-loss and inverse-integral certificates. The fourth-order error and sqrt(epsilon) threshold from LR/DY are no longer needed for this comparison. The actual response upper bound, uniform original inverse moment, joint cardinality/loss control, Binder floor and full non-Gaussian conformal package remain unpaid. [Batch117](https://github.com/TheorySwampland/ising-model/commit/7d3df475116897a20783ffd56bc66ad8f9196a53) is published with all four new bodies read back. Every peer and shared file is preserved.

## Batch 117 status — complete-source normalized comparisons and exact response certificates

**Original proposition: OPEN.** [LR](../work/loss-relative-full-source-laplace-comparison.md) and [DY](../work/dyadic-clock-laplace-response-bound.md) are adopted after their separately reconstructed complete independent reviews and actual author acceptance, preserved [in full](../work/review-loss-relative-and-dyadic-full-source-laplace-comparisons.md). The arbitrary-graph results retain the full denominator and complete source. DY has a convergent actual-transform factor with log Xi at most 2B/3 and Kt^4/36. See the [batch117 report](batch117-report.md) for finite, fixed-source and original-row scopes.

The original Gaussian current row receives lower ratio bounds and upper small-loss certificates through its genuine unweighted localized covariance sum. Neither LR nor DY supplies the required response upper bound or uniform inverse moment. Their fourth-error threshold is specific to those estimates; the later CP proof is not adopted here. [Batch116](https://github.com/TheorySwampland/ising-model/commit/d95c5d26f9741ec2fd983d1c9439ef7b1bd21196) is published and all six new bodies were read back. The original Binder floor, fixed normalization, full unique field and conformal/OS package remain unpaid. Thirteen peers and shared files remain read-only.

## Batch 116 status — complete-source scalar comparison on two-cycle blocks

**Original proposition: OPEN.** [TB](../work/two-boundary-projection-unicycle-recursion-and-bicyclic-block-laplace.md) and its [complete independent report and actual author acceptance](../work/review-two-boundary-projection-unicycle-recursion-and-bicyclic-block-laplace.md) are adopted. It proves arbitrary-probe raw recursion on every tree and unicycle, edge recursion on every graph whose blocks have cycle rank at most two, and the resulting exact scalar full-hole comparison for arbitrary nonnegative sources. The fixed ell-one free-state extension permits an arbitrary fixed infinite hole. See the [batch116 report](batch116-report.md).

Theta blocks are included only at the edge-property level. The three-boundary negative projection coefficient limits that proof method and does not refute raw recursion on its tree. The preserved degree-two exploratory residue has no adopted sign. [Batch115](https://github.com/TheorySwampland/ising-model/commit/dc96f78b912d789ca0bd6eb0dd76b600eaa92e7e) is published with all thirteen new bodies exactly read back. The original small-loss upper control, inverse-loss upper estimate, Binder floor and full unique conformal-limit package remain unpaid. All thirteen peer units and shared files remain read-only.

## Batch 115 status — two exact scalar full-hole theorems adopted

**Original proposition: OPEN.** [FS](../work/five-site-scalar-deletion-laplace-bound.md) and [CR](../work/cactus-raw-recursion-and-scalar-full-hole-laplace.md), each with its own complete independent review and actual author acceptance, pay the exact scalar deletion comparison under different explicit restrictions. FS: at most five physical source sites, arbitrary graphs and fixed-support free-state limits. CR: arbitrary source cardinality, cactus graphs and fixed ell-one free-state limits. See the [batch115 report](batch115-report.md) for proofs, preserved exploration, exact source scopes and open residue.

The normalized positive activity retains actual remaining raw moments; source removal uses GHS on the same cut graph. The scalar result supplies a squared-ratio lower bound, not the original inverse-loss upper estimate. [Batch114](https://github.com/TheorySwampland/ising-model/commit/388e0d5856a451fe6857237ffcade012a7a1a895) is published and verified. Full cubic Gaussian comparison, small-loss upper control, positive Binder floor and full unique conformal-limit package remain unpaid. All thirteen peers remain read-only.

## Batch 114 status — original probability square-loss bound adopted

**Original proposition: OPEN.** [SX](../work/original-susceptibility-row-sixth-cumulant-bound.md), its [complete independent review and actual author acceptance](../work/review-original-susceptibility-row-sixth-cumulant-bound.md), and the [batch114 report](batch114-report.md) are adopted. The exact original endpoint probability satisfies E_(P_chi)[r^2+k/3]<= (4/3)a_R sqrt(epsilon)<= (8sqrt(2)/3)rho sqrt(epsilon). Full Gaussian, critical denominators, beta_R(s), current law, induced hole and D=chi/lambda stay unchanged.

The credited finite coupling identity, SB fourth sign and DSS fourth matrix pay the new mixed-sixth sum; no event or sixth matrix is assumed positive. The Gaussian bound retains rho at every positive width. Large-loss Markov and inverse Jensen directions are explicit: neither pays an inverse upper bound. [Batch113](https://github.com/TheorySwampland/ising-model/commit/33001d7c06465afb1673ad18b630f437c10499d0) is published and verified. Positive Binder amplitude, full unique scaling law and OS/Mobius/SCT remain open. All thirteen peers remain read-only.

## Batch 113 status — event and Laplace weighting need separate control

**Original proposition: OPEN.** [WR](../work/weighted-root-deletion-kernel-obstructions.md), its [complete independent v4 review and actual author acceptance](../work/review-weighted-root-deletion-kernel-obstructions.md), and the [batch113 report](batch113-report.md) are adopted. Both sign defects occur under the actual fixed-subcritical original current row: one at a complete-Gaussian small-loss event, one under a nonnegative single-site EFNR weight applied to the zero-field deletion kernel.

Correct ratio differentiation, fixed-beta ell^1 passage, the full Gaussian and literal chi/lambda mass are retained. Neither counterexample refutes the unpaid positive-source scalar inequality, gives an inverse-loss upper estimate, or withdraws the unfiltered same-width first-mean bridge. [Batch112](https://github.com/TheorySwampland/ising-model/commit/09c566f084176504afbe206c912168f7fc8f3d99) is published and verified, with its sixth identity unchanged. Positive Binder amplitude, unique full scaling law and OS/Mobius/SCT remain open. All thirteen peers remain read-only.

## Batch 112 status — sixth response for the original complete loss

**Original proposition: OPEN.** [DL](../work/sixth-cumulant-complete-deletion-loss-budget.md), its [complete independent v3 review and actual author acceptance](../work/review-sixth-cumulant-complete-deletion-loss-budget.md), and the [batch112 report](batch112-report.md) are adopted. The original fixed-pair identity is kappa_6=G E[12 Delta^2+2(K-K_hole)]. The same-profile contraction gives a joint O(delta^(3/2)) square/deficit budget; it is not the original susceptibility prior.

At the unchanged admissible beta_R(s), C_R and lambda_R, the actual finite row of mass chi/lambda satisfies S6=12 nu(r^2)+4 nu(k). Its exact variance and a conditional Cantelli conversion are paid. The required relative-variance and D sqrt(C_R) tail control, inverse-loss upper estimate, positive Binder floor and full conformal target remain open. The repeated-root specialization is credited to SB. [Batch111](https://github.com/TheorySwampland/ising-model/commit/c233313bef7baded9e03d888087008d5cdd4dbed) is published and verified, with its first-mean bridge unchanged.

## Batch 111 status — uniform width comparison and same-width original-root means

**Original proposition: OPEN.** [DG](../work/dss-positivity-and-uniform-gaussian-width-comparison.md), its [complete independent v2 review and actual author acceptance](../work/review-dss-positivity-and-uniform-gaussian-width-comparison.md), and the [batch111 report](batch111-report.md) are adopted. For all actual 0<beta<beta_c, R>0 and alpha>=1, A_union(R/alpha)>=c_3(alpha)A_union(R), with c_3(alpha)=1/[e^3(2+alpha sqrt(2pi))^6]. The proof uses named DSS covariance domination, finite curvature, absolute chi passage, exact anchored symmetry, a difference-set lemma and full Gaussian boxes.

PR now yields A_rho(R)>=2c_3(phi)A_union(R)/3+R_rho(R/phi)/3 for native and bare at the same beta and original root law. The single-four-source remainder and all LNR normalizers are retained. The sharp two-thirds same-width constant, original inverse-loss upper bound, positive critical Binder floor and full conformal target remain unpaid. [Batch110](https://github.com/TheorySwampland/ising-model/commit/a4e9f441259957fb5fcd2d68e7991b6c25b81d58) is published and verified.

## Batch 110 status — the same-beta rooted Gaussian component-loss bridge

**Original proposition: OPEN.** [PR](../work/polarized-root-loss-and-gaussian-width-bridge.md), its [complete independent v2 review and actual author acceptance](../work/review-polarized-root-loss-and-gaussian-width-bridge.md), and the [batch110 report](batch110-report.md) are adopted. Pair exchange and translation give the exact original-root loss budget A_rho+2B_rho=2A_union+R_rho and transport B_rho to the original susceptibility row. The Gaussian quadratic form yields 3A_rho(phi R)>=2A_union(R)+R_rho(R), with all laws and true holes at the same beta.

The golden ratio is optimal only for the termwise envelope. Same-width union comparison, small-loss inverse moments and the positive critical Binder floor remain open, as do the original fixed exponent, unique full non-Gaussian field and conformal hierarchy. [Batch109](https://github.com/TheorySwampland/ising-model/commit/dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb) is published and verified.

## Batch 109 status — exact same-profile native and bare deletion means

**Original proposition: OPEN.** [ND](../work/source-averaged-component-deletion-loss.md), its [complete independent review and actual author acceptance](../work/review-source-averaged-component-deletion-loss.md), and the [batch109 report](batch109-report.md) are adopted. The original source-weighted pair experiment has B_rho=(K+R_rho)/(3V) for native and bare components, hence (2/3) delta V <= B_nat <= B_bare <= B_union=delta V. The single-four-current remainders are genuine connection probabilities; fixed-source critical and subcritical full-component and hole passages are proved separately.

The actual LNR rooted row keeps the unbounded endpoint density and receives only a Holder lower requirement here. A positive normalized loss floor, inverse-loss upper estimate, fixed exponent/amplitude, full-law uniqueness and complete conformal hierarchy remain open. [Batch108](https://github.com/TheorySwampland/ising-model/commit/9f6c133f041bc4d9560aed6e8f6f53a9d59c2bd9) is published and verified.

## Batch 108 status — even-source native and full positive marked records

**Original proposition: OPEN.** [EN](../work/even-source-native-component-localization.md), [PC](../work/even-source-positive-current-localization.md) and their [separate complete independent reviews](../work/review-even-source-component-localization.md) are adopted in the [batch108 report](batch108-report.md). For each fixed 2m original marks, all marked odd components and, separately, the complete positive sourced-plus-vacuum record have exact free-box TV equal to exit probability. The ghost coefficient layer, true source moment, local integer-count tightness, full-source tails and upper-coupling box schedule are explicitly paid.

The inverse-loss susceptibility row and original non-Gaussian floor remain unpaid. The fixed exponent/amplitude, full law uniqueness and complete conformal hierarchy remain open; fixed-m and full-source limitations are retained. [Batch107](https://github.com/TheorySwampland/ising-model/commit/389f475becfdae45a11832189797d917a81ed517) is published and verified. The source-averaged deletion identity is a separate successor, with its own review.

## Batch 107 status — genuine free boxes through a growing upper-coupling window

**Original proposition: OPEN.** [HF](../work/growing-upper-coupling-free-box-window.md) and its [complete independent review with original-author acceptance](../work/review-growing-upper-coupling-free-box-window.md) are adopted in the [batch107 report](batch107-report.md). Exact finite deletion, original source-normalizer tails and the spin moment sandwich now transfer the critical normalized field and marked native parity record to actual free boxes with a specified slowly diverging delta_N N^2 and R_N/N. The whole-field tightness and same-critical-subsequence identification conditions are separately paid.

The zero-residue appendix retains its actual quadratic trace and complete-count correction; it does not reach the unpaid source-variance coupling scale. [Batch106](https://github.com/TheorySwampland/ising-model/commit/80e2969926265851f53d26d7af094d17e7e9d9b9) is published and verified. The fixed-power unique full non-Gaussian field and complete Mobius hierarchy remain open. The current geometric work keeps bare sourced currents, sourced-plus-vacuum components, ordinary FK mass and complete deletion loss distinct.

## Batch 106 status — actual monotone magnetic loss and its joint remainder

**Original proposition: OPEN.** [M](../work/monotone-magnetic-loss-envelope.md), the [bounded route audit](../work/subcritical-susceptibility-current-audit.md) and their [complete review](../work/review-monotone-magnetic-loss-envelope.md), together with [D](../work/magnetic-small-loss-and-vertex-envelope.md) / [complete independent review](../work/review-magnetic-small-loss-and-vertex-envelope.md), are adopted in the [batch106 report](batch106-report.md). The exact original magnetic row has a stronger all-finite-amplitude upper certificate and a quantified necessary small full-loss sector. Its joint loss/cardinality upper cost remains unpaid.

The critical fourth error controls the subcritical raw error at their common critical normalization. This yields only the stated conditional J divergence, with no Binder floor or unconditional susceptibility-amplitude conclusion. Batch105 was published and verified at [b8d8c151](https://github.com/TheorySwampland/ising-model/commit/b8d8c151e590a1c3018ea217333c9f3cdd2aa398). The fixed pure-power full non-Gaussian conformal field remains open; the upper-coupling free-box manuscript is a separately reviewed successor.

## Batch 105 status — complete integer currents and finite even sources

**Original proposition: OPEN.** [CT](../work/local-energy-full-current-transport.md) / [complete review](../work/review-local-energy-full-current-transport.md) and [ES](../work/finite-even-source-current-transport.md) / [complete independent review](../work/review-finite-even-source-current-transport.md) are adopted in the [batch105 report](batch105-report.md). The full current/FK local likelihood pays every retained integer count, source normalizer and nonlinear edge-activity correction. Fixed higher source moments give source-uniform even-mark transport. Rare events retain their own forward/reverse probability costs.

The original magnetic inverse-loss upper, non-Gaussian lower floor, fixed normalization, full-field uniqueness and complete Möbius covariance remain open. This finite-local comparison does not supply a homogeneous infinite-edge window. Batch104 was published and verified at [80f8b2a6](https://github.com/TheorySwampland/ising-model/commit/80f8b2a6910cee83768b037f71f87714a4e875ee); every peer unit stays read-only.

## Batch 104 status — growing heating and actual FK/current separation

**Original proposition: OPEN.** [GLH](../work/growing-local-energy-heating-window.md) / [complete review](../work/review-growing-local-energy-heating-window.md) and [FM](../work/physical-fk-source-mass-separation.md) / [complete review](../work/review-physical-fk-source-mass-separation.md) are adopted in the [batch104 report](batch104-report.md). GLH controls a growing local coupling strength of order log log(1/v_R) with all signed likelihood costs. FM proves lower-tail and inverse-half-moment estimates for ordinary physical FK and an actual same-experiment mass separation from the original double current, including LNR's original endpoint row.

The original fixed normalization, non-Gaussian floor, full field uniqueness and Möbius covariance remain open. The full induced-exterior covariance loss is not replaced by cluster mass. The integer-current likelihood transfer and susceptibility-weighted route audit are separate successors. Batch103 is published at [4af10b00](https://github.com/TheorySwampland/ising-model/commit/4af10b00ac22092d1e9f75960ca2123916ded156); peer units remain unchanged by this unit.

## Batch 103 status — arbitrary fixed local critical heating

**Original proposition: OPEN.** [LHC](../work/local-energy-heating-continuation.md) and its [complete independent review](../work/review-local-energy-heating-continuation.md) pay every fixed local positive heating strength, then bounded signed profiles, with both directions of χ²/relative entropy and full-spin TV tending to zero. The new two-replica trace estimate is explicit; the original-model energy-collapse input and its upstream dependencies retain their scope. See the [report](batch103-report.md) and [fourteen-unit intake](../input/batch103-frontier-intake.md).

All-real scales, the actual infinite critical base, finite support at each scale and the original field normalization are retained. Mixed moments transfer under their paid absolute-source variance envelope. Fixed exponent/amplitude, the non-Gaussian lower floor, full field uniqueness, LNR's inverse-loss upper and complete Möbius covariance remain open. Growing heating and FK/current mass separation are separately developing successors.

## Batch 102 status — exact log normalizer and original one-sided mass

**Original proposition: OPEN.** [LNR](../work/log-normalizer-inverse-deletion-loss.md) and [OSMP](../work/one-sided-current-mass-payment.md) have each received one new complete independent PASS, no mandatory changes and complete sole-author acceptance. The [report](batch102-report.md) and [source index](../input/batch102-source-index.json) bind the exact proof and review versions.

LNR pays the quartic full-normalizer estimate and its same-original-law inverse-loss response interface; uniform J_R(s) control is unpaid. OSMP pays mass-weighted and thresholded one-sided splits, preserving the original source/count law and ordinary correction once; hidden T0 and light T1 remain. Magnetic and rooted clocks are distinct.

Latest other-unit intakes have explicit source depth. SSG does not supply a uniform selected-u2 floor; GAS pays a marked subset of light splits; CCL leaves coverage and weighted occupation. [Separate successors](../input/batch102-unadopted-records.json) have no inherited LNR/OSMP vote: CDW is separately under review and SLM v1 requires a scope-wording correction. The original full non-Gaussian field and complete OS/conformal hierarchy remain open. Correct-field-law to required real Schwartz mixed moments remains paid.

## Batch 101 status — exact variance increments and conditional certificate divergence

**Original proposition: OPEN.** [CEV](../work/completed-edge-variance-increments.md) and [EFNT](../work/coulomb-thermal-window-and-deletion-certificate-limit.md), with their complete paired reviews, are adopted unchanged after one complete new nonauthor PASS per subject and full author acceptance. The [report](batch101-report.md) and [source index](../input/batch101-source-index.json) fix the scope.

CEV pays the local signed increment, prediction gain, bridge cancellation and original capped envelope. The remaining original cycle-variation average is unpaid. EFNT, assuming A_c>0 and the declared complete covariance/homogeneous-window input, proves D_R divergence and a positive D_R floor for the two retained quadratic upper-certificate expressions. It does not lower-bound physical q or choose the actual amplitude branch.

P56 and the new fixed-temperature spectral primary interface have explicit reception scopes. First-low-response tail and latest peer changes are preserved without promoting an output overview to a whole proof review. LNR, OSMP and CEV-next are [unadopted successor records](../input/batch101-unadopted-records.json). Original field law, non-Gaussian witness, fixed normalization and complete OS/conformal requirements remain open; correct-field-law to all required moments remains paid.

## Batch 100 status — stronger normalizer loss and exact cumulant row

**Original proposition: OPEN.** [EFNR](../work/exterior-field-normalizer-loss-and-subcritical-response.md) and its [complete review](../work/review-exterior-field-normalizer-loss-and-subcritical-response.md) are adopted unchanged after one new complete nonauthor PASS and root's full author acceptance. [Report](batch100-report.md), [sources](../input/batch100-source-index.json) and [resumption](../input/batch100-resumption.md) fix the actual objects and history.

The finite exterior coefficient is t²/2; the full ratio is controlled by total deletion variance. Actual fixed-subcritical complete-component total variation and induced-hole row convergence are paid. The full response row equals minus one-half of an absolutely summable mixed fourth-cumulant row. The resulting q_R upper certificate has an exact kappa(u), but its original quantitative upper premise is unproved. The certificate's lower multiple of D_R limits the method and is not a physical-response lower bound.

Current P333 prediction/selector and Ising3 endpoint/thermal results are received at explicit source depths. The A_c>0 branch remains conditional, and the newer whole-lattice cooling proof is not replaced by an old compact statement. CEV and EFNT are new frozen successor candidates with independent reviews underway; this batch does not pre-adopt them. Fixed exponent/amplitude, unique full field, non-Gaussianity and full OS/conformal properties remain open. Correct field-law to required mixed Schwartz moments remains paid.

## Batch 99 status — original-current aggregation and exact exterior ratios

**Original proposition: OPEN.** [ROH](../work/regional-odd-source-count-and-single-color-hit.md), [ZCC](../work/zero-field-complete-component-response.md) and [OIA](../work/odd-incidence-aggregation-and-radial-response.md) have complete independent reviews and author acceptances. See [the full report](batch99-report.md) and [source roles](../input/batch99-source-index.json).

OIA bounds the original same-current response-root aggregation integral by log(1+delta_R U²/3), with the zero endpoint and exact source factors retained. An actual positive lower bound for that integral would give an original Binder floor; no such lower is proved. ROH controls deterministic regional odd counts; ZCC preserves both field normalizers and the induced exterior. Neither the count law nor a weakened size certificate pays the original magnetic upper.

GWT/SAG98 keeps its all-real, SQ and limsup distinctions. Later report reception records CET square-clock payment, NPF new-terminal prediction, STC post-low-response tails and P55 first-J attachment costs without discarding their remaining original completed scores, entrance costs or low-clock middle. EFN is deferred until root receives its entire frozen chain. Full fixed-power uniqueness, non-Gaussian field, OS/clustering and conformal covariance remain open; the correct-field-law-to-required-moments implication remains paid.

## Batch 98 status — enlarged magnetic thresholds with exact scale quantifiers

**The original proposition remains OPEN.** [GWT](../work/gaussian-width-magnetic-threshold.md) and [SAG](../work/gaussian-width-annular-gain.md) are completely reviewed and author-accepted; the [report](batch98-report.md) states the full hypotheses.

| Scope | Paid implication | Missing original input |
|---|---|---|
| Every real scale | Full-Gaussian Binder collapse forces liminf E_R(u)>=2^(3/2); a genuine eventual upper below it pays a Binder floor. | Actual homogeneous magnetic-response upper estimate. |
| The unchanged SQ family | Original covariance annular mass raises the collapse threshold strictly above2^(3/2); a below-threshold upper gives a floor on that same list. | Actual upper on that list; estimates between its radii. |
| All-real finite response of arbitrary size | Monotone Gaussian susceptibility and critical high points force positive Binder limsup on some geometric-grid radii. | A positive liminf, or exclusion on an arbitrary preassigned sparse collapse family. |

The later FIR/PFN97 is preserved at its stated laws and source depths. Deterministic regional odd activity does not yet control the dependent full response component, and the finite original response remainder still needs an o(1) upper. The protected-terminal PTH manuscript is fully preserved but not adopted pending independent review. The exact source-law pressure-kernel and fixed-family growth investigations remain ongoing. No new uniform covariance power, full field uniqueness, OS/clustering or conformal identity follows. The already paid correct-field-law-to-required-mixed-moments implication stays paid.

## Batch 97 status — finite full response and deterministic odd activity

**The original proposition remains OPEN.** The [report](batch97-report.md) and [source record](../input/batch97-source-index.json) adopt two whole reviewed, author-accepted formation95 subjects with no frozen mathematical edits.

| Route | Paid interface | Missing original estimate |
|---|---|---|
| FIR | Same original full-chi response differs from a finite heavy-post-source remainder by early plus polynomial-near plus ordinary-loss errors. Old conditional positive mass transfers; exact signed query-root sums retain both orders. | The finite remainder's o(1) upper, actual source/exterior and parity costs. Finiteness does not imply smallness. |
| Positive-field checkpoint | Exact odd moments/covariance, deterministic-set GHS variance, fixed-field local passage and original-scale activity-premise removal. Large fixed source-scale cubes have uniformly positive odd presence. | Actual magnetic q upper and GFR threshold; the cube is not the dependent full response component. |

Actual concurrent HRB96 gives a response-weighted head and supported calibrations; it leaves the original spatial average. P333 LH independently supplies another finite original lift with pre-answer restricted-class thinning. P331/P335/P334 later report scopes retain respectively source/connection factors, an unpaid relative initial budget, and the required growing absolute-clock window. No formal FIR–LH comparison or automatic source-law identification follows.

The raw checkpoint uses C_R/W_R for its magnetic normalization; it is not silently the clock lambda=E[X_R sigma_0]. The original non-Gaussian amplitude, fixed pure-power field construction, all-real uniqueness and full OS/clustering/Mobius-SCT obligations remain open. The existing field-law-to-mixed-moments implication remains paid. Separate successors in review are not this batch's premises.

## Batch 96 status — response-weighted heads and exact boundary contacts

**The original proposition remains OPEN.** The [report](batch96-report.md), [HRB](../work/head-response-and-boundary-calibration.md) and [complete review](../work/review-head-response-and-boundary-calibration.md) separate the paid finite algebra from the missing original spatial average.

| Interface | What is proved | Remaining original estimate |
|---|---|---|
| Response-weighted head | Exact cavity conversion, conditional H minus C, and DCI's paid24 V^2 F_*^3 budget. | No positive uniform divisor for every supported head: the actual thin-path family has normalized Psi=O(1/R). An annealed or controlled-sector comparison remains possible. |
| Deterministic deletion | Physical repeated-root retention, undivided switching and Psi_R(C)/(24V_R^2 lambda_R^3) <= e^3 m_R(C)|C|/R^3. | The pointwise upper bound does not pay an original head upper average or DCI's remaining positive capacity increment. |
| Boundary contacts | Exact head and TSB flux >= c_beta M; original Q <= E_nu[1_GOOD sech(beta_c)^(2M)]. | These are respectively a lower head and upper Q direction. The original root-mass spatial average is unestimated. |

Actual own95 FSA/LCR/LFC is preserved and received at complete-report depth, with no new proof-review vote or retrospective HRB premise. Later peer3.3.4 B43 reports all-real late-clock payment2160/L^2 on the original loss; its lambda_R-scale early window and source/exterior factors remain. Full source-law scopes and historical publication renumbering are in [resumption](../input/batch96-resumption.md) and [source index](../input/batch96-source-index.json).

The separately frozen GWT magnetic work is a later subject, not a premise of this batch. The current accepted routes still lack an actual fixed-scale non-Gaussian amplitude payment. The fixed pure-power field law, full-real-mesh uniqueness and OS/clustering/Mobius structure remain open; the already paid correct-field-law-to-all-Schwartz-moments implication remains available.

## Batch 95 status — exact fixed-graph coefficients and the same current mean

**The original proposition remains OPEN.** The [report](batch95-report.md) and [source record](../input/batch95-source-index.json) adopt three whole manuscripts and complete nonauthor reviews, with exact author acceptance and no post-freeze mathematical edits.

| Route | New paid interface | Original missing estimate |
|---|---|---|
| FSA | Exact fixed-H two-backbone domain change, seed-mark residual-ratio average, all-contact product integral and fixed-window passage. | The matched envelope has b_bb<=h. Its original FK root-mass mean below one at one fixed c is not proved; a finite example forbids claiming average<=optimized infimum. |
| LCR | Matched CBP pair<=prefix<=CCE visible kernel and a strict finite critical-cube second-path factor. | No uniform gain after growing-scale average, arbitrary orders, caps or infima. |
| LFC | Same original chi mean restricted jointly to late/far with explicit early plus cap-neighborhood error, and complete chi inserted in SG/QP resummation. | Positive enlarged X_hit^chi may be infinite. No quantitative late payment; no altered second-source law or lower-bound premise. |

SSW's early horizon is all-real and does not require H/IP-H or a collapse assumption. The logarithmic-radius vanishing error is on the already stipulated actual collapse family. The original positive lower comparison retains H/IP-H/crossing assumptions. GFR's actual fixed-u response threshold remains unpaid. No original Binder floor, fixed pure-power field limit, uniqueness or Mobius theorem follows. The paid law-to-mixed-moments implication is not an additional missing UI theorem.

New peer reports at943d419e were received with report-only scopes: P333's absolute unweighted record error is not a completed or relative-deficit estimate; P337's plane-prediction theorem assumes H2 and leaves microscopic nonlinear information escape; P339's odd-source/even-ghost and trace interfaces leave the positive non-Poisson amplitude. Their proof bodies do not become retrospective premises of these frozen subjects. [Resumption](../input/batch95-resumption.md) records unchanged own tree and all thirteen current unit identities.

## Batch 94 status — quantitative field-removal gain and retained cavity factors

**Original problem: OPEN.** [CBP](../work/cavity-backbone-pair-bound.md), [GFR](../work/gaussian-field-removal.md) and [CGL](../work/capped-current-event-localization.md) each have one complete nonauthor PASS review, zero mandatory mathematical/scope corrections and full-review author acceptance. [Report](batch94-report.md) and [source record](../input/batch94-source-index.json) delimit every adopted claim.

**Boundary.** The original ordered complete-component cost retains \(r_H(C,W)^2\) until two actual backbones have been exposed. Each graph normalizer cancels its own ratio. DV and fixed-path parity change justify the fixed-window infinite-current limit. The original hard-box root-mass law obeys
\[
 Q_{R,T}\ge1-E_{\nu^{\rm f}_{R,T}}b_T^{\rm bb}(K),
 \qquad b_T^{\rm bb}\le b_T^{\rm old}.
\]
A fixed \(c\ge16\) with an eventual all-real-R average below1 remains unproved. A strict finite untruncated example is not a uniform macroscopic margin.

**Magnetic.** In the original full Gaussian normalization,
\[
 E_R(u)\le M\Longrightarrow
 0<\mathcal L_R(u)\le E_R(u)-\frac{c_*}{(uM)^4},
 \qquad c_*=\frac{e^{-3}}{11664(C_{\rm sl}K)^3}>0.
\]
This uses the paid all-ratio susceptibility bound only in its correct direction. With \(\varepsilon(u)=c_*/(32u^4)\), an eventual \(E_R(u)\le1+\varepsilon(u)\) would imply
\[
 \delta_R\ge\frac{3\varepsilon(u)}
 {u^2[1-\varepsilon(u)]}>0.
\]
The actual upper estimate is still missing. Merely bounded \(E_R(u)\) is not sufficient.

**Current response.** On the actual lifted current law,
\[
 0\le I-\mathcal I_{\rm far}
 \le\min\{m,\Lambda\min(1,16(2L+3)^3\delta_R)\}.
\]
The original logarithmic L and cap give \(O(\delta_R^{1-\theta}\log^3(1/\delta_R))\) on the stated collapse family. This discarded-mass upper bound needs no initial \(L^p\), but the old positive-lower premises remain. GN23/SSW20's late original source-weighted response is not paid by separate early-prefix or far-target statements.

Actual own93 CCE already proves the single-prefix retained contact ratio, while TSB pays a slowly growing terminal-block error under the original law. Those proofs and complete reviews were fully received after these three manuscripts froze. CBP additionally retains the second complete backbone and cancels both normalizers separately; a precise CCE comparison is a separate successor. CGL and peer P47 CGN are parallel applications of CD's cap and GN's neighborhood estimate, with no exclusivity claim. None of these statements pays the remaining original mean.

Real remote own92 and all13 equal units were inspected before formation; later peer reports are recorded with their actual reading depth. Root's CBP/GFR contribution prevents independent review of those manuscripts; root reviews only CGL. Frozen history and all raw ledgers survive. Pure-power normalization, full field-law convergence, non-Gaussian limiting amplitude and full OS/Möbius remain open; the existing law-to-Schwartz-moment implication is not reopened.

## Batch 93 status — contact weights and terminal error separated

**The original target remains OPEN.** [CCE](../work/component-contact-weighted-exit.md) and [TSB](../work/terminal-seed-block-reduction.md) both have complete nonauthor PASS reviews and same-reviewer exact canonical bindings, with zero required raw corrections.

CCE retains
\[
 r_H(C,W)=\frac{Z_{H\setminus C}Z_{H\setminus W}}
 {Z_HZ_{H\setminus(C\cup W)}}
\]
in the ordered complete-component identity. It proves a direct-contact product bound, identifies an actual positive loss from discarding this square in finite examples, and carries the ratio of the visible first-exit vertices into a finite-window original-law bound. This gives b_vis at most b_single at most b_old, while sech-squared(6 beta_c) b_old is at most b_single under identical optimization and root-mass averaging. The last comparison applies to singleton retention only. The visible path budget may contain many vertices and still needs an original-law estimate.

TSB uses a root-preserving leaf-pruning order. The final ell seeds lie in B_(ell-1), and their exact weighted component sum is the expected number of full components meeting that suffix and the target. It is at most the sum of their actual full-domain arms. With the floor-defined k_*(t) tending to infinity and ell=min(k_*,N), the tail is at most
\[
 \varepsilon_t
 =k_*(t)\theta(\lfloor t/2\rfloor)
 \le\sqrt{\theta(\lfloor t/2\rfloor)}\longrightarrow0 .
\]
The zero-theta convention and integer suffix cardinality are explicit. No decay rate is assumed. An actually bounded seed set does not acquire a growing number of vertices.

For real R,T with T at least R and t=floor(T) at least four, the unchanged finite-free hard-box FK root-mass law satisfies
\[
 Q_{R,T}\ge1-\nu^f_{R,T}(\mathrm{BAD})
 -E_{\nu^f_{R,T}}[
 \mathbf1_{\mathrm{GOOD}}\min\{1,h_T(K)\}]
 -\varepsilon_t .
\]
The full K^+ meets the target on BAD, where q is exactly zero. All head rows retain their original later-seed holes. The first-exit cut sum bounds an arm from above, so the small omitted tail does not bound the omitted flux rows. All fixed-window limits precede original FK averaging and the final all-real limit with one fixed c.

The near-boundary probability and remaining capped head mean are still unpaid. Their sum below one would be a sufficient estimate for a Q floor, not a proved necessary condition. TSB also gives nu(|K^+| at most k) at most k/chi; the easy no-head sector has no automatically positive biased mass. No original Q or Binder floor is established.

The [native-domain diagnostic](../input/batch93-native-backbone-probe.md) retains a finite rho_D-to-rho_H exact density and its inspected-zero-count event, but its subsequent relaxation has no universal pointwise gain. For P46's first-hit target-ball transplant, J is empty and the actual multipoint source normalizers remain as a different residual denominator after exterior integration. The direct transfer pays no average estimate. This is unadopted research history.

Peer P333's reported local IIC meeting and almost-sure eventual intersection results retain their different laws and unpaid uniform marked-source errors. Source-ledger intake does not close those errors here. Separately published own91 MCF remains the stronger radial comparison at t_R/(C_R/W_R) tending to infinity under its stated bounded-response hypotheses; the original magnetic upper margin is still absent.

The fixed pure power, full-real-mesh field-law convergence and uniqueness, positive non-Gaussian amplitude and complete OS/clustering/Möbius/SCT conjunction remain open. Conditional all-Schwartz mixed-moment transfer remains paid once the required field-law limit is supplied. See the [report](batch93-report.md) and [resumption](../input/batch93-resumption.md) for exact object/source history and the next quantitative questions.

## Batch 92 status — two proved interfaces, with their original quantitative inputs open

The original fixed-model target remains **OPEN**. [OCB](../work/ordered-seed-vacuum-cavity-bound.md) pays the ordered component/current interface:
\[
 E_HN_{U,B}=\sum_iE_{H\setminus W_i}
 [1_{\{C(a_i)\cap B\ne\varnothing\}}r_H(C(a_i),W_i)^2].
\]
A finite first-exit bound on each retained domain then gives a cut-sum upper bound. With the original independent infinite double vacuum and original hard-box root-mass law,
\[
 Q_{R,T}\ge1-E_{\nu^{\rm f}_{R,T}}b_T(K).
\]
The cap, boundary-overlap cost, seed-order infimum and fixed-window limit are part of the statement. Neither a qualitative fixed-seed arm limit nor a strict finite example estimates this all-real-scale average at one fixed c.

If that average were eventually at most \(\theta<1\) for the same fixed \(c\ge\max(16,2C_B)\), existing VCB/FBR would give original FK confinement at least \((1-\theta)/2\). This is a conditional implication, not a newly proved confinement probability.

[HVB](../work/homogeneous-field-variance-budget.md) pays original homogeneous-field lower-response and upper-variance inequalities. For \(\kappa_R=S_R/W_R\to2^{-3/2}\), a fixed \(E_R(u_0)\le\theta<1\) would force
\[
 \limsup \overline V_R(u_0/\sqrt{C_R})/C_R\le2^{-3/2}\theta,\qquad
 \limsup V_R(u_0/(2\sqrt{C_R}))/C_R\le2^{-1/2}\theta<1.
\]
It also requires \(\theta u_0\ge\tanh(2^{3/2}u_0)\). The magnetic upper margin remains unpaid; variance contraction alone has the wrong logical direction to establish it.

The [six-report intake](../input/batch92-frontier-intake.md) updates other routes without conflating their laws. In particular the P45 logarithmic approximation error and P43 source-square response budget are already paid at their stated hypotheses, while the source-bearing event mean and inverse-source cost remain. They cannot be replaced by OCB's double vacuum without a new comparison.

The [cavity diagnostic](../input/batch92-cavity-flux-diagnostic.md) retains the positive pinning-response remainder and the negative outer-domain correction. Deleting the remainder or using an upper bound with the wrong sign would be invalid. It remains unadopted. The next bounded exploration keeps the component-ratio suppression before taking a first-exit sum.

Both main proofs passed full review and final binding; OCB's first-raw integer-radius defect and renewed full review are retained explicitly. The [report](batch92-report.md), [resumption](../input/batch92-resumption.md) and [source/history index](../input/batch92-source-index.json) give exact identities. No Binder floor, fixed exponent, full-mesh field law, smooth conformal kernels or full OS/Möbius conclusion is inferred. The existing conditional all-Schwartz mixed-moment transfer is not reopened.

A final guard discovered separately published own91 before any local tree/commit/ref write. [Its complete source intake](../input/batch92-late-own91-intake.md) now credits BFA's bounded future expansion and positive actual complete-history event under the unchanged collapse/crossing family, MCF's smaller \(t_R/(C_R/W_R)\to\infty\) radial transfer schedule, and TCP's exact rare conditional-atom obstruction. None pays the original OCB average or magnetic margin. The current OCB/HVB batch is numbered92 and preserves all remote91 files; frozen main/review bytes remain unchanged.

## Batch 91 status — three complete proofs; original amplitude and field theorem still open

The [report](batch91-report.md), [late-state intake](../input/batch91-resumption.md) and [exact source index](../input/batch91-source-index.json) adopt BFA, MCF and TCP after one complete independent review each. Required corrections: zero in all three complete proof reviews. All six raw main/review bodies remain byte-identical, with their formation90 history preserved. Current publication91 follows the later actual remote VCB batch90.

**Query progress.** [BFA](../work/bounded-source-response-future-alternative.md) proves the exact bounded actual-history balance

\[
\mathcal H_E(f)=\mathcal H_E(\bar T^+)+\mathcal H_E(\bar A^{\rm sh}-\bar B^{\rm src})+\varepsilon_R,\qquad
|\varepsilon_R|\le B_p\ell_R^{1-1/p}.
\]

The complete absolute future variation is uniformly integrable. On the unchanged original H/IP-H collapse family and positive crossing premise, an actual complete-history event has fixed positive probability and one of the two source-sensitive contributions is positive. It retains four weak prospective source kernels, original free variance and small terminal observer response. It does not prove the family hypotheses, a particular finite-graph occupation, or an individual query discrepancy floor. BFA33's bounded sufficient upper mean remains unproved.

**Magnetic progress.** [MCF](../work/critical-radial-magnetic-coupling-flow.md) gives the finite GHS barrier and actual radial two-sided mean comparison. At \(\lambda_R=C_R/W_R\), \(t_R/\lambda_R\to\infty\) transfers an existing bounded response or fixed-amplitude margin, in either direction, with a noncircular reverse argument. No such margin is obtained. All radial thermodynamic limits precede changing \((t,h,R)\), and the original source normalization is kept.

**Boundary progress.** [TCP](../work/two-channel-parity-conditioning.md) disproves a universal conditional parity-success atom on its induced fixed-coupling family and proves the old failure coefficient one sharp there. Its unconditioned cost tends to zero, so it does not refute the growing full-box root-mass target. Existing VCB's \(Q_{R,cR}\ge q_0>0\) condition remains the actual unpaid geometric estimate.

Late P45 CE's current-event error \(\ell_R[1+\log(3/\ell_R)]\) is paid without the additional IP-H moment; it applies to the \(\chi-f\) comparison, not automatically to BFA's different future error. Its inverse shifted-source weighted event mean is still open. The original target remains **OPEN**: fixed pure power, all-real-mesh field-law convergence, non-Gaussian limiting amplitude, full OS/clustering and Möbius/SCT. The existing mixed-moment transfer remains available after the required field law.

## Batch 90 status — a proved event comparison, with the fixed-ratio probability still open

The original target remains **OPEN**. [VCB](../work/vacuum-set-connection-completion-bound.md) and its [complete review](../work/review-vacuum-set-connection-completion-bound.md) now give
\[
 e^{-L_T(K)}\ge q_T(K),\qquad
 Q_{R,T}=E_{\nu^{\rm f}_{R,T}}q_T(K),\qquad
 \nu_R(K_\infty(0)\subset B_T)\ge(1-\delta_{R,T})Q_{R,T}.
\]
The random-current probability uses two independent full original critical vacuum currents and the closed one-neighborhood of the actual root set. Its finite-coordinate formulation preserves the required order of limits. The actual hard-box root-mass law is unchanged.

**Next quantitative target:** prove \(Q_{R,cR}\ge q_0>0\), eventually for the desired real-scale family and one fixed \(c\ge\max(16,2C_B)\). If this is paid, VCB gives confinement at least \(q_0/2\) and
\[
 \nu^{\rm f}_{R,cR}\{L_{cR}(K)\le\log(2/q_0)\}\ge\frac{q_0}{2-q_0}.
\]
The source contains no proof of that hypothesis. Its stronger separated-sector and moving-annulus criterion is also conditional. A bound for each fixed root set, or a freely chosen \(T_R\), does not supply the fixed-ratio statement.

The comparison bypasses ABP's sufficient odd-obstruction first-moment threshold by bounding the success probability itself. It does not turn the volume-sized first-moment upper bound into a uniform budget. BPC and ABP's common parity content remains counted once; ACT's terminal completion transfer and RFM's positive-field comparison retain their previous scopes.

A later bounded reading of arXiv:2510.23423v2 finds an all-dimensional first-exit lemma, followed by a quantitative selected-domain input explicitly for \(d\ge4\). It is an exploratory source, not a three-dimensional annulus estimate or an added VCB premise. The fixed cubic magnetic margin also remains open.

The [report](batch90-report.md), [resumption](../input/batch90-resumption.md) and [exact source/history index](../input/batch90-source-index.json) record the paid statements, complete review and remaining original-law problem. No field-law, fixed normalization exponent, non-Gaussian Binder floor, smooth conformal kernels or full OS/Möbius conclusion is inferred. The conditional all-Schwartz mixed-moment transfer is not reopened as a separate UI gap.

## Batch 89 — exact boundary events, sharp local attenuation and magnetic nonimplication

**Publication numbering and actual-state reconciliation.** STA, ABP and MGB were formed under local draft batch88 at the verified batch87 handoff 1b13e762a9e22e6ad3301324844fcd07a5fa73c1. Before any tree, commit or ref attempt, the full guard found different remote88 results BPC/ACT/RFM, published in e986cfaaea2af71e4f13440396b9ea06f1bef436 and handed off in f78c4535020741b8d9647b2ab10411fc533cd250. Publication89 therefore begins from actual main f3c718c0ae26d8282fe3049ae5a03b7ff0a7ce92, tree e8b4b8d88b81b727c635f408c44276a97141d626, with 1,061 own leaves. The accepted main/review bytes and their older formation labels remain unchanged. All remote88 files are preserved.

The [later own88 intake](../input/batch89-late-own88-intake.md) proves the BPC/ABP parity overlap and distinguishes ABP's additional two-edge-cut formulas. It also adopts ACT's exact completion-density norm and RFM's actual critical radial response comparison at their stated scopes. None supplies the original missing amplitude. The [entire unpublished local88 source history](../input/batch89-unpublished-local88-source-index.json) is a historical record, not the remote88 index.

**Original critical 3D Ising non-Gaussian conformal scaling-limit target: OPEN.** Formation follows the actual batch87 handoff **1b13e762a9e22e6ad3301324844fcd07a5fa73c1**. The [research report](batch89-report.md), [resumption](../input/batch89-resumption.md) and [complete source/review history](../input/batch89-source-index.json) retain the fixed original state and all quantifiers.

The main constructive result is [ABP](../work/actual-boundary-parity-completion.md): the actual boundary remainder is \(-\log p_T(K)\), with p an explicit event of the original unequal-domain vacuum currents. A distinct exact two-vacuum formula expresses off-diagonal edge response by half a two-edge-cut probability, preserving the NBB cancellation. ABP's stated positive-sector odd-obstruction criterion would imply a bounded-cost quantile and FBR confinement, with explicit constants. The required scale-uniform sector estimate is still open.

[STA](../work/weak-source-current-information-obstruction.md) rules out a stronger pointwise source-attenuation inference on genuine finite-deletion critical cubic graphs. Its exact cycle saturates the source-square payment while retaining positive local conditional discrepancy. It pays the displayed initial and next-answer guards, not the complete original stopped-history event. The construction's original four-mark tail mass vanishes at fixed R.

[MGB](../work/scalar-magnetic-envelope-with-uniform-response.md) proves that a stated conjunction of finite Lee--Yang, all-field scalar envelope, flat physical-site response, diverging row bubble and LC-type lower modulus still permits a Gaussian standardized limit. It includes inherited-coupling induced-domain bounds. Its changing dense finite graphs do not replace the original spatial model or refute its expected non-Gaussian field.

| Original route | Retained paid input | Next unpaid estimate |
| --- | --- | --- |
| Actual current information | CED determinant payment; HLE/ARV's exact weighted late information and free variance; STA's local sharpness | Correct original weighted source-history occupation and a valid transfer to positive physical-spin capture |
| FK boundary confinement | FBR completion quotient; NBB cancellation; ABP exact parity and edge-cut laws | Positive original root-mass sector with controlled odd obstruction or a suitable set-separation estimate |
| Magnetic response | MR/LC finite-source inequalities and qualitative critical magnetic continuity | Strict upper response gap at one fixed normalized amplitude, using the original spatial variance |
| Full field | Existing conditional moment-transfer mechanism and earlier reductions | Fixed pure-power normalization, full-real-mesh uniqueness, non-Gaussianity, smooth kernels and complete conformal/OS conjunction |

The [late peer intake](../input/batch89-frontier-intake.md) reads five reports in full without importing their linked proofs as newly reviewed inputs. The [primary magnetic-source intake](../input/batch89-magnetic-source-intake.md) finds the candidate checked quantitative theorems conditional or outside the original cubic graph scope. Its elementary source-amplitude calculation concerns the particular MR sufficient condition, not a proof that the magnetic route is impossible.

Each of STA, ABP and MGB has one complete nonauthor review and a separate exact final binding by that same reviewer. Root's author calculations do not add votes. All other units remain read-only. The original question remains open after this batch.

## Batch 88 — three exact interfaces; original amplitude still unpaid

**Original complete claim: OPEN.** The [report](batch88-report.md), [resumption](../input/batch88-resumption.md), [source/review/history index](../input/batch88-source-index.json), and [artifact check](../checks/batch88-artifact-report.json) distinguish the proved identities and upper bounds from the missing positive amplitude. The real remote87 work and all prior own leaves are preserved.

### 88.1 Actual FK completion

[BPC](../work/boundary-cost-parity-clearance.md) proves
\[
 e^{-L_A^H(K)}
 =e^{-J_{\mathsf c}}P_{H,H_0}^{\varnothing,\varnothing}
   (n_{\mathsf c}=0,\mathcal E_K).
\]
The event uses parity of cut counts on components of the total current restricted to the middle set. The first restricted current is generally sourced. Removing the common cut, the number of offending components is even; a coarse count \(M_K\le1\) suffices. Fixed-T,K local-current total variation follows from finite-spin generating functions and tightness. Mixing against the same physical ball-mass FK bias gives the exact conditional probability criterion in BPC25–26.

The missing estimate is a uniform lower bound for the actual cost-weighted event on moving root sets. Neither the old product majorants nor the new representation supplies it.

### 88.2 Explicit affinity completion and terminal response

[ACT](../work/affinity-completion-terminal-response.md) proves, for \(1<p<2\),
\[
 \left\|\sum_{k<\nu_\varepsilon}M_kh_k\right\|_p
 \le p\left(\frac2{2-p}\right)^{1/p}\|1_A\xi\|_p .
\]
Its full-record density \(J_g\) is bounded by this compensator. Hölder transfers the actual NQ terminal source/prediction and nonlinear-square upper bounds to the specified original-P completion. Under the entire HLE positive-crossing and moment hypotheses, the late affinity mass survives a small terminal-response restriction.

That final restriction depends on the future ordinary record and is not a predictable query selector. The prefix inverse-source-weighted mixed response and a positive legal odd-spin energy remain unpaid. No arbitrary completion or common spin-to-marked-current kernel is inferred.

### 88.3 Original critical radial positive-field comparison

[RFM](../work/critical-radial-positive-field-comparison.md) combines the exact finite field-shift coupling with P337's genuine Wells comparisons at the fixed original \(\beta_c\). After exhausting at fixed \(t,h>0\),
\[
 \ell_t m_c((\ell_th-D_t^-)_+)
 \le m_t(h)\le h/t+s_tm_c(s_th+D_t^+),
\qquad
 \left|m_t(h)/m_c(h)-1\right|\le Kt^{-1}(1+h^{-1}).
\]
This gives uniform relative magnetic matching on positive compact u intervals when \(h=u/\sqrt{C_R}\) and \(t_R/\sqrt{C_R}\to\infty\). The source remains \(w_R(x)=e^{-|x|^2/(2R^2)}\); both responses use the original \(W_R,C_R\). The existence of a fixed margin below one transfers in either direction, but neither margin is proved.

The RP44 qualitative branch decay and LC's implication from such a margin to a Binder floor are old inputs. No radial GHS, critical radial tuning, zero-field fourth-derivative interchange or spin-query identification is used.

### 88.4 Independent reviews and unresolved full target

BPC/ACT were accepted at their exact first freezes. RFM v2 closes one necessary scope sentence correction; all old text and the actual diff are retained. A separate report scope review closes its own source-normalization transcription correction and is not an additional main-proof vote. Root is a BPC coauthor, not its independent reviewer.

The original non-Gaussian amplitude, fixed pure power and full all-real-mesh field law, smooth separated Schwinger kernels, full scalar OS/clustering and Möbius/SCT remain open. All Schwartz mixed moments retain their existing implication from the correctly established law limit. No mathematical program or old checker was used.

## Historical batch 87 — complete observation bounds and sharp relative spin-sampling threshold

**Original critical 3D Ising non-Gaussian conformal scaling-limit claim: OPEN.** Publication batch87 continues from actual main 9f7235e8a95a757cba67f6eb201b43ddcd9e910a after the published remote86 handoff. The [resumption record](../input/batch87-resumption.md) assesses all twelve other units at exact reading scopes; they remain read-only and equal-status. [Source and immutable review history](../input/batch87-source-index.json) identifies every adopted premise and reviewer.

**Publication numbering and source history.** These three manuscripts were formed and fully reviewed under the local draft label batch85 at source checkpoint **2b63a3ed6ada2947a7ee7d42574695effad34a52**. Before any tree, commit or ref write, the final guard found that different own-unit results had meanwhile been published as remote batches85 and86. Publication batch87 therefore starts from actual main **9f7235e8a95a757cba67f6eb201b43ddcd9e910a**, tree **92c7eab773de2a097fcb8b21e705c2b505315e59**, with **1,037 own leaves**. The raw, canonical and final-review bodies retain their local batch85 formation label and exact immutable identities; they are not the published remote batch85 papers. The five overviews are based on the new remote86 bodies. No remote85/86 work is overwritten.

**Late actual-state intake.** The newly published [HLE](../work/late-source-hellinger-energy.md) and [ARV](../work/affinity-retained-free-variance.md) pay, under their exact original-record hypotheses, late standardized quadratic current-answer information and affinity-weighted ordinary free-graph variance retention. Neither identifies the current transcript with RS's q-only spin channel or gives active odd-block spin energy. [BMQ](../work/fk-boundary-majorant-quantile-obstruction.md) and [NBB](../work/fk-cut-edge-response-and-boundary-density.md) rule out bounded positive quantiles for two specified deterministic full-space two-point majorants, including the cut-only version; they do not prove divergence of the actual boundary cost. The remaining FK interface must retain the actual weakened-law covariance and its negative fourth-cumulant cancellation. Full main/direct-review intake scopes are separately recorded; they add no review votes to RS/SRT/NRC.

### 87.1 Original two-replica information: prescribed and adaptive records

For a nonnegative source \(M\), \(C=EM^2\), \(F_x=E(M\sigma_x)\), \(s_x=F_x^2/C\), and two independent original replicas, put \(H=MM'/C\). [RS/RA](../work/raw-spin-complete-overlap-budget.md) proves the complete-posterior estimate
\[
 {\cal J}(Y)=E\{E(H\mid Y)^2\}
 \le\left(\sum_x\varepsilon_xs_x\right)^2
      +\sum_x\varepsilon_x(1-\varepsilon_x)s_x^2.
\]
The observer here is prescribed, q-only, with independent symmetric binary-input local channels; \(\varepsilon_x\) is the balanced squared reliability after valid same-site grouping. Finite observers retain the exact original \(N^2/D\) posterior. Countable records use \(L^2\) martingale limits, not an asserted infinite reference-product density.

The pinning half-response bound of coefficient one is published EGC/DSS input. FI's scalar prediction comparison first replaces each prescribed channel by erasure. Enhancement to the separate replica pin vectors preserves their independence, so their one-replica information budgets multiply. This yields \(s_*^2({\cal B}^2+{\cal B})\), including \(N^2s_*^2\) for at most \(N\) hard queries.

For an adaptive policy, use \(\theta_k=\|K_k^+-K_k^-\|_{\rm TV}\). The common-part decomposition provides an actual channel simulation by a predictable erasure; after an opening, the enhanced history includes both raw spins. Conditional replica factorization survives the original policy, stopping and repeated sites. With pathwise
\[
 \sum_k\theta_ks_{y_k}\le a,\qquad
 \sum_k\theta_k(1-\theta_k)s_{y_k}^2\le d,
\]
the nonnegative remaining-budget potential gives \({\cal J}\le a^2+d\). The shared-opening second-order term is explicitly paid. Squared reliability, total variation and an expectation-only random budget are not interchanged.

At the actual full Gaussian source, define \(b_R=W_R^2/C_R\), \(\lambda_R=E(M_R\sigma_0)\), \(a_R=C_R/(\lambda_RW_R)\ge\vartheta_0>0\), and \(m_R=m_c(W_R/C_R)\to0\). The complete LC proof supplies \(\delta_Rb_R\ge3/(4m_R^2)\), hence
\[
 \frac{{\cal J}}{\delta_R}\le
 \frac{4m_R^2}{3a_R^4b_R}({\cal B}^2+{\cal B}).
\]
A fixed fractional capture \({\cal J}\ge\alpha\delta_R\) requires
\[
 {\cal B}\ge
 \frac{\sqrt{1+3\alpha a_R^4b_R/m_R^2}-1}{2}.
\]
The same conclusion applies to the adaptive deterministic pathwise TV budget. For each retaining domain with \(r_S=C_S/C_R\ge\eta\), fixed \(0<\eta<1\), its own law gives the additional denominator \(r_S^3\). The actual current-domain failure probability is at most \(KR/[(1-\eta)n]\). [Full RS review](../work/review-raw-spin-complete-overlap-budget.md).

This is a necessary cost for complete information. It gives no positive posterior odd-minus-even energy certificate and no identification with a source-current transcript. It does not turn LC's scale-dependent positive deficit into a positive limiting Binder floor.

### 87.2 Actual one-replica sampler: exact relative threshold

[SRT](../work/relative-binder-random-spin-queries.md) retains the original-spin experiment of P338 RQ. Conditional on the original configuration, positions \(J_i\) are independent with weights \(w_x/W\); repeated positions return the same spin. With \(X=M/\sqrt C\), \(b=W^2/C\), and \(Z_N=(\sqrt b/N)\sum_i\sigma_{J_i}\),
\[
 V_N=EZ_N^2=1+(b-1)/N,\qquad
 E(Z_N-X)^2=(b-1)/N.
\]
The exact fourth-moment partition gives
\[
 V_N^2\delta(Z_N)=\frac{(N)_4}{N^4}\delta+
 \frac6N+\frac{4b-15}{N^2}+\frac{b^2-4b+9}{N^3}.
\]
The sampling contribution is strictly positive for every \(b\ge1,N\ge1\). In particular, a single sampled spin has normalized diagnostic one irrespective of the original diagnostic; this is not a non-Gaussianity proof for the original field.

For \(b\to\infty\), \(0<\delta\le1\), \(\delta b\to\infty\), put \(T=(b^2/\delta)^{1/3}\). Then
\[
 V_N^2\delta(Z_N)/\delta\to1
 \quad\Longleftrightarrow\quad N/T\to\infty.
\]
The finite window \(N/T\to\lambda>0\) has limit \(1+\lambda^{-3}\); \(N/T\to0\) gives divergence. At \(N/b\to\rho>0\), the uncalibrated normalized ratio tends to \((\rho/(1+\rho))^2\). These exact population conclusions sharpen RQ's additive-error presentation by using LC's actual lower scale; neither the original sampler nor exact algebraic inversion is claimed as new.

LC bounds \(T_R\le(4/3)^{1/3}b_Rm_R^{2/3}=o(b_R)\). Thus any fixed \(0<\gamma<2/3\) gives
\[
 N_R=\lceil b_Rm_R^\gamma\rceil=o(b_R),\qquad
 V_{N_R}^2\delta(Z_{N_R})/\delta_R
     =1+O(m_R^{2-3\gamma}).
\]
However \(\delta(Z_{N_R})/\delta_R\sim m_R^{2\gamma}\to0\) and \(E(Z_{N_R}-X_R)^2\sim m_R^{-\gamma}\to\infty\). This is calibrated fourth-deficit transport, not field reconstruction or statistical estimation sample complexity. The domain-uniform extension retains \(W_S,C_S,\delta_S,b_S\) and conditions on the original current domain before sampling its free-spin law. [Full SRT review](../work/review-relative-binder-random-spin-queries.md).

### 87.3 Auxiliary Gaussian endpoint: balanced-source classification

[NRC](../work/balanced-source-radial-curvature.md) keeps exactly \(Q_L=\beta_c(6I-\mathcal A)\), including the killed boundary diagonal, and \(\tau'_{L,x}(0)=g_{L,x}^{-1}\). P337 RC supplies the full quadratic coefficient and local diagonal. For a fixed finite source \(b\) with mass \(m_b\), the new classification under uniformly bounded second jets is:

| Fixed source sector | Second variance curvature |
| --- | --- |
| \(m_b=0\) | Uniformly bounded; pointwise jet limits give an absolutely convergent coefficient |
| \(m_b\ne0\) | \(m_b^2{\cal K}_L(\delta_0)+O_b(\log^2L)\), hence positive order \(L\log L\) |
| Nonzero \(m_b=0\), separate exact row-sum jet | Negative order \(\log L\) |

The balanced Fourier cancellation gives \(u_\infty=O_b((1+|x|)^{-2})\), a killed boundary correction \(O_b(L^{-2})\), and \(\ell^2\) convergence rate \(O_b(L^{-1/2})\). The cubic kernel convolved with the dipole envelope has a necessary logarithm but is summable after the second dipole factor. The row choice is an unbounded second-jet sequence and has its own exact unordered-pair energy proof. [Full NRC review](../work/review-balanced-source-radial-curvature.md).

All statements differentiate first in finite volume, then take the box limit. No fixed positive-time measure, uniform Taylor remainder, macroscopic changing source or Schwartz-field theorem follows.

### 87.4 Stopped route, review correction and next obligation

The [signed-bridge current note](../input/batch87-stopped-original-current.md) shows that thinning the dominant bridge orientation retains the exact finite disagreement law but also retains the shifted inverse-source denominator. Removing that thinning introduces an unpaid nonnegative gross-killing term. Recent original-Q clocks do not pay either by themselves.

The RS v2 full review required the range \(0<\eta<1\) and clarified the finite-observer density statement. Exactly those changes were made in a separate v3 raw and fully reread. SRT's analogous range was amended before first save. NRC's opening coupling scope was corrected before review. Every full old body and exact author revision is separate from pure canonical history/navigation maps. No new mathematical computation was used.

The still-open physical target is a fixed nonlinear amplitude at the correct variance scale, for example a fixed \(u_0\ge2\) with \(W_Rm_c(u_0/\sqrt{C_R})/(u_0\sqrt{C_R})\le\theta<1\) for all large real \(R\). The already retained all-amplitude response would then give \(\delta_R\ge3(\theta^{-1}-1)/u_0^2>0\); the missing estimate is the premise, not that algebraic implication. Even after that non-Gaussianity step, the original pure exponent/amplitude, full-real-mesh joint law, smooth separated kernels, and full OS/Möbius including SCT remain unresolved. All Schwartz mixed moments remain part of the target, with the already paid automatic moment implication after the correct field-law limit; there is no new independent moment-UI claim.

## Batch86 — cut-edge response and near-full free variance at late information loss

**Original target remains OPEN.** The [resumption](../input/batch86-resumption.md), [report](batch86-report.md), [source index](../input/batch86-source-index.json) and [late QVL intake](../input/batch86-qvl-intake.md) follow the fully verified batch85 publication. No prior proof, review or peer unit is modified.

[NBB](../work/fk-cut-edge-response-and-boundary-density.md) replaces the exact FBR incident-edge interpolation by cut-edge interpolation while retaining all internal K couplings. A new actual finite-free FK estimate gives phi(|K|>=n,b(K)<=epsilon|K|)<=C exp(-gamma n), including the full-lattice exterior cut edges. Its unnormalized first moment is uniformly bounded, so the actual root-mass law gives a bad-sector probability at most C_0/chi_free. At fixed T=cR on the original SQ list, the smaller original-G cut majorant still has small-cost bound C/lambda_R+C_cMR^4/lambda_R^3 and Laplace certificate O_c(R^(-1/2)). These estimates supply neither divergence of the actual cost L nor a positive lower bound for its completion Laplace factor.

[ARV](../work/affinity-retained-free-variance.md) combines peer QVL's original proper-Q ordinary-variance budget with the HLE lower barrier. The stopped product identity pays the affinity measure's post-query cumulative variance loss at 6 delta/sqrt(epsilon). Under the full HLE sequence, initial-moment, threshold and positive-crossing assumptions, the selected late weak-source class may additionally impose surviving original free variance greater than (1-delta^zeta)V, 0<zeta<1, with the same eventual original-P occupation tail. This is an ordinary free-field statement on H_k, not a claim about actual spins conditioned on the current source record.

Both [NBB](../work/review-fk-cut-edge-response-and-boundary-density.md) and [ARV](../work/review-affinity-retained-free-variance.md) have complete independent nonauthor reviews. Source and freeze histories remain exact. No mathematical simulation or formal checker was used.

The remaining original-model step is actual cut-covariance control before the cumulant cancellation is lost, or a legal transfer from current-answer information to positive spin energy. Fixed pure-power normalization, full-mesh uniqueness, non-Gaussianity and the full Ward/OS/Mobius conjunction remain open.


## Batch85 — late quadratic information and an exact boundary-majorant obstruction

**Original target remains OPEN.** The [resumption](../input/batch85-resumption.md), [report](batch85-report.md), [source index](../input/batch85-source-index.json) and [revision archive](../input/batch85-revision.json) preserve the exact fixed critical-free cubic model, all-real-mesh quantifiers and equal-status source survey.

[HLE](../work/late-source-hellinger-energy.md) adds a paid normalized lower-likelihood stop to the original NS/CR observation. On the same H/IP-H collapse branch with uniform initial Lp and n_A>=n_0>0, it proves a positive original-P lower tail for late Hellinger occupation: the score exceeds n_0/48 with probability at least (n_0/(8B_p))^(p/(p-1)). The old source-square budget and FQD divergent cutoff survive; every permitted frozen core has both post-answer source correlations below delta^s. This is standardized quadratic conditional parity information, with no useful unweighted kernel bound, rate for the cutoff, macroscopic query location or residual-spin energy conclusion.

[BMQ](../work/fk-boundary-majorant-quantile-obstruction.md) uses the original SQ scales without a deficit-collapse assumption. For fixed sufficiently large c, the actual finite-free FK root-mass law satisfies nu_free(J<=M)<=C_cMR^4/lambda_R^3<=C'_cMR^(-1/2), and the same after every sector of probability bounded below. The exact FBR17 deterministic Lebowitz sum J has divergent positive moments and E exp(-alpha J)<=min(1,C_c alpha^(-1)R^4/lambda_R^3). Its upper-bound substitution cannot certify a bounded positive true-cost quantile. The actual completion factor E exp(-L), and therefore the confinement question itself, remain unestimated by this result.

The [HLE](../work/review-late-source-hellinger-energy.md) and [BMQ](../work/review-fk-boundary-majorant-quantile-obstruction.md) complete nonauthor reviews accept the exact revised bodies. One stopping-scope correction and one positive-root-support correction are preserved as actual history; the BMQ all-alpha estimate is a separate coauthor improvement. No numerical or formal mathematical check is claimed.

The [late peer audit](../input/batch85-late-peer-audit.md) records 3.3.3 SX/STA and LFR scope without pretending to have rereviewed their full proofs. The all-unit survey retains the already proved mixed-moment implication from field-law convergence. The actual next gap is an original-history information-to-spin estimate or direct control of the exact boundary response; fixed pure-power amplitude, full-law uniqueness, non-Gaussianity and full Ward/Mobius/OS conclusions remain open.


## Batch84 — conditional all-core control and a late original-record score

**Original target remains OPEN.** The exact fixed critical-free cubic model and requested pure-power, full-real-mesh, all-Schwartz-moment, non-Gaussian, scalar-OS and full admissible Mobius conclusions are unchanged. See the [resumption](../input/batch84-resumption.md) and [source index](../input/batch84-source-index.json).

On the same H/IP-H deficit-collapse family and original NS/CR law, [CED](../work/scalar-core-envelope-first-disagreement-drawdown.md) bounds the supremum over all permitted finite articulation-erasure cores by the existing finite first-disagreement budget. In particular, for 0<s<1/2 its retained predictable class has every core's two frozen post-answer source correlations below delta^s. The finite T-join lower bound applies before any further answer-dependent pruning. CED's normalized actual-record score yields positive-probability downward likelihood variation under the original P whenever the retained crossing mass n_A is bounded below.

[FQD](../work/fixed-query-source-disagreement-delay.md) proves fixed-query vanishing by finite signed characters, absolute M4 fourth-defect comparison and legal pair/vacuum mixing. It constructs a deterministic sequence-specific m_n tending to infinity. Applied to CED28, it leaves disagreement mass at least n_A-o(1) after that cutoff. If n_A>=n_0, the same actual-P score exceeds n_0/12 with probability at least (n_0/(4B_p))^(p/(p-1)); on that event its selected downward log variation exceeds -log(1-n_0/12). All weights, initial marks, stopping priorities and strict k<nu convention are preserved.

The late P331 P39 result already has the same fixed-m and diagonal conclusions; FQD is a distinct reconstructed proof, not a first-result claim. The [late-source audit](../input/batch84-late-peer-primary-audit.md) also records the credited P38 finite-Lambda_M repair of Panis (5.23). The monotonicity step is used only for beta in [beta_c/2,beta_c], with the inner parameters fixed before the outer radius; no growing-window rate is claimed.

Still missing is a bound on the late original-record loss or a positive legal residual-spin energy overlap. Finite mass, positive cutoff-hit probability, long T-joins and selected downward likelihood variation do not by themselves supply that overlap. The existing OC terminal statistic has its separate small-energy limitation on the collapse branch. Broader pure-normalization, full-limit uniqueness and conformal/Ward main-term problems remain.

Late bounded peer intake updates earlier summaries: 3.3.8 reports an original plane-grid nonlinear gain O(r^2/chi_L), useful for r=o(sqrt(chi_L)); 3.3.10 reports all auxiliary Gaussian degree>=2 tested remainders paid and the full six-cap SCT shell split. Their remaining moving-root tails and actual signed Ward/SCT main terms are still distinguished from those now paid terms. Report-level reading supplies route context, not a new complete main-proof review.

## Batch 83 status — 2026-10-09: projected source weight paid; full critical occupation still open

The [RCF proof](../work/retained-core-source-feasibility-budget.md), [complete review](../work/review-retained-core-source-feasibility-budget.md), [resumption](../input/batch83-resumption.md) and [source index](../input/batch83-source-index.json) are complete. **The original fixed critical non-Gaussian conformal-limit target remains OPEN.**

For either separately constructed old NS or TIP law, with its own loss l<=delta and the same original V and c=3-2delta,
\[
 E_P\sum I\,\kappa\chi_Bs_B^2|q-p|
 =cE_Q\sum I\,\Theta_{\rm br}^{-1}s_B^2|q-p|
 \le l .
\]
The target-blind core has projected predeletion source correlation s_B. Its insertion chi_B and the branch source/vacuum factor Theta_br are distinct. Original-P covariance retention kappa>=rho pays s_B² TV at l/rho; shifted-Q branch retention Theta_br<=Lambda pays it at Lambda l/c.

A core source T-join of at most L actual edges gives unweighted costs at most t^(-2L)l/rho and Lambda t^(-2L)l/c. Taking L=floor(a log(1/delta)), a<1/[2log(1/t)], gives decay on that class. No proof places a necessary amount of the critical history cost in it. The external branch factor can be arbitrarily small; the core weight is not removed globally.

The sole complete nonauthor review covers all 749 raw LF, 36 tagged formulas including RCF18a, 53 full displays and every unnumbered proof. It finds 0 required mathematical corrections and 0 required source corrections. The same reviewer completed the exact canonical/map binding. Only raw LF3 and LF739 receive history/navigation appends; all original proof/source text and reference definitions remain byte-identical.

Late intake distinguishes actual P331 branch/canonical mean bounds and P334 certified affinity payment from the remaining routed-core and joint long/extreme tail. P333 initial source moments do not become adapted cost-bias moments; complete quotient control does not supply a native positive floor. P335's axial branch is conditional on BH. Uniform Binder, pure normalization, full-field uniqueness, the scalar OS conjunction and full Möbius covariance remain open.

## Batch 82 status — 2026-10-09: priority transfer proved; annealed occupation still open

The [TIP proof](../work/tip-priority-current-transverse-budget.md), [complete review](../work/review-tip-priority-current-transverse-budget.md), [resumption](../input/batch82-resumption.md) and [source index](../input/batch82-source-index.json) establish a new nominal query policy on the original critical free current law. **The original non-Gaussian conformal-limit target remains OPEN.**

For the original nonnegative source, let \(V=E X_w^2\), \(\delta=-\kappa_4(X_w)/(2V^2)\), \(c=3-2\delta\), and \(t=\tanh\beta_c\). The new policy keeps its first nominal source empty or a pair. It preserves the actual ordinary loss bound and two distinct source-extinction masses:
\[
 l_\pi\le\delta,\qquad m_\pi=2-2\delta+l_\pi,\qquad
 K_{1,\pi}(1)=m_\pi,\quad K_{2,\pi}(1)=l_\pi .
\]
At every answered nonbridge, the first changed-source probability has the genuine Bernoulli kernel q and the original kernel p. The stopped likelihood gives the exact original-law occupation conversion. Writing \(\mathcal J_\pi=E_{Q_{1,\pi}}\sum|q-p|\),
\[
 \mathcal J_\pi\le
 \frac{l_\pi}{ct^2}
 +\frac1{cV}E_{\mu_\pi}\sum_k
    \frac{t}{N_k^2}\sum_{x,y\in C_k}w_xw_y|W_k^{xy}| .
\]
The final expectation is the unresolved transverse time budget. It retains the original source coefficients and every adaptive prefix weight. An almost-sure finite lifetime does not make it integrable.

On the explicitly specified original initial \(L^p\) family, the legitimate entropy chain yields
\[
 \mathcal I_\pi\ge
 \frac{m_\pi}{c}\log(1/\delta)-\log2-\frac{\log C_p}{p-1}.
\]
This necessary lower bound is not a uniform upper budget. An odds threshold pays the local KL/TV conversion only when that threshold holds; TIP does not guarantee it.

The pair conditional regression, zero separator sector and exact overlap identity are useful because they expose which local factors remain. The overlap cost is \((1-q)\Delta/G_H(u,z)^2\), with the ordered-target probability retained in its original-law sum. The finite even-cycle calibration shows that pair incidence and balanced odds do not remove this inverse-correlation amplification. It makes no claim about the frequency of such prefixes at growing critical scales.

### Current peer boundary and next direction

Later bounded intake at eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76 includes P334's general-source residual and retained articulation payment, P333's source-feasibility-weighted budget and fixed-root block-current confinement, and P331's matched-likelihood censoring. All are credited with their actual old-policy or source-law restrictions. Thus the next useful gain is a true original-law retained-occupation estimate or a bound on the unresolved core/detour sector, not the local pair invariant by itself.

The separate FBR route still needs a positive original root-mass-biased completion Laplace factor. A bounded positive-pinning/FK hit-set exploration retained genuine laws but obtained only a nonuniform surface estimate and exposed lost cancellations. It is logged as unfinished author exploration. P333 QTS sharpens the necessary thin-section scale but leaves its opposite small-positive-mass upper bound and the single-spectral-mass alternative unpaid.

The single complete TIP review and its exact binding pass with 0 mathematical/source corrections. This does not settle a Binder floor, pure normalization, all-real-mesh field-law uniqueness, all real Schwartz mixed moments, non-Gaussianity, the full scalar OS package or the required Möbius covariance. No original quantifier has been weakened.

## Batch 81 status — an exact boundary remainder in the original FK mass bias

**Original target: OPEN.** This batch adopts [FBR](../work/fk-root-mass-boundary-remainder.md), its [complete independent review](../work/review-fk-root-mass-boundary-remainder.md), [resumption](../input/batch81-resumption.md) and [source index](../input/batch81-source-index.json).

### What the free-box estimate pays

For the original critical free FK root cluster, put
\[
 \mathcal E(R,T)=E_\phi[|K(0)\cap B_R|;\ K(0)\not\subset B_T],
 \quad
 \chi_R=E_\phi|K(0)\cap B_R|,
 \quad
 d_{R,T}=\chi_R-\chi_{R,T}^{\mathrm f}.
\]
FBR applies BS's actual reflected-image estimate and all-scale susceptibility comparison to a fixed root, proving \(d_{R,T}/\chi_R\le CR/T\) for every real \(R\ge1,T\ge16R\). This uses integer cube floors and no regular-scale subsequence.

The exact new decomposition is
\[
 \mathcal E(R,T)
 =d_{R,T}
 +E_{\phi_{B_T}^{\mathrm f}}
   \!\left[|K_{B_T}(0)\cap B_R|
     (1-s_{B_T}^{\infty}(K_{B_T}(0)))\right].
\]
The second term is nonnegative. The contained-cluster probability ratio \(s\) is obtained from finite normalized partitions with its essential external-edge exponential. A fixed-\(R,T\) free-volume limit defines it in the original state without an infinite partition function.

The positive term has two exact interpretations: already connected inner mass that leaves in a suitable monotone root-set coupling, and the susceptibility loss after deleting the vertices reached by outside FK clusters. Neither interpretation identifies it with the deterministic two-point loss.

### The remaining quantified boundary obligation

Let \(\nu_{R,T}^{\mathrm f}\) bias the actual free-box root cluster by its \(B_R\) mass, and let \(L_T=-\log s_{B_T}^{\infty}\). Then
\[
 \nu_R(K(0)\subset B_T)
 =(1-d_{R,T}/\chi_R)
   E_{\nu_{R,T}^{\mathrm f}}e^{-L_T}.
\]
The exact nonnegative cost is
\[
 L_T(K)=J(K,B_T^c)
 +\int_0^1\sum_{e\in\partial B_T}J_e
   [G_t(e)-G_{K^c,t}(e)]\,dt .
\]
Every correlation here belongs to a genuine zero-field free model with weakened boundary couplings and the stated induced deletion. A fixed positive bounded-cost quantile, or a bounded mean as a stronger sufficient condition, would complete a fixed-ratio confinement estimate and supply CM's corresponding spin-grid mass lower bound.

That estimate is not proved. Finite energy yields only \(L_T\le CT^2\). For a separated inner set, the explicit two-point boundary/incident-edge bound is at most \(C|K|\) at fixed radius ratio. Its growing unnormalized mass budget does not imply bounded \(L_T\), and it also does not show that a better \(L_T\) estimate is impossible.

The finite induced pendant example has unchanged inner spin law and strictly positive mass-weighted FK escape at the same \(\beta_c\). It refutes omission of the remainder in a generic finite-graph bound; it does not refute confinement for full critical cubic outer boxes.

### Relation to the other routes

BQC remains a valid all-real lower-tail bound for the number of complete vacuum pieces. Its source-plus-vacuum law and record differ from both the free-box FK mass bias here and the peer NS parity-history law. No unproved identification between these measures is used.

The new peer334 source-projection and transverse nonbridge results are taken in at a fixed commit with complete reading scopes and distinct published review records. They pay particular source/target sectors and leave a transverse occupation budget or extreme-odds issue. Their logistic subclasses also retain their exact observation/source quantifiers. These later sources are research context, not frozen FBR premises.

Complete review disposition: **PASS: mathematical corrections 0, author-source corrections 0; the same complete nonauthor reviewer has completed the exact canonical/map binding. All 31 full displays and the frozen proof/source text are preserved.**. The original pure exponent and fixed normalization, all-real-mesh field and Schwartz moments, non-Gaussian witness, full scalar OS/clustering and every admissible Möbius/SCT covariance remain jointly unresolved.

## Batch 80 status — all-real bubble-scale count; physical geometry remains open

**Original target: OPEN.** The completed new result is [BQC](../work/all-scale-bubble-queue-count.md), with [complete review](../work/review-all-scale-bubble-queue-count.md), [resumption](../input/batch80-resumption.md) and [source index](../input/batch80-source-index.json).

### Exact all-real-radius improvement

Write \(B_R=\sum_xe^{-|x|^2/(2R^2)}G(x)^2\) and \(\lambda_R=\sum_xe^{-|x|^2/(2R^2)}G(x)\). The original complete union's count \(K_R\) of different vacuum components, including singleton vertices, satisfies
\[
 \mathcal Q_{w,R}(K_R\le N)
 \le\min\!\left\{1,8\sqrt{\frac{W_RNB_R}{V_R}}\right\},
 \qquad EK_R\ge\frac{V_R}{32W_RB_R}
 \ge c\frac{\lambda_R}{B_R}
\]
for every real \(R\ge1\). This statement assumes neither a vanishing fourth deficit nor a scaling power law.

The essential cancellation uses RLS's exact fixed-radius \(D_R=W_{1,R}^2\Lambda_RW_{2,R}/V_R\), before any SQ upper bound. For every adaptive seed, the expected newly exposed Gaussian mass is at most the translated squared-kernel convolution, whose exact supremum is \(B_R\). Multiplying the RLS constant by the conditional cost cancels the plane norm. All-real Gaussian comparison supplies \(V_R/W_R\asymp\lambda_R\).

The unnormalized predictable seed-position sum has an equivalent lower-tail budget. Its proof stops before exposing the next component when its already known cost would exceed the allowed amount. It never conditions the unseen vacuum on the final count or mass.

The retained unbounded SQ shows that the nondecreasing \(\lambda_R\) is unbounded. Together with \(G(x)\to0\), finite-head/tail splitting gives \(B_R/\lambda_R\to0\) for all real radii, hence \(K_R\to\infty\) in probability. This is a qualitative statement. A separate Cauchy–Schwarz contradiction proves \(B_R\to\infty\).

### Remaining route to the original problem

The count does not control how components are placed relative to the specified crossed plane in COT. It also does not count macroscopic branches or color alternations on one path. The missing original-law small-positive-section upper bound and the alternative single-mass possibility remain unresolved.

New complete source reads of peer FRA and NS sharpen other routes. FRA controls moments in the actual FK root-mass-biased law and supplies exact ordinary-arm and current/complement-attachment sufficient conditions. It still needs a same-scale arm or bounded-attachment positive quantile. NS pays the anchored vacuum residual sector of a stopped nonbridge entropy decomposition; charged residual states and weak anchors remain possible locations of the required large information cost. Neither is inserted into BQC's proof.

The continuing FK investigation directly compares the mass-biased root-cluster escape with deterministic free-box covariance loss. A separate nonnegative boundary-response term must be controlled before the latter can imply the former. That successor investigation is not certified by this batch's BQC review.

### Review and provenance

Root and hpc_author_sanity are authors. Capacity_boundary_research is the sole complete nonauthor reviewer and performs final binding. The required mathematical/source counts are0/1, with the one source correction applied: SPC belongs to peer_survey_b and the root of Ising3.3.5. All13 displays and all mathematical proof text are unchanged. The exact original raw, review prefix and full reversible map are preserved.

The pure exponent and fixed normalization, all-real-mesh field and all Schwartz mixed moments, non-Gaussian witness, scalar OS/clustering, smooth normalized separated functions and every admissible Möbius/SCT covariance are still not jointly proved.

## Batch 79 status — many original vacuum components, with spatial allocation still open

**Original target: OPEN.** [VSA](../work/adaptive-vacuum-exploration-count.md), its [complete review](../work/review-adaptive-vacuum-exploration-count.md), the [source index](../input/batch79-source-index.json), and the [cross-unit intake](../input/batch79-frontier-intake.json) are this batch's continuation.

### A completed adaptive native estimate

At each fixed radius, condition on the entire sourced first current and marks. The independently sampled original vacuum remains free. Reveal one whole vacuum component at a time, including all integer counts and the zero cut boundary. Its exterior is the actual free vacuum on the finite-hole complement. Choosing the next seed from the known first current and past complete records preserves that law.

The queue terminates exactly when its union is the complete original source-plus-vacuum component. The stopping count \(K\) is the intrinsic number of distinct vacuum components contained there. The complete critical current construction makes this number finite almost surely, although its expectation may be infinite. In particular, singleton zero-count components are counted.

On the same SQ, VSA proves
\[
 \mathcal Q_{w,R}(K\le N)\le\min\{1,C\sqrt{N/\Lambda_R}\},
 \qquad EK\ge c\Lambda_R .
\]
The estimate follows by splitting according to the original clipped random-layer average, applying the RLS lower tail to its small part, and using the stopped conditional vacuum-cost bound for the other part. The expected-count statement allows infinite expectation. No source-deficit-zero assumption or changed current law enters the proof.

### The remaining native geometric issue

[COT](../work/cross-plane-occupation-and-thin-sections.md) isolates a necessary small-positive-mass crossed section under deficit collapse and a nonsingleton spectral mass. VSA constrains the total number of vacuum pieces of that same type of original component. It does not force those pieces to intersect the separating plane. The global RLS average, many pieces, and a single microscopic crossing vertex do not by themselves give a lower natural mass on that plane.

The next investigation keeps the exact Gaussian convolution \(S_R(z)=\sum_xw_R(x)G(z-x)^2\) as a predictable per-seed cost and compares it with the Gaussian bubble. A proposed full-radius strengthening is separate new author work until its exact source hypotheses and complete review are paid; it is not inserted into the frozen VSA theorem or certified here.

### Equal-status peer developments and precise provenance

The read-only intake records the new total-dose/growing-plane comparison, physical allocation coarsening, fixed-degree information, separated-plane linear continuity, posterior recovery residuals and other units' response/boundary work at their stated scopes. Root additionally reads the complete actual NDT and LD manuscripts. Growing noisy observations do not yield a hard separating plane, and failure of posterior FKG does not settle the special original source covariance.

The VSA complete nonauthor reviewer is batch71_recovery; root and hpc_author_sanity are authors. All14 displays and the160-LF review prefix survive exact canonical binding. Required author mathematical/source/artifact corrections are0/0/0. The recovered23:10–23:11 cache loss caused no repeated remote writes and no assumption that an unsaved intake already existed.

Pure scaling exponent and fixed normalization, full real-mesh field and moment convergence, a non-Gaussian witness, complete OS/clustering and all admissible Möbius/SCT covariance remain unresolved. A positive native fourth-defect mechanism or a proved thin-section exclusion is still required.

## Batch 78 status — a native thin-section interface and its current limits

**Original target: OPEN.** This batch is COT + MPO + VSE, with [resumption](../input/batch78-resumption.md), [exact source/review index](../input/batch78-source-index.json), [artifact report](../checks/batch78-artifact-report.json) and [Forum record](../input/batch78-forum-update.json). Latest preparation must be distinguished from the later actual research commit and two-file publication receipt.

### The original-law event now identified

[COT](../work/cross-plane-occupation-and-thin-sections.md) proves that Gaussian SQ fourth-deficit collapse, together with nonsingleton spectral mass, forces a positive-probability event in the original Gaussian source-pair current law: the fixed plane crossed by opposite-side marks has arbitrarily small positive natural mass, while the same complete component has a positive random-layer average and order R rich other sections. The proof pays the original cross-source Laplace comparison and bounded source-density transfer; it does not simply infer a joint event from separate marginal limits.

The required missing estimate is an original probability upper bound ruling out those small positive crossed masses. RLS controls a Gaussian average of sections, not every specified section. Connectivity contributes at least one crossing vertex, whose natural weight tends to zero. The single spectral mass equality case is not excluded and remains a separate branch.

### Auxiliary compatibility is stronger than one-plane marginals

[MPO](../work/multi-plane-bulk-path-occupation.md) constructs a single bulk source-weighted Hunt-path law with the correct finite-family plane resolvent functionals, all bounded Borel profiles, and a prescribed countable family of actual finite Radon occupation measures. It proves strict positive joint zero occupancy for any finite plane family, but zero probability of zero occupancy on a dense countable parallel family. A measurable L²-continuous parallel mass version and a direct independent-layer estimator give a positive Gaussian layer average and its small-tail bound.

Those auxiliary properties coexist for every actual kernel without assuming deficit collapse. The construction does not identify the original Ising joint current law or preserve microscopic connectedness in a macroscopic occupation measure. One exact source-scope correction limits OCL's previously proved identification to its centered plane; MPO itself supplies the affine-plane extension.

### A first native expansion estimate

[VSE](../work/vacuum-seed-expansion-bounds.md) controls a single original vacuum expanded from seeds measurable in the whole first current and marks. After conditioning on that information, the original vacuum law is unchanged. The connection upper bound uses exact double-vacuum switching only through an auxiliary bounding coupling.

For arbitrary bulk seed positions, the Gaussian plane sum of G² is at most C log(2+R), and the Gaussian bulk sum is at most CR. Hence expected plane mass is at most C E N log(2+R)/Lambda_R, while the full clipped random-layer average is at most C alpha E N/Lambda_R. The two sufficient budgets are o(Lambda_R/log R) and o(Lambda_R). Conditional and event-weighted forms are included. The covariance estimate is paid through critical susceptibility plus MMS, avoiding an invalid inverse-Fourier ordering argument.

The result applies to a first plane-crossing seed chosen from the first current. That vacuum expansion is contained in the complete component but can be far smaller. Repeated color alternations and additional first-current components are outside the one-seed conclusion. The separate SPC9 conditional-completion bound is credited without assigning it a first-component size estimate.

### Exact review and next step

COT and VSE have capacity_boundary_research as sole complete independent reviewer. MPO has batch71_recovery as complete independent reviewer, with earlier TDC/OCL authorship disclosed. Root and author self-checks add no independent votes. All85 displays are preserved; the batch has0 mathematical corrections and1 explicit source-scope correction. Immutable raws, complete original review prefixes, final bindings and full reversible maps are retained.

The next native step is an adaptive queue that reveals entire second-vacuum components, choosing each new seed only from the first current and already exposed records. A separate actual VSA author raw reconstructs the true-complement law and a proposed same-original-law lower tail for the number of required vacuum components. It is pending separate adoption for batch79. Its count includes isolated vacuum vertices and does not already imply many macroscopic branches, plane intersections or color changes along one path.

The remaining goals include the thin-section upper bound or another native fourth-defect witness, single-mass exclusion, nonlinear prediction continuity where used, fixed pure scaling normalization, full distribution and moment uniqueness, non-Gaussianity, and all admissible conformal transformations. No pending author result closes that list.

## Batch 77 status — common occupation compatibility; exact mass-variance rigidity

**Original goal: OPEN.** The new complete results are [TDC](../work/unconditional-plane-dirichlet-compatibility.md), [OCL](../work/natural-plane-common-occupation-law.md) and [SMR](../work/spectral-mass-plane-prediction-rigidity.md). They continue the exact original critical free model and the actual prescribed SQ covariance branches. They establish neither one fixed pure-power normalization nor full-mesh field convergence.

TDC proves that the true source-transformed inverse covariance is a Dirichlet form on the complete weighted physical plane, without defect collapse. It pays the genuine finite-energy trace and original-source excessivity, including the needed extended-space and inverse-operator domains. The plane inverse is nonlocal even in the Coulomb equality family.

OCL constructs one actual auxiliary finite positive Radon occupation law for the whole fixed-plane resolvent functional. It proves the positive integrable density j, kappa_P*j=b_P, full-domain energy identity, finite killing measure and finite-lifetime Hunt representation. The law has mean h squared times area and a zero-measure atom of mass p0 in (0,1). The interpretation as the actual Ising occupation limit remains conditional on NKO's original defect-zero premise. This is a compatibility result and no original-current pathwise coupling is supplied.

SMR writes the exact nonlinear-minus-linear reflected-energy defect as an integral of variances over the actual spectral mass. A positive-height point defect vanishes if and only if that mass is a single atom. Otherwise every positive height gives a strictly positive defect, which transfers to one fixed nonnegative smooth source by a proved separated-source approximation. The equality family is exactly Coulomb/Yukawa. No theorem here rules those kernels out for the original critical branches; no uniform lower bound over all nonsingleton measures is claimed.

HPS identifies the original microscopic energy limits, but [CP6/CP14](../work/conditional-boundary-projection-continuity.md) still requires approximation of the full nonlinear posterior by the declared limiting observations. A spectral variance formula, a nonlocal auxiliary process or a positive microscopic gain does not pay that condition or supply a non-Gaussian field law.

The [peer intake](../input/batch77-peer-frontier-intake.json) updates the native routes. P333 gives anti-small-mass information for a Gaussian average of many sections of the same augmented component. P334 gives rigorous observation-only nonlinear and linear marked-sign recovery ceilings. P335 gives a new quantitative original first-component capacity/fourth-defect lower bound that can still vanish. P339 supplies exact boundary tilt, finite-moment/complex-zero transfer and screening obstructions. All are judged by their stated hypotheses and exact source readings; none is promoted into the missing uniform native floor.

The next concrete interface is a source-pair law with marks on opposite sides of a fixed plane. At each lattice scale its nearest-neighbor component meets that plane, but the natural weight of one intersection vertex tends to zero. The required small-section probability estimate must therefore be uniform before exchanging scale and observation-strength limits. Current source-polarization and thin-section work is in progress, not presumed complete or saved by this status paragraph.

See the [resumption](../input/batch77-resumption.md), [source index](../input/batch77-source-index.json) and [artifact report](../checks/batch77-artifact-report.json) for exact independent reviews, source scopes, the one map-history clarification and the publication boundary.

## Batch 76 — microscopic linear-continuity gap closed; nonlinear boundary gap still open

[HPC](../work/hard-plane-linear-energy-continuity.md) proves continuity of the optimal prediction energy over the entire microscopic plane's closed **linear** spin span for the original Gaussian and every fixed real Schwartz source. The original SQ calibration, selected kernel and critical free nearest-neighbor model are preserved. The missing upper bound uses original-model momentum monotonicity, good-box convergence and a source truncation with a smaller normal denominator; the matching lower bound uses the true plane marginal. This is stronger than convergence of a chosen continuum decoder class.

Together with [PFI](../work/natural-plane-faithfulness-and-bulk-projection.md), the Gaussian theorem gives a qualitative two-sided bound for the hard-plane linear residual along the prescribed SQ tail. It also proves the actual linear-noise proxy's uniform soft-to-hard approximation and its convergence at arbitrarily growing strengths on a selected branch. No numerical value, all-real-mesh extension or growing-strength occupation-law identification is supplied.

[HPS](../work/separated-source-plane-prediction.md) removes the smoothness restriction for deterministic signed source measures with a fixed compact positive-distance support and bounded total variation. The reflected covariance provides a uniformly controlled approximation seminorm. The result includes a moving lattice point converging to a fixed off-plane point, finite Gram matrices, and the explicitly folded two-sided case. It does not define a finite-variance continuum field at a point or permit sources approaching the plane, random coefficients, unbounded variation or uncontrolled noncompact tails.

The separately imported critical infinite-plane conditional-product identity identifies the full conditional-prediction energy with reflected covariance. Subtracting HPS's now identified complete linear energy gives the exact limiting nonnegative nonlinear-minus-linear defect. For a Riesz covariance with exponent in (1/2,1), the point defect has a strictly positive explicit coefficient. That covariance hypothesis is not established for every selected original kernel.

The [CP criterion](../work/conditional-boundary-projection-continuity.md) still asks for the opposite, upper-semicontinuity bound for the complete nonlinear conditional projection, or its equivalent finite noisy-coordinate approximation. A positive microscopic excess can remain in information not captured by a proposed continuum boundary trace. Its energy identity alone does not establish measurable convergence of the conditional means or a non-Gaussian field law.

**Original target: OPEN.** No original critical Binder/defect floor, fixed pure-power normalization, unique all-real-mesh field law, full Schwartz mixed-moment package, full scalar OS/clustering package or full Möbius covariance has been supplied. The trace-form compatibility investigation and native nonlinearity witnesses remain later work. See the [source index](../input/batch76-source-index.json) and [resumption](../input/batch76-resumption.md) for exact sources and independently reviewed scope.

## Batch 75 — two completed companions; original target OPEN

[PFI](../work/natural-plane-faithfulness-and-bulk-projection.md) removes the possible nullspace in NKO's actual Gaussian-weighted plane covariance and determines the continuum linear split for the original Gaussian bulk source. Its full-space spectral density is nonzero, absolutely continuous and analytic away from zero; its true plane spectral marginal is obtained by an explicitly justified normal trace. A nonzero positive spectral box and Gaussian Fourier analyticity give injectivity. The fiber projection formula and nonconstant normal source give **0 < p0 < 1**. These conclusions need no defect collapse and no Riesz/pure-power ansatz.

[ICM](../work/occupation-laplace-dirichlet-factor.md) assumes the actual joint occupation Laplace law supplied by NPM/NKO under the same-sequence defect-collapse hypothesis. It proves that multiplication by the strictly positive original source transports the inverse form to a Dirichlet form on a conditional-expectation factor. It retains a general nullspace, killing, all deterministic bounded Borel potentials and only fixed-test/countable-family almost-sure statements. The source lies in the positive energy dual. PFI subsequently identifies this factor with the full plane function space in the original model.

This implication is not yet an exclusion of defect collapse. A separate ongoing trace-form investigation asks whether its conclusion is already unconditional for the actual two-point kernel. Both manuscripts retain the distinction between Dirichlet structure, Euclidean locality and Gaussian-field boundary Markov structure.

The current strict residual belongs to a continuum **linear** projection. With the additional occupation-law premise it equals the zero-occupation atom only after scaling. The unbounded inverse-square-root energy can be discontinuous under generic covariance-norm/source-strong convergence; the frozen proofs therefore retain only the already paid one-sided prelimit inequality. Original-model hard-plane linear energy continuity is under separate investigation. Even such continuity would leave the full nonlinear conditional projection required by [CP6/CP14](../work/conditional-boundary-projection-continuity.md).

Both complete independent reviews pass with zero mathematical and source-text corrections. All 586 raw LF and 51 complete displays were reviewed. The exact raw texts, separately actual review prefixes, reversible maps, same-reviewer final bindings and reader-specific primary scopes are retained in the [source index](../input/batch75-source-index.json). The complete [resumption record](../input/batch75-resumption.md) preserves the current remote continuation and the read-only publication-lag resolution.

Unpaid original obligations remain: a fixed nonvanishing critical Binder/native witness or another proof of non-Gaussianity; one fixed c and a pure Delta_sigma in (1/2,1); full all-real-mesh S' convergence without subsequences; every Schwartz mixed moment; scalar OS/clustering; smooth normalized separated n-point functions; every admissible Mobius transformation including SCT. No candidate Gaussian, abstract comparison or conditional occupation theorem is substituted for those requirements.

## Batch74 — norm compactness of the original natural-plane covariance

Original target status: **OPEN**. [NKO](../work/natural-plane-continuum-operator-compactness.md) closes the actual plane operator/source interface left by NPM. It begins from the original full Gaussian source on the same prescribed SQ radii, uses the actual additive critical two-point gradient, and extracts one full-space off-origin kernel. The plane kernel is its genuine continuous trace away from coincidence. The dimension2 diagonal budget, Gaussian tails and fixed-cutoff Hilbert–Schmidt limit pay operator-norm convergence; the source vector converges strongly with its exact normalization.

For each fixed continuous bounded nonnegative multiplication profile, compact sandwiches give the bounded resolvent/source limit. No profile-dependent subsequence or simultaneous diagonalization is used. Adding the same-sequence delta_R→0 hypothesis identifies the actual complete-component occupation measure along the selected kernel sequence. Its zero atom uses scale first and strength second. A closed inverse form and variational pairing are proved on the support subspace, without applying K inverse to h. The full [independent review](../work/review-natural-plane-continuum-operator-compactness.md) requires no correction.

The exact [peer intake](../input/batch74-peer-frontier-intake.json) preserves new PT/CIC, PG/UP, QB and P337 plane/zero-spectrum results with their model/target/limit restrictions. In particular, the first current's complete positive component now has an upper prediction budget, but the independent vacuum enlargement remains unpaid; initial core response control is not later clock-weighted control; supported-plane source recovery does not pay bulk recovery; and the hidden-mark common even mode remains a separate subtraction. The intake is not a root full-source audit or a new independent review.

Separately frozen PFI and ICM manuscripts are under nonauthor review. The former investigates actual covariance faithfulness and the continuum bulk projection residual. The latter proves an abstract measurable-factor implication from an actual source occupation Laplace law without assuming faithfulness. Their pending status is retained; NKO's frozen result does not borrow them. Actual microscopic optimal plane prediction still needs a model-specific estimate, since norm covariance/source convergence alone permits loss of inverse energy at small eigenvalues.

No positive original Binder floor, fixed pure exponent/normalizer, unique full all-real-mesh S' law, complete Schwartz moment limit, or full conformal/OS conjunction is supplied. The next work should address the unpaid physical witness or full-field normalization/uniqueness, keeping conditional operator structure distinct from the original endpoint. [Resumption](../input/batch74-resumption.md) | [Sources](../input/batch74-source-index.json).

## Batch73 — collective prediction cost and the finite Markov criterion

Original target status: **OPEN**. [PB](../work/prediction-boundary-collective-loop-cost.md) and [CMG](../work/positive-potential-resolvents-and-markov-boundary.md), with their full independent reviews, develop two interfaces while retaining their graph, source and operator hypotheses. This batch begins from actual batch72 handoff60be50e24f1e89a5ff4b94bcda71bd9b5473e02c; guarded publication refreshes the concurrent parent.

In PB, P(C)=Var_mu(E_mu[X|sigma_C]) is a deterministic-set spin quantity; the current set is independently sampled from the original common-source Q. Entrywise DSS comparison pays B(C)=P(C)-L(C)>=0 without claiming Loewner domination. Pi=delta+b and Theta=Pi+s isolate the prediction correction b from a different hit-to-prediction slack s. An exact rational K10 computation rejects extending the forest coefficient to general cycles. A uniform critical CW conditional-field proof gives nonvanishing b when individual couplings vanish; the old collective-collision example alone did not imply that stronger claim about b. No fixed-factor general comparison, fixed-degree cubic failure or positive critical Binder floor follows.

In CMG, strictly positive initial potential makes a finite source resolvent detect the matrix: nonnegative off-diagonal second derivatives along all scalar diagonal rays force nonpositive precision off-diagonals and nonnegative source. The converse has a finite killed-chain occupation construction including zero source/killing coordinates. The exact linear Gaussian-noise residual for actual site observations is a constant plus that resolvent. Positive block averaging can destroy the precision sign on a zero-field path; mixed-field ferromagnetic MTP2 alone does not force inverse-M covariance. These tests are distinct from the fixed critical profile problem. A fractional stable Green example is CM for all bounded positive potentials and two-point OS positive while its precision is nonlocal. Thus CM/occupation compatibility alone cannot supply a local boundary screen.

The fresh peer333 RHC main/review/audit retain original-source insertion ratios, absolute losses and height-weighted response clocks. They are not PB's positive conditional variances. Bounded initial response and exponentially localized complete components fail to ensure response UI on its induced-cycle example; that example itself is not the critical Gaussian-source experiment. It clarifies the unpaid interface without replacing a PB comparison proof.

The original open obligations remain separate: pure exponent/normalizer; uniqueness and full all-real-mesh S' convergence; all Schwartz moments; non-Gaussianity with a nonzero witness; OS/clustering and smooth normalized separated correlations; full conformal covariance including SCT. The conditional NPM law does not identify a unique continuum precision or pay locality. A subsequent genuine kernel-compactness investigation is outside this batch's premises. [Resumption](../input/batch73-resumption.md) | [Sources](../input/batch73-source-index.json) | [Verification](../checks/batch73-artifact-report.json).

## Batch72 — natural-plane spatial law and strict-subcritical energy

Original target status: **OPEN**. This batch contains one new [NPM theorem manuscript](../work/natural-plane-occupation-measures.md), its [complete nonauthor review and later exact binding](../work/review-natural-plane-occupation-measures.md), and their source/verification/continuation records. It begins from actual batch71 handoff c9944366f9ac6b5638989af62821d8ec0cfbe0e9 with 904 own files; the later writer must recheck current main rather than assume this remains the parent.

The unchanged observer law chooses ordered physical marks with weights w_R(a)w_R(b)G(a,b)/V_R, retains the repeated root when the marks coincide, and takes their complete component in one original sourced plus one independent sourceless current. The plane measure has rate q_G=a_R/lambda_G, where lambda_G is the norm of the Gaussian-weighted plane covariance and is comparable to lambda_R/R. Its relative bulk height grows like R. The original source variance and endpoint mixture are never replaced by a plane-reweighted normalization.

The proof separates its two hypothesis ranges.

1. On the prescribed SQ alone, the exact one/two-visit formulas give total first and second moments bounded by1 and2. Gaussian intensity envelopes control mass and spatial tails, hence tightness of finite positive measures in the weak C_b topology. The annealed lower envelope passes to every actual measure subsequence by first-moment UI. Each fixed nonempty open region has a positive probability of positive limiting mass, with no almost-sure nonzero or full-support conclusion.
2. The original two-visit bound and the plane shell sum give E(mu_R⊗mu_R){d_infinity≤r}≤C(r+R^-1)^(1/2), including every repeated lattice atom. For 0<s<1/2, regularized energy expectations and the correctly ordered small-diagonal budget are uniformly bounded. Bounded continuous kernel truncations followed by monotone convergence give E I_s(mu)≤C_s for every actual limit; no UI of the random total energy itself is assumed. Limits are atomless almost surely and every positively charged Borel set has dimension at least1/2.
3. Adding delta_R→0 on that same SQ, VW supplies total-cube UI and the admitted compact/full-Gaussian scalar profiles. NPM's direct Gaussian Schur estimate gives ||A_R(e_L)||≤C exp(-L²/4). Fixed compact smooth approximations and resolvent subtraction extend the scalar Laplace/W_3 comparison to every fixed nonnegative g in C_b. This does not allow arbitrary moving profiles g_R.
4. Along an actual measure subsequence, its joint Laplace functional equals the limit of the source resolvent at each finite nonnegative combination of fixed tests. Consistency comes from the actual measure law, not commutation or a simultaneous finite-R spectrum. The compact scalar spectral laws converge along this same subsequence and identify exponential-mixture marginals. Every such limit marginal has all finite moments; actual prelimit mixed moments are passed only for degrees1–3, using total-cube UI and exact noncommutative polarization.
5. Core mass and energy give Q_R{Cap_s(C∩B_R^P)≥c_sR^s}≥p_s>0 for the manuscript's explicitly defined regularized Riesz kernel, 0<s<1/2. The endpoint s=1/2 retains a logarithm. It is a lower bound for the complete component under the original law, with neither a native transfer nor the physical covariance kernel built in.

The scalar input [VW](../work/natural-plane-cubic-wasserstein-completion.md) was published in batch70 before NPM froze. [OP Section8](../work/bounded-precision-occupation-spectral-mixtures.md), peer333 OE and peer335 RC remain the credited old measure, energy and trial-capacity architecture. The new contribution is the naturally calibrated plane application, direct growing-height operator tail, and the resulting spatial/mixed-moment synthesis. It neither changes frozen VW nor gives its reviewer a new premise.

Root and frontier_intake authored NPM. occupied_proof_review froze the sole full nonauthor review after reading all275 lines/21 displays and auditing the explicit input scopes. A service thread limit prevented its later followup; batch71_recovery therefore independently read and bound the four actual immutable bodies, preserving the whole152-LF review prefix and appending its own signature. This is a final exact mapping check, not a second proof review. All proof/source bytes remain unchanged apart from two explicitly reversible history/navigation appends.

The unresolved original-model gates remain the fixed pure exponent and normalizer, all-real-mesh convergence and uniqueness, actual Schwartz moment convergence of every degree, a positive non-Gaussian floor, and full conformal covariance. Neither the finite plane capacities nor a scalar spectral mixture supplies these. Parallel audits of the average boundary correction and finite inverse-matrix criteria are separate exploratory work, not NPM premises or published conclusions of this batch. Existing Forum communication remains the verified issue12 comment6066207810 archived in batch71; no new post is claimed here.

## Batch71 status: original bulk high-strength endpoints now have an all-real-scale rate

**Fixed-scale sharpness.** [HS](../work/fixed-scale-high-strength-sharpness.md) proves, for every fixed real \(R\ge1\) in the original full-bulk Gaussian experiment,
\[
 tu_R,\ tL_R,\ td_R\to0,\qquad
 tH_R\uparrow c_R=\lambda_RW_R/V_R,\qquad
 t\epsilon_R,\ t(\epsilon_R+d_R)\to c_R .
\]
The two strength-multiplied gaps have supremum exactly \(c_R\) over finite \(t>0\). The estimator is a properly completed debiased sign decoder, and finite energy removes the original weighted covariance kernel. This fixed-scale theorem retains the existing MS/AS/NW actual output identity and supplies no scale-uniform rate by itself.

**Uniform continuation.** [QH](../work/uniform-high-strength-original-bulk-endpoint.md) proves a common upper bound for the six nonnegative errors
\[
 \mathcal E_R(t)=
 \max\{tu_R,\ c_R-tH_R,\ tL_R,\ td_R,\quad
       c_R-t\epsilon_R,\ c_R-t(\epsilon_R+d_R)\}.
\]
For every real \(R\ge1\) and finite \(t>0\),
\[
 \mathcal E_R(t)\le C\rho(t/\lambda_R),\qquad
 \rho(A)=
 \begin{cases}1,&0<A\le1,\\
 (1+\log A)^{3/2}/A,&A\ge1.
 \end{cases}
\]
Thus \(\sup_{R\ge1,\ t\ge B\lambda_R}\mathcal E_R(t)
\le C(1+\log B)^{3/2}/B\to0\) for \(B\ge e\). No defect-zero branch or SQ subsequence is assumed. This is a sufficient approach window, with no optimality claim for the logarithm, no convergence claim for \(c_R\), and no implication that \(t\epsilon_R\) is monotone.

**Proof inputs and exact law.** The new rate combines HS, old SE5 and old SR20. The checkerboard bound yields \(K_R\succeq\eta\,\operatorname{diag}(q)\); variational inverse order handles the noncommuting matrices. The Gaussian-shell bound applies to the actual lattice sums at every real radius. Original \(w,V,\lambda,q\), ordered source pair and independent vacuum, repeated physical roots, genuine free complementary spins, actual output denominator and damping are unchanged. All infinite source/current/output passages are completed at fixed \(R,t\) before the uniform estimate is used.

**Acceptance and recovery.** HS has a complete nonauthor review by frontier; QH has one by occupied, with occupied's HS authorship disclosed. Their final bindings accept the actual canonicals and preserve all 37 displays. QH's missing specific SR20 credit is resolved in an explicit later source-attribution addition, without rewriting the freeze chronology. After publication preparation was interrupted, the already saved ten proof/review/map objects were recovered and rehashed. New overview wording was reconstructed at 2026-10-08 18:36:35 UTC; the earlier unsaved draft is not asserted preserved. These recovery checks do not add mathematical review votes.

**Read-only spatial frontier.** The [saved intake](../input/batch71-capacity-extinction-intake.md) reads RC's original augmented-component capacity event together with the earlier OE energy budget. SH controls early response on the fixed SQ in a response-weighted law; ES identifies the alternative-pairing sector of actual colored extinction. Positive augmented capacity and positive response do not give a lower bound for first-color native information. Root's complete RC reading, branch's wider complete source intake and later recovery reading of that intake are separately recorded.

**Still unpaid.** A positive original native/Binder mechanism, hard-plane or continuum-trace conditional-mean recovery, undamped natural-plane likelihood control, the fixed pure exponent and all-real-mesh full Schwartz-field limit, non-Gaussianity, complete OS/clustering properties and full Möbius covariance remain open. The current high-strength statement concerns the original bulk observer. Subsequent natural-plane occupation-measure work is not a premise of this batch.

## Batch70 status: natural-plane moving W3 and cubic tails are paid conditionally

**New three-query response.** [TQ](../work/natural-plane-three-query-response.md) proves \(-\kappa_4(Z,T,T,T)\le C_\zeta\delta_R^{1/13}\) and \(J_3^{\rm pl}\le C_\zeta\delta_R^{2/65}\) for compact natural plane profiles. It keeps the same SQ, original bulk target and current law. QT/NP provide the plane and exact-layer inputs; DE/TE provide the existing response identities and minimum method.

**New mixed current estimate.** [MP](../work/mass-weighted-natural-plane-covariance-deletion.md) proves
\[
 E_Q[M\Gamma]\le C_\zeta\delta_R^{1/72}
\]
for compact and full Gaussian natural plane profiles. It uses the old pointwise three-visit identity plus a new weighted spatial cutoff, not an assumed \(L^{3+\varepsilon}\) occupation bound. Its uniform \(M\,dQ\) deletion tail also gives small \(E_Q[M\Gamma^p]\) for every fixed \(p<3/2\), with the stated rates and no endpoint claim.

**Third moment now matched.** For compact profiles, the exact DE identity and NP's \(E\Gamma\) bound combine with TQ and MP to yield
\[
 |E_QM^3-6\mu_3|\le C_\zeta\delta_R^{1/72}.
\]
Here \(\mu_3\) belongs to the moving source spectral probability for the actual plane operator. This pays the particular mixed term in the third response identity. This compact-profile conclusion alone does not determine a whole distribution or give cubic uniform integrability. The later VW adds the needed published VPR weak-law input.

**Actual small-strength statement.** With the true original output as likelihood denominator and genuine free deletion, TQ gives
\[
 0\le\epsilon_R(t)+d_R(t)
 \le C_\zeta t^2\delta_R^{1/36}
      +C_\zeta t^3\delta_R^{2/65}+\frac{t^4}{1+t}.
\]
The iterated limit first along a hypothetical \(\delta_R\to0\) branch and then \(t\downarrow0\), and the stated qualified joint schedule, follow. A fixed positive \(t\) retains the quartic remainder.

**Later moving-law completion.** [VW](../work/natural-plane-cubic-wasserstein-completion.md) is a new proof after the actual VPR publication. It uses VPR's same-law scalar moving \(W_2\) comparison and exact natural operator, proves TQ's three-slot estimates for the full Gaussian profile without a uniform compact-cutoff assertion, and matches the cubic moment for both admitted profiles. For \(K\ge K_0:=\max(1,6/t_\zeta)\),
\[
 E_Q[M_R^3;M_R>K]\le C_\zeta
 (\delta_R^{1/72}+K^{-1}+K\delta_R^{1/68}).
\]
The third finite-difference argument uses a fourth moment only of the comparison exponential mixture. Cubic uniform integrability and
\[
 W_3(\operatorname{Law}_{Q_R}M_R,\operatorname{Law}(\Lambda_RE))\to0
\]
follow on the whole chosen same-SQ defect-zero branch. \(\nu_R=\operatorname{Law}\Lambda_R\) may vary and may put mass at zero. No quantitative \(W_3\) rate or unique spectral limit is claimed.

**Paid actual-output input.** VPR's original-law damped actual-output error is at most \(C_\zeta t^2\delta_R^{1/68}\) for a fixed small interval; it vanishes qualitatively on every fixed compact strength interval on the same branch. Its actual joint-output TV statement has the same scope. These are credited VPR results, not an enlarged claim of frozen TQ. Root completely read the VPR main, review and explicit source-label erratum before using this interface.

**Read-only frontier.** Complete GR/CGF main/review readings identify conditional Gaussian shape under the actual microscopic plane, including field topology; they do not remove the conditional mean's observability cost. The newer Wick comparison controls all even ordered-coupling moment increments with coefficient one; its actual disjoint-pair calculation shows why a uniform-spin norm cannot replace the correlated-reference information quantity. Exact sources and current-byte correspondence are in the [intake](../input/batch70-frontier-intake.json).

**Still unpaid.** Undamped actual natural-plane chi-square/entropy, a unique or joint noncommuting-profile spectral law, the actual hard-plane/continuum-trace mean screen, a positive first-color native gain or original Binder amplitude, fixed pure exponent, all-real-mesh full Schwartz-field limit, and conformal invariance. The original target remains OPEN. The separate fixed-scale high-strength manuscript and subsequent research are not premises of this batch.

The complete [TQ](../work/review-natural-plane-three-query-response.md), [MP](../work/review-mass-weighted-natural-plane-covariance-deletion.md) and [VW](../work/review-natural-plane-cubic-wasserstein-completion.md) reviews, [resumption](../input/batch70-resumption.md), [source index](../input/batch70-source-index.json) and [artifact report](../checks/batch70-artifact-report.json) preserve role, law and limiting-order boundaries. All other unit files remain unchanged.

## Batch69 status: exact native/Binder calibration and the plane density boundary

**Proved finite-forest step.** [FB](../work/forest-native-projection-binder-identity.md) identifies original endpoint-averaged full native hard-prediction energy with the mixed fourth cumulant, and with the actual Binder deficit for the same source. It keeps signed target coefficients separate from the nonnegative source law. Its exact physical meeting identity explicitly excludes revelation of exterior integer counts.

The old NT/TB tree now has an exact deficit formula and a proved scalar Gaussian limit with all fixed moments. The large old attachment potential, vanishing normalized full native information and vanishing actual deficit hold in the same leaf-source family. This rules out the stated potential-only uniform finite-graph implication; it does not rule out a critical cubic geometric mechanism.

**Proved conditional plane step.** [PH](../work/plane-heavy-source-and-hermite-obstruction.md) transfers small fourth deficit to a comparable auxiliary plane-heavy source at rate \(C_\zeta\delta_R^{1/17}\), using credited NP discrete layers. The natural plane has bounded multiplier only after this coefficient change. The original source-pair law is not replaced.

**Proved actual-output constraint.** The finite ordered fourth-Hermite tensor gives
\[
 \chi^2(P_\alpha\Vert Q_\alpha)
 \ge \frac{\alpha^4}{6(1+\alpha)^4}\sum_iq_i^4.
\]
For the naturally normalized plane at fixed \(\alpha>0\), actual-output convergence to its own matched Gaussian requires \(\lambda_R/R^{3/2}\to\infty\). This is only necessary; PH does not show that the hypothetical original \(\delta_R\to0\) branch violates it. The separate \(\operatorname{Tr}(K')^3\ge cR^5/\lambda_R^3\) is a limitation of an old proof anchor, not an output impossibility theorem.

**Already paid peer input.** QT supplies same-SQ traces and natural calibration. NP supplies \(E_Q\Gamma^{\rm pl}\le C_\zeta\delta_R^{1/36}\), moments \(p<3/2\), and expected KL of genuine-covariance Gaussian references. [The intake](../input/batch69-plane-source-intake.json) keeps those laws distinct from PH's actual-to-own-reference comparison and from true deletion output likelihoods.

**Still unpaid.** Fixed-positive-strength actual plane recovery, a suitable higher or mixed occupation/deletion moment, sufficient control of the original plane conditional mean, a positive original native information/capacity mechanism, and the original positive Binder amplitude remain unresolved. The original fixed-power, all-real-mesh non-Gaussian conformal Schwartz-field limit is OPEN. A later three-query response draft is being reviewed independently; it is not a theorem certified by this batch's source intake.

The [FB](../work/review-forest-native-projection-binder-identity.md) and [PH](../work/review-plane-heavy-source-and-hermite-obstruction.md) full independent reviews, [resumption](../input/batch69-resumption.md) and [source index](../input/batch69-source-index.json) preserve exact author/reviewer roles and all proof boundaries. No external unit was edited.

## Batch68 status: a calibrated native obstruction and spatial profile extension

**Finite-tree diagnostic.** [TB](../work/native-tree-potential-information-calibration.md) proves that a susceptibility-order attachment-potential mean and fixed positive quantile can coexist with vanishing full native-spin prediction on the same original leaf-source law of the old NT tree. Positive linear prediction already exhausts the nonlinear conditional mean. The exact normalized constants are \(1+5/b+1/b^2\) for the averaged original-spin projection and \(2+1/b\) for the deleted-boundary capacity. This does not establish a Binder identity or transfer the tree to critical \(\mathbb Z^3\).

**Conditional critical progress.** [OP](../work/bounded-precision-occupation-spectral-mixtures.md) proves uniform moving exponential-mixture \(W_3\) laws for every deterministic bounded spatial precision profile on the same original SQ Binder-collapse branch. It combines the paid MS cubic-UI endpoint, SHF actual arbitrary-precision prediction, GX actual deletion output and the original NW/DE identities. Uniform homogeneous all-strength bounds use AS's credited three-interval method; absolute all-strength control requires the stated low-spectral condition.

The actual whole-space Gaussian-weighted occupation measures are tight without assuming collapse. On the branch their actual limit Laplace functionals are characterized by the moving noncommuting covariance resolvents. Joint consistency comes from those existing measures, not a fictitious simultaneous coupling of scalar mixtures. Prelimit mixed moments are paid through order three; higher-order statements concern the limit's compact spectral representation only.

**Source correction and original gaps.** The [AS/OR intake](../input/batch68-peer-as-or-intake.json) records earlier peer333 scalar/all-strength and plain-pro conditional spatial results, with OR's self-review stated. QT's actual plane normalization belongs to peer **3.3.4**; its bounded normalization use is not a claim of a fresh root audit of the whole QT proof. The natural plane has bulk-relative height of order \(R\), outside OP's fixed bound. Native positive information/capacity, original mean-screen/trace recovery, a positive Binder amplitude or contradiction, fixed-exponent full-real-mesh convergence with all Schwartz field moments, OS/clustering and full conformal covariance remain open.

A [late FP intake](../input/batch68-late-peer-fp-intake.json) also records the newly read peer333 uniform bounded-array \(W_2\), actual finite-profile resolvents and native upper bounds. Its complete main and complete nonauthor review were read after OP's freezes; overlapping claims are credited without rewriting historical premises.

A subsequent forest/Binder identity and an auxiliary heavy-plane source/channel analysis are being investigated separately. They are not adopted premises or completed results of this batch. [Source index](../input/batch68-source-index.json), [artifact report](../checks/batch68-artifact-report.json) and [resumption](../input/batch68-resumption.md) preserve the exact scopes and actual continuation.

## Batch67 status: spectral mass law and actual native-deletion closure

**Conditional progress.** [MS](../work/original-component-mass-spectral-mixture.md) proves \(W_3\) proximity of the original complete positive-component mass to its covariance-spectral exponential mixture on the same original SQ branch with \(\delta_R\to0\). It also proves an absolute, variance-normalized vanishing supremum of the complete-bulk nonlinear prediction excess plus the damped actual deletion excess over all finite strengths. The spectral measure need not converge on the whole branch. DE's exact third identity, TE's Binder-dependent fourth-square control and GE's small moments pay the three-moment endpoint.

[ND](../work/native-subdeletion-output-likelihoods.md) gives a simultaneous small-strength actual-output bound for all pairs of subdeletions of the original complete component, and then for all pairs inside its true first-odd native marginal. The subset/strength supremum is inside the geometry expectation. It relies on published GX/DX; DX's stronger \(t^4e_R\) matched term is credited. A native deleted-domain output is not an original hard-pin posterior.

**Updated source context.** The [complete root DX/SHF intake](../input/batch67-peer-dx-shf-intake.json) records the post-batch66 timing, overlaps, stronger peer estimates and exact new reads. The [capacity intake](../input/batch67-native-capacity-intake.json) records occupied's source-specific full/partial/retained reads and identifies existing bubble, capacity, persistence and accessible-domain-potential criteria. It does not add another theorem or reviewer vote. The [Forum archive](../input/forum-reply-batch66.json) binds the actual already-published-results reply and its full readback.

**Remaining original gate.** These are necessary structural consequences of a hypothetical Binder-collapse branch, not a proof that it exists or is impossible. Original informative native positive gain/capacity, scale-first mean-screen or hard/plane recovery, positive Binder amplitude, fixed-power all-real-mesh non-Gaussian field convergence with all moments and OS/Mobius properties remain open. The [source index](../input/batch67-source-index.json), [artifact report](../checks/batch67-artifact-report.json) and [resumption](../input/batch67-resumption.md) keep the complete original law and quantifiers visible.

## Batch66 status: the actual small-strength likelihood budget is paid on the stated collapse branch

The original setting is the fixed critical free nearest-neighbor model on Z3. The Gaussian source, variance, convolution normalizer and observation rates remain
\[
 w_i=e^{-|i|^2/(2R^2)},\qquad
 V_R=E X_w^2,\qquad
 \lambda_R=(G*w_R)(0),\qquad q_i=w_i/\lambda_R,\qquad
 -\kappa_4(X_w)=2V_R^2\delta_R.
\]
A same-SQ branch with \(\delta_R\to0\) is a hypothesis to be tested, not an established fact or an independently selected sequence. No source or rate is renormalized after a hole.

### GX: actual output densities, original current average and complete records

For a genuine free domain H, the observed signal is \(\sqrt{tq_i}\sigma_i\) on H and zero off H. Thus a deleted observed coordinate carries pure noise. Let \(p_{H,I,t}\) denote this actual finite-window output and \(Q_{H,I,t}=N(0,I+tS_{H,I})\) its own matched Gaussian, with \(S_{H,I}=(\sqrt{q_iq_j}G_H(i,j))\). The separate Schur bounds give \(0\preceq S_{H,I}\preceq I\), without comparing two domains in Loewner order.

Peer DO gives a common bounded \(e_R\to0\) on the stated branch and uniform \(\chi^2(p_H\Vert Q_H)\le t^3e_R\), together with specified inverse density moments. [GX](../work/gaussian-reference-gluing-actual-deletion-likelihoods.md) uses the same-prior 4t-to-t Gaussian channel and a self-contained hypercontractive argument to obtain
\[
 \|dp_{H,t}/dQ_{H,t}-1\|_{L^4(Q_{H,t})}^2
 \le64t^3e_R.
\]
For the ratio L of two Gaussian references, a covariance path gives
\[
 E_{Q_0}L^6\le e^{C t^2\Gamma},\qquad
 \|L-1\|_{L^4(Q_0)}^2\le C t^2\Gamma e^{K t^2\Gamma}.
\]
These formulas use one whitened symmetric covariance difference and allow noncommuting original covariance matrices. Splitting the actual density difference and paying the denominator's inverse moments then gives the finite theorem
\[
 \chi^2(p_{H_1,I,t}\Vert p_{H_0,I,t})
 \le C(t^3e_R+t^2\Gamma_I(H_0,H_1))e^{Kt^2\Gamma_I(H_0,H_1)}.
\]
Every matched norm is integrated against its correct reference. The [full review](../work/review-gaussian-reference-gluing-actual-deletion-likelihoods.md) verifies both explicit changes of measure in the numerator term and the reverse-domain direction.

For a finite original box, \(\mathcal Q_{R,\Lambda}\) selects the ordered source marks with \(w_aw_bG_\Lambda(a,b)/V_{R,\Lambda}\), then one original sourced current and one independent original vacuum current. C is their complete positive-union component with its physical marked root. This is the unchanged original law, including repeated-root singletons. The fresh spin/output experiment is independent of that record. GE supplies
\[
 E[\Gamma e^{\theta\Gamma}]
 \le C_\theta(E\Gamma)^{\,1-\theta/c},\qquad 0<\theta<c.
\]
Choose a fixed small \(t_*\) so that the Gaussian price \(Kt_*^2\le c/2\). The resulting average is
\[
 E_{\mathcal Q_{R,\Lambda}}\chi^2(p_{\Lambda\setminus C,I,t}\Vert p_{\Lambda,I,t})
 \le Ct^2(t e_R+\sqrt{m_{R,\Lambda}}),\qquad m_{R,\Lambda}=E\Gamma.
\]
At fixed R, DO's complete-record total variation and finite-component covariance convergence pass the mean and exponential bounds to the actual infinite law. Their fixed-R deterministic dominator need not be uniform in R for this step. Monotone finite-window likelihood-square norms then pass to the complete actual output.

Writing \(\Xi_C=E_{p_R}(dp^0_{R,C}/dp_R)^2\), GX therefore proves
\[
 \sup_{0<t\le t_*}t^{-2}E_{\mathcal Q_R}(\Xi_C(t)-1)
 \le C(t_*e_R+\sqrt{m_R})
 \le C(t_*e_R+\delta_R^{1/4})\to0.
\]
The exchanged likelihood direction is also controlled. The finite-outer formulation keeps both the observation-window and normalized-strength suprema inside the outer limsup; R varies last. The joint experiments which retain the original current record have this same chi-square average and no extra normalization.

Data processing gives PN's outside-output excess. Since \(0\le e^{-tq(C)}\le1\), the same result pays EH/NW's actual damped excess. These implications apply under the exact branch and strength range above. They do not prove a pointwise-in-time bound on the field-dependent escort production, an arbitrary-strength theorem, or a positive native gain. Old frozen descriptions of the unpaid general likelihood are historical states; GX supplies this new conditional answer without rewriting them.

### QL: what the fourth finite-time coefficient contains

For a fixed finite H,I,q,C, put \(S=E\xi\xi^\top\), \(T=E\xi'\xi'^\top\), \(B=S-T\), \(\Gamma=\operatorname{Tr}B^2\), \(\Lambda=\|S\|_{\rm op}\), \(L=-\kappa_4(\xi)\), and \(D=L-L'\). The alternative spin is zero on a deleted coordinate and follows the true induced free graph on the survivors. [QL](../work/quartic-actual-deletion-likelihood-coefficient.md) and its [review](../work/review-quartic-actual-deletion-likelihood-coefficient.md) prove
\[
 \Xi_C(t)=1+\tfrac12t^2\Gamma-t^3\operatorname{Tr}(B^2S)+t^4c_4(C)
               +O_{H,I,q,C}(t^5),
\]
\[
 c_4(C)=\frac{\|D\|_{\rm HS}^2}{24}
   +\frac14\sum_{i,j,k,l}(L+D)_{ijkl}B_{ij}B_{kl}
   +\operatorname{Tr}(B^2S^2)+\frac12\operatorname{Tr}(BSBS)
   +\frac14\operatorname{Tr}B^4+\frac18\Gamma^2.
\]
All sums are ordered and retain coincident indices. In the Hermite calculation the \(D:\operatorname{Sym}(S\otimes B)\) background cross term cancels exactly. The auxiliary Gaussian determinant evaluates only the remaining common Wick polynomial; the actual density denominator has not been replaced.

ED's finite fourth-tensor deletion estimate and entrywise positivity give
\[
 0\le c_4(C)\le\frac{77}{12}\Lambda^2\Gamma+\frac18\Gamma^2.
\]
GE then controls the original-current average at already evaluated finite coefficients. The same-SQ outer-limsup bound is of order \(\sqrt{\delta_R}[1+\log(C/\sqrt{\delta_R})]\). The time coefficient is taken first, the outer limsup second, and the same-SQ scale limit last. QL supplies no uniform finite-time remainder and is not the source of GX's positive-time theorem.

More generally, a fixed finite \(t^n\) coefficient involves raw moments only up to order \(2\lfloor n/2\rfloor\), by Hermite orthogonality of a factor whose degree exceeds the total of all remaining factors. In particular sixth moments can first enter at order six. This finite-order fact gives no convergent series or high-order tensor budget.

### Remaining original target

The paid likelihood upper budget is compatible with a small native gain on the hypothetical collapse branch. The same-law positive native lower bound, actual scale-first mean-screen response and trace sufficiency remain unresolved. Neither an independent geometry law nor a collision-conditioned or total-union component may replace the native first-color component to manufacture such a lower bound. A positive Binder floor, a fixed pure-power all-real-mesh limit with all Schwartz moments, uniqueness, non-Gaussianity and complete conformal covariance are still not proved.

## Batch65 status: the outside likelihood is isolated and two special cases are paid

Let H be the actual finite free zero-field ferromagnet, A=H minus C its genuine induced graph, and I the Gaussian observation set. The alternative retains the A spin signal outside C and has independent pure Gaussian noise on observed C. Its second likelihood moment is Xi_C=int (p_A^0)^2/p_H. No deleted coordinate is replaced by a fair-spin signal.

The [PN theorem](../work/pure-noise-erasure-and-exterior-likelihood.md) and [review](../work/review-pure-noise-erasure-and-exterior-likelihood.md) split the observation into J=I intersect C and O=I minus C. The original conditional inside prior given Y_O can be biased, but every inside signal has squared norm r=sum_J q. Jensen and the exact Gaussian integral give
\[
 1\le J_C(t,y)\le
 \exp\{t(r+|m_{t,y}|^2)/2\}\le e^{tr}.
\]
The alternative outside marginal comes from the induced A law; the original outside marginal comes from full H. With their actual normalized density-square escort,
\[
 \Xi_C=\Xi_{C,O}\,E_{\nu_{C,O}}J_C,\qquad
 \Xi_{C,O}\le\Xi_C\le e^{tr}\Xi_{C,O}.
\]
Consequently the usual component damping pays the inside factor. This deterministic inequality may be averaged under the unchanged original source-pair-plus-vacuum law, with nonnegative geometry weights. It leaves the outside likelihood on the right. Conditional recentering, a new geometry law or dropping that factor would change the experiment.

If every observed coordinate is erased, the true escort is proportional to phi/M_H, whose potential has Hessian I+tS_h. Its symmetry centers the posterior mean; Brascamp--Lieb and DSS yield (log Xi)'<=t||S_0||_HS^2. Hence
\[
 \Xi_C(t)\le e^{t^2\Gamma_C(0)/2}\quad(I\subset C,\ t\ge0).
\]
The extension to unions of original interaction-graph components uses exact spin independence across that cut. A sampled current component need not be an interaction-graph component.

PN's separate centered Gaussian-reference pair has
\[
 \log(1+\chi^2_{\rm ref})
 \le \frac{t^2}{2(1-t^2)}\Gamma_C(0)\quad(0\le t<1,\ \Lambda\le1).
\]
GE's original-Q static exponential moments pay this reference comparison at sufficiently small fixed t. They also pay the actual unconditioned average of (Xi_C-1)1_{I subset C}, with coefficient t^2/2 in GE's allowed range. Neither implication removes the event indicator or controls the general outside factor.

The [TO theorem](../work/two-coordinate-actual-output-deletion-bound.md) and [review](../work/review-two-coordinate-actual-output-deletion-bound.md) concern at most two actual observation coordinates. Their zero-field marginal has just the pair parameter g. The proof integrates the exact even/odd output densities under a Gaussian reference and pays the actual denominator lower bound p_H>=exp(-tQ/2)phi. Every deletion pattern gives
\[
 \Xi_C(t)-1\le \frac{t^2}{2}e^{3tQ/2}\Gamma_C(0),
 \qquad Q=\sum_Iq_i,\quad |I|\le2 .
\]
Since q_i<=Lambda, Lambda<=1 makes the coefficient at most t^2 e^{3t}/2, independently of the ambient graph. Original-Q averaging preserves this deterministic inequality. NW's static small-mean estimate can therefore be inserted for these fixed finite observers in its existing limit order. The collection of pairwise output bounds does not control the likelihood of a joint macroscopic observation.

For the published PG triangle, C={z}, I={x,y} and q_x=q_y=1/2. No observed coordinate is erased. The exact zero-field loss is 2e^{-4J}/[(1+e^{-2J})^2(2+e^{-2J})^2], so
\[
 \Xi_J(t)-1\le \frac{t^2}{2}e^{3t/2}
 \frac{2e^{-4J}}{(1+e^{-2J})^2(2+e^{-2J})^2}
 =O_t(e^{-4J}).
\]
This retains the actual finite Ising priors and integrates all output fields. It coexists with PG's nonvanishing covariance loss at one diverging opposing field. It does not bound Xi'_J or the field-dependent covariance loss under an escort.

The [CP/CV intake](../input/batch65-native-frontier-intake.md) separately records a peer original two-color cost whose mean lies in [2delta/3,delta], and finite cloud variance bounds under the actual cell architecture or at-most-two-seed condition. Neither theorem supplies a positive critical mean, turns two representatives into the full seed set, or identifies the NG native prediction experiment. The NG small-strength upper bound remains a possible direct contradiction route only after a same-law positive lower bound is proved. The general exterior likelihood, uniform positive-time JD/EH estimate, mean-screen zero tail, pure-power full-sequence law and complete conformal target remain open.

## Batch64 status: two stronger estimates with distinct probability laws

The [QD theorem](../work/schwartz-dose-concentration-and-logarithmic-integral.md) and [complete review](../work/review-schwartz-dose-concentration-and-logarithmic-integral.md) use actual independent plane masks, followed by the fresh zero-field free model on their induced complements. The original normalization V_R is unchanged. For real sources c,d, let m_+(alpha) be the mean covariance for |c|,|d|, and let L_* be the largest original one-hole potential product. The exact Bernoulli factor and the true product derivative give
\[
 \operatorname{Var} C_{B_\alpha}(c,d)\le-\alpha L_*m_+'(\alpha),
 \qquad
 \int_0^\infty\operatorname{Var}C_{B_\alpha}(c,d)\frac{d\alpha}{\alpha}
 \le L_*[m_+(0)-m_+(\infty)].
\]
The endpoint at infinity is only the existing bounded scalar monotone mean limit at fixed scale; it is not identified with a critical mean screen. Signed derivatives are not substituted for the nonnegative response on the right.

On the original SQ list, every fixed Schwartz pair has L_*<=C(f,h) epsilon_R and a bounded derivative budget, where epsilon_R=lambda_R/R^3<=C/R. Therefore sup_{alpha<=M} Var C<=C(f,h)M epsilon_R, and the entire logarithmic-dose integral is O(epsilon_R). The integral also describes the expected L2 error on logarithmic dose under the actual common-mask coupling, by Tonelli.

For a positive pair, its path and mean are monotone. A grid selected by deterministic MEAN levels rather than equally spaced doses gives
\[
 \left\|\sup_{\alpha\le M}|C_{B_\alpha}-E C_{B_\alpha}|\right\|_2
 \le C_{f,h}\min\{1,(M\varepsilon_R)^{1/3}\}.
\]
Four positive pairs on the same marks give the signed result. For a fixed finite family this converges uniformly on [0,M_R] if M_R epsilon_R tends to zero; boundedness gives all fixed finite Lp conclusions. No Binder-collapse premise is needed for these covariance estimates. They specify covariance paths; a joint spin-field process across different doses is not thereby supplied.

Only the separate QD generating-function and Wick-moment statement additionally assumes B_R=2delta_R tends to zero on the same SQ branch. Combining CG's uniform conditional error with the centered covariance mixture gives O(B_R+M_R epsilon_R) on every fixed complex compact set and for every fixed moment. The Gaussian comparison uses the actual prelimit mean matrix, which remains unidentified.

The [GE theorem](../work/static-exponential-covariance-deletion-tails.md) and [complete review](../work/review-static-exponential-covariance-deletion-tails.md) concern the ORIGINAL ordered-source-pair-plus-vacuum law and BULK q_i=w_R(i)/lambda_R, with complete marked positive-union component C. With Delta_C=G_H-G_{H\C} zero-embedded, B_C=sqrt(q) Delta_C sqrt(q), Gamma=Tr B_C^2 and m=E_Q Gamma, they prove
\[
 E_Q[\Gamma\,1_{\{\Gamma>x\}}]\le Ce^{-cx},\qquad
 E_Q\Gamma^2\le\frac{m}{c}[1+\log(C/m)].
\]
The proof combines b_C=Delta_C/a_R<=C K_R, the original pointwise E_Q b_C<=C, and the weak-L2 tail of K_R under the FULL Gaussian pair probability. Cutting at K_R<=L costs only C(1+log L) deterministically, while the complementary energy has mean at most C/L. The exponential choice of L gives the displayed first-moment tail. This is stronger than a bound on E_Q Gamma alone.

For every fixed p>1, E_Q Gamma^p<=C_p m[1+log(C/m)]^(p-1). Small exponential moments are also controlled and tend to one when m tends to zero. The zero branch is explicit. These bounds are uniform in every finite observer and every sufficiently large finite free outer box at fixed R; the outer threshold may depend on R. Original source, full Gaussian probability, lambda_R and the SQ list are unchanged.

Using NW's m<=C sqrt(delta_H), GE gives
\[
 \limsup_{H\uparrow\mathbb Z^3}\sup_{I\subset H}E_Q\Gamma_{H,I}^2
 \le C_1\sqrt{\delta_R}
       [1+\log(C_2/\sqrt{\delta_R})].
\]
The same modulus bounds the already-evaluated finite initial positive JD coefficient from ED18, after including its 80 Lambda^2 m term. This pays that STATIC moment gap. It does not justify an exchange of t-downarrow-zero with observer, volume or scale limits, and it does not control the true posterior current weights at positive time.

For route selection, peer [NG](https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-native-prediction-gain.md) and its [complete review](https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-quadratic-native-prediction-gain.md) were freshly read in full. Their already proved actual-native gain bound is
\[
 J_{\rm nat,G}(t)/V\le2\delta-\delta^2+t^2/(1+t).
\]
Its native one-sourced-current geometry is jointly independent of the fresh target spins and noises; all declared bulk Gaussian coordinates, including native ones, remain observed. This is a different quantity and law from both the free-deletion covariance paths and EH/JD's density-weighted Hilbert--Schmidt energy.

An independently proved positive lower bound c t V for this SAME native experiment, at sufficiently small fixed t with the required scale uniformity, would contradict a hypothetical delta_R-to-zero branch through NG. That implication can bypass EH17 as a stronger sufficient upper-bound route. It does not prove the missing lower bound or the fixed-positive-t vanishing of J_nat,G/V. The R-first mean-screen zero tail, the native lower event, fixed pure-power full-mesh convergence and the original non-Gaussian conformal field remain open.

## Batch63 status: a static fourth-tensor budget and a specified covariance dose path

The [ED proof](../work/fourth-cumulant-deletion-difference-bound.md) and [review](../work/review-fourth-cumulant-deletion-difference-bound.md) retain the true zero-field induced complement and the full ordered index sums. Write \(L=-\kappa_{4,H}\), \(L_C=-\kappa_{4,H\setminus C}\), \(D_C=L-L_C\), with all signal coordinates weighted by \(\sqrt q\). Both normalized clock characters yield
\[
 0\le (D_C)_{ijkl}\le2\min(a+b,a+c,b+c),
\]
where \(a=S_{ij}S_{kl}-(T_C)_{ij}(T_C)_{kl}\) and b,c are the other pairings. The elementary bound \(\min(a+b,a+c,b+c)^2\le4(ab+ac+bc)/3\) and the four-index contractions give
\[
 E_{\cal Q}\|D_C\|_{\rm HS}^2
 \le64\Lambda^2 E_{\cal Q}\Gamma_C(0).
\]
This static inequality passes through exactly the inherited EH/NW iterated limsups. It does not differentiate an infinite-volume expression or prove a nonzero time interval.

In each fixed finite original output experiment, the weighted third-cumulant difference starts at zero, and its derivative in the output coordinate at zero is \(-D_C\). Thus its source-weighted squared-norm production coefficient equals \(E_{\cal Q}\|D_C\|_{\rm HS}^2\). For the complete positive remainder \({\cal A}_+(t)\) identified in JD, ED proves
\[
 \lim_{t\downarrow0}\frac{{\cal A}_+(t)}t
 \le80\Lambda^2{\cal J}(0)+E_{\cal Q}\Gamma_C(0)^2 .
\]
The cross quadratic form need not be nonnegative pointwise; the proof uses its absolute Gaussian expectation and a trace-norm bound. The extra second moment and higher-time uniformity are not suppressed.

The [DC proof](../work/common-mark-independent-vacancy-covariance-process.md) and [review](../work/review-common-mark-independent-vacancy-covariance-process.md) use shared independent uniforms to specify \(B_\alpha=\{i:U_i\le\alpha q_i/(1+\alpha q_i)\}\). With all normalizations fixed, the actual mean covariance satisfies
\[
 m'(\alpha;c,d)=\sum_i\frac{q_i}{(1+\alpha q_i)^2}
 E\!\left[C_{B_\alpha^{-i}\cup\{i\}}(c,d)
                -C_{B_\alpha^{-i}}(c,d)\right].
\]
A fresh-domain one-hole estimate pays its absolute derivative by original full-graph potentials. The old integer-translate envelope makes that bound uniform for every fixed Schwartz pair on the original SQ list. Positive-pair covariance paths are monotone; a finite deterministic grid converts the retained separate-dose variance bound into uniform path concentration. Signed pairs use four positive pairs, and a fixed Schwartz cutoff is removed after the scale limit.

For a fixed finite family, the actual means are bounded Lipschitz positive semidefinite matrix curves and admit uniformly convergent subsequences. Their limits are not identified. The common marks define the masks and their covariance functions, not a cross-dose joint law of the fresh spins. DC's frozen concentration theorem still explicitly assumes CA's hypothetical same-list vanishing-defect branch; later removal of that premise requires a separately reviewed composition.

The original mean-screen zero tail, susceptibility-scale native event, EH/JD positive-time estimate, fixed pure-power normalization and full non-Gaussian conformal field remain open. These static and process results retain their exact scopes.

## Batch62 status: exact output reformulations and conditional all-moment field control

The [JI manuscript](../work/true-output-radial-and-divergence-identities.md) and [review](../work/review-true-output-radial-and-divergence-identities.md) retain the true original output density, original source-pair-plus-vacuum law and the full weights \(\rho_C=W_X(C)(Z_{H\setminus C}(h)/Z_H(h))^2\). With \(\xi=\sqrt Q\,\sigma\), \(Y_t=t\xi+\sqrt t\,Z\), \(d\) the number of positive-rate coordinates and \(q_{\rm tot}=\sum q_i\), the exact centered radial score is
\[
 R_t(y)=\tfrac12\left(|y|^2/t^2-d/t-q_{\rm tot}\right),\quad
 E_{p_t}R_t=0,\quad {\cal J}'(t)=V^{-1}E_{p_t}F R_t .
\]
A second identity expresses the third-tensor square and an escort curvature term through a squared weighted divergence. A source-summed identity pays the mean score before multiplication by \(\Gamma_C\), while the resulting component covariance has no established sign. These identities locate the remaining terms without bounding them uniformly as the observation set and scale grow.

The [CG manuscript](../work/independent-vacancy-schwartz-gaussianization.md) and [review](../work/review-independent-vacancy-schwartz-gaussianization.md) first sample the actual independent rational plane mask and then a fresh zero-field free Ising field on its induced complement, using the unchanged original Gaussian-source normalizer. For a fixed Schwartz family \(f_1,\ldots,f_k\), let \(\bar C_R(\alpha)\) be the actual independent-mask average of its conditional covariance matrix. On the same CA branch with \(B_R=2\delta_R\to0\), for every compact \(K\subset\mathbb C^k\) and fixed \(M<\infty\),
\[
 \sup_{\alpha\le M,\ z\in K}
 \left|E e^{\sum_i z_i\Psi_R^{B_\alpha}(f_i)}
      -e^{\frac12\sum_{ij}z_i z_j\bar C_R(\alpha;i,j)}\right|
 \le C_{K,f}\left(B_R+\sum_{ij}\tau_{R,ij}^2\right)\longrightarrow0 ,
\]
where \(\tau_{R,ij}\) is the appropriate bounded-dose supremum of conditional-covariance standard deviations. The manuscript defines its single-dose quantities before taking this supremum. Complex Cauchy estimates give every fixed mixed moment; odd moments vanish exactly. No deterministic mean-covariance limit is presumed.

The fourth-defect comparison holds for every finite deletion mask, including repeated/deleted source labels. All-order cumulants follow by positive-source Lee--Yang estimates and explicit signed polarization. A fixed Schwartz cutoff extends CA's covariance concentration in the order R first, cutoff second. The original variance envelope also gives a uniform negative-Hermite second moment and compact containment in a weaker Hilbert space. Every S-prime subsequential limit on the hypothesized branch is Gaussian, with its limiting covariance possibly degenerate or subsequence-dependent.

These are marginal spin-field conclusions uniform in bounded dose; they do not define cross-dose spin couplings. The covariance means, an R-first large-dose zero-tail, EH/JD positive-time control and a positive native-energy witness remain open. So do the original fixed pure-power normalization, complete all-real-mesh non-Gaussian field limit and full separated-point conformal covariance. Later common-mask path and fourth-tensor results require their own proofs and reviews.

## Batch61 status: a finite drift identity and an unconditional weaker native remainder bound

The [JD manuscript](../work/posterior-covariance-deletion-drift.md) keeps the genuine original output law and original source-pair-plus-vacuum current weights. With \(\xi=\sqrt Q\,\sigma\), \(S=\operatorname{Cov}_H\xi\), \(T_C=\operatorname{Cov}_{H\setminus C}\xi\), \(u_C=E_{H\setminus C}\xi-E_H\xi\), \(B_C=S-T_C\), and \(\rho_C=W_X(C)(Z_{H\setminus C}(h)/Z_H(h))^2\), it proves
\[
 {\cal J}'(t)=V^{-1}E_p\sum_C\rho_C\!
 \left[\|K_H-K_C\|_{\rm HS}^2
 +2\langle B_C,(2K_H-K_C)\mathbin{\cdot}u_C\rangle
 +(\|u_C\|^2-q(C))\Gamma_C
 -2\operatorname{Tr}\{B_C^2(S+T_C)\}\right].
\]
Here \(K_H,K_C\) are the weighted third-cumulant tensors. At zero field the mean shifts and third cumulants vanish, so only nonpositive terms survive. At positive time the signed/positive terms need the explicit uniform estimate JD13. The matrix \(B_C\) is not assumed positive semidefinite and its factors are not assumed to commute. The [complete review](../work/review-posterior-covariance-deletion-drift.md) independently reconstructs both the dynamic and static initial checks.

The [NR manuscript](../work/native-path-lower-bound-for-even-remainder.md) and [review](../work/review-native-path-lower-bound-for-even-remainder.md) use the full original source \(f_R\), a core observer \(g_R\), and the original first-current odd component. The older endpoint law puts a fixed positive fraction of its mass beyond an intrinsic radius comparable to \(\sqrt{\chi_{\lfloor R\rfloor}}\). Every corresponding native path visits at least one vertex per shell inside the source's positive core. Combining this existing geometry with LC yields
\[
 {\cal L}_R(g_R)\ge c_f\sqrt{\chi_{\lfloor R\rfloor}},
 \qquad
 {\cal L}_R(f_R)\ge{\cal L}_R(g_R).
\]
The sharper radial-sum version is proved directly from the intrinsic annulus. The two lower estimates for native means alone are not used to compare their right-hand sides.

The new remainder growth is unconditional within the retained original critical-state framework, but its ratio to \(\chi_{\lfloor R\rfloor}\) can vanish. It gives no even-integrand lower quantile and no native energy floor. Complete first-color records are obtained through the unchanged AF kernel and fixed-R total variation, with outer volume exhausted before R grows.

Outstanding original goals are unchanged: fixed pure-power normalization, a full all-real-mesh non-Gaussian field limit, all Schwartz mixed moments, the required reflection positivity/clustering and the full separated-point Möbius/SCT covariance. JD's positive-time bound and susceptibility-scale native control remain genuine research gates.

## Batch60 status: the true likelihood is reduced to an explicit positive-time covariance budget

The [EH manuscript](../work/true-likelihood-escort-covariance-bridge.md) and [complete non-author review](../work/review-escort-covariance-and-pointwise-obstruction.md) prove a finite small-time bound for the genuine deleted-output/original-output likelihood \(D_C\). The density proportional to \(D_C^2p\) has curvature at least \(1-2t\Lambda\). The proof uses entrywise DSS and an absolute-vector operator estimate, without treating the covariance difference as positive semidefinite.

For \(\Gamma_C(h)=\|\sqrt Q(\Sigma_H(h)-\Sigma_{H\setminus C}(h))\sqrt Q\|_{\rm HS}^2\), the score is odd under global spin flip and
\[
 (\log\Xi_C)'(t)\le
 \frac{t}{1-2t\Lambda}\,E_{\nu_{C,t}}\Gamma_C(h).
\]
The original component law then gives
\[
 {\cal E}(t)\le\int_0^t\frac{s}{1-2s\Lambda}{\cal J}(s)\,ds,
 \qquad
 {\cal J}(s)=V^{-1}E_p\sum_C W_X(C)r_C(h)^2\Gamma_C(h).
\]
The equality \({\cal Q}(C)e^{-sq(C)}D_C^2=W_X(C)r_C^2/V\) keeps the exact partition normalizers. This bound controls the damped excess only; an unweighted chi-square average incurs an additional cost.

For a separately independent native set S, the added prediction energy after Gaussian observation is at most \(V[\theta_S+{\cal E}(t)]\). The older original-law bound \(\theta_S\le2\delta-\delta^2\) retains its independent geometry; the first color of the same current realization cannot be inserted in its place.

NW supplies the zero-time square budget and \(\Lambda\le1\) on the specified critical normalization. Neither that fact, the finite value of \({\cal J}\), nor the separately read MT weak local perturbation argument bounds its positive-time integral uniformly in scale and observation cutoff. EH17 is the remaining sufficient estimate.

The [PG companion](../work/pointwise-field-covariance-obstruction.md) disproves a uniform pointwise zero-field comparison in a nested finite ferromagnetic family. At fields \((J,-J)\), the square loss tends to \(1096/50625\), while its zero-field value is asymptotic to \(e^{-4J}/2\). The actual escort probability of a fixed-width neighborhood of those fields is at most \(\min(1,4e^{-2(J-\epsilon-t/2)_+^2/t})\). Thus no averaged failure is inferred.

Native spatial-energy/capacity, positive Binder amplitude, pure-power normalization, full-real-mesh field/moment convergence and the original non-Gaussian conformal target remain **OPEN**. New time-drift and weak native-remainder results are being treated as separate manuscripts and are not retroactive premises.

## Batch59 status: the native lower-bound task reduces to a single even-component remainder

The [NT proof](../work/native-thermal-response-and-even-remainder.md), [LC proof](../work/fixed-cycle-native-remainder-comparison.md) and [complete non-author review](../work/review-native-thermal-and-cycle-remainder.md) preserve the original first-current odd law and its source normalization.

NT proves \(E_{\rm native}W_a=T+\mathcal R\). The thermal direction is exactly \(J'_e(1)=a_et_e/(1-t_e^2)\), and the remainder is the original single-even expectation of weighted component edge mass times its fresh induced-graph source-variance loss. For observer g, the edge-to-vertex comparison is
\[
 \frac2d(T+\mathcal R)\le E_{\rm native}N_g
 \le T+\mathcal R+E_{\rm native}(g_a+g_b)/2 .
\]
It includes repeated physical marks and isolated roots.

LC improves the interface on graphs with fixed short positive cycles through the observer support. On the actual cubic lattice,
\[
 c_*E_{\rm native}N_g\le\mathcal R\le3E_{\rm native}N_g,
 \qquad c_*=\tanh^4\beta_c/(1+\tanh^4\beta_c)>0.
\]
It pays isolated even vertices by separate fixed-cycle injections; it asserts no parity FKG or recordwise lower bound. The original fixed-R source/component constructions precede all scale limits.

The remaining task is to show that this remainder is large at a scale sufficient for a native spatial-energy or capacity argument. No such critical lower estimate is supplied by these comparisons. The susceptibility-scale positive-quantile criterion retains the fixed-profile PQ/AF second moment; it is not declared necessary for every conformal-limit route. A tree obstruction uses a different coupling/source geometry, while the forest bound uses a deterministic interaction graph. Neither is a counterexample to the original target.

Later escort likelihood, pointwise-field obstruction, CA and P18 investigations are separate from these frozen proofs. The original Binder and full non-Gaussian conformal-limit goals remain **OPEN**.

## Batch58 status: exact law comparisons, with the critical lower bounds still open

The [frontier report](../work/original-law-frontier-comparisons.md) and [complete review](../work/review-original-law-frontier-comparisons.md) distinguish five usable interfaces.

| Interface | Proved source-bound conclusion | Remaining requirement |
| --- | --- | --- |
| AV annealed vacancies | Partition-tilted masks compare to independent masks; their normalized covariance variance is \(O(\delta)\). | A scale-first, large-strength mean screen; no variance transfer to a different mask law. |
| RC331 and GP | Original NS residual bulk loss is at most \(2\delta-s_2\); \(\delta\ge \tfrac12 E_{\rm NS}\eta_{\rm pred}\). | Positive prediction captured by the actual random residual ports. |
| NW | Exact deleted-output likelihood and squared zero-field response identities; same-SQ zero-field response budget. | A bound on the true positive-time likelihood drift, not its Gaussian covariance surrogate. |
| PM with NW | Mixed product-loss and squared deletion-response expectations agree after using the same \(C_{fh}\) normalization. | Uniform control of the retained likelihood/deletion response. |
| AF with NW | For the same augmented sample, \(E[N_gB]=E[E(N_g\mid a,b,K)B]\). | A critical lower bound on actual low-penalty native reach; independent native samples remain distinct. |

Finite-dimensional source identities do not supply those missing critical estimates. The report keeps the specified same-SQ and fixed-R limit order and its actual bounded reading scope. It does not adopt later P18 transversal, native thermal or escort-likelihood research. The full fixed-lattice pure-power, non-Gaussian conformal scaling-limit problem remains **OPEN**.

## Batch57 status: a precise plane likelihood interface, with the screen still open

The [PM manuscript](../work/plane-window-pair-current-laws.md) and [complete non-author review](../work/review-plane-window-pair-current-laws.md) explicitly preserve prior ownership of the full-Gaussian plane mean/quantile and the inherited two-hit upper inequality.

The finite original mixed pair-source-plus-vacuum law is normalized by \(C_{fh}=\langle X_fX_h\rangle>0\). Its exact mass-square formula retains the product of the two potential losses on the SAME genuinely deleted graph:
\[
 C_{fh}E M_g^2
 =\sum_{z,w}g_zg_wG_{zw}[F_f(z)F_h(w)+F_h(z)F_f(w)]
 -\sum_{z,w}g_zg_w E_w^{00}[(F_f(z)-F_f^A(z))(F_h(z)-F_h^A(z))].
\]
All physical and query repeats are retained. The resulting upper bound is the integrated existing SQ16 two-hit estimate; it is not a new general two-hit inequality.

On the same prescribed SQ radii, full-Gaussian self, positive-half Gaussian self and reflected cross-source laws each have a positive-probability window with patch mass at least \(c\chi_R/R\) and full weighted plane mass at most \(C\chi_R/R\). Their source normalizers are separately controlled. The full-Gaussian patch mean/quantile are existing GP results; the cross lower quantile also follows from earlier SQ/unit2 positive-mixture arguments. This manuscript records the exact mixed remainder, the weighted whole-plane and half-SELF-source applications, and an alternative finite-reflection cross-normalizer proof.

For a finite reflected graph and its entire separating plane, the exact cross-source hard-minus-erasure gap is
\[
 C_\times E_{Q_\times}[\eta_C\Xi_C],
 \qquad \Xi_C=1+\chi^2(P_{\rm deleted\ output}\Vert P_{\rm original\ output}).
\]
It is bounded above by RPE's expected free covariance in the actual vertex-deleted graph. The negative avoided-whole-plane term vanishes because every cross component must meet that plane; this does not apply to a patch or self-source law.


The fixed positive mass window does not remove a limiting zero atom, control \(\Xi_C\), or show that the screen vanishes when scale is taken before strength. PS's local response is evaluated in actual random deleted domains; original-law occupation is not a lower bound on that response. Neither total-odd nor first-native plane mass follows from this nonsmooth observer. The open native, Binder and original conformal-limit goals remain unchanged.

## Batch56 status: exact native averaging, with its critical lower budget still open

The [AF manuscript](../work/affine-native-component-block-penalties.md) and [complete non-author review](../work/review-affine-native-component-block-penalties.md) settle a finite structural comparison and isolate the actual remaining averaged quantity.

On the ORIGINAL ordered pair-source-plus-vacuum law \(Q_f\), conditioning on the complete marked positive EDGE support makes the first odd graph uniform on its affine source class. This conditional first parity is independent of the internal total-count sizes. The second parity remains its symmetric difference with the total parity; the two colors are not independently regenerated.

The standard cycle-space direct sum yields an exact native visit probability
\[
 q_K^{a,b}(z)=\prod_{D\text{ on the }a\text{--}z\text{ block route}}\kappa_D.
\]
Each local boundary comes from the original \(a\)--\(b\) source route. The product includes the actual within-block connection probabilities, even for a single large biconnected block.

A uniformly coupled cubic box admits positive total-current fibers with arbitrarily large total-odd mass but bounded conditional native mean. The stronger two-row ladder has ONE biconnected block and maximum support degree three. Its exact law gives
\[
 O=M=2(L+1),\qquad N=2(J_L+1),\quad P(J_L\ge j)=2^{-j},
 \qquad EN=4-2^{1-L}.
\]
The ordered total-record weight is exactly \(2^L\beta^{4L+1} f_af_b Z_0(H\setminus K)^2/(V_f Z_0(H)^2)\). The cactus and repeated-physical-mark variants are also computed. These are positive finite fibers and fixed-record outer-limit events, with no nonvanishing critical probability as \(L\) grows asserted.

Let \(\operatorname{cost}(z)=-\log q_K^{a,b}(z)\) and \(L_{R,h}=\sum_{z\in K}f(z/R)1_{\{\operatorname{cost}(z)\le h\}}\). The exact conditional mean and the already available original-pair occupied second moment imply that a positive native susceptibility-scale mean, a positive native quantile, and
\[
 \liminf_R E_{Q_{f,R}}L_{R,h}/\chi_R>0
 \quad\text{for some fixed finite }h
\]
are equivalent. This annealed criterion is **OPEN**. Total-odd mass estimates alone do not bound it.


The prior original-pair occupied/total-odd results remain valid on their stated law. They do not yield an individual-color native lower fraction. The new examples forbid a supportwise shortcut even without bridges or articulation vertices; they are not critical counterexamples and do not settle the averaged gate in either direction. The native energy/capacity budget, positive Binder amplitude and full original spin-field/conformal target remain OPEN.

## Batch55 status: a smaller variance remainder and spatially controlled collision laws

The [OSPO manuscript](../work/spatial-collision-occupation-and-mean-collapse.md) and [complete non-author review](../work/review-spatial-collision-occupation-and-mean-collapse.md) adopt peer OS and PO at their exact hypotheses and prove the recorded combinations.

The adopted peer OS estimate gives
\[
 E_{\widehat Q_R}(\nu_R-\mu_R)^2\le C\chi_R^{3/2}=o(\chi_R^2).
\]
Its proof uses the uniform one-seed bubble bound \(B^*_{f,R}\le C\sqrt{\chi_R}\) on the actual deleted graphs. The two nonnegative mass-square budgets \(E\mu_R^2/\chi_R^2\) and the averaged residual positive covariance divided by \(\chi_R^2\) remain OPEN.

Peer PO supplies the pointwise total-component occupation and physical-mark marginals. For every deterministic nonempty lattice set \(S_R\) in a fixed positive source core, with \(v_R=|S_R|/R^3\), the LQ consequence gives probability at least \(c v_R\) for mass at least \(c'\chi_R v_R\). The local mass/cost/mean window uses lower thresholds of order \(\chi_R v_R\) for mass and \(\chi_R v_R^2\) for cost and both means; all upper thresholds are of order \(\chi_R\). This is not an assertion for a set selected from the currents. LQ's earlier core-cube quantile remains credited.

The normalized finite occupation measures
\[
 \rho_R=\chi_R^{-1}\sum_{z\in K}f(z/R)\delta_{z/R}
\]
are tight in the weak topology of finite positive measures. Their subsequential mean measures have density bounded by \(Cf\); samplewise absolute continuity or absence of atoms is not proved. Joint limits with the four physical marks and normalized mass/cost/mean coordinates exist along subsequences, and the two mean coordinates agree. No identification with the Ising spin-field scaling limit follows.

PB's now published coarse-density comparison transfers these stated coarse bounds to the original law conditioned on native intersection, with density between \(2/3\) and \(3/2\). The old \(\mu,\nu,A\) remain the same record functions under that conditioning; their old conditional-expectation or drift interpretation is not transferred. Other physical-mark marginals use the actual pair-preserving transitive symmetries. Returning to the unconditioned experiment retains \(\delta_R\).

The current conditional five-coordinate window was already closed in JW/LQ/AQ and is not reopened as an unmet prerequisite. This batch does not pay the two remaining full second-moment budgets, a positive original native-mass/capacity or capture budget, a critical Binder floor, or the prescribed non-Gaussian conformal-limit theorem.

The separate [normalizer intake](../input/batch55-normalizer-active-scope.md) distinguishes the genuine printed auxiliary Appendix C errors from the active two-signed-copy and nonnegative-current laws. No active normalizer repair is justified by the bounded ranges checked. That conclusion supplies no new geometric or channel estimate.

## Batch54 status: a larger finite reverse-prediction class

The [ST theorem](../work/soft-two-port-prediction-cell-trees.md) and [complete non-author review](../work/review-soft-two-port-prediction-cell-trees.md) prove \(q_H(x,B)\le p_H(x,B)\le2q_H(x,B)\) when the graph has a cell/junction incidence forest, every cell has at most three designated junctions, and root/observations are junctions. Cells may have arbitrary internal cycles. The new part is the two-SOFT-port certificate and complete linear-span compression; the arbitrary-graph two-hard-target case was already peer RT18.

For a finite cell with entry \(x\) and exit ports \(u,v\), put \(a=G(x,u)\), \(b=G(x,v)\), \(c=G(u,v)\), and \(d=P^{00}(x,u,v\text{ joined})\). Exposing the TRUE complete vacuum component of \(x\) leaves \(Y=G_{H\setminus C_x}(u,v)\) with
\[
 EY=c-ab,\qquad EY^2=c^2-d,\qquad0\le Y\le c.
\]
Thus \(d\ge abc\). For descendant prediction strengths \(s,t\), the exact noisy Gram energy is
\[
 Q(s,t)=\frac{a^2s+b^2t-2abc\,st}{1-c^2st}.
\]
Clamping \(s,t\) at \(1/2\), using the negative three-site inclusion-exclusion term and Gram monotonicity proves
\[
 H(\min(1,2s),\min(1,2t))\le2Q(s,t).
\]
Here \(H(r_u,r_v)=a^2r_u+b^2r_v-d r_ur_v\) uses two independent descendant hit flags; cell connections themselves are not assumed independent.

The cell family remains fixed while actual edges or vertices are deleted. Its restrictions, possibly disconnected, retain the required incidence forest. Hence actual FH failed-component histories preserve \(h/2\le EC_H\le h\). Upper cost moments are the existing FH result and do not imply a positive cost mean.

| Application | Precise boundary |
| --- | --- |
| Root and observations at junctions, at most3 junctions per original cell | Finite \(q\le p\le2q\), constant independent of depth and degree. |
| Original blocks are edges or triangles | Every vertex may be a junction; all finite NS queried-edge remainders qualify. |
| Arbitrary complex3-terminal cells | NS may introduce private interior ports; those records require a valid qualifying representation. |
| Larger BT blocks or general cubic remainder | The two-exit soft certificate does not establish their reverse comparison. |
| Original source bridge | \(EC\ge\tfrac12 E[h{\bf1}_{Good}]\) and \(EC\le\delta_R\); no positive \(h\)-weighted Good budget is proved. |
| Original field target | Native gain, Binder floor, fixed-power full-mesh/non-Gaussian/OS/Möbius conjunction remains open. |

No larger graph is simplified by erasing couplings while keeping its original prediction problem. Other units and their earlier results remain unchanged.

## Batch53 status: an unconditioned pair-law total-odd lower tail

The [PQ proof](../work/pair-source-vacuum-total-odd-lower-tail.md) and [complete non-author review](../work/review-pair-source-vacuum-total-odd-lower-tail.md) are complete.

The law \(Q_{f,R}\) samples an ordered pair with weight \(f_R(a)f_R(b)G(a,b)/V_{f,R}\), then two independent ORIGINAL currents with boundaries \(a\triangle b\) and empty. Let \(K\) be their full positive-total-current component at the marked root, \(M_{g,R}=\sum_{z\in K}g_R(z)\), and \(O_{g,R}\) the same observer mass on vertices incident to odd TOTAL current. The extra vacuum and all repeated physical marks remain part of this law; there is no four-source joining condition.

For every fixed nonzero nonnegative Schwartz source \(f\) and fixed nonnegative Schwartz observer \(g\),
\[
 \|(M_{g,R}-121O_{g,R})_+\|_{L^2(Q_{f,R})}
 \le C_g+C_{f,g}\chi_R/R^2=o(\chi_R).
\]
For \(g=f\), the already proved WC full-mass lower tail consequently gives, for sufficiently small \(\epsilon>0\),
\[
 Q_{f,R}(O_{f,R}\le\epsilon\chi_R)
 \le C_f\epsilon+
 C_f\epsilon^{-2}(\chi_R^{-1}+R^{-2})^2.
\]
The free outer limit is completed at each fixed scale, followed by ALL sufficiently large real scales. Every joint subsequential limit \((M,O)\) of the normalized full and total-odd masses satisfies \(0<O\le M\le121O<\infty\) almost surely and has \(E O^{-r}<\infty\) for \(0<r<1\).

| Quantity or interface | Proved scope |
| --- | --- |
| Full pair-law mass | Retained WC Laplace upper bound and fractional inverse moments; the self quadratic bound was already present in DS/WC. |
| Arbitrary observer \(g\) | Exact mixed quadratic identity and \(E_{Q_f}M_g^2\le2F_{f,*}^2V_g/V_f\). |
| Total-odd mass | Same-law comparison and all-real asymptotic tightness away from zero, with no four-source joining denominator. |
| Negative odd-mass moments | Finite only for the stated subsequential limiting variables; finite-scale \(O=0\) has positive probability. |
| CL erasure likelihood budget | Exactly the same pair-component law, but observation coverage and a separate likelihood/UI budget remain necessary for the stated sufficient criterion. |
| Native first-current mass | Not identified by total-odd mass; additional vacuum remains. |
| Original full field goal | Original collision floor, fixed-power full-mesh convergence, non-Gaussianity, scalar OS and full Möbius covariance remain open. |

The established five-variable collision-conditioned window and its PB native-intersection transfer remain separate results. PQ's pair-law second moment is not a proof of the stronger collision-conditioned second-moment budget. New plane-observer, soft-port and optional-seed/occupation work is handled separately.

## Batch52 status: the common window survives native intersection

The [PB result](../work/pairing-invariant-native-intersection-window.md) and its [complete non-author review](../work/review-pairing-invariant-native-intersection-window.md) are complete. Unit 2's fixed-fiber two-thirds argument is reconstructed with the actual raw current weights and strengthened to pairing-invariant record observables.

The original four-source experiment uses two independent original colored currents, ordered physical marks including repetitions, and the normalization \(V_f^2\). Let \(E_4\) be total four-mark joining, \(\delta=Q(E_4)\), and \(I\subset E_4\) the intersection of their two native odd-source components. The compatible CK residue lift is appended independently of the original coloring conditional on the complete total record. Under \(\widehat Q=Q(\,\cdot\,|E_4)\), retain the sigma-field \(\mathcal H\) generated by the marked total record and this lift, restricted to functions invariant under the three formal source pairings.

For every nonnegative \(\mathcal H\)-measurable weight \(\psi\), the original raw weights and unit 2's fixed-fiber injection give
\[
 \frac23 E_{\widehat Q}\psi
 \le E_{\widehat Q}(\psi{\bf1}_I)
 \le E_{\widehat Q}\psi .
\]
Writing \(\theta=Q(I)\), the restricted density of \(Q(\,\cdot\,|I)\) relative to \(\widehat Q\) lies between \(2\delta/(3\theta)\) and \(\delta/\theta\), hence between \(2/3\) and \(3/2\). This is a statement about the invariant record field; the full colored law does not have the asserted two-sided density.

The existing CK functions \(O,M,A_*,\mu,\nu\) are all invariant record functions. Their original conditional-mean and predictable-cost meanings remain those under \(\widehat Q\). After conditioning on \(I\), the proof compares these same functions and does not redefine them as new conditional means or assume a new independent residual law.

For the established JW event \(J_R\),
\[
 \widehat Q_R(J_R\cap I_R)\ge\tfrac23\widehat Q_R(J_R),\quad
 Q_R(J_R\mid I_R)\ge\tfrac23\widehat Q_R(J_R),\quad
 Q_R(J_R\cap I_R)\ge\tfrac23\delta_R\widehat Q_R(J_R).
\]
The sharper conditional factor is \(2\delta_R/(3\theta_R)\). No four-source joining factor has disappeared from the unconditioned experiment.

| Question | Current result |
| --- | --- |
| Common \(O,M,A_*,\mu,\nu\) window under four-source joining | Proved by LQ/AQ and own JW without p2. |
| Same record window under native intersection | Proved here, with uniform probability and bounded coarse density. |
| Positive probability in the original unconditioned experiment | Only a constant times \(\delta_R\); a uniform floor remains open. |
| Each individual native component | Upper mass inherited from the total component; lower mass and energy remain open. |
| General collision p2 | Coarse mean-square and residual positive-covariance budgets remain open. |
| Original field proposition | Fixed pure-power full-mesh convergence, non-Gaussianity, scalar OS and full Möbius covariance remain open. |

The bridge-cycle record prevents a pointwise replacement of total-odd mass by native mass. PQ, soft-port and spatial occupation work are separate research batches and are not hidden premises here.

## Fifty-first batch: finite cloud variance beyond cacti

The [BT theorem](../work/articulation-vacuum-cloud-comparison.md) and [complete review](../work/review-articulation-vacuum-cloud-comparison.md) prove hereditary scalar vacuum hit comparison for trees of blocks having the corresponding local property. The concrete class consists of blocks which are cycles or have at most four vertices. K4 and diamond blocks are included.

Original sourceless current factorization survives arbitrary deterministic vertex deletions of the fixed cell family. Exact independent subtree hit messages transmit the local comparison. Together with actual complement revelation and the existing two-visit bound this yields Var M<=2Lambda EM and Var A_*<=8Lambda EM; forests retain constants1 and4.

The result does not show that the actual critical cubic stopping remainder belongs to this class. It also does not control the mean over the coarser stopping record, which remains a separate part of the original p2 budget. Batch50's positive conditional joint window has already been proved without that stronger budget.

No original native-mass floor, critical energy event, positive unconditioned delta_R, pure-power field normalization, full scaling limit or Möbius covariance follows. The complete original target remains OPEN.

## Fiftieth batch: the conditional window is closed; the original amplitude is not

[JW](../work/joint-collision-mass-and-cost-window.md), with its [complete review](../work/review-joint-collision-mass-and-cost-window.md), proves a common chi_R-scale window for original total mass M_f, total-odd mass O_f, deduplicated predictable cost A_*, and BOTH actual means E[M_f|alpha], E[M_f|alpha,T], with probability at least a fixed positive constant under Qhat_R. It holds for every sufficiently large real R and every fixed nonzero nonnegative Schwartz self-source.

The lower input is the peer LQ M/O event. A predictable pre-budget inequality controls its low-cost portion; two conditional Markov inequalities control its low-mean portions. The first moments control all upper tails. All these removals use one common event, with explicit constants and an atom-safe actual-law fixed-R passage.

The post-freeze [AQ intake](../input/batch50-intake-adaptive-quantile.md) credits the parallel pre-budget/mass-cost theorem and its additional O(sqrt chi_R) scalar bubble, component-count and localized-total-odd results. JW's further displayed claim is the two-mean joint window. Equal root labels in different unit sessions do not merge contributors.

Positive conditional quantiles therefore do not await the stronger p2 budgets. Those budgets, original native mass/energy, and a uniform delta_R=D_R/(2V_R²) floor remain OPEN. An unconditioned event from this window has lower bound (q/2)delta_R, with delta_R still present. No pure-power normalization, uniqueness/full scaling convergence, normalized smooth correlators or Möbius covariance is supplied.

## Original obligations

| Obligation | State | Remaining mathematical issue |
|---|---|---|
| Fixed pure power, one constant, and 1/2 < Δσ < 1 | Open | Exponent existence, regular variation, and finite nonzero amplitude are separate statements; none has been proved for the prescribed state. |
| Full convergence in S′ and all Schwartz mixed moments | Open | Variance-normalized tightness and automatic mixed-moment convergence have been rechecked. Uniqueness of the full limiting law remains missing. |
| Non-Gaussian law | Open | No actual-model scale-uniform non-Gaussian witness has been supplied. |
| Required OS properties of the final field | Open as a conjunction | The fixed-power final field is not constructed. Several inherited tangent-field packages retain their own hypotheses and review status. |
| Smooth separated correlations and all allowed Möbius maps | Open | Covariance identification or scale invariance alone does not establish the higher conformal hierarchy. |

## Forty-ninth batch: a concrete three-pin amplitude gate

The [TP theorem](../work/infinitesimal-erasure-three-pin-energy.md) and [complete review](../work/review-infinitesimal-erasure-three-pin-energy.md) identify the exact infinitesimal complete-erasure gain K_3, an original-law weighted sum of full three-pin residual energies. Finite energy, the full three-spin odd projection and exact repeated-label bookkeeping give its fourth-signal lower bound. The adopted EC7 upper input yields c(delta_R-C/R)_+²<=K_3<=C(delta_R^(2/3)+R^(-1)) on the existing SQ list.

Positive Binder amplitude is therefore equivalent to a uniform positive K_3 floor on that same sequence, but the floor is **OPEN**. The exact alpha_R=R^(-7) schedule is quantitatively equivalent up to O(R^(-1)); no exchange of an unquantified fixed-R limit is used. The older SB4 upper route is credited as a later reviewer observation, not unique-dependency or priority evidence.

The source is the full Gaussian, the subtraction is the complete mask-linear projection and the experiment is spin-independent erasure. No current conditional-mean budget, native critical-energy event, all-real-scale EC7 theorem, fixed-power normalization, full scaling limit or conformal covariance is supplied. The original delta_R=D_R/(2V_R²) and full target remain **OPEN**.

## Forty-eighth batch: finite cactus variance, with the general excess still open

The [CF proof](../work/vacuum-cloud-variance-on-cactus-graphs.md) and [complete review](../work/review-vacuum-cloud-variance-on-cactus-graphs.md) prove Var M<=2Lambda EM and Var A_*<=8Lambda EM for the original double-vacuum seed cloud on every finite simple cactus, with arbitrary deterministic seed set and nonnegative observer. Forest constants are one and four. The exact independent-cycle support representation couples all true induced-domain free laws and gives the new finite sign mathfrak R<=0.

The general-graph signed remainder is exactly the connected-activity-weighted deletion excess of the seed-cloud mean. Its positive-bracket sum is an explicit sufficient budget, still **OPEN** in general. This finite result does not supply the missing actual cubic graph-class comparison, a chi_R² conditional variance bound, or the coarse mean-square budget. The full original scaling/conformal target, native event and collision-amplitude problem remain **OPEN**; delta_R=D_R/(2V_R²) is retained. Later LQ/JW quantile applications are separate from this finite variance proof.

## Forty-seventh batch: finite current-trace reduction and passive-decoration positivity

The [TR theorem](../work/two-terminal-current-trace-and-clearing.md) eliminates any finite zero-source/zero-query two-terminal decoration by its exact effective edge, preserving colored outside integer records, the total-positive component trace, all reachable fresh-complement kernels and complete finite clearing histories. It preserves the corresponding V, Gamma, Psi and B.

For uniform active spokes and zero hub source/query weights, the theorem extends unit3.3.3's KH positive-coefficient result to an arbitrary finite extra hub edge or passive two-terminal network. The new proof retains the e^{-2L} partition factor and sinh^2L empty-leaf activity, then applies the existing formal certificate in its valid independent-variable domain. It proves B_f>=sum_i f_i^6 in this finite family without a new numerical execution.

On all finite ferromagnetic graphs, possibly negative sixth-degree B coefficients must contain an exponent-one label; types6,42,33,222 are nonnegative. Deterministic interaction components give exact B additivity. Passive leaves in a two-hub graph can be reduced, but neither nonuniform active-spoke signs nor positive-hub signs follow; the36 additional hub-weight types remain uncomputed.

The [complete review](../work/review-two-terminal-current-trace-and-clearing.md) checks all formulas and the actual canonical binding. General B sign, critical negative-part/mass budgets, native individual-color odd connectivity, positive Binder amplitude and the full conformal-limit goal remain OPEN.

## Forty-sixth batch: a conditional fluctuation gate and actual cost moments

The [RC theorem](../work/residual-covariance-and-cost-fluctuations.md) proves mathfrak R=Var(A_*)+2Cov(A_*,M-A_*)-E sum m_i^2 on each fixed residual double-vacuum graph and deterministic seed set. Its comparisons mathfrak R^+<=2Var(A_*)+2Lambda EM and Var(A_*)<=2mathfrak R^++10Lambda EM identify the averaged positive remainder budget with the remaining-current conditional variance budget.

The critical statement keeps the actual joint alpha,T law and uses the published Schwartz-source mean/spectral estimates at all sufficiently large real R. It does not control the additional square of E[M|alpha] across coarse stopping records. Both required budgets remain OPEN.

The separate new fixed-R result gives sup_n E exp(A_{*,n}/(4W_R))<=e^{1/2} and E_n A_{*,n}^p -> E A_*^p for every fixed finite p>0. Thus the outer-volume passage of these auxiliary cost moments is complete. The boundary exponential itself is only bounded by Fatou, and no estimate uniform at the scale chi_R follows.

The [complete review](../work/review-residual-covariance-and-cost-fluctuations.md) reconstructs the revised main, actual conditional moment passage and precise canonical binding. Original delta_R, native/amplitude gaps, pure-power normalization and full non-Gaussian conformal covariance remain unresolved.

## Forty-fifth batch: exact finite B calibration, with no sign upgrade

The [BA theorem/calibration](../work/averaged-vacuum-loss-calibration.md) reconstructs original double-vacuum connected activities and the exact nested fresh-complement evaluation of Gamma, Psi and B. In its six prescribed graph/coupling choices (K5 and cube8 at t=1/5,1/2,4/5), the twelve main nonnegative-source B values are positive. The four-source controls match the retained TS/FS results.

A separately added and independently reviewed Section 7 proves that the single K5, t=1/5 coefficient [f_0^2 f_1 f_2 f_3 f_4]B is exactly 233469667960/27348692907>0. It follows from a sixfold finite difference, with the repeated slot supplying the factor 2!, not an approximate derivative. The sixty-four labelled terms merge into forty-eight source vectors.

The complete [review](../work/review-averaged-vacuum-loss-calibration.md) includes all formulas, both unchanged drivers, full outputs, exact once-only replays and the genuine later mathematical addendum. No enlarged fixture family is run here.

General B>=0, arbitrary-domain Gamma/Psi monotonicity, the actual critical negative-part budget and the two batch44 nonnegative mass budgets remain OPEN. Fixed finite evidence supplies no uniform Binder amplitude, native-component lower bound, pure-power exponent or conformal covariance.

## Forty-fourth batch: the two remaining nonnegative mass budgets

For each fixed nonzero nonnegative Schwartz self-source, the [SMV theorem](../work/seed-mean-variance-and-cloud-covariance.md) now proves
\[
 {\cal M}_R+{\cal C}_R
 \le E_{\widehat Q_R}M_R^2
 \le{\cal M}_R+{\cal C}_R+C_f\chi_R^2,\qquad
 0\le{\cal J}_R-{\cal M}_R\le C_f'\chi_R^2.
\]
Here mathcal M is the squared mean conditioned on the original stopping record alpha, mathcal J conditions additionally on its independent seeds, and mathcal C is the mean positive part of Var(M|alpha,T) minus the SAME-RESIDUAL-COMPONENT square term. Both mathcal M and mathcal C budgets remain open; the theorem controls the separate variance caused by optional seeds. The actual original law, repeated marks, all-real scale range and delta_R are retained.

The [HM finite theorem](../work/vacuum-multihit-deletion.md) proves only root/target-incident coupling monotonicity and deletion of deterministic seed vertices, with their isolated mass. Complete sampled-component deletion, arbitrary interior-edge monotonicity and the weighted covariance gate are unproved. Its exact K4 code calibrates covered cases.

The [AB intake](../input/batch44-intake-adaptive-bubble.md) checks unit 3.3.3's new critical rare path: a supported event makes the adaptive cost at least cR^3, so no uniform deterministic Cchi_R bound holds. Its probability may be very small. The desired averaged second moment remains open, as do the native/amplitude and full field-limit obligations.

The [source index](../input/batch44-source-index.json) records complete reviews, explicit author/reviewer roles, exact finite outputs, the actual residual partition and bounded reading depths. A further cost-variance bridge and separate B calibration are pending research beyond this batch, not hidden premises.

## Forty-third batch: all-real Schwartz self-source means and criteria

The [SX theorem](../work/schwartz-self-source-mass-budget.md) proves, for every fixed nonzero nonnegative Schwartz self-source in the original critical state,
\[
 E M_{f,R}\asymp_f E O_{f,R}\asymp_f\chi_R,\qquad
 E(M_{f,R}-121O_{f,R})_+^2
 \le C_f\{\chi_R/R+(1+\log R)^2\}.
\]
All sufficiently large real R are allowed. For each fixed finite p>=1 the more precise discrepancy is at most C_f,p[1+log R+R^(1-3/p)chi_R^(1/p)]=o(chi_R). The compact-support restriction is removed by actual l1 endpoint/bubble passages and exact positive-core integer covering, not by replacing the source experiment.

The same law now has the predictable cost with E mathcal A_R=E M_f,R and E(M_f,R-mathcal A_R)^2<=C_fchi_R^2. True mass, total-odd mass, predictable cost and the precise finite-box negative part give equivalent second-moment budgets. None has been proved uniformly bounded. Their first-moment subcase is proved where stated.

The [3.3.3 intake](../input/batch43-intake-summable-current-deletion.md) additionally identifies the finite-box negative part with an actual infinite critical function at each fixed R; no uniform upper bound follows. The [3.3.4 intake](../input/batch43-intake-gaussian-strength-native.md) preserves the exact selected-scale, observation and pre-reserve hypotheses. Full Gaussian f is an SX case, so its current-mass results can be used on that same SQ list without creating a second sequence. The peer observation theorems keep their own conditions.

The complete [review](../work/review-schwartz-self-source-mass-budget.md) and [source index](../input/batch43-source-index.json) distinguish new proofs, bounded source intakes and historical freeze statuses. The earlier [Forum post](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6053370554) has an actual whole-body readback record. The original delta_R, native/amplitude gap and full non-Gaussian conformal-limit problem remain open.

## Forty-second batch: calibrated cost, still-open fluctuations

[CO](../work/stopping-core-overcount.md) proves that the actual stopping-record seed sum can severely overcount on a sequence of finite complete graphs: its averaged square grows at least quadratically in n while the true two-site mass is at most 2. Degree and couplings vary with n. This is an obstruction to a general reversal of CK's sufficient cost inequality, not a fixed-critical-cubic counterexample.

[VC](../work/predictable-vacuum-seed-cost.md) replaces that redundant sum by the sequential conditional expectation of each newly discovered residual component. For the actual compact self-source critical law it proves
\[
 {\mathbb E}\mathcal A_R={\mathbb E}M_{f_R}\asymp\chi_R,\qquad
 {\mathbb E}(M_{f_R}-\mathcal A_R)^2\le C_f\chi_R^2 .
\]
Its relative exponential upper tail and fixed-scale construction are also proved. The cost is a function of the stopping record and subsequent residual component exploration; it is not alpha-measurable alone. Complete-record TV, first-moment UI and nonnegative Fatou are used in their stated order.

There are now four equivalent compact self-source second-moment formulations: true mass, total-odd mass, this predictable cost, and the previously defined SB finite-box negative-part budget. The equivalences use the respective proved WQ/SB/VC inputs. Every one of the critical uniform budgets remains OPEN. CK's older alpha-only seed-square estimate is sufficient and can be stronger, as CO demonstrates in its general finite setting.

The complete [CO review](../work/review-stopping-core-overcount.md), [VC review](../work/review-predictable-vacuum-seed-cost.md) and [source index](../input/batch42-source-index.json) separate new proof roles, retained sources and actual publication history. The original delta_R is retained. No conditional lower quantile, native reserve event, positive continuum fourth-cumulant witness or full conformal scaling limit has been established by this batch.

## Forty-first batch: mixed Schwartz current-mass criteria

The [MQ theorem](../work/mixed-schwartz-odd-moment-comparison.md) allows arbitrary fixed nonzero nonnegative Schwartz f_1,...,f_4 and a separate nonnegative Schwartz observer g, preserving the original paired sources and delta_R=D_R/(2V_12,R V_34,R). For every fixed finite p>=1 it proves
\[
 \|(M_{g,R}-121O_{g,R})_+\|_p\le C_{\boldsymbol f,g,p}R=o(\chi_R).
\]
Together with O_g,R<=M_g,R, full-mass and total-odd susceptibility-scale moment boundedness are equivalent under this same conditional law. These are criteria, not a proof of general boundedness. In particular no mixed-source mean theorem is silently inferred from the earlier compact self-source WX result.

The new original-current tree subfamily gives a uniform-outer-box D_H,R>=c exp(-C R), sufficient to absorb the auxiliary reciprocal joining probability logarithmically at cost O(R). Global full-path Hessian cancellation gives a separate deterministic l1 error O(R). Noncompact endpoints are handled by fixed-R l1 truncation and countable complete-record TV; only then does real R grow.

The [review](../work/review-mixed-schwartz-odd-moment-comparison.md) and [source index](../input/batch41-source-index.json) preserve source depth and actual canonical binding. Neither the exponentially small floor nor the discrepancy tail yields a positive scale-uniform delta_R, a native capacity statement or a non-Gaussian continuum witness. CK's averaged seed potential remains OPEN. No spin-field Schwartz mixed-moment convergence or other original obligation is established by this current-mass result.

## Fortieth batch: an exact same-source core kernel and an open cost average

The [CK theorem](../work/same-source-stopping-core-cloud.md) extends the charge-stopping construction to the original repeated-mark same-source collision law. For every complete record alpha it gives a fresh-vacuum total-current representation on the edge-deleted graph with independent optional seeds, and proves for every nonnegative observer g
\[
 E[M_g(K)^2\mid\alpha]\le
       \overline S_g(\alpha)^2+3\Lambda_g(\alpha)\overline S_g(\alpha).
\]
At criticality, fixed-R category-record convergence transfers this inequality atomwise, and Lambda_fR<=C_f chi_R uniformly in alpha. Therefore E_alpha Sbar_fR^2<=C_f chi_R^2 would be sufficient for the missing conditional second moment.

That averaged upper bound is **not proved**. The conditional union mass is bounded above by the seed potential, not conversely; many seeds can hit the same residual component. This is a sufficient target, whereas WQ's actual full-mass/total-odd comparison and SB's negative-part budget remain equivalent criteria in their stated same-source law.

The [new query-response intake](../work/intake-stopping-query-response.md) does not remove this obstruction. A finite cooling derivative has the form E(partial_u Sbar^2)-Cov(Sbar^2,S_N); the first term has the favorable sign at a fixed record, while the change in record weights leaves a covariance of unknown sign. The bounded fixed-window Fisher estimate would require another higher cost moment.

The [complete review](../work/review-same-source-stopping-core-cloud.md) and [source index](../input/batch40-source-index.json) preserve precise law and source boundaries. A hypothetical conditional quantile would still carry delta_R on returning to the original unconditioned law. All original field-normalization, non-Gaussianity and conformal obligations in the table remain open.

## Thirty-ninth batch: total-odd and full-mass moment criteria

For the original critical collision-conditioned law with fixed nonzero nonnegative smooth compactly supported f, the [WQ theorem](../work/self-source-odd-moment-reduction.md) proves
\[
 E_{\widehat Q_R}(M_R-121O_R)_+^2
 \le C_f[\chi_R/R+(1+\log R)^2],
 \qquad
 \|M_R\|_p\le121\|O_R\|_p+C_{f,p}(R+1+\log R)
\]
for each fixed finite p>=1 and all sufficiently large real R, with O_R<=M_R. Since chi_R>=cR^{4/3}, both comparison errors are negligible at their stated susceptibility scales.

The full six-direction path kernel is invariant under reflection, so its first Taylor term cancels. The all-fixed-p comparison then follows from a deterministic summed Hessian error and the original exploration exponential; the sharper quadratic rate additionally uses the proved same-law exponential-observer first moment.

For each fixed p, full-mass and total-odd moment boundedness are equivalent. At p=2 the old SB finite-box negative-part criterion is equivalent as well. These are exact remaining targets, not newly established upper bounds. The p=1 budgets were already bounded by WX; p>1 remains open. A structural polynomial-probability comparison supplies no positive lower quantile without an additional input.

The [review](../work/review-self-source-odd-moment-reduction.md) and [source index](../input/batch39-source-index.json) distinguish the substantively revised proof from the initial weaker estimate and preserve actual reading scope. The original unconditioned joining factor delta_R, native energy/capacity, positive non-Gaussian witness, pure-power full convergence and Möbius hierarchy remain unresolved.

## Thirty-eighth batch: a finite process and the unchanged moment gate

For a nonzero nonnegative source f, the [DS theorem](../work/deletion-semigroup-marked-laplace.md) constructs the original finite double-vacuum deletion Markov process and proves
\[
 P_t^fD(H)=D(H)E_{\widehat Q_f}e^{-tM_f(K)},\qquad
 (-L_f)^kD(H)=D(H)E_{\widehat Q_f}M_f(K)^k.
\]
This is an exact representation in the original collision-conditioned law. The process retains the true remainder current law even when conditioned on its full observed deletion history.

The representation does not upper-bound the second moment. In particular the common-domain product F_z q_z keeps a remaining partition factor, and -L_f is not an order-preserving operator. Neither complete monotonicity nor the separate first-moment bound closes the previously stated critical negative-part budget.

WX's matching conditional total-odd means remain available at every large real scale. A new smooth-weight comparison is being reviewed separately; it is not a DS premise. The original native-energy, positive Binder amplitude and complete conformal-limit obligations remain open.

## Thirty-seventh batch: the total-odd mean has no logarithmic loss

Research update: 2026-10-08 UTC. The [WX theorem](../work/self-source-weighted-odd-exploration.md) proves, under the original same-profile four-source collision-conditioned law,
\[
 E_{\widehat Q_R}O_R\asymp_f\chi_R,\qquad
 E_{\widehat Q_R}|\mathcal B_K\cap U_R|\asymp_f\chi_R
\]
at every sufficiently large real scale R. The set \(\mathcal B_K\) consists of vertices in K incident to odd edges of the total current, and O_R counts their profile weight. U_R is the fixed radius-2rR positive-core cube defined in the proof.

The new structural estimate is
\[
 \widehat Q_R(|K\cap\Omega_R|>121|\mathcal B_K\cap U_R|+
                 C_{f,s}\log R)\le R^{-s}.
\]
It comes from a weighted exploration exponential, with the exact auxiliary joining cost paid through its logarithm. The original delta_R=D_R/(2V_R^2) remains in every unconditioned consequence.

The result strengthens SO's mean lower bound chi_R/log R to chi_R. It leaves the need for a positive lower mass quantile or a conditional second moment explicit. In particular the open budget remains
\[
 \sup_{R\ {\rm large}}\limsup_{H\uparrow\mathbb Z^3}
 \frac{\mathfrak B_{f_R,H}^-}{D_{f_R,H}\chi_R^2}<\infty.
\]
The native first-current, energy and Binder gaps are unchanged. No odd-chain or native-capacity claim follows just from total odd occupation. The full original conformal-limit obligations remain open.

## Thirty-sixth batch: averaged positivity through four source locations

Research update: 2026-10-08 UTC. [TS](../work/finite-source-vacuum-loss-positivity.md) and [FS](../work/four-source-vacuum-loss-positivity.md) establish
\[
 \mathfrak B_f(H)\ge
 \begin{cases}
 \sum_w f_w^2\Gamma_w^H(f),&|\operatorname{supp}f|\le3,\\
 (5/8)\sum_w f_w^2\Gamma_w^H(f),&|\operatorname{supp}f|\le4.
 \end{cases}
\]
Both right sides are strictly positive for a nonzero nonnegative source. The ambient finite free zero-field ferromagnet can have arbitrary cycles. Each remainder retains its actual current law and surviving source coefficients.

The three-source representation identifies p_3, an actual double-vacuum connection probability, as the extra quantity beyond pair correlations in the rooted formula. Its exact single-domain bounds do not control its domain increment. The four-source average uses the genuine clearing identity from p_3 to p_4 and the fact that four marks exhaust the source support.

A negative finite B example must have at least five positive source locations, if any exists. This support count is about deterministic nonzero coefficients, not the number of distinct marks in a sampled four-point experiment. It does not apply to a compact smooth critical f_R whose support grows with R.

The general critical B^-/(D chi_R^2) budget remains open. Batch35's conditional total-odd occupation theorem, with its explicit original collision factor, is retained unchanged. Separate weighted-exploration and averaged-loss developments are under investigation and not certified here. The original obligations above remain open.

## Thirty-fifth batch: conditional total-odd mass in the prescribed critical model

Research update: 2026-10-08 UTC. The [SO theorem](../work/self-source-total-odd-occupation.md) proves
\[
 c_f\,\chi_R/\log R
 \le E_{\widehat Q_R}O_f(K)
 \le C_f\chi_R
\]
for every large real R, a fixed nonzero nonnegative compact smooth f, and the original four-self-source collision-conditioned law. O_f counts vertices incident to odd edges of the sum of the two original currents. The corresponding count lower bound holds in a fixed positive-core window.

Its local structural event has failure probability O(R^-8). A deterministic envelope bounds the discarded component occupation by O(R^-5) in expectation. An empty total-odd graph contributes an explicit correction, necessary when physical source occurrences coincide. The finite-to-infinite passage uses complete category records at fixed source before the scale is varied.

The unconditioned estimate still contains D_R/(2V_R^2). The result is a mean estimate and does not establish a positive conditional quantile or second moment. It does not identify total odd vertices with the native first-current component, and it gives no energy/capacity comparison. Thus the original obligations above stay open.

The main quantitative remaining estimate on this route is still
\[
 \sup_{R\ {\rm large}}\limsup_{H\uparrow\mathbb Z^3}
 \frac{\mathfrak B_{f_R,H}^{-}}{D_{f_R,H}\chi_R^2}<\infty,
\]
which the previously proved same-law identities make equivalent, up to a fixed additive budget, to a conditional collision-mass second moment. Separate finite source-support positivity investigations do not yet prove this growing-support critical bound.

## Thirty-fourth batch: an exact comparison and a representation limit

Research update: 2026-10-08 UTC. [BG](../work/bridge-gamma-comparison.md) proves an actual averaged Gamma comparison when arbitrary finite cores are joined by a single original interaction bridge. The exact polynomial has nonnegative coefficients; weighted summation and bridge-forest iteration give the stated comparisons. This extends the elementary tree setting to cores with cycles while preserving the single-bridge hypothesis.

[BL](../work/boundary-law-gamma-obstruction.md) proves that the complete marked boundary spin law does not determine the averaged squared loss. The exact star/triangle pair has identical marked spin probabilities but different rooted and weighted Gamma. Consequently a fixed boundary-spin finite-replica observable cannot universally represent Gamma without additional internal graph information. These are not nested graphs and do not decide the general monotonicity question.

Both complete non-author reviews are final. The expectation of squared loss is now unambiguous in the new definitions, and the exact history of that notation correction is retained. No numerical experiment or critical asymptotic estimate is needed for these finite proofs.

The uniform critical B^- budget from SB remains open, as do a positive original Binder amplitude, fixed-power full-real-mesh field convergence, every required mixed moment and the full conformal/OS conclusion. The collision-conditioned and unconditioned laws remain separate, with the original D/(2V^2) factor retained.

The actual [Forum update](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6051100051) has been posted and fully read back. Research proceeds without awaiting a reply. New even-current information is being checked for the same self-source physical-mark law, including repeated marks; no candidate transfer from that separate work is adopted in this batch.

## Thirty-third batch: a negative record with a positive actual average

Research update: 2026-10-08 UTC. The [PO proof](../work/weighted-partition-sign-obstruction.md) disproves universal recordwise nonnegativity of the **complete** source-weighted partition integrand in SM15. The [PA companion](../work/weighted-partition-average-calibration.md) evaluates the unconditioned original double-vacuum average on that same ten-vertex graph and proves it is positive. Separate complete non-author reviews bind both exact final texts.

This distinguishes three levels. A mixed pair term can be negative, as the earlier SM example showed. PO proves that even the whole weighted integrand can be negative on an actual positive-probability record. PA includes all 832 partition atoms and proves the mean is positive for that instance. None decides the general averaged sign or the homogeneous critical-cubic budget.

The new connected-activity recursion is exact on arbitrary finite free graphs. For the one calibration it agrees with independent parity/support averaging, while direct spin summation checks all induced-domain variances and partition squares. The positive full-to-proper comparison for the weighted Gamma is checked for exactly this graph, source and couplings; it is not extrapolated to all nested domains or individual roots.

The original critical second-moment gate remains
\[
b_R=\limsup_{H\uparrow\mathbb Z^3}
\frac{(\mathfrak B_{f_R,H})^-}{D_{f_R,H}\chi_R^2},
\qquad \sup_{R\ {\rm large}}b_R<\infty .
\]
The actual law, nonnegative compact source, fixed-scale outer limit and original collision denominator are unchanged. The SB inequalities make this equivalent to the conditional mass second moment; it remains unproved. Subsequent positive conditional quantiles would still retain \(D_R/(2V_R^2)\) when transferred to the original unconditioned law.

The native capacity/energy route also remains open. Newly inspected peer reserve certificates specify a useful original-law lower interface and explicitly rare conditional obstructions, without an absolute critical gain. They are scope comparisons, not premises of the finite PO/PA calculations. Positive Binder amplitude, fixed-power normalization, full-mesh uniqueness, all required mixed moments and complete conformal/OS covariance have not been established.

See the [resumption](../input/batch33-resumption.md) and [source index](../input/batch33-source-index.json) for the exact saved baseline, source provenance and the separation from unadopted future manuscripts.

## Thirty-second batch: one remaining vacuum variance-loss budget

Research update: 2026-10-08 UTC. The [SM decomposition](../work/collision-mass-signed-remainder.md) and the [SB clock reduction](../work/collision-mass-vacuum-square-remainder.md), each with a separate complete non-author review, establish the finite original-law comparison
\[
\frac{6\mathfrak B_f^-}{D_f}
\le E_{\widehat Q_f}M_f^2
\le20F_{*,f}^2+\frac{6\mathfrak B_f^-}{D_f}.
\]
SB proves \(0\le\mathfrak C_f\le F_{*,f}^2D_f\) by the independently reconstructed finite clock comparison. This closes the sign of the cross loss without assuming the previously qualified general-order CJN proof.

The unresolved quantity is
\[
b_R=\limsup_{H\uparrow\mathbb Z^3}
\frac{(\mathfrak B_{f_R,H})^-}{D_{f_R,H}\chi_R^2}.
\]
Here \(R\), the compact profile \(f_R\) and all ordered source coefficients are fixed before free outer exhaustion. The actual component law and deterministic \(M_{f_R}\le W_R\) give convergence of its second moment. Therefore
\[
6b_R\le \frac{E_{\widehat Q_R}M_{f_R}^2}{\chi_R^2}
\le20C_f^2+6b_R.
\]
Uniform boundedness of \(b_R\) for large \(R\) is equivalent to the required conditional second-moment estimate, and remains unproved.

The finite forest remainder is nonnegative. The cyclic example has a negative mixed variance-deletion term on an actual positive-probability vacuum record, while the tested fully averaged values are positive. It gives no negative averaged-\(\mathfrak B_f\) counterexample and no critical-lattice counterexample. The seven exact rational calibrations supplement the general derivations.

The newer peer thermal-contact and radius estimates have their stated separated-source, source-excluding or large-radius scopes. They do not supply this self-source upper second moment. The source index records their bounded role and the author's exact reading; they are not premises of the finite SB reduction.

A positive conditional quantile derived from a future \(b_R\) bound would still be multiplied by \(D_R/(2V_R^2)\) in the original unconditioned law. Native critical-energy positivity, positive original Binder amplitude, fixed pure power, full-mesh field uniqueness, all specified moment limits and the full conformal/OS conjunction remain open. See the [resumption](../input/batch32-resumption.md) and [source index](../input/batch32-source-index.json) for saved-state and proof boundaries.

## Thirty-first batch: adaptive native mass cannot concentrate in small covers

Research update: 2026-10-08 UTC. The [NC theorem](../work/native-adaptive-cover-mass.md) and its [complete non-author review](../work/review-native-adaptive-cover-mass.md) prove
\[
E_{\rm native}\mathcal C_{N,k,r}^{\,2}
 \le Ck\,\frac{\chi_{\lfloor rN\rfloor}}{\chi_N},
 \qquad N\ge1,\quad 0\le r\le1.
\]
Here \(\mathcal C_{N,k,r}\) is the maximum Gaussian mass of the original marked odd component, divided by \(\chi_N\), covered by at most deterministic \(k\) sets of diameter at most \(rN\). The sets may be selected from the full native record. The all-real-scale susceptibility-ratio statement uses the credited actual augmented two-visit estimate; on the existing SQ sequence it gives \(Ck(r+N^{-1})^{3/2}\).

Thus \(k_N(r_N+N^{-1})^{3/2}\to0\) implies that the maximum covered native weight tends to zero in \(L^2\) and probability on SQ. At diameter \(O(N^{1/2})\), a fixed positive fraction of \(\chi_N\) has probability \(O(k_NN^{-3/4})\), capped at one. Under the extra two-sided power envelope with \(1<p\le3/2\), the mass-\(N^p\), diameter-\(N^{p/3}\) event has upper bound \(\min\{1,CkN^{3-2p-p^2/3}\}\) over all sufficiently large real scales. Fixed-\(k\) decay from that conditional budget requires \(p>3(\sqrt2-1)\).

These estimates add a probability upper bound to the previously published SE geometric calibration. They do not assert that actual native samples realize those clumps, and do not supply a probability lower bound for total native mass at susceptibility scale. The critical \(3/2\)-energy bound still has an endpoint logarithm under the available pair budget. No positive native-capacity event, original Binder amplitude, fixed pure-power limit or complete conformal/OS field has been proved.

The [resumption](../input/batch31-resumption.md) and [source index](../input/batch31-source-index.json) distinguish the current published baseline, exact mathematical pins and complete independent NC review. Uncommitted batch30 material remains [deferred](../input/batch31-deferred-batch30.json), with known recovery identities and no assumption that old unsaved work is present remotely. The next collision second-moment route is being reviewed separately and is not adopted by this status update.

## Twenty-ninth batch: actual collision branches and native geometric obstruction

The prior research commit **7a89aed09edef496e26dbd331c6c40e4c0036704** and handoff **b9d27e43ef76af11e94510a562fdfc328906085d** are completely read back. All **573** own files matched that actual starting main before new edits. The [resumption](../input/batch29-resumption.md), [source index](../input/batch29-source-index.json) and two separate complete non-author reviews describe this batch's exact scope.

### 1. Conditional occupied branches under the original four-mark law

The [CPB proof](../work/collision-conditioned-branch-mass.md) fixes a nonzero nonnegative compact smooth profile f. Its ordered mark density is \(f_R(a)f_R(b)f_R(c)f_R(d)G_n(a,b)G_n(c,d)/V_{n,R}^2\), with the two original source boundaries \(a\triangle b\) and \(c\triangle d\). The complete root union component K retains every attached occupied edge and all repeated physical marks. For the actual event \(E_4=\{a,b,c,d\subseteq K\}\),
\[
\delta_{n,R}=Q_{n,R}(E_4)=D_{n,R}/(2V_{n,R}^2),\qquad
\delta_{n,R}\ge\sum_x f_R(x)^4/V_{n,R}^2\ge c_fR^{-7}.
\tag{B29.1}
\]
The latter is only a logarithmic budget, not a scale-uniform Binder bound. Its uniform finite-box upper variance uses the original critical spin state and infrared estimate.

Let \(M_h=\sum_{z\in K}h_z\), and let \(L_h\) restrict the sum to vertices of actual occupied degree at least three. In the finite WB inequality, set \(h_R(z)=\exp(-\|z-Rz_0\|_1/R)\), \(\kappa=(1-e^{-1})\tanh^4\beta_c\), \(\alpha=\kappa/2\). Averaging the unconditioned exponential inequality before conditioning and then applying Jensen gives
\[
E[L_h\mid E_4]\ge
\alpha E[M_h\mid E_4]-\frac\kappa8E[\mathsf D_{H,h}+\mathsf G_{H,h}\mid E_4]
-\frac{5\kappa}{4}-\log(1/\delta_{n,R}).
\tag{B29.2}
\]
No conditioned padding product law is asserted. Neighboring observer values differ by a relative \(O(R^{-1})\), so \(\mathsf G_{H,h}\le6(e^{1/R}-1)M_h\). The missing-degree term tends to zero deterministically in the outer box at fixed R. The complete positive-core occupation theorem OC gives \(\liminf_n E[|K\cap\Omega_R|\mid E_4]\ge c_f\chi_R\). Its sharper CL seed, PC positive-source fourth-root comparison and MS scalar estimates were checked in the specified source scopes.

Since h is bounded below on \(\Omega_R\), and the retained non-strict bound is \(\chi_R\ge cR^{4/3}\), the logarithmic loss is negligible. Thus
\[
E_{\widehat Q_R}L_{h_R}\ge c_f\chi_R,
\qquad
\frac{E_{\widehat Q_R}L_{h_R}}{\mathcal B_{AR}}
\ge c_{f,A}\sqrt{\chi_R}\longrightarrow\infty.
\tag{B29.3}
\]
The bubble bound follows by splitting at a radius M in the infrared estimate: \(\mathcal B_{AR}\le C_A(M+\chi_R/M)\), then \(M\asymp\sqrt{\chi_R}\). This excludes a uniform ordinary-bubble upper bound for the specified conditional, full-weight occupied statistic.

The actual infinite-current law is explicitly identified. The already credited SV34/NP §7.2 construction uses two bounded finite-source parity tilts and finite count changes to transfer the double-vacuum finite-component screen. For each fixed source tuple, complete finite component/support records form a countable space; local cylinder convergence and total limit mass one give total variation. The finite mark mixture at fixed R and conditioning by the positive limiting \(\delta_R\) preserve this convergence. The observer is bounded by the deterministic summable \(\sum_z h_R(z)\). Therefore the conditional means converge to the actual \(\widehat Q_R\) means before R grows.

The [complete non-author review](../work/review-collision-conditioned-branch-mass.md) binds both source and final proof contents. CPB gives a conditional mean, not a hard-window branch lower bound, susceptibility-scale Palm lower tail, native odd-edge capacity, or positive original amplitude. In particular,
\[
E_{Q_R}[1_{E_4}L_{h_R}]\ge c_f\delta_R\chi_R,
\tag{B29.4}
\]
and multiplication by \(2V_R^2\) retains \(D_R\). The conditioning normalization never supplies its own missing amplitude.

### 2. Signed native prediction can stay small despite native branches

The [SE proof](../work/signed-native-energy-geometric-obstruction.md) considers the optimal linear energy \(\mathcal L_N(S)=F_{N,S}^{\mathsf T}G_S^{-1}F_{N,S}\) for the original full Gaussian source. Every observed set and inverse are finite; optimization coefficients may be signed. Checkerboard conditioning gives uniformly
\[
G_T\succeq\eta I,\qquad \eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\tag{B29.5}
\]
At bounded nonnegative edge couplings the correct conditional mean is \(\tanh(\sum_{y\sim x}J_{xy}\sigma_y)\). This precise canonical correction changes no lower-bound constant. The proof uses no inverse-sign assertion or infinite covariance inverse.

For absolutely summable sources u,v, Hilbert projection and B29.5 imply
\[
\mathcal L_v(T)\le2V_u+2\eta^{-1}\sum_{x\in T}|F_v(x)-F_u(x)|^2.
\tag{B29.6}
\]
The retained MMS and sliding estimates give \(F_R(0)\asymp\chi_R\), \(\sup F_R\le C\chi_R\), \(V_R\asymp R^3\chi_R\). Differentiating the smooth Gaussian source, with even G, yields \(|F_R(x)-F_R(0)|\le C\chi_R|x|^2/R^2\) for \(|x|\le R\). Match u to \(F_N(0)\) using a narrower Gaussian at width R. For \(S\subseteq\Lambda_r\cup P\), \(|P|\le m\), \(1\le r\le R/(4\sqrt3)\), \(R\le N\), this gives
\[
\frac{\mathcal L_N(S)}{V_N}\le
C\frac{\chi_N}{N^3}\left(m+\frac{R^3}{\chi_R}+\frac{r^7}{R^4}\right).
\tag{B29.7}
\]
This is an actual-state deterministic-set bound with no power premise. The auxiliary source is a comparison vector; it never changes the original native current law or endpoint source.

Only the next consequence assumes a two-sided envelope \(G(x)\asymp(1+\|x\|_\infty)^{-p}\), \(1<p\le3/2\). Choose \(r\asymp N^{p/3}\), \(R=N^{1/p}\), and a straight attached path of order N vertices. A connected Eulerian clump can be formed from checkerboard plaquette cycles in successive layers, joining layers by degree-preserving cycle splices. It has order \(r^3\) vertices of degree four; adding the path leaves precisely its two endpoints odd. This is a legal native odd graph of positive weight in each containing finite box, not a typical-record claim. The construction satisfies
\[
|S_N|\asymp N^p,\quad |a_N-b_N|_\infty\asymp N,\quad
\#\{z:\deg_{\rm odd}(z)=4\}\ge cN^p,
\quad
\frac{\mathcal L_N(S_N)}{V_N}\asymp N^{1-p}\to0.
\tag{B29.8}
\]
The upper bound uses \(r^7/R^4\le CN\); the matching lower bound is the nonnegative straight-path trial and the summability of \(\sum_{j\ge1}j^{-p}\). The [independent review](../work/review-signed-native-energy-geometric-obstruction.md) checks all scale inequalities and the graph construction. Any linear predictor based on subsets of this set has no more energy than the complete linear span.

This does not upper-bound full nonlinear posterior prediction or the energy averaged over the actual native sampling law. It refutes only the proposed inference from those deterministic native counts and diameter, under the stated power assumption. A successful energy route needs additional spatial or probabilistic information. Original non-Gaussian amplitude, fixed-power normalization, full-field uniqueness and the specified conformal/OS conjunction remain open.

## Twenty-eighth batch: weighted measure domination and native prediction

The complete batch27 research publication and its action handoff are recorded in the existing receipts. This batch's verified baseline is **561** own files at main **995e3259167d8cbda3e8b6b28ae0d73178d0737a**. See the [resumption record](../input/batch28-resumption.md), [source index](../input/batch28-source-index.json), two complete new proofs and their separate non-author reviews.

### 1. Weighted occupied-branch domination

The [WB theorem](../work/weighted-occupied-branch-domination.md) fixes both current parity fields. The union then consists of forced-open edges and independent double-even padding of probability \(p=\tanh^2\beta\). Explore the complete root component by processing every incident edge once. A nonroot vertex has an already occupied parent edge; if it has at least two fresh edges, their conditional simultaneous success probability is at least \(q=p^2\). The edge count includes closed component-boundary edges. For a deterministic observer \(0\le f\le m\), it gives
\[
T_f\ge\tfrac12M_f-\tfrac18(D_{H,f}+\mathcal G_{H,f})-\tfrac54f_a.
\]
The predictable trials yield, with \(\kappa=(1-e^{-1})q\), \(\alpha=\kappa/2\),
\[
E\exp\!\left\{\frac{\alpha M_f-L_f
-\kappa(D_{H,f}+\mathcal G_{H,f})/8-5\kappa f_a/4}{m}\right\}\le1.
\tag{B28.1}
\]
This finite result holds at every fixed \(\beta>0\); the critical limiting application uses the prescribed free state and retained OL/WC inputs. It does not use the older AI induced-branch activity enumeration.

At fixed real N, complete support records and summable observer tails pass the free outer-volume limit before removal of the endpoint-source cutoff. For \(f=w_Ng(\cdot/N)\), the gradient is bounded by \(C_gN^{-1}M_{w_{2N}}\). The wider Gaussian is only an observer under the unchanged \(Q_N\), and its mean is \(O(\chi_N)\). Hence
\[
\chi_N^{-1}E(\alpha M_f-L_f)_+
\le C_g(N^{-1}+\chi_N^{-1}).
\tag{B28.2}
\]
Using the old WC lower tail gives, for each fixed \(0<\eta<\alpha\),
\[
Q_N\{L_{w_N}<(\alpha-\eta)M_{w_N}\}
\le C_\eta(N^{-1}+\chi_N^{-1})^{1/2}=O_\eta(N^{-1/2}).
\tag{B28.3}
\]

The old OL measures are jointly tight in the topology of finite measures weak against bounded continuous functions. On any one joint subsequential limit, a countable smooth test family and a countable fixed-parameter limit give
\[
\alpha_*\mu\le\ell\le\mu\quad\text{almost surely},
\qquad\alpha_*=\tfrac12\tanh^4\beta_c.
\tag{B28.4}
\]
Thus their null sets and supports agree samplewise, and \(\ell(\mathbb R^3)>0\) almost surely. For a retained \(c_S\le\liminf S_N/\chi_N\),
\[
E e^{-t\ell(\mathbb R^3)}\le(1+\alpha_*c_St)^{-1},\qquad
E[\ell(\mathbb R^3)^{-r}]\le(\alpha_*c_S)^{-r}\Gamma(1-r),\quad0<r<1.
\tag{B28.5}
\]
These are limit-variable statements; every finite N still has a singleton atom and infinite unregularized negative moments. No ratio convergence, optimal branch density, diffuse or unique limit, or fixed-window almost-sure positivity is asserted. The [WB review](../work/review-weighted-occupied-branch-domination.md) also checks WB37: before revealing the base padding in the original two-source GG split, the same finite theorem holds with \(p_0=\tanh^2\beta/2\), with both sides evaluated on the base. It supplies no susceptibility-scale base mass or short-bridge probability.

### 2. Original-native prediction energy

The credited HP hitting matrix obeys \(0\preceq H(T)\preceq G\) and has the full G rows on the deterministic observed set T. The [NP proof](../work/native-prediction-hit-kernel.md) takes its finite Schur complement. For nonnegative source v,
\[
\mathcal L_v(T):=F_T^{\mathsf T}G_T^{-1}F_T
\le\mathcal P_v(T):=\operatorname{Var}_{\mu}(E_\mu[M_v\mid\sigma_T])
\le v^{\mathsf T}H(T)v\le V_v.
\tag{B28.6}
\]
The middle upper bound uses HP's entrywise nonnegative remainder and nonnegative v; it is not a general matrix ordering between H and the nonlinear predictor matrix. Signed auxiliary coefficients are allowed in the variational formula for \(\mathcal L\).

Sample the original native set S under \(Q_w\), separately from the original spin experiment. The independent full-domain augmented hit probability is \(E\mathcal H_v(S)/V_v\). Using the credited unit-2 comparison gives
\[
\mathfrak L_{w,v}:=E\mathcal L_v(S)/V_v
\le\mathfrak P_{w,v}:=E\mathcal P_v(S)/V_v
\le\theta^{\rm na}_{w,v}\le2\delta_{w,v}-\delta_{w,v}^2.
\tag{B28.7}
\]
For equal sources,
\[
B_w=2\delta_{w,w}\ge2(1-\sqrt{1-\mathfrak P_{w,w}})
\ge\mathfrak P_{w,w}\ge\mathfrak L_{w,w}.
\tag{B28.8}
\]
The full nonnegative summable-source passage uses finite-alphabet parity/support records, the retained fixed-source SV34 localization, bounded finite-set prediction energies and endpoint-mixture total variation. No infinite inverse or source-uniform arm estimate is needed. A positive limiting mean or fixed positive-probability quantile of the normalized native prediction energy remains unproved.

### 3. The exact two-observation remainder and gluing

For distinct z,x with \(g=G_{zx}<1\), every spin-flip-odd function of the two observed spins is linear. The resulting exact two-visit upper kernel is
\[
\mathscr B_{ab}(z,x)=
\frac{g(G_{az}G_{bx}+G_{ax}G_{bz})
-g^2(G_{az}G_{bz}+G_{ax}G_{bx})}{1-g^2}.
\tag{B28.9}
\]
The actual mass is \(\mathcal K_{ab}=\mathscr B_{ab}-S_{ab}(\{z,x\})\), with an entrywise nonnegative remainder which is also positive semidefinite for this particular observed set. Neither \(\mathcal K\) nor \(\mathscr B\) is claimed positive semidefinite. The exact difference from GL's one-sided kernel is
\[
L^z_{ab}-\mathscr B_{ab}
=\frac{g^2}{1-g^2}(G_{ax}-gG_{az})(G_{bx}-gG_{bz})\ge0.
\tag{B28.10}
\]
For repeated hubs use the singleton value directly. Source labels may coincide; zero-correlation pairs retain their unnormalized meanings.

Replacing the two source-path factors by \(\mathscr B\) improves each term of the capped six-assignment gluing cost \(\mathcal C^{\rm pred}\). The resulting exact-law bound is
\[
2T_{zw}\le g^2Q_C+g\partial_{J_{zw}}Q_C
-(\sum XX-\sum FF)+2\mathcal C^{\rm pred}_{zw}-2D_{zw}.
\tag{B28.11}
\]
The complete response, actual disconnected partition and nonnegative subtraction remain. The [NP review](../work/review-native-prediction-hit-kernel.md) reconstructs both different gluing ratios, the factor two and the finite-to-full-source order. The sharper kernel has no proved macroscopic gain beyond the existing fixed-source summable envelope.

### 4. Certificate boundary and original obligations

The [hub/Schur intake](../input/batch28-hub-schur-intake.md) and [FI12–FI16 review](../work/review-deterministic-pivot-certificate.md) prove a ceiling for a particular family of deterministic weighted-pivot certificates built from the existing product seed and scalar two-hub majorant. At \(a_R=\chi_R/R^3\), the positive quadratic certificate root is at most \(C a_R^2\le CR^{-2}\), uniformly over the allowed fixed nonnegative pivot weights. This is an upper bound on that certificate, not on the actual Binder deficit. Random/adaptive weights, improved seeds and retained cancellations are outside it. The newer [actual self-source conditional budget](../input/batch28-critical-collision-intake.md) is a different result with a different scope and normalization.

The two new proofs strengthen useful interfaces. Occupied branches can still be generated entirely by even padding, leaving the native set unchanged. No normalized native energy lower bound, positive dense accepted response, uniform original Binder amplitude, complete boundary recovery, fixed pure-power amplitude, unique full-mesh spin field or final conformal/OS conjunction is proved. The earlier batch sections are preserved as dated research history.

## Twenty-seventh batch: actual occupied branching and localized source mass

The starting own checkpoint is the published batch26 plus its handoff at **a00addecb1759c7468f0951746131ae2d949f92a**. At actual main **124453281b0ab0f722675717893e5a2ae3d5ed6f**, all 551 own files matched. See the [resumption record](../input/batch27-resumption.md), the two complete proofs and their [non-author review](../work/review-occupied-source-components.md).

### 1. The global occupied-branch estimate

Under the same original ordered source law, write \(b\) for induced branch count and \(\widehat b\) for actual occupied union branch count. The [OA proof](../work/occupied-branch-activity.md) conditions both current parities and then a complete component. The uncertain internal edges have independent Bernoulli parameter \(p=\tanh^2\beta\) before the increasing connectivity condition. With \(\theta=p^3\), two-color star concentration gives
\[
Q\{\widehat b\le\theta b/2\mid K\}\le e^{-\theta b/16}.
\]
The existing constant-rate WC specialization is
\[
E_Qe^{-u|K|}\le\frac{e_w}{e_w+u},
\qquad e_w=\|w\|_2^2/V.
\]
Combining these with the credited AI/BN induced activity bound proves
\[
E_Q[e^{c_{\rm occ}|K|};
\widehat b\le\varepsilon_{\rm occ}|K|]\le C_{\rm occ}e_w,
\quad
\varepsilon_{\rm occ}=\theta\varepsilon/2,\quad
c_{\rm occ}=\min(c_0,\theta\varepsilon/32).
\tag{B27.1}
\]
The finite graphs are induced cubic subgraphs and the common coupling is fixed and positive with \(\tanh\beta\le13/50\). Constants can depend on that coupling. Critical applicability retains the already adopted IP certificate; it is not a new numerical temperature estimate.

Full binary support records and the free-graph screen pass B27.1 at fixed source cutoff; the original endpoint mixture passes in total variation when that cutoff is removed. The actual-limit proof then gives
\[
Q_N\{\widehat b\le\varepsilon_{\rm occ}a\mathsf S_N\}
\le ae^{1-a}+Ce_N,\qquad 0<a\le1,
\]
\[
E_{Q_N}e^{-t\widehat b/(\varepsilon_{\rm occ}\mathsf S_N)}
\le(1+t)^{-1}+Ce_N\min(1,t/\mathsf S_N).
\tag{B27.2}
\]
Here \(\mathsf S_N=V_N/W_N\asymp\chi_N\), \(e_N\asymp\mathsf S_N^{-1}=o(N^{-4/3})\), and all large real N are included. Each confidence tolerance has its own positive fraction; a single positive fraction with probability tending to one is not proved.

The zero-occupied-branch probability and low-occupied-density probability are both comparable to \(e_N\). The singleton forces every unregularized negative moment to be infinite. With the added one, \(0<r<1\) has bounded negative moments, \(r>1\) has order \(\mathsf S_N^{r-1}\), and \(r=1\) has only the stated logarithmic upper bound. The complete occupied count has infinite mean at each fixed N, using the retained critical bubble divergence. That does not decide scale-dependent upper-tail tightness.

### 2. Local observation and the old two-visit input

The [OL proof](../work/occupied-branch-local-mass.md) distinguishes the deterministic observer f from the source w in Q:
\[
E_QM_f^2\le\frac2V\langle fF,G(fF)\rangle,\qquad
\theta^kE_QM_f^k\le E_QL_f^k\le E_QM_f^k.
\tag{B27.3}
\]
The second comparison requires three available incident edges at each observing vertex in a finite graph; the infinite cubic lattice satisfies it. The first inequality is a contraction of the previously proved ADC augmented two-visit bound, including repeated labels. No higher-visit upper bound is inferred.

For the full Gaussian source, \(E M_{w_N}^2\le2\lambda_N^2\le C\chi_N^2\), where \(\lambda_N=\sup F_N=F_N(0)\). If \(D_N(u,r)=\{z:|z/N-u|_\infty\le r\}\), \(0<r\le1/4\) and \(rN\ge2\), then
\[
Q_N\{L_{w_N1_{D_N(u,r)}}\ge c_u r^3\chi_N\}
\ge c_u r^3\frac{\chi_N}{\chi_{\lfloor2rN\rfloor}}
\ge c_u r^3.
\tag{B27.4}
\]
The normalizer remains V_N and the endpoints still use full w_N. This yields positive probability in each prescribed fixed macroscopic cube. It is not a local high-confidence lower-tail theorem.

The Gaussian-weighted component and occupied-branch measures, divided by \(\chi_N\) and viewed at z/N, have jointly tight laws, bounded total-mass second moments and uniform Gaussian spatial tails. Every subsequential limit along real widths N→∞ satisfies the proved Gaussian intensity inequalities. The component limit has positive total mass almost surely by WC; the occupied-branch limit is not proved almost surely nonzero or diffuse. None of these auxiliary measure limits identifies the original spin field.

### 3. The accepted remainder and original target

OA23–OA29 explicitly sum complete internal records. For the actual accepted subprobability, both record marginals are at most Q. Thus the independent low-branch event, accepted mass and accepted logarithmic interaction contribution are \(O(e_N)\) in the prescribed finite-source/outer-box order. Root-density and heat-comparison factors remain; the unweighted two-step deletion probability still has the extra original \(\delta_N\).

The uncontrolled pair remainder can therefore be restricted to actual occupied-dense records. Its net response is still unproved. Even-edge opening can generate all the new branches without changing the first current's native odd component. Native capacity, a uniform original Binder lower bound, full-boundary posterior energy, fixed pure power, a unique full-mesh field and the final conformal/OS properties retain their open status in the table above.

## Twenty-sixth batch: susceptibility-scale branch counts in the actual component law

The fully verified starting publication is **0114906b853b3c24112d5ec7b465352d0a11ee36**; its [receipt](batch25-publication.json) records 16 changed paths, all complete content readbacks and the actual concurrent parent. The [new resumption record](../input/batch26-resumption.md) starts from 540 matching own files and separates mathematical source adoption from later source orientation.

### 1. Same source law, all real Gaussian widths

The [BN proof](../work/source-component-branch-count.md), independently reconstructed in [the complete non-author review](../work/review-source-component-branch-count.md), uses
\[
\mathsf S=\frac{V}{\|w\|_\infty W},\qquad
e_w=\frac{\|w\|_2^2}{V},\qquad e_w\mathsf S\le1.
\]
For arbitrary nonzero nonnegative w on any finite simple graph of maximum degree six with common \(0<\tanh\beta\le13/50\), the credited AI2 exponential low-induced-branch budget and own WC9 yield
\[
Q_w\{b(K)\le\varepsilon a\mathsf S\}
\le a e^{1-a}+Ce_w,\qquad0<a\le1,
\tag{B26.1}
\]
\[
E_{Q_w}e^{-t b(K)/(\varepsilon\mathsf S)}
\le\frac1{1+t}+Ce_w\min\{1,t/\mathsf S\}.
\tag{B26.2}
\]
The two input laws have the same ordered source endpoints, original variance and full attached vacuum. There is no likelihood change. b(K) counts induced graph vertices of degree at least three, not the degree of occupied edges or a native-current capacity.

At fixed N, the free-graph screen first gives tightness of complete finite vertex sets for a fixed source cutoff. Finite-set atom convergence then gives total variation. Removing the source cutoff uses the same infinite-state finite-pair current kernel and the exact endpoint-mixture total variation \(1-V_{N,L}/V_N\). Bounded truncations pass the exponential budget; the actual-limit proof is then repeated. No moving integer threshold, unbounded moment or adaptive history is passed solely through local current convergence.

For the full original Gaussian source, \(\mathsf S_N=V_N/W_N\asymp\chi_N\), \(e_N=o(N^{-4/3})\), and \(e_N\mathsf S_N\to2^{-3/2}\). Thus B26.1–B26.2 hold at all sufficiently large real N. More precisely, for every \(\eta>0\) one can choose \(c_\eta>0\) so that \(\liminf_NQ_N\{b(K)\ge c_\eta\mathsf S_N\}\ge1-\eta\). A single fixed fraction with probability tending to one is not asserted.

### 2. Singleton mass, regularized moments and infinite mean

The exact singleton current partition ratio gives
\[
c/\mathsf S_N\le Q_N\{b(K)=0\}\le C/\mathsf S_N.
\tag{B26.3}
\]
The same order bounds the entire low-induced-branch-density event. Consequently unregularized negative moments are infinite, whereas
\[
\sup_NE_{Q_N}\left(\frac{\mathsf S_N}{1+b(K)}\right)^r<\infty
\quad(0<r<1),
\]
\[
E_{Q_N}\left(\frac{\mathsf S_N}{1+b(K)}\right)^r
\asymp_r\mathsf S_N^{r-1}\quad(r>1).
\tag{B26.4}
\]
For the normalization with \(\varepsilon\mathsf S_N\), the fractional moment has limiting upper bound \(\Gamma(1-r)\). At \(r=1\) this proof gives only a positive constant lower bound and an \(O(\log(2+\mathsf S_N))\) upper bound. Its boundedness or divergence remains open. A sharper logarithmic lower bound is \(E\log(1+b)\ge\log(\varepsilon\mathsf S_N)-\gamma_{\rm E}-Ce_N\), with extended expectation allowed.

A fresh primary check of Duminil-Copin–Panis Theorem 1.8 confirms critical bubble divergence for this exact state without any Gaussianization hypothesis. The original occupation identity then gives
\[
E_{Q_N}|K|=V_N^{-1}\sum_zF_N(z)^2=\infty.
\]
The low-density part has finite mean by AI2, so \(E_{Q_N}b(K)=\infty\) at every fixed real \(N\ge1\). These are almost surely finite random variables with infinite means. Source-weighted mass still has the previous susceptibility-comparable finite mean; the two statements concern different observables. Infinite means do not by themselves decide tightness of the normalized unweighted counts.

### 3. Peer separation and physical-response boundaries

The complete [BC intake](../input/batch26-fourth-separation-intake.md) adopts the finite PSD block contraction and its record-scale consequence. For \(0<\gamma<59/12\), the record set has lower logarithmic density at least \((59/12-\gamma)/(9-\gamma)\), and its normalized endpoint collision probability is \(O_\gamma(a^{\gamma/3})\). A selected nonzero positive tempered fourth kernel charges no pair-collision diagonal and gives a separated smooth witness after division by \(B_N\). This strengthens the old off-full-diagonal statement, while leaving scalar positivity and compatibility with an arbitrary preselected Gaussianizing branch unproved.

The [3.3.5 intake](../input/batch26-335-intake.md) adopts AI at its full finite-graph/source scope and records the separate fourth bond-contact response difference under its explicit EM input. The latter is not a positive magnetization fourth cumulant. The low-class accepted J error improves to \(o(N^{-4/3})\) only with AI's root-density and fixed-heat comparison factors retained. Its unweighted deletion inequality still contains \(\delta_N\).

A later complete reading of 3.3.1's ordinary-fold connector main text, at c3f7add0236531688e29a4e6b82e1539f11e8cf4, records another sufficient original-response route. Its positive normalized collective certificate remains a premise; the underlying allocation/FK chain was not newly audited in this bounded reading. Its law is not the one-component Q law. The [source record](../input/batch26-resumption.md) keeps this scope distinct.

The new count theorem does not locate native contacts or control the dense-pair compensation. No positive dense interaction bracket, original Binder lower limit, full-boundary posterior recovery, fixed-power amplitude, determining full-field limit, signed GS12 estimate or complete Möbius/OS conjunction has been proved.

## Twenty-fifth batch: conditional posterior continuity and the remaining boundary information

Batch24 is now verified at **1a3d3e4fae42f2d101a6b576231a76204ea5b7a9**. Its [receipt](batch24-publication.json) records15 complete changed-file readbacks and preservation of nine concurrent commits. The [Forum reply receipt](forum-batch24-publication.json) records the one contextual post under issue11; no reply is awaited.

The new [CP1–CP17 proof](../work/conditional-boundary-projection-continuity.md), independently reconstructed in [the root review](../work/review-conditional-boundary-projection-continuity.md), gives

\[
\inf_{h\in C_b}\limsup_n
\|E[f(A_n)\mid\mathcal F_n]-h(Z_n)\|_2^2
=\limsup_n\|E[f(A_n)\mid\mathcal F_n]\|_2^2
-\|E[f(A)\mid Z]\|_2^2\ge0.
\]

This assumes joint weak convergence and measurability of the declared coordinates in the conditioning record. The missing upper energy inequality makes the excess zero. On a determining class for one side it suffices to transfer finite conditional independence. It is not asserted necessary for conditional independence itself.

Posterior energy is continuous for fixed finite coordinates with fixed nonzero independent Gaussian noise. Removing that noise and increasing dimension requires the explicit uniform residual condition CP14, equivalent to the energy criterion under the stated construction. Neither BL nor PS proves this residual for the complete microscopic separating boundary.

BL's actual conditional-law preservation controls only the sparse-to-pruned term in a three-term exact orthogonal decomposition. The full boundary-to-sparse term and retained-record-to-finite-noisy-coordinate term remain unproved. PS's actual positive-target score yields

\[
\|M_B-E[X\mid T_u+\epsilon\eta]\|_2^2
\le\alpha^2\operatorname{Var}(X)/(1+\alpha)+\epsilon^2.
\]

At fixed \(\alpha\) the first term persists; when \(\alpha\to0\), the total target posterior energy is at most \(\alpha\operatorname{Var}(X)\). The sine Gaussian diagnostic has a precise positive missing energy even when the original and retained records coincide. It is an abstract comparison, not an Ising counterexample.

The [latest intake](../input/batch25-latest-posterior-intake.md) credits the compatible actual full-bulk CG/PS sandwich and the additional independent CG/RT audit. No new original positive Binder amplitude follows. The native count entropy, physical response and averaged partition-compensation interfaces keep their source-law and selected-scale boundaries. Fixed power, all-real-mesh uniqueness, GS12, full OS and special conformal covariance remain open.

## Twenty-fourth batch: exact full-strength variance and current amplitude boundary

The starting publication is **41f8ddf40f30c53f0d0038459e74b143c112a009**, with **519** exact own files; see the [source record](../input/batch24-resumption.md), [root reconstruction](../work/review-twenty-fourth-batch-root.md), [source index](../input/batch24-source-index.json) and [preceding receipt](batch23-publication.json).

### 1. One common real-scale threshold for every small strength

For the exact same original Gaussian source, independent rational mask, complete original linear projection and good-event cubic correction of CG, the [CM theorem](../work/complete-mask-relative-calibration.md) proves
\[
\left|\frac{S_{N,\alpha}}{6r_N^{-3}\alpha^{-3}}-1\right|
\le C(\alpha+N^{-1/2}),\qquad N\ge N_0,\quad0<\alpha\le\alpha_0.
\tag{B24.1}
\]
The leading upper coefficient comes from the four orthogonal mask components, whose second moments are bounded by \(15,27\beta_{\rm mask},18\beta_{\rm mask}^2,6\beta_{\rm mask}^3\), with \(\beta_{\rm mask}=(\alpha r_N)^{-1}\). Positive identical triples give the pre-projection lower bound. The full linear projection cost is at most
\[
C\{(\alpha+\gamma_N)^2+N^{-2}(1+\gamma_N/\alpha)\}
\]
relative to the leading variance. This closes the range \(\alpha\ge\gamma_N/N\); exactly three selected sites close the complementary range \(m_N\le N^{-1}\). Both use the same \(N_0\).

Combining B24.1 with the already proved exact signal gives
\[
\left|\frac{6r_N^{-3}\alpha^{-3}\mathfrak G_{N,\alpha}}{B_N^2}-1\right|
\le C\{\alpha+N^{-1/4}\log(2+N)\}.
\tag{B24.2}
\]
The original weak Binder rate is used only for the signal divided by \(B_N\). The variance formula is independent of that lower rate. At fixed \(\alpha\) the error retains \(O(\alpha)\); it tends to zero along every \(\alpha_N\to0\). At \(\alpha_N=N^{-1/4}\), it is logarithmically integrable while \(EJ_N\to\infty\) and the largest raw record coefficient tends to zero.

The full-mask finite-scale construction and domination precede all scale limits. The sole review repair specified fixed-law Tonelli versus changing-window dominated convergence; no mathematical formula changed. This is the same particular predictor, with the full original mask-linear baseline. The result supplies no upper bound for the entire cubic optimum or full posterior and no Gaussian-record limit.

### 2. Entropy after the contact-count projection

The [new entropy intake](../input/batch24-late331-intake.md) accepts the finite count-subdensity reduction at e539912cf0114839dc64fb69c521e57ed8b36bd0. With \(q_k=Q_{\rm plane}(M=k)\), \(\mu_k=Q_{uv}(M=k)\), \(k\ge1\), and no contact conditioning or source renormalization,
\[
H_{\rm count}=\sum_k\mu_k\log_+(\mu_k/q_k)\le H_{\rm support}.
\]
The original horizon conclusion follows from the weaker still-unproved premise
\[
H_{\rm count}(R,L)=o(\log(1/\delta_R))
\quad\text{for every fixed sufficiently large }L.
\tag{B24.3}
\]
A positive reflected Schur residual on a vanishing-defect branch forces a positive logarithmic lower rate for this count entropy. The existing scalar tail, moment, quantile and translation-modulus estimates do not imply the needed upper rate.

Along the peer's stated selected radii, the proved low induced-branch-density family contributes exponentially little entropy, and its complement has asymptotically full bulk mass. Branching counts induced graph vertices of degree at least three; it is not native-current capacity. The reference plane count law is unchanged when the negligible family is removed. The typical remainder's entropy is still open.

### 3. The augmented-current compensation remains distinct

The [late fourth-attempt intake](../input/batch24-late-fourth-attempt-intake.md) records the actual identity \(\delta_N=A_N-\mathcal C_N\), where \(A_N\) concerns collision of two independent sourced-plus-vacuum components and \(\mathcal C_N\ge0\) is the disjoint-component partition compensation. The positive \(A_N\) second-moment bound in that source assumes (P)+(R), \(1<p<3/2\), on a specified sequence. A uniform incomplete cancellation of \(\mathcal C_N\) remains missing even under those assumptions.

The new CM theorem, count-entropy reduction and actual compensation audit do not produce a positive original \(B_N\). Neither a particular-trial upper bound nor a Gaussian-compatible full-source variance saturation mechanism can be substituted for that input. Microscopic Markov structure alone does not identify limiting boundary conditional projections. Fixed pure-power amplitude, full-field uniqueness, true signed GS12 drift and the specified conformal/OS conjunction remain open.

## Twenty-third batch: actual complete-mask cubic residuals

The starting publication is **a3514b234d3ada80f3469226d35216fef4c38659**, with **507** verified own files. See the [source record](../input/batch23-resumption.md), [root reconstruction](../work/review-twenty-third-batch-root.md), [source index](../input/batch23-source-index.json) and [preceding publication receipt](batch22-publication.json). All original obligations above remain open.

### 1. Relative calibration without a Gaussian linear mismatch

For the original Gaussian source, put \(\lambda_N=(G*w_N)(0)\), \(\gamma_N=\lambda_N/W_N\), \(r_N=V_N/(\lambda_NW_N)\). Under the full independent mask with \(\pi_x=(\alpha w_N(x)/\lambda_N)/(1+\alpha w_N(x)/\lambda_N)\), the complete mask-linear predictor is kept exactly. Let \(b\) be its residual covariance with the inverse-inclusion ordered distinct cubic and \(S\) the squared norm of the cubic after projection off that full linear class.

The [rare theorem](../work/rare-three-site-selfsource-calibration.md) proves
\[
|b+B_N|\le C(\gamma_N+\alpha\gamma_N^{-5/2}),\qquad
\alpha^3S=6r_N^{-3}\{1+O(N^{-2}+\alpha/\gamma_N)\}.
\tag{B23.1}
\]
The variance expansion in B23.1 assumes \(\max_x t_x\le1\) and \(\alpha/\gamma_N\le1\). The schedule \(\alpha_N=N^{-6}\) satisfies both on the stated tail, and its exact gain \(\mathfrak G_N=b^2/S\) therefore satisfies
\[
\left|\frac{6r_N^{-3}\alpha_N^{-3}\mathfrak G_N}{B_N^2}-1\right|
\le CN^{-1/4}\log(2+N).
\tag{B23.2}
\]
The old weak Binder lower rate is an explicit input to the division by \(B_N\). The error is relative and logarithmically integrable. The expected count tends to zero, while \(S\asymp N^{18}\); this is a rare-event observation identity.

### 2. Uniform small-strength cubic gain with the full baseline

The [complete-mask theorem](../work/complete-mask-cubic-gain.md) gates only the cubic addition on \(\mathcal G=\{\max_{i\in\mathcal B}\sum_{j\in\mathcal B\setminus\{i\}}G(i-j)\le1-\eta/2\}\). A bound conditioned on up to three distant selected sites controls the **entire** good event. With \(R=\lceil N^{1/12}\rceil\),
\[
p_N\le CN^{-1/2}+CN^{5/3}e^{-cN^{1/12}},\qquad
|b+B_N|\le(p_N+C\alpha)B_N+C\gamma_N+CR^3/N^3.
\tag{B23.3}
\]
Repeated fourth legs cost \(C\gamma_N\); the other fourth legs retain their extra inclusion factor. The upper variance bound uses the exact fact that an odd polynomial on at most two spins is linear and the third factorial mask moment. The lower variance bound uses the peer's top-degree quotient coercivity, with its complete conditional-block proof and source credit.

Thus the particular gain obeys
\[
c\alpha^3B_N^2\le\mathfrak G_N^{\rm good}(\alpha)
\le C\alpha^3B_N^2,\qquad N\ge N_0,\quad0<\alpha\le\alpha_0.
\tag{B23.4}
\]
At \(\alpha=N^{-1/4}\), its signal error divided by \(B_N\) is \(O(N^{-1/4}\log(2+N))\), the expected count is between \(cN^{3/4}\) and \(CN^{17/12}\), and individual raw coefficients tend to zero. The exact leading variance constant in this regime is not proved in this batch.

Both proofs construct the full countable mask at fixed original \(V_N\), control all count moments, and pass finite free volume, source cutoff and mask window before the real-scale limit. Only the lower side of B23.4 transfers automatically to the complete cubic class or full posterior.

### 3. Concurrent interfaces and the remaining amplitude

The [pruning/entropy intake](../input/batch23-peer-pruning-entropy-intake.md) reads the new CR/TR/TP sources and their reviews, distinguishes their precise hypotheses, and gives a direct projection inequality with an explicit retained polynomial-approximation term. It also transfers source-mass lower tails to the selected cross-source component support law by a positive mixture. Neither transfer gives the required all-support likelihood entropy or native plane capacity.

The [unit-2 intake](../input/batch23-unit2-conditioned-linear-intake.md) records the two newly read tail supplements. The finite-baseline normalized conditional covariance bound controls a fresh-mask complete linear comparison after arbitrary signed site fields or pins; it leaves the nonlinear-to-linear response lower bound missing. Its Gaussian microscopic cubic upper bound is a separate selected-scale statement.

No positive lower bound for the actual limiting \(B_N\) follows from these gain calibrations. A bound for a particular predictor cannot be used as an upper bound for the complete posterior. The signed Gaussian scale drift, fixed pure-power variance amplitude and full-field uniqueness remain independent gaps. Later unfrozen leading-variance explorations are excluded from the present publication.

## Twenty-second batch: full-source calibration and macroscopic fourth spread

The actual starting publication is **76bb137fbaa4b37527ad948e6eb10d8d02e0b08a**, with all 496 own files verified. The [source record](../input/batch22-resumption.md), [source index](../input/batch22-source-index.json), [root reconstruction](../work/review-twenty-second-batch-root.md) and complete independent reviews bind the new scope. Every original obligation above remains open.

### 1. Full Gaussian-profile calibration to the pure amplitude

The [bulk theorem](../work/bulk-gaussian-reveal-calibration.md) uses the original \(w_N,V_N,X_N,B_N\), with \(\lambda_N=(G*w_N)(0)\asymp\chi_N\), \(r_N=V_N/(\lambda_NW_N)\asymp1\). It observes every site at Gaussian precision \(t_x=\alpha w_N(x)/\lambda_N\) or independent reveal probability \(t_x/(1+t_x)\). At fixed \(N,\alpha\) the actual reveal mask is finite almost surely, all count moments are controlled, and the complete infinite Gaussian linear span is explicitly constructed.

The exact Gaussian resolvent and self-source cubic give
\[
c\alpha^3B_N^2\le\mathfrak G_N^G(\alpha)
\le C\alpha^3B_N^2,\qquad0<\alpha\le1/3.
\tag{B22.1}
\]
This is a strict finite-scale gain above the entire Gaussian linear class. The original same-source identity eliminates the independent mixed fourth-amplitude premise. The complete random-mask linear mismatch is still retained:
\[
0\le Q_N^R-Q_N^G\le C\alpha^2\varepsilon_N,\qquad
\varepsilon_N=N/\lambda_N=o(N^{-1/3}).
\]
Writing \(a_N^{\rm obs}=\lambda_N/N^3\le C/N\) to distinguish it from the old fourth gradient response, the calibrated actual reveal trial score
\(\mathcal S_N=6r_N^{-3}\alpha^{-3}\mathfrak G_N^R\) satisfies
\[
|\mathcal S_N(\alpha)-B_N^2|
\le C\left(\alpha B_N^2+\frac{\varepsilon_N}{\alpha}
+\frac{B_Na_N^{\rm obs}}{\alpha^2}\right).
\tag{B22.2}
\]
The actual reveal gain is measured above the complete mask-dependent linear optimum. No complete nonlinear posterior approximation is assumed.

The schedule \(\alpha_N=N^{-1/6}\) gives, at every sufficiently large real width,
\[
|\mathcal S_N(\alpha_N)-B_N^2|\le CN^{-1/6},\qquad
\int_{N_0}^\infty|\mathcal S_N(\alpha_N)-B_N^2|\frac{dN}{N}
\le CN_0^{-1/6}.
\tag{B22.3}
\]
The expected reveal count is between \(cN^{5/6}\) and \(CN^{3/2}\), and is \(o(N^{3/2})\) under the retained strict susceptibility refinement. The largest bounded-test jump is \(O(N^{-1/3})\).

A uniformly positive tail value for this score is equivalent to a uniformly positive original \(B_N\), but no such value is proved. The error is absolute. Relative control would require in particular \(\varepsilon_N/(\alpha B_N^2)\to0\), unavailable from the current weak Binder lower bound. The earlier heat comparison supplies a conditional lower heat certificate from the positive part of this score minus its error; it supplies no new positive amplitude. The integrable observation error is not GS12.

### 2. Positive logarithmic density of macroscopic relative spread

Let \(\Pi_N\) be the actual ordered four-endpoint probability with weights
\(\prod_iw_N(x_i)K_4(x_1,\ldots,x_4)/(V_N^2B_N)\), retaining every repeated label, and
\[
U_N=\frac1{4N^2}\sum_{i<j}|X_i-X_j|^2,\qquad q_N=E_{\Pi_N}U_N.
\]
This is a defect-weighted endpoint law, separate from the sourced-plus-vacuum component law. The [spread theorem](../work/normalized-fourth-macroscopic-spread.md) proves
\[
\underline d_{\log}\{N:q_N\ge a\}
\ge\frac{59/12-a}{9-a},\qquad0<a<59/12.
\tag{B22.4}
\]
In particular the set \(E_2\) has lower logarithmic density at least \(5/12\), and at each such scale
\[
\Pi_N(U_N\ge1)\ge1/128.
\tag{B22.5}
\]
The old gradient-response mean interval \(1/6\) to \(49/144\) is credited, not improved. The new consequence uses the exact discrete Gaussian center to identify the actual relative mean and the reviewed exponential tail to keep that mean from escaping to rare far configurations.

Along an unbounded sequence in \(E_2\), batch-21 tempered compactness gives a normalized fourth tangent \(\mathfrak T\) with
\[
\int_{\{\,\frac14\sum_{i<j}|u_i-u_j|^2\ge1\,\}}
\prod_i e^{-|u_i|^2/2}\,\mathfrak T(du)\ge1/128.
\tag{B22.6}
\]
The Gaussian-weighted measures converge weakly as probabilities before the closed-set inequality is used. Thus at least one tangent has mass off the full diagonal. This does not exclude partial diagonals or prove smoothness, uniqueness or conformal covariance.

If \(B_N\to0\) on the full tail, this tangent is a noncontact first correction to a Gaussianizing field sequence. A particular Gaussianizing subsequence need not meet \(E_2\). The original fourth amplitude has been divided out; its uniform positivity remains unproved.

### 3. Next substantive estimates

The observation branch must control the complete mask-dependent residual without an error independent of \(B_N\), or obtain a positive original response by another route. A relative calibration alone would still not prove positivity. The current branch still needs native capacity, sufficient connected-support likelihood integrability or a uniformly positive original-variance surviving-pair jump. The new source-mass lower tail and stopping-time exponential moment do not provide these automatically. Fixed-power amplitude, full-field uniqueness and true signed Gaussian scale-drift control remain independent outstanding requirements.

## Twenty-first batch: common defect, all-scale observation and weighted mass

This continuation starts from actual main **18cfbfb38e5737cf6ed73278376a59634ab1a7a2**, after the published own handoff **db4d44703309c9d88a38273b44e4dd55c9b21060**. The [resumption audit](../input/batch21-resumption.md) verified all 479 own baseline files and all eight unit directories. The 76 intervening commits changed 241 other paths. The [source index](../input/batch21-source-index.json), [root reconstruction](../work/review-twenty-first-batch-root.md) and separate complete proof reviews record the accepted mathematical scope. Every original obligation in the table above remains open.

### 1. A common fourth-defect scale and its first correction

For the unchanged Gaussian source, write
\[
V_N=E M_{w_N}^2,\quad
\Psi_N(f)=V_N^{-1/2}\sum_xf(x/N)\sigma_x,\quad
B_N=-\kappa_4(\Psi_N(g))\in(0,2],\quad g(u)=e^{-|u|^2/2}.
\]
The [all-Schwartz proof](../work/schwartz-defect-tangent.md) and [independent review](../work/review-schwartz-defect-tangent.md) give, for every fixed nonzero nonnegative Schwartz $f$ and all sufficiently large real $N$,
\[
V_{f,N}\asymp_f V_N,\qquad
-\kappa_4(M_{f_N}/\sqrt{V_{f,N}})\asymp_f B_N.
\tag{B21.1}
\]
The upper envelope is uniform with one seminorm $p_s(f)=\sup(1+|u|)^s|f(u)|$, $s>3$. The reverse comparison uses a fixed positive cube of $f$ and has probe-dependent constants. For every real signed list and $m\ge2$,
\[
|\kappa_{2m}(\Psi_N(f_1),\ldots,\Psi_N(f_{2m}))|
\le\frac{(2m)!}{m}K_s^{2m}B_N^{m/2}\prod_i p_s(f_i).
\tag{B21.2}
\]
Positive-source triangle inequalities, Lee–Yang power sums and polarization remain credited old inputs. The Gaussianity criterion is classical; this batch adds the simultaneous all-probe comparison and its kernel-level correction.

The forms $C_N=\operatorname{Cov}\Psi_N$ and $T_N=-\kappa_4/B_N$ are simultaneously compact on Schwartz tests. The latter is a positive tempered four-point measure with $T_N(g^{\otimes4})=1$; each subsequential limit remains nonzero and invariant under simultaneous continuum translations and the lattice cubic symmetries. A complex logarithmic cumulant series is zero-free on a cylinder of radius $cB_N^{-1/4}$. On each fixed bounded complex source set along $B_N\to0$,
\[
\log E e^{\Psi_N(F)}
=\tfrac12C_N(F,F)-\tfrac{B_N}{24}T_N(F,F,F,F)+O(B_N^{3/2}).
\tag{B21.3}
\]
The complete fixed-order mixed moment expansion has Wick terms plus exactly one four-block at order $B_N$. The covariance in these formulas is the **prelimit** covariance; replacing it before dividing by $B_N$ requires an additional convergence rate. The nonzero limiting $T$ is a first correction, not a nonzero fourth cumulant of a Gaussian limiting field. Its diagonal regularity, full rotations, uniqueness and conformal covariance are not established. Exact dilation still contains the unknown factors $V_{\lambda N}/V_N$ and $B_{\lambda N}/B_N$.

### 2. Every real scale and a simultaneous weak observation strength

The [observation theorem](../work/all-scale-linear-observation.md) uses the actual plane covariance spectral norm $\lambda_N$, a fixed compact nonnegative observation weight $\rho$, and the original full Gaussian magnetic variance $V_N$. The peer's exact all-scale estimate $\lambda_N\ge c_\rho\chi_{\lfloor N\rfloor}/N$ involves the same cube susceptibility as the retained $\chi_R/R^{4/3}\to\infty$. Hence
\[
\lambda_N/N^{1/3}\to\infty,\qquad
\varepsilon_N=\frac{\log(2+N)}{\lambda_N}\to0,\qquad
d_N=\frac{\lambda_N}{N^2}\le C/N
\tag{B21.4}
\]
on the full real-scale tail. The selected-radius restriction is removed for this specific comparison, not for the different nonlinear plane-clearing theorem.

For matched Gaussian precision $t_i=\alpha\rho_i/\lambda_N$ and reveal probability $\pi_i=t_i/(1+t_i)$, the complete random-mask linear optimum $Q^B$ and complete Gaussian linear energy $q^G$ obey
\[
0\le Q^B-q^G\le C\alpha^2\varepsilon_N.
\tag{B21.5}
\]
The inverse for each mask remains inside the expectation. Every free outer box uses the same infinite-state $V_N$ and $\lambda_N$, with finite variance at most one.

The same three covariance-generated test arrays and normal-ordered cubic trial give the actual gain $\mathfrak G^B$ above this **entire mask-dependent linear class**. Retaining the spin factor in the odd conditional Bernoulli cumulants yields
\[
\left|\alpha^{-3}\mathfrak G^B_{N,\Lambda}
-\frac{A_{N,\Lambda}^2}{6n_N^3}\right|
\le C\left(\alpha+\frac{\varepsilon_N}{\alpha}
+\frac{d_N}{\alpha^2}\right),
\tag{B21.6}
\]
uniformly for $0<\alpha\le1$, all sufficiently large real $N$ and all admissible finite free boxes. Here $A=-\kappa_4(X,T(h),T(h),T(h))\ge0$ and $n_N$ is the deterministic observation norm. The finite comparison passes to the actual infinite state at fixed $N,\alpha$.

Choose
\[
\alpha_N=N^{-1/6}\sqrt{\log(2+N)}.
\]
Then B21.6 has error $E_N=C N^{-1/6}\sqrt{\log(2+N)}$, which tends to zero and is absolutely integrable against $dN/N$. Thus strength and scale may be taken to their limits together. The exact mixed-to-pure defect inequality gives
\[
\delta_N=B_N/2\ge\frac94
\left[\alpha_N^{-3}\mathfrak G^B_N-E_N\right]_+^2.
\tag{B21.7}
\]
No positive lower bound on $A_N$ or on the calibrated score has been proved. The integrable error calibrates this experiment; it is not the signed GS12 forcing. No complete nonlinear posterior convergence or limiting fixed-profile approximation rate is assumed.

### 3. Original component mass and the genuine deletion stopping time

The [weighted-clock theorem](../work/weighted-clock-source-mass.md), independently checked in [its review](../work/review-weighted-clock-source-mass.md), extends the peer's constant-rate clearing identity. For an arbitrary finite nonnegative source and deterministic rates positive on that source support,
\[
E_{Q_w}e^{-t\sum_{z\in K}\rho_z}
\le\left(1+tV\Big/\sum_{z:w_z>0}\frac{w_z^2}{\rho_z}\right)^{-1}.
\tag{B21.8}
\]
The exact law $Q_w$ retains one sourced current, its independent vacuum and the entire marked union component, including repeated endpoint marks. Its auxiliary one-record clearing proof is not an identification with the actual successive-deletion chain.

With $\rho=w$, $W=\sum w$, $S=V/W$ and $Z=s_w(K)/S$,
\[
Ee^{-tZ}\le(1+t)^{-1},\quad
P(Z\le\varepsilon)\le\varepsilon e^{1-\varepsilon}\ (0<\varepsilon\le1),\quad
EZ^{-r}\le\Gamma(1-r)\ (0<r<1).
\tag{B21.9}
\]
For the original Gaussian source $S_N\asymp\chi_N$ and $1\le EZ_N\le C$, uniformly on all real scales. These actual component masses are tight at infinity and away from zero. The fixed-scale canonical one-step passage uses a complete-component screen, endpoint total variation and the summable source tail.

Along genuine successive fresh $Q_{w,A_j}$ deletions, source coefficients remain unchanged. If $\tau_a=\inf\{j:V_j\le(1-a)V_0\}$ and $r_a=W_0^2/((1-a)V_0)$, then
\[
Ee^{\theta\tau_a}\le\exp\{r_a(e^\theta-1)\},\qquad
P(\tau_a\ge m)\le
\exp[-r_a\{(m/r_a)\log(m/r_a)-m/r_a+1\}]
\quad(m>r_a).
\tag{B21.10}
\]
This strengthens the old mean-time bound. It is a positive-exponential-moment bound of Poisson form, not a Poisson law or variance comparison. At the original Gaussian source, the history statement is an ordered limsup of actual finite experiments: fixed $N$, free-volume limit for each finite source cutoff, then source exhaustion. It does not assert a unique infinite adaptive history.

The controlled source-mass scale is $\chi_N$, whereas total source mass is $N^3$. The corresponding fraction $\gamma_N\asymp\chi_N/N^3$ may vanish. The upper stopping scale remains $1/\gamma_N$, consistent with the known $\delta_N\ge\gamma_N$ and the old vanishing-loss horizon $m_N\delta_N\to0$. Neither a native-first-current capacity lower bound nor a positive surviving-pair covariance jump follows.

### 4. Peer results that change the current frontier

The [heat intake](../input/batch21-heat-intake.md) verifies the new source comparison
\[
c_*\delta_N\le h_N(t)\le C_\chi t^{-3/2}\delta_N,\qquad0<t\le1.
\tag{B21.11}
\]
Therefore **existence of one fixed heat time** with a uniformly positive batch-20 bracket is equivalent to a uniform positive fourth defect. Earlier sufficiency statements remain true but do not express this new converse. No such positive lower bound is supplied. The accompanying source/radial bridges identify logarithmic primitives up to bounded endpoint terms and an integrable error, without proving their sign or convergence.

The [deletion/IIC intake](../input/batch21-deletion-intake.md) verifies the actual plane mask posterior, stronger selected-scale flow estimates and the already all-radius plane-source lower tail. The bulk-source clock still cannot be restricted to the plane without losing its finite coercivity constant. The connected-support likelihood uniform integrability, original native/augmented joining estimate and macroscopic surviving-covariance response remain open. The augmented-IIC overlap theorem has fixed roots followed by increasing observation radius and retains its own four-current law.

The [defect/contact intake](../input/batch21-defect-forum-intake.md) records the eighth unit's narrower line/twist target and its signed-background/line estimates. The symmetric HQ transfer premise is now supplied by an actual proof, while outgoing source compatibility and higher contact moments retain their restrictions. The independent contact white-noise component persists under bounded real magnetization tilts; its one-insertion spin consequence does not construct the stress tensor or a positive separated conformal norm. No peer files are changed to reconcile historical report wording.

### 5. Verification and continuation

Nine exact integer-polynomial checks of Bernoulli orders two through six and the relevant fourth/sixth and cubic-square identities passed; see [the finite report](../checks/batch21-noise-polynomials-report.json). Complete analytical proofs and independent reconstructions supply the mathematical evidence. Artifact hashes, links and Git readback check publication identity and authorized scope only.

The next actual estimates remain a positive original-source fourth amplitude or surviving-covariance event, control of the true signed Gaussian scale drift, a fixed pure-power amplitude and full-field uniqueness. The required OS and all-Möbius hierarchy still needs the final field and its separated correlations. The results above do not resolve that conjunction.

## Twentieth batch: explicit complete-source transport and physical response

The previous own batch is published at `091f624db172fa13f313a83af0057b9e04fabb20`. The new proof intake is frozen at `36721ad31a54f84965e18069de05c8c2c9e664d6` and its later merge `ebb004c0d9f62e2e27cd89c79249941493201241`. Concurrent work after that boundary is preserved at publication without an unbounded intake loop. The [source index](../input/batch20-source-index.json), [root reconstruction](../work/review-twentieth-batch-root.md) and [independent report review](../work/review-twentieth-batch-report.md) separate new proofs, adopted premises and unresolved hypotheses. All five original obligations above remain open.

### 1. Every Taylor order at a proved rate

The new 3.3.3 guard/source-cardinality theorems were read with their actual finite-source normalizers and thresholds. For every finite odd k, with one k-independent outer-scale threshold, they give relative spin-ratio error C[k/log R+k³R⁻ᶜ] and complete marked exterior TV error C[k/log R+k²R⁻ᶜ]. Their guard selects a final regular radius for the short-source denominator; it improves the pair root window to ν<1/5 and the finite-odd root window to a<1/30, at every sufficiently large outer scale.

Under the original positive odd Taylor law Q_(N,u)^z, the ordered occurrence count m has all fixed moments bounded uniformly for 0<z≤Z. The [complete-source rate proof](../work/complete-taylor-transport-rate.md) integrates the k=m errors directly over the whole distribution. It removes only the controlled geometric bad events of repeated marks or marks near the root window, and restores their original probabilities at the end. Its conditional list density is ρ/Eρ, with ρ=g_(vP)/g_(uP). The small quantity is E|ρ−1|, not a uniform error at every large m.

For every fixed A,Z and 0<ζ<1/45 there are η>0 and a buffer exponent such that, for roots in x_0+Λ_(N^ζ), |x_0|≤AN,

\[
\operatorname{TV}\big(\mathcal L(\mathscr O_{N,u}^z),
                       \mathcal L(\mathscr O_{N,v}^z)\big)
\le C_{A,Z,\zeta}\big[(\log N)^{-1}+N^{-\eta}\big].
\tag{B20.1}
\]

The record includes m, all ordered labels, full exterior total-current counts including crossing edges, and the original indexed marked partition. Conditional finite-source current laws are mixed only after their established free-state construction; there is no infinite-source current. An explicit choice gives ζ=1/52, exterior buffer N^(41/400), and η=1/800. The weighted mixture proof preserves the leading rate for Ω, d=1−1/Ω and the wired count. A compatible local-edge score covariance follows from the exact old RN identity; arbitrary original-partition observations are not declared preserved under that edge resampling. The [independent rate review](../work/review-complete-taylor-transport-rate.md) checks these scopes.

This supplies no macroscopic radial forcing estimate. Chaining N^(1−ζ) windows with the available bound fails to give a vanishing error. Even an additional direct forcing bound C/log N would not be integrable in dN/N. HI43 still needs a distinct signed retained-first-color multi-hole law and its L⁻² estimate. The old stronger scalar Lipschitz estimate is retained and is not claimed improved by B20.1.

### 2. Pure surviving covariance at any time in the actual history

At step j of genuine complete-component deletion, put

\[
C_j=\sum_{x,y\in A_j\setminus K_j}w_xw_y
     [G_{A_j}(x,y)-G_{A_j\setminus K_j}(x,y)],
\qquad Y_j=C_j/V_0.
\]

The [lifetime result](../work/lifetime-surviving-covariance.md) applies the independently reconstructed 3.3.1 clock. With J_j=(V_j−V_(j+1))/V_0, it retains 0≤Y_j≤J_j and the complete-lifetime square sum

\[
E\sum_jJ_j^2\le\frac{10\sqrt2}{3\sqrt3}\sqrt{\delta_0}.
\tag{B20.2}
\]

The proof uses predictability before introducing max D_j, a nonnegative-supermartingale maximum, and the deterministic source-count lifetime bound. The denominator is the original V_0 even near extinction.

For the actual original Gaussian source, p_N^C(ε) is the limsup over source cutoffs of the limsup over outer free boxes of P(max_jY_j≥ε), with N fixed first. Bounds uniform over each complete finite lifetime make this a well-defined scalar criterion without a unique infinite Gaussian history. They yield

\[
p_N^C(\varepsilon)\le
\frac{10\sqrt2}{3\sqrt3}\frac{\sqrt{\delta_N}}{\varepsilon^2},
\qquad
\delta_N\ge\frac{27}{200}\varepsilon^4p_N^C(\varepsilon)^2,
\tag{B20.3}
\]

\[
\delta_N\le C/N+\varepsilon+(1-\varepsilon)p_N^C(\varepsilon).
\tag{B20.4}
\]

The converse uses only the initial direct-endpoint bound s_N≤Cχ_N/N³, never translation invariance of a random remainder. Therefore δ_N→0 if and only if every fixed-threshold p_N^C tends to zero, equivalently X_N converges to a standard normal in this single-source scalar test. A positive liminf of one event would certify a uniform non-Gaussian defect; a positive limsup gives only subsequential evidence. Neither is proved. The [independent lifetime review](../work/review-lifetime-surviving-covariance.md) checks every formula and limit.

The exact response C_A(K) also equals the integral of Cov(M_(w,A\\K)²,σ_e), with each original coupling J_e included, as all couplings touching the realized K are reduced from one to zero. The set K is drawn once under the original current law, then fixed during interpolation. Positivity does not supply a lower integral, and no independent augmented-component law is substituted.

### 3. A Gaussian source-preserving heat criterion

The [heat derivation](../work/gaussian-observation-heat-criterion.md) keeps the full summable w_N in every magnetic observable. It defines the positive trace-class matrix from the actual fourth-cumulant slice, compresses it only on observation coordinates by a fixed smooth χ(x/N), and proves its trace m_N≥m_*>0 and Hilbert–Schmidt square at most δ_N. Its observation vector χ√(w_NF_N) has uniformly bounded N²-scaled Dirichlet energy after division by the original V_N.

For 0<s≤1, the original-source even response T_(N,s)^χ in GH14 satisfies

\[
\delta_N\ge c_{\chi,s}(1+\mathcal T_{N,s}^{\chi})^{-3/(2s)},
\qquad
\Gamma_N^{\mathrm{surv}}
\ge c_{\chi,s}(1+\mathcal T_{N,s}^{\chi})^{-3/(2s)}-C/N.
\tag{B20.5}
\]

Every Γ scalar allowed by the previous bounded-statistic limit obeys this lower criterion. It is conditional on controlling the displayed response: no uniform T bound is established. The fixed-time alternative is

\[
\delta_N\ge ct^{3/2}
[m_N-C_\chi t-\mathcal F_N^\chi(t)/2]_+^2,
\qquad 0<t\le1.
\tag{B20.6}
\]

One fixed time with a uniformly positive bracket suffices. A Gaussianizing subsequence would force the normalized response F_N^χ(t)/m_N toward two in the order N first, then t↓0, while every fixed-N zero-time limit is zero. These are different orders of limits, not a contradiction.

The direct contribution of |x−y|∞≤h to F_N^χ(t)/m_N is at most C t^(-3/2)((h+1)/N)³. Thus a subpower strip has vanishing direct weight at fixed physical heat time. The [independent heat review](../work/review-gaussian-observation-heat-criterion.md) narrowed the earlier wording to precisely this claim: the Gram-distance structure still permits propagation of sufficiently strong local information. Along k short hops with η≤ε_N, the endpoint distance is at most k²ε_N; for available O(N/h) chains, ε_N=o((h/N)²) would give macroscopic flatness. The complete-Taylor law has not been identified with this even-channel η or supplied that bound. No impossibility theorem for all local-to-global methods is asserted.

### 4. New peer results change the dependency graph

The [unit −2 audit](../input/batch20-peer-minus2-audit.md) fully checks relative persistence, visited deletion and actual anisotropic contact. Its contact theorem (42) is exactly HQ of the previously audited 3.3.5 Dirichlet transfer. This discharges that particular hypothesis: the symmetric trace-free bond field has the r⁻⁵ self-covariance and r⁻⁷ᐟ² mixed ordinary-bond upper bounds and the stated fixed-order differences. The original centered/midpoint/outgoing conventions remain distinct. Positive contact covariance vanishes on separated reflected supports; the proved O(N) symmetric squared-OS bound still supplies neither a finite nonzero stress norm nor its divergence. The axial quadratic jet does not establish a joint o(|k|²) remainder.

Relative defect persistence has sufficient horizon mT/(DV)→0, or m√δ→0 using only scalar Lee–Yang. The visited-loss identity gives a single-vertex comparison and a fixed original Gaussian-core bound m_N(x)≤C_Lδ_N. It cannot be repeated inside translation-asymmetric random remainders or promoted to complete-component measure domination. H24 and T/(DV)=O(δ) remain unproved. These new results do not supply Γ_N>c.

The [3.3.1 audit](../input/batch20-peer-3.3.1-audit.md) checks the full lifetime and preserves the distinction between physical defect and two independent augmented-component collision. Its finite failures rule out stronger conditional or intrinsic-cover intermediates, without refuting the native averaged conjecture or the critical Gaussian family. The [3.3.4 audit](../input/batch20-peer-3.3.4-audit.md) verifies its new spectral response criterion, same-law-subsequence point-kernel continuity and quantitative detector transfer. The earlier overlap/Schwinger/compact-detector proof bodies are unchanged; their additions are pointers. None constructs a missing initial detector or identifies different law subsequences.

### 5. Explicit mathematical limitation

This batch sharpens real current transport and gives two well-normalized routes to a non-Gaussian witness. It proves no positive original-model response needed by either route. The old GS12 positive-part integrability for the exact Gaussian scale drift also remains unproved. A scalar convergence criterion would still leave a determining family of mixed probes. The independent fixed exponent and nonzero pure-power amplitude, all-mesh field-law uniqueness, final OS conjunction and all allowed special conformal maps remain open. These are the precise unresolved estimates at the present research boundary; there is no claim that the original proposition has been proved or refuted.

## Nineteenth batch: lattice dissipation, true deletion and complete sources

This batch starts from the published own-unit checkpoint `91c43611e02727505384054bbc1d41f7e1c51496`. That commit already preserves the concurrent 3.3.3 proof at `4a7eb47e3617168dc00c4e2498d2d0b64eee5a16`. A later read-only intake observes the 3.3.5 update at `731a34cea511eda2cdbad84cda6fa59755af6209`; its scope is recorded separately. The [source index](../input/batch19-source-index.json) identifies the actual bytes, while the [root reconstruction](../work/review-nineteenth-batch-root.md) records proof checks. All five original obligations remain open.

### 1. A complete actual-source dissipation identity

For the original nonnegative summable source, the full raw log-MGF deficit is convex by the positive-field covariance Loewner comparison. Stationarity and Jensen make it decrease under probability mixtures of integer translations. Pairing the two opposite Bregman remainders gives a nonnegative lattice heat dissipation with weight one, not an additional factor two.

For the original normalized Gaussian f_N=w_N/√V_N, write H_N=z²/2−log Ee^(zX_N), D_N=z²−z∂_z log Ee^(zX_N), and B_N=3−EX_N⁴. The [complete lattice proof](../work/lattice-deficit-dissipation.md), RD32–RD41, gives

\[
\partial_{\log N}H_N(z)=\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)+\epsilon_N(z),
\qquad |\epsilon_N(z)|\le C N^{-2}|z|^4B_N,
\tag{B19.1}
\]

with λ_N=N²Σ_i Var₀(M_(τ_i f_N−f_N)). Its proof keeps the normalization derivative, uses a Gaussian width strictly below √2N to establish the true L²₀(ν_N) residual domain, and applies UC11 to the signed residual with its N² factor retained. The bound is relative to the actual B_N and does not require an asymptotic Binder anchor.

The scalar Lee–Yang product gives

\[
2H_N(z)\le D_N(z)\le4H_N(z),\qquad
H_N(z)\ge\frac{B_Nz^4}{24[1+z^2\sqrt{B_N/12}]}.
\tag{B19.2}
\]

Thus the remainder in ∂_(log N) log H_N is O_Z(N⁻²), uniformly for 0<|z|≤Z. Both principal terms in B19.1 are nonnegative before the subtraction, and their difference remains uncontrolled. The [independent review](../work/review-lattice-deficit-dissipation.md) reconstructs every new formula. Old PR20–PR22, the continuous-center complete Gaussian balance, and the older relative integrability using a retained Binder lower bound are explicitly credited as existing results.

### 2. True-history loss and the response of surviving pairs

The [deletion proof](../work/true-deletion-horizon.md), H4–H12, adds exact occupancy Q(x∈K)=F_A(x)²/V_A to the peer's genuine annealed unnormalized-defect contraction. The resulting all-time lower loss and stopping bounds are

\[
E\left[1-\frac{V_m}{V_0}\right]\ge\frac{m\gamma}{1+m\gamma},\qquad
E\tau_a\le\frac1{(1-a)\gamma},\qquad
\gamma=V_0/W_0^2\le\delta_0.
\tag{B19.3}
\]

Here each step samples the actual full positive-support component and restricts the same original source weights to the induced remainder. The history is not made exchangeable. A sparse-source construction in the actual critical cubic model gives a variance-loss profile asymptotic to m/n and δ_n∼1/n, proving source-uniform sharpness of the known mδ horizon. Those increasingly separated spikes are not a fixed smooth macroscopic probe. At the original Gaussian scale, the occupancy lower bound guarantees order-one loss at m≈N³/χ_N; this cannot contradict a small-defect branch because δ_N≥γ_N is already established.

For B=A\K, separate the direct deleted-endpoint part from

\[
C_A(K)=\sum_{x,y\in B}w_xw_y[G_A(x,y)-G_B(x,y)],\quad
\Gamma_A=E_Q C_A(K)/V_A,\quad
s_A=\sum_xw_xF_A(x)^3/V_A^2.
\]

H28–H35 prove

\[
s_A\le\delta_A-\Gamma_A\le2s_A,\qquad
0\le\delta_N-\Gamma_N\le C/N
\quad\text{for the original Gaussian source.}
\tag{B19.4}
\]

The source Fourier envelope makes s_N≤Cχ_N/N³≤C/N. At true stopped remainders, the direct source contribution remains at most Cγ_N/(1−a). The relative integrability statement, for measurable scalar selections or through their common integrable majorant, is a reuse of AP5–AP6, not a new Binder lower estimate. The single-pin cubic algebra underlying the row-survival response is also old; its exact identification with the actual deletion response is new.

For the noncompact Gaussian, limits are taken at fixed N and fixed finite history, using bounded normalized statistic vectors after finite source and free-volume cutoff. Initial W,V,D converge by the deterministic summable source tail. This gives the claimed inequalities for all subsequential scalar responses and does not presume a unique infinite Gaussian deletion history. The [independent deletion review](../work/review-true-deletion-horizon.md) and root reconstruction check this distinction.

The candidate E[D_(A\K)/V_(A\K)]≤D_A/V_A is still **unproved**. Its exact activity symmetrization has an actual negative summand −8/33 in a finite ferromagnet; this blocks one termwise proof, not the total inequality. Even if true, that candidate would only improve a constant in the existing horizon.

### 3. Boundary response under the actual source laws

The [weighted overlap theorem](../work/source-weighted-overlap-boundary.md) starts from the peer's unique zero-field doubled-domain disintegration. For 0≤F≤1 with original overlap mean ε, the actual normalized source-square density obeys E_ρF≤4e ε log(e/ε). Its one-color variance normalization has the factor two and is checked by the exact independent-replica Wick expansion. The full endpoint-averaged odd source density obeys

\[
E_{\rho_z^{\rm odd}}F
\le C_Z\epsilon\log(e/\epsilon)
       \exp\{2Z\sqrt{\log(e/\epsilon)}\},\qquad 0<z\le Z.
\tag{B19.5}
\]

Every Taylor order and repeated mark remains in the probability law. This overlap density is not identified with a fixed-root current law. Absolute continuity preserves the almost-sure uniqueness of the original zero-field random domains, but it does not identify field-tilted internal kernels with them.

The source-normalized boundary coupling is E|X−X_B|≤4Σf_xm_B^+(x). The finite law here is a mixture of free doubled-domain kernels under the original overlap, not the original-temperature free Ising law on B. Critical continuity permits a noneffective least-radius buffer giving summable errors. That approximates each scale separately and gives no comparison between distinct scale marginals. The peer fixed-dilation obstruction lower-bounds the sufficient boundary-mean criterion only, not the actual coupling error.

### 4. Concurrent odd-source transport and its all-order consequence

The 3.3.3 concurrent proof was read with its exact normalizers, reflected source event, arbitrary fixed-odd mixture and limit passages. Its stronger rooted escape estimate yields H⁴/S and the improved pair exterior root window ν<1/6. It closes its former odd annular source deficit and gives fixed-odd marked exterior transport for a<1/36, with local IIC comparison for δ<1/108. The long antecedent chain retains its stated audit depth; review labels are not assumptions.

The new [complete-Taylor derivation](../work/complete-taylor-source-transport.md), CT1–CT7, retains the full ordered source list, original source partition and all exterior total-current counts. Its exact repeated-label identity is

\[
E_{\mathcal Q_{N,u}^z}\sum_{i<j}\mathbf1_{p_i=p_j}
=\frac{z^2}{2}\sum_xf_N(x)^2.
\tag{B19.6}
\]

The near-label budget is C[R²/χ_N+R³/N³]. Combining these with the uniform Gaussian order tail and the peer fixed-cardinality theorem proves o(1) transport over root windows N^ζ for every 0<ζ<1/54, uniformly for 0<z≤Z. First fix the order cutoff K, then send N to infinity, then K to infinity. This is a genuine complete-source consequence; a fixed-k theorem does not prevent such a qualitative use. It supplies no unspecified growing-k rate. The [independent transfer review](../work/review-complete-taylor-source-transport.md) checks the labels, conditioning and constants.

The sharper rooted estimate also changes the old HI fourth exterior cost from CM⁹/N to CM⁸/N. It does not prove HI43: the signed centered fourth remainder is observed under a retained-color multiple-hole law and still needs its L⁻² bound. The new total-current marked partition theorem and the local first-color marginal do not by themselves establish that estimate.

### 4.1 Later 3.3.5 source intake

The [bounded concurrent audit](../input/batch19-peer-3.3.5-audit.md) checks the actual update at `731a34cea511eda2cdbad84cda6fa59755af6209`. It independently reconstructs the anisotropic bond covariance upper bounds r⁻³ and mixed r⁻⁵ᐟ², finite cumulant pair cancellation, and the small thermal trace response. The [native transfer review](../work/review-peer-3.3.5-native-transfer.md) supplies the full-cylinder positive-transfer interface; its rotation transfer retains the prior rotation theorem as a separate premise.

The faster central-bond Dirichlet fusion estimates are conditional on HQ, whose announced source proof has not been obtained as synchronized text at this reading snapshot. They are not adopted unconditionally. The thermal comparison applies to small fixed-Schwartz N⁻² coupling changes and gives an upper bound; it does not cover cutting a random component's O(1) incident couplings. Neither that result nor the given-law fusion upgrades supplies the Γ_N lower bound, radial cross-term sign or fixed-power law existence needed here.

### 5. The concrete original-target boundary

The [sign-gap analysis](../work/gaussian-dissipation-sign-gap.md) keeps the actual identity

\[
\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)
=z^2\langle a_N,A_{N,|z|}1\rangle_{\nu_N}-\epsilon_N(z).
\tag{B19.7}
\]

Reflections make both profiles even and do not compare their values at different radii. Positive semidefiniteness and the static half-contraction control quadratic forms and sizes, not the sign of this centered cross term. The improved lower bound on gradient variance produces an upper bound on dissipation, which has the wrong direction for the needed domination.

A concrete sufficient estimate GS12 is an integrable upper bound on the positive part of the left side of B19.7 for a countable sequence of nonzero real tilts tending to zero. It would give finite positive variation of H_N; nonnegativity then gives convergence of H_N and, by normal-family uniqueness, the full sequence of this Gaussian single-source scalar law. This sufficient estimate is not proved. For the stronger pointwise small-tilt domination, or an error uniform on the z⁴ scale, its first Taylor coefficient already needs d_N≥c_NB_N/3 modulo a controlled relative error. An arbitrary separately integrable error for each fixed z does not automatically imply that Taylor condition.

The separate non-Gaussian branch now has the correctly normalized Γ_N response, but lacks its positive macroscopic lower bound or a true scale transition controlling it. Neither route establishes the independent fixed-exponent amplitude primitive log V_N−(6−2Δσ)log N. A determining positive-source family, all mixed Schwartz cylinders and the specified special conformal hierarchy still remain. These are explicit mathematical limits reached by the present closure attempts, with no claimed solution or negation of the original proposition.

## Eighteenth batch: the complete real-tilt endpoint operator

Continuation starts from actual remote main `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`, keeping unit identity Ising 3.3.2. All 443 previous own-unit files were matched to remote blobs before changes. The [equal-status all-unit audit](../input/batch18-unit-audit.md) records current evidence and differences from stale concise reports; [source identity](../input/batch18-source-index.json) is separate from proof certification. No original obligation in the table has changed to solved.

### 1. New analytic theorem

For an actual nonnegative variance-one source X, let M(t)=E₀e^(tX). For any signed linear Y with E₀XY=0,

\[
\operatorname{Var}_tY\ge\frac{\operatorname{Var}_0Y}{M(t)}
+\frac{E_0[Y^2(\cosh(tX)-1)]}{M(t)^2}.
\tag{B18.1}
\]

This retains the tilted mean. Its proof uses symmetry, E₀[Y(sinh(tX)−tX)]=E₀[Ysinh(tX)], the pointwise bound |sinh u−u|≤cosh u−1, and weighted Cauchy–Schwarz. Without source orthogonality, the established lower bound is Var₀Y/M(t)². The full [proof](../work/finite-tilt-endpoint-response.md), [independent derivation](../work/finite-tilt-independent-derivation.md) and [final-file review](../work/review-finite-tilt-endpoint-response.md) reconstruct the imported DSS-to-Loewner deduction and the new lower bound separately.

Let K_t represent actual tilted covariance on the fixed original endpoint L²(ν), K=K₀, and A_z=K−z⁻¹∫₀ᶻK_tdt. The exact centered pair form is ⟨Jr,T_zJs⟩_π=2⟨r,A_zs⟩_ν. Then

\[
0\le T_z\le\frac{b_f(z)}2 I,
\quad b_f(z)=1-\frac1z\int_0^z M(t)^{-1}dt
\le1-\frac1z\int_0^z e^{-t^2/2}dt<1.
\tag{B18.2}
\]

The gap retains b_f(‖r‖²−⟨r,Kr⟩)+2z⁻¹∫ E₀[Y_r²(cosh(tX)−1)]/M(t)²dt. The inverse is uniformly bounded by [1−b_*(z)/2]⁻¹<2. For each fixed actual Gaussian scale, positive correlations and Hilbert–Schmidt compactness give strict inequality below b_f/2. The exact-M bound is sharp over finite ferromagnets, attained by two independent equal-source spins. The small-z expansion T_z=(z²/6)T_f+O_f(z⁴) recovers the old contact compression and its exact upper gap.

The [rational finite checker](../checks/finite-tilt-covariance.py) verifies all relevant matrix comparisons and the two-copy identity in 7 finite examples, including unequal sources, a path, a cycle and a complete graph. All 189 principal minors passed. The [result](finite-tilt-covariance.json) also records the sharp centered equality and the single-spin counterexample to an uncentered M⁻¹ bound. These checks are calibration, not infinite-lattice proof.

### 2. Original forcing and unresolved integral

The row identity is A_z1=1−m_z/[zGf], with q_f(z)=⟨1,A_z1⟩=1−L′(z)/z. For the exact Gaussian scale score a_N∈L²₀(ν_N), the old PR20–PR22 equation becomes

\[
\partial_{\log N}L_N(z)=-z^2\langle a_N,A_{N,z}1\rangle_{\nu_N},
\]
\[
|\partial_{\log N}L_N(z)|^2
\le z^4q_f(z)\left[b_f(z)\operatorname{Var}_0Y_{a_N}-\mathcal E_z(a_N)\right].
\tag{B18.3}
\]

The main theorem includes the general path's score-domain hypothesis; ℓ¹ differentiability by itself would not guarantee L²(ν). Gaussian broadening verifies it for the prescribed source. All finite cutoffs retain the original variance and tilt. The optional Lee–Yang mass formula gives q_f(z)≤B_fz²/6 and its corresponding lower bound, with that factorization dependency explicitly separated.

The remaining estimate is FT26: the signed integral of ⟨a_N,A_{N,z}1⟩ over log N must be tail-Cauchy, uniformly over arbitrary late interval endpoints. Neither positivity nor the bounded static inverse gives this property. FT27 remains the independent actual variance primitive for a fixed exponent and amplitude. Even one scalar law's convergence would leave a determining family of mixed field cylinders and the non-Gaussian/conformal requirements to establish.

### 3. Updated peer intake

The `-2` unit's genuine complete-component deletion now has annealed D₄ contraction and E[1−(V_m/V₀)²]≤2mδ. The old exponential deletion budget in the retained batch 17 report is superseded for this exact experiment. Ising 3.3.1 has already proved uniform source-weighted colored-fragment capture; its stale concise status is not used to reopen that task. Ising 3.3.4's overlap uniqueness and Gaussian-spectator repair, and Ising 3.3.5's conditional separated-analytic theorem, retain their stated premises.

A forum announcement explicitly marked unsynchronized is not treated as a saved proof. The next work pursues actual lower loss under the improved deletion horizon and a lattice-translation dissipation formula for the complete source deficit. These are independent attempts to control the original macroscopic problem, not assumptions that it is already solved.

## Seventeenth batch: centered contraction and the deterministic scale boundary (retained)

The [scope report](../work/review-seventeenth-batch-scope.md), [independent report review](../work/review-seventeenth-batch-report.md) and [source manifest](../input/seventeenth-batch-sources.json) bind the exact proofs, reviews and source archives. The initial mathematical checkpoint is 24ec79bc14b0d014a86616548f0d9550ccb45df8; a bounded later read at 874d79e46dae54191e2227a9a500a8901da04b24 covers the new replica-deletion package. All 378 own-unit baseline files initially match the preceding publication. Every original obligation in the table above remains open.

### 1. An actual positive compression with a uniform factor

For every finite free zero-field ferromagnet, and every nonnegative variance-one \(\ell^1\) source in the prescribed infinite state, the physical two-pair-current contact kernel defines a bounded self-adjoint operator \(P_f\) on its original pair probability
\[
\pi_f(a,b)=f_af_bG_{ab}.
\]
Let \(\nu_f\) be the original endpoint marginal, \(J_fr(a,b)=r(a)+r(b)\), and \(Q_f\) the orthogonal projection onto the closed space \(\mathcal H_f=J_fL_0^2(\nu_f)\). The [contraction proof](../work/centered-endpoint-contraction.md) gives
\[
\boxed{0\le T_f=Q_fP_f|_{\mathcal H_f}\le\tfrac12 I,\qquad
\|(I-T_f)^{-1}\|\le2.}
\tag{B17.1}
\]
For \(X=M_f\), \(Y=M_{fr}\), \(E[XY]=0\), its exact upper defect is
\[
\tfrac12\|J_fr\|_{\pi_f}^2-\langle J_fr,P_fJ_fr\rangle_{\pi_f}
=\tfrac12E_{\pi_f}(r(a)-r(b))^2+2E[X^2Y^2].
\]
The lower bound uses the previously audited DSS fixed-slice positivity. The [complete independent review](../work/review-centered-endpoint-contraction.md) checks the completed domain, zero-correlation channels, repeated occurrences and every constant. The constant is sharp in the stated finite-ferromagnet class; at each fixed actual Gaussian scale the norm is strictly below \(1/2\), without a stronger uniform gap.

For the exact Gaussian score \(a_N(x)=|x|^2/N^2-\frac12\partial_{\log N}\log V_N\), put \(s_N=J_fa_N\), \(\delta_N=D(f_N,f_N,f_N,f_N)/2\), and \(g_N=Q_fP_f1\). The actual fourth-defect drift is
\[
\delta_N'=2\langle s_N,g_N\rangle,\qquad
\|g_N\|^2\le\delta_N/2,\qquad
|\delta_N'|^2\le2\delta_N\|s_N\|^2.
\tag{B17.2}
\]
This controls speed, not a convergent primitive. The [coordinate supplement](../work/endpoint-resolvent-interface.md) derives the exact partner operator \(K\), squared-spin operator \(W\), \(0\le W_0\le K_0\le I\), and
\[
J^{-1}(I-T)^{-1}J=(I+W_0)^{-1}(I+K_0).
\]
The factor order, changing endpoint measure and centered cubic response remain explicit. This is a static source identity, not a proved renormalization map.

One further original-source cancellation is proved. If \(m_N(u)=E_{\pi_N}[(P_N1)(U,V)\mid U=u]\), then \(0\le m_N\le1\), and differentiation yields
\[
\delta_N''+2\delta_N'
=6D(f_N,f_N,a_Nf_N,a_Nf_N)
-4\delta_NE[(X_N')^2]
+4\operatorname{Cov}_{\nu_N}(m_N,a_N^2).
\tag{B17.2a}
\]
Every prime is a logarithmic-scale derivative and \(X_N=M_{f_N}\). The covariance on the right has no proved sign or integrable bound. The constant-probe derivative cancels a polarized term exactly; differentiating a general corrector still requires that term and the changing projection. No dissipation inequality is inferred.

The final coordinate supplement and [deterministic interface](../work/deterministic-scale-interface.md), ER33 and DI23–DI25, also prove an original Gaussian-path uniform bound. For the actual squared-spin form \(\langle r,W_Ns\rangle_{\nu_N}=E[X_N^2M_{f_Nr}M_{f_Ns}]\) and polarized form \(\langle r,C_Ns\rangle_{\nu_N}=E[X_NX_N'M_{f_Nr}M_{f_Ns}]\),
\[
C_N^2\le C W_N,\qquad
\|C_Nv_N\|_{\nu_N}^2\le C\delta_N(1-\delta_N),\qquad N\ge1,
\]
where \(v_N\) is the actual static endpoint corrector. The proof uses the nonnegative source \((|x|^2/N^2)f_N\) in DSS, keeps every finite-cutoff variance factor, and completes the forms in \(L^2(\nu_N)\). This controls magnitude without integrable decay and does not justify differentiating the entire moving-metric resolvent in operator norm.

### 2. Concentration does not choose the deterministic field law

The [scale-germ theorem](../work/sequence-scale-germ.md), with [complete review](../work/review-sequence-scale-germ.md), proves
\[
0\le E[Y_NY_M]\le C(N/M)^{1/2},\qquad 1\le N\le M,
\]
using the actual variance at each real width and the retained all-ratio susceptibility estimate. A positive dyadic Gaussian envelope extends the estimate to every real Schwartz Lipschitz cylinder.

For a fixed bounded such cylinder \(F_N\), define \(\mathcal A_{a,T}=T^{-1}\int_a^{a+T}F_{e^t}\,dt\). Its actual centered MGF satisfies
\[
E e^{s(\mathcal A_{a,T}-E\mathcal A_{a,T})}
\le e^{C_Fs^2/T}.
\tag{B17.3}
\]
Consequently a prescribed countable family has almost-sure deviation \(O_F(\sqrt{\log T/T})\) at every real \(T\to\infty\), for fixed starting point \(a\ge0\). The deterministic means \(E\mathcal A_{a,T}\) and unmixed \(EF_N\) are not proved convergent.

The complete countable record of \(Y_N\) over a dense subset of any open interval \((R,R+1)\) generates exactly the sigma-algebra of the radial shell sums \(A_m=\sum_{|x|^2=m}\sigma_x\). In particular it determines \(A_0=\sigma_0\), giving joint/product TV exactly \(1/2\). Analytic uniqueness is supplemented by a compact measurable inverse and a weighted \(\ell^1\) density proof of finite signed reconstruction. A fixed-sensitivity finite reconstruction has covariance at most \(C\sum_j\ell_jN_j^{-1/2}\) with \(\sigma_0\), so uniform accuracy costs total sensitivity at least \(c\sqrt R(1-e)\).

Every fixed bounded microscopic observable nevertheless becomes independent of each fixed bounded Lipschitz field cylinder in the stated covariance limit. No claim is made for arbitrary discrete widths accumulating only at infinity. The [deterministic interface](../work/deterministic-scale-interface.md) keeps local logarithmic continuity and bounded long-window signed averages separate from the missing uniform tail Cauchy property.

### 3. All fixed-order chain masses and the exact unproved remainder

The [higher-insertion manuscript](../work/higher-annular-insertion.md), [root review](../work/review-higher-annular-insertion-root.md) and source ledger prove, for every fixed \(r\), original critical chain mass \(c_{x,r}=1+O_r(1/L)\) and normalized near-root TV \(C_r|x-x'|/m\). The proof converts the two-chain mass and one-sided regular link bound into an absolute aggregate link error, then telescopes fixed-order products. It does not assume a higher-hit chain inequality.

The finite colored insertion keeps every retained-color exterior observation, source normalizer and prefix factor. Its \(r\)-th outer error is at most \(C_rM^{2r+1}/N\) after fixed-parameter free exhaustion. The multi-target gain is an alternating deletion difference over the actual partition of unhit components. A positive-probability homogeneous square record has \(H_2=-\tanh^4\beta\); negativity after the remaining records are averaged is not proved.

Ordinary powers contain positive repeated-scale mass at least \(1-(L)_r/L^r\). Sampling without replacement removes those collisions exactly and leaves the complete centered signed measure \(\mathscr R_{x,4}^\Gamma\), including chain-mass and colored-gain corrections. The required new estimate is
\[
\limsup_{\Gamma\uparrow\mathbb Z^3}
\sup_{0\le F\le1,\ F\text{ on a fixed finite exterior projection}}
|\mathscr R_{x,4}^\Gamma(F)|\le C_*/L^2,
\tag{B17.4}
\]
with one constant independent of all admissible geometry, roots, far endpoint, marker sets and projection. **B17.4 / HI43 remains open.**

If it holds, \(n\le N^{1/100}\), \(m=\lceil N^{1/40}\rceil\), \(M=\lfloor N^{1/12}\rfloor\) give the integrable conditional comparison
\[
\operatorname{TV}(\mu_{xp}|_{\mathcal E_N},\mu_{x'p}|_{\mathcal E_N})
\le C[(\log N)^{-2}+N^{-3/200}+N^{-1/4}].
\]
The unconditional exterior modulus remains the batch16 \(C/\log N\) theorem. Constant-test cancellation of the remainder is not a variation bound.

### 4. Exact-model limits of two proposed upgrades

The [full-count theorem](../work/full-current-boundary-source.md), [flow review](../work/review-full-current-boundary-source.md) and root current review show that revealing all counts on \(E(\Lambda_R)\) changes the exterior law to the actual deleted-edge current with source set \(A\triangle\partial k\). With \(P_R\) its number of interface sources,
\[
P(P_R<\epsilon_\beta R(2R+1)/2)
\le e^{-\epsilon_\beta R(2R+1)/8},
\qquad \epsilon_\beta=\frac{\tanh^4\beta}{1+\tanh^4\beta}.
\tag{B17.5}
\]
The bound is volume- and source-uniform and passes to the actual critical free current. New ports can arise from microscopic crossing loops. This excludes a direct reuse of a fixed-pair mixing theorem after full internal conditioning; it does not exclude a controlled alternative exploration.

The [native dipole proof](../work/native-dipole-translation.md), with [independent review](../work/review-native-dipole-translation.md), gives a nonnegative translation kernel whose matrix at three dipoles is
\[
\begin{pmatrix}c&c&d\\c&c&c\\d&c&c\end{pmatrix},
\qquad c=2G(Le_1)^2,\quad 0\le d\le2G(2Le_1)^2<c.
\]
Its vector \((1,-2,1)\) has negative quadratic form. The same direction embeds in the complete Gaussian pair \(L^2(\pi_N)\), with a possibly growing norm. The first nonzero spectator sector retains its mass \(z^2/(2M_N(z))\) and inverse-component factor \(2/3\). Coincident/shared marks are essential to this short resolved certificate, and no nonvanishing smooth-source contribution or sign of the radial covariance is inferred. The positive additive compression in B17.1 is fully compatible with this unrestricted negative direction.

### 5. New peer evidence, preservation and next estimate

The [peer audit](../work/review-peer-deletion-transport.md) reconstructs four complete deletion/screen/transport packages at the initial checkpoint. The four-source Hölder estimate was already proved in this unit and is not new input. The exact two-source deleted-field coupling and screened response retain their actual hole laws, original variances and revealed-history scope. The exchangeable/wire examples retain their nonhomogeneous finite-model limitations.

The [replica-deletion audit](../work/review-replica-deletion-iteration.md) separately inspects the later source. Its full replica-difference identity preserves a common random hole, the original source-square tilt and conditional independence. The scalar sixth-cumulant sign gives an annealed unnormalized fourth-defect factor four. Iteration controls \(m\) actual fresh-domain deletions when \(4^m\delta\to0\); it neither restores the older qualified linear-step claim nor proves a positive critical response.

The priority remains proving an exponent and a finite signed variance primitive, and making a determining family of actual unmixed field expectations Cauchy. The static endpoint compression has not been identified with a scale transition; its forcing and higher spectator sectors remain. HI43 is an explicit possible improvement of a remote-current input, whose transfer to the comparable-scale source law also requires proof.

No original obligation is closed. One exploratory floating-point finite gain search found no certified averaged counterexample; it is not proof evidence. Earlier mathematical executables and peer checkers were not run in this batch. Artifact checks verify declared byte identities, preserved historical content and write scope, separately from the analytical reviews.

## Sixteenth batch: full current mixing and a quantitative annular response

The [scope report](../work/review-sixteenth-batch-scope.md), [independent report review](../work/review-sixteenth-batch-report.md) and [source manifest](../input/sixteenth-batch-sources.json) record the nine principal proofs, the quantitative annular supplement, complete reviews and exact source archives. The initial checkpoint is \(\texttt{ddff5bbf64b1068af6b1abfe727342a64bf02927}\); a bounded source-resolved transport check uses \(\texttt{03a9bfc31af54729b01497f79235d6822eb4cde6}\). All 317 baseline own-unit files match the preceding publication before integration. Every original obligation above remains open.

### 1. Full joint integer-current mixing

For a fixed number \(s\) of independent original colors, each sourced color has one source in \(\Lambda_n\) and one outside \(\Lambda_N\). For sufficiently large \(N\) in the prescribed critical free state,

\[
\operatorname{TV}\big(\mathcal L(L_n,O_N),
\mathcal L(L_n)\otimes\mathcal L(O_N)\big)
\le C_s/\sqrt{\log N},
\qquad n\le N^{1/600}.
\tag{B16.1}
\]

Here the records contain every integer count, and \(O_N\) includes the entire exterior sigma-algebra. The [proof](../work/quantitative-current-mixing.md), [interaction review](../work/review-quantitative-current-mixing.md) and [root review](../work/review-quantitative-current-mixing-root.md) also give arbitrary far-endpoint local stability and the corresponding current-IIC limits. Arbitrary even sources are allowed in the finite folding lemma; the final mixing theorem still has at most one separated pair per sourced color and fixed \(s\).

The actual sourced annular costs are \(C(1+n)^2/m\) and \(CM^3/N\), in their separately stated source geometries. The outer estimate retains \(G(x,u)\), includes coincident boundary vertices and sums a two-dimensional surface convolution before using the lower bound \(G(x,u)\ge cM^{-2}\). Regular-scale concentration and an exact common good submeasure yield full TV. All finite-volume normalizers are retained. No alpha-mixing-to-TV inference or weak convergence of an infinite connectivity event is used.

The \(1/600\) window is a sufficient range for this joint argument. Earlier batch-fourteen full odd-source local limits already have larger windows; B16.1 is not presented as the first or largest local current-IIC window.

### 2. The old pair exterior modulus now has a rate

The [annular supplement](../work/quantitative-annular-deficit.md), independently [reviewed](../work/review-quantitative-annular-deficit.md), compares exactly the crossing-edge exterior in OA17 of [complete-odd-annular-bound.md](../work/complete-odd-annular-bound.md). A one-layer adjustment matches the new theorem's exterior convention.

The direct mixture gives a \(1/\sqrt{\log N}\) near-root response. The retained quadratic source comparison improves it: the exact source-component tail satisfies \(\rho_H(N)\le CH^3/N\), while \(g_*(H)\ge cH^{-2}\), hence

\[
\mathfrak m_n(N)
\le C\left[n/m+1/L+H^5/N\right]
\tag{B16.2}
\]

under the full regular-annulus and buffer hierarchy. For a fixed \(0<\nu<1/10\), take \(m=N^b\), \(H=N^a\), \(\nu<b<a/2\), \(a<1/5\), and \(L\asymp\log N\). This proves

\[
\mathfrak m_{\lfloor N^\nu\rfloor}(N)
\le C_\nu/\log N,\qquad 0<\nu<1/10.
\tag{B16.3}
\]

The source-tail denominator is not canceled or dropped. It accounts for two of the five powers of \(H\).

Substitution into OA24 gives a vanishing bound for the actual complete odd Taylor positive deficit with a sufficiently separated growing common buffer. The original \(H_{N,u}(z)\) denominator, far-event subprobability and complete source-order moment remain. The common buffer pays its full area; it does not retain the different proportional-buffer \(L^{-2}\) gain. This supersedes the previous batch's “no growing-window rate for this exterior modulus” status within the stated scale regime. B16.3 is not logarithmically integrable and does not estimate the signed Gaussian radial covariance.

### 3. Deletion and actual histories

The [relative-deletion potential](../work/relative-deletion-potential.md) retains deleted correlations and removes a spurious free-cut factor by exact exit summation. The [native-history proof](../work/native-history-forgetting.md), with [interaction](../work/review-native-history-forgetting.md) and [root](../work/review-native-history-root.md) reviews, averages with the original first-exit probability before expanding restored edges. The retained arbitrary near history does not acquire a discarded inverse amplitude.

The [finite-source reflection supplement](../work/finite-source-reflection.md), with [review](../work/review-finite-source-reflection.md), replaces a parity-chain diameter cost by an explicit \((1+\tanh\beta_c)^m\) old-core cost. Fixed old cores have logarithmically integrable forgetting; appropriately bounded logarithmic edge counts are also allowed. The sampled past remains the original past, and the comparison is only of its revealed continuation, not of all untested current counts.

The [mixing-normalization interface](../work/mixing-normalization-interface.md), fully audited in section 11 of the interaction mixing review, gives the actual finite-deletion ratio rate \(C/[d_B\sqrt{\log N}]\), with \(d_B\ge e^{-\beta_c|B|}\), under its source and support geometry. It also gives average conditional TV for an actual local history against the full remote counts. Under the original IIC, an individual zero-count event of probability \(p=d_Ba_B(x)>0\) retains \(1/(2p)\). A bounded edge-parity insertion gives the adjacent-source ratio and its limit one; summing microscopic ratios across the source cloud is still uncontrolled.

### 4. Selected vacuum replacement keeps its density and base

The [cycle proof](../work/vacuum-cycle-localization.md) and [review](../work/review-vacuum-cycle-localization.md) identify an exact conditional coloring kernel with ordered sources, selected index and original total fixed. The missing local cycle-image fraction has a \(D_N\)-weighted summable estimate. Its ordinary conditional consequence is an average of the conditional-kernel TV under the actual selected law; it uses the separately retained Binder bound and its stated template/radius restrictions, not a pointwise uniform estimate over all bases.

The [selected swap proof](../work/selected-vacuum-swap.md), independently reconstructed by [radial](../work/review-selected-vacuum-swap.md) and [root](../work/review-selected-vacuum-swap-root.md), instead compares a local vacuum template with a fresh original vacuum marginal while preserving the actual source list, selected index, entire sourced current and original vacuum exterior. Its density change is exactly \(\Delta\rho_I=-\Delta M_B\) on the far event. Complete two-switch and Taylor sums give

\[
D_N(z)\operatorname{TV}(Q_{N,z},Q^{\rm ind}_{N,z})
\le C_Zz^4N^{2\gamma-1/3},
\qquad 0\le\gamma<1/6
\tag{B16.4}
\]

for the stated \(N^\gamma\) template and buffer choice, \(0<z\le Z\). The fixed-template rate is \(N^{-1/3}\). Source-order and radial weights remain in the complete source law; only numerator majorants are broadened.

The factor \(D_N=z^2-zM_N'/M_N\) is essential. Existing lower bounds for it do not make the resulting upper-bound majorants summable after division. That failure of the bound does not prove failure of ordinary selected-TV convergence. The selected base marginal is exactly unchanged, so this result does not shrink its source-position covariance. The pair-Palm flow also has a different color-source allocation, which cannot be changed for a color-specific test by a total-only switching identity.

### 5. Reflected locality, convolution obstruction and finite certificates

The [reflected two-current proof](../work/reflected-two-current-locality.md), with [independent review](../work/review-reflected-two-current-locality.md), reconstructs the finite peer screen and derives double-vacuum arm \( \mathbf P^{0,0}(0\leftrightarrow\partial\Lambda_r)\le4dG(2re_1)\). It yields \(C/r\) in three dimensions and a full-count local/exterior vacuum coupling. Its four-dimensional \(C/r^2\) implication is a new consequence of that peer proof, stronger than the inspected primary's stated logarithmic upper bound; it is not attributed to the single-current primary theorem.

The [Gaussian convolution obstruction](../work/native-gaussian-convolution-obstruction.md), with [amplitude](../work/review-native-gaussian-convolution.md) and [root](../work/review-gaussian-convolution-root.md) reviews, proves \(B(g_D)/B(P_{2D}*g_D)\to0\) for constructed nonnegative sources in the original homogeneous model. The exact collision expansion and Lee–Yang estimates also give the stated normalized MGF order. Source profiles vary with \(D\); the result rules out a source-uniform monotonicity shortcut, not the original fixed Gaussian-flow or field-limit conjecture.

The [contact](../work/review-contact-transport.md) and [source-resolved](../work/review-source-resolved-transport.md) transport audits, checked in a [separate review](../work/review-transport-adoption.md), preserve finite Hall/intersecting-family certificates, exact source-resolved domination, the finite \(K_4\) strict gap and marked-law stability/localization. A positive critical geometric certificate is not supplied.

### 6. Precise remaining boundary

For every candidate \(\Delta\), the original fixed-power variance limit requires

\[
\log V_f(e^\tau)-(6-2\Delta)\tau
\]

to converge to a finite real number. The interface proves this necessity from full-sequence dilation and the required two-point covariance, including exclusion of homogeneous contact terms. No bound on its actual signed derivative or a cancellation giving its Cauchy property has been obtained.

The exact MGF radial equation still contains the source-position/sourced-exterior covariance under \(\Pi_{N,z}\), plus the already summable near/nonroot error, for example with \(s=d=\lfloor N^{1/3}\rfloor\). New local vacuum comparison preserves that base, and widely separated fixed-pair mixing has no proved density transfer to it. A comparable-scale estimate for this actual base and a convergent signed primitive remain the central normalization task. Full mixed-probe uniqueness, persistent non-Gaussianity, the OS conjunction and Möbius covariance remain separate obligations.

All work is analytical. The artifact report verifies exact file identities, preserved baseline, JSON and local links. No new or old mathematical checker, finite-current enumeration, peer fixture program or critical simulation was run.

## Fifteenth batch: remote deletion and the bounded exterior flow

The mathematical source checkpoint is `6a427f00b537682e2eef2cadf3c0a1dd7f38467f`, where all 265 own-unit files match the published fourteenth batch `b4652859f56093cb4059b90b97d005c819f54763`. The new proofs and their complete reviews are mapped in [fifteenth-batch-sources.json](../input/fifteenth-batch-sources.json). The [root scope report](../work/review-fifteenth-batch-scope.md), with [independent reporting review](../work/review-fifteenth-batch-report.md), preserves the original target and its remaining estimates. Every original obligation in the table above remains open.

### 1. A strict native first-exit flux and its history loss

With \(t=\tanh\beta_c\), \(g=G(e_1)<1\), and \(\lambda=(1-t)/(1-tg)\), the exact first-exit expansion gives

\[
G(0,z)=\sum_\delta r_\delta G^{K_\delta}(v_\delta,z),
\qquad
\varphi(S)\ge\Psi(S)=\sum_\delta r_\delta\ge\lambda^{-1}>1.
\]

The finite endpoint-independent prefix family retains traversed and tested-even edges and sums all integer counts. Unused-edge monotonicity and a leaf injection bound \(\Psi\) by the actual free-cut flux. The last-edge reweighting supplies the strict lower constant. For the ordinary local IIC,

\[
a_K(x)=\frac{\mu_{x\infty}(D_K)}{\mu_0(D_K)}
=\lim_{z\to\infty}G^K(x,z)/G(x-z),\qquad
\sum_\delta r_\delta a_{K_\delta}(v_\delta)=1.
\]

The loss equals \((1-\lambda)\Psi+\sum_\delta r_\delta(\lambda-a_{K_\delta})\). Its latter history term is not known to be small. In the PF27 regime \(R\ge6(n+1)\) and \(C_\kappa(n+1)R^{-\kappa}\le1\), absolute aggregate finite-target errors are at most \(C_\kappa n^2R^{-\kappa}\), every fixed \(0<\kappa<1/3\). This gives \(n\le R^\delta\), \(\delta<1/6\); relative errors allow \(\delta<1/3\), with both PF27 conditions eventually satisfied. Neither is a comparable-scale estimate. See [first-exit-flux-history.md](../work/first-exit-flux-history.md) and [review-first-exit-hardy-potential.md](../work/review-first-exit-hardy-potential.md).

### 2. A deletion potential and a quantitative remote-prefix comparison

The [potential proof](../work/finite-deletion-potential.md) establishes for arbitrary finite \(K\subset L\)

\[
0\le a_K(x)-a_L(x)
\le\beta_c\sum_{uv\in L\setminus K}[G(x-u)+G(x-v)].
\]

It proves positivity precisely for roots in infinite deterministic components after deletion, including every admissible cubic exit branch. It also gives the exact history-dependent single-edge response. All derivatives are finite-volume derivatives, followed by fixed-set free exhaustion and the fixed-root far-endpoint limit.

The [remote-prefix theorem](../work/remote-deletion-prefix-variation.md), separately [reviewed](../work/review-remote-deletion-prefix-variation.md), compares the IIC prefix law with the same IIC conditioned only on a remote zero-edge set \(K\):

\[
\operatorname{TV}(p^K,p)
\le\min\{1,C|K|(1+\rho)/(1+R)\},\qquad R\ge2(\rho+1).
\]

The conditioning must have positive probability; every potentially tested edge of the radius-\(\rho\) window avoids \(K\). The bound includes the actual integer counts on tested edges but does not append untested or exterior counts. The proof uses \(d_{K\cup L}/(d_Kd_L)\ge1\) and compares only \((p-p^K)_+\), so no branch-probability inverse occurs. For \(|K|\le C(n+1)^3\), \(n\le R^\delta\), \(\rho\le R^\eta\), it is power-small and logarithmically integrable when \(3\delta+\eta<1\).

A full accumulated path history has a recent part at the current root. If that part \(B\) is retained, the analogous normalized loss has a factor \(1/a_B(x)\). No uniform bound for that growing-history quantity is proved. Remote conditioning alone is not the actual full-history transition.

### 3. The complete selected derivative and its summable replacement error

For the exact Gaussian source and the complete even spectator Taylor law, the pair probability \(\Pi_{N,z}\) and the bounded wired-window exterior count \(b_{u,s}\) satisfy

\[
\partial_{\log N}\log M_N(z)
=-z^2\operatorname{Cov}_{\Pi_{N,z}}
(a_N(u),b_{u,s}\mathbf1_{\mathsf F_{u,d}})+\varepsilon_N(z),
\]
\[
|\varepsilon_N(z)|\le C_Zz^4
\left[(1+d)^3/N^3+(1+s)^2\chi_N/N^3\right].
\]

The full source occurrences, original selected index and original integer total are retained. The auxiliary partner is not a new argument of an original observable. Root-excluded two-switch counting includes coincident positions; its full Taylor sum removes the apparent source-order denominators. Centering uses the exact lattice variance. The native \(\chi_N\le CN^2\) makes the error logarithmically integrable for \(s=N^\beta\), \(\beta<1/2\), \(s\le d=N^\alpha\), \(\alpha<1\). The [proof](../work/pair-palm-signed-flow.md) and [review](../work/review-pair-palm-signed-flow.md) state the precise logarithmic endpoint alternatives too.

The root scope report additionally derives the exact unlocalized identity with \(1-1/K_u\) and no replacement error. This is an algebraic diagnostic of the existing switch. The new result is the growing-window exterior replacement and its summed nonroot cost; no new mixing rate follows just from boundedness.

### 4. Complete odd annular response and the actual exterior modulus

The [odd annular bound](../work/complete-odd-annular-bound.md), with [independent root reconstruction](../work/review-complete-odd-annular-bound.md), bounds the actual \(H\)-normalized AD35 positive deficit before averaging over all odd orders. It retains source occurrences, a third source-order moment, the pair exterior discrepancy \(\mathfrak m_{2R_j}(s_j)\), microscopic root-ratio error, and boundary term \((1+s_j)^2(D-s_j)^{-\kappa}\). Proportional geometric buffers retain the \(M^2/L^2\) area gain; a common large buffer does not. There is no proved growing-window rate for the exterior modulus. This is distinct from signed macroscopic source-position cancellation.

### 5. A capped interaction and the exact local color kernel

The [interaction theorem](../work/total-fiber-capped-interaction.md), independently [reviewed](../work/review-total-fiber-capped-interaction.md), proves

\[
\Theta-\delta=\int(1-e^{-L})\,d\nu
\asymp\int\min(L,1)\,d\nu,
\quad L=\log\mathfrak R\ge0,\quad\nu(1)=1-\delta.
\]

On an actual finite free cubic box,

\[
L(S,T)\le
\frac{2\beta+144\beta^2}{\tanh^2\beta}
\sum_{x\in S,y\in T}G_\Omega(x,y)^2.
\]

This random sum concerns complete component vertices. Its capped average is not known to decay. The peer's growing-degree family invalidates a uniform unrestricted second-moment route but is not a cubic critical counterexample.

Given the actual surplus-selected total, its vacuum color has the exact even-strand kernel. Its local restriction depends on the genuine outside connectivity partition and, for nonempty first-color sources, source parities. A one-edge parity score becomes a bridge observable; localization leaves the actual biased detour event. Raw complete-source/cloud and near-selected tails are integrable after multiplication by the native \(D_N\). The common-submeasure comparison keeps the actual exterior marginal, but its overlap deficit and macroscopic source-position term remain unestimated.

### 6. Source decisions, remaining primitive and verification

The [Hardy audit](../work/review-critical-bubble-hardy-input.md), [annular/three-port audit](../work/review-annular-annealed-input.md), and [interaction-source audit](../work/review-interaction-source.md) read the specified new peer author and review proofs in full and preserve exact hypotheses. Their ledgers distinguish direct full reads, partial auxiliary reads, retained deep theorems, and analytical reconstructions of reported finite examples. Twenty distinct peer source objects have byte-identical copies in this unit's input archive. Primary versions and actual proof scopes are recorded separately.

The pure-power variance still requires a finite real limit of

\[
\int_{N_0}^N(k_R-\kappa_0)\,\frac{dR}{R},
\qquad\kappa_0=3-\Delta_\sigma\in(2,5/2).
\]

For the single Gaussian probe, the summable error above reduces convergence of \(\log M_N(z)\) to the Cauchy property of the signed pair-covariance primitive. That estimate has not been proved. A determining mixed-probe family, fixed normalization, persistent non-Gaussianity and the final conformal hierarchy remain additional obligations.

No mathematical executable, current enumeration, critical simulation, fitting or source-order experiment was run. Metadata checks and exact remote readback verify preservation, not infinite-volume mathematics. Four overview files are updated while earlier proof bytes and every other unit are preserved. The source checkpoint and the eventual fresh publication parent have distinct roles.
## Fourteenth batch: quantitative complete sources and the signed-flow boundary

The mathematical input was pinned first at 9996b6f663059cc14f1e9d1d6adf0dee2839449c, with all 203 own-unit files unchanged from the published thirteenth batch. Complete late proof audits were made at ebfb540c78310f8b4ed4da2ea20fb96508fa8633. The final bounded source screen at 8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61 records the concurrent critical-annulus overlap and the corrected odd-source annular defect. A fresh remote parent is used for publication without changing unrelated paths. The exact file versions, full versus section reading scopes, revisions and independent reviews are retained in [fourteenth-batch-sources.json](../input/fourteenth-batch-sources.json).

All original obligations in the table above remain open. The new results below do not assume a critical exponent, regular variation or a persistent Binder lower bound unless explicitly marked.

### 1. Native past-record inequality

For
\[
H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},\qquad
\mathcal M_a(N)=\max_{1\le R\le N}H_R/R^a,
\]
the actual critical covariance satisfies
\[
H_N^{2a-1}\mathcal M_a(N)\ge c_aN^{2a}\qquad(a>1).
\]
The proof retains the nonlinear \(\min(1,Du^a)\) in the exact radius-memory integral and controls its ultraviolet head separately. At \(a=3/2\), \(y_N=H_N/N^{3/2}\) obeys \(y_N^2\max_{R\le N}y_R\ge c\). If \(\alpha_-\) and \(\alpha_+\) are the lower and upper logarithmic exponents of \(H_N\), then
\[
\frac32\le\alpha_+\le2,\qquad
\frac2{\alpha_-}+\frac1{\alpha_+}\le2.
\]
For \(1<a\le2\), the additional assumption \(H_N=o(N^a)\) gives \(H_N/N^{2a/(2a-1)}\to\infty\), by keeping a fixed earlier head and then sending it to infinity. Neither the exponent limit nor an amplitude limit follows.

Proof: [gaussian-amplitude-record.md](../work/gaussian-amplitude-record.md). Complete independent reconstruction: [review-gaussian-amplitude-record.md](../work/review-gaussian-amplitude-record.md).

### 2. Finite-volume Green localization cannot supply the native critical flux for free

The natural killed finite-volume version of the earlier massive Green comparison obeys
\[
\sum_{\partial_E\Lambda_n}C_*^{\Lambda_n}(0,u)
\le\frac{15}{2}\frac{H_*(n)}{n^2}.
\]
The proof uses the exact killed-walk exit transform and the matching Gaussian resolvent lower bound. The native critical Ising sum is at least \(1/\tanh\beta_c\), so any proposed domination must lose at least \(c n^2/H_*(n)\). A fixed normalization of the finite diagonal does not remove this loss. The Neumann version instead retains a zero mode and, under the stated small-mass divergence, a noncommuting cutoff limit; the singleton case is explicit.

This concerns a specified comparison family and its chosen localization. It identifies a finite-volume compatibility condition missing from the bulk covariance example, without asserting a counterexample to critical Ising or excluding every other comparison family.

Proof and review: [green-localization-critical-flux.md](../work/green-localization-critical-flux.md), [review-green-localization-critical-flux.md](../work/review-green-localization-critical-flux.md).

### 3. A logarithmic number of critical regular annuli for every \(\gamma>3/2\)

For every fixed \(\gamma>3/2\), there are common constants and a threshold \(Q_\gamma\) such that, for every \(Q\ge Q_\gamma\) and \(1\le r\le Q^{1/\gamma}\), at least \(c_\gamma\log(Q/r)\) dyadic radii in \([r,Q/2]\) satisfy P1--P4. A fixed separation factor costs only a fixed fraction of this count.

The proof combines \(\chi_R\ge cR^{4/3}\), \(\chi_R\le CR^2\) and one all-ratio sliding inequality. The exponent
\[
a_\gamma=(4\gamma/3-2)/(\gamma-1)>0
\]
forces sufficient multiplicative growth between the moving endpoints. The good-block construction keeps both endpoint losses; \(\log(Q/r)\ge(1-1/\gamma)\log Q\) absorbs the fixed loss uniformly. Positive quadratic transverse transfer, MMS, enlarged annular geometry and an explicit near/far path split prove all four regularity properties. The exterior drop covers every farther point.

For a selected regular \(R\le N\),
\[
G(Re_1)\asymp\chi_R/R^3,\qquad
\frac{\chi_N/N^3}{G(Re_1)}\le C_\gamma R/N.
\]
The second estimate retains the actual susceptibility denominator and is the crucial field-perturbation cancellation. No regularity of a ghost graph is assumed.

The new own proof and complete independent review are [critical-regular-annulus.md](../work/critical-regular-annulus.md) and [review-critical-regular-annulus.md](../work/review-critical-regular-annulus.md). The primary general abundance theorem retains its \(\gamma>2\) premise. A later-read peer independently proves the same critical improvement; its complete [overlap audit](../work/review-concurrent-critical-annulus.md) records that agreement and its distinct pair-current consequence without a priority claim.

### 4. Quantitative local IIC convergence for the entire odd Taylor source

With the native variance-one Gaussian source \(f_N=V_N^{-1/2}w_N\), the full odd Taylor probability retains every ordered occurrence, the original factor \(1/m!\), the parity-source current, and the denominator \(H_{N,x}(z)=\langle\sigma_x\sinh(zf_N\cdot\sigma)\rangle\). Write \(\mathsf Q_{N,x}^z\) for the first-current marginal.

For every fixed \(A,Z>0\) and \(0<\delta<1/3\),
\[
\sup_{\substack{\|x\|_\infty\le AN,\ 0<z\le Z\\1\le n\le N^\delta}}
\operatorname{TV}\!\left(
\mathsf Q_{N,x}^{z}|_{E(x+\Lambda_n)},
\mu_{x\infty}|_{E(x+\Lambda_n)}
\right)
\le C_{A,Z,\delta}(\log N)^{-1/2}.
\]
This is an unconditional native statement for real \(N\) sufficiently large. It includes fixed positive tilt and every integer edge count. Tensoring with a common independent ordinary vacuum gives the same conclusion for that two-color local observation.

The complete source is represented by the pair \(\{x,g\}\) on an augmented finite graph. A restricted switch and a one-law two-hit estimate compare it to an annular pair mixture. A second finite Eulerian switch transfers every ghost strand between two differently normalized pair products while preserving both ordinary inner colors. The exact mass ratio is \(G(x-v)M/C_{xv}\). Ordinary boundary hits and direct ghost entries have separate bounds, with their respective \(M\) and \(H_v\) decrement denominators.

For a family of \(L\) ordinary regular annuli between \(r\) and \(M/2\), the resulting bound is
\[
C\,[L^{-1/2}+\sqrt{M/N}+n^2/r].
\]
Choose \(2\delta<\alpha\), \(\gamma\alpha<\beta<1\), \(\gamma>3/2\), and \(r=N^\alpha\), \(M=N^\beta\). This is feasible precisely in the stated open range; the selected family has \(L\ge c\log N\).

The volume limit is taken with source cutoff fixed, then the cutoff is removed with the original \(V_N^{-1/2}\), and only then are complete Gaussian profile bounds used. The second moment is an iterated upper limit of finite variances. No global connectivity-event convergence or infinite-strand switch is assumed. Local full-count kernels are exactly the source-independent parity-conditioned Poisson kernels.

Proof: [full-taylor-ghost-annulus.md](../work/full-taylor-ghost-annulus.md). Complete independent review: [review-full-taylor-ghost-annulus.md](../work/review-full-taylor-ghost-annulus.md). Separate finite reconstruction: [review-ghost-field-removal.md](../work/review-ghost-field-removal.md).

### 5. Complete-source polynomial density and both divergence orientations

The far local odd source subprobability keeps its original root denominator. For \(R\le bN^{1/36}\), its density \(F\) relative to the local IIC law satisfies
\[
c_ZR^{-35}\rho_{\rm lin}\le F\le C_{A,Z,b}R^{35}.
\]
This uses the fully audited finite-cube polynomial boundary comparison, coefficientwise partial pairing of the entire Taylor series, and reverse Simon--Lieb with its original normalization. Boundary products and every occurrence factorial are retained.

For \(p=E_\pi F\), \(\Delta=1-p\), define the repaired law \(\widetilde q=(F+\Delta)\pi\) and the far-conditioned law \(q^{\rm cond}=(F/p)\pi\). At \(d=R=(\log N)^\zeta\), \(0<\zeta<1/70\), one has \(p,\rho_{\rm lin}\to1\) and, combining the new TV theorem with the density bounds,
\[
\chi^2(\widetilde q\Vert\pi)+\chi^2(\pi\Vert\widetilde q)
+\chi^2(q^{\rm cond}\Vert\pi)+\chi^2(\pi\Vert q^{\rm cond})
\le C(\log N)^{35\zeta-1/2}+o(1)\to0.
\]
Both relative-entropy directions converge as well. The elementary bounds use one upper-density or inverse lower-density factor per direction.

The actual unconditioned law has a positive finite-\(N\) singular part: its one-label list at the root gives even root parity, while the IIC has odd root parity. The divergence conclusion therefore concerns exactly the repaired and conditioned laws. The earlier abstract growing-window modulus condition in the density manuscript remains a retained conditional route; the ghost proof gives a different unconditional route for this marginal, without quantifying the joint inner/exterior modulus itself.

Proof, complete review and source audit: [full-taylor-polynomial-density.md](../work/full-taylor-polynomial-density.md), [review-full-taylor-polynomial-density.md](../work/review-full-taylor-polynomial-density.md), [review-finite-cube-source-adoption.md](../work/review-finite-cube-source-adoption.md).

### 6. Full selected-surplus source separation

The complete even source law has the actual selected index and both currents, weighted by \(c_I-2\), with mass \(W_f=M_fD_f\). For a nonnegative ordered kernel \(b\),
\[
W_fE_{\mathcal R_{f,z}}L_b^I
\le z^4M_fC_b(f),\qquad
L_b^I=\sum_{j\ne I}b(p_I,p_j),\quad
C_b(f)=\sum_{x,y}b(x,y)f_xf_y(Gf)_x(Gf)_y.
\]
This coefficient has no removable covariance decoration. The all-pair inequality instead retains
\[
W_fE L_b\le z^2A_b(f)W_f+
z^4(4+z^2v_f)M_fC_b(f).
\]
The surviving \(v_f\) is the actual widened variance. Every statement sums all Taylor orders and includes repeated positions.

With the complete order/cloud weight, normalized all-pair bad events are logarithmically integrable at radii \(N^\alpha\), \(\alpha<2/3\); actual selected-occurrence bad events have the larger range \(\alpha<3/4\). The logarithmic endpoint and adaptive radii are explicit in the [proof](../work/complete-source-separation.md) and [review](../work/review-complete-source-separation.md). These conditional full-record laws retain their actual current bias; no uniformly selected replacement mark is used.

### 7. Marked local domination and the larger raw-flow truncation range

The actual far-selected local law, including the selected position and both full inner current arrays, is dominated by \(CR^{35}/B_N\) times a chosen Gaussian-position/vacuum/IIC reference for \(R\le bN^{1/36}\). The surplus weight is bounded pointwise before current factorization. The reference's position marginal is not the true selected marginal. A normalized surplus local mixing statement does not follow.

The [marked proof](../work/marked-source-local-comparison.md) and its [complete review](../work/review-marked-source-local-comparison.md) keep the precise repair \(\widetilde q=q^{\rm far}+\delta\Pi\). Its entropy bound is
\[
35\log R+\tfrac34\log N+\log\log(2+N)+C.
\]
For the conditioned law the exact bound is \(\log(K/p)\); the displayed leading form requires a far radius for which its bad-event probability tends to zero. The original finite-\(N\) marked law has a parity-singular component.

For the native scale equation, the unnormalized selected-index coefficient is stronger. With \(g=V_N^{-1/2}w_{\sqrt2N}\), \(s=e^\theta z\),
\[
D_fE_{\mathcal R_{N,z}}\!\left[e^{\theta m+Q_N/4}L_b^I\right]
\le s^4\frac{M_g(s)}{M_f(z)}C_b(g).
\]
The exact equality \(D_f/W_f=1/M_f\) cancels the original mass. No Binder estimate is used. Consequently
\[
\begin{aligned}
\partial_{\log N}\log M_N(z)
&=-D_f(z)E_{\mathcal R_{N,z}}\!\left[
\left(|p_I|^2/N^2-k_N\right)\mathbf1_{\{L_d^I=0\}}\right]+e_{N,z},\\
|e_{N,z}|&\le C_Zz^4(1+d)^3/N^3.
\end{aligned}
\]
The error is absolutely integrable in \(dN/N\) for every \(d=N^\alpha\), \(\alpha<1\), or \(d=N/\log(2+N)^\gamma\), \(\gamma>1/3\). In this enlarged range the far term must retain its original subprobability mass; its probability is not asserted to approach one. The event is not differentiated.

The same exact cancellation makes every inverse-distance selected interaction with exponent \(p>0\) logarithmically integrable after multiplication by \(D_f\). Without that prefactor the retained sufficient threshold is \(p>3/4\).

### 8. The precise remaining estimate and the source boundary

A finite nonzero pure-power Gaussian amplitude needs a finite real limit of
\[
\int_{N_0}^{N}(k_R-\kappa)\,\frac{dR}{R}
=\frac12\log\frac{V_N/N^{2\kappa}}{V_{N_0}/N_0^{2\kappa}}
\]
for an appropriate \(\kappa=3-\Delta_\sigma\). The new record bound supplies no such Cauchy estimate.

The complete source center identity leaves
\[
\int D_N(z)[3\mathfrak a_N(z)+\mathfrak j_N(z)-k_N]\,\frac{dN}{N},
\qquad \mathfrak a_N=E(1/m),\quad\mathfrak j_N\ge0,
\]
up to a previously controlled exponentially integrable term. The near-selected part is now removable with the error above; the remaining signed far part has no established Cauchy bound. The available \((\log N)^{-1/2}\) local majorant is not integrable in \(dN/N\), and it carries no first-order spatial or surplus centering.

The [late pair audit](../work/review-growing-window-pair-iic-adoption.md) retains the original pair theorem's \(\delta<1/12\) range and exactly the fixed-family IIC estimate used here. The subsequent [concurrent annulus audit](../work/review-concurrent-critical-annulus.md) records the independently upgraded peer pair range \(\delta<1/9\). The [pin-flux audit](../work/review-local-pin-flux-adoption.md) keeps the actual nonnegative local-star subtraction and proves why its optimized global positive norm has the same radius power. The [odd-source deficit audit](../work/review-concurrent-odd-source-deficit.md) keeps the sourced-component correction and its remaining compensated observable separate from the fully summed ghost marginal.

The odd-source audit and its [independent reconstruction](../work/review-concurrent-odd-source-consequence.md) additionally prove, under their fixed separated regular-annulus hypotheses,
\[
\limsup_\Gamma\operatorname{Var}U^\Gamma
\le\mathcal D_P+\frac{Ck}{L}
+C_\kappa k\binom{k}{2}\frac{M^3D^{-\kappa}}{\chi_ML^2}.
\]
Here \(D\) is the distant-port scale, distinct from the Gaussian width \(N\), and \(C_\kappa MD^{-\kappa}\) is small. The bound retains the actual susceptibility and exposes every dependence on the number \(k\) of distinct odd ports. Complete Taylor moments average all polynomial source factors with the original \(H\) denominator. Every nearby occurrence, including a parity-canceling repetition, is kept in the bad subprobability. The remaining positive deficit is a source-wise reciprocal-annular-mean defect; smoothness after summing all sources does not upper-bound its positive-part average. An exact finite joint-test identity also retains the branch covariance of a local test with the original total.

None of those finite or local results identifies the full marked signed expectation with a nonnegative operator or a decaying first-order score. Even convergence of the displayed Gaussian one-observable MGF family would leave the complete mixed test-source law to identify. The scale-uniform non-Gaussian anchor, the fixed-power final field, and its OS/Möbius properties therefore remain unresolved.

The [batch scope review](../work/review-fourteenth-batch-scope.md) records every final qualification and correction. No mathematical executable or numerical critical simulation was run in this batch; the metadata report checks artifact identity only. Earlier accepted proofs and their historical status are retained below.

## Thirteenth batch: variance occupation and the complete source cloud

The mathematical work starts from e9edc94d1622c33f8b807ad1bb9c20044298184e; all 156 own-unit files were verified against that checkpoint. Additional source proofs at c882646881acb955432c44993722077877b489c8 received separate complete inspections. Publication uses a refreshed remote parent and preserves every unrelated path. Exact read scopes, frozen versions, independent reviews and the final checkpoint screen are recorded in [thirteenth-batch-sources.json](../input/thirteenth-batch-sources.json).

The original obligations in the table above all retain their stated open status. The following native theorems and comparison constructions sharpen the route and its boundary.

### 1. Unconditional lower logarithmic density up to \(2/3\)

Let \(H_N=\sum_xG(x)e^{-|x|^2/(4N^2)}\), \(t=\log N\), \(y(t)=e^{-3t/2}H_{e^t}\), and \(a(t)=e^{-2t}H_{e^t}\). The complete all-ratio infrared comparison gives \(a(u)\le C_Aa(t)\) for \(u\ge t\). Define

\[
A(t)=\sup_{u\ge t}a(u),\qquad Y(t)=e^{t/2}A(t).
\]

The supremum need not be attained. One has \(a\le A\le C_Aa\), \(-2\le(\log A)'\le0\) almost everywhere, and hence \(-3/2\le(\log Y)'\le1/2\). On a fixed tail interval, a fixed memory head can be chosen so that \(W'=Y-W/2\), \(W\ge Y\), and \(YW\ge c_*>0\).

Choose \(0<\eta^2/c_*<1/2\). On \(Y\le\eta\), \((\log W)'\le-b_\eta\), where \(b_\eta=1/2-\eta^2/c_*\). A complete excursion above \(\eta\), of duration \(D\), satisfies

\[
Y(a+r)\le\eta\min(e^{r/2},e^{3(D-r)/2}),
\qquad
\log W(a+D)-\log W(a)\le D/4.
\]

The exact integration gives no additive cost per excursion. Countable excursions and both endpoint pieces are handled through absolute continuity. Therefore

\[
\underline d\{t:Y(t)>\eta\}
\ge\frac{1/2-\eta^2/c_*}{3/4-\eta^2/c_*}.
\]

Letting the threshold be sufficiently small, and returning to the exact lattice variance, proves

\[
\forall\,0<\rho<2/3\quad\exists\,a_\rho>0:
\qquad
\underline d_{\log}\{N:V_N\ge a_\rho N^{9/2}\}\ge\rho.
\]

For example \(\eta^2/c_*=1/8\) gives density \(3/5\) at a corresponding fixed threshold. This improves the previous \(1/4\) range. Neither the endpoint at one threshold nor an eventual lower bound is proved. The density still cannot be intersected with the old \(1/8\) response set on the basis of the two separate density bounds.

Proof: [variance-density-envelope.md](../work/variance-density-envelope.md). Independent review: [review-variance-density-envelope.md](../work/review-variance-density-envelope.md), including a fixed-Fourier-cube verification of the sliding infrared prefactor.

### 2. What the covariance comparison establishes

The [scalar construction](../work/envelope-information-boundary.md) has exact rising, falling and recovery cycles. Its memory satisfies the same displayed barrier, every fixed positive normalized threshold has logarithmic density \(2/3\), and its amplitude has lower limit zero and upper limit infinity.

Two explicit lattice realizations of the corresponding covariance estimates are retained. The [product-exponential kernel](../work/positive-lattice-covariance-boundary.md) has an analytic Gaussian transform and coordinate covariance reflection positivity. Its actual mixture fails diagonal reflection positivity, as shown by a three-point negative Gram form. The [massive Green kernel](../work/massive-green-covariance-boundary.md) repairs that deficiency by taking

\[
G_*(x)=
\frac{\sum_ja_j(R_j^{-2}-\Delta)^{-1}(0,x)}
{\sum_ja_j(R_j^{-2}-\Delta)^{-1}(0,0)}.
\]

Its single-mass Gaussian sums obey \(H_R(N)\asymp\min(N^2,R^2)\), with exact end limits \(H_R(N)/N^2\to2\) when \(N/R\to0\), \(N\to\infty\), and \(H_R(N)/R^2\to1\) when \(R/N\to0\). These facts follow directly from the continuous-time walk representation, its Fourier transform and its second moment.

The fixed positive mixture preserves positive definiteness, all specified coordinate and diagonal lattice covariance reflection forms, the displayed MMS and Fourier monotonicities, ordinary/sliding infrared bounds, and

\[
q_*(n)[\chi_*(4n)+nJ_*(4n)]\ge c>0.
\]

It also has the scalar susceptibility growth, axial logarithmic exponent \(-3/2\), the associated strict axial growth, and a divergent bubble. Nevertheless, for every fixed \(\lambda>1\), two scale sequences satisfy

\[
H_*(\lambda N_j)/H_*(N_j)\to\lambda^2,
\qquad
H_*(\lambda N'_j)/H_*(N'_j)\to1.
\]

Its variance has logarithmic exponent \(9/2\), without any positive finite pure-power amplitude. The [complete Green review](../work/review-massive-green-covariance-boundary.md) and [second geometry review](../work/review-massive-green-geometry.md) independently verify the reflection geometry, all crossover estimates and the actual ratio limits.

The comparison is about the listed covariance conditions. No unit-spin Ising Gibbs specification or random-current/four-point structure has been constructed. The result rules out deducing regular variation from that collection alone; it does not rule out sharper native two-point estimates or the original Ising conjecture.

### 3. Exact source order and the center contribution

For the actual selected-surplus law \(\mathcal R_{N,z}\), keep the full ordered list, two currents and index. Its unnormalized mass is

\[
W_N(z)=M_N(z)\mathscr D_N(z)=z^2M_N(z)-zM_N'(z).
\]

The canonical scalar product \(M=e^{\gamma z^2/2}\prod_j(1+p_jz^2/2)\), \(\gamma+\sum p_j=1\), gives an exact mixture for the integer order:

\[
m\mid J
\ \stackrel{\mathrm{law}}{=}\
4+2\operatorname{Pois}(\gamma z^2/2)
+2\sum_{k\ne J}\operatorname{Bernoulli}
\!\left(\frac{p_kz^2/2}{1+p_kz^2/2}\right),
\]

where \(P(J=j)\) is proportional to \(p_j^2/(1+p_jz^2/2)\). Thus \(m\le_{\rm st}4+2\operatorname{Pois}(z^2/2)\). This identity is for the order variable only.

Condition on \(m\), all relative positions and the selected index. The common center has an exact discrete Gaussian law on a translated lattice, with variance parameter \(N^2/m\). Its nonzero discrete mean is retained. The [center proof](../work/full-source-gaussian-center.md) yields

\[
\mathfrak q_N(z)=3\mathfrak a_N(z)+\mathfrak j_N(z)+\epsilon_N(z),
\quad \mathfrak j_N\ge0,\quad
|\epsilon_N(z)|\le C_Ze^{-cN},
\]

\[
\mathfrak a_N(z)=E(1/m)=W_N(z)^{-1}
\int_0^zW_N(s)\frac{ds}{s}
\ge h(z)=\frac{z^2-2+2e^{-z^2/2}}{z^4}.
\]

The source-order tail controls the small-width discrete centers after normalization, without a \(B_N^{-1}\) cost. The zero-tilt \(3/4\) center bound was already retained; the new result covers the complete positive-tilt source.

### 4. Complete cloud tails and weighted four-label comparison

Let \(Q_N=\sum_i|p_i|^2/N^2\), and enlarge the source to \(g_N=V_N^{-1/2}w_{\sqrt2N}\). A positive Gaussian convolution supplies \(v_{g_N}\le D^2\), \(B_{g_N}\le D^4B_N\), with one fixed \(D\). For an arbitrary positive source the correct mass is
\[
W_g(z)=z^2v_gM_g(z)-zM_g'(z).
\]
Keeping \(v_g\) is essential. The exact complete-list identity is

\[
E_{\mathcal R_{N,z}}e^{\theta m+Q_N/4}
=\frac{W_{g_N}(e^\theta z)}{W_{f_N}(z)}.
\]

For each fixed finite \(Z>0\) and fixed finite \(\theta\ge0\), the scalar upper bound and the original surplus lower bound cancel \(z^4B_N\) and prove a uniform finite bound for \(N\ge1,\ 0<z\le Z\). The [tail proof](../work/full-list-gaussian-tail.md) therefore controls all labels, the diameter and centered cloud, including order-weighted moments. There is no regular-variation or Binder-rate assumption.

The [four-label supplement](../work/uniform-four-label-endpoint.md) uses the exact quartic coefficient. Conditional on \(m=4\), the complete law equals \(\mathcal R_{N,0}\) for every \(z>0\), and
\[
\operatorname{TV}(\mathcal R_{N,z},\mathcal R_{N,0})
=P_{\mathcal R_{N,z}}(m>4)\le1-e^{-z^2/2}.
\]
Subtracting the quartic coefficient from \(W_{g_N}(e^\theta z)\), with its true variance, further proves
\[
\int e^{\theta m+Q_N/4}
|d\mathcal R_{N,z}-d\mathcal R_{N,0}|
\le C_{Z,\theta}z^2.
\]
Thus \(|\mathfrak q_N(z)-\mathfrak q_N(0)|\le C_Zz^2\), uniformly in \(N\). This is a small-tilt theorem, not an \(N\to\infty\) shape limit or a log-scale-integrable error at fixed tilt.

The [complete center/tail review](../work/review-complete-source-center-and-tail.md) independently verifies both main manuscripts and the original unweighted endpoint observation. It also shows that the particular exponential heat error needs only the elementary \(B_N\ge cN^{-9}\), rather than the sharper retained Binder rate. The [endpoint review](../work/review-uniform-four-label-endpoint.md) verifies the weighted strengthening.

### 5. Native complete Taylor local current laws

The [local theorem](../work/full-taylor-local-current-limit.md) sums the entire odd rooted Taylor law. Its order distribution has uniformly bounded moments, and its near-root occurrence count obeys, for \(|v|\le AN\),
\[
P(L_{v+\Lambda_d}>0)
\le C_{A,Z}\left[\frac{\chi_d}{\chi_N}
+\frac{(1+d)^3}{N^3}\right].
\]
All occurrences, including repeated labels canceled from the source boundary, are counted. The fixed-odd colored comparison is applied only after this event is removed, and its polynomial source-cardinality costs are averaged without dividing by the far-list probability. With \(d=\lfloor\sqrt N\rfloor\) and an intermediate \(R=d^{\kappa/4}\), \(0<\kappa<1/3\), the moving-root local current converges to the translated root IIC, uniformly in bounded positive tilt. The pair-current moduli remain qualitative.

For the even ensemble the exact identity \(E c_y=z\ell_N(y)m_{N,y}(z)\le z^2\ell_N(y)^2\), followed by a source-component color exchange, gives
\[
\operatorname{TV}(\mathcal R_{v+\Lambda_r}(n_{\rm sourced}),
\mathcal R_{v+\Lambda_r}(n_{\rm vacuum}))
\le Cz^2\left[\frac{(1+r)^3}{N^3}
+\frac{(1+r)^2\chi_N}{N^3}\right].
\]
The record contains the complete single-current components meeting the window, their integer counts and incident zero edges. It does not erase the separate occurrence list or compare whole IIC component records. Fixed current-count moments converge by parity-Poisson exponential uniform integrability.

The bounded spin-toggle scores then give the stated pointwise positive-tilt local odd response with the already constructed coefficient \(\ell(F)\). The older strong projection of all fixed local spin fields remains an earlier theorem. Reviews: [complete Taylor limit](../work/review-complete-taylor-local-limit.md) and [even current record](../work/review-even-taylor-current-record.md).

### 6. Peer source audits and exact remaining estimates

The [local/annular audit](../work/review-local-source-and-annular-comparison.md) fully checks the e9 colored source and quadratic exterior proofs and their reviews. The retained quadratic error is \(C[|x-x'|/m+1/L+\rho_M(N)/g_*(M)]\). In the [annular supplement](../work/annular-current-tail.md), the actual one-hit bound gives
\[
\rho_M(N)/g_*(M)
\le Cg_*(M)^{-2}(\chi_N/N^2)^2.
\]
The elementary one-hit mechanism is shared with the c882 source-flux note; the attribution and both denominators are explicit. Under the previously specified Gaussian regular variation with \(p\in(1,3/2]\), choosing \(M=N^\varepsilon,\ 0<\varepsilon<(p-1)/p\), gives a decaying outer term and an \(O(1/\log N)\) exterior comparison. No improvement of the separate local IIC moduli follows automatically.

The [cycle-cut inspection](../work/review-cycle-cut-contact.md) checks the finite acyclic-deletion inequality and its actual cubic obstruction: every deterministic feedback-vertex deletion has a nonvanishing original marked hit probability. The [source-flux inspection](../work/review-source-normalized-return-flux.md) retains arbitrary even sources, the leaf-domain argument and mixed-domain last-hit normalizers. The [Palm inspection](../work/review-root-source-palm.md) identifies existing source-edge Poisson and fixed-local amplitude statements before adopting the new explicit exterior density and subset second moment. Neither full-source-sector singularity nor a stationary marked-root identity supplies a first-order mean estimate.

Two original centered primitives remain:
\[
\int_{\log N_0}^{\log N}(k_{e^t}-\kappa)\,dt
=\frac12\log\!\left[\frac{V_N/N^{2\kappa}}
{V_{N_0}/N_0^{2\kappa}}\right],
\]
and, for each positive tilt in the retained determining family,
\[
\int^\infty
\mathscr D_N(z)[3\mathfrak a_N(z)+\mathfrak j_N(z)-k_N]\,
\frac{dN}{N}.
\]
The center error is absolutely integrable. No Cauchy estimate for either displayed signed primitive has been proved. Convergence of the second primitive would settle the variance-normalized single Gaussian observable; it would still leave the full joint field law to be identified.

The current natural batch ends at this explicit mathematical boundary. A higher annular polynomial would require cancellation of retained-color insertion errors, including repeated-scale terms and source normalizers; a fourth centered moment estimate alone would not supply that cancellation. Large-scale internal-radius convergence and a persistent non-Gaussian defect remain unproved, as do the final OS and Möbius requirements. Proofs and limits are retained without claiming completion of the original target.

## Twelfth batch: Gaussian radius memory and Binder-relative local responses

The research begins from 9de5395011351a5f67d1cea4f147eb008cc90358; all 114 pre-existing own-unit files matched that checkpoint. Publication is based on a separately refreshed head and preserves all unrelated paths. The [source and artifact record](../input/radius-vacuum-sources.json) pins the read objects and the exact frozen proofs. This batch supplies actual-model theorems and explicit source failures; it does not solve the original problem.

### Unconditional variance recurrence

For \(H_N=\sum_xG(x)e^{-|x|^2/(4N^2)}\), let
\(\pi_N(x)=G(x)e^{-|x|^2/(4N^2)}/H_N\) and
\(I_N=E_{\pi_N}[N/\sqrt{1+|x|^2}]\).
The [memory proof](../work/gaussian-radius-memory.md) retains

\[
V_N=\pi^{3/2}N^3H_N(1+O(e^{-cN^2})),\quad
0\le h_N:=\partial_{\log N}\log H_N\le3,\quad
H_N^2(1+I_N)\ge cN^3.
\]

The displayed exponential comparison is for \(N\ge1\); the h bound is exact for every \(N>0\). The inverse radius is an exact integral of \(H_R/H_N\) over \(0<R<N\). With \(y(t)=e^{-3t/2}H_{e^t}\), its controlled memory obeys \(Z'=y-Z/2\), \(Z\ge y/2\), and \(y(y+Z)\ge c_0\). Its lower barrier and the sign of \((\log Z)'\) on small-y times prove

\[
\forall\,0<\rho<1/4\ \exists\,a_\rho>0:\quad
\underline d_{\log}\{N:V_N\ge a_\rho N^{9/2}\}\ge\rho.
\]

The threshold depends on rho. This is a positive lower logarithmic density, not an eventual lower bound at all widths. It cannot be intersected with the earlier density-one-eighth relative-response set without a separate argument.

A low width also has an exact earlier-width cost. For every \(\delta>0\),

\[
\sup_{1\le R\le N}\int_{\log R}^{\log N}
(2+\delta/2-k_{e^u})\,du
\ge\log(N^{3/2}/H_N)-C_\delta.
\]

Consequently \(\liminf V_N/N^{9/2}=0\) would force \(\liminf k_N\le2\). The result is not monotonicity or convergence of k.

### Conditional Gamma radius and fixed amplitude

Assume \(V_{\lambda N}/V_N\to\lambda^{3+\alpha}\) for every fixed \(\lambda>0\), with \(\alpha>1\). Then \(X_N=|x|^2/(4N^2)\) under pi converges to a unit-rate Gamma law of shape \(\alpha/2\). The inverse moment converges to

\[
I_N\longrightarrow
\frac{\Gamma((\alpha-1)/2)}{2\Gamma(\alpha/2)}.
\]

The small-width uniform-integrability proof is required here. It implies \(\alpha\ge3/2\) and \(\liminf V_N/N^{9/2}>0\); at \(\alpha=3/2\) the slow factor is bounded away from zero, without a proved upper bound or limit.

The [positive-moment supplement](../work/gaussian-radius-positive-moments.md) proves the unconditional exact bound

\[
E_{\pi_N}e^{\theta X_N}
=\frac{H_{N/\sqrt{1-\theta}}}{H_N}
\le(1-\theta)^{-3/2}\quad(0<\theta<1).
\]

Under the additional regular variation, every fixed positive real moment converges:
\(E X_N^r\to\Gamma(\alpha/2+r)/\Gamma(\alpha/2)\).
The actual pair-displacement law has the same limits via a uniform relative Poisson error at large N; the exact pi bound's constant is not asserted for that different law at all widths. Its [independent review](../work/review-gaussian-radius-positive-moments.md) also supplies an all-width finite exponential bound for the actual pair law.

Thus \(h_N\to\alpha\), \(k_N\to\kappa=(3+\alpha)/2\), and a possible requested exponent must satisfy \(1/2<\Delta_\sigma\le3/4\). The numerical restriction agrees with DCP's existing axial-exponent theorem. Regular variation implying drift convergence was already adopted in this unit; the direct radius-moment calculation does not establish regular variation itself.

For the fixed amplitude \(A_N=V_N/N^{2\kappa}\), exactly

\[
\int_{\log N_0}^{\log N}(k_{e^t}-\kappa)\,dt
=\frac12\log(A_N/A_{N_0}).
\]

No Cauchy control of this improper signed integral is obtained. A limiting effective exponent remains weaker than the original fixed pure-power normalization.

### Entire-source local response and a proved boundary rate

On a finite graph, let \(Q=\mu_0\otimes\mu_T\), \(Q^+=\mu_{\{u,v\}}\otimes\mu_T\), with arbitrary even T. For repeated marked labels with weights a, write L_v for the root-v count, M_u for the u count when it misses v, and \(\alpha^a=E_{Q^+}L_v^a-E_Q L_v^a\). Put \(t=\tanh J_e\), \(g=G(u,v)\), and \(\Psi_e^0=t^{1-2(n_0(e)\bmod2)}\). The [Taylor theorem](../work/full-taylor-vacuum-response.md) proves

\[
\alpha^a=EM_u^a+\sum_j a_j\Gamma_j,\quad \Gamma_j\ge0,
\]
\[
\operatorname{Cov}_Q(\Psi_e^0,L_v^a)
=(g-t)EM_u^a+g\sum_j a_j\Gamma_j.
\]

This is nonnegative for nonnegative labels. It is not a sign theorem for covariance with the total-connection indicator.

The complete odd Taylor law retains its true H_v normalization. Two selected occurrences remove the rare normalization exactly before estimates; repeated sites and the internal-window term remain. For the entire mixture's connection covariance, conditioning changes the label law to the other root. Its exact normalization and identity are

\[
\bar q_u=gH_v/H_u=g\,m_v/m_u\ge g^2,\qquad
\bar\delta_u/\bar q_u=\Omega_v-\Omega_u+\bar\alpha_{u\leftarrow v}.
\]

The fixed-volume-to-critical and source-cutoff passages are separate, with the needed count and weighted-tail uniform integrability. This gives, for adjacent roots in a fixed macroscopic window and \(0<z\le Z\),

\[
\frac{|\bar\delta_u|}{\bar q_u z^2}
\le C_{A,Z}\left[N^{-1}+\frac{R^2\chi_N}{N^3}
+\frac{R^3}{N^3}+b_R\right].
\]

The [boundary proof](../work/free-boundary-source-response.md) uses a common-domain path switch to obtain
\(E I_B(u,x)=G_G(v,x)G_B(u,x)/G_G(u,v)\).
The first exit from B bounds its deficit by a finite boundary sum. Passing only spin correlations at fixed R and using MMS yields

\[
b_R\le \min\{1,C(\chi_R/R^2)^2\}.
\]

Writing \(a_N=\chi_N/N^2\) and choosing \(R=\lfloor\sqrt N\rfloor\), the response budget becomes \(C[N^{-1}+a_N+a_{\sqrt N}^2]\). Under the explicit regular-variation hypothesis with \(\alpha<2\), it is logarithmically integrable, by the bound
\(N^{-1}+N^{-(2-\alpha)}[L(N)+L(\sqrt N)^2]\).
For a fixed pure power its rate is \(N^{-1}+N^{-(2\Delta_\sigma-1)}\). Unconditionally \(a_N\) is only bounded by these inputs; no polynomial three-dimensional plus-boundary one-arm estimate has been imported.

### Even surplus and the relative count-parity remainder

The even Palm mass is \(\pi_x=zf_N(x)m_x\). Removing one selected occurrence gives the root-x odd source with the same current boundary. For the location-dependent edge \(e_x=\{x,x+e_i\}\), the nonnegative vacuum parity response \(\zeta^i(x)\) of the surplus obeys

\[
0\le\zeta^i(x)\le g z^4\mu_N(x)A_N(R,z),\qquad
\|\zeta^i\|_{1+q_N}\le4g z^4A_N(R,z).
\]

Here \(A_N(R,z)=C[R^2\chi_N/N^3+R^3/N^3]+e^{z^2/2}b_R\); it is a window budget, not the variance amplitude used earlier. This notation collision is local to the respective proofs.

The [count supplement](../work/vacuum-count-response.md) proves the exact identities

\[
\operatorname{Cov}_Q(n_0(e),L_v^a)=J_e g\,\alpha^a,\qquad
\operatorname{Cov}_Q(n_0(e)-J_e\Psi_e^0,L_v^a)=J_e t\,EM_u^a.
\]

Size bias followed by deleting one edge unit preserves the entire total connectivity partition. Uniform exponential moments of the single edge count justify its unbounded-observable passage. The derivative interpretation varies only the vacuum colour coupling, holding the sourced colour and source-list law fixed.

For the even count-response measure \(\mathfrak c^i\), this gives

\[
0\le\mathfrak c^i-J_e\zeta^i,\qquad
\|\mathfrak c^i-J_e\zeta^i\|_{1+q_N}
\le C z^4\frac{\chi_N}{N^3}\le C z^4N^{-1}.
\]

The retained native lower bound \(B_N\gg N^{-3/4}/\log N\) therefore makes this difference integrable after division by \(z^4B_N\), with tail majorant \(CN^{-1/4}\log N\). The same applies to normalization by the actual surplus mass \(D_N(z)\asymp_Z z^4B_N\). This relative remainder is closed unconditionally. VC alone does not control the common response; the direct deletion argument below supplies a separate conditional estimate for it.

### Direct component sum and the stronger relative estimate

The [direct deletion proof](../work/direct-component-vacuum-response.md) applies the finite boundary theorem to an arbitrary component \(S\) avoiding neighboring roots \(u,v\). Its complement still contains their positive edge. With \(t=\tanh\beta_c\), \(g=G(u,v)\), the finite inequalities and the limit give the deterministic loss bound

\[
1-\frac{G^{\mathrm{free}}_{\mathbb Z^3\setminus S}(u,v)}g
\le \frac6{g^2t^2}\sum_{y\in S}G(v-y)^2
\]

in the fixed finite-component interpretation of the proof. The finite-domain version precedes all current limits. Sum the actual component records before estimating their extent. The resulting source sum is precisely the expected nonroot label count at \(y\). The complete odd Taylor law gives \(EM_y\le z^2\ell_N(y)^2\), including repeated and internal labels, because the remaining odd marked series cancels its true normalizer.

Define

\[
T_N=\sum_yG(y)^2\ell_N(y)^2,\qquad \ell_N=G*f_N.
\]

Both \(G^2\) and \(\ell_N^2\) are positive definite. Multiplying each by a Gaussian cutoff gives two summable positive-definite functions; their convolution has maximum at zero. Nonnegative monotone convergence then proves, uniformly in the root,

\[
0\le\bar\alpha_{u\leftarrow v}
\le g^{-2}(1+6t^{-2})z^2(G^2*\ell_N^2)(v)
\le Cz^2T_N.
\]

The convolution is finite at each fixed width by the native infrared bound and Gaussian decay. This statement is unconditional and does not assert unconditional decay of \(T_N\).

The exact even Palm law now gives each positive local response separately:

\[
\|\zeta_N^i\|_{1+q_N}
+\|\mathfrak c_N^i\|_{1+q_N}\le Cz^4T_N.
\]

Here \(\sum_x(1+q_N(x))\mu_N(x)\le4\) retains the radial weight; the edge remains the location-dependent \(e_x\). The [source response review](../work/review-deletion-kernel-response.md) and [independent Palm review](../work/review-direct-component-response.md) check this passage, including the count's uniform integrability.

Assume now \(V_{\lambda N}/V_N\to\lambda^{3+\alpha}\) with \(3/2\le\alpha<2\), and write \(p=3-\alpha\), \(L(N)=H_N/N^\alpha\). The [radial-to-pointwise proof](../work/gaussian-radial-square-convolution.md) gives
\(G(x)\asymp(1+|x|)^{-p}L(1+|x|)\) by a fixed annulus and MMS; it proves comparison only, with no pointwise or angular amplitude limit. Its complete Gaussian convolution estimate yields

\[
T_N\le
\begin{cases}
CN^{3-3p}L(N)^3,&1<p<3/2,\\
CN^{-3/2}L(N)[K_L(N)+L(N)^2],&p=3/2,
\end{cases}
\quad
K_L(N)=1+\sum_{j\le\lceil2N\rceil}L(j)^2/j.
\]

The [independent native-path deduction](../work/gaussian-rv-native-path-lower-bound.md) gives

\[
B_N\ge cH_N/N^2=cN^{1-p}L(N).
\]

It uses the original source-distance formula, \(\sum_jq(j)<\infty\) from \(\alpha<2\), and the Gamma limit's positive annulus mass. Both current experiments keep the same actual variance. Its finite-box random-query second-moment proof is also retained. The [root review](../work/review-square-convolution-native-path.md) checks both complete deductions.

Dividing proves \(T_N/B_N\in L^1(dN/N)\): the majorants are \(CN^{-2(p-1)}L(N)^2\) and \(CN^{-1}[K_L(N)+L(N)^2]\). Thus for every fixed \(Z<\infty\),

\[
\int^\infty\sup_{0<z\le Z}
\frac{\|\zeta_N^i\|_{1+q_N}+\|\mathfrak c_N^i\|_{1+q_N}}
{\mathscr D_N(z)}\,\frac{dN}{N}<\infty,
\qquad
\mathscr D_N(z)\asymp_Z z^4B_N.
\]

The individual full-mixture rooted total-connection covariance likewise has the local relative bound
\[
\sup_{\substack{|u|,|v|\le AN,\ u\sim v\\0<z\le Z}}
\frac{|\bar\delta_u|}{\bar q_u z^2B_N}
\le C_{A,Z}\left[\frac1{NB_N}+\frac{T_N}{B_N}\right]
\in L^1(dN/N).
\]

This closes the conditional common-response gap left by the earlier window comparison. It does not prove its Gaussian regular-variation hypothesis. Under a pure covariance power envelope, summing even the common-response majorant over order \(N\) roots gives \(N^{3-2p}\), or \(\log N\) at \(p=3/2\), and does not yield a vanishing macroscopic bound. This is a limitation of that estimate, not a proof that the actual signed cancellation fails.

The original equation remains
\(\partial_{\log N}\log M_N(z)=-\nu_{N,z}(q_N-k_N)\).
No identity equates its centered radial expression with either local vacuum response. That signed macroscopic relation, the fixed-amplitude primitive, and a persistent non-Gaussian anchor remain unproved.

### Source and execution boundary

The [independent memory review](../work/review-gaussian-radius-memory.md) supplies a positive quadratic transfer-measure proof for DCP's required off-axis estimate; neither a positive off-axis entry measure nor the excessive printed ADC mass bound is used.

The [CJN finite obstruction](../work/cjn-restricted-colouring-counterexample.md) is a seven-edge, k=2 instance satisfying the displayed exclusions of Proposition 2(43). Its restricted coefficient R=1 has the wrong sign; its unrestricted R=-2 has the correct sign. The main theorem, unrestricted coefficient theorem, and Shlosman's Ursell signs are not disproved by this example. The audited proof is not used as a new higher-order signed input. The publisher landing page was read, but the full published article was not available in this audit.

The [root peer audit](../work/review-fan-folded-cjn-batch12.md) and [source peer audit](../work/review-source-window-and-covariance-batch12.md) preserve complete read depths, exact normalizers, finite counterexamples and their noncritical-model boundaries. The [concurrent forest audit](../work/review-concurrent-common-source-forest-batch12.md) separately records the new common-source result at a2348651e1403e2863734533c96b49d9e2af8236, without lifting its acyclic premise to the native lattice.

The final mathematical read checkpoint is 24a0185f8b342206a27ef52c0f932224f965604f. Its [odd-source mixing audit](../work/review-late-odd-source-mixing.md) accepts the actual critical exterior total-current and marked-partition comparison for every fixed odd number of remote distinct sources. It also yields the individual normalized rooted covariance's qualitative vanishing. This fixed-source gap is now closed and is retired from the current list. The proof retains a qualitative pair-current modulus with no logarithmic-integrability rate; it does not compare colored decompositions or automatically average full Taylor covariances. The source reviewer read the complete relevant Panis mixing proof, its three-dimensional annular step, and the regular-scale concentration proof, with the necessary version corrections and order of limits recorded.

The [late finite-obstruction audit](../work/review-late-augmentation-obstructions.md) verifies that small augmentation gains, even with exact matching at three specified ports, need not control a finite rooted covariance. The hidden center is not matched, so this is not a counterexample with the entire two-point matrix equal. The [folded-current audit](../work/review-late-folded-current-measures.md) verifies the exact single-folded/independent-current factor \(\Xi_C\) and its area-exponential lower bound in full homogeneous boxes after the stated subdivision. The factor's large value does not prove a negative complete expectation or failed weighted averaging. These stronger peer results are credited within their proved hypotheses.

Two unchanged exact checkers were independently rerun. All three source fixtures and all four colouring fixtures agree with the preserved reports, including exact bytes. No new critical simulation or broader scan was run. The infinite-volume results rest on the written proofs and their independent reviews.

The session reaches a mathematical boundary at the original two primitives: the centered variance amplitude integral and the signed surplus-radius law integral. Neither has been proved convergent; a persistent non-Gaussian witness, full joint field uniqueness, the final OS conjunction and Möbius covariance also remain open. Local response control is retained without promoting it to a macroscopic law limit.

## Eleventh batch: conditional pins and full real-tilt response

This batch starts from commit 7bbe933f4e1fa24d2923d70c6992c4f2c60e5644; all 90 existing files of this unit matched that remote checkpoint before work began. The original target and unit instructions were reread. The [source record](../input/positive-tilt-pinning-sources.json) retains exact inputs, proof identities, independent reviews, and reading depths. Every native statement concerns the prescribed infinite-volume free critical state and actual real observation widths.

### The conditional-pin residual carries the scale budget

Retain \(w_N(x)=e^{-|x|^2/(2N^2)}\), \(f_N=w_N/\sqrt{V_N}\), \(Y_N=f_N\cdot\sigma\), \(B_N=3-\mathbb EY_N^4\), \(r_{i,N}(x)=(x_i/N)f_N(x)\), \(Z_{i,N}=r_{i,N}\cdot\sigma\), and \(K_N=\sum_iZ_{i,N}^2\). Set \(d_N=-\operatorname{Cov}(K_N,Y_N^2)>0\).

For distinct pins \(a,b\), put \(g=G(a-b)\), \(Z=r\cdot\sigma\), and \(s_a=\operatorname{Cov}(Z,\sigma_a)\). The [pinning theorem](../work/gaussian-pinning-residual.md) proves exactly

\[
\begin{aligned}
-\kappa_4(Z,Z,\sigma_a,\sigma_b)
={}&\frac{2g}{1-g^2}
\left(s_a^2+s_b^2-2gs_as_b\right)\\
&+\frac{1-g^2}{2}
\left[\operatorname{Var}(Z\mid+-)-\operatorname{Var}(Z\mid++)\right].
\end{aligned}
\]

Both terms are nonnegative. The conditional means \((s_a-s_b)/(1-g)\) and \((s_a+s_b)/(1+g)\) are retained. Repeated pins contribute \(2s_a^2\), with zero conditional residual. The finite-energy bound \(g\le\tanh(6\beta_c)<1\) controls the distinct-pin denominators.

After summing with the Gaussian weights and three gradients, write \(d_N=P_N+R_N\). The full Gram projection has matching bounds

\[
P_N\asymp S_N\asymp\frac{\chi_{\lfloor N\rfloor}}{N^3},\qquad
S_N=\sum_{i,a}f_N(a)(Gf_N)_a\operatorname{Cov}(Z_{i,N},\sigma_a)^2.
\]

The infrared bound and retained \(B_N\gg N^{-3/4}/\log N\) imply \(\int^\infty(P_N/B_N)\,dN/N<\infty\). This projection cannot supply the previously proved positive long-time mean of \(d_N/B_N\).

Matrix Cauchy--Schwarz and the exact repeated-site diagonal give \(0\le R_N^{\le L}\le C[(1+L)/N]^3\). Thus \(R_N^{\le N^\alpha}/B_N\) is integrable against logarithmic scale for every \(0\le\alpha<3/4\). The adaptive separation radius \(N[B_N/\log^{1+\lambda}(2+N)]^{1/3}\), \(\lambda>0\), is also allowed.

Positive-source four-linear Hölder and exact lattice Gaussian convolution give \(d_N\le CB_N\) and

\[
0\le R_N^{\mathrm{out}(R)}\le Ce^{-R^2/4}B_N.
\]

A fixed \(R\) controls only the tail's average size. Let \(R_N^{\mathrm{win}}\) restrict both pins to radius \(N\sqrt{4(1+\lambda)\log\log(3+N)}\) and their separation to exceed \(N^\alpha\). Then

\[
\int^\infty\frac{d_N-R_N^{\mathrm{win}}}{B_N}\frac{dN}{N}<\infty.
\]

The lower and upper long-time means of \(R_N/B_N\), or \(R_N^{\mathrm{win}}/B_N\), retain the bounds \(1/6\) and \(49/144\). No limiting mean is asserted. The [independent review](../work/review-pinning-and-inverse-covariance.md) and [root review](../work/review-positive-tilt-and-pinning-root.md) check the signs, denominators, Gaussian envelopes, and critical passage.

### All real tilts are controlled by the fourth defect

Write \(M_N(z)=\mathbb Ee^{zY_N}\), \(Q_N(z)=\mathbb E[K_Ne^{zY_N}]/M_N(z)\), and \(\delta_N(z)=Q_N(0)-Q_N(z)\). Reflection makes each tilted gradient mean zero. The [uniform real-tilt theorem](../work/uniform-real-tilt-cumulant-control.md) proves, for every \(N\ge1\) and real \(z\),

\[
0\le\delta_N(z)\le C_Ez^2B_N,\qquad
\left|\delta_N(z)-\frac12d_Nz^2\right|
\le C_Tz^4B_N^{3/2}.
\]

Its positive envelope \(u_N=b_Nw_{\sqrt2N}\) dominates \(f_N\) and the absolute gradients. Positive-field Loewner order and the separate entrywise DSS bound compare a signed variance loss to the scalar loss of this envelope. Scalar Lee--Yang bounds that loss by \(z^2\mathfrak q(u_N)^4/2\), while lattice convolution gives \(\mathfrak q(u_N)\le D B_N^{1/4}\).

Positive polarization also proves

\[
\left|\sum_i\kappa_{2m}(Z_{i,N},Z_{i,N},Y_N,\ldots,Y_N)\right|
\le(2m)!A^{2m}B_N^{m/2}\qquad(m\ge2).
\]

This magnitude estimate controls the analytic remainder. The scalar zero-free radius is at least \((12/B_N)^{1/4}\); the global continuation uses the real positive-field estimate only. No joint Lee--Yang factorization, higher signed cumulant sign, or matrix complete monotonicity is assumed.

The retained common-center Gaussian formula for \(F_N=B_NV_N^2\), with the actual positive four-point kernel \(K_4=-\kappa_4\), gives

\[
\partial_{\log N}\log F_N
=3+\mathbb E_{4,N}(\mathcal R_4/N^2)+O(e^{-cN^2})\ge3-O(e^{-cN^2}).
\]

The differentiated theta error is explicitly controlled. Combining this with the native heat identity yields, for all sufficiently large real \(N\)

\[
0\le d_N/B_N\le3/4+\varepsilon_N,\qquad
\varepsilon_N\ge0,\qquad
\int^\infty\varepsilon_N\,dN/N<\infty.
\]

For every \(0<\eta<1/6\), the set \(E_\eta=\{t:d_{e^t}/B_{e^t}\ge\eta\}\) therefore has lower logarithmic density at least \((1/6-\eta)/(3/4-\eta)>0\). On this same set, \(\delta_{e^t}(z)\ge c_\eta B_{e^t}\min(z^2,1)\) for every real \(z\). The same density bound holds for the subset defined using \(R^{\mathrm{win}}/B\). At \(\eta=1/12\) it equals \(1/8\). This common set for all real parameters does not give a persistent lower bound on \(B_N\).

For \(H_N=z^2/2-\log M_N\), \(\Xi_N=zH_N'/H_N\), and \(\Theta_N=z^2\delta_N/H_N\),

\[
|\Xi_N(z)-4|+|\Theta_N(z)-12d_N/B_N|
\le C z^2\sqrt{B_N}
\quad\text{when }0<z^2\sqrt{B_N}\le1.
\]

The real-tilt and fourth-curvature responses agree quantitatively near a Gaussian regime. This is uniform on bounded real-parameter sets along \(B_N\to0\), with no interchange with a time average. The [complete independent review](../work/review-uniform-real-tilt-control.md) checks all constants and domains.

The separate [inverse-covariance theorem](../work/inverse-covariance-real-tilt.md) gives

\[
\delta_N(z)\ge
\frac{2(1-e^{-z^2/2})}{3-2e^{-z^2/2}}\,S_N.
\]

It uses finite covariance inverses and passes only the scalar inequality to infinite volume. This all-scale lower bound concerns the integrable projection \(S_N\). The [real-tilt balance](../work/real-tilt-energy-balance.md) supplies additional accumulated-response bounds, with its own [review](../work/review-real-tilt-balance.md).

### Complete source averaging closes a local error

The [source-multiplicity theorem](../work/positive-tilt-source-multiplicity.md) constructs the whole positive odd Taylor-source mixture, including repeated labels and labels at the root. For \(z>0\), if \(K_u\) counts labels in the root's total-current component and \(m_u(z)=\mathbb E_{zf_N}\sigma_u\), then

\[
\Omega_u(z)=\mathbb E K_u
=\frac{z(Gf_N)_u}{m_u(z)},\qquad
1\le\Omega_u(z)\le e^{z^2/2}.
\]

The two-switch root-exclusion estimate is averaged before bounding the rare marked normalizer. Its denominator cancels exactly. For a window of radius \(R\), the nonroot error is at most \(Cz^2(R^2\chi_{\lfloor N\rfloor}/N^3+R^3/N^3)\). The second term retains source labels inside the window. Root transfer reweights the entire joint list/current law, then resamples the edge. The critical passage fixes the source list first, then uses summable-source truncation and the count's uniform second moment.

The [profile theorem](../work/positive-tilt-radial-response.md) proves, with \(\rho_u=1/\Omega_u\) and continuous zero-tilt values \(\rho_u(0)=\Omega_u(0)=1\),

\[
|\rho_u(z)-\rho_v(z)|+|\Omega_u(z)-\Omega_v(z)|
\le C_{A,Z}z^2|u-v|/N
\]

for all sufficiently large real \(N\), \(|u|,|v|\le AN\), \(|u-v|\le N\), and \(0\le z\le Z\). It retains \(0\le G_{ux}-C_h(u,x)\le m_um_x\) as an entrywise statement with the actual means and linear-response subtraction. Together the two theorems bound the particular source-averaged parity/wired-exterior covariance by

\[
C_{A,Z}z^2\left(N^{-1}+R^2\chi_{\lfloor N\rfloor}/N^3+R^3/N^3\right).
\]

At \(R=\max\{2,\lfloor N^\alpha\rfloor\}\), \(0<\alpha<1/2\), its quotient by \(z^2\) is integrable in logarithmic scale. The assertion does not extend to every remote odd-source configuration. Multiplication by \(N\) loses summability, so the macroscopic equation must keep its signed cancellation. The [complete review](../work/review-positive-tilt-profile-batch11.md) records the attribution and separate derivations.

### Exact multi-source cancellation reaches the macroscopic equation

The [even Taylor proof](../work/even-taylor-surplus-radial-flow.md) constructs an unrooted even ordered source list, with weight \(z^m\prod_i f_{p_i}g_A/(m!M_N(z))\), and independent currents with boundaries \((\varnothing,A)\). Each component contains an even number \(c_C\) of labels counted with multiplicity. The complete ordered-pair switching identity is

\[
\mathbb E\sum_i a(p_i)(c_i-1)
=z^2\sum_x a(x)\mu_N(x).
\]

The factor \(m(m-1)\) cancels the Taylor factorial, and the residual even sum cancels the MGF normalizer. With \(a=q_N-k_N\), the right side is zero. Subtracting the one-label intensity gives exactly

\[
\partial_{\log N}\log M_N(z)
=-\mathbb E\sum_C(c_C-2)
\sum_{i:p_i\in C}(q_N(p_i)-k_N).
\]

Zero- and two-label components vanish before taking absolute values. This calculation contains no path of adjacent root changes. The surviving component always has at least four labels, including repetitions at one site.

Its positive location measure and mass are

\[
\nu_{N,z}(x)
=\mathbb E\sum_{i:p_i=x}(c_i-2)
=z^2\mu_N(x)(1-\rho_{N,z}(x)),
\qquad
\mathscr D_N(z)=\nu_{N,z}(1)=zH_N'(z),
\]

\[
\frac{B_Nz^4}{6(1+z^2/2)}
\le\mathscr D_N(z)\le\frac{B_Nz^4}{6}.
\]

The finite-list critical passage precedes the full Taylor mixture. Source-order fourth moments control the surplus, and the ordered-pair identity controls radial location tails, before the summable Gaussian source cutoff is removed. No current theorem uniform in a growing number of sources is assumed. The [independent review](../work/review-even-taylor-surplus.md) checks the repeated labels, all factors, and the corrected coefficient two in the intermediate bound for the even label count's second moment.

For \(z\ne0\), write \(\nu^\star_{N,z}=\nu_{N,z}/\mathscr D_N(z)\), \(\mathfrak q_N(z)=\nu^\star_{N,z}(q_N)\), and \(\mathcal A_N(x)=\mu_N(x)a_N(x)\). At zero tilt the endpoint law is \(\mathcal A_N/B_N\). The [weighted comparison](../work/surplus-four-point-weighted-comparison.md) strengthens this fixed-scale limit to

\[
\left\|\nu_{N,z}-\frac{z^4}{6}\mathcal A_N\right\|_{1+q_N}
\le C|z|^6B_N^{3/2}\quad(z\in\mathbb R),
\]

\[
\left\|\nu^\star_{N,z}-\frac{\mathcal A_N}{B_N}\right\|_{1+q_N}
\le C'z^2\sqrt{B_N}
\quad(0<z^2\sqrt{B_N}\le1).
\]

The norm is \(\|\lambda\|_{1+q_N}=\sum_x(1+q_N(x))|\lambda(x)|\), so it controls the radial mean as well as total variation. One signed-slot polarization controls the local cumulant series. A larger positive Gaussian envelope gives the all-real weighted mass bound, using entrywise positivity before Loewner comparison. The [complete review](../work/review-surplus-weighted-comparison.md) verifies that order and the actual scalar normalization.

The native flow becomes

\[
\partial_{\log N}\log M_N(z)
=-\mathscr D_N(z)[\mathfrak q_N(z)-k_N],\qquad
\partial_{\log N}\log B_N=4[\mathfrak q_N(0)-k_N].
\]

The weighted estimate also gives the direct, alias-free bound

\[
\left|\partial_{\log N}\left(\log M_N(z)+\frac{z^4}{24}B_N\right)\right|
\le3C|z|^6B_N^{3/2}\quad(z\in\mathbb R).
\]

The heat equation identifies \(\mathfrak q_N(z)=3-z^2\delta_N(z)/\mathscr D_N(z)-\varepsilon_N^{\mathrm{heat}}(z)/\mathscr D_N(z)\). Thus this mean radius lies in \([0,3+\epsilon_N]\) on bounded nonzero real-tilt intervals, with the normalized error integrable uniformly down to zero tilt. This does not order it relative to \(k_N\).

The scalar full-sequence criterion is now the finite convergence, for distinct positive \(z_j\to0\), of

\[
\int^{T}\mathscr D_{e^t}(z_j)
[\mathfrak q_{e^t}(z_j)-k_{e^t}]\,dt.
\]

This is an explicit signed radial mark of a positive multi-source current measure. Its convergence is unproved. Exterior wiring adds the symmetric cross-component term \(c_kA_j+c_jA_k\); the native centering does not eliminate it. The results remove the two-label sector and the adjacent-path accumulation, while retaining the actual radial-drift obstruction.

### Both original priorities retain a specific missing primitive

The native \(\mu_N(x)=f_N(x)(Gf_N)_x\) is a probability measure. Let \(q_N(x)=|x|^2/N^2\), \(k_N=\tfrac12\partial_{\log N}\log V_N=\mathbb E_{\mu_N}q_N\), and \(a_N(x)=-\kappa_4(\sigma_x,Y_N,Y_N,Y_N)/(Gf_N)_x\). Marked pairing and GKS give \(0\le a_N\le2\), \(\mathbb E_{\mu_N}a_N=B_N\), and exactly

\[
\partial_{\log N}\log M_N(z)
=z^2\operatorname{Cov}_{\mu_N}(q_N,\rho_{N,z}),\qquad
\partial_{\log N}B_N=4\operatorname{Cov}_{\mu_N}(q_N,a_N).
\]

No phase averaging or lattice alias enters these equations. For distinct positive \(z_j\to0\), full real-sequence convergence of this scalar Gaussian probe is equivalent to finite limits of all signed primitives

\[
\int^{T}\operatorname{Cov}_{\mu_{e^t}}(q_{e^t},\rho_{e^t,z_j})\,dt.
\]

Uniform exponential integrability and the identity theorem prove the equivalence without interchanging an infinite-time integral and a Taylor series. The primitives' convergence is unproved. Joint field convergence needs the remaining source-shape and relative-normalization comparisons.

Combining the fourth radial equation with the pinning decomposition gives

\[
\frac{\operatorname{Cov}_{\mu_N}(q_N,a_N)}{B_N}
=c_N-3R_N/B_N+\epsilon_N,\qquad
c_N=3-k_N,\qquad \epsilon_N\in L^1(dN/N).
\]

The surviving \(R_N/B_N\) has positive accumulated size and no proved centered primitive. A fixed finite nonzero Gaussian amplitude requires a fixed \(\kappa=3-\Delta_\sigma\) with

\[
\int^\infty(k_N-\kappa)\,\frac{dN}{N}
\]

convergent to a finite real value, equivalently \(V_N/N^{2\kappa}\to A\in(0,\infty)\). Existing \(\chi_N/N^{4/3}\to\infty\) makes any such exponent satisfy the strict necessary bound \(\Delta_\sigma<5/6\); it does not prove existence.

### Source and rejected-route boundary

The [read-only peer audit](../work/review-source-multiplicity-and-relay-batch11.md) checks six selected proof/review texts and four dependencies. It keeps the 3.3.3 source-multiplicity and susceptibility-budget assumptions and the 3.3.1 ownership/relay weights, including rare inverse correlations. Its exact square calculation shows why one effective edge need not preserve the needed relay observable. The [checker](../checks/batch11-source-relay-algebra.py) enumerates all 256 Bernoulli-mask pairs and proves three polynomial identities; its [report](../checks/batch11-source-relay-algebra-report.json) contains no critical simulation.

The [two-spin reciprocal example](../work/reciprocal-transform-obstruction.md) refutes a joint real-vector reciprocal-MGF representation only. The [spatial Polchinski checkpoint](../work/spatial-polchinski-source-checkpoint.md) checks the primary interpolation and proves a distance-two antiferromagnetic obstruction for one heat-covariance substitution. A fixed-source susceptibility argument excludes a volume-uniform critical Glauber log-Sobolev constant. These conclusions do not exclude other renormalization schemes. All original obligations in the table remain open.

### Concurrent proof refresh at the final checkpoint

At commit f698ba07ee7d7bc709bd7314096ba1ded6e4a71f, every old file of this unit still matched the initial baseline. The [single-root source audit](../work/review-concurrent-singleton-transport-batch11.md) reads the new 3.3.3 transport proof, its complete review, and the preceding positive-field note. The root independently read the full new main proof. Target-pair component comparison retains the shared source partition, and finite pendant clones and a ghost handle repeated marks and both product parities.

Its new same-state Gaussian consequence is, for \(z>0\),

\[
W_{N,u}(z)\ge G_{uw}W_{N,w}(z)\ge0,\qquad
W_{N,x}(z)=z(Gf_N)_x-\mathbb E_{zf_N}\sigma_x.
\]

Full odd Taylor averaging proves this inequality before canceling the common \(M_N(z)\). Thus

\[
\frac{\nu^\star_{N,z}(u)}{f_N(u)}
\ge G_{uw}\frac{\nu^\star_{N,z}(w)}{f_N(w)}
\quad(z\ne0).
\]

The latter extends to negative real tilt by spin flip; the unnormalized \(W\) inequality reverses there. At a fixed neighboring pair, \(G_{uw}<1\) remains a fixed factor. This positive transport neither orders the surplus radius relative to \(k_N\) nor supplies its signed primitive.

The [parallel-modulus audit](../work/review-concurrent-parallel-modulus-batch11.md) fully reads the 3.3.1 proof, self-review, and updated relay text. Its size-independent upper modulus is proved for recursive two-terminal series-parallel networks and the specified pendant extension. Full critical cubic geometry, arbitrary interior endpoint channels, and the growing common Gaussian source are outside those quantifiers. The high-coupling deleted-edge and concentrated-source counterexamples retain their actual scope; they are not counterexamples to the target critical field.

The original obligations remain open after this concurrent refresh.

## Tenth batch: actual law flow, information bounds, and conditional energy

The [two new proofs](../work/gaussian-law-flow-entropy-and-score.md) and [their spatial counterpart](../work/gaussian-law-flow-gradient-energy.md) are complete, with a [separate independent review](../work/review-gaussian-law-flow-independent.md) and a [root review](../work/review-gaussian-law-flow-root.md). Their frozen identities and the read-only peer refresh are in [the source record](../input/gaussian-law-flow-sources.json). The model, positive Gaussian source, and all-real observation scale are fixed throughout.

### Quantitative information survives projection

Let \(w_N(x)=e^{-|x|^2/(2N^2)}\), \(V_N=\mathbb E(\sum_xw_N(x)\sigma_x)^2\), \(Y_N=V_N^{-1/2}\sum_xw_N(x)\sigma_x\), and \(B_N=3-\mathbb EY_N^4\). For an independent standard Gaussian \(G_0\), put \(U=Y_N+\varepsilon G_0\). With \(I\) denoting Fisher information and \(D\) relative entropy, the actual scalar Lee--Yang law gives

\[
I(U)-\frac1{1+\varepsilon^2}\ge\frac{B_N^2}{6(1+\varepsilon^2)^5},
\qquad
D\bigl(\mathcal L(U)\Vert\mathcal N(0,1+\varepsilon^2)\bigr)\ge\frac{B_N^2}{48(1+\varepsilon^2)^4}
\quad(\varepsilon>0).
\]

The proof uses the exact third-Hermite norm \(6(1+\varepsilon^2)^3-9(1+\varepsilon^2)B_N+\kappa_6(Y_N)\), the Lee--Yang sixth cumulant bound, ordinary density integration by parts, and a completely justified integration over Gaussian noise variance. It makes no claim about entropy or Fisher information without smoothing.

For the already defined contact-normalized DLR score \(T_N\), the exact cubic finite difference gives \(\mathbb E[T_NY_N^3]=3+O(N^{-1})\). Hence

\[
\left\|\mathbb E[T_N\mid U]-\frac{U}{1+\varepsilon^2}\right\|_2
\ge\frac{(B_N/(1+\varepsilon^2)-C/N)_+}{\sqrt6(1+\varepsilon^2)^{3/2}}.
\]

This conditional-expectation assertion also holds at zero noise. Combining it with the ninth-batch bound \(N^{3/4}\log(2+N)B_N\to\infty\), the entropy and Fisher deficits are strictly larger than \(N^{-3/2}/\log^2N\), while the projected-score norm is strictly larger than \(N^{-3/4}/\log N\). The statements are uniform over every bounded noise range. Their unscaled lower bounds can still vanish.

### The contact sign does not determine the entropy derivative

Use \(t=\log N\), \(k_N=\tfrac12\partial_t\log V_N\), \(j_N=\tfrac12\partial_t\log\sum_xw_N(x)^2\), and \(\dot Y_N=\partial_tY_N\). For a fixed \(\varepsilon>0\), retain

\[
R_{N,\varepsilon}=\mathbb E\operatorname{Cov}(T_N,\dot Y_N\mid U_{N,\varepsilon}).
\]

The exact continuity equation and the established projected-score approximation imply

\[
\partial_t h(U_{e^t,\varepsilon})=j_{e^t}-k_{e^t}-R_{e^t,\varepsilon}+\rho_\varepsilon(t),
\qquad \int_{t_0}^\infty|\rho_\varepsilon(t)|\,dt<\infty.
\]

Fixed-noise entropy has a uniform finite range. The contact integrates exactly, and the Gaussian variance-to-volume ratio is comparable to susceptibility. Consequently

\[
\boxed{\int_{t_0}^T R_{e^t,\varepsilon}\,dt=-\tfrac12\log\chi_{\lfloor e^T\rfloor}+O_{\varepsilon,t_0}(1)\longrightarrow-\infty.}
\]

The conditional covariance is therefore not an integrable error. No pointwise sign for it or monotonicity of the observed entropy is inferred.

### Spatial heat flow identifies the mixed four-point response

Give the Gaussian source a real center \(a\), with normalization fixed at center zero, and define \(X_N(a)\) as in the complete proof. It satisfies

\[
\dot X_N(a)=N^2\Delta_aX_N(a)+(3-k_N)X_N(a).
\]

For \(M_N(z)=\mathbb Ee^{zY_N}\), \(c_N=3-k_N\), and \(K_N=N^2|\nabla_aX_N(0)|^2\ge0\), the full MGF satisfies

\[
\dot M_N(z)=c_NzM'_N(z)-z^2\mathbb E[K_Ne^{zY_N}]+O_R(e^{-cN}),\qquad |z|\le R.
\]

Every needed derivative of the error has the same bound. The proof controls nonzero center Fourier modes by a complex strip of width N; continuous translation invariance at a fixed lattice phase is not assumed. All Poisson indices are retained, giving the exact nonnegative correction \(c_N-\mathbb EK_N\) as an averaged conditional vector-frequency variance, with size \(O(e^{-cN^2})\).

Extracting the fourth coefficient after canceling the variance gives

\[
\dot B_N=4c_NB_N+12\operatorname{Cov}(K_N,Y_N^2)+O(e^{-cN}).
\]

Coordinate reflection annihilates the Wick cross terms, so the covariance is exactly a connected four-point contraction with two signed gradient weights. The later Hessian argument below supplies the full matrix sign and strictly negative native covariance. The two frozen core proofs retain their earlier sign-status sentences as historical statements; their identities and estimates are unchanged. Define

\[
A(T)=\frac1{T-t_0}\int_{t_0}^T\frac{-\operatorname{Cov}(K_{e^t},Y_{e^t}^2)}{B_{e^t}}\,dt.
\]

The native bounds give

\[
\boxed{\frac16\le\liminf_{T\to\infty}A(T)\le\limsup_{T\to\infty}A(T)\le\frac{49}{144}.}
\]

The lower endpoint uses \(V_N\le CN^5\) and \(B_N\le2\). The upper endpoint uses the original unit's independently audited \(\chi_N/N^{4/3}\to\infty\), together with the ninth-batch fourth-defect lower bound. Thus arbitrarily large scales have \(\operatorname{Cov}(K_N,Y_N^2)\le-\eta B_N\) for every fixed \(0<\eta<1/6\). Replacing \(\mathbb E[K_N\mid Y_N]\) by its mean with error \(o(B_N)\) at every large scale is impossible. The covariance sign is now known at every scale from the separate matrix theorem. A limiting average and a persistent positive B remain unproved.

### Arbitrary-field Hessians close the signed-energy sign

The [matrix theorem](../work/fourth-cumulant-matrix-and-field-comparison.md) uses the arbitrary signed external-field quantifier in Ding–Song–Sun, Corollary 1.3. For each fixed pair a,b and each signed field direction r, the scalar function \(t\mapsto\operatorname{Cov}_{tr}(\sigma_a,\sigma_b)\) has a maximum at zero. Its Hessian gives

\[
D^{ab}_{ij}=-\operatorname{cum}_0(\sigma_a,\sigma_b,\sigma_i,\sigma_j)\succeq0.
\]

The primary theorem's complete proof and the new deductions were independently audited. This corrects a missed implication in the earlier exploratory checkpoint; the valid Schur and tree calculations and the old review are preserved in the archive. The current [source audit](../work/review-dss-hessian-and-loewner.md), [independent review](../work/review-fourth-cumulant-and-signed-energy.md), and [root review](../work/review-dss-signed-energy-root.md) record the correction explicitly.

Two auxiliary spins and an exact Schur complement yield the connected covariance comparison \(C_h\succeq C_H\) whenever \(H\ge|h|\). The same matrix theorem gives, for any positive source \(Y=f\cdot\sigma\) and signed linear source Z,

\[
-\operatorname{cum}_0(Z,Z,Y,Y)\ge2\sum_a f_a(Gf)_a\operatorname{Cov}_0(Z,\sigma_a)^2.
\]

The [Gaussian continuation](../work/gaussian-law-flow-signed-energy.md) passes these finite assertions to the specified critical free state with all source truncations justified. Conditional even/odd-site variance bounds prove strictness for the native Gaussian gradients. A fixed Gaussian-tail truncation, gradient-variance coercivity and weighted Cauchy–Schwarz give

\[
-\operatorname{Cov}(K_N,Y_N^2)\ge c\frac{\chi_{\lfloor N\rfloor}}{N^3},
\qquad
N^{5/3}[-\operatorname{Cov}(K_N,Y_N^2)]\longrightarrow\infty.
\]

The first bound holds at every sufficiently large real N; the covariance is strictly negative for every N>0. The strict-growth assertion credits the existing susceptibility refinement. It is an all-scale energy-response bound, not an improvement of the previously stronger Binder lower bound.

For real z, the tilted field \(zb_Nw_N\) retains coordinate reflection. The absolute-field covariance theorem then shows that \(\mathbb E_zK_N\) is nonincreasing in |z|, and strictness near zero extends to

\[
\operatorname{Cov}(K_N,e^{zY_N})<0\qquad(z\in\mathbb R\setminus\{0\}).
\]

No sign for complex z is inferred. The variance-normalized fourth flow still compares the positive term \(4c_NB_N\) with the magnitude of this negative response. Equivalently, with \(\theta_N=-\operatorname{Cov}(K_N,Y_N^2)/B_N>0\),

\[
\partial_{\log N}\log B_N=4c_N-12\theta_N+O(e^{-cN}/B_N).
\]

The new sign alone does not compare \(\theta_N\) with \(c_N/3\), control the signed integral of this difference, or close higher marginal responses. Positive-source fourth-root Minkowski and lattice convolution contraction apply to the raw fourth defect. They do not prove monotonicity of the variance-normalized Binder quantity. The fixed pure-power amplitude and full law convergence remain open.

There is a proved native monotonicity after mass normalization. With \(A_N=B_NV_N^2/N^{12}\), the growth term cancels exactly and

\[
\partial_{\log N}A_N\le-c\frac{\chi_{\lfloor N\rfloor}^3}{N^9}+Ce^{-cN}.
\]

Thus \(A_N\) decreases strictly at every sufficiently large real scale and tends to zero, using the retained bound \(A_N\le CN^{-2}\). Averaging the conditional raw cumulants over one center cell gives an exact heat-flow contraction at every scale. The cumulant of the random-center mixture also contains \(-3\operatorname{Var}_{\rm phase}(\operatorname{Var}(W_N\mid\mathrm{phase}))\), whose derivative sign is not supplied. These statements retain their respective normalizations and do not furnish a positive limiting Binder defect.

### Exact finite local components and the degree-four obstruction

The [local DLR amputation theorem](../work/local-dlr-four-point-amputation.md) proves \((G^{-1}D^{abc})_x\ge0\) at vertices of degree at most two, for arbitrary three sources including repetitions. At a degree-three vertex whose three neighbors are exactly a,b,c, it gives

\[
(G^{-1}D^{abc})_x=\frac{-d_x}{\tau_x}\,\mathcal R_x>0,
\]

where \(d_x<0\) is its cubic conditional-mean coefficient and \(\mathcal R_x\) is the squared regression residual of \(\sigma_a\sigma_b\sigma_c\) on all single spins. The formula permits arbitrary overlapping cycles in the rest of the graph. Finite local energy gives a volume-uniform bound under a bounded incident-coupling sum.

The [degree-four formula](../work/degree-four-walsh-sign-obstruction.md) exhibits a positive cubic coefficient even with ferromagnetic couplings. Its five-spin star still satisfies the full one-leg cone. Thus it refutes a common-sign local-coefficient extension only. The general amputated cone and the bulk degree-six response retain their own missing signs and elimination subtraction. The [independent](../work/review-local-amputation-and-degree-four.md) and [root](../work/review-local-amputation-root.md) reviews, together with the preserved exact certificates, approve only these declared claims.

### Exact phase averaging and the remaining entropy term

An independent uniform lattice phase and its own averaged variance give an exactly translation-stationary scalar family \(\bar Y_N\). Its MGF differs from the original by \(O_R(e^{-cN})\); the two families have identical scalar subsequential limits and equivalent full real-scale scalar convergence. No Lee--Yang property is asserted for the phase mixture.

At fixed positive observation noise, put \(Q_N(u)=\mathbb E[\bar K_N\mid\bar Y_N+\varepsilon G_0=u]\), let \(\mathsf S_N\) be the negative density score, and use the phase normalizing coefficient \(\bar c_N\). The exact entropy equation is

\[
\partial_t D_N=\bar c_N[(1+\varepsilon^2)I_N-1]+\operatorname{Cov}(Q_N(U),\mathsf S_N'(U)).
\]

The Fisher term is nonnegative. The conditional-energy/score-curvature covariance has no proved sign or summable bound. This equation identifies the term that still needs control; it does not prove a contraction or full law convergence. The centered pure-power normalization integral remains a separate unsolved estimate.

## Ninth batch: native variance curvature and quantitative fourth defect

All new scale limits below run through every sufficiently large real \(N=a^{-1}\). They use the exact prescribed free critical state. The complete proofs, their independent reviews, and the pinned source identities are indexed in [the batch source record](../input/weighted-capacity-sources.json).

### Gaussian variance and the pure-power priority

For \(w_N(x)=e^{-|x|^2/(2N^2)}\), let \(V_N=\mathbb E(\sum_xw_N(x)\sigma_x)^2\), \(\mathcal A_N=\sum_xw_N(x)^2\), \(k_N=\frac12\partial_{\log N}\log V_N\), and \(j_N=\frac12\partial_{\log N}\log\mathcal A_N\). The [exact Gaussian proof](../work/gaussian-variance-spectral-coercivity.md) retains every Poisson index and gives a positive Laplace representation for \(F(s)=V_{\sqrt s}/[(2\pi)^3s^3]\). There is a fixed \(d_0>0\) such that

\[
(\log F)''(s)\ge d_0/s^2,
\qquad
V_L\le\sqrt{V_NV_M}\left(\frac{L^2}{NM}\right)^{3-d_0},
\quad L^2=(N^2+M^2)/2.
\]

The three-scale inequality has no unspecified multiplicative prefactor. If \(u_N,v_N\) are the mean and variance of the dimensionless energy in that exact tilted Laplace representation, then

\[
k_N=3-u_N,\qquad \dot k_N=2(v_N-u_N),\qquad v_N\ge d_0.
\]

The auxiliary Laplace overlap and the actual same-configuration spin overlap are different quantities. Their difference is nonnegative and at most \(Ce^{-cN^2}\), uniformly for every \(M\ge N\). In particular the actual overlap is at most \(\operatorname{sech}(\log(M/N))^{d_0}+Ce^{-cN^2}\). The actual coupled variables also satisfy \(\|\dot Y_N\|_2^2\asymp1\). A nonzero derivative in this coupling does not preclude convergence in law.

A separate exact theta-product argument proves \(\partial_{\log N}\log(V_N/\mathcal A_N)>0\) for every real \(N>0\). With the already defined contact-normalized DLR score, the [quantitative continuation](../work/gaussian-contact-quantitative-lower-bound.md) proves

\[
-\mathbb E[T_N\dot Y_N]=k_N-j_N
\ge c\frac{\chi_{\lfloor N\rfloor}}{N^2},
\qquad
N^{2/3}(k_N-j_N)\longrightarrow\infty.
\]

Its proof keeps the exact lattice parity factor and uses the infrared upper bound to force half the weighted radial mass outside a ball of radius proportional to \(\sqrt{V_N/\mathcal A_N}\). The exponent \(j_N=3/2+O(e^{-cN^2})\) is the volume center. The critical exponent \(\kappa\), convergence of \(k_N\) to it, and a finite signed integral of \(k_N-\kappa\) remain unproved. Positive Laplace curvature does not decide the sign or integrability of \(v_N-u_N\); a homogeneous power has \(u_N=v_N\) despite positive curvature. The complete [independent](../work/review-gaussian-variance-coercivity-full-sequence.md) and [root](../work/review-gaussian-variance-coercivity-root.md) reviews retain this distinction, and the quantitative continuation has its own [review](../work/review-gaussian-contact-quantitative-lower-bound.md).

### Native capacity and the first normalized zero

For a finite free graph, write \(F=Gw\), \(V=w^{\mathsf T}Gw\), and let \(S\) have the original marked native odd-component law. Let \(K\) be one fresh independent sourced-plus-vacuum component on the full same graph. The [native capacity proof](../work/native-path-capacity-anchor.md) obtains

\[
\operatorname{Cap}_G(F;S)
=\sup_{\substack{v\ge0,\ v\ne0\\\operatorname{supp}v\subset S}}
\frac{(F\cdot v)^2}{v^{\mathsf T}Gv},
\qquad
\mathbb P(K\cap S\ne\varnothing\mid S)
\ge\frac{\operatorname{Cap}_G(F;S)}{2V},
\qquad
\delta\ge\frac{\mathbb E\operatorname{Cap}_G(F;S)}{4V}.
\]

Here \(\delta=(3-\mathbb EY^4)/2\), and the last step uses the previously audited finite native/augmented comparison. The query can depend on the entire observed native record because \(K\) remains independent. The proof also retains the negative term in the two-visit comparison and a sharpened nonnegative-vector capacity with kernel \(2G-G\circ G\); positive semidefiniteness of that kernel is not assumed.

Selecting first visits to successive maximum-norm shells on a native connecting path and averaging with the original ordered source-pair weights gives, for each fixed nonzero nonnegative Schwartz probe,

\[
\delta_{f,N}\ge\frac{c_f}{N^3}
\sum_{|z|_\infty\le\rho_fN}G(z)
\frac{1+|z|_\infty}{1+2\sum_{j=1}^{|z|_\infty}\Gamma(j)},
\qquad
\Gamma(j)=\sup_{|z|_\infty\ge j}G(z).
\]

The finite outer box tends to infinity at each fixed source scale. Only spin moments and finite deterministic correlation sums are passed to that limit; no nonlocal current-event limit or growing-window IIC theorem is presumed. No macroscopic source-separation probability is assumed.

The [strict weighted radial theorem](../work/weighted-radial-moment-growth.md) proves, for each fixed real \(r\ge2\),

\[
A_r(N):=\sum_{k=0}^{\lfloor N\rfloor}(k+1)^rG(ke_1),
\qquad
\frac{A_r(N)}{N^{r^2/(r+1)}}\longrightarrow\infty.
\]

It retains both terms of the critical Duminil-Copin--Panis denominator. Its strictness argument uses the all-ratio infrared comparison at one fixed earlier scale, followed by the correct order of limits. Applying \(r=3\), the native capacity bound, and the infrared path-energy bound gives

\[
\boxed{N^{3/4}\log(2+N)\,\mathcal B_{f,N}\longrightarrow\infty},
\qquad \mathcal B_{f,N}=3-\mathbb EY_{f,N}^4=2\delta_{f,N}.
\]

For the canonical Lee--Yang coordinates, \(\mathcal B=3\sum_jp_j^2\le3p_1\). Hence the first positive imaginary MGF zero distance obeys

\[
\boxed{r_{1,f,N}=o\!\left(N^{3/8}\sqrt{\log(2+N)}\right)}.
\]

This limits the rate at which the actual fourth defect can vanish and the first zero can escape. It still permits \(\mathcal B_{f,N}\to0\) and \(r_{1,f,N}\to\infty\). Under the separate hypothesis \(G(z)\asymp(1+|z|)^{-p}\), \(1<p\le3/2\), summable path energy yields \(\delta_{f,N}\ge c_fN^{1-p}\). That power-envelope statement remains conditional and is not uniformly stronger than every older bound near an endpoint.

The exact geometric obstruction is now explicit. Under that power envelope, a positive probability of native capacity of order \(N^p\) in a region where \(F\asymp N^{3-p}\) would provide a nonvanishing defect. A path guarantees only capacity of order \(N\). A legal odd-component record consisting of a small cube cycle joined to a long path can have mass of order \(N^p\) and diameter of order \(N\) while its capacity stays of order \(N\). This defeats a deterministic mass-plus-diameter inference; it makes no claim about the probability of those records under the actual critical native law.

### Audited existing inputs and concurrent work

The original unit already proved \(\chi_N/N^{4/3}\to\infty\). Its two complete proofs were read at commit `21bffd256553e5c1d07b0ba5a71c80418b238a84`, with the adoption recorded [separately](../work/review-susceptibility-growth-adoption.md). That existing result is credited rather than counted again. It also strengthens the previously proved even-field variance bound to \(o(N^{-1/3})\) and the DLR joint-source parameter to \(b_NN^{3/2}=o(N^{-2/3})\).

The [peer refresh](../work/review-annealed-local-current-refresh.md) checks the 3.3.3 unit's actual distant-source bridge, local integer-current coupling, fixed-hole ratio and microscopic translation estimates, keeping fixed windows and fixed defects distinct from growing ones. Those results are not prerequisites of the new capacity or Gaussian proofs. During publication preparation, a further concurrent pro-unit path-capacity theorem and 3.3.3 spectral theorem were found at `e31752d27c01e6aeeb1c8fe7573df25caf94681d`; the [additional read-only review](../work/review-concurrent-path-and-spectral-batch9.md) records their overlap and scope. No priority claim is made for the common path mechanism.

The concurrent spectral improvement is substantive: for every fixed \(0<\theta<1/3\), both the relative one-step covariance error and the distant-source bridge have a uniform bound with exponent \(\theta\). Through the already audited source-to-vacuum coupling, it permits growing inner windows \(r=\lfloor m^\alpha\rfloor\) for every fixed \(0<\alpha<1/6\). These are credited peer results, available for later research. They do not quantify the separate exterior source-change modulus, give the endpoint exponent, or supply the macroscopic signed response required by the original problem.

## Retained actual-model results

The [local odd-field proof](../work/local-odd-field-projection.md) and its [independent review](../work/review-local-odd-field-projection.md) establish the following for the exact prescribed critical free nearest-neighbor state.

* For every pair of fixed real local odd observables F,H, the ratio E[F τ_xH]/G(x) tends to L(F)L(H), along all distant endpoints and directions. The linear amplitude functional satisfies L(σ_v)=1; odd monomials have strictly positive amplitudes.
* With the reference spin variance normalization b_N, the residual b_N Σ_x[τ_xF−L(F)σ_x]f(x/N) tends to zero along all positive real N→∞, in every finite L^p, with every mixed residual moment, and in law in strong S′. The all-moment estimate is proved by GKS parity toggles before applying ordinary spin pairing.
* A fixed finite strictly positive bond perturbation has a finite positive far-field amplitude ratio. The source-incident single-edge current tends to Poisson(β_c), with an exact total variation error in terms of G(x−v)/G(x)−1. Joint edge independence is not asserted.
* The inspected additive gradient and strict logarithmic lower-growth bound give uniform relative translation stability for displacements of size O(log |x|). They do not control displacements proportional to |x|.

The odd-projection results use Panis v1’s qualitative current IIC and fixed-window mixing in d≥3. Uniform exponential current bounds justify all unbounded local insertions. The proof's constants and limit order have been checked; no growing-support version of the IIC theorem is presumed.

## Quantitative even fields and projection of every fixed local observable

The [even/all-local theorem](../work/even-and-all-local-projection.md), with [two](../work/review-even-local-fields-full-sequence.md) [independent reviews](../work/review-even-local-fields-source-audit.md), extends the fixed-local result beyond odd observables. For two fixed even local functions E,H,

\[
|\operatorname{Cov}(E,\tau_xH)|\le C_{E,H}G(x)^2.
\]

The proof first establishes a finite-current switching inequality by exact edge-color counting, then applies ordinary pairing and a fixed-shift GKS bound. The spin-correlation inequality is passed to infinite volume before any asymptotic estimate. This even-sector result needs no current-IIC convergence.

Writing \(\mathcal E_N(f)=b_N\sum_x(\tau_xE-\mathbb EE)f(x/N)\), the native infrared bound and an explicit weighted lattice sum give

\[
\operatorname{Var}\mathcal E_N(f)
\le C_{E,s,\psi}\frac{N}{\chi_{\lfloor N/4\rfloor}}p_s(f)^2
=o(N^{-1/3})\,p_s(f)^2.
\]

The displayed improvement uses the original unit's strict susceptibility refinement, completely rechecked in this batch; the earlier logarithmic conclusion remains valid. It is uniform over a bounded test-seminorm ball, for every sufficiently large real N. Its constant and onset may depend on the fixed observable. The centered moment theorem upgrades this to all finite Lp norms, all mixed residual moments, and strong S′ law convergence to zero.

For any fixed real local O, define \(\ell(O)=L(O_{\rm odd})\). Combining the centered even result with odd projection proves

\[
b_N\sum_x[\tau_xO-\mathbb EO-\ell(O)\sigma_x]f(x/N)
\longrightarrow0
\]

with the same full real-scale, moment, and topology conclusions, and

\[
\frac{\operatorname{Cov}(O,\tau_xP)}{G(x)}
\longrightarrow\ell(O)\ell(P).
\]

For \(\ell(O)\ne0\), the centered raw reference variance satisfies \(V_O/V_\psi\to\ell(O)^2\), identifying its own positive normalizer asymptotically. These are microscopic amplitude and field-comparison results at the still-unknown spin normalization. They do not determine that normalization or assert vanishing of the energy field under its own normalization.

## Exact DLR score: an auxiliary full sequence and a normalization obstruction

The [score structure proof](../work/dlr-score-structure.md) works directly with
\(D_x=\sigma_x-\tanh(\beta_c\sum_{y\sim x}\sigma_y)\). Its covariance is zero beyond nearest neighbors, but its zero-frequency coefficient is strictly positive. A noncancelling fifth-order conditional spin coefficient gives, for every finite signed weight family,

\[
c_{\beta_c}\sum_xw_x^2
\le\operatorname{Var}\sum_xw_xD_x
\le2\sum_xw_x^2,\qquad c_{\beta_c}>0.
\]

The independent parity argument supplies a uniform exponential envelope. The [white-noise theorem](../work/dlr-score-white-noise.md) consequently has the following **actual-model auxiliary** full-sequence conclusion:

\[
W_N(f):=N^{-3/2}\sum_x f(x/N)D_x
\Longrightarrow W(f),\qquad
\mathbb E W(f)W(g)=s_D\int fg.
\]

This holds along every positive real scale, in strong S′ and with all mixed Schwartz moments. Along any subsequence on which the spin field \(X_N\) has a tangent \(U\), the joint limit is \((W,U)\) with independent components. For fixed score tests and a bounded spin phase, the joint moment factorization error is \(O(N^{-1}+\epsilon_N)\), where \(\epsilon_N=b_NN^{3/2}\to0\). The [labeled-component review](../work/review-dlr-score-white-noise.md) and [separate complex Stein proof](../work/review-dlr-score-stein-and-sources.md) verify the result by different arguments. The necessary pair self-averaging follows from the proved even-local covariance bound, without a Gibbs mixing-rate or a spin power-law premise.

The contact response survives one order below that independent limit:

\[
\epsilon_N^{-1}\mathbb E[W_N(f)e^{iX_N(g)}]
=i\kappa\left(\int fg\right)\mathbb E e^{iX_N(g)}
+O(N^{-1}+b_N),\qquad
\kappa=\mathbb E\operatorname{sech}^2\!\left(\beta_c\sum_{y\sim0}\sigma_y\right).
\]

The contact-normalized insertion has variance of order \(\chi_N\), hence diverges. The fixed local representative \(m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\) has the same spin projection as \(\sigma_x\), but its vanishing spin-scale residual has a nonzero limiting pairing with the amplified score. Thus the local projection theorem cannot be multiplied by that insertion.

For the variance-one reference smear \(Y_t\), its contact-normalized score \(T_t\), \(t=\log N\), and \(A_N=\sum_x\psi(x/N)^2\), the scalar identity is

\[
\log\frac{b_{\lambda N}}{b_N}
=-\frac12\log\frac{A_{\lambda N}}{A_N}
+\int_{\log N}^{\log N+\log\lambda}\mathbb E[T_t\dot Y_t]\,dt.
\]

Native susceptibility growth forces the negative accumulated response, after subtracting \((T+\log T)/2\), to tend to positive infinity. It cannot be discarded as an integrable error. Neither the response's limiting mean nor the integral of its centered drift has been determined. The requested spin full sequence, its pure-power amplitude, and a persistent non-Gaussian witness therefore remain open.

The [strengthened Gaussian-smoothing proof](../work/dlr-score-smoothed-projection.md) controls the conditional projection of this otherwise divergent insertion. Write \(U_{N,\varepsilon}=Y_N+\varepsilon Z\) with independent standard Gaussian \(Z\), let \(p_{N,\varepsilon}\) be its density, and set \(S_{N,\varepsilon}=-p'_{N,\varepsilon}/p_{N,\varepsilon}\). Then

\[
\left\|\mathbb E[T_N\mid U_{N,\varepsilon}]
-S_{N,\varepsilon}(U_{N,\varepsilon})\right\|_2
\le C_\psi\left[
\frac1{N\varepsilon}
+b_N\varepsilon^{-2}e^{C_\psi b_N^2/\varepsilon^2}
(1+b_N^2/\varepsilon^2)\right].
\]

Since \(b_NN^2\to0\), this is a vanishing **global** error for every shrinking radius with \(N\varepsilon_N\to\infty\). Weighted Cauchy--Schwarz and an exact shifted Gaussian kernel integral account for the small-density region without assuming independence of the error coefficient and the spin smear. An explicit Chebyshev lower bound separately gives compact-uniform comparison when \(\varepsilon_N\sqrt{\log N}\to\infty\). The updated independent review verifies both rates. These results do not establish convergence of the same-scale density score itself, an unsmoothed density or Fisher-information limit, or a unique spin tangent. The remaining obstacle is the cross-scale response, not an unaccounted denominator in these proved smoothed estimates.

## Positive-probe tail bounds without a power-law assumption

The [positive-probe and Gaussian-dilation proof](../work/gaussian-dilation-sign-diagnostics.md), checked in the [source/probability audit](../work/review-gaussian-dilation-and-tails.md) and an [independent packing review](../work/review-positive-probe-packing.md), gives actual all-scale estimates for every fixed real nonzero \(f\in\mathcal S\) with \(f\ge0\). Put

\[
S_{f,N}=\sum_x f(x/N)\sigma_x,\qquad
Y_{f,N}=S_{f,N}/\sqrt{\mathbb E S_{f,N}^2},\qquad
\mathcal B_{f,N}=3-\mathbb E Y_{f,N}^4.
\]

First, for all sufficiently large real \(N\),

\[
2-\mathcal B_{f,N}
=\mathbb E[(Y_{f,N}^2-1)^2]\ge\delta_f>0.
\]

The finite algebra behind this bound is
\(\operatorname{Var}(S^2)\ge4(\operatorname{Var}A\operatorname{Var}B-\operatorname{Cov}(A,B)^2)\)
whenever \(S=A+B+C\) is a decomposition into positive-coefficient spin sums. Two small identical bumps inside a positive ball of \(f\), with separation large relative to their size, have normalized cross covariance at most \(1/2\), and each has a fixed positive fraction of the total variance. The proof uses exact lattice translations and the native \(C/R\) comparison, with no asymptotic power law.

More generally, one can fit \(m\) disjoint identical bumps of physical radius comparable to \(m^{-1/3}\). The sliding infrared inequality gives each block the variance fraction \(c_f m^{-5/3}\). The four-point pairing bound and Paley–Zygmund give probability at least \(1/24\) that each block exceeds the square root of half its variance. FKG applies to those \(m\) increasing events **and** the event that the exact positive-coefficient remainder is nonnegative. Thus

\[
\mathbb P(\pm Y_{f,N}\ge c_fm^{1/6})
\ge\tfrac12\,24^{-m},
\qquad m\ge1,\quad N\ge C_fm^{1/3}.
\]

All constants and the real-scale threshold are uniform in the integer block count. Fixing \(m\) before a subsequence limit, closed-set Portmanteau gives for every own-variance-normalized scalar tangent

\[
\mathbb P(\pm Y_f\ge x)\ge e^{-C_f(1+x^6)}
\quad(x\ge0),
\qquad
c'_f|t|^{6/5}-C''_f
\le\log\mathbb E e^{tY_f}\le t^2/2.
\]

The constants are independent of the selected tangent. The independent multinomial/GKS calculation also gives
\(\|Y_{f,N}\|_{2m}\ge c_f m^{1/6}\)
on the same range. These are stronger distributional restrictions than nonzero variance: every positive-probe tangent has unbounded support in both directions. They supply no lower bound on \(\mathcal B_{f,N}\) away from zero and therefore do not supply the required non-Gaussian anchor.

### Quantitative Lee–Yang remainder and its exact limitation

The [tail-to-zero-mass theorem](../work/positive-tail-lee-yang-mass-bound.md), with its [independent review](../work/review-positive-tail-lee-yang.md), uses the actual scalar law's canonical representation

\[
M(z)=e^{gz^2/2}\prod_{j\ge1}(1+p_jz^2/2),\qquad
g+\sum_jp_j=1,\quad p_1\ge p_2\ge\cdots\ge0.
\]

Convexity of \(\Lambda=\log M\), applied to the complete MGF, gives
\(\Lambda'(t)/t\ge c_ft^{-4/5}\) for all sufficiently large real \(t\).
The locally uniformly convergent product derivative is
\[
\Lambda'(t)/t=g+\sum_j\frac{p_j}{1+p_jt^2/2}.
\]
Bounding the first \(J\) summands by \(2/t^2\) each and choosing \(t=A_fJ^{5/6}\) proves the actual-tangent estimate

\[
\boxed{g+\sum_{j>J}p_j\ge c_fJ^{-2/3}\quad(J\ge1).}
\]

The constant is uniform over all scalar tangents of the fixed positive probe. If \(g=0\), then \(\sum_jp_j^{3/5}=\infty\), equivalently \(\sum_jr_j^{-6/5}=\infty\) for its positive zero distances. These are restrictions on the high-index variance mass of a single limiting law. The Gaussian entire factor is not asserted to be an independent Gaussian component.

The proof includes an explicit sharp comparison: a variance-one independent-sign series with coefficients proportional to \(j^{-5/6}\) has zero masses with ordered tail comparable to \(J^{-2/3}\). Standardized sums of independent copies retain the same lower-tail constants uniformly and have \(g=0\) in every member, yet their largest zero mass tends to zero and their laws converge to a Gaussian. Alternating with the original series gives two distinct subsequential laws under the same abstract constraints. These are comparison probability laws, not constructions in the prescribed lattice state. They show precisely that the new tail theorem, even with a vanishing prelimit Gaussian coefficient, does not imply a persistent non-Gaussian anchor or full-sequence law convergence.

## Signed Binder response and the unresolved Gaussian average

The [current-response proof](../work/signed-cumulant-current-response.md) and [independent audit](../work/review-signed-cumulant-current-response.md) retain a direct finite colored-edge count, including all endpoint coincidences:

\[
K_4(a,b,c,d):=-U_4(a,b,c,d)
=2G(a-b)G(c-d)\,r(a,b;c,d),\qquad0\le r\le1.
\]

In infinite volume the endpoint kernel \(r\) is defined by this spin-correlation ratio, or equivalently by the corresponding finite-box probability limits. Local current convergence is not used to assert convergence of a nonlocal event. Sample two endpoint pairs independently with weights \(w_xw_yG(x-y)/V_w\), and then sample an indicator \(I\) with this kernel. With \(h=\dot w/w\) and \(H_4=\sum_{i=1}^4h(X_i)\),

\[
\mathcal B(w)=2\mathsf Q_w(I),\qquad
\dot{\mathcal B}
=2\operatorname{Cov}_{\mathsf Q_w}(\mathbf1_I,H_4).
\]

This is the signed response of the normalized cumulant, with the variance derivative included. A uniform sign for arbitrary increasing positive source weights is false in the prescribed model: the exact two-spin formula has both signs. An additional three-spin example retains a positive derivative while the growing remote source weights remain smaller than the anchor weight. Those finite-source examples do not address dilation of one fixed smooth profile.

For the fixed Gaussian \(w_N(x)=e^{-|x|^2/(2N^2)}\), define
\(R_2(d)=|d|^2/2\), \(d_1=0\), and
\(R_4(d_2,d_3,d_4)=\sum_{i=1}^4|d_i-\bar d|^2\).
Let \(\mathbb E_{2,N}\) denote the relative-displacement law with weights
\(G(d)e^{-R_2/(2N^2)}\), and \(\mathbb E_{4,N}\) the law with weights
\(K_4(0,d_2,d_3,d_4)e^{-R_4/(2N^2)}\). Summing the common translation exactly gives

\[
\partial_{\log N}\log\mathcal B_{f,N}
=-3+\mathbb E_{4,N}(R_4/N^2)
    -2\mathbb E_{2,N}(R_2/N^2)+O(e^{-cN^2}).
\]

The error and its derivative are both proved from the Gaussian Fourier sum. Strictly positive diagonal terms suffice for the normalization of the relative laws; no scale-uniform positive Binder bound is hidden here.

The subsequent native diagnostics establish three precise facts. The actual Gaussian Binder deficit decreases for every sufficiently small positive width. Repeated-label current meeting likelihoods, and even the raw connected four-point kernel, need not decrease with total relative spread. On a two-site source, meeting conditioning increases both extreme endpoint-radius probabilities, so no stochastic order can hold uniformly after all endpoint restrictions. The repeated-label configurations and the extra endpoint conditioning matter: none of these counterexamples decides the **unconditioned Gaussian average** at large \(N\), or a comparison confined to separated macroscopic endpoints.

An estimate such as
\(\mathbb E_{4,N}R_4\le2\mathbb E_{2,N}R_2+3N^2\)
would give an eventually nonpositive logarithmic response up to an integrable lattice error. That estimate has not been established. Even convergence of this one Binder coordinate could give limit zero and would leave the other normalized source-law coordinates uncontrolled.

### Updated collision route from the parallel units

The [pre-publication peer audit](../work/review-native-collision-and-occupation.md) checks the new finite theorem in the second unit at its pinned source commit. For the original physical defect \(\delta\) and one **native odd component** sampled under its original law, let \(\theta^{\rm na}\) be its collision probability with an independent full-domain component of a sourced plus a sourceless current, sampled with the original source variance. Then

\[
\delta\le\theta^{\rm na}\le2\delta-\delta^2
\]

on every finite free ferromagnetic graph. Complete inside-record factors and the surviving source variance were checked; no power law or small-defect hypothesis enters this finite comparison.

For a fixed nonzero nonnegative compact smooth probe and each sufficiently large real \(N\), hold its lattice source fixed while the free outer-box radius \(L\to\infty\). Finite spin moments give \(\delta_{N,L}\to\delta_N=\mathcal B_N/2\). Consequently

\[
\Theta_N:=\limsup_{L\to\infty}\theta^{\rm na}_{N,L},
\qquad
\delta_N\le\Theta_N\le2\delta_N-\delta_N^2.
\]

In particular, a bound \(\Theta_N\ge\varepsilon>0\) for all sufficiently large real \(N\) would prove

\[
\mathcal B_N\ge2(1-\sqrt{1-\varepsilon})>0.
\]

This retained implication uses no infinite-current component law and makes no interchange of source scale with outer volume. It updates the obstacle accurately: the one-native/independent-full-augmented **comparison** is now available, but its uniform positive collision lower bound remains unproved. A statement about two augmented components is a different premise.

The parallel survival-weighted occupation theorem controls its stated moment-transport error at the squared-covariance budget. Removing its factor \(V_D/V\) would change the experiment. Its natural growing mass scale and physical nonmeeting mass quantile add a two-sided power assumption; the latter also assumes a sufficiently small defect. Its occupied union component contains unmarked pieces of the first current and is not an independently sampled native component. The new polynomial and logarithmic defect lower bounds in those conditional routes still tend to zero. They are not used here as the positive anchor.

## Conditional full-sequence improvement

The [Lee–Yang coordinate theorem](../work/lee-yang-coordinates.md) identifies scalar standardized law convergence with convergence of every ordered normalized inverse-square zero mass p_j, equivalently ℓ¹ convergence of the squared masses. It retains escaping variance as the Gaussian exponential in the canonical entire function; it does not assume that every abstract parameter sequence defines a probability law.

The entire function can be approximated uniformly from its first J roots with error at most |z|⁴ exp(|z|²/2)/(32J). The exact geometric response has budget J_f(t)=Σ_j p_j²|ℓ_j−k_f|. Its high-index tail is at most 2L_f/(J+1), with L_f bounded along fine scales. Thus a cutoff J(t)=ceil((1+t)^(1+ε)) makes the omitted tail integrable. The new estimate still needed is convergence or a suitable integrable centered response for the retained low roots of each determining positive probe.

The [fourth-moment theorem](../work/fourth-moment-variance-reconstruction.md) removes the separate relative-variance premise when a non-Gaussian anchor exists. For an anchor h with fourth deficit at least b_*>0, the deficits of h and h+m⁻¹τ_(m³)f recover V_a(f)/V_a(h) with error C(m⁻²+a), uniformly in sufficiently large m and fine a. Native cross covariance is O(1/R), and the lattice-rounding correction is applied only to the already reconstructed variance.

Consequently, full standardized positive-source shape convergence plus one non-Gaussian source implies the full variance-normalized non-Gaussian field limit, all mixed Schwartz moments, covariance uniqueness, and regular variation. These are conditional implications. Neither premise has been established for the prescribed model.

## Block scales and source responses

The [growing-block theorem](../work/growing-block-normalization.md), independently checked in [two](../work/review-growing-block-full-sequence.md) [reviews](../work/review-growing-block-source-audit.md), gives for symmetric cube averaging \(T_{R,N}\) and the normalized reference probe

\[
\|X_N(T_{R,N}\psi-\psi)\|_{L^p}
\asymp_{p,\psi}\min\{1,(R/N)^2\},
\quad R\in\mathbb N,\quad N\ge N_0,
\]

for every fixed finite \(p\ge1\). For \(R\le N\), the corresponding upper estimate holds for every Schwartz test. For \(R/N\to\infty\), the reference residual variance is \(1+O(N/R)\). These actual-model bounds compare smoothing at one observation scale; they give no ratio between the normalizers at two observation scales. They rule out replacing macroscopic blocking by fixed-local projection.

A repaired diagonal construction gives some slowly growing local supports with residual convergence on every Schwartz test and in strong S′. Its thresholds use a test-uniform covariance seminorm and compensate for the varying moment constants. It gives no prescribed polynomial support scale. For majority, the earlier absolute Walsh-coefficient constant grows exponentially with block volume even after projection normalization. The subsequent convex-order theorem below replaces that moment bound by polynomial constants; the earlier exponential calculation remains valid for its specified coefficient constant.

The [source-response bridge](../work/iic-lee-yang-response-bridge.md) and its [review](../work/review-iic-lee-yang-response.md) prove that fixed local odd projection survives all fixed-order geometric derivatives and all compact entire source jets. Separate variance normalization preserves this equivalence when the projection amplitude is nonzero.

The same note gives an exact two-endpoint positive-source example in the prescribed critical state. When the two lowest normalized zeros merge, every fixed entire source derivative of two source paths can agree asymptotically while their individual centered root velocities have different limits. Both root coordinates still converge, and this is not a counterexample to the fixed smooth-probe scale-limit target. The stable transferred object is the signed response of a separated zero cluster:

\[
\partial_t\sum_{\lambda_j\in\Gamma}h(\lambda_j)
=-\frac1{2\pi i}\oint_\Gamma h'(z)\frac{\partial_t\varphi_t(z)}{\varphi_t(z)}\,dz.
\]

The formula remains valid through internal mergers when the contour stays uniformly zero free. Local replacement transfers this response; its convergence, vanishing, or integrability for the spin family is still unproved.

## Convex order removes the exponential moment loss

The [coordinate-oscillation theorem](../work/lipschitz-local-odd-moment-comparison.md) and its [two](../work/review-lipschitz-moments-full-sequence.md) [reviews](../work/review-lipschitz-moments-source-audit.md) prove the following. For any real odd spin function F, let \(a_i\) be one-half of its coordinate oscillation and \(H_F=\sum_i a_i\sigma_i\). Then

\[
\mathbb E\Phi(F)\le\mathbb E\Phi(H_F)
\quad\text{for every finite convex }\Phi,
\qquad
\mathbb E F^{2m}\le(2m-1)!![\operatorname{Var}H_F]^m.
\]

The convex comparison uses FKG and spin-flip symmetry; the final moment estimate also uses the ordinary linear-spin pairing theorem. No monotonicity of F is required. The direct odd-power expansion supplies an independent proof of the even-moment comparison. This is convex domination by an Ising linear source; it is not full convex domination by a Gaussian variable.

For a local odd O, set \(A_O=\sum_i a_i(O)\). The signed smeared-field bound becomes

\[
\mathbb E\left|b_N\sum_x\tau_xO f(x/N)\right|^{2m}
\le(2m-1)!!A_O^{2m}[Q_N^+(f)]^m.
\]

This replaces the inverse-correlation Walsh constant and gives \(|L(O)|\le A_O\). Majority on m spins has \(A=m\), and its spin-projection-normalized field has moment constant at most \(m^2\). Its residual constant is at most \(m^2+1\). The independent supplement also proves a replica convex-order bound for arbitrary centered functions, with Gaussian even-moment proxy \(2\operatorname{Var}H_F\).

The moment cost has therefore improved from exponential to polynomial for majority. The rate of covariance cancellation for a growing support is still unproved. Linear averages already have \(A=L=1\) at every radius while retaining the macroscopic convolution residual, so uniform moment bounds cannot by themselves close that gap.

## Evidence and next estimates

The [source audit](../work/source-audit.md) checks the original quantifiers, critical Gibbs-state uniqueness, the published two-point lower inequality, normalized compactness, and the distinctions between regular variation, amplitude, and law shape. The available nonlinear lower inequality has growing slack throughout the candidate interior exponent range; it cannot be treated as an asymptotically saturated equation.

The earlier entrance route retained an r²/m error at macroscopic radii. The subsequently reviewed native/augmented comparison and source-switching couplings sharpen the correct questions, but do not supply a positive collision anchor or the required common-odd-source exterior mixing. The present Gaussian heat route now signs the real mixed energy transform and bounds the fourth response quantitatively. Its magnitude relative to variance centering, its centered scale variation, and the separate conditioned entropy response remain uncontrolled. The exact nonzero cumulative terms must be retained in any proposed closure.

The remaining estimates on the present route are concrete and independent:

1. Control the actual mixed Gaussian gradient-energy transform or conditioned dilation velocity well enough to establish full-scale scalar law convergence. Equivalently, establish full-scale convergence of the low normalized root coordinates for a countable determining positive cone, or an adequate macroscopic signed cluster-response bound. Individual-root estimates must account for the proved merger instability. The omitted high roots already have a uniform summable budget at the displayed cutoff.
2. Establish one persistent non-Gaussian anchor, for example a positive limiting fourth deficit. The finite native/augmented comparison and new adaptive capacity theorem give a concrete sufficient condition: the original native expectation of \(\operatorname{Cap}_{G_L}(G_Lw_N;S)/V_{N,L}\) must have a positive lower bound after fixed-source free exhaustion, uniformly as \(N\to\infty\). The proven path bound and strict radial moment growth give a quantitative decaying lower bound, but do not establish this condition. Neither a mass estimate alone nor mass together with a macroscopic diameter supplies the needed capacity.
3. After regular variation identifies κ, establish a finite signed integral of k_ψ(t)−κ, where k_ψ=½∂_t log V_ψ. This is equivalent to a positive finite limit of e^(−2κt)V_ψ(t), and remains separate from regular variation. For the Gaussian probe, the exact new identity is \(\dot k=2(v-u)\). Uniform positive curvature and the signed contact relative to the volume center do not yet control this centered drift.

The strict target exponent range and the full OS/Möbius assertions also retain their own obligations. No unreviewed endpoint or arbitrary-tangent package is imported to discharge them.

## Verification and retained scope

Complete independent reviews accompany the local-odd, Lee–Yang, fourth-moment, block-scale, source-response, convex-moment, and even/all-local proofs. The [finite-check report](research-identities.json) records 52,269 passing comparisons, including 19,078 exact rational comparisons. These validate finite identities and implementations, with explicit binary64 and truncation limits. They do not establish the open asymptotic inputs.

The new [DLR report](dlr-score-identities.json) separately records **371 exact rational checks**: all six degree-five coefficients at three couplings, biased-product coefficients, the missing degree-six term, every possible overlapping cubic-star displacement, and finite Boltzmann contact/covariance/nonlinear integration-by-parts identities. It uses no numerical value of \(\beta_c\) and performs no numerical scaling-limit test. Complete proofs and independent graph/Stein/smoothing reviews establish the infinite-volume statements; the finite checker supplements their algebra. An [additional independent smoothing audit](../work/review-dlr-gaussian-smoothing.md) verifies the global estimate with shrinking noise.

The source audit records the accepted IIC version's unchanged needed quantifiers and its theorem renumbering. The continuation also preserves a [pinned thermal and random-domain audit](../work/review-thermal-and-domain-sources.md): the proposed Gaussian quadratic-energy and complete cooling comparisons were already proved in another unit, and are not counted again as new results. Their independent finite arguments are separated from qualified CJN-dependent implications. Prior conditional-centering CLTs are recorded as literature context; the present weighted score and joint-spin statements retain their own complete proofs. All source theorem applications remain tied to their actual state, dimension, and order of limits.

The ninth-batch [capacity report](native-capacity-identities.json) adds 1,115 exact rational comparisons on five finite graphs. Every integer current is summed through exact zero/positive-even/odd edge classes, with independent spin enumeration as a check. It covers repeated marks, one- and two-visit formulas, the retained two-visit subtraction, both capacity quotients, and the adaptive native average. Three explicit test vectors per set are checked; the variational optimization itself is proved analytically. The [independent implementation review](../work/review-native-capacity-oracle.md) records these limits. No critical coupling approximation or scaling experiment is used.

No claim is made that the original problem, either initial priority, or a non-Gaussian subsequence has been established. No proof in another unit is modified by this work.
