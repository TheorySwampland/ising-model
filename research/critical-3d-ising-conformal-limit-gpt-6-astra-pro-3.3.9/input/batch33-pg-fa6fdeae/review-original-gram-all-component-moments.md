# Independent nonauthor review of PG: original Gram joint component-mass moments

**Unit:** Ising 3.3.5. **Date:** 2026-10-12 UTC.
**Reviewer:** /root/advance_matrix_marks.
**Verdict:** **PASS** for the complete PG1–PG31 finite-model proof and the exact main/source/freeze package identified below.
**Mandatory mathematical or source-record revisions:** none found.
**New review credit:** one complete independent nonauthor PG review; no old vote is transferred.
**Original three-dimensional non-Gaussian conformal full scaling-limit problem:** **OPEN**.

The result certified here is the all-order joint mass estimate under the original initial auxiliary Gram law. It retains the full original nonnegative source, rates, complete two-current components, active-root sum and initial tensor normalization. It does not certify the actual positive-time shared-density posterior kernel.

## 1. Independence, exact scope and frozen objects

PG source and freeze name /root/advance_current_occupation and /root as mathematical authors. Their contribution records identify the four-leaf network, cycle splitting, source-arm order, Gamma coefficient, labelled extraction and joint generating function. I supplied no derivation, drafting or correction of those steps before PG was frozen. My earlier matrix-mark/cycle work, SAT author manuscript and checkpoint review of Developments 56/57/60/62 are separate work and are not premises of PG. I therefore qualify as a nonauthor of this package.

I checked the proof directly, including the internal AM59 argument, before consulting the two existing AM59 review bodies. Those earlier reviews and their intake establish their own historical scope; their PASS conclusions are not substitutes for the checks below and yield no additional PG vote. Root and the writing author remain on the author side.

The exact three review targets are:

| Object | Bytes / LF | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| original-gram-all-component-moments.md | 32270 / 689 | 19593ad1b9d5d69dddea798bda62cf42426a232cb06281ea9216ac50d61b69f8 | 63293e3867731fa0c277c012db9b7b39914f711c |
| original-gram-all-component-moments-source.json | 42667 / 852 | cc0a3111b3100ff278a2d101f9e383a973baf0047f080df8a8d4adc1dd9ab654 | 74a61bee2b7835776301ca2423d725fe675dbd9b |
| original-gram-all-component-moments-author-freeze.json | 7935 / 150 | 22042b5852b8e87e1607103f0c26744d68c7e0e473260a2c451cb8099c07f254 | 8a4ae6cea7086ac4d3d6fc02b0c8c38997167a02 |

All three are UTF-8, have zero CR/NUL bytes and end in LF. The source main binding and freeze main/source bindings match the actual files. The initial independent guard at 2026-10-12 19:11:39 UTC matched all 45 protected input records and the four stated canonical-plus-one-terminal-LF relations. The protected manifest digest is 0a771e819fc88fa9b2f27a50b3c7e5f4066655633a6f21ef1c7d6374f434559b. The final guard and this review's own identity are recorded in the companion evidence and final handoff.

The theorem is for every finite free zero-field pair-Ising ferromagnet with finite nonnegative couplings and finite nonnegative full source/rates satisfying \(q_i(Gw)_i\le w_i\). It includes zero edges, zero rates, disconnected graphs, source sites outside the observation set and arbitrary repeated physical labels. For every pair of nonnegative integers \(p,q\),
\[
 E_{\Pi_0}M_C^pM_D^q
 =\frac{\langle c_p,c_q\rangle_{\rm HS}}{T_0}
 \le D_pD_q,\qquad
 D_0=1,\quad D_n=2^{-n}d_n,\quad
 d_n=(-1)^n(\sech^4)^{(2n)}(0).
\]
The constants \(1,2,14,188,4016\) have the indicated order and law. In particular the bare-\(Q_k\) third moment 10 is not the same claim as a Gram moment.

## 2. Actual reading and dependency boundary

The fresh substantive reads for this review were:

| Carrier | Actual LF ranges | Scope |
|---|---|---|
| PG main | 1–230, 231–460, 461–689 | Complete proof |
| PG source | 1–220, 221–440, 441–660, 661–852 | Complete record |
| PG freeze | 1–150 | Complete record |
| AM59 main | 1–175, 176–341 | Complete internal proof |
| AM59 source | 1–266 | Complete record |
| AM59 first review / source | 1–158 / 1–263 | Complete historical records |
| AM59 second review / source | 1–200 / 1–252 | Complete historical records |
| AM59 intake | 1–158 | Complete historical record |
| RP | 1–267 | Complete original interface |
| HM | 1–200, 201–387 | Complete source-active, Gram and moment interface |
| E | 104–239 | Sections 2–4, including the complete E15 derivation |

These are 4,119 distinct LF across 13 files. One initially over-batched AM/RP return was truncated at the orchestration output level. I separately re-read AM59 main 176–341 and its entire source 1–266 with sufficient output budget; the final union above is complete. The truncation is not counted as an unseen full read. RP's returned body was complete and was read.

Reading the 45-record manifest is not a fresh body read of all 45 protected files. In particular I did not newly read the OM main/source/freeze, OM-AM59 adoption trio, old OC3/OC4 bodies or their complete reviews, the CMT priority report, or external Shlosman/CJN papers in this review. PG reconstructs its needed network argument; it does not use the pending OM all-moment theorem as a black box. The required all-order input is instead AM59, whose internal proof was read and checked in full here.

The author source's earlier read statements remain attributed statements. They are not relabelled as my reads. The same applies to the historical two-review AM59 adoption record and its separate old eighth-energy consequences.

## 3. AM59 supplies the required signs without circularity

AM59's normalized current expansion starts with \(G\ge0\), including \(G(x,x)=1\). I checked its proof of
\[
 \operatorname{Cov}_{J,h}(\sigma_u,\sigma_r)
 =\sum_{C\ni u,r}\omega_{ur}(C)R_C(h)^2
\]
rather than importing an all-order sign theorem into its induction.

The ghost-spin normalization is exact: the factor from its two spin values cancels the extra fair-spin factor. At fixed total current, labelled edge-copy colorings have common weight \(\prod_eJ_e^{N_e}/N_e!\); their binomial multiplicities recover the original two current factorial weights. A path chosen from the labelled total support independently of colors gives an involution toggling both source sets at the root and ghost. The product-of-means class always has the required root-to-ghost path. Subtraction therefore leaves precisely the complete union root component disconnected from the ghost.

Factoring that complete component makes every crossing and outgoing ghost count zero. Its interior weight is \(W_{ur}(C)\), and the two unrestricted sourceless complementary currents contribute the normalized complement partition squared. There is no extra power of two or division by \(G(u,r)\). A repeated source/root retains its marked singleton. Multiplication by the full partition squared gives an entire finite numerator identity, so the stated continuation and near-zero field derivatives are legitimate.

The even-partition identity AM-12 is exact before deletion differences have signs. At stage \(m\), the proof has \(S_j\) for \(j\le m\) and \(M_j\) for \(j<m\). The complement of the block containing the distinguished occurrence has at most \(2m-2\) labels and hence a nonnegative partition polynomial. The highest marked difference is used only through
\[
 D_C(B)=U_\Lambda(B)-U_{\Lambda\setminus C}(B)\le U_\Lambda(B),
\]
which needs the already known complement sign, not the unproved order-\(2m\) deletion lower bound.

After replacement, the remaining component sum is AM-12 for the same marked pair and a smaller list. Averaging over all \(2m\) root occurrences gives coefficient \((2m-|S|)/m\). Exchanging the two extra marks and complementing the odd subset gives \(|S|/m\). Their arithmetic mean is one, exactly matching the finite coupling product rule
\[
 \partial_{J_{uv}}U(A)
 =\sum_{|S|\ {\rm odd}}U(v,S)U(u,A\setminus S)-U(u,v,A).
\]
This proves \(M_m\). Only then is the order-\(2m\) deletion sign used to obtain \(S_{m+1}\). The base uses \(S_1\) alone. Thus the sequence is not circular.

All these counts concern occurrences, so physical coincidences preserve every term. Distinct missing pairs use the analytic derivative at zero coupling. A coincident extra pair uses the constant interaction \(\sigma_u^2=1\), producing the exact cut equality rather than a self-loop monotonicity assumption.

This verifies the AM59 input actually needed by PG: nonnegative signed even cumulants and their coupling derivatives at every fixed finite order, on every finite induced model, with all repetitions and zero-edge endpoints. This review adds no separate AM59 vote and does not certify unseen old eighth-energy contractions.

For PG10, if every pin survives, integrating this monotonicity while incident couplings are lowered to zero gives the induced complement. If a pin is deleted, its extended complement observable is zero and the full signed cumulant is nonnegative. An isolated retained spin remains a spin. Nonnegative source and rate coefficients pass through by multilinearity.

## 4. Original source, active block and Gram normalization

Within a positive-coupling component the two-point function is positive by the finite high-temperature expansion; distinct components are independent. Since \(w\ge0\), \(F_i>0\) precisely in source-containing components. A cumulant with one full source and a pin in an independent source-free component vanishes after source expansion. Deleting a supported source-root component does not change that independent block. Consequently the restriction to \(I_*=\{i:q_i>0,F_i>0\}\) discards only zero tensor and deletion-difference rows.

This justifies both the observation-index restriction and
\[
 M_C=\sum_{i\in C}q_i=\operatorname{tr}_{I_*}B_C
\]
on every supported component. Its vertices lie in the positive-coupling component of a positive source mark. Positive rates on unrelated source-free components need not satisfy any asserted spectral cap.

The full source is kept in \(F=Gw\). Adaptation gives \(Af\le f\) on \(I_*\), and the stated weighted Schur argument proves the actual operator bound \(\|A\|_{\rm op}\le1\). Every denominator in that argument is a positive \(f_i\). It neither assumes \(\|A\|_{\rm HS}\le1\) nor normalizes \(q\).

PG6 agrees with RP's normalized complete source-plus-vacuum component law, including the \(x=k\) parity-cancelled but physically retained root. The mixture coefficient is exactly \(w_xG_{xk}/F_k\). Zero \(G_{xk}\) channels need no division. Positive even currents and all other integer multiplicities remain in \(W\).

RP1 gives \(P_k=2f_kE_{Q_k}B_C\) with all three square-root weights. In particular \(P_{kkk}=2f_kq_k>0\) at an active root and \(g_k(C,D)\ge q_k^2\). Thus the stated original \(\Pi_0\) has normalizer \(T_0=\|P\|^2>0\). The no-active-root case forms no ratio. Bare \(Q_k\) with \(q_k=0,F_k>0\) remains meaningful but supplies no positive Gram root weight.

The notation change from HM's \(\mathfrak a\) to PG's \(P\) is explicit and does not confuse it with HM's pure four-index tensor. The matrix \(B_C\) is used only as a symmetric entrywise nonnegative matrix; no PSD deletion order appears.

## 5. Selected-anchor cut and exact splitting costs

I compared the complete E15 derivation with PG11–12. At distinct anchors,
\[
 \partial_{J_{ab}}\log Z=K_{ab}+K_aK_b.
\]
After \(2r-2\) labelled derivatives, only odd allocations between the two mean factors remain. Signed conversion gives the odd-subset sum minus \(U_{2r}(a,b,L)\), so AM59 monotonicity supplies precisely PG11. A missing edge may be added at zero. Coincident anchors make the coupling observable constant and the same formula an equality.

An occurrence of the full source is expanded once. Each child product contains that occurrence in exactly one factor, so its nonnegative coefficient is used once rather than squared or spread into a different source law. The selected anchors retain their distinct formal port labels even when their physical sites agree.

The scalar identity \((\log\cosh)''=1-((\log\cosh)')^2\) gives PG13 by \(2r-2\) labelled derivatives. For each odd subset size the number of allocations is \(\binom{2r-2}{s}\), and the signed factor is positive. The recurrence gives \(K_1=1,K_2=2,K_3=16,K_4=272\). In particular the cut of a degree-four factor has two labelled terms. Neither PG11 nor PG14 assumes an arbitrary fixed covariance matching for a sixth or higher cumulant.

## 6. Every network split stays connected and removes one cycle

The topology is checked before physical assignments. With \(n\) degree-two variable vertices, four degree-one leaves and \(F_{\rm fac}\) factor vertices, the incidence graph has
\[
 E=2n+4,\qquad V=n+4+F_{\rm fac},\qquad
 \beta=n+1-F_{\rm fac},\qquad
 \sum_v(r_v-1)=\beta+1.
\]
These formulas count incidences, not distinct physical sites or distinct simple edges. They therefore include parallel incidences and two-edge multigraph cycles.

If a cycle had only degree-two factors, every vertex on it would have its full degree used by the cycle. It would form an isolated connected component and could not coexist in the same connected graph with the four leaves. Hence a cycle contains a factor of degree at least four.

Selecting that factor's two cycle ports is legal for PG11. The rest of the cycle is an external connecting path. In a two-edge cycle it is the same variable at both ports; splitting leaves that degree-two variable connecting the two children. For every odd subset, the selected ports belong to different children, so the external path joins those children.

Every component left when the old factor is removed contains at least one of its former neighboring ports, because the original graph was connected. Reattaching those ports to the two already connected children therefore reconnects every remaining piece. This proves connectivity for every child term, not just a favorable allocation. No component can be discarded as a source-free trace.

The split changes neither incidence edges nor variable/leaf vertices, and adds exactly one factor. Its connected cycle rank decreases by one. This gives a finite induction with no physical-assignment-dependent cycle choice.

At \(\beta=0\), \(\sum_v(r_v-1)=1\) forces exactly one degree-four factor and otherwise only degree-two factors. Removing the core yields exactly four paths to the four specified leaves. A hidden extra branch would need another degree greater than two, and a closed trace would contradict the tree. There are \(n\) covariance factors in total.

## 7. Terminal arms pay the original source tensor

On an observation arm, the exact one-step weight is
\[
 \sqrt{q_k}G_{ka}q_a
 =A_{ka}\sqrt{q_a}.
\]
The final square-root belongs to the core argument; repeated steps give \(A^{t_k}\) on that tensor leg. This factorization is an identity of products and introduces no division by a rate. Empty arms act as the identity.

On a source arm, one covariance gives the physical core coefficient
\[
 q_a\sum_xG_{ax}w_x=(D_qGw)_a.
\]
Thus the ordered source vector is \(u=(D_qG)^{t_X}w\). It is not \(G D_q\) applied in a reversed order. The equality with the restricted internal sums is valid: the source cannot propagate through \(G\) into a source-free component, and multiplication by \(D_q\) kills a zero-rate internal site. If the source arm is empty, all original source sites, including zero-rate ones, remain.

Since \(D_qGw=qF\le w\) and \(D_qG\) is entrywise nonnegative, iteration gives \(0\le u\le w\). Source linearity through the nonnegative \(U_4\) kernel implies \(0\le P(u)\le P(w)\). The three observation-arm operators are contractions on the full ordered Hilbert–Schmidt tensor space. Hence the terminal tree norm is at most \(\|P\|\), with no trace or observation-count charge.

At a terminal tree the product of costs is \(K_2=2\). At each split, summing child cost products over all labelled odd subsets recovers the old factor cost \(K_r\) by PG13. Entrywise norm monotonicity followed by the triangle inequality therefore gives precisely
\[
 \|\mathcal N\|_{\rm HS}\le\frac{\prod_v K_{r_v}}2\|P\|_{\rm HS}.
\]
This verifies the factor \(1/2\), the source norm, and the entire cycle-rank induction in PG14.

## 8. Gamma coefficient and positive labelled extraction

Multiplying RP8 by the fixed \(f_k=\sqrt{q_k}F_k\) gives PG18 exactly:
\[
 f_kE_{Q_k}[R_C^2(M_C-\|d_C\|^2)]=(\mathcal Cr)_k.
\]
The weighted root contributes one \(\sqrt{q_k}\). Neither \(F_k,f_k,Q_k\), nor any rate is differentiated.

For \(\Gamma_n\), the derivative list has the two labelled external slots \(i,j\) and \(n-1\) specified doubled slots. In the two covariance factors, an allocation of \(2a\) derivatives and its complementary \(2n-2a\) allocation have common sign \((-1)^n\). All odd allocations vanish. The common covariance pin \(m\) always connects the two factors, and each doubled derivative variable has two incidences. There are exactly four leaves and \(n\) internal variables, hence \(2n+4\) ports.

The explicit PG20 weight has each external square-root once, each internal \(q\) once and the complete source once. Physical collisions do not remove any factors. There are \(\binom{2n}{2a}\) allocations of the stated size. Applying PG14 therefore gives
\[
 \|\Gamma_n\|\le
 \frac12\sum_{a=0}^n\binom{2n}{2a}K_{a+1}K_{n-a+1}\|P\|
 =\frac{d_n}{2}\|P\|.
\]
The last equality is ordinary Leibniz differentiation of \((\sech^2)^2\). Hand substitution gives \(d_1=4,d_2=56,d_3=1504,d_4=64256\), with the stated \(D_n\).

For extraction, PG10 implies that each even derivative of \(\phi_C=\log R_C\) has sign \((-1)^r\), and each odd derivative of \(d_C\) of order \(2r-1\) has sign \((-1)^{r-1}\). The exponential partition formula for \(H_C=e^{2\phi_C}\) then has common sign \((-1)^a\) in total order \(2a\).

For \(L_C=M_C-\sum_ud_{C,u}^2\), two surviving odd derivative orders \(2r-1,2s-1\) totaling \(2b\) satisfy \(r+s=b+1\). Their product sign and the leading minus give \((-1)^b\). Thus every term in the signed derivative of \(H_CL_C\) is nonnegative, including the term with undifferentiated \(L_C=M_C\).

The specified partition has one block formed by the labelled \(i,j\) occurrences and \(n-1\) blocks formed by the designated diagonal pairs. Each block contributes its factor two. It gives exactly
\[
 2^n M_CB_{C,ij}\prod_bB_{C,\ell_b\ell_b}.
\]
There is one such labelled partition even if every physical label agrees. Other partitions may evaluate to the same number but remain separate positive terms. Summing each diagonal slot gives the stated \(2^nM_C^nB_{C,ij}\). Hence
\[
 \Gamma_n\ge 2^nf_kE_{Q_k}[M_C^nB_C]
 =2^{n-1}c_n,\qquad
 \|c_n\|\le2^{-n}d_n\|P\|.
\]
No factor \(F_k\), two, or square-root rate is lost between the source derivative and extraction.

As a direct normalization check, for one observed fair spin with source \(w\sigma\), \((\mathcal Cr)(z)=wq^{3/2}\sech^4(\sqrt q\,z)\), \(P=2wq^{3/2}\), and \(\Gamma_n=d_nwq^{n+3/2}\). This agrees with the \(d_n/2\) source coefficient. It is a hand check of normalization, not a replacement for the general proof. The \(n=0\) statement separately uses \(c_0=P\); no inverse Laplacian is introduced.

## 9. Original Gram payment, joint series and uniform integrability

The finite Gram computation keeps the original density throughout:
\[
 \begin{aligned}
 E_{\Pi_0}M_C^pM_D^q
 &=\frac4{T_0}\sum_k f_k^2
   E_{Q_k\otimes Q_k}
   [M_C^pM_D^q\langle B_C,B_D\rangle]\\
 &=\frac{\langle c_p,c_q\rangle}{T_0}.
 \end{aligned}
\]
Independence is used only before the Gram reweighting. The formula includes \(p=0\), \(q=0\) and \(p=q=0\), with \(M^0=1\). Applying Hilbert-space Cauchy–Schwarz and the proved whole-root tensor bounds yields \(D_pD_q\).

This step never divides by a possibly zero Gram density. Supported active pairs actually have \(g\ge q_k^2\), but even that lower bound is unnecessary for this moment calculation. The mean is retained before squaring, both complete components remain, and the denominator is exactly \(\|P\|^2\). There is no Jensen loss, replacement by a bare-\(Q_k\) moment, or fixed-root conditional Gram conclusion.

PG22 proves positivity of the coefficients \(d_n\). The scalar Taylor series is
\[
 \sum_{n\ge0}\frac{d_nz^{2n}}{(2n)!}=\sec^4z,\qquad |z|<\pi/2.
\]
Tonelli applies to the nonnegative double cosh series. Using the joint moment bound term by term gives exactly the two factors \(\sec^4(\eta/\sqrt2)\) and \(\sec^4(\zeta/\sqrt2)\) on the stated range. It requires no independence under \(\Pi_0\).

The marginal, joint square-root exponential and total-mass exponential bounds follow respectively from \(e^x\le2\cosh x\) and \(\sqrt{M_C+M_D}\le\sqrt{M_C}+\sqrt{M_D}\). No radius or constant is claimed sharp.

For uniform integrability, the binomial sum \(J_n=\sum_{p=0}^n\binom npD_pD_{n-p}\) bounds the \(n\)-th moment of the total mass. Choosing an integer \(n>r\) gives \(J_nL^{r-n}\) for the tail in PG31. Products of fixed nonnegative powers are dominated by the corresponding total-mass power; their tails are controlled by a strictly higher integer moment. This is uniform over the stated finite-model class and does not construct an infinite component law.

## 10. Source priority, open boundaries and final verdict

The first/cross/second Gram consequences retain RP/GM/HM priority, including constants 2, 4, 14 and total second moment 36. PG's new payment is the connected four-endpoint network with its surviving \(U_4\) core and the complete original-Gram joint formula. The preceding two-endpoint OM method and scalar recurrence are credited. No pending OM all-moment theorem or differently weighted four-mark CMT law is used to justify PG27.

The external sign/monotonicity theorem statements retain the attribution recorded by AM59. This review verifies the supplied internal AM proof and its use in PG; it does not claim a fresh external-paper proof audit or exhaustive historical priority check.

The original actual positive-time formula still contains a shared output, \(p_t^{-3}\), and a potentially signed moving Hessian contraction. Initial Gram mass moments and square-root exponential control do not themselves pay that joint kernel. Uniform positive-parameter linear \(e^{\lambda M}\), the complete-observation relative posterior bound, infinite nonlocal component-law passage and the original conformal full-limit conjunction remain OPEN. PG states these limits correctly.

**PASS, with zero mandatory revisions and zero unresolved blockers within PG1–PG31's stated scope.** This supplies one complete nonauthor PG review of the exact three targets in Section 1. It does not rewrite their historical author-freeze status or supply a second vote through the evidence file.

All proof checks were manual. No mathematical program, simulation, enumeration program, symbolic checker or finite-model software was run. Python was used only through uv run for file identities and JSON/read records. New writes are restricted to this review and its companion evidence in occupation_research/pi_all_moments. The three PG originals, all 45 protected inputs, SAT freezes, other units and remote refs were not modified by this review; AGENTS2 was not read.
