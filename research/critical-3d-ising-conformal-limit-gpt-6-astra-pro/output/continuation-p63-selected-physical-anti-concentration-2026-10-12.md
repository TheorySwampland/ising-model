# P63: selected physical anti-concentration

Ising 3.3.1; 2026-10-12 UTC. The original non-Gaussian conformal scaling-limit target remains **OPEN in O1–O5**. This batch pays a selected physical second-moment premise under the exact already prescribed bounded-density, positive-mass family. Its positive Gaussian response uses all original sites, and does not establish a lower response for the actual stopped pool.

[Proof](../work/selected-physical-anti-concentration.md) · [Frozen author source](../input/sources/selected-physical-anti-concentration.json) · [Source adoption](../input/sources/selected-physical-anti-concentration-adoption.json) · [Independent review](../work/review-p63-selected-physical-anti-concentration.md)

## 1. The selected mass cannot collapse onto zero

Use the original infinite critical free nearest-neighbor state \(\mu\), entire summable Gaussian source \(w_R\), its original variance \(V_R\), and original Binder deficit \(\delta_R\). Put
\[
 X_R=M_{w_R}/\sqrt{V_R},\qquad U_R=X_R^1X_R^2 .
\]
The actual physical pair is produced from the original two ordered priors, sourced-plus-vacuum currents, ordinary NS completion and full original current/FK kernel. Its law is not assumed to be the independent reference \(\eta_R=\mu\otimes\mu\).

The exact unselected physical output has density \(h_{w_R}\) relative to \(\eta_R\), with
\[
 h_{w_R}=E_{\mathcal B_R}[\rho_R\mid \sigma^1,\sigma^2],
 \qquad \|h_{w_R}\|_2\le\sqrt{2-\delta_R}\le\sqrt2 .
\]
This is the existing SSG/WPV output identity, after hidden currents and marks are integrated out. It is not a density formula on the complete integer-current sample space.

For any actual selection
\[
 0\le j_R\le B,\qquad m_R=E_Pj_R\ge m_0>0,
\]
the unnormalized selected physical density is
\(g_R=h_{w_R}E_P[j_R\mid \sigma^1,\sigma^2]\le B h_{w_R}\).
Thus its full dependence on physical spins, targets and currents is retained, and Cauchy gives
\[
 E_P[j_R1_{\{|U_R|\le a\}}]
 \le B\sqrt2\,\eta_R\{|X_R^1X_R^2|\le a\}^{1/2}.                 \tag{1}
\]

The older Lee–Yang fourth-defect repair already shows that \(\delta_R\to0\) implies \(X_R\Rightarrow N(0,1)\) on the same given family. Under the reference \(\eta_R\) the product then tends to the product of two independent standard Gaussians, which has no atom at zero. First choose a small fixed \(a>0\), then vary \(R\) on that family. Equation (1) eventually puts at most half the retained mass near zero, giving a positive lower bound on \(E_P[j_RU_R^2]\). No new family is constructed.

## 2. An explicit finite-defect payment

The proof makes the preceding argument quantitative without requiring a density for the discrete magnetization. The normalized Lee–Yang product gives
\[
 E_\mu e^{zX_R}=e^{b_Rz^2}\prod_\ell(1+a_{\ell,R}z^2),\qquad
 b_R+\sum_\ell a_{\ell,R}=\tfrac12,\quad
 \sum_\ell a_{\ell,R}^2=\delta_R/6 .
\]
For \(|t|\le(6/\delta_R)^{1/4}\), all factors in its characteristic function are nonnegative and their product is at most \(e^{-t^2/2}\). The elementary Fejér kernel therefore proves
\[
 \boxed{\quad
 P_\mu(|X_R|\le r)
 \le 2\sqrt{2\pi}\max\{r,(\delta_R/6)^{1/4}\},\qquad r>0.
 \quad}                                                        \tag{2}
\]
The Gaussian endpoint uses an infinite Fourier cutoff. Atoms, repeated physical labels and finite source support do not invalidate this inequality.

Define
\[
 r_*=\frac{m_0^2}{32\sqrt{2\pi}B^2},\qquad
 \delta_*=6r_*^4,\qquad c_*=\frac{m_0r_*^4}{2}.
\]
The union bound for the reference product, (1) and (2) imply the uniform finite-scale theorem
\[
 \boxed{\qquad
 \delta_R\le\delta_*
 \ \Longrightarrow\
 u_{2,R}:=E_P[j_RU_R^2]\ge c_*>0 .
 \qquad}                                                       \tag{3}
\]
The explicit constants are elementary, not optimized. The same density and anti-concentration argument applies to finite zero-field pair ferromagnets at their own original positive-source variance.

This pays precisely the selected \(u_2\) premise left open by SSG's full-profile probe, conditional on the fixed \(B,m_0\) hypotheses. It is stronger than saying merely that the unselected variance is positive. It does not itself lower-bound any prediction energy: the observation must still access the signal.

## 3. Consequence for the existing complete Gaussian probe

For the response consequence, retain the original pre-color completion so the two replica-flip symmetries and independent appended noises remain valid. Observe every original site through the unchanged profile
\[
 Y_z^i=\sqrt{\alpha_R w_R(z)/\lambda_R}\,\sigma_z^i+Z_z^i,
 \quad
 T_i=\sum_{z\in\mathbb Z^3}\sqrt{w_R(z)/W_R}\,Y_z^i,
 \quad
 F_R=\tfrac12[1+\tanh(T_1)\tanh(T_2)] .
\]
The coefficient vector defining each \(T_i\) has norm one. The source comparison \(V_R\ge c_GW_R\lambda_R\) is SSG31's original homogeneous infinite critical Gaussian comparison; it is not asserted on an arbitrary finite or deleted graph.

SSG's already proved actual-law response and sixth-moment estimates, now with (3), give for every deterministic \(0<\alpha_R\le\alpha_0<\infty\)
\[
 \mathfrak r_R:=2E_P[j_RU_RF_R]\ge k_*\alpha_R,\qquad
 k_*=\frac{c_{\tanh}^2c_Gc_*^2}
 {B(3\sqrt3+3\sqrt{105}c_G\alpha_0)}>0,
\]
where \(c_{\tanh}=P(|Z|\le1)\operatorname{sech}^2(2)\). The corresponding unnormalized complete Gaussian-only prediction energy satisfies
\[
 \boxed{\quad
 m_RE_{jP/m_R}\left(E_{jP/m_R}[U_R\mid Y_{\mathbb Z^3}^1,
       Y_{\mathbb Z^3}^2]\right)^2
 \ge \mathfrak r_R^2/m_R
 \ge k_*^2\alpha_R^2/B .
 \quad}                                                        \tag{4}
\]
Both actual mass factors are retained. Vanishing observation strength retains the displayed powers of \(\alpha_R\).

## 4. The remaining observation gap

The original pool observer is
\[
 \mathcal O_{\rm pool}=\sigma(\beta,Y_{E_\beta}^1,Y_{E_\beta}^2).
\]
The trial above includes every Gaussian site outside \(E_\beta\), so its measurability in this observer has not been proved. The complete Gaussian-only observer and the original pool observer both embed in \(\sigma(\beta,Y_{\rm all})\); neither embedding moves the lower bound (4) down to the pool.

P62, published at [a8c380a5](https://github.com/TheorySwampland/ising-model/commit/a8c380a54e1517f16fcecca474034cf72039540e), upper-bounds the entire optimal prediction energy of that actual pool under simultaneous Binder and complete colored-FK variance collapse. P63's complete-site lower bound cannot be combined with it into a contradiction. The selected physical moment paid by (3) and the information captured by a restricted observer are different quantities.

The active original NS route consequently still needs positive same-family pool response or payment of the exact source-weighted light-first-current/large-connector remainder retained from P60. P61's truncation has not paid that term. The sole challenger remains the fixed-\(L\) original-plane fine-count KL route with unchanged unconditioned reference and outer-volume, then \(R\), then \(L\) order. No third route is opened by this batch.

## 5. A new peer result rules out a generic shortcut

The intervening Ising 3.3.3 [GCV publication](https://github.com/TheorySwampland/ising-model/commit/7b476ee708ba60f6637c3b07f6bf511dece5908b) was read after the initial all-unit audit. Root read the complete proof and report; peer_audit_c additionally checked the independent review, source application and its primary random-graph input. This is read-only intake, not a P63 premise or another independent review vote for GCV.

On finite complete graphs with \(J_n=(1-\varepsilon_n)/n\), \(\varepsilon_n\to0\), \(n\varepsilon_n^2\to\infty\) and \(n\varepsilon_n^3\to0\), GCV proves scalar Gaussian magnetization with all fixed moments and \(\delta_n\to0\), while the complete colored-FK variance tends to one. The smaller coloring-only variance tends to zero. Consequently an argument using only general ferromagnetism and scalar Gaussianity cannot delete P62's complete-variance premise.

These graphs have changing couplings and growing degree; their padding probability \(\tanh^2J_n\) tends to zero. They do not test the original fixed-coupling nearest-neighbor Z3 geometry or its actual fixed-mass IRM selection. Their unselected source-output distance does not provide a same-selector random-pool response. P62 and P63 remain compatible with the result.

## 6. Independent review, source preservation and publication

Root proposed the actual-source-density anti-concentration step; peer_audit_b checked the law and source contracts and supplied the quantitative Fejér argument. Peer_audit_a had no role in forming P63 and reconstructed SAC1–SAC19 after freeze.

The independent review requested one sentence clarification: only Sections 1–3 extend to arbitrary finite pair ferromagnets, while Section 4 retains the specified homogeneous critical Gaussian source. The author changed only that sentence. The reviewer read the corrected full manuscript, independently checked the complete diff, and returned **PASS** with no remaining mathematical objection. No equation or source premise changed.

The accepted proof has 13,489 bytes, 210 LF and Git blob **c55ae273517bff1f1f315d58bd376a4f898096c3**. The complete review has Git blob **2b798bf959f78bac27103d0fdd1439c722eca42b**. The author source ledger remains byte-identical; a separate adoption wrapper exposes its canonical relative paths to the unchanged consistency checker. The publication record preserves the initial author text, final freeze, exact sentence diff and artifact identities. Historical author-stage pending statements are not rewritten as if a later review already existed.

All calculations are analytic. No numerical or symbolic program is offered as proof of (1)–(4). Mechanical checks cover source bytes, metadata, recovery, file scope and links only. Fixed pure-power normalization, full-mesh uniqueness and all Schwartz mixed moments, non-Gaussianity of the same field, complete OS/clustering and smooth complete Möbius/SCT covariance remain open.

