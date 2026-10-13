# Original-record localization of the moving deletion-square energy

Ising 3.3.9; 2026-10-13 UTC. Sole mathematical author: **/root/source_split_review**. Status: **RDE-author-v1, awaiting designation and one complete nonauthor review**. There are zero review votes and no adoption for this new candidate at author freeze.

The result is a dimension-independent, finite-time **localized** payment of the original moving matrix-square cost. An arbitrary rare set of original deletion records is charged only its original marked probability. Localization is by the actual deletion scores along the same observation path. No Dobrushin row condition, pointwise Hilbert–Schmidt deletion bound, cut prior, or new current law is used.

This does **not** pay the unlocalized original D1, M1, or complete signed remainder. The unproved part is the contribution after a score exit; for the soft version it is the removal of an explicit score-exposure discount. The constants below do not permit either removal. The original critical three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN.

## 1. Unchanged finite experiment and target

Take a finite free, zero-field, ferromagnetic pair-Ising model with finite couplings, full source \(w\ge0\), \(F=Gw\), original finite rates \(q_i\ge0\), and \(q_iF_i\le w_i\). On the entire observed space \(I=\{q_i>0\}\), put
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad A=E_0ss^{\mathsf T},
 \qquad 0<\rho=\|A\|_{\rm op}\le1.
 \tag{RDE1}
\]
The full cap includes source-free observed blocks. There is no bound on \(\sum_iq_i\), and those blocks and their noise coordinates are not deleted. Only roots \(f_k=\sqrt{q_k}F_k>0\) enter a normalized law. If none exists, the raw source tensors vanish; no normalized assertion is formed.

For each active root use exactly the old RP complete sourced-plus-vacuum \(Q_k\). It first chooses the source endpoint \(x\) with weight \(w_xG_{xk}/F_k\), then the two original factorial integer currents with parity sources \(x\triangle k,\varnothing\), and retains the complete positive-support component of the physical root. Coincident endpoints cancel parity but retain the root; positive even occupancies and all vacuum branches remain. Zero source channels have zero unnormalized weight.

Write \(A_C=\widetilde{\operatorname{Cov}}_{C^c,0}(s)\), \(B_C=A-A_C\), \(M_C=\sum_{i\in C}q_i\), and keep
\[
 \begin{split}
 g(C,D)&=\langle B_C,B_D\rangle_{\rm HS},\\
 T_0&=4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\\
 \Pi_0(k,C,D)&=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D).
 \end{split}
 \tag{RDE2}
\]
The expectation stays inside the square. There is one \(g\), the full original \(T_0\), and every ordered matrix entry, including all repeated physical labels. Zero-field domain comparison gives entrywise nonnegativity of \(B_C\), not PSD. Both components contain \(k\), so \(g\ge q_k^2>0\), and the original repeated diagonal makes \(T_0>0\).

Independently draw this fixed auxiliary record and the original spin/noise experiment
\[
 O_t=ts+B_t^{\rm raw},\qquad
 \zeta_U(z)=E_{0,U}e^{z\cdot s_U},\qquad
 R_C(z)=\zeta_{C^c}(z)/\zeta_V(z),\qquad S_t=R_C(O_t)^2R_D(O_t)^2.
 \tag{RDE3}
\]
All statements concern this one actual path. Conditioning its drift on its observation filtration gives the innovation Brownian motion and generator \(\mathscr L=\frac12\Delta_z+m\cdot\nabla_z\), where \(m=E_hs\), \(h_i=\sqrt{q_i}z_i\). Enlarging that filtration by the independently drawn original record preserves the innovation property.

Let \(p_t\) be the actual density and \(p^0_{C,t}\) the original induced-complement signal with zero signal and unchanged noise on deleted coordinates. For \(t>0\), the exact common-density identity remains
\[
 p_tS_t=e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
 \tag{RDE4}
\]
At zero time the actual law is the point mass at zero. Stopping or multiplying an integrand below does not redefine any of these densities.

For \(E=C,D\), zero-extend all complement quantities and set
\[
 \mathsf C=\operatorname{Cov}_h(s),\quad K_E=\widetilde{\operatorname{Cov}}_{E^c,h}(s),
 \quad d_E=m-m_E,\quad \Delta_E=\mathsf C-K_E,\quad d_+=d_C+d_D,
\]
\[
 W=M_C+M_D,\quad U=|d_C|^2+|d_D|^2,\quad V=|d_C-d_D|^2,\quad
 D=\|\Delta_C\|_{\rm HS}^2+\|\Delta_D\|_{\rm HS}^2.
 \tag{RDE5}
\]
Repeated \(C=D\) is counted twice in these sums. In particular the original target is
\[
 D_1(t)=E_{\Pi_0}E_{P_t}[S_tWD(O_t)].
 \tag{RDE6}
\]
The new theorem pays specified localized integrals of RDE6, not its full integral or a uniform instantaneous value.

## 2. Exact score energy, retaining the mixed contractions

The already scoped DSS all-real-field pair-covariance cap, finite ferromagnetic positive association, and zero-field domain comparison give
\[
 0\preceq\mathsf C,K_E\preceq\rho I,\qquad -\rho I\preceq\Delta_E\preceq\rho I.
 \tag{RDE7}
\]
Indeed their entries are between zero and \(A_{ij}\), so the quadratic form is bounded by \(|v|^{\mathsf T}A|v|\le\rho|v|^2\). This is no Loewner comparison with \(A\), no PSD deletion assertion, and no dimension-free Hilbert–Schmidt bound.

Because the squared norm of a full or induced Ising signal is constant, the corresponding posterior mean is harmonic for its own actual generator. Thus \(\mathscr Lm=0\), while \(\mathscr Lm_E=K_Ed_E\). Differentiation also gives \(\nabla d_E=\Delta_E\). Consequently
\[
 \mathscr Ld_E=-K_Ed_E,\qquad
 \mathscr LU=D-2\sum_{E=C,D}d_E^{\mathsf T}K_Ed_E,\qquad
 \nabla U=2v,\quad v=\Delta_Cd_C+\Delta_Dd_D.
 \tag{RDE8}
\]
For completeness, the own-generator assertion follows by applying the quotient rule to \(E_{0,U}[s_Ue^{z\cdot s_U}]/\zeta_U\): both numerator and denominator have Laplacian \(q(U)\) times themselves. Subtracting its own drift \(m_E\) from the actual drift \(m\) leaves \(K_Ed_E\). No complement output is used for the outer expectation.

The old RP/GL/OGM ratio calculation gives
\[
 \mathscr LS=S(-W+3U-2V),\qquad \nabla S=-2Sd_+.
 \tag{RDE9}
\]
It follows by \(\mathscr LR_E=-M_ER_E/2\), \(\nabla R_E=-R_Ed_E\), and the product rule. In particular the coefficient \(-2V\) is the same-output term; it is not lost by declaring the two records independent at positive time.

The full energy identity is
\[
 \boxed{\ \mathscr L(SU)=S\left[
 D-2\sum_Ed_E^{\mathsf T}K_Ed_E
 -4d_+\cdot(\Delta_Cd_C+\Delta_Dd_D)
 -WU+3U^2-2VU\right].\ }
 \tag{RDE10}
\]
The mixed coefficient is four: \(\nabla S\cdot\nabla U=-4Sd_+\cdot v\). No derivative of a moving covariance has been omitted; RDE10 instead differentiates the lower-order score energy, whose diffusion square is exactly the desired \(D\).

RDE7 gives \(|v|\le\rho\sqrt{2U}\), \(|d_+|\le\sqrt{2U}\), \(V\le2U\), and \(\sum_Ed_E^{\mathsf T}K_Ed_E\le\rho U\). Hence
\[
 |\nabla U|^2\le8\rho^2U,\qquad
 \mathscr L(SU)\ge S[D-(10\rho+W)U-U^2].
 \tag{RDE11}
\]
The error in this estimate vanishes when the scores vanish. It bounds the mixed contraction using the valid moving operator cap; it does not first replace it by an independent matrix-variance constant or bound \(D\) pointwise.

## 3. A stopped original-record budget

Fix \(K>0\) and \(0\le T<\infty\). For each original pair define, on the actual path,
\[
 \tau_K=\inf\{t\ge0:U(O_t)\ge K\},\qquad \inf\varnothing=\infty .
 \tag{RDE12}
\]
The initial scores vanish by global spin flip. Continuity gives \(U(O_{t\wedge\tau_K})\le K\). The stop is pair-dependent and is not a new field, rate, component law, or independent observation sample.

In particular a stopped expectation at a fixed time has marginal density \(p_t(z)S(z)\) multiplied by the actual conditional path factor \(P(\tau_K>t\mid O_t=z,C,D)\in[0,1]\). RDE4 is still its common-density factor. This conditional bridge factor is retained; it is not identified with an indicator determined by the terminal output alone.

Every martingale calculation below is justified in each fixed finite model before uniform estimates are taken. In normalized finite-spin notation \(Z_V(h)\ge Z_{E^c}(h)\): average the additional interactions and fields over independent fair deleted spins and use Jensen, conditional on complement spins. Thus \(R_E\le Z_V(0)/Z_{E^c}(0)<\infty\). Scores and all finite-order quotient derivatives are bounded for that model. On every finite time interval the stopped stochastic integrals used here are true martingales. These model-dependent preliminary bounds are not counted as uniform payments.

Let expectations in the next display be for a fixed pair under the unchanged actual path. From RDE9 and \(U<K\) before exit,
\[
 \begin{split}
 E S_{T\wedge\tau_K}&\le e^{3KT},\\
 \int_0^TE[1_{\{t<\tau_K\}}S_t]\,dt&\le Te^{3KT},\\
 \int_0^TE[1_{\{t<\tau_K\}}WS_t]\,dt
 &\le1+3KTe^{3KT}.
 \end{split}
 \tag{RDE13}
\]
For the first line, \(e^{-3K(t\wedge\tau_K)}S_{t\wedge\tau_K}\) is a nonnegative supermartingale. The second follows by domination by the stopped terminal value at each time. For the last line retain the exact stopped identity
\[
 \int_0^TE[1_{\{t<\tau_K\}}WS_t]\,dt
 =1-ES_{T\wedge\tau_K}
   +3\int_0^TE[1_{\{t<\tau_K\}}S_tU_t]\,dt
   -2\int_0^TE[1_{\{t<\tau_K\}}S_tV_t]\,dt .
 \tag{RDE14}
\]
Only after this equality are the nonpositive terminal and difference terms discarded. The killing by \(W\) pays the integral with \(W\); no upper bound on \(W\) is inserted.

Apply stopped Ito to RDE11, whose initial energy is zero. Bounds \(U\le K\), RDE13, and \(ES_\tau U_\tau\le Ke^{3KT}\), with the terminal time understood as \(T\wedge\tau_K\), give
\[
 \begin{split}
 \int_0^TE[1_{\{t<\tau_K\}}S_tD_t]\,dt
 &\le ES_\tau U_\tau
       +10\rho K\int_0^TE[1_{\{t<\tau_K\}}S_t]dt\\
 &\quad+K\int_0^TE[1_{\{t<\tau_K\}}WS_t]dt
       +K^2\int_0^TE[1_{\{t<\tau_K\}}S_t]dt\\
 &\le C_{\rho,K,T}:=
 K\left[1+e^{3KT}\{1+(10\rho+4K)T\}\right].
 \end{split}
 \tag{RDE15}
\]
This is uniform over all such finite models, all supported pairs, and all roots. It is a time-integrated estimate, not a pairwise instantaneous bound. At \(T=0\) the integral is zero; the displayed upper constant need not be sharp there.

Multiply by an arbitrary nonnegative static mark \(\Phi(k,C,D)\) and restore the complete original law:
\[
 \boxed{\ 
 \int_0^TE_{\Pi_0}E[1_{\{t<\tau_K\}}S_t\Phi D_t]\,dt
 \le C_{\rho,K,T}E_{\Pi_0}\Phi .\ }
 \tag{RDE16}
\]
Tonelli applies to the nonnegative integral. Nothing divides by or drops \(g\), changes the root weights, or replaces \(T_0\). In each finite graph the component space is finite; the same assertion also holds for nonnegative marks with finite mean in an original integer-current lift, by conditioning that mark on its component record. This is integration over its original conditional fiber, not resampling it in the observation.

## 4. Rare-label uniform integrability at a fixed score level

Let \(\mathcal A\) be any event in the original static record. Use \(\Phi=W1_{\mathcal A}\) in RDE16. This directly pays its localized contribution to RDE6:
\[
 \int_0^TE_{\Pi_0}E[
 1_{\{t<\tau_K\}}S_tW1_{\mathcal A}D_t]\,dt
 \le C_{\rho,K,T}E_{\Pi_0}[W1_{\mathcal A}].
 \tag{RDE17}
\]
The old GM/HM/DC second-mass budget, retained in PG1, is \(E M_C^2,E M_D^2\le14\) and \(E M_CM_D\le4\). Thus
\[
 E_{\Pi_0}W\le4,\quad E_{\Pi_0}W^2\le36,\qquad
 E_{\Pi_0}[W1_{\mathcal A}]\le6\sqrt{\Pi_0(\mathcal A)},\quad
 E_{\Pi_0}[W1_{\{W>L\}}]\le36/L.
 \tag{RDE18}
\]
These initial budgets keep their old proof premises and source credit. No new higher-cumulant theorem is proved or assumed in the diffusion argument. In particular RDE16 itself is valid before importing any numerical initial moment.

PG's source-active tensor restriction does not alter \(W\) or \(\Pi_0\): a supported original root component stays in its positive-coupling source block, and deletion differences on independent source-free blocks are zero. The observation and the full cap in RDE1 remain unchanged.

For \(\rho\le1\), RDE17–18 show that the localized integrated moving deletion energy is uniformly absolutely continuous in the original record law, with modulus \(6C_{1,K,T}\sqrt{\Pi_0(\mathcal A)}\). Its contribution from \(W>L\) is at most \(36C_{1,K,T}/L\). A rare original deletion record therefore has a quantitatively small integrated contribution on these actual stopped paths, even if its pointwise moving Hilbert–Schmidt difference is large.

This statement is about the measure on original records obtained by integrating the moving cost over time and actual paths. It does not assert uniform integrability in time of the instantaneous \(D_1(t)\), or uniform integrability after the stopping indicator is removed.

## 5. An explicit soft-localized version

The same calculation also gives a globally defined discounted integrand, without hard stopping. Set
\[
 H_t=S_t\exp\!\left(-3\int_0^tU_s\,ds\right).
 \tag{RDE19}
\]
The exact actual drift of \(H\) is \(-H(W+2V)\); its martingale coefficient is \(-2Hd_+\). Hence \(EH_T\le1\) and
\[
 \int_0^TE[H_t(W+2V_t)]dt=1-EH_T\le1 .
 \tag{RDE20}
\]
This coefficient three cancels the positive \(3U\) term in RDE9. It does not cancel or change the shared-output \(-2V\). The scalar factor is an explicit integrand discount, not a replacement probability or an unweighted claim.

For \(a>0\) use \(f_a(u)=1-e^{-au}\). Ito's formula and the same full mixed contraction give the drift of \(Hf_a(U)\) as
\[
 H\left[
 f_a'(U)\{D-2\sum_Ed_E^{\mathsf T}K_Ed_E-4d_+\cdot v\}
 +\tfrac12 f_a''(U)|\nabla U|^2
 -(W+2V)f_a(U)\right].
 \tag{RDE21}
\]
By RDE11 and \(aue^{-au}\le1/e\), this is at least
\[
 H\left[ae^{-aU}D-\frac{10\rho+4a\rho^2}{e}-(W+2V)\right].
 \tag{RDE22}
\]
Here the negative second-derivative term costs at most \(4a^2\rho^2Ue^{-aU}\), with its sign retained before estimating. Since \(0\le f_a\le1\), \(U_0=0\), and \(\int EH\le T\), integration and RDE20 prove
\[
 \boxed{\ 
 \int_0^TE_{\Pi_0}E[
 S_t e^{-3\int_0^tU_sds-aU_t}\Phi D_t]dt
 \le\left[\frac2a+\frac{10\rho/a+4\rho^2}{e}T\right]E_{\Pi_0}\Phi .
 \ }
 \tag{RDE23}
\]
Thus \(a=1,\rho\le1,\Phi=W1_{\mathcal A}\) costs only
\((2+14T/e)E_{\Pi_0}[W1_{\mathcal A}]\). This is another actual localized moving-square payment with the same rare-record modulus. There is no claim that the discount has a uniformly integrable reciprocal.

## 6. Exact unlocalized gap and relation to earlier work

RDE15–18 do not give the desired full integral by sending \(K\) to infinity: \(C_{\rho,K,T}\) grows with \(K\). For each fixed finite model \(\tau_K\to\infty\), but that is not a uniform limiting argument. The exact missing nonnegative part is
\[
 \mathcal E_K(T)=\int_0^T E_{\Pi_0}E[
 1_{\{\tau_K\le t\}}S_tWD_t]\,dt .
 \tag{RDE24}
\]
No volume-uniform bound or vanishing tail for RDE24 is supplied. Likewise, RDE23 cannot be converted into RDE6 by dropping its discount. At a fixed time its path factor is \(E[\exp(-3\int_0^tU_sds)\mid O_t=z,C,D]\), in addition to \(e^{-aU(z)}\); it is not replaced by a terminal-only weight. The original rates, current law, root sum, one Gram factor and density power \(-3\) survive both formulations of this gap.

The earlier CGMI checkpoint differentiates \(D_1\) itself and encounters third-tensor squares and mixed covariance derivatives. Here the lower-order score energy has diffusion square \(D\); its complete mixed term is RDE10. Stopping or the explicit path discount allows the mass killing to pay the record-weighted integral. This is the finite new statement, not a claim that the full CGMI closure has been obtained. The CGMI main and freeze are unchanged, including their historical zero-ticket status at author freeze; its subsequent designated review is a separate process.

GL22 already pays a forest score integral with a future mass discount. It does not state this general finite-graph stopped moving-square bound or the past score-exposure discount RDE19. OGM8–9 already perform the own-coordinate score absorption; the simpler proposed bounded-off-diagonal-fee continuation was recognized as that old mechanism and is not claimed here. CPH's cut-prior norm transfer and CCS's conditional score-operator multiplier are different inputs and are not used to remove RDE24. JVO still excludes a general independent conditional matrix-variance constant; the present calculation never assumes one.

In particular this work makes no geometric restriction that silently substitutes for the original critical boxes. Its localized conclusions apply on their finite original Gaussian approximants under their already verified full cap and adaptation. It supplies no infinite-volume path/record passage, no original positive fourth amplitude, no full linear exponential occupation window, and no general actual \(M_1\), signed, moving-tensor or conformal-limit conclusion.

## 7. Sources, personal reading and actual formation

The core diffusion calculation uses only the exact old RP/GL law, the already scoped all-real-field covariance cap, elementary Ito/product rules, and a new choice of score localization. Its extension to arbitrary initial marks is linear integration. General stochastic-energy localization is not claimed as a new probabilistic principle.

| Source | Personal reading in this phase and use |
|---|---|
| RP, root-pair-posterior-budget.md | Lines 1–235, complete returned range; definitions, RP1–8 and exact shared density. Not a new whole 266-LF read. |
| OGM, off-diagonal-gram-mass-payment.md | Lines 105–335; OGM6–10 covariance cap, correct generators and exact ratio drift. The old off-diagonal payment remains its author's work. |
| GL, gram-likelihood-forest-payment.md | Lines 185–330; exact distinction from GL18–22. Earlier scoped general-law reading retained; no new complete 330-LF read or forest-to-cycle extension. |
| CCS, conditional-component-score-covariance-checkpoint.md | Whole 167 LF in one complete output; comparison only. Its conditional operator estimate is not turned into a trace estimate here. |
| JVO | Whole 217 LF in one complete output; its variance obstruction remains a separate, narrower object. |
| CPH | Lines 1–245; comparison only, not a new complete read or an RDE premise. |
| Frozen CGMI checkpoint | Whole 191 LF in one complete output at the start of this continuation. No forming review was opened. |
| PG and old initial second moments | Previously completed personal whole-chain intake at fixed fa6fdeae29dc130681241f080832edcf9318a0b1 is retained. This phase reread main 1–150 from an identical cached body; PG1 expressly credits GM/HM for the constants used in RDE18. No new AM59/full-chain reading or ancestor vote is claimed. |
| DSS primary source | Reuse of the exact prior personally read official v3 Corollary 1.3 scope recorded in the completed TCI review: 48–81 and 263–267, with finite setup. No new whole-paper reading is claimed. |

Bounded textual deduplication searched only the named already published RNI/RSM/VMA/GCL and OGM bodies for stopping/localization terminology. RNI's proof-local stopping for an inverse-root moment is not this marked moving-square assertion. The filesystem searches were filename navigation or scoped text queries; they do not support a global priority claim. One broad early local filename/glob query returned snippets from old stored checker descriptions, but no program was opened for execution, evaluated, or adopted.

Root supplied only the question of rare original records and preservation of the actual law. Before final freeze it received a scope-only progress message about a stopped-path candidate, with no formulas or proof help requested. No future reviewer was selected or consulted. This author has the disclosed older QTM/QFM/GMR/CGE/DHT/FLE/BCX/WDM authorships and separate review roles, including TCI; those relations are not independence from the whole source chain. Neither root nor another agent contributed the new RDE derivation.

Only analytic mathematics and new scratch text/hash administration were used. Python, where used, ran through uv solely for administrative JSON/identities/time. There was no mathematical program, numerical/CAS check, old checker execution, AGENTS2 read, forming peer read, canonical/staging/peer write or remote write. All old objects are protected by the new source baseline and final guard. Final full self-reading of this main and its author freeze precedes formal handoff.
