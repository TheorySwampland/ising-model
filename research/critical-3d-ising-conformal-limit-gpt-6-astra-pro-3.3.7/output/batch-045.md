# Batch 045 — fixed-coupling cycle calibration of vacuum cost and retained response

**Unit:** Ising 3.3.7. **Date:** 2026-10-13 UTC. **Original target:** OPEN.

This batch contains one mathematical object, VCC045: an exact finite-cycle calibration and a conditional application of an already established vacuum-cost modulus to the original physical deletion experiment. Its sole complete noncontributor review is PASS, with zero mandatory mathematical or source/scope revisions. Both mathematical authors have actually read and accepted that review. This is a scientific report of those completed actions, not a publication receipt.

## 1. Result and its scope

On a path of length \(m\), add one chord between its endpoints. Keep every path interaction \(J>0\) and the chord interaction \(h>0\) fixed as \(m\to\infty\); one may set \(h=J\). The resulting graphs are simple cycles of degree two. For the actual vacuum-label law followed by an independent fresh lower FK configuration, the mean optimal parity-repair cost equals the retained-edge response. Both vanish after normalization by the full source variance. The full response and all optimized sharp/coarse partial-saturation budgets instead have strictly positive normalized limits.

Every selector bounded between zero and one has a vanishing normalized joint cost/square witness, uniformly over the selector. Thus a positive full compensation or a positive saturation budget alone cannot force such a witness on this finite-graph class. This does not contradict the peer VC50 modulus: that modulus controls a joint witness by the true repair mean in the appropriate direction. It also differs from VC50's separate construction separating repair mean from retained response; in the present cycle they are equal.

The same-law deletion application keeps the original complete q-component prior and the original plane variance. It yields an inverse-witness lower bound minus the genuine compensation budget. A positive result still requires a witness large enough to exceed that budget. No such original-model positive floor is established here.

The cycle is not the original full nearest-neighbor lattice, its macroscopic plane-source experiment or its FCS distribution of holes and rungs. It is therefore not a counterexample to the original three-dimensional problem. No exhaustive historical or repository priority claim is made.

## 2. Exact finite experiment

Write
\[
 r=\tanh J,\qquad t=\tanh h,\qquad g=r^m,\qquad
 T=(\sigma_a+\sigma_b)/2,\qquad Z=1+tg .
\]
Here \(m\ge2\), so the chord does not duplicate a path edge. The endpoint weights are both \(1/2\); all other source weights are zero. Zero source weight does not remove a vertex from the graph or from parity constraints.

The lower free FK law on a tree is independent bond percolation with probability \(r\), not \(1-e^{-2J}\). For the lower endpoint-connectivity indicator \(I\), \(\phi_H I=g\), and the total source square is
\[
 S_H=(1+I)/2 .
\]
The CTS off-diagonal square is instead \(S=I/2\), with \(Q=1/2\). These diagonal conventions remain distinct throughout.

The added-edge list has two labels. Their actual probabilities are
\[
 \lambda(\varnothing)=Z^{-1},\qquad
 \lambda(\{e\})=tg/Z .
\]
The physical spin partition ratio is \(\cosh h\,Z\). The full retained-edge FK marginal has density \((1+tI)/Z\) against the lower law, and equals
\[
 Z^{-1}\phi_H+(tg/Z)\phi_H(\,\cdot\mid I=1).
\]
The repair experiment uses the product law \(\lambda\otimes\phi_H\): after drawing the label, draw a fresh lower configuration. Its lower sample is not drawn from this upper mixture. Replacing the nonempty-label weight by \(t/(1+t)\) would change the law.

The full path is the unique parity repair for the chord label; the empty label has empty repair. Consequently the repair cost is \(1/2\) exactly when the label is the chord and \(I=0\). Elementary high-temperature expansions give the following exact quantities.

| Quantity | Exact value |
|---|---|
| Mean repair cost \(P_m\) | \(tg(1-g)/(2Z)\) |
| Retained response \(R_m^{\rm ret}\) | \(P_m\) |
| Full endpoint correlation | \((g+t)/Z\) |
| Full source variance \(V_m=\mu_{\rm full}T^2\) | \((1+g)(1+t)/(2Z)\) |
| Full compensation \(c_m\) | \(t(1-g^2)/(2Z)\) |
| Difference \(c_m-R_m^{\rm ret}\) | \(t(1-g)/(2Z)>0\) |
| Complete-saturation budget \(U_m\) | \((1-g)/2\) |

The repair identity follows from tree parity uniqueness. The retained response follows from \(t\operatorname{Cov}(S_H,I)/Z\). The full correlation has two odd high-temperature subgraphs, the path and the chord, with weights \(g,t\); the even denominator is \(1+tg\). These calculations retain the true denominator and all parity sectors.

## 3. Complete optimization and selector bounds

There are exactly two allowed label families containing the empty label. For the empty-only family, saturation is automatic and the sharp budget equals \(c_m\); the coarse budget is \(t/2\). For the full family, saturation is \(I=1\), of positive probability \(g\), and both budgets equal \(U_m\). Therefore
\[
 A_m^*=c_m,\qquad B_m^*=\min\{t/2,U_m\}.
\]
Indeed \(c_m/U_m=t(1+g)/(1+tg)<1\) and \(c_m\le t/2\). A common all-open repair on a path contains the entire path and yields the same event \(I=1\), so adding that option does not improve these minima. Rarity of the saturation event is not discarded.

Let \(G\) denote the random repair cost. On its only positive-cost event, \(G=S_H=1/2\). Hence
\[
 \frac{E G^2}{V_m^2}
 =\frac{E(S_HG)}{V_m^2}
 =\frac{tg(1-g)(1+tg)}{(1+g)^2(1+t)^2}.
\]
For every measurable \(0\le\chi\le1\), including arbitrary label and fresh-configuration dependence,
\[
 0\le\frac{E[\chi(G^2+S_HG)]}{V_m^2}
 \le\frac{2tg(1-g)(1+tg)}{(1+g)^2(1+t)^2}\longrightarrow0 .
\]
The upper value is attained by \(\chi=1\); the statement is uniform over all such selectors.

Since \(g\to0\) and \(V_m\to(1+t)/2>0\),
\[
 \frac{P_m}{V_m}=\frac{R_m^{\rm ret}}{V_m}\to0,\qquad
 \frac{c_m}{V_m},\frac{A_m^*}{V_m},\frac{B_m^*}{V_m}
 \to\frac{t}{1+t}>0,\qquad
 \frac{U_m}{V_m},\frac{Q}{V_m}\to\frac1{1+t}>0 .
\]
Eventually \(g<1-t\), which pays the asserted coarse-budget limit. In particular there is no vanishing uniform upper modulus for full compensation as a function of the true normalized repair mean on this finite class. This statement does not reverse the peer's proved modulus or cover unbounded selectors.

## 4. What transfers to the original physical deletion experiment

The original critical state remains \(\mu\). Fix nonzero nonnegative summable upper and plane sources \(w,\ell\), with
\[
 U_w=\sum_{x_1>0}w_x\sigma_x,\quad Q_w=(U_w-\theta U_w)/2,\quad
 T_\ell=\sum_{i\in P}\ell_i\sigma_i,\quad
 z_w=\mu Q_w^2,\quad V=z_\ell=\mu T_\ell^2 .
\]
The actual complete-component prior is
\[
 \pi_w(C)=W_C^2\mathbb B(E_C)/z_w,\qquad \sum_C\pi_w(C)=1 .
\]
Here \(P=\{x_1=0\}\), \(W_C=\sum_{x\in C}w_x\), and \(E_C\) is the event that \(C\) is a complete active q component in the actual folded law. This is the FCS q-component prior, not a selected first-pair current-history prior.

For each finite \(C\), delete all original edges incident to \(C\cup\theta C\); retain the removed vertices as isolated vertices. Let \(K_C^{\rm d}\) be that finite edge list and \(\phi_C^{\rm d}\) the retained free FK law. With \(t_c=\tanh\beta_c\), use all labels in
\[
 \lambda_C^{\rm d}(B)=
 \frac{t_c^{|B|}\phi_C^{\rm d}I_{\partial B}}
 {\sum_{A\subseteq K_C^{\rm d}}t_c^{|A|}\phi_C^{\rm d}I_{\partial A}},
 \qquad
 \mathbb Q^{\rm d}(dC,dB,d\omega)
 =\pi_w(C)\lambda_C^{\rm d}(B)\phi_C^{\rm d}(d\omega).
\]
Here \(I_{\partial B}\) requires each lower FK component to contain an even number of vertices in the parity boundary \(\partial B\). The empty label pays positivity. Infeasible labels have zero mass. Isolated vertices still impose their parity constraints. Conditional on \(C,B\), the lower sample is fresh.

With the full finite-parity repair infimum \(G\), put \(z=G/V\), \(x=S_C^{\rm d}/V\). Existing FRC couplings provide an upper retained square \(yV\) with \(0\le z\le y-x\). Only after the complete label mixture does its upper marginal become a restriction of the original full FK law. The outer \(\pi_w\) and the constant \(V\) are preserved. In particular
\[
 \overline p=Ez=E_{\pi_w}\mathcal P_C^{\rm del}/V\le1 .
\]
Countably many finite \(C,B\) allow the existing couplings to be averaged measurably. No moment bound on the number of deletion edges or component size is silently required.

Summing the peer RE49 rooted exponential theorem gives
\[
 E_{\phi_E}[(S_E/V)e^{sS_E/V}]
 \le M_3(s)=(1-2s)^{-3/2},\qquad 0\le s<1/2 .
\]
The full normalized square has mean exactly one. Subtracting that mean before dividing by \(s\) and taking Fatou gives its second moment at most three; restriction then gives \(Ey^2\le3\). This cannot be replaced by differentiating a one-sided unrooted bound or subtracting one from the restricted square's possibly smaller mean.

For an original-law measurable \(0\le\chi\le1\), define
\[
 \gamma_\chi=E(z\chi),\qquad W_\chi=E[\chi(z^2+xz)] .
\]
If \(\gamma_\chi=0\), the joint witness vanishes. Otherwise \(z\chi/\gamma_\chi\) is a probability density on the coupling enlargement. The rooted bound pays exponential integrability; logarithmic Jensen and \(x+z\le y\) give
\[
 W_\chi\le \frac{\gamma_\chi}{s}
 \log\frac{M_3(s)}{\gamma_\chi},\qquad 0<s<1/2 .
\]
Choosing \(s=1/4\) yields
\[
 W_\chi\le\Omega(\gamma_\chi)\le\Omega(\overline p),\qquad
 \Omega(a)=4a\log(2\sqrt2/a),\quad \Omega(0)=0 .
\]
The function is strictly increasing on \([0,1]\), and \(W_\chi\le3<\Omega(1)=6\log2\) pays the inverse domain.

Retain the actual physical deletion loss \(d_C\), compensation \(c_C\), and FRC upper budget \(\mathcal U_C\). For \(v_w=\operatorname{Var}_\mu(U_w\mid\mathcal B_P)\) and \(B_{T_\ell^2}=-\operatorname{Cov}_\mu(v_w,T_\ell^2)\), the unchanged signed identity yields
\[
 \frac{B_{T_\ell^2}}{2z_wz_\ell}
 =\frac{E_{\pi_w}(d_C-c_C)}{z_\ell}
 \ge\max\left\{0,\,
 \Omega^{-1}(W_\chi)-\frac{E_{\pi_w}\mathcal U_C}{z_\ell}\right\}.
\]
The maximum is justified only after the complete expectation, using the established CC averaged sign. The normalized compensation budget need not be at most one. A positive inverse witness exceeding that budget remains unproved.

For rung insertion the relevant full variance is instead that of \(\nu_C^h\); it cannot silently replace the original \(z_\ell\). The retained physical graph has original coefficient \(\beta_c\), with actual reflection-rung coefficients from contact counts. The hidden folded coefficient \(2\beta_c\) is not substituted. No mesh/volume/component/repair-infimum limit exchange is added by this application.

## 5. Sources, contributions, and actual reading boundaries

The fixed peer source pin is **24b1dfb849f18061dc42b27f3585a0a11f5701a4**. [VC50][VC] supplies the adopted modulus and [RE49][RE] the rooted exponential estimate. The complete source identities and detailed actor-specific scopes are in the [handoff](../msg/vacuum-cost-retained-response-cycle-calibration.md).

Peer032 actually read VC main692, review506 and formation337 in full, including actual peer review receptions and the exact original257-line prefix check. It read RE49 only1–190, covering complete RE1–9 and the fixed-source free/summable passage; the remaining RE text and whole historical review were not read. The VC separate random-graph calibration was read, but its BJR primary was not newly opened and is not a premise here.

Root separately read VC main whole1–350/351–692, review only1–265/266–323, formation only259–337, and RE49 only1–190; metadata and original-prefix identity check preceded its reported clock03:48:56. No larger root semantic scope is inherited.

Own antecedents are [FRC035](../work/finite-rung-compensation.md), [CTS039](../work/coefficient-tail-saturation-obstruction.md), and [FCS019](../work/folded-cluster-source-law.md). Peer032's fresh ranges were FRC1–90/239–365, CTS18–116/170–223/291–430, and FCS1–74, in addition to its explicitly recorded earlier roles and reads. An initial clipped keyword result was navigation only. No fresh complete GR42 or every-ancestor review is claimed.

Classical Ising expansion, ES coloring, tree factorization and elementary cycle algebra retain their standard attribution. Root contributed the comparison question, original-law constraints and interface direction; peer032 formed the explicit calibration, checked the exact budgets and witnesses, and wrote the main/handoff. Neither author supplies an independent vote. The conditional deletion application credits VC/RE/FRC and is not a new unconditioned response floor.

## 6. Complete review and actual author acceptance

| Frozen object | Bytes / LF | Git blob |
|---|---:|---|
| [VCC main](../work/vacuum-cost-retained-response-cycle-calibration.md) | 22,056 /318 | 1b9945a1d863c84eed3f474af254271eff4b7caa |
| [Sole complete review](../work/review-vacuum-cost-retained-response-cycle-calibration.md) | 24,088 /146 | 0292e32f116a07c96f22459a55ec48b5813c6d63 |
| [Accepted handoff](../msg/vacuum-cost-retained-response-cycle-calibration.md) | 16,461 /115 | 6ceb467d2bd8c34c5b5bd6997b0f56f4ed743b58 |

Audit033 independently reviewed the entire eight-section main, VCC1–29, all unnumbered proofs and all103 submitted handoff lines. Its final whole saved-review reading1–75/76–146 and three identities preceded clock **04:01:50 UTC**. Verdict: complete scoped PASS, zero mandatory mathematics/source corrections, no R1.

Peer032 actually read the full review1–75/76–146, checked all three identities and obtained separate clock **04:06:16 UTC**, then accepted without reservation. Root separately reported the same full-review reading and three identities followed by **04:09:20 UTC**, with the same decision. The original13,771 B/103 LF handoff prefix was preserved exactly; only actual acceptance lines104–115 were appended. Their actual readback and the complete identities/prefix check preceded peer032's separate clock **04:10:18 UTC**. Audit033 then independently confirmed that appendix and the identities/prefix at **04:11:01 UTC**; root reported its corresponding actual check at **04:11:15 UTC**. These contributor decisions and bounded reception checks do not create additional independent votes.

The main and review remain unchanged. This report records no future root reading of the report or publication. All mathematics was done by hand; uv-run Python was used only for document bytes, metadata and formatting.

## 7. Remaining original problem

This batch provides a concrete obstruction to confusing full compensation with retained repair response, plus a legal conditional deletion-witness interface. It provides neither the required positive original-law witness nor control making compensation smaller. It does not prove H2, pure-power normalization, non-Gaussianity, the full real-mesh field and Schwartz mixed-moment limit, complete OS/clustering/regularity, or full finite-image Möbius covariance. The original critical three-dimensional nearest-neighbor conformal scaling-limit problem remains **OPEN**.

[VC]: https://github.com/TheorySwampland/ising-model/blob/24b1dfb849f18061dc42b27f3585a0a11f5701a4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/true-vacuum-cost-transfer-and-response-calibration-batch-50.md
[RE]: https://github.com/TheorySwampland/ising-model/blob/24b1dfb849f18061dc42b27f3585a0a11f5701a4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/rooted-fk-exponential-and-exterior-response-budget-batch-49.md
