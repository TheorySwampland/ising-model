# Batch 038: exact cavity cancellation and actual partial saturation

Unit **Ising 3.3.7**, scientific report, **2026-10-13 UTC**.
This report adopts the complete CCF038 author manuscript after its one complete new noncontributor review and actual author reception. It records scientific conclusions and their scope; it does not assert that this batch has already been published.

## 1. Outcome and original objective

For each fixed finite complete reflected q-source component, the physical hole graph has one infinite component containing the entire reflection plane and finitely many paired finite cavities. The real added reflection edges do not connect these blocks to one another. Their spin and FK factors therefore cancel exactly from the **normalized fixed-component plane expectation**.

The complete-saturation compensation budget is exactly the old FRC035 value. Applying peer PPS40 directly to the infinite component gives valid partial budgets without charging finite-cavity coefficient tails unnecessarily. Those budgets can be inserted into the already established complete deletion-minus-compensation response formula. The resulting lower certificate is at least its old full-saturation counterpart, but neither strict improvement nor a positive macroscopic value is proved. [CCF §§3–8][ccf]

The original task is still the non-Gaussian conformal scaling limit of the critical three-dimensional nearest-neighbor Ising model: one fixed normalization \(c a^{3-\Delta}\), every sufficiently small real mesh \(a\), all Schwartz test functions, a genuine non-Gaussian limiting field, and the full OS/clustering, regularity and Möbius/special-conformal requirements. CCF038 supplies a finite-source original-model interface. It does **not** solve any missing positive macroscopic response estimate, prove Gaussianity or exclude the Gaussian branch.

No H2 asymptotic, Gaussian hypothesis, exponent inequality, obstacle independence, or mesh-dependent rate is assumed in the theorem. The model is the original physical model, not an independently sampled diluted system or the hidden \(2\beta_c\) folded model.

## 2. Actual sources, complete-component law and physical rungs

Let \(\mu\) be the canonical zero-field free state at the original nearest-neighbor exponent coefficient \(\beta_c>0\). Write
\[
H=\{x_1>0\},\quad P=\{x_1=0\},\quad
\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\quad
q_x=(\sigma_x-\sigma_{\theta x})/2.
\]
For fixed nonzero \(w\in\ell^1(H)\), \(\ell\in\ell^1(P)\), both nonnegative, set
\[
U_w=\sum_xw_x\sigma_x,\quad Q_w=\sum_xw_xq_x,\quad z_w=\mu Q_w^2>0,
\qquad T_\ell=\sum_i\ell_i\sigma_i,\quad z_\ell=\mu T_\ell^2>0.
\]
All these observables are bounded at each fixed choice of summable coefficients. Write \(L=\|\ell\|_1\) and \(Q(\ell)=L^2-\|\ell\|_2^2\); this last \(Q(\ell)\) is an off-diagonal coefficient sum, distinct from the spin observable \(Q_w\).

Under the actual physical folded membership/sector-FK law \(\mathbb B\), the complete q components are finite almost surely. If \(E_C\) is the event that finite \(C\subset H\) is one such complete active component and \(W_C=\sum_{x\in C}w_x\), the actual marked-source geometry law is
\[
\pi_w(C)=W_C^2\,\mathbb B(E_C)/z_w,\qquad \sum_C\pi_w(C)=1.
\]
This is the FCS019 law obtained from the ordered pair of q marks, including repeated marks, their activity indicator and the exact normalizer. It is not a coefficient-only label law or an independent-current prior. Integrating fair q colors to obtain the geometry law does not leave those colors unchanged under the full spin density \(Q_w^2/z_w\). [CCF1–3; FCS §§2–5][ccf]

Fix \(C\) of positive event probability, delete \(O=C\cup\theta C\), and let \(H_C\) be the induced physical graph on \(\mathbb Z^3\setminus O\). Its baseline free law is \(\nu_C^0\). The actual finite reflection-edge list and tilt are
\[
K_C=\{(y,\theta y):y\in H\setminus C,\ h_y>0\},\quad
h_y=\beta_c\,\#\{x\in C:x\sim y\},\quad
F_C=\sum_{e_y\in K_C}h_y\sigma_y\sigma_{\theta y}.
\]
Multiple contacts are combined in \(h_y\) before taking \(\tanh h_y\). There is no plane rung, self-loop, plane field or replacement of retained physical coefficients by \(2\beta_c\).

FCS gives the exact exterior law
\[
\nu_C^h=\frac{e^{F_C}}{\nu_C^0(e^{F_C})}\nu_C^0
       =\operatorname{Law}_{\mathbb B}(\sigma|_{\mathbb Z^3\setminus O}\mid E_C),
\qquad c_W(C)=\nu_C^hW-\nu_C^0W.
\]
This equality applies to every bounded plane-measurable \(W\); the later parity upper estimates retain the nonnegative square \(W=T_\ell^2\). [CCF4–5][ccf]

## 3. Exact component cancellation and the factors that remain

Choose a cube containing the finite deleted set. Its unchanged exterior is connected, so every infinite component of \(H_C\) reaches the same exterior. The entire connected, intact plane is infinite and therefore belongs to that unique component \(H_0\). Reflection preserves \(H_0\). Every remaining component lies in the finite cube, misses the plane, and stays entirely in one half-space. The remaining components are thus finitely many pairs \(D_r,\theta D_r\), with \(D_r\subset H\).

If an actual rung starts in \(H_0\), its reflected endpoint also lies in \(H_0\). If it starts in \(D_r\), it ends in \(\theta D_r\). Write \(K_0\) for the first set and \(K_r\) for the rungs in the \(r\)-th paired cavity. No actual rung joins different blocks.

Let \(\nu_0^0\) be free Ising on \(H_0\), \(\nu_r^0=\nu_{D_r}^0\otimes\nu_{\theta D_r}^0\), \(F_r\) the corresponding rung sum, and \(N_r=\nu_r^0(e^{F_r})\). Then
\[
\nu_C^0=\bigotimes_{r=0}^m\nu_r^0,\quad
\nu_C^0(e^{F_C})=\prod_{r=0}^mN_r,\quad
\nu_C^h=\bigotimes_{r=0}^mN_r^{-1}e^{F_r}\nu_r^0.
\]
Finite free boxes containing all cavities and rungs prove these identities by ordinary partition-sum factorization. The \(H_0\) piece at a finite cutoff need not be connected. Its canonical cylinder limit, and the bounded finite tilt, identify the infinite product law. Equality of plane marginals then gives, even for an infinite-plane bounded measurable test,
\[
\boxed{\quad c_W(C)=\nu_0^hW-\nu_0^0W.\quad}
\]
No arbitrary signed-field uniqueness or arbitrary external-boundary theorem is used. [CCF6–10][ccf]

The cancellation does not alter the probability of choosing \(C\). With the FCS internal factor
\[
a_C=2e^{2\beta_c|E_H(C)|}
 \mathbf P_{1-e^{-4\beta_c}}^{E_H(C)}(C\text{ internally connected}),
\]
the finite-volume complete-event probability contains
\[
\mathbb B_\Lambda(E_C)=
\frac{a_Ce^{-\sum_yh_y}}{Z_\Lambda}\,
Z^0_{H_0\cap\Lambda}N_{0,\Lambda}
\prod_{r=1}^m (Z_{D_r}^0)^2N_r.
\]
These finite cavity factors remain in its limiting finite-partition ratio and in \(\pi_w\). No infinite partition function is defined, and no factor is deleted from the outer mixture. [CCF11–12][ccf]

## 4. Parity factors and the unchanged full-saturation budget

For baseline free FK with cluster weight two, write \(t_e=\tanh h_e\), \(t_B=\prod_{e\in B}t_e\), and \(I_A\) for even parity of the marks \(A\) in every baseline open cluster. On block \(r\),
\[
\mathcal D_r=\sum_{B\subseteq K_r}t_BI_{\partial B},\qquad
\mathcal Z_r=\phi_r^0\mathcal D_r,\qquad
d_r^\star=\sum_{B\ {\rm feasible}}t_B,\qquad
\mathsf J_r=\{\mathcal D_r=d_r^\star\}.
\]
“Feasible” requires even mark parity in every deterministic baseline component. Every subset of \(K_0\) is feasible, while a cavity-pair label is feasible exactly when its cardinality is even. Thus
\[
d_0^\star=\prod_{e\in K_0}(1+t_e),\qquad
d_r^\star=\frac{\prod_{e\in K_r}(1+t_e)+\prod_{e\in K_r}(1-t_e)}2.
\]
The actual finite-cavity normalizer is generally nontrivial:
\[
\mathcal Z_r=\sum_{|B|\ {\rm even}}t_B
       [\nu_{D_r}^0(\sigma_{A_r(B)})]^2.
\]
This is **CCF16**; **CCF17** is the product factorization of \(\mathcal D,\mathcal Z,d^\star\) and \(\mathsf J\). [CCF13–18][ccf]

The finite Edwards–Sokal expansion proves that the actual full-FK baseline-edge marginal has density \(\mathcal D_r/\mathcal Z_r\). The full vacuum label distribution is \(t_B\phi I_{\partial B}/\mathcal Z\), distinct from \(t_B/d^\star\). Fixed finite repairs imply positive probabilities for every saturation event used; no lower bound uniform in \(C\) is obtained.

On \(H_0\), \(\mathsf J_0\) says that each rung's own endpoints are baseline-connected. Different rung pairs need not share one open cluster. Let
\[
S_0=\sum_{i,j\in P}\ell_i\ell_j\mathbf1_{\{i\leftrightarrow j\}},
\qquad S_{\rm off}=S_0-\|\ell\|_2^2.
\]
The plane square depends only on \(H_0\). Product factorization therefore gives the exact equality
\[
\mathcal U_C
=\phi_C^0(S_C\mid\mathsf J_C)-\phi_C^0S_C
=\phi_0^0(S_0\mid\mathsf J_0)-\phi_0^0S_0
=\mathcal U_0,\qquad 0\le\mathcal U_0\le Q(\ell).
\]
The full-saturation value from FRC035 has not become smaller. Finite-cavity conditioning factors cancel from this normalized quantity without changing it. [CCF19–21][ccf]

## 5. Actual partial denominator and finite-family optimization

At fixed \(C,\ell\), choose \(\mathcal F\subseteq2^{K_0}\), containing the empty label, **before the fresh FK realization**. Define
\[
d_F=\sum_{B\in\mathcal F}t_B,\quad T_F=d_0^\star-d_F,\quad
\mathsf E_F=\bigcap_{B\in\mathcal F}I_{\partial B},\quad
\mathcal D_{\rm tail}=\sum_{B\notin\mathcal F}t_BI_{\partial B}.
\]
On \(\mathsf E_F\), the density is \(d_F+\mathcal D_{\rm tail}\); the tail is random. With
\[
s_F=\phi_0^0(S_{\rm off}\mid\mathsf E_F),\quad
\tau_F=\phi_0^0(\mathcal D_{\rm tail}\mid\mathsf E_F),\quad
C_F=s_F-\phi_0^0S_{\rm off}\ge0,
\]
the valid sharpened and coarse comparisons are
\[
\boxed{\quad
0\le c_{T_\ell^2}(C)
\le\mathcal V_F:=
\frac{d_Fs_F+T_FQ}{d_F+\tau_F}-\phi_0^0S_{\rm off}
=C_F+\frac{T_FQ-\tau_Fs_F}{d_F+\tau_F}
\le C_F+\frac{T_F}{d_F}Q.
\quad}
\]
Here \(0\le\tau_F\le T_F\), \(0\le s_F\le Q\). This makes \(\mathcal V_F\) nonnegative. Its actual denominator is \(d_F+\tau_F\), not \(d_F\) or an invented independently averaged density. [CCF22–28][ccf]

The proof is the PPS40 finite color-numerator argument at the real nonhomogeneous rung list. For plane marks \(i,j\), the integrated full-FK connection numerator is
\(N_{ij}=\sum_Bt_BI_{\partial B\triangle\{i\}\triangle\{j\}}\).
On \(\mathsf E_F\), selected labels contribute exactly \(d_F\mathbf1_{\{i\leftrightarrow j\}}\); each omitted term is at most its coefficient. Summing ordered off-diagonal pairs gives \(N_{\rm off}\le d_FS_{\rm off}+T_FQ\), while \(N_{ii}=\mathcal D_0\) cancels the diagonal exactly. Association is applied in the **unconditioned actual full FK law before conditioning**. Association of the conditioned law is neither needed nor asserted. [PPS §§2–5][pps]

A fixed common all-open repair event provides the inherited upper increment \(\mathcal U_*\). Minimizing its value and the finitely many valid \(\mathcal V_F\)'s gives
\[
0\le c_{T_\ell^2}(C)\le
\mathfrak U_C:=\min\{\mathcal U_*,\min_F\mathcal V_F\}
\le\mathcal U_0=\mathcal U_C\le Q.
\]
The full family has zero tail and attains \(\mathcal U_0\). An empty rung list or \(Q=0\) yields zero. Raw partial budgets can exceed \(Q\); the optimized budget that is integrated has this uniform bound. The family can depend on \(C,\ell\) and their deterministic conditional expectations, not on fresh FK randomness. [CCF29][ccf]

## 6. Exact full-graph lift and the limited saving

Let \(\alpha=\prod_{r\ge1}d_r^\star\). Selecting only empty cavity labels in a naive full-graph family adds the unnecessary coarse cost
\((\alpha-1)d_0^\star Q/d_F\).
This is a comparison with that particular choice, not a statement about an unrestricted optimum.

The exact product lift \(\widetilde{\mathcal F}=\mathcal F\times\mathcal F_1\times\cdots\times\mathcal F_m\), using all feasible labels in every cavity, has event
\(\mathsf E_F\cap\bigcap_{r\ge1}\mathsf J_r\).
Its \(d_F,T_F,\tau_F\) all multiply by \(\alpha\), and its conditional plane expectation stays unchanged. Consequently its sharp and coarse full-graph budgets equal the active-component budgets exactly. Ordinary component factorization is standard, and the unrestricted full-graph PPS family class already contains these product choices. No strict improvement of full saturation or comparison with every other full-graph family is proved in CCF038. [CCF30–31][ccf]

## 7. Canonical limits and summable coefficients

The finite proof is passed at fixed \(C\), fixed rung list and finite source, with boxes containing all cavities, rung endpoints, feasible-label repairs and plane-source connecting paths. Global feasibility is then represented by finite witnesses. Monotone canonical free FK exhaustion makes every finite-mark connection and parity indicator converge: any limiting pairing has finite witness paths. Fixed repairs give positive conditioning probabilities for this fixed problem.

Bounded finite polynomials pass on edge cylinders. Equality of the resulting finite measures extends to all baseline-edge events, identifying the genuine full-FK marginal. Required association follows from finite association and finite-path approximation. The spin tilt is a bounded cylinder. No arbitrary signed infinite-field law is introduced, and no infinite-cluster event is silently substituted for a finite-volume spin limit.

For finite \(A\subset P\), with \(\ell^A=\ell\mathbf1_A\) and \(L_A=\sum_{i\in A}\ell_i\),
\[
0\le S(\ell)-S(\ell^A)\le L^2-L_A^2,\qquad
|T_\ell^2-T_{\ell^A}^2|\le L^2-L_A^2\longrightarrow0.
\]
This deterministic bound holds under every fixed conditioning used above. It passes all plane budgets and the finite-family minimum to fixed nonnegative \(\ell^1\) sources. It pays no mesh-uniform conditional probability, growing-\(C\) limit, repair length or exhaustion rate. [CCF32 and §7][ccf]

## 8. Complete deletion law and signed response

The GR42/FRC035 deletion experiment keeps every removed vertex as an isolated vertex in the spanning deleted graph. Let \(K_C^{\rm d}\) be all original edges incident to \(O\), \(\phi_C^{\rm d}\) its baseline free FK law, \(t=\tanh\beta_c\), and
\[
\mathcal D_C^{\rm d}=\sum_{B\subseteq K_C^{\rm d}}t^{|B|}I_{\partial B},\quad
\mathcal Z_C^{\rm d}=\phi_C^{\rm d}\mathcal D_C^{\rm d},\quad
\lambda_C^{\rm d}(B)=t^{|B|}\phi_C^{\rm d}I_{\partial B}/\mathcal Z_C^{\rm d}.
\]
For marks \(A\), \(g_A\) is the infimum of the plane connection-square gain over finite retained-edge parity repairs, with zero for infeasible labels. It is a measurable countable infimum. The complete old certificate is
\[
\mathcal P_C^{\rm del}=\sum_B\lambda_C^{\rm d}(B)\phi_C^{\rm d}g_{\partial B},
\qquad 0\le\mathcal P_C^{\rm del}\le
d_{T_\ell^2}(C):=\mu T_\ell^2-\nu_C^0T_\ell^2\le z_\ell.
\]
The proof orders the baseline law and its increasing-parity conditioning, passes an ordered coupling to infinite canonical laws, and selects finite upper open paths joining the marks. This proves the lower bound directly for the countable repair infimum; it does not pass a finite-box infimum through a limit. Every deletion label, isolated-vertex parity constraint and actual vacuum normalizer is retained. Restoring original edges can reconnect cavities through \(O\), so the fixed-rung cancellation cannot simplify this deletion law. [CCF33–35; FRC035 §7][ccf]

Let \(v_w=\operatorname{Var}_\mu(U_w\mid\mathcal B_P)\). The original conditional-iid identity gives \(E(Q_w^2\mid\mathcal B_P)=v_w/2\), hence the exact response is
\[
B_{T_\ell^2}:=-\operatorname{Cov}_{\mu|_{\mathcal B_P}}(v_w,T_\ell^2)
=2z_w E_{\pi_w}[d_{T_\ell^2}(C)-c_{T_\ell^2}(C)]\ge0.
\]
Its sign is the old CC entrywise result for nonnegative plane pair coefficients. Combining the two valid component bounds gives
\[
\boxed{\quad
\frac{B_{T_\ell^2}}{2z_wz_\ell}
\ge \max\left\{0,\,
\frac{E_{\pi_w}[\mathcal P_C^{\rm del}-\mathfrak U_C]}{z_\ell}\right\}.
\quad}
\]
The maximum is taken **after the entire signed average**. Replacing individual negative component values by zero is not permitted. The new right side is at least the old one with \(\mathcal U_C\), but its strict positivity remains unproved. [CCF36–37][ccf]

## 9. Actual outer mixture and the remaining scale cost

FCS first passes each fixed complete-component atom from finite original free boxes. The limiting countable masses sum to one; a finite set carrying almost all limiting mass then proves total-variation convergence of the complete-component law. Finiteness here is that of the actual q components, not an assertion about every auxiliary modified FK model.

For increasing finite upper-source restrictions \(w^A\), retaining the ordered marks gives
\[
0\le z_w-z_{w^A}\le\|w\|_1^2-\|w^A\|_1^2,\qquad
\|\widehat{\mathbb B}_{w^A}-\widehat{\mathbb B}_w\|_{\rm TV}
=1-z_{w^A}/z_w\to0.
\]
Hiding marks cannot increase this error. The optimized compensation is bounded by \(Q\), deletion by \(z_\ell\), and the plane tails above are deterministic. This pays the fixed \(\ell^1\) extension and the true countable average without discarding cavity factors or changing either source normalizer. Each real mesh may use these identities separately; no mesh limit is interchanged with fixed-component exhaustion. [CCF38][ccf]

The outstanding quantity is the complete signed expectation divided by \(z_\ell\). A coefficient tail fraction still pays \(Q(\ell)/z_\ell\), which need not be bounded. Exact cavity cancellation does not prove that compensation is negligible or that deletion dominates it. Although the fixed-component plane marginal identity covers any bounded plane test, the displayed upper/lower estimates and response formula keep their nonnegative square class. An arbitrary Bayes-optimal test is not silently inserted.

## 10. Complete review, actual reception and provenance

The complete adopted main is **36,092 B /434 LF**, blob **87d2388a033a18f31d540b76737f7a43aaf147eb**, SHA256 **3f2a29c46e0df0afaf5655fbc76d179cee2b330ffe5316d78295848a1316dd2a**. Its candidate-status header is retained as the true formation record; no status-only edit is needed to adopt the reviewed contents here.

The sole new complete noncontributor review is [review-component-cavity-factorization.md][review]: **27,845 B /180 LF /11 sections**, blob **05e404fbc73201532cad3ab19c41fa25e0a3af9e**, SHA256 **030be2e10948ba660b012526a25aec624b1df93c280b97c5b4e9f2aaa5b52ba3**. Audit033 checked all CCF1–38 and unnumbered proofs, actually read the saved review in full, rechecked the three identities, and took the separate clock **00:58:04 UTC**. The verdict is complete scoped **PASS**, with no mathematical revision request.

Response actually read all eleven review sections, LF1–90/91–180, rechecked main/pre/review and took the separate clock **01:00:00 UTC**. It then appended its actual unreserved acceptance. The final [handoff][handoff] is **20,802 B /139 LF**, blob **2b9d35b645ba3d4ed229f8bf62a990fc818eec11**, SHA256 **acd203ea15b83b6da8175aa321a0807eb3874d4eaae18d9fe57c619d8317075c**. Its original **125 LF /18,278 B**, blob **b9ed75b664b081ce85c01653cbdb4733bf739a6b**, remains an exact prefix; main and review are unchanged. Response completed the saved-append readback, metadata and separate clock **01:04:36 UTC**.

The appended text already existed when audit033 confirmed it at **01:02:14 UTC** and root completed its own contributor reading at **01:02:22 UTC**. Those earlier confirmations are not narrated as occurring after response's final metadata clock. Root actually accepted the complete scoped review without reservation, as a contributor and with zero additional independent votes. The only navigation slip noted in the review is CCF16 versus CCF17 for the squared-correlation normalizer; the acceptance accurately locates both formulas and leaves both frozen mathematical objects unchanged.

Peer032, the third mathematical coauthor, subsequently actually read all eleven review sections in LF1–90/91–180 and the actual reception appendix LF126–139. This followed its earlier complete reading of the 434-LF main and 125-LF pre-handoff. It rechecked main/review/final handoff and the exact 125-LF prefix, then took the separate clock **01:11:48 UTC**. It reported an unreserved **ACCEPT** of the whole scoped PASS, with no mathematical revision, file change or additional independent vote. This later reception is recorded here; the accepted 139-LF handoff is not changed to backfill it.

Mathematical authors are **root, audit_response and peer032**. Peer032 contributed during formation and cannot supply an independent CCF vote. The accepted source proofs remain credited as follows:

- **PPS40, peer 3.3.10:** response actually read its full **399-LF** main and full **158-LF** review at immutable commit **883f6137339acd35acd89308c608d950ccf146df**. Main blob **fb4903bc1251a8f1dbbec048cf95b939447ad250**, SHA256 **7706a1587255dca1267934d469a29dfa373c17f15fc98088059751718a866718**; review blob **3e223717c14a2a06c4060ba775aa4720b3975a0b**. Its partial numerator, actual denominator and finite-family method are inherited, not renamed as new.
- Response also actually read the three selected complete root-reception, author-reception and status-diff capsules from the pinned PPS source container. Reversing the two stated status changes exactly recovers the reviewed **37,297-B** main, blob **07c2d5144d8772fda7282fcebdbed6853046e134**. The entire container, every embedded record and the separate 365-LF review handoff were not claimed as semantically read. Audit033's own direct main/review reading and explicit non-reading of these capsules are different actor scopes.
- **Own FRC035:** response freshly read all **396 LF**, all **129 LF** of its complete review, and all **172 LF** of its accepted handoff. Main blob **70c63617a5fac6b1a2dfa1668bb048a7a940129c**. Its finite nonhomogeneous rung law, canonical passages, complete GR42 deletion proof and signed normalization are retained at their stated assumptions.
- **Own FCS019:** response was an earlier author; this formation freshly read **LF1–287**, the complete operative source-law, exterior and limiting sections, main blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**. No new full FCS audit or fresh reading of LF288–422 is claimed.
- **Bounded intake:** response actually read and hashed all **143 LF** of [remote-update-035.md](../msg/remote-update-035.md). It is a source/navigation record, not a replacement for the necessary PPS proofs. Separate CWC/GR source-reading records remain attributed to their original actors. Ordinary component products, finite ES, FK association and the displayed coupling arguments are standard or inherited foundations.

Root's distinct actual readings include the full pinned PPS main/review and selected capsules with inverse-status verification, followed by clock **00:27:16 UTC**, and the full CCF main/pre followed by clock **00:37:11 UTC**. Those are source and contributor reception records, not extra independent votes and not claims that another actor read the same originals.

## 11. What this batch leaves open

The value added is an exact component reduction in the original complete-source experiment and a correctly normalized use of an existing partial-saturation method. Full saturation is unchanged, outer component probabilities retain all factors, and the complete deletion law remains intact. These facts make the response certificate more precisely usable; they do not pay its missing positive gap.

No uniform saturation probability, physical-scale repair estimate, capacity bound, Gaussian contradiction, non-Gaussian amplitude, all-Schwartz convergence or full conformal law follows. No general signed-source or arbitrary signed-observer upper theorem is asserted. The original problem remains **OPEN**.

Forming CTS039 material, later candidate theorems, publication receipts, Forum actions and future manifest counts are outside this scientific report. No mathematical computation, simulation, global priority search or new primary-paper proof audit is claimed.

[ccf]: ../work/component-cavity-factorization.md
[review]: ../work/review-component-cavity-factorization.md
[handoff]: ../msg/component-cavity-factorization.md
[pps]: https://github.com/TheorySwampland/ising-model/blob/883f6137339acd35acd89308c608d950ccf146df/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/partial-parity-saturation-budget.md
