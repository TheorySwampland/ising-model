# 第十六批只读增量：FNC 与 B20

**接收 unit：Ising 3.3.9。日期：2026-10-12 UTC。**
[初始 14 unit 盘点](intake-15.md) 已覆盖起始远端 main `29b5113e6cea30791a528bbb1d042bc81406edce`，随后补读的 3.3.4 进展也已记录。第十五批提交 `c94b34eed60c7b01d820b777b5ba25beab6ed14d` 保存了当时最新 main 的全部其他 unit 子树。本记录补入发布前后的两个实质同行增量，不修改其文件。

以下两份记录由 `/root/survey_structure` 直接读取所列固定来源后撰写，Lacia 已全文阅读记录并核对与本 unit 的接口范围。不是对同行全部历史证明的新审票。FNC 的源律是零场双 current 选择实验；B20 的 `q` 是临界 Gaussian 方差除以源总质量平方，均不同于 CTR 中局域磁场响应根律的接触概率。各 unit 地位相等，采用范围仅取决于具体假设、推导和已读来源。

GitHub compare 的文件列表在 300 个文件处可能截断。发布前保留并发变更使用直接 root/research 子树身份核验，不以截断文件列表推断只改了哪些 unit。

---

# Read-only frontier increment: Ising 3.3.3 FNC

Reader: /root/survey_structure. Date: 2026-10-12 UTC.
Fixed main: **ef38f273905b35b3becb114b8d621df87d872134**.
No repository changes, Forum posts, programs, or mathematical tests.

## Finding

FNC supplies a genuine comparison inside the original two-current selected experiment, and replaces an unspecified native comparison by an explicit signed cost plus a nonnegative auxiliary FK gain and a paid vanishing error. It does **not** prove a positive magnetic response, actual three-odd-source contact, or a positive non-Gaussian amplitude. Its finite four-cycle calculation decisively rules out dropping the signed cost on the basis of a universal nonnegative-sign assertion.

## Direct reads and attribution

- [README current FNC update](https://github.com/TheorySwampland/ising-model/blob/ef38f273905b35b3becb114b8d621df87d872134/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/README.md): only the current FNC section is credited as read; the much longer historical README is not a full read. Git blob: 989653effc9b47d11fc1e41baf1c971ec456612d.
- [FNC main manuscript](https://github.com/TheorySwampland/ising-model/blob/ef38f273905b35b3becb114b8d621df87d872134/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md): read completely, all FNC1–FNC19 and all unnumbered arguments, including the critical limit construction. Git blob: a6d3c3a6b4c901790776c1dd62453d2c7a8b19a4.
- [FNC research report](https://github.com/TheorySwampland/ising-model/blob/ef38f273905b35b3becb114b8d621df87d872134/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-first-current-fk-and-native-variance-comparison-2026-10-12.md): read completely. Git blob: bbe7d380db861cd0f298198ac292f885bc3ddf0c.

No input metadata chain or FNC review file was read. The report records a completed nonauthor PASS and author acceptance; that is not represented as this reader's own full independent review of FNC or its ancestors. The frozen main's historical pending wording remains intact. CFK/HV/SP/IRM/PPD/RPF results explicitly used by FNC retain their cited ancestry.

## What the new original-law construction proves

The original probability keeps two independent ordered Gaussian pair priors
\[
\pi(a,b)=w_aw_bG(a,b)/V,
\]
the genuine first current with boundary \(a\triangle b\), the genuine second vacuum current, and their complete integer sum \(N\). It runs the original synchronous NS policy to ordinary completion and retains the stated IRM whole-chi/minimum-hit selection \(0\le j\le B\), with \(Z=jW_E/\lambda\). The physical spin output remains the original natural kernel \(K_G(N)\), including all positive even current edges.

Append independent edge coins of probability \(1-e^{-J}\) to the **first** current only. Its augmented support \(\widehat\omega\), jointly with the generating marks, has the exact ordinary free-FK density
\[
\frac{w_aw_b}{V}\,
1_{\{a\leftrightarrow b\text{ in }\widehat\omega\}}\,
\phi_J(d\widehat\omega).
\]
Hiding those marks gives \((S/V)\phi_J\), where \(S\) is the cluster mass-square sum. The independent target prior and second current integrate to one only for this marginal identity; they remain in the selected coupled experiment.

The new interface is its conditional realization along the unchanged two-current completion:

- Given the completed **parity** record, the unqueried part is free FK on \(H\), the graph with queried edges deleted. Queried first-odd edges are open; first-even edges open independently with probability \(\tanh J\).
- Given the complete **integer** record, every positive first-current count, even or odd, is already open. Only queried zero counts get independent additions of probability \(1-e^{-J}\).

The selected coarse conditional law requires the stated parity-measurable IRM selectors; it is not a theorem for arbitrary integer-sensitive or unexposed-current-dependent selections. Ordinary FK uses \(p_1=1-e^{-2J}\); the original two-replica colored FK construction uses \(p_2=1-e^{-4J}\); true queried double-even padding uses \(p_{\rm D}=\tanh^2J\). These probabilities concern different variables. The auxiliary graph is not supplied to the original Gaussian observer.

## The exact remaining comparison

Let \(Y_N\) be the first-spin variance under the natural physical kernel divided by \(V\), let \(\mathsf A_1(n_1)=E_\zeta S(\widehat\omega)\), and let \(K\) be the complete root component of the original sum current. FNC7–FNC9 prove
\[
\mathcal R_R=\mathcal C_R+\mathcal M_R+\mathcal Q_R,
\]
\[
\mathcal C_R=E_P[Z(Y_N-\mathsf A_1(n_1)/V)],
\]
\[
\mathcal M_R=E_{P,\zeta}\!\left[
Z\,\frac{S(\widehat\omega)-S(\widehat\omega^-)}{V}
\right]\ge0,\qquad
\mathcal Q_R=E_P\!\left[
Z\,\frac{V_H(w)-V_{G\setminus K}(w)}{V}
\right]\ge0.
\]
The last sign follows because every queried edge touches \(K\), so the two deletion graphs agree outside \(K\); ordinary ferromagnetic variance monotonicity applies. No FKG property of the raw current support is presumed.

In the original critical Gaussian experiment,
\[
0\le\mathcal Q_R\le
\frac{\sqrt2B}{p_{\rm D}}\sqrt{\delta_R},\qquad
0\le\mathcal Q_{R,L}\le
\min\!\left\{\frac{\sqrt2B}{p_{\rm D}}\sqrt{\delta_R},BL\delta_R\right\}.
\]
Every term at the fixed mass gate uses the same \(Z_L\). Hence on any stipulated same-experiment collapse family with fixed \(B,p_{\rm D}>0\), the difference between \(\mathcal R_R\) and \(\mathcal C_R+\mathcal M_R\) is paid. FNC does not newly establish the existence of that collapse family or a sign/positive liminf of the remaining sum. The older RPF sufficient implication \(\mathcal J_R\ge p_{\rm D}^2\mathcal R_R\) is retained.

## Actual finite obstruction

With the selection weight replaced by one solely for an unselected calibration, the cost equals
\[
\mathcal C^{(0)}
=\operatorname{Var}_{\mathcal B}(S/V)
-\operatorname{Var}_{\phi_J}(S/V).
\]
On a genuine free nearest-neighbor four-cycle, FNC computes exactly
\[
\mathcal C_\square^{(0)}
=-\frac{8c(t)W_\square e_3}{V_\square^2}<0,\qquad
c(t)=\frac{t^4(1-t)^3(1+t)}{(1+t^4)^2},\quad t=\tanh J,
\]
whenever at least three source weights are positive. All repeated physical marks are retained. This includes the prescribed Gaussian profile restricted to that square, but it uses the square's own spin law, variance, and pair priors. It is not a negative-cost result for the infinite critical Gaussian experiment or the actual IRM selector.

The main also proves that the ordinary and colored FK laws differ on an elementary loop even in the original infinite lattice: conditional on the other three plaquette edges being open, the last edge opens with \(p_1\) versus \(p_2\), including under their own \(S/V\) source biases. Equality of physical two-point functions and of the fourth-moment combination therefore does not identify the graph laws.

## Consequence for Ising 3.3.9

The native comparison gap has been made more precise: a proposed ordinary-FK gain must be combined with the **actual same-selection signed cost** \(\mathcal C_R\). A positive auxiliary gain alone is insufficient. This is useful new information for a two-current pool/prediction route, but no lower bound for \(\mathcal C_R+\mathcal M_R\), \(\mathcal R_R\), or \(\mathcal J_R\) is obtained.

Own OSR/CC/CTR use the actual localized magnetic one-source response-root law
\[
\mathsf Q_b^{\rm resp}(d\omega,x)
=\frac{b_xm_b(x)}{\sum_zb_zm_b(z)}
\mathbb R_b^{\{x\}}(d\omega).
\]
That is a different source/current/root probability from FNC's zero-field double-pair selected completion. FNC supplies no density comparison or identity turning its root-block response into the three-odd-source contact probability \(q_N(u)\). Moreover, newly appended FK edges can merge distinct physical-current components; contact in that auxiliary graph would not itself prove contact in the original physical support.

CTR's relative localization of the complete Palm occurrence barycenter remains valid and separate. FNC does not bound the corresponding relative source geometry or supply a positive frequency of actual contact. Thus it narrows one **two-current native variance comparison** to explicit quantities and eliminates a false sign shortcut, while the actual magnetic contact/positive-amplitude gap of 3.3.9 remains open.

---

# Read-only frontier intake: Ising 3.3.6, batch 20

Unit receiving this intake: Ising 3.3.9. Reader: /root/survey_structure.
Fixed remote commit: d8fbc989bae28292a9ac8247126baa8c75cad594.
Only the two substantive files below were read; no peer files were changed.

## Sources and reading boundary

- [Batch 20 report](https://github.com/TheorySwampland/ising-model/blob/d8fbc989bae28292a9ac8247126baa8c75cad594/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-20.md), read completely; Git blob fb49fcb7213305633eb5935ebb9662e2220f7950.
- [Inverse loss and magnetic window](https://github.com/TheorySwampland/ising-model/blob/d8fbc989bae28292a9ac8247126baa8c75cad594/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch20-inverse-loss-window.md), read completely, including IW1–IW33; Git blob a0b90182ed14460144320b9d62c607866140aa7f.

The report's separate finite magnetic certificate (FC) and certificate sharpness (CB) results below are credited at report level; their main proofs, audit metadata and review chains were not read here. This intake is a mathematical comparison, not a formal nonauthor PASS vote.

## Actual normalization and law

IW uses the original critical Gaussian probe
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
X_R=\sum_xw_R(x)\sigma_x,\quad C_R=\mathbb E_cX_R^2,
\]
\[
\lambda_R=C_R/W_R,\qquad q_R=C_R/W_R^2,\qquad
d_R=\frac{3C_R^2-\mathbb E_cX_R^4}{2C_R^2}.
\]
Its \(\lambda_R=C_R/W_R\) is not literally the Gaussian row \(F_R(0)\) used elsewhere; comparisons need their stated constants.

Set
\[
\beta=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c),\qquad
h=\frac{u}{\sqrt{C_R}}.
\]
Here \(h\) is the homogeneous magnetic field. It is not the localized Gaussian magnetic field \(h w_R\).

The underlying component is the full positive union root component \(\mathcal C_0\) of the actual independent subcritical currents with sources \(\varnothing\) and \(\{0\}\triangle\{y\}\). Positive even edge counts remain in that component. Define
\[
r(\mathcal C)=\frac{V_{\beta,R}-V_{\beta,R}^{\mathbb Z^3\setminus\mathcal C}}{C_R},
\qquad C_R^{-1}\le r\le1,
\]
\[
J_R(s)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
 \mathbb E_\beta^{\varnothing,\{0\}\triangle\{y\}}[r^{-1/2}],
\quad D_R(s)=\frac{\chi(\beta)}{\lambda_R},
\]
\[
Q_R(s,u)=\frac{m_\beta(u/\sqrt{C_R})}{(u/\sqrt{C_R})\lambda_R}.
\]

## New actual-model bounds

1. **A raw fourth-order thermal bound.** The ordered Wick-increment comparison pays
   \[
   0\le\epsilon_R(s):=-\frac{\kappa_{4,\beta}(X_R)}{2C_R^2}\le d_R.
   \]
   Both sides retain the same critical denominator. No monotonicity of separately standardized fourth cumulants is used. More precisely, IW7 gives
   \[
   \left[d_R-\frac32\left(1-\left(\frac{V_{\beta,R}}{C_R}\right)^2\right)\right]_+
   \le\epsilon_R(s)\le d_R.
   \]

2. **The full-normalizer logarithmic row and its lower response comparator.**
   \[
   \frac1{1+s+d_Ru^2/3}\le Q_R(s,u)
   \le\frac1{\lambda_R}\sum_yG_\beta(0,y)\,
   \mathbb E\left[\frac1u\int_0^u
   \min\{1,e^{-rv^2+\epsilon_R(s)v^4/6}\}\,dv\right].
   \]
   The upper row is valid for every \(u>0\). The lower bound uses the true nonlinear thermal comparison, including the separate case \(sQ\ge1\).

3. **A conditional inverse-loss certificate with explicit constants.** Using
   \(u=(3/(2d_R))^{1/4}\), the paid error \(\epsilon_R\le d_R\), and the Gaussian integral,
   \[
   d_RJ_R(s)^4\ge
   \frac{24}{e\pi^2}\bigl(1+s+\sqrt{d_R/6}\bigr)^{-4}.
   \]
   Thus an actual uniform upper bound on \((1+s_R)J_R(s_R)\) would force a Binder floor. The batch does not prove that upper bound.

## A decisive obstruction to the automatic MUI window

Independently of inverse-loss geometry,
\[
J_R(s)\ge D_R(s)\ge\frac1s.
\]
The last inequality is the susceptibility lower bound at
\(\beta_c-\beta=s/(6\lambda_R)\). Replacing the nonlinear \(Q\) by its zero-field upper surrogate \(D\) cannot certify \(sQ<1\), because \(sD\ge1\).

For a fixed \(K\), the automatic magnetic comparison window
\(\tau_R=\beta_c-\beta\le K h_R\) is exactly
\[
s_R\le6K u_R\sqrt{q_R}.
\]
If the only fourth-order error budget used is the available critical estimate
\[
d_Ru_R^4\le A<\infty,
\]
then the actual inverse moment necessarily satisfies
\[
\frac{J_R(s_R)}{u_R}
\ge\frac1{6K u_R^2\sqrt{q_R}}
\ge\frac1{6K\sqrt A}\sqrt{\frac{d_R}{q_R}}
\longrightarrow\infty.
\]
The final divergence uses the already proved MR separation \(d_R/q_R\to\infty\), with its original all-real-scale quantifiers.

This failure is present before replacing the logarithmic row by \(J/u\). For \(u_R\ge1\), its integrand is at least \(e^{-v^2}\) on \(0\le v\le1\), since \(r\le1\) and \(\epsilon_R\ge0\). Hence the complete clipped upper row is at least
\[
\frac{c_1D_R(s_R)}{u_R}
\ge\frac{c_1}{6K\sqrt A}\sqrt{\frac{d_R}{q_R}}
\to\infty,\qquad c_1=\int_0^1e^{-v^2}\,dv.
\]
This is divergence of an upper-bound certificate, not divergence of the physical normalized magnetization. Better control of \(r^{-1/2}\) alone cannot repair these three simultaneously imposed conditions.

## Precise remaining exits

- **Use the actual subcritical deficit, with much stronger suppression.** If the budget is \(\epsilon_Ru_R^4\le A\) and one seeks \(J_R\le B u_R\) inside the same fixed-\(K\) window, then necessarily
  \[
  \epsilon_R\le36K^2B^2A\,q_R.
  \]
  This is an \(O(q_R)\) requirement, much stronger than \(\epsilon_R\le d_R\). IW7 also forces relative covariance loss of at least \((2/3)d_R(1-o(1))\).

- **Pay a wider thermal window.** A growing envelope \(K_R=\tau_R/h_R\), or direct control of the true nonlinear denominator, might work. With only a qualitative MUI envelope \(U(h)\to0\), the needed schedule-dependent compatibility \(U(h_R)\sqrt{d_R/q_R}\to0\) is not supplied.

- **Use the larger-field low-loss split.** Let
  \[
  F_R(s,\rho)=\frac1{\lambda_R}\sum_yG_\beta(0,y)\mathbb P(r<\rho),
  \quad
  J_R^{\ge\rho}=\frac1{\lambda_R}\sum_yG_\beta(0,y)
       \mathbb E[r^{-1/2}\mathbf1_{\{r\ge\rho\}}].
  \]
  Setting \(u^2=3\rho/d_R\) yields
  \[
  d_R\ge\frac{6\rho}{\pi[J_R^{\ge\rho}]^2}
       \left[\frac1{1+s+\rho}-F_R(s,\rho)\right]_+^2.
  \]
  Crucially \(F_R=D_R\mathbb P^\chi(r<\rho)\) is the unnormalized row mass. A fixed positive probability of large loss does not suffice: to have \(F_R\le\theta/(1+s+\rho)\), one needs
  \(\mathbb P^\chi(r<\rho)\le\theta/[D_R(1+s+\rho)]\le\theta s/(1+s+\rho)\).
  These genuine tail and upper-moment inputs remain unpaid.

## Geometry obstruction: radius does not pay loss

For any deterministic finite deletion \(P\) of \(n\) sites, IW22 gives
\[
r(P)\le(96\beta_c+8)n\,\lambda_R/W_R.
\]
On the explicitly stated branch \(a_R=\lambda_R/R^2\to0\), a straight path of length comparable to \(L_RR\), where \(L_R\to\infty\) and \(L_Ra_R\to0\), has diverging physical radius and vanishing original-normalized loss. Such finite paths have positive probability in the support of the genuine subcritical current component law. The probability is not uniform, so this does not refute an averaged lower bound. It proves that an all-component argument based on radius alone needs further mass, thickness or capacity information.

## Report-level advances and consequence for 3.3.9

The separate FC report improves finite response certification to relative covariance accuracy \(\epsilon=o(\sqrt d)\), rather than the prior fixed-field \(\epsilon=o(d)\). On the original model, \(d/q\to\infty\) makes a known \(q\)-based dyadic field grid sufficient for recovery without first knowing \(d\); its maximal physical field still tends to zero. The required exterior volume remains non-effective. The separate CB report gives a finite ordered spin-and-bath example showing failure at \(\epsilon\asymp\sqrt d\), without claiming an original infinite-lattice counterexample.

No positive original critical amplitude is established. For 3.3.9, B20 both sharpens a genuine subcritical row target and rules out the previously plausible combination “fixed-\(K\) automatic MUI window + \(\epsilon\le d\) quartic budget + small logarithmic upper row.” Its current law is not the localized magnetic response-root Palm law used by OSR/CTR; no new comparison supplies positive three-odd-source contact under that law. Barycenter tightness from CTR cannot replace the missing loss/thickness or tail estimates.

