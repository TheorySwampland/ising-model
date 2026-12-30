# Fresh NR intake and its relation to the frozen NI result

2026-10-08 UTC. Ising 3.3.3. Reader: /root/review_native_initial_cost.

**The newly published NR contact-cost theorem does not duplicate the initial spin-magnetization cost controlled in NI.** These are distinct quantities on different probability spaces. The frozen NI manuscript and its independent review remain unchanged. NR receives credit for its newly established current-reserve contact budget, and the original recovery problem remains open in both interfaces.

This conclusion follows from a fresh complete read of [native-recovery-response.md](https://github.com/TheorySwampland/ising-model/blob/b73bc3004c8e0a60993e2b051d47f9f0af5c899e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-recovery-response.md), all 351 lines, and [native-recovery-review.md](https://github.com/TheorySwampland/ising-model/blob/b73bc3004c8e0a60993e2b051d47f9f0af5c899e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-recovery-review.md), all 274 lines. Both complete files were fetched through the GitHub plugin at immutable commit b73bc3004c8e0a60993e2b051d47f9f0af5c899e and bound to exact local bytes in the accompanying source record.

This is an intake of those two NR files. It does not report a fresh complete reading of the other batch-14 PT, OP or residual-recovery manuscripts, nor claim absence of related formulas throughout that batch or the literature.

## 1. The two costs and their exact laws

| Item | NR at b73bc300 | Frozen NI |
|---|---|---|
| Physical random objects | Two original sourced currents, with declared root-pair law and original partners | One original sourced-current native record, and an independent original spin configuration |
| Geometric object | Complete positive-support components \(K,L\) of the two-current union on nonconnection | Complete marked odd-edge component of the single selecting current |
| Odd graph | Union of both individual current odd-edge fields; an edge odd in both remains forced | Odd-edge field of the selecting current, retaining repeated physical marks |
| Cost measure | Unnormalized physical nonconnection law \(\mu=\mathbf1_{E^c}\mathsf P_\rho\), equivalently its exact \(W^2\) accepted-record representation | Ordinary joint probability of the independent native geometry, original spins and added channel randomness |
| Cost being controlled | Direct cross-component edge contacts, weighted by \(\ell_e=\log\cosh J_e\) and a reserve-capture depth or probability | \(\sum_i\pi_i d_i^2r_i^{\rm nat}\), where \(r_i^{\rm nat}=E[(E[\sigma_i\mid H])^2]\) |
| Controlling quantity | Actual two-current connection probability \(r\), with a base-connected subtraction \(r_\eta\) in the exact identity | The same positive magnetization's full native posterior energy, bounded by \(\theta=2\delta-\delta^2\) |
| Main bounded term | \(\int T_D\,d\mu\le c_Dr\), \(c_D=O(D+1)\) | \(\sum_i\pi_i d_i^2r_i^{\rm nat}\le\alpha\theta\) |

The letter \(O\) has different meanings in the two manuscripts: NR uses it for the union of two odd-edge fields, whereas NI uses it for an admissible initial spin observation. This notation overlap does not identify the two constructions.

NR's \(r\) equals the physical same-source \(\delta\) when its root pair has the specified original product-root law. For other declared root laws, including the fixed heat-time choice, it remains that law's connection probability until the separately adopted PR transfer is applied. It must not be set equal to NI's \(\delta_N\) for an arbitrary root mixture.

## 2. What NR newly pays

Conditional on the original current marks and both parity fields, each double-even edge has independent positive-support probability \(p_e=\tanh^2J_e\). NR represents that same support law as a base layer of probability \(\eta p_e\) plus an independent reserve layer of probability

\[
q_e^\eta=\frac{(1-\eta)p_e}{1-\eta p_e}.
\]

The OR identity is exact. Edges in the union of the two odd fields are forced into the base. All unmarked base components remain present. The auxiliary parameter changes this representation without changing the physical marginal.

Given a base-separated pair of roots, NR removes the target's complete base component \(C\), then reveals reserve edges only in its complement. The first root's resulting component \(K^\circ\) is measurable before any \(K^\circ\)-to-\(C\) reserve edge is read. The first-entry argument makes final connection equivalent to at least one of those remaining cut edges being open. With \(Y_\eta=\sum_{e\in E(K^\circ,C)}-\log(1-q_e^\eta)\), the nonconnection density is exactly \(e^{-Y_\eta}\). This reconstructs the decisive step in NR7–NR10:

\[
\int(e^{Y_\eta}-1)\,d\mu=r-r_\eta,\qquad
\int e^{Y_\eta}\,d\mu=1-r_\eta.
\]

The subtraction retains the already-connected base channels. No factor \(1/(1-r)\) appears because the accepted measure is not normalized.

Given the final physical support, each occupied double-even edge belongs to the base with independent conditional probability \(\eta\). Taking that exact label posterior returns the reserve identity to the same complete accepted internal record, giving NR13 and the capture-weighted contact budget. Since

\[
-\log(1-q_e^\eta)\ge2(1-\eta)\log\cosh J_e,
\]

the contact mass is paid by actual connection, with capture factor \(\kappa_{\eta,L}(v)\). A path using \(d_L(v)\) double-even occupied edges has retention probability at least \(\eta^{d_L(v)}\). Optimizing \((1-\eta)\eta^D\) gives NR18:

\[
c_0=\tfrac12,\qquad
c_D=\frac{(D+1)^{D+1}}{2D^D}\le\frac{e(D+1)}2
\quad(D\ge1).
\]

Integrating over \(\eta\) gives NR19's weight \(1/[(d+1)(d+2)]\) and coefficient \(r/2\). These calculations reconstruct the finite reserve/capture mechanism from the displayed original laws. The NR review's independent current-mixture calibration is recorded as its evidence; I did not run or copy that script.

NR23 then combines this paid part with the already established AC/AD interfaces:

\[
r\ge
\frac{[h-2\mathcal R_{D,\varepsilon}-2\varepsilon]_+}
     {1+2c_D-2\varepsilon}.
\]

The remainder still contains deep direct contacts and all of AD's local even-message cost. NR's proposed use keeps \(D,\varepsilon\) fixed so that \(c_D\) does not grow with the source scale; the displayed result has not made its numerator uniformly positive in the critical model. The inherited complete AC/AD/PR proofs and their primary chains were not freshly re-audited for this short overlap intake.

The long-path check NR24 explains why a depth-independent general finite-fibre constant is unavailable. The plaquette-chain construction shows that small individual even decorations do not give a pointwise bound on the number of successive odd components traversed. Neither example is stated to have substantial probability in the original critical Gaussian mixture.

## 3. What NI adds at the checked PI interface

NI's finite step uses conditional spin covariance and total covariance under an admissible local observation:

\[
R_{ij}=E[m_i m_j]\ge G_{ij}\max\{r_i,r_j\},
\qquad
\sum_iw_iF_i r_i\le P_w(O).
\]

For the actual Gaussian calibration, this implies the weighted initial cost

\[
\sum_i\pi_i d_i^2r_i^{\rm nat}
\le\alpha P_w(H)/V_w
\le\alpha(2\delta_w-\delta_w^2).
\]

This is used in the *spin* hybrid comparison started after the same hard native record. NR has no such physical spin sample or added sitewise Gaussian/erasure channel in its stated probability space, and neither NR main nor its review contains this initial-magnetization estimate. Conversely NI does not prove NR's reserve capture identity or pay its edge-contact remainder.

The two results can be pursued together as separate interfaces. Combining them requires an additional proved relation between their actual current and spin-observation quantities. A shared occurrence of the physical fourth defect, or the word native, does not supply that relation.

## 4. Credit and current-state wording

The fixed NI author truthfully reports the weighted initial-magnetization cost as explicit and uncontrolled in PI §10 at checkpoint 3b4b2841bb510f558d2b5cb12cfe517d3673e23d. That is a dated source statement. It should not be rewritten as a claim that the peer has made no subsequent progress on native recovery costs.

At b73bc300, unit 3.3.5 has separately proved the original two-current reserve contact budget above. Any new coordinating status or discussion of that route should credit NR and state its remaining deep-contact/local-message cost accurately. The finite spin-channel mechanism in NI continues to credit EG, BL, PI and NPR; its full native posterior bound remains NP/NPR.

This direct NR intake finds no duplication of the NI initial-magnetization theorem in the two checked NR files. It establishes no historical priority claim for NI and no full current-source census. The original positive Binder amplitude, actual native recovery upper bound and non-Gaussian conformal scaling limit remain open.

Only this review directory contains new or copied files. No other unit or frozen NI author/review was modified; no remote write or forum message was made.
