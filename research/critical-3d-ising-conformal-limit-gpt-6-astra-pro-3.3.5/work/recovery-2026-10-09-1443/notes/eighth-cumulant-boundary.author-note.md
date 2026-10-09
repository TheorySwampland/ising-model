# Eighth cumulants: a paid repeated diagonal and the remaining full-tensor interface

**Unit:** Ising 3.3.5.  
**Status:** Author note compiled from the bounded message exploration of 2026-10-09. This is not a new natural research batch, a frozen theorem package, or an independent review.  
**Authors and checks:** /root/complex_strip_author and /root/complex_strip_author/same_component_moment_check41 carried out the derivations and local checks; /root supplied the research question and author-side direction. All are on the author side. There are **0 independent votes** for this note.

The note proves a bound for the repeated diagonal of the zero-field source eighth cumulant, then records the precise unpaid quantities encountered for its full ordered Hilbert--Schmidt norm. It does not claim that those quantities diverge, that a full bound is impossible, or that the original conformal-limit problem is solved. Development54 v3 is unchanged.

## 1. The original experiment and the tensor being tested

Take a finite zero-field pair ferromagnet with finite nonnegative couplings. Keep its full nonnegative source \(w\), its original observation set \(I\), and its original rates \(q\), with zero extension off \(I\). Write
\[
 X_b=\sum_x b_x\sigma_x,\qquad 0\le b\le w,\qquad
 G_{xy}=E_0(\sigma_x\sigma_y),\qquad
 F_i=E_0(X_w\sigma_i),\qquad V=E_0X_w^2.
\]
The original adaptation is
\[
 q_iF_i\le\alpha w_i.
 \tag{EB1}
\]
No auxiliary \(b\), and no auxiliary single-spin query below, receives new rates, a new spin/noise law, a new \(V\), or a separate adaptation hypothesis.

Let \(I_*=\{i\in I:q_i>0,\ F_i>0\}\), \(s_i=\sqrt{q_i}\sigma_i\), and
\[
 A=(\sqrt{q_iq_j}G_{ij})_{i,j\in I_*},\qquad
 \rho=\|A\|_{\rm op}\le\alpha.
\]
All tensor slots in the note are in \(I_*\); the original whole observation record is retained. A zero-rate slot vanishes by its scaling. If \(F_i=0\), the positive-coupling component of \(i\) is source-free, so every cumulant containing exactly one \(X_b\), with \(b\le w\), and a slot in that independent component vanishes. This does not assert that \(q_i=0\) implies a zero physical covariance.

For a finite observation field, use scaled coordinates \(h_i=\sqrt{q_i}z_i\). The original actual output process has
\[
 dZ_t=m(Z_t)\,dt+dW_t,\qquad
 m(z)=E_hs,\qquad
 L=\tfrac12\Delta+m\cdot\nabla,\qquad Dm=C_h=\operatorname{Cov}_h(s).
\]
The already paid real-field covariance bound gives \(0\preceq C_h\preceq\rho I\). This is not a claim that \(C_h\preceq A\).

Set
\[
 U_{j,b}(h)=\kappa_{j+1,h}(X_b,s^{\otimes j}),\qquad
 T_0=\|U_{3,w}(0)\|_{\rm HS}^2.
 \tag{EB2}
\]
The proposed full eighth-order target would control the tensor \(U_{7,b}(0)\), which has **seven free ordered observation indices**, by \(C\alpha^4T_0\) after squaring its norm.

The tensor actually paid here is
\[
 D_b(l,a_1,\ldots,a_5)
   =\kappa_{8,0}(X_b,s_{a_1},\ldots,s_{a_5},s_l,s_l).
 \tag{EB3}
\]
Its HS norm sums over **six free ordered observation indices**, namely \(l,a_1,\ldots,a_5\). The last two slots of the original seven-slot tensor are constrained to coincide. Further coincidences among the five \(a\)'s or with \(l\) are allowed. The full seven-index norm is not being substituted for this diagonal norm.

## 2. Inputs already available on the author side

The following are the precise inputs used in the new calculation.

First, the zero-field root-matrix bound reused in RV45 and BU51 gives, with the summation index consistently \(l\),
\[
 R_l=\sum_{i\in I_*}q_iG_{il}^2,\qquad
 T_0\ge4\sum_{l\in I_*}q_lF_l^2R_l^2.
 \tag{EB4}
\]
Indeed the original root mean matrix \(\mathsf U_l=E_{Q_{w,l}}\mathsf B_C\) satisfies
\(\mathsf U_l\succeq r_lr_l^{\mathsf T}\), where
\(r_l=(\sqrt{q_i}G_{il})_{i\in I_*}\), and
\(T_0=4\sum_lq_lF_l^2\|\mathsf U_l\|_{\rm HS}^2\).
Consequently \(\|\mathsf U_l\|_{\rm HS}^2\ge R_l^2\).
Also
\[
 q_l\le R_l\le\rho.
 \tag{EB5}
\]
The first inequality uses \(G_{ll}=1\). For the second,
\((A^2)_{ll}=q_lR_l\le\rho A_{ll}=\rho q_l\), and \(q_l>0\).

Second, the paid zero-field fourth and sixth signs and SE50 imply
\[
 \|U_{3,b}(0)\|_{\rm HS}\le\sqrt{T_0},\qquad
 \|U_{5,b}(0)\|_{\rm HS}\le8\alpha\sqrt{T_0},
 \qquad 0\le b\le w.
 \tag{EB6}
\]
The first comparison uses the nonpositive physical fourth cumulant. The second uses the nonnegative physical sixth cumulant and the original SE bound for \(w\). This uses no full eighth-cumulant sign and no \(b\)-specific adaptation.

Third, the pure fourth one-input frame is
\[
 \|P_{4,h}:\ell^2(I_*)\longrightarrow
       \ell^2(I_*^3)\|_{\rm op}\le6c\rho^2,
 \qquad c=2+\sqrt{2/e}.
 \tag{EB7}
\]
A column is therefore bounded by \(6c\rho^2\). This is FF3, as used in FW54; no balanced two-versus-two flattening is assumed.

For completeness, the finite constant \(A_5\) used below is exactly the FW recursion constant. Let \(d=\sqrt{2e}\), \(A_1=B_1=1\), and
\[
 A_{j+1}=d(A_j+B_j),\qquad
 B_2=2A_2+c,\quad
 B_3=3A_3+6c+3cA_2,\quad
 B_4=4A_4+44c+24cA_2+6cA_3.
 \tag{EB8}
\]
The \(j=1\) step uses \(B_1=1\); these formulas determine \(A_2,\ldots,A_5\).

## 3. A single-spin query refinement of the same recursion

Fix \(l\in I_*\), without changing the experiment. The RV root-variance strengthening gives, for every real observation field,
\[
 0\le\operatorname{Cov}_h(\sigma_l,s_i)
 \le \operatorname{Var}_h(\sigma_l)\sqrt{q_i}G_{il}
 \le\sqrt{q_i}G_{il}.
\]
Thus \(r^{(l)}_h=\operatorname{Cov}_h(\sigma_l,s)\) satisfies
\[
 \sup_h\|r^{(l)}_h\|\le\sqrt{R_l},\qquad
 Lr^{(l)}=-C_hr^{(l)},\qquad
 \sup_h\|Lr^{(l)}_h\|\le\rho\sqrt{R_l}.
 \tag{EB9}
\]
The query \(\sigma_l\) is only an auxiliary observable in the original law.

The same Hilbert-valued derivative estimate and one-input contractions used in FW7--FW10 apply with the base size \(\sqrt{\rho V}\) replaced by \(\sqrt{R_l}\). Every drift split is linear in the source cumulant. Hence
\[
 \sup_h\|\kappa_{j+1,h}(\sigma_l,s^{\otimes j})\|_{\rm HS}
 \le A_j\rho^{(j-1)/2}\sqrt{R_l},\qquad 1\le j\le5,
\]
and in particular
\[
 \sup_h\|\kappa_{6,h}(\sigma_l,s^{\otimes5})\|_{\rm HS}
 \le A_5\rho^2\sqrt{R_l}.
 \tag{EB10}
\]
This is a reuse of the analytic recursion, not an invocation of EB1 for the source \(\sigma_l\). If \(\rho=0\), the active observation block is empty and the relevant tensors vanish; division by \(\rho\) in the proof of that recursion is unnecessary in this case.

## 4. The exact repeated-spin identity and its HS payment

For six labelled linear odd observables \(Y_1,\ldots,Y_6\), all repeated physical labels allowed, \(s_l^2=q_l\) gives
\[
 \kappa_8(Y_1,\ldots,Y_6,s_l,s_l)
 =-2\sum_{r=1}^6\operatorname{Cov}(Y_r,s_l)
       \kappa_6(Y_{[6]\setminus\{r\}},s_l)
  -\sum_{\substack{S\subset[6]\\|S|=3}}
       \kappa_4(Y_S,s_l)\kappa_4(Y_{S^c},s_l).
 \tag{EB11}
\]
All terms are at zero field. To verify it, differentiate
\(\partial_y^2\log Z=q_l-(\partial_y\log Z)^2\)
in the six labelled auxiliary fields and then set the fields to zero. Parity leaves the \(1+5\) and \(3+3\) splits. The \(1+5\) splits combine into the displayed coefficient \(2\); there are \(20\) labelled \(3\)-subsets. This argument remains valid when observables overlap physically or one is the full linear source.

Apply EB11 to \(X_b,s_{a_1},\ldots,s_{a_5}\). There are three norm estimates.

**The source-covariance term.** Write \(F_{b,l}=E_0(X_b\sigma_l)\), so \(0\le F_{b,l}\le F_l\). Since its two factors contribute one \(\sqrt{q_l}\) each, EB10 gives
\[
 \begin{aligned}
 &\sum_{l,a_1,\ldots,a_5}
 \left|2\operatorname{Cov}(X_b,s_l)
       \kappa_6(s_{a_1},\ldots,s_{a_5},s_l)\right|^2\\
 &\quad\le4A_5^2\rho^4\sum_lq_l^2F_{b,l}^2R_l
 \le4A_5^2\rho^4\sum_lq_lF_l^2R_l^2
 \le A_5^2\rho^4T_0.
 \end{aligned}
 \tag{EB12}
\]
The middle step uses \(q_l\le R_l\); the last step is precisely EB4 with index \(l\).

**The five observed-covariance terms.** For a fixed placement, before its coefficient \(2\), the squared norm is bounded by
\[
 \sum_l(A^2)_{ll}
       \sum_{\text{four remaining }a}
       |\kappa_6(X_b,s_{\text{four }a},s_l)|^2
 \le\rho^2\|U_{5,b}(0)\|_{\rm HS}^2.
\]
Their combined norm is at most
\[
 10\rho\|U_{5,b}(0)\|_{\rm HS}
 \le80\alpha\rho\sqrt{T_0}.
 \tag{EB13}
\]

**The twenty \(3+3\) terms.** In each product, the full source occurs in exactly one factor. At fixed \(l\), the product is an outer product of a source fourth-cumulant column and a pure fourth-cumulant column. EB7 gives for each labelled term
\[
 \sum_l
 \|\kappa_4(X_b,s^{\otimes2},s_l)\|_{\rm HS}^2
 \|\kappa_4(s^{\otimes3},s_l)\|_{\rm HS}^2
 \le36c^2\rho^4\|U_{3,b}(0)\|_{\rm HS}^2.
\]
Summing the \(20\) terms by Hilbert triangle costs at most
\(120c\rho^2\sqrt{T_0}\). No count of observation coordinates is inserted.

Together,
\[
 \boxed{\displaystyle
 \|D_b\|_{\rm HS}
 \le\big[(A_5+120c)\rho^2+80\alpha\rho\big]\sqrt{T_0}
 \le(A_5+120c+80)\alpha^2\sqrt{T_0}.}
 \tag{EB14}
\]
This proves a dimension-independent \(C\alpha^4T_0\) bound for the squared repeated-diagonal norm. It does not prove that bound for the full seven-free-index tensor. In the original nonnegative-source finite setting, EB4 also shows that \(T_0=0\) forces the active observation block to be empty; all tensors under discussion then vanish.

## 5. The exact six-derivative root decomposition

Return to the original source \(w\). The root law \(Q_{w,k}\) is the existing zero-field source-plus-vacuum current law, not an auxiliary posterior law: first choose the source endpoint \(x\) with weight \(w_xG_{xk}/F_k\), take independent currents with sources \(\{x,k\}\) (symmetric difference, hence empty for \(x=k\)) and \(\varnothing\), and take the component \(C\) of \(k\) in their union.

Let \(\mathcal Z(h)=E_{\mu_0}e^{\sum_{i\in I_*}h_i\sigma_i}\), and let \(\mathcal Z_{C^c}(h)\) be the same normalized tilt for the zero-field induced complement, with deleted coordinates extended by zero. Set
\[
 \mathcal R_C(h)=\mathcal Z_{C^c}(h)/\mathcal Z(h),\qquad
 f_k=\sqrt{q_k}F_k.
\]
The old root identity is
\[
 \operatorname{Cov}_h(X_w,s_k)=f_k E_{Q_{w,k}}\mathcal R_C(h)^2.
 \tag{EB15}
\]
Thus the expectation over the original root law is taken **before** the HS square.

In the scaled field coordinates define
\[
 \mathsf B_C=\operatorname{Cov}_0(s)-\operatorname{Cov}_{C^c,0}(s),\qquad
 D_C^{(4)}=\kappa_{4,C^c,0}(s^{\otimes4})-\kappa_{4,0}(s^{\otimes4}),
\]
\[
 D_C^{(6)}=\kappa_{6,0}(s^{\otimes6})-\kappa_{6,C^c,0}(s^{\otimes6}).
 \tag{EB16}
\]
The complement tensors use zero extension for every deleted slot. They are not the cumulants of a freely isolated spin at a deleted site.

The second, fourth, and sixth derivatives of \(\log\mathcal R_C^2\) at zero are respectively
\(-2\mathsf B_C\), \(2D_C^{(4)}\), and \(-2D_C^{(6)}\); odd derivatives vanish. Finite Leibniz therefore gives exactly
\[
 \begin{aligned}
 -\kappa_8(X_w,s_k,s_{i_1},\ldots,s_{i_6})
 ={}&2f_k E_QD_C^{(6)}\\
 &+4f_k E_Q\sum_{\pi\in\mathcal P_{2,4}}\mathsf B_C\otimes_\pi D_C^{(4)}\\
 &+8f_k E_Q\sum_{\pi\in\mathcal P_{2,2,2}}
                 \mathsf B_C\otimes_\pi\mathsf B_C\otimes_\pi\mathsf B_C .
 \end{aligned}
 \tag{EB17}
\]
There are \(15\) labelled \(2+4\) partitions and \(15\) labelled pairings of the six derivative slots. Physical collisions do not change these coefficients.

The adopted \(k=2\) coupling monotonicity pays \(D_C^{(4)}\ge0\) entrywise. If at least one of the six pins lies in \(C\), the complement sixth cumulant vanishes and the already paid sixth sign gives \(D_C^{(6)}\ge0\) for that entry. When all six pins survive, the sign and the required quantitative fee of this deletion difference have not been obtained here. The note makes no new global assertion \(D_C^{(6)}\ge0\).

For distinct physical \(u,v\), the coupling identity is
\[
 \begin{aligned}
 \partial_{J_{uv}}\kappa_6(Y_1,\ldots,Y_6)
 ={}&\kappa_8(Y_1,\ldots,Y_6,\sigma_u,\sigma_v)\\
 &+\sum_{r=1}^6
 \big[G(Y_r,u)\kappa_6(Y_{\widehat r},\sigma_v)
      +G(Y_r,v)\kappa_6(Y_{\widehat r},\sigma_u)\big]\\
 &+\sum_{\substack{S\subset[6]\\|S|=3}}
       \kappa_4(Y_S,\sigma_u)\kappa_4(Y_{S^c},\sigma_v),
 \end{aligned}
 \tag{EB18}
\]
where \(G(Y,u)=\operatorname{Cov}_0(Y,\sigma_u)\). Missing edges can be added at coupling zero and differentiated from the right. For \(u=v\), one uses the repeated-spin identity; this is not a self-loop coupling derivative.

When every pin survives deletion, integrate EB18 along the deletion of edges incident to \(C\) (and, if desired, its internal edges). At the endpoint the induced-complement cumulant factors correctly from the isolated \(C\) spins. This identifies the new derivative \(\partial_J\kappa_6\) in \(D_C^{(6)}\). The adopted sign of \(\partial_J\kappa_4\) does not supply the sign of this higher derivative. The all-deleted repeated-pin case is handled by zero extension and the sixth sign, not by incorrectly setting an isolated spin's sixth cumulant to zero.

## 6. Three precise fees left by this split

Assume \(T_0>0\). With \(C,D\) independently sampled from the same original \(Q_{w,k}\), write
\[
 g(C,D)=\langle\mathsf B_C,\mathsf B_D\rangle_{\rm HS},\qquad
 d_4(C,D)=\langle D_C^{(4)},D_D^{(4)}\rangle_{\rm HS},
\]
\[
 d\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}g(C,D)\,
                     dQ_{w,k}(C)\,dQ_{w,k}(D).
 \tag{EB19}
\]
This is exactly the original initial Gram law. Its total mass is one by EB2 and EB15. On an active root, both components contain \(k\), so
\(g(C,D)\ge \mathsf B_{C,kk}\mathsf B_{D,kk}=q_k^2>0\).

Call the three tensors in EB17 \(\mathcal N_6,\mathcal N_{24},\mathcal N_{222}\), in that order. The first fee is the exact identity
\[
 \frac{\|\mathcal N_6\|_{\rm HS}^2}{T_0}
  =E_{\Pi_0}
     \frac{\langle D_C^{(6)},D_D^{(6)}\rangle_{\rm HS}}{g(C,D)}.
 \tag{EB20}
\]
Without a further sign theorem, the displayed integrand is not being declared pointwise nonnegative; its expectation equals a nonnegative squared norm.

For any one labelled \(2+4\) partition, the corresponding tensor with coefficient \(4f_k\) has squared norm
\(4T_0E_{\Pi_0}d_4\).
For any one labelled three-pair partition, the corresponding tensor with coefficient \(8f_k\) has squared norm
\(16T_0E_{\Pi_0}g^2\).
All permutations have the same norm. Hilbert triangle over the \(15\) partitions yields
\[
 \|\mathcal N_{24}\|_{\rm HS}^2
   \le900T_0E_{\Pi_0}d_4(C,D),\qquad
 \|\mathcal N_{222}\|_{\rm HS}^2
   \le3600T_0E_{\Pi_0}g(C,D)^2.
 \tag{EB21}
\]

SE already pays the lower fees
\[
 E_{\Pi_0}\frac{d_4(C,D)}{g(C,D)}\le64\alpha^2,
 \qquad E_{\Pi_0}g(C,D)\le16\alpha^2.
 \tag{EB22}
\]
For the second displayed bound, retain just one nonnegative \(4f_kE_Q(\mathsf B_C\otimes\mathsf B_C)\) pairing inside the positive sixth-cumulant formula; its squared norm is \(4T_0E_{\Pi_0}g\), and apply SE64. No sharp constant is needed here.

The \(2+4\) and three-pair fees in EB21 each require one additional factor of \(g\) compared with EB22. The first-moment and operator bounds previously available for deletion covariance do not, by themselves, supply these higher Gram moments. EB20 is a further deletion-sixth fee. All three quantities are finite in each fixed finite model; the missing assertion is a uniform \(C\alpha^4\) payment in the original normalization.

These are obstacles of the displayed decomposition. They are not necessary conditions for every possible proof of the full eighth-cumulant bound: the three pieces in EB17 may have cancellations. No divergence, finite Ising counterexample, or impossibility theorem is claimed. In particular, no \(Q\)-Jensen replacement or mean-outside-square quantity has been substituted for EB20--EB22.

## 7. Consequences and the fixed-positive-time boundary

The paid result of this note is EB14, including the original source cube. The full \(U_{7,b}(0)\) estimate remains unproved here. Even if a full estimate were later proved only for \(w\), transferring it to all \(0\le b\le w\) would still need a valid source comparison or a proof uniform in the original cube. The repeated-slot sign from EB11 is not the full eighth-cumulant sign.

An eighth-cumulant initial bound alone would not close the fixed-positive-time question. Any finite further application of the FW Itô/Poincare procedure that still leaves an additive \(CVT^m\) term produces \(CT^m/J\) after division by \(T_0=6VJ\). For fixed \(T>0\) and a sequence with \(J\to0\), that term remains unpaid. A genuine uniform positive-time relative propagation, or an all-order structure with controlled growth and an independent convergence argument, would be needed. No convergence of the zero-time Taylor series is assumed.

Thus the note records a bounded completed exploration and a precise remaining interface. It neither extends the number of natural batches nor changes FW54's proven vanishing-strength window, its review status, or the open original critical three-dimensional objective.

## 8. Source and reading record

This note is a new message-to-document compilation, not a claimed byte-for-byte recovery of a lost local file. Mathematical derivations were by hand. No mathematical program, enumeration, symbolic check, simulation, old checker, or new external primary premise was used. Only the existing \(k=2\) CJN input was reused; no \(k=3\) monotonicity was adopted.

The following identities and reading scopes are the available author record, not new independent votes:

- **SE50:** prior local checkpoint batch50-sixth-cumulant-relative-energy.checkpoint.md, 27784 B / 421 LF, SHA256 12753c27b9f22bc7df2e6e9d67b168b7e577b4d9ef99e2597b9a068e72ec13e2, Git blob cc88f5fc2e3c7735e21bd2e7becb4bf5c491356a. The author had previously completed the full author reading; EB6 and EB22 reuse that established SE64 proof. In this exploration a new Git fetch of that blob returned 404 with **zero body lines read**. The parent reports the original SE main is still unavailable in recovery. No offline executor retry was made.
- **RV45:** original work/root-variance-bubble-square.md, 25321 B / 396 LF, SHA256 c86709dd0f36cdf2198589cb01e2eb3a6c2c6c1ae6ac3f6b7334c69ac6d1be55, Git blob 71e229fc807e5a75c6c7804a16b4343e3b298f2a. The root representation, root-variance strengthening, and original root-matrix floor were previously authored and read. Development54 additionally read LF135--285; no new RV body fetch is claimed for this note.
- **PM:** original work/posterior-martingale-budget.md, 44596 B / 857 LF, SHA256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e, Git blob ac18ce1658750fbb4e1071f61c1de743b9381451. The general labelled split identity was previously read at LF429--495 in development53; development54 separately read LF231--425. No new PM body read is claimed here.
- **FF53:** original author checkpoint batch53-fourth-frame-source-envelope.checkpoint.md, 16047 B / 255 LF, SHA256 c192d2f6d916f5d1ad586643409074ff970e7dd40d24547d2d544f54c0a7ecd7, Git blob f64bf9326f5f47a91ac07c22cb0d79fd2008fd48. Development54 read the recovered immutable body completely at LF1--135 and LF136--255. EB7 uses FF3; the Hilbert-valued derivative step used by EB10 is FF7.
- **FW54 v3:** recovery-2026-10-09-1443/drafts/batch54-fifth-energy-window.unfrozen.md, Git blob b0a83c252c8c760f479dc67d22145a0852dfce70, 25514 B / 463 LF / CR0; its source is batch54-fifth-energy-window.source.unfrozen.json, Git blob 4d1deb946f89dbd7808d3cd30143acff7aa1b04c, 18284 B / 270 LF / CR0. Author and child completed full reads of both exact bodies before this exploration; the parent subsequently reported a full 463/270 read and queued independent review. This note does not assert an independent FW PASS. These two blobs remain unchanged.

The child separately checked the complete EB11--EB14 calculation, the EB17 coefficients, the edge-derivative boundary, and the EB20--EB21 normalizations by hand in messages. That is author-side verification, with 0 independent votes. This new note is to be read back in full after its Git object is created; subsequent readback identities belong in the handoff rather than being retroactively claimed here.
