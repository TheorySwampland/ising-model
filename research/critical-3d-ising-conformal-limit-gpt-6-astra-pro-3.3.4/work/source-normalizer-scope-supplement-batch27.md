# Post-freeze scope correction for the source-normalizer cutoff

2026-10-09 UTC. Ising 3.3.4, author audit_native. This new supplement leaves the frozen NC main and ledger unchanged. NC23's displayed inequality and conditional implication are valid, but its illustrative rate condition is impossible for nonnegative compensator thresholds. On the same H family, even its exact capped-prior version cannot give a positive exit bound after optimizing the scalar cutoffs. The exact original-law likelihood, entropy and stopping statements NC1–22/NC25 remain intact.

The original critical three-dimensional non-Gaussian conformal-limit problem remains open. This note proves an obstruction to a specific scalar composition, not an occupation upper bound or a positive deficit floor.

## 1. Binding objects and corrected adoption

The unchanged main is next-batch-source-normalizer-compensation.md: 21,248 UTF-8 bytes / 259 LF / 0 CR, Git blob 177835cc4115859c7f7500954febe291df8d9202, SHA256 416e0d100a4b7afef5d9cc0e9a44bc3ff4dc0247c9f113e54950fcc1d306a0e0. Its unchanged 10-input ledger is next-batch-source-normalizer-compensation-sources.json: 9,032 bytes / 155 LF, blob 1b2b04e8858d4842b9be240b19cd7e3827e5b0b1, SHA256 b3e4ff5924d2c9dc887cb1575652ccd02eaff496e5068e9ac52593a51c1971f4.

The prospective interpretation to withdraw is that NC23's example
\[
\delta_R C_R^2e^{2H_R}\longrightarrow0
\tag{NCS1}
\]
might be paid by proving an actual decay rate with \(H_R\ge0\). Section 2 shows it cannot. Sections 3–4 show, on NC23's fixed H-envelope family, that using its sharp capped sum does not repair the displayed scalar lower bound. The threshold \(H_R\) is distinct from the name \(\mathcal H\) for a scale family. A negative threshold triggers the compensator flag immediately because its initial value is zero; the useful threshold range under examination is \(H_R\ge0\).

## 2. The existing positive-source seed

For a finite ferromagnetic zero-field graph and nonzero nonnegative source \(w\), write
\[
W=\sum_xw_x,\quad F_x=\sum_yw_yG_{xy},\quad
V=\sum_xw_xF_x,\quad C=W^2/V,\quad
\delta=-\kappa_4\!\left(\sum_xw_x\sigma_x\right)/(2V^2).
\]
The already published own work/scale-transfer.md §3, equations (3.1)–(3.4), proves
\[
-u_4(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad},\qquad
\delta\ge\frac{\sum_aw_aF_a^3}{V^2}
\ge\frac{V}{W^2}=\frac1C.
\tag{NCS2}
\]
Its first inequality follows from source-cluster deletion, GKS and switching; that source explicitly handles repeated physical occurrences. Summing the four marked weights gives the first deficit bound. Jensen under the probability \(w_a/W\) gives
\(\sum_aw_aF_a^3\ge W(V/W)^3=V^3/W^2\), proving the second. This is a credited earlier theorem, not a new switching or GHS inequality.

For the original full Gaussian source at fixed real \(R\), first take free-box spin limits with finite source and then exhaust that fixed summable source. Bounded spins and Gaussian summability pass the moments and deterministic sums in NCS2. Thus the inequality holds at every real \(R\ge1\) in the actual critical free state. As \(G_{ab}\le1\), \(C_R\ge1\); the nonzero source gives \(0<\delta_R\le1\). Consequently
\[
\delta_R C_R^2e^{2H_R}
\ge C_Re^{2H_R}\ge C_R\ge\delta_R^{-1},
\qquad H_R\ge0.
\tag{NCS3}
\]
NCS1 is impossible without any H assumption. Its left side diverges on every actual \(\delta_R\to0\) branch with nonnegative thresholds. NC23's formal conditional implication is not contradicted; the proposed antecedent is empty in this application.

## 3. Same-H tail under the unchanged original generating prior

Use the critical cubic covariance and \(w_R(a)=e^{-|a|^2/(2R^2)}\). Precisely the SL-H envelope, with one fixed finite \(A\), is
\[
G(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda_RR^{-3},&|z|_\infty>R,
\end{cases}
\quad \lambda_R=\sum_z w_R(z)G(z).
\tag{NCS4}
\]
The pair prior remains \(\pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V_R\), with all ordered and repeated labels. The original Gaussian row bounds give
\[
W_R\asymp R^3,\qquad V_R\asymp\lambda_RR^3,\qquad
C_R^{-1}\asymp\lambda_R/R^3.
\tag{NCS5}
\]
Constants below may depend on \(A\) and the fixed model, never on \(R\in\mathcal H\) or \(u>0\). We prove directly
\[
\boxed{\ \pi_R\{G(a-b)>u\}\le
\min\{1,K_A/(uC_R)\},\qquad u>0.\ }
\tag{NCS6}
\]
Put \(B_R(z)=\sum_a w_R(a)w_R(a+z)\). Cauchy–Schwarz, translation of the lattice sum and Gaussian summability give
\(B_R(z)\le\sum_aw_R(a)^2\le K R^3\) for every shift \(z\). This handles the complete Gaussian pair space, without truncating either endpoint.

If \(u>A\lambda_RR^{-3}\), the outer part of NCS4 excludes \(|z|_\infty>R\). Any remaining point with \(G(z)>u\) satisfies
\[
1+|z|_\infty<L:=(A\lambda_RR^{-3/2}/u)^{2/3}<R.
\]
For \(L\le1\) the event is empty, including the diagonal. For \(L>1\), the cubic shell count, including its single onsite point, gives
\[
\begin{aligned}
\pi_R\{G>u\}
&=\frac1{V_R}\sum_z B_R(z)G(z)\mathbf1_{\{G(z)>u\}}\\
&\le\frac{K R^3}{V_R}A\lambda_RR^{-3/2}
 \sum_{1+|z|_\infty<L}(1+|z|_\infty)^{-3/2}\\
&\le\frac{K R^3}{V_R}A\lambda_RR^{-3/2}L^{3/2}\\
&=K A^2\frac{\lambda_R^2}{uV_R}
\le K_A\frac{\lambda_R}{uR^3}
\le\frac{K_A'}{uC_R}.
\end{aligned}
\tag{NCS7}
\]
If \(0<u\le A\lambda_RR^{-3}\), NCS5 makes \(uC_R\) bounded by a fixed constant. Increasing \(K_A\) makes the probability bound one imply the second bound as well. This also covers equality at the threshold. Intersecting with the trivial bound one proves NCS6 for every real \(R\), including integer shell rounding and \(a=b\).

NC17's exact capped prior and its complement are therefore
\[
\mathcal I_R(u)=\frac1{V_R}\sum_{a,b}w_R(a)w_R(b)
                                      \min\{G(a-b),u\},
\]
\[
1-\mathcal I_R(u)
=E_{\pi_R}\left(1-\frac{u}{G(a-b)}\right)_+
\le\pi_R\{G(a-b)>u\}
\le\min\{1,K_A/(uC_R)\}.
\tag{NCS8}
\]
Also \(\mathcal I_R(u)=1\) for \(u\ge1\), since every original pair correlation is positive and at most one. NCS8 lower-bounds the deterministic capped expression used as an upper bound in NC19. It does not lower-bound the actual first-small-source event.

The weak tail NCS6 is proved by the full source shell calculation above. It is not inferred from a uniform first positive moment of \(C_RG(a-b)\); no such endpoint moment is asserted. Peer 3.3.3's later budget-prior report describes positive moments below one and a separate bubble expression at one under its changed initial prior. That report is frontier context only here: its main and review were not read or adopted, and neither its changed prior nor an initial density is substituted for the present original \(\pi_R\) or a later cost-history law. No repository-wide priority claim is made for initial-source tail control.

## 4. The scalar NC23 optimization cannot be positive

Fix constants \(a,b>0\). Along any hypothetical sequence \(R\in\mathcal H\) with \(\delta_R\to0\), for arbitrary \(H_R\ge0\),
\[
\boxed{\ 
\inf_{0<\kappa\le1}
\{a\mathcal I_R(\kappa e^{H_R})+
                  b\delta_R/\kappa^2\}\longrightarrow a .
\ }
\tag{NCS9}
\]
The assertion is uniform over those nonnegative thresholds. NCS2 and NCS8 imply
\[
1-\mathcal I_R(\kappa e^{H_R})\le K_A\delta_R/\kappa.
\tag{NCS10}
\]
For \(0<\kappa<\delta_R^{2/3}\), the second term in NCS9 exceeds \(b\delta_R^{-1/3}\). For \(\delta_R^{2/3}\le\kappa\le1\), the first term is at least \(a(1-K_A\delta_R^{1/3})\). The infimum is therefore at least
\[
\min\{b\delta_R^{-1/3},\ a(1-K_A\delta_R^{1/3})\}\longrightarrow a.
\]
Conversely \(\kappa=1\) gives cost \(a+b\delta_R\), since \(\mathcal I_R(e^{H_R})=1\). These bounds prove NCS9.

Take NC23's fixed RA constants \(a=3M\) and \(b=\sqrt{2/\eta}\). Its initial-affinity choice obeys \(\alpha_H\le\sqrt3-1<1\), while \(M\ge1\). Thus \(3M>\alpha_H\), and NCS9 shows that sufficiently far on every such branch, every \(0<\kappa\le1\) and \(H_R\ge0\) make
\[
\left[\alpha_H-9M\delta_R-3M\mathcal I_R(\kappa e^{H_R})
                  -\sqrt{2/\eta}\,\delta_R/\kappa^2\right]_+=0.
\tag{NCS11}
\]
Hence NC23 then gives only \(q_L\ge0\). This includes its exact capped-prior version, not only its coarse \(C_R\kappa e^H\) upper bound.

This does not show that the real compensator exit is rare, that the real source flag is common, or that no original-law source compensation is possible. NC19 can overestimate its event, NC20 can overestimate the cost, and dependencies between source history, targets and response are absent from the scalar composition. A sharper argument retaining such dependencies remains possible.

## 5. Source scope, attribution and disposition

Adopt the unchanged NC main together with this supplement. Keep NC1–22 and NC24–25 with their original finite/critical and law qualifications; keep NC23 as a valid scalar inequality. Do not advertise its sample rate as an achievable missing input or its scalar optimization as a positive compensator-exit mechanism on an H collapse branch.

NCS3 is all-real and needs no H envelope. NCS6–11 require the actual same fixed H envelope. No all-real extension of that sharper obstruction or H intersection with arbitrary bad scales is asserted.

Direct reading and exact source identities:

| Source | Identity and actual fresh scope |
| --- | --- |
| NC main and ledger | Exact identities in §1. Complete earlier author derivation; fresh §§4–7 including NC16–25. Frozen bytes unchanged. |
| Own work/scale-transfer.md | Pinned main 7f26c865cd76dcfa5f9adc560e96e0fbec01cb76; blob 93972c23719bce5dc8696ce1315cd27af403def2; 17,314 B / 328 LF; SHA256 f73bf2500ae87b4bc229df997b49621d6bd8bac145552765ab1f7c4f169d4930. Fresh LF1–240, including complete §3 LF151–192 and the marked-source definitions. Adopt only §3. No fresh whole primary switching-paper audit claimed. |
| Own work/source-prior-localization-batch21.md | Same pin; blob db2694e4501e952f2ca0040b5a9801267053cbd4; 22,807 B / 314 LF; SHA256 5e9c90bb3e6d58fd3e76e1b45ace3b028603f59f6a26406e391f4601239a2616. Fresh LF1–115, especially SL1–4 and exact SL-H. Earlier whole-file authorship is separate. Only the envelope and Gaussian row bounds are used. |
| Frozen AF-v2 and RA | Existing author inputs at identities in NC's unchanged ledger. Fresh AF §§1–2/AF1–9 for the initial-affinity range. RA's full stopping proof is not newly reviewed or strengthened. |
| Peer 3.3.3 output/continuation-budget-and-initial-prior-2026-10-09.md | Same pin; blob 07ae98a771b061fa4984d58f588cd47e78ec1792; 12,671 B / 149 LF; SHA256 99ae98960e2b087a9e76f66031e7e99fb58347643a5adf0e52d55abe97c67ff9. Complete report read from batch27-peer333-budget-prior-report.md for frontier context; IF main and its review unread and not adopted. |

The two published source blobs were matched to the complete pinned tree. NCS2 retains the earlier source-cluster/Jensen credit. Audit_native noticed NC23's incompatible sample rate after freezing and supplied NCS6–11. Root requested this explicit post-freeze correction but supplied none of the new inequalities. The forthcoming reviewer is not an author of this supplement.

No mathematical program, simulation, enumeration or old checker was run. Only new scratch text and metadata are written. Existing frozen objects, all peer units and all remote objects remain unchanged.
