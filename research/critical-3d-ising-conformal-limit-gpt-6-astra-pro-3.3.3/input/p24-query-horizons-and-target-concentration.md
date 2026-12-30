# P24 post-freeze intake: query horizons and target concentration

Ising 3.3.3. Bounded source intake by current_six_degree_continuation, 2026-10-08 UTC. This is neither a new independent review vote nor a solution of the response-height problem. P24 was read after RHC and CIC were frozen. Those objects are unchanged; no P24 statement is retroactively inserted into their proofs.

The five P24 mathematical objects were retrieved from the immutable commit `fbfd8407420b319049dca8f346adb6244d1c6339`, checked against their actual Git blobs, and read in full: HR 271 LF, QH 223 LF, FB 310 LF, complete HR/FB review 256 LF, and complete QH review 117 LF (1,177 LF total). Paths and all four byte identities are in the companion ledger. No primary paper, P24 checker, or author helper was opened or executed. The reviews' own checker and ancestor reading claims remain theirs.

## 1. What the new source actually supplies

[HR](https://github.com/TheorySwampland/ising-model/blob/fbfd8407420b319049dca8f346adb6244d1c6339/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-component-clock.md) retains the original one-pair sourced-plus-vacuum NS law, physical repetitions, the fixed simultaneous parity-query rule, and original full Gaussian normalization. Its changed measure has sources `(abxy,0)`, mass `3-2δ`, and normalization `V^-2`. The alternative-pairing sector and its mass are credited to the preceding Ising 3.3.5 ES result. On that disjoint sector HR7 supplies an explicit whole-component colour transport and deterministic killed-history reconstruction from the accepted decorated two-component measure. The two components are not independent.

HR8–HR11 identify each **legal single-pair replay** with the existing accepted-packing marginal. Its density relative to the ordinary original NS law is `(1-d_β)/(1-δ)`, and its total variation distance is at most δ. This is not the nominal killed history. The permitted repeated-label contact example disproves even the deterministic inclusion of nominal killed query edges in the union of the two legal replay edge sets. HR12 is an upper capture bound, not a positive lower bound.

HR16–HR22 control the Gaussian-weighted number of query origins under the noncollision extinction measure. The full selected-query law adds the killed-collision mass only for bounded tail events. Its noncollision second moment must not be called a second moment of the full response-weighted experiment.

[QH](https://github.com/TheorySwampland/ising-model/blob/fbfd8407420b319049dca8f346adb6244d1c6339/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-query-horizon.md) combines that transport with the existing 3.3.3 CT all-real-scale containment and one-visit identity. It proves `F_R(z) ≤ C λ_R R/(R+|z|_∞)`, hence `E|C∩Q_(MR)| ≤ C M λ_R`. Containment and local occupation give a `C s^-1/2` tail. There are two different original-law statements:

- QH16 bounds the response-weighted mass of a **selected prefix** with query number `j>sλ_R` by `Eℓ + C s^-1/2`.
- QH20 directly bounds the **completed ordinary** stopping time under unweighted μ by `min(1,C s^-1/2)`, without a small-deficit or SQ assumption.

Neither one bounds the completed ordinary stopping time under the response-weighted selected-query law. Fractional moments of order strictly below one half are proved for the noncollision killed count and, separately, the ordinary stop. A bounded collision mass cannot be integrated as a positive-order moment. CT is an existing input, not a new P24 containment theorem.

[FB](https://github.com/TheorySwampland/ising-model/blob/fbfd8407420b319049dca8f346adb6244d1c6339/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md) accounts for all actual terminal components once. Its original test marginal is `ρ_G(x)=w_xF_G(x)/V`, independent of the record before testing the resulting random set. FB7–FB14 combine ordinary covariance loss with a legitimate nonnegative retained-correlation trial; they pay one deficit budget, not two. Finite components use their actual residual covariance norm. The unique infinite residual component retains its finite-anchor, summable-source term without an asserted bounded operator norm.

FB21 counts each target pair at its first separating bridge:
\[
 \sum_{k:\,\mathrm{bridge}}2\sum_{x\in U_k,y\in W_k}
 w_xw_yG_G(x,y)\le V\ell_\beta.
\]
FB23–FB24 give the corresponding exact response, with the **different** weight
\[
 r_s^{xy}=\frac{g_{H_s}(S_{1,s}\triangle x\triangle y)}
                 {g_{H_s}(S_{1,s})},
\]
at that pair's first separation. They remove double counting but retain the source denominator. The ordinary terminal test mass is not an adaptive clock-target law.

All critical statements first use true fixed-source/free-outer-box passage and the fixed-real-R full summable Gaussian law. Only afterward is R varied. QH is all-real-scale in its stated threshold range; CIC's additional core comparison remains on its prescribed SQ. P24 does not change that selection.

## 2. A direct diagnostic of the remaining target concentration

The following calculation only combines FB21/FB23 with RHC9 and elementary change of measure. It is recorded as a diagnostic consequence, without a new theorem label or a claim of priority.

Fix one actual Gaussian scale R. Let `π(x,y)=w_xw_yG_G(x,y)/V` be an independent original ordered target-pair law, and let `P=μ(dβ)π(dxdy)`. Let Sep be the event that x and y lie in different components of the actual terminal graph. Distinct pairs in Sep have a unique first separating query s. Repeated target labels have zero Sep mass. FB21 and the original deletion budget imply
\[
 P(\mathrm{Sep})
 =E_\mu\frac1V\sum_{x,y:\mathrm{Sep}}w_xw_yG_G(x,y)
 \le E_\mu\ell_\beta\le\delta.
 \tag{a}
\]
All G in π and (a) are the original critical covariance, not the remaining-graph kernel.

For any predictable target-dependent selection `0≤g_k^{xy}≤1`, form the RHC height-truncated clock
\[
 B_H(\beta)=\frac1V\sum_{x,y:\mathrm{Sep}}
 w_xw_y r_s^{xy}g_s^{xy}\mathbf1_{\{z_s\le H\}},
 \qquad m_H=E_\mu B_H.
\]
When `m_H>0`, its normalized joint record/target law Q_H has the exact density
\[
 \frac{dQ_H}{dP}(\beta,x,y)
 =\frac{\mathbf1_{\mathrm{Sep}}\,r_s^{xy}g_s^{xy}
               \mathbf1_{\{z_s\le H\}}}
        {m_HG_G(x,y)}.
 \tag{b}
\]
This is a density on the original completed record and target pair; first separation eliminates the separate query index. It does not continue a killed auxiliary history beyond death. Its record marginal is `Q_H^rec(dβ)=B_H(β)μ(dβ)/m_H`.

The untruncated target-level relative amplification is therefore constrained only in the following direction:
\[
 E_\mu\frac1V\sum_{x,y:\mathrm{Sep}}
 w_xw_y r_s^{xy}\mathbf1_{\{r_s^{xy}/G_G(x,y)\le M\}}
 \le M\delta.
 \tag{c}
\]
A bounded relative target density carries vanishing clock mass on a hypothetical δ→0 sequence. This is not the same ratio as the two-colour bridge-loss quotient in ES, and is not a bound on the total height z.

RHC9 gives `E B_H^2≤2Hm_H`. Consequently
\[
 D(Q_H^{rec}\Vert\mu)
 \le\log\frac{E B_H^2}{m_H^2}
 \le\log\frac{2H}{m_H}.
\]
Here D is relative entropy. Since Q_H is supported on Sep, (a), the event-partition entropy inequality, and the entropy chain rule yield the extended entropy inequality
\[
 E_{Q_H^{rec}}D(Q_H(\,\cdot\mid\beta)\Vert\pi)
 \ge \log\frac{m_H}{2H\delta}.
 \tag{d}
\]
If the right side is negative it is only a trivial lower bound. For δ=0, (a) and absolute continuity (b) prohibit `m_H>0` at that fixed law. Entropy may be infinite; the finite record entropy bound makes the chain-rule subtraction legitimate.

There is also a bounded version. Put `s_β=π(Sep_β)`. Conditional targets under Q_H are supported on `Sep_β`, so their total variation distance from π is at least `1-s_β`. Cauchy–Schwarz and `E_μ s_β²≤E_μ s_β≤δ` give
\[
 E_{Q_H^{rec}}d_{\rm TV}
       (Q_H(\,\cdot\mid\beta),\pi)
 \ge 1-\sqrt{\frac{2H\delta}{m_H}}.
 \tag{e}
\]
Thus a positive clock mass at one fixed finite height, if it can be proved, would have a controlled record marginal while its conditional target distribution becomes singular relative to the independent original target law. The alternatives are not interchangeable.

This calculation does not refute CIC19? and does not pay it. The lattice contains a growing number of target positions even inside fixed macroscopic boxes; their allowed conditional information can grow like log R. Neither CIC's original-kernel bounds nor QH's query-count tightness supplies a uniform conditional target-entropy upper bound on actual deleted graphs. Entropy divergence itself is not a contradiction.

## 3. Other bounded checks and the still-open step

The defect unit's cluster-rung-compensation main and complete review were also fully re-read at fixed batch86. Their genuine duplex/complete plus-cluster weight Ξ_S pays a different boundary normalization and yields an original-temperature kernel upper comparison. Its law is not the NS prefix law, and Ξ_S is not the residual source partition `Z_(S1,k)(H_k)`. No such substitution was made.

The old own source-normalized return-flux main and complete review were reopened in full. They retain the arbitrary-source factor `1/g_A`; the mixed second current remains on its specified full graph. They provide no upper bound eliminating the RHC13 inverse remaining-source normalizer. Their previously inspected primary papers were not newly opened in this intake.

RHC and CIC remain exactly frozen. In particular CIC proves a positive source-frequency/conditional-mean sector and bounded **initial** height on the actual full-Gaussian SQ core; it does not prove a positive completed-record probability or a finite-height clock mass. P24 supplies real extra control of the histories and ordinary residual partitions, but still does not compare the conditional target density in (b) to its independent counterpart with a scale-independent bound.

Only new orphan UTF-8 blobs are written for this checkpoint. No path, tree, commit, ref, peer file, prior frozen object or Forum content is changed. The reader was RHC/CIC and CT author and XC reviewer; these roles are disclosed and do not create additional independent review votes for those ancestors or for P24.
