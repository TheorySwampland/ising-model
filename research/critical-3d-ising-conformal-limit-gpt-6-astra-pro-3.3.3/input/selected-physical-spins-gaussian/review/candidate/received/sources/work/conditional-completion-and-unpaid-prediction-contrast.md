# Conditional completion scores and an unpaid prediction contrast

Ising 3.3.3, 2026-10-09. Bounded author research checkpoint by `transport_review`; not an independently reviewed payment theorem or a proposed separate publication batch. The original problem remains OPEN. Root supplied the problem and scope checks, not the derivations below. The pre-existing old-source preparation is unchanged.

## What this check does and does not establish

LH already makes the late source-hit mass finite while preserving the original answered mismatch and ordinary future. NPF already pays full nonlinear prediction from the terminal possible pool, and already rules out replacing a positive auxiliary hit by a newly sampled terminal contact in its stated regime. Repeating that binary replacement argument, or adding a rare local cylinder, would not pay the original late average. No new such counterexample is claimed here.

The check below identifies precisely why conditioning NPF back to an earlier history does not supply the earlier graph's prediction. It also gives the exact same-record variance contrast needed for that comparison. Neither its positive averaged part nor the original LH intensity is bounded by a new small quantity here. The two elementary calculations are recorded for further investigation, not represented as a solution of the native conversion.

## Original law and the already paid terminal score

Use LH1–3 and NPF1–13 without altering the marks, currents or stopping convention. The generating law is the original ordered Gaussian pair mixture of independent currents with sources `(a triangle b, empty)`; its ordinary NS completion is `tau`. The independently sampled target pair has the original initial-kernel prior `pi`. Thus the full generating and target law is `P=mu times pi`, not proper Q. Each permitted mismatch answer before the proper observation stop `nu<=T` is followed by its original ordinary continuation through tau. The target-separating answer remains excluded, and every other retained final answer stays included.

Write `H_k=G minus F_k`. For the prefix pool use `E_k={a,b} union V(F_k)`, retaining physical marks when their parities cancel. It is increasing and at ordinary completion agrees with NPF's `E_tau=A_tau union V(F_tau)`. Every vertex in the exposed positive core is either a physical mark or an endpoint of a queried edge. In the repeated-pair empty run this is the singleton `{a}`. Let the original full nonnegative source be `w`, let `M=sum w_z sigma_z`, and normalize all quantities by the same initial `V=E_G M^2`.

For a fixed graph H and a finite observed set B put
\[
 Q_H(B)=V^{-1}E_H[E_H(M\mid\sigma_B)^2],\qquad
 W_H(B)=V^{-1}E_H\operatorname{Var}_H(M\mid\sigma_B).
 \tag{C1}
\]
The spin in this definition is free and zero-field on the specified graph. It is sampled after fixing the record. It is not claimed to be the original physical spin conditioned on that record. Set `q_tau=Q_(H_tau)(E_tau)` and `ell_tau=1-V_(H_tau)(w)/V`. NPF gives the inherited bound
\[
 0\le\ell_\tau+q_\tau\le1,\qquad
 E_P(\ell_\tau+q_\tau)\le\delta/p,\qquad p=\tanh^2 J.
 \tag{C2}
\]
The target prior in P does not change this expectation: both displayed terminal scores depend on the original generating record.

## Conditioning a terminal quantity does not change its graph

Let `Fcal_k` contain the initial four physical marks and the original parity prefix, and set `Z_k=E_P[q_tau|Fcal_k]`, stopped at ordinary completion. This is a bounded nonnegative martingale. If `e=E_P q_tau`, the elementary nonnegative martingale maximal inequality, first at a finite horizon and then by monotone convergence, gives `P{sup_k Z_k>s}<=min(1,e/s)`. Integrating over `0<s<1` gives
\[
 E_P\sup_k Z_k\le\Phi(e),\qquad
 \Phi(e)=e[1+\log(1/e)]\ (0<e\le1),\quad\Phi(0)=0.
 \tag{C3}
\]
The function Phi is increasing on `[0,1]`. Thus its right side is at most `Phi(min(1,delta/p))` by C2. This is only a standard martingale consequence of NPF, not a new current estimate.

On a bounded original initial sector `xi<=K`, the actual answered decrements satisfy `sum_k bar-h_k<=K` pathwise. Let `a_k` be any original completed-record weight with `0<=a_k<=bar-h_k`; it can in particular be LH's `bar-h_k gamma_k chi_k` multiplied by the conditional hit probability of its appended minimum kernel. No predictability of this smaller weight is required for the following pathwise bound:
\[
 E_P\sum_k a_k Z_k\le K\Phi(\min(1,\delta/p)).
 \tag{C4}
\]
It is essential that `Z_k` is the conditional expected **terminal** fresh prediction. It is not `Q_(H_k)(E_k)`. C4 is not a bound for the latter and is not a native-spin simulation theorem. Unbounded initial densities are not silently given the constant K.

## Exact same-record graph comparison

Fix one finite actual completed record and one index `k<nu` occurring in it. Put `B=E_tau`, `H=H_k` and `H'=H_tau`. Define the nonnegative enlargement gain
\[
 A_{k,\tau}=Q_H(B)-Q_H(E_k)\ge0,
 \qquad D_{k,\tau}=[V_H(w)-V_{H'}(w)]/V\ge0,
 \qquad R_{k,\tau}=W_{H'}(B)-W_H(B).
 \tag{C5}
\]
The first inequality is the conditional-expectation projection inequality in one fixed spin law, since `E_k subset B`. The second is ordinary ferromagnetic deletion monotonicity. The total-variance identity `Q_H(B)+W_H(B)=V_H(w)/V` proves the exact equality
\[
 Q_{H_k}(E_k)-q_\tau=D_{k,\tau}+R_{k,\tau}-A_{k,\tau}.
 \tag{C6}
\]
In particular `D_(k,tau)<=ell_tau` and `|R_(k,tau)|<=1`, using `0<=W_H(B)<=V_H(w)/V<=1`. Put `Rho_(k,tau)=(R_(k,tau)-A_(k,tau))_+`. Then `0<=Rho<=1`, and for the same original completed weights as above,
\[
 E_P\sum_k a_k Q_{H_k}(E_k)
 \le K\delta/p+E_P\sum_k a_k\,\mathrm{Rho}_{k,\tau}.
 \tag{C7}
\]
The first term uses C2 after the actual future has been retained. This is not a move of a future score through the predictable TV compensator. The last term is finite, at most K, but this checkpoint gives no defect-small bound for it. C6, rather than a redefined version of the LH intensity, specifies its actual graph and spin-law content.

There is also a useful exact finite-graph expression for R. All edges in `F_tau minus F_k` have both endpoints in B. Interpolate them with couplings `sJ`, `0<=s<=1`, starting at H' and ending at H; call this graph `H(s)`. Conditional on the whole spin configuration on B, the spin law outside B is independent of s. Therefore
`v_B(eta)=Var_(H(s))(M|sigma_B=eta)` is one fixed nonnegative function of the boundary configuration. Differentiating only the finite Gibbs boundary weights gives
\[
 R_{k,\tau}
 =-\frac1V\int_0^1
 \sum_{\{u,v\}\in F_\tau\setminus F_k}
 J\,\operatorname{Cov}_{H(s)}(v_B(\sigma_B),\sigma_u\sigma_v)\,ds.
 \tag{C8}
\]
No sign is imposed on these covariances. The factor `v_B` is a conditional variance, not the original squared source observable; ordinary GKS positivity for the latter does not supply the missing sign or smallness. C8 is a deterministic interpolation for a fixed realized record, not a change of the query policy or of the completed-record law. For the critical infinite graph, C6 defines the same endpoint contrast directly; this checkpoint does not interchange the unbounded original history with the interpolation integral.

## The remaining interface and the limit order

An estimate of C7's last term would control earlier **fresh-graph** prediction under the stated bounded completed weights. It would still require the separate physical conditional-spin interface before being called native capture. Conversely C3–4 only concern a future conditional score and do not estimate C7's last term. The independent second current at a live prefix generally has its actual nonempty residual source, so vacuum current clearing is not a prefix substitute for SP's ordinary-completion identity.

One can attach all the deterministic endpoint quantities to LH's original minimum hit lift and integrate out its auxiliary kernel. This uses the actual answer and original future exactly once. It supplies no common auxiliary current realization at different times, and it gives no inequality bounding the positive LH hit intensity by C7's left side. In particular a forced auxiliary source-hit label need not be a physical prediction event.

The finite calculations first use the original finite free graph and a nonzero nonnegative source. SP's adopted fixed-source complete-record construction permits the actual critical record with its almost surely finite ordinary trace. C1 and C5–7 are then defined on that countable record space. At each fixed real Gaussian R, the full summable w is restored in the original order; the normalized prediction and residual-variance endpoint scores are bounded, and the original completed weights are bounded by K. Conditional expectation is an L2 contraction, so the source tail converges uniformly over the finite observed sets at this fixed R. No uniform lifetime, box approximation of an arbitrary changing record rule, or limit of the C8 integrated history is used. Only after the complete source and law are fixed may R vary along the original stipulated family.

The same SSW retained test, late horizon and full marks remain. This work has neither extended that horizon, transported a collapse family to another scale class, nor paid the actual source-hit occupation. NA's local-mark obstruction and NPF's terminal binary obstruction already explain why a further local example alone would be insufficient. A putative long-stem cylinder was not promoted to a theorem: its rare mass, compatibility with the exact retained test, and original-law average would still need payment. There is no asserted infinite-current positive-cylinder counterexample here.

No mathematical program, enumeration, received helper, new remote GET or new primary theorem was used. The author derives C3–8 as a bounded diagnostic; no independent review or general novelty is asserted. Exact source and execution scope is recorded separately, including unsuccessful locator reads. None of the frozen old sources or preparations was changed.
