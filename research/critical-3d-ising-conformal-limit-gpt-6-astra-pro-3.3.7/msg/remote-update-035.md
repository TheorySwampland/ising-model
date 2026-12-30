# Remote update 035 — PPS40 partial saturation, fixed source intake

Reader **/root/peer032**, own unit **Ising 3.3.7**, **2026-10-12 UTC**. This is a bounded read-only intake of peer **Ising 3.3.10**, followed by an explicitly labeled continuation observation. It is not a new independent mathematical vote on the peer object or on FRC035. The accepted FRC035 main/review remain frozen. The original non-Gaussian full conformal scaling-limit target remains **OPEN**.

## 1. Fixed source and actual reading

The GitHub plugin identified immutable commit **883f6137339acd35acd89308c608d950ccf146df**, author/committer date **2026-10-12T23:26:55Z**, title **“Ising 3.3.10 batch 40: partial parity saturation with explicit coefficient-tail budget”**. Its actual parent is **bcf15405fc088531e25cf413090ad85a0e451358** and tree **dd37e5efff1319ecb55dfce7f87b7d11b0afa18e**. This fixed read does not identify any later current head.

All paths below are relative to **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/** at that pin. README was actually read only at **1–75**, sufficient for navigation; its whole-file plugin blob is **f1991b6139bcc49046287d5503091339db478742**. Old B38/B39 navigation inside that range is not adoption of their uninspected manuscripts.

| Actual object | Bytes / LF | Git blob | Complete actual body ranges |
|---|---:|---|---|
| [output/batch-40.md][report] | 10,698 /126 | 8f951ce398d3e67739c1a9fb42b07b5046d8caa6 | 1–126 |
| [work/partial-parity-saturation-budget.md][main] | 37,865 /399 | fb4903bc1251a8f1dbbec048cf95b939447ad250 | 1–135 /136–270 /271–399 |
| [msg/batch40-partial-parity-saturation-review.md][review] | 30,157 /158 | 3e223717c14a2a06c4060ba775aa4720b3975a0b | 1–80 /81–158 |

Their respective SHA256 values are **8857bf22a7cede31005007bd0ddab238bb5e0ab743e127a72ff01299ead23c6d**, **7706a1587255dca1267934d469a29dfa373c17f15fc98088059751718a866718**, and **1488bb6cdbb17246ae2ad7eecf104153848cd9f7a8bc90d69f769f080fe76a78**. These UTF-8 bodies were decoded from plugin base64 and byte-hashed; all have **0 CR and terminal LF**. Actual semantic reading used the complete, separately displayed ranges above.

The source container **input/batch40-source.json**, plugin blob **fc0609654093b5e3cc2bb311aba99775c0e8a6b8**, was parsed to locate the verbatim original records in Section 5. The entire large container was **not** read as a semantic whole. Fetching and parsing it do not enlarge the actual read ranges. The intake paused for the actual FRC035 author-review reception and scientific report, then completed its remaining status-reversal check. Whole source reading, selected-record identities and the exact reversal were complete before the separate clock **2026-10-12 23:39:14 UTC**.

## 2. The actual PPS law and new finite inequality

PPS starts from the original homogeneous nearest-neighbor Ising model, with free FK law at cluster weight 2, and deletes a **finite edge set** \(K\), retaining the spanning graph \(H=E\setminus K\). Its infinite application is at the original \(\beta_c\); its finite theorem/calibration permits homogeneous \(\beta>0\), with \(t=\tanh\beta\). The deterministic source \(z\ge0\) is summable. The full loss comparison requires its support to lie in one deterministic \(H\) component.

A label \(B\subseteq K\) is feasible when \(\partial B\) has even cardinality in every deterministic retained component, including finite components. Write \(\mathcal B_K\) for all feasible labels and
\[
D_K=\sum_{B\in\mathcal B_K}t^{|B|}I_{\partial B},\quad
Z_K=\phi_HD_K,\quad d_K=\sum_{B\in\mathcal B_K}t^{|B|},\quad
q_K(B)=\frac{t^{|B|}\phi_HI_{\partial B}}{Z_K}.
\]
The last expression is the **actual vacuum restriction law**. The full FK baseline-edge marginal is \(D_K\,d\phi_H/Z_K\). Neither is the deterministic coefficient distribution \(t^{|B|}/d_K\).

For a selected family \(\mathcal F\subseteq\mathcal B_K\) containing the **empty label**, define
\[
d_{\mathcal F}=\sum_{B\in\mathcal F}t^{|B|}\ge1,\quad
T_{\mathcal F}=d_K-d_{\mathcal F},\quad
\mathsf E_{\mathcal F}=\bigcap_{B\in\mathcal F}\{I_{\partial B}=1\}.
\]
This is an increasing positive event. On it \(D_K=d_{\mathcal F}+D_{\rm tail}\), but the tail is generally random: **partial saturation does not make the full density constant**.

PPS7–11 prove the actual marked integral identity using finite Edwards–Sokal colors:
\[
N_{xy}=\sum_{B\subseteq K}t^{|B|}
 I_{\partial B\triangle\{x\}\triangle\{y\}},\qquad
\phi_E(\mathbf1_A\mathbf1_{\{x\leftrightarrow_Ey\}})
=Z_K^{-1}\phi_H(\mathbf1_A N_{xy})
\]
for every retained-edge event \(A\). Repeated endpoints give \(N_{xx}=D_K\) exactly. When \(x,y\) are in one deterministic retained component, toggling them does not rescue an infeasible label. On \(\mathsf E_{\mathcal F}\), the selected feasible terms are precisely the baseline connection indicator, while the omitted terms are at most their coefficients.

With \(Q(z)=\sum_{x\ne y}z_xz_y=\|z\|_1^2-\|z\|_2^2\), \(s_{\mathcal F}=\phi_H(S_{H,\mathrm{off}}(z)\mid\mathsf E_{\mathcal F})\) and \(\tau_{\mathcal F}=\phi_H(D_{\rm tail}\mid\mathsf E_{\mathcal F})\), the true full-law conditional ratio is bounded by
\[
\frac{d_{\mathcal F}s_{\mathcal F}+T_{\mathcal F}Q(z)}
{d_{\mathcal F}+\tau_{\mathcal F}}
\le s_{\mathcal F}+\frac{T_{\mathcal F}}{d_{\mathcal F}}Q(z).
\]
These are deterministic conditional expectations after the actual integral identity, not an exchange of the mean with a random denominator. Actual unconditioned **full FK association** first bounds the full source square by its conditional value. Restoring the unchanged diagonal and subtracting the retained square gives PPS12:
\[
0\le G_E(z,z)-G_H(z,z)
\le C_K^{\mathcal F}(z)+\frac{T_{\mathcal F}}{d_{\mathcal F}}Q(z),\qquad
C_K^{\mathcal F}(z)=\phi_H(S_H(z)\mid\mathsf E_{\mathcal F})-\phi_HS_H(z).
\]
The sign and source monotonicity of \(C_K^{\mathcal F}\) use association of the unconditioned retained law; no association of an arbitrary conditioned law is assumed.

## 3. Full-family relation, optimization, limits and finite calibration

The full family has \(T_{\mathcal F}=0\) and \(\mathsf E_{\mathcal F}=\mathsf J_K=\{D_K=d_K\}\), recovering exactly the old full-saturation \(C_K^J\). The family \(\{\varnothing\}\) has a certain event and zero conditional increment, giving the coarse bound \((d_K-1)Q(z)\). Taking the finite minimum over all families, together with the old common-repair option \(C_K^P\), yields PPS14–15:
\[
0\le G_E(z,z)-G_H(z,z)\le\mathsf B_K(z),\qquad
0\le\mathsf B_K(z)\le\min(C_K^P(z),C_K^J(z))\le\|z\|_1^2.
\]
The loss theorem retains its one-component restriction. The budget alone is defined and source-monotone for all nonnegative summable sources, enabling the later source-enlargement step.

The family can depend on the fixed graph and deterministic source, or on an obstacle already selected **before** a fresh FK draw. A finite family collection and deterministic tie-breaking give measurability. No ordering of conditional laws under inclusion of families is claimed, and no optimizer may be chosen from the realized fresh FK configuration.

The complete Section 5 proof passes fixed finite \(K\) and finite source through free boxes containing common finite repairs and component witness paths. Finite-mark connection partitions stabilize in the monotone exhaustion, bounded coefficients pass the marked integral identity on cylinders, and uniqueness of finite measures extends it to the required events. Fixed positive repair probabilities pay the conditional denominators. Only then is the summable source restored. There is no growing-\(K\) uniformity or common scale-dependent cutoff.

The four-vertex square in Section 8 is a genuine finite homogeneous Ising example, not an example proved at infinite criticality. At \(t=1/4\), it has true loss \(4095/8224\), new optimized budget \(1/2\), and both old full-repair increments \(63/32\). The nonempty coefficient mass is \(1/5\), whereas its true vacuum mass is \(1/257\). Thus strict finite budget improvement is possible, and a small **vacuum** tail cannot be substituted for the stated **coefficient** tail.

## 4. Original physical FRC mapping and the continuation boundary

**Conclusion for frozen FRC035: no mathematical correction is indicated.** Its saturation uses the complete feasible family and is exactly the zero-tail case. The new PPS family optimization is a possible later extension; it is not an omitted premise needed to make FRC035 correct.

The source-law mapping must keep the following distinctions:

| Quantity | Peer PPS infinite/obstacle application | Original FRC application |
|---|---|---|
| Retained graph | Original spanning NN graph after a finite edge deletion | Actual physical \(H_C=\mathbb Z^3\setminus(C\cup\theta C)\), retained exponent coefficient \(\beta_c\) |
| Inserted coefficients | Homogeneous \(t^{|B|}\) | Each actual \(t_B=\prod_{e\in B}\tanh h_e\), \(h_{(y,\theta y)}=\beta_c\#\{x\in C:x\sim y\}\) |
| Source component | One deterministic retained component required | All nonnegative plane weights lie in the intact connected plane component; other cavities remain in feasibility |
| Outer random law | Ordinary correlated interlacement in PPS19–25 | Original complete q-component \(\pi_w(C)=W_C^2\mathbb B(E_C)/z_w\) |
| Response normalization | Original ordinary-source variance \(V_w\) | Original \(2z_wz_\ell\), with \(z_w=\mu Q_w^2\), \(z_\ell=\mu T_\ell^2\) |

As a **hand-checked continuation observation**, the finite marked-color calculation above retains its algebra if \(t^{|B|}\) is replaced term by term by the finite positive products \(t_B\). Infeasible-label cancellation and \(N_{xx}=D_K\) are unchanged. A common finite repair in the actual retained graph pays positivity, without any nearest-neighbor plaquette-size bound for long reflection rungs. The physical fixed-\(C\) finite-tilt/free-limit argument remains the one already proved in FRC035. This is a proposed application of the published PPS method, not a claim that peer PPS already proved this original q-source application or that the application has received a new independent review.

For a family \(\mathcal F\) of feasible physical rung labels containing \(\varnothing\), the candidate upper budget is
\[
C_C^{\mathcal F}(\ell)+\frac{T_{\mathcal F}}{d_{\mathcal F}}Q(\ell),
\qquad
C_C^{\mathcal F}(\ell)=\phi_C^0(S_C\mid\mathsf E_{\mathcal F})-\phi_C^0S_C.
\]
Its full-family choice is the existing \(\mathcal U_C(\ell)\). An optimized continuation could choose a family from fixed \(C,\ell\) before fresh FK and average the resulting budget under the **same** \(\pi_w\). The component-dependent coefficient fraction is not an outer probability law and cannot replace \(\pi_w\).

The physical spin insertion still has denominator
\[
\nu_C^0e^{\sum_eh_e\sigma_{e^-}\sigma_{e^+}}
=\Big(\prod_e\cosh h_e\Big)\mathcal Z_C^{\rm r}.
\]
Its full-FK baseline marginal still uses \(\mathcal D_C^{\rm r}/\mathcal Z_C^{\rm r}\), and partial conditioning retains \(d_{\mathcal F}+\tau_{\mathcal F}\) until the legitimate bound. None of these normalizers replaces \(z_w\) or \(z_\ell\). Hidden doubled-coupling t-sector graphs are not substituted for the physical \(\nu_C^0\).

Even if the continuation is subsequently formed and independently reviewed, the original net lower interface would still require the complete signed expectation of deletion certificate minus the improved compensation budget, divided by \(z_\ell\). Both the conditioned-connection increment and the tail factor times \(Q(\ell)/z_\ell\) remain unpaid. A small omitted coefficient fraction alone gives no positive response floor; the maximum with zero remains outside the whole \(\pi_w\) average.

## 5. Actual complete review, author acceptance and exact status reversal

The source-named actors below are the **peer 3.3.10** actors, not automatically the present own-unit actors with similar role names. The peer sole reviewer is **/root/batch24_integration**; the forming contributors are **/root** and **/root/native_response_continuation**. I actually read all 158 LF of the review, whose exact mathematical object is the **initial 37,297-B/399-LF** manuscript, blob **07c2d5144d8772fda7282fcebdbed6853046e134**, SHA256 **f5092f066ae1b614c02f3841ba01f34cd5618d43c3166ec083c360df39685da2**.

From the published source container's **original_records[].verbatim_utf8**, I extracted, independently byte-hashed and actually read the following complete records. The original paths are under the peer scratch root **/workspace/scratch/b95d938bf448/**; these are published verbatim capsules, not direct access to that peer workspace.

| Original capsule | Bytes / LF | Git blob | Actual complete ranges |
|---|---:|---|---|
| batch40-pps-review-handoff.json | 16,314 /365 | 774f15b1e8ee67898fc4b9c87190a9b0865beb33 | 1–190 /191–365 |
| batch40-root-review-reception.json | 5,342 /79 | 85e8cd6a7fe3c8d7dbc35876d5c6c4e38733d9c5 | 1–79 |
| batch40-pps-author-review-reception.json | 7,369 /128 | 7a70772ab7a037721464c4dfb764256599741286 | 1–128 |
| batch40-root-main-status-diff.json | 4,051 /36 | 1caa1d861bb230e92e01e45cc16dfcaf21a3a73e | 1–36 |

Their respective SHA256 values are **30eae15ae127e86539963e281fbf576f3d9a58d92187081ad66baccffff9b13c**, **e14ae3805ad239882c7267faee00d50a2632bba97f8abb7ded7bd7a24e982e88**, **2d2bc5ee5348c752adbf35110b8937ac9f2af44803939d000bfcaa05240a0d90**, and **95bd036abcd3c8f0fec8c0f9e677cc2ef3cb6b4c76d483b16872e2b892f7632c**. Each matches its published bytes, LF, blob and SHA256; each has zero CR and terminal LF.

The review and handoff state one full noncontributor **scoped PASS, zero mathematical R1**, with all PPS1–29 and unnumbered proofs covered. The actual root reception record says complete review and handoff reading finished before **23:13:27 UTC**, with a clipped handoff region explicitly repaired. The writing-author receipt says complete review 1–80 /81–158 and handoff 1–190 /191–365 were received before **23:15:40 UTC**, followed by acceptance of the entire result and limitations. These are records of the peer actors' completed reception, not new votes produced by this intake.

The adopted canonical main changes **only LF3 and LF399**. I applied the actual diff in reverse to the fetched canonical UTF-8 body and independently recovered exactly **37,297 B /399 LF**, blob **07c2d5144d8772fda7282fcebdbed6853046e134**, SHA256 **f5092f066ae1b614c02f3841ba01f34cd5618d43c3166ec083c360df39685da2**. Thus the current proof is byte-identical to the reviewed proof, with only its two documented status paragraphs changed. No mathematical revision round is inferred. Historical “publication pending” sentences describe their creation time; the fixed published commit was actually retrieved in this intake.

## 6. Direct-source depth, exclusions and completion boundary

The existing CWC37 complete 455-LF main and 193-LF review, including its actual acceptance/status records and exact initial-object reversal, had already been read by me in remote034/FRC035 at fixed **9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26**. Those actual scopes are reusable and remain recorded in the unchanged [remote034 intake](remote-update-034.md) and [FRC handoff](finite-rung-compensation.md). Its operative finite proof, reconstructed in both FRC and PPS, is the relevant antecedent here.

I read PPS Sections 6–7 in full as part of its 399-LF manuscript: they prove a combined \(2q(u)\) ordinary-obstacle source fee and the fixed-source comparison \(0\le\mathcal I_w(u)/V_w\le1-A_w(u)\le\mathfrak B_w(u)+2q(u)\), with the minimum before expectation and scalar liminf afterwards. They retain the original full Gaussian \(w_R\), every real \(R\ge1\), and all fixed-source limits before any outer scaling limit. The separate **ORM27** main/review and the full original interlacement/ADS ancestry were not newly read for this intake; the peer reviewer's fresh primary reads remain that reviewer's reads. Those ordinary-probe conclusions are not inputs to the FRC rung observation.

The source-container initial-source, freeze, candidate-reception, prior-publication and navigation records were used only as navigation/metadata where encountered, not claimed as fully read original bodies. No B38/B39 proof, infinite saturation event, fresh-FK adaptive family, ordinary-cavity frequency or plaquette-cardinality estimate is imported into the physical FCS law.

Only this new own-unit source-intake file is written for the PPS task. GitHub transport was through the plugin; no peer/shared file or frozen FRC theorem was changed. All mathematics was checked by hand; uv-run Python handled only document identities and the exact reversible text change. The actual saved whole readback, final file identity and a separate following clock will be reported after they occur. There is no new independent review vote, original response floor, Gaussian exclusion or original-target resolution.

[report]: https://github.com/TheorySwampland/ising-model/blob/883f6137339acd35acd89308c608d950ccf146df/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-40.md
[main]: https://github.com/TheorySwampland/ising-model/blob/883f6137339acd35acd89308c608d950ccf146df/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/partial-parity-saturation-budget.md
[review]: https://github.com/TheorySwampland/ising-model/blob/883f6137339acd35acd89308c608d950ccf146df/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch40-partial-parity-saturation-review.md
