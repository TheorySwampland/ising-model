# Bounded selected physical mass, Lee–Yang anti-concentration and the full Gaussian probe

Ising 3.3.1 continuation; P63 author candidate SAC-v1, 2026-10-12 UTC. Root proposed the source-density Cauchy anti-concentration route to SSG's selected second-moment gap. /root/peer_audit_b checked the original law, Lee–Yang implication and observer scope, and supplied the explicit Fejér bound below. Both are authors; there is no independent review verdict. P62's frozen package and every peer unit remain unchanged. The original non-Gaussian conformal-limit problem is OPEN.

On the same already stipulated fixed-B, positive-mass family with delta_R tending to zero, the actual selected moment E_P[j_R U_R²] has a fixed positive lower bound. This pays the selected u2 left open in SSG30–32, conditional on precisely that family. SSG30–32 uses the full Gaussian field: this result supplies no lower bound for the original random terminal-pool observer.

## 1. Original law, source and selected physical density

At each fixed real R≥1 use the prescribed infinite critical free zero-field nearest-neighbor Ising state mu on Z³, with
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 M_R=\sum_z w_R(z)\sigma_z,\quad V_R=E_\mu M_R^2>0,\quad
 X_R=M_R/\sqrt{V_R},\quad
 \delta_R=\frac{3V_R^2-E_\mu M_R^4}{2V_R^2}.
 \tag{SAC1}
\]
Every source is the entire original summable Gaussian. Neither its variance nor its fourth defect is replaced by a selected variance or a deleted-domain quantity. The density, anti-concentration and selected-u2 conclusions of Sections 1–3 also apply to any finite zero-field pair ferromagnet with a fixed nonnegative source at its own variance; Section 4 retains the prescribed homogeneous infinite critical Gaussian source and SSG31's c_G comparison.

Let P_R be SSG's original probability: independent ordered generating and target pairs with the original pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R, actual currents with source sets (a triangle b, empty), the stipulated ordinary completion, and the same original full-graph physical kernel. Write M_1,M_2 for its physical source sums, and
\[
 U_R=M_1M_2/V_R.
\]
Coincident physical marks are kept. No auxiliary LH law, fresh deleted-graph spin pair, or independent-replica law is substituted for this actual physical pair.

Let eta_R=mu tensor mu be the unweighted reference spin pair. SSG3–4 and WPV12–14 give the actual unselected physical density
\[
 dP_R^{\rm phys}=h_{w_R}\,d\eta_R,\qquad
 h_{w_R}=E_{\mathcal B_R}[\rho_R\mid\sigma^1,\sigma^2],\qquad
 \|h_{w_R}\|_2^2\le E_{\mathcal B_R}\rho_R^2\le2-\delta_R\le2 .
 \tag{SAC2}
\]
Here \(\mathcal B_R\) is the unchanged colored-FK base probability extended with its fair physical signs. The independent target prior integrates to one only in this unselected marginal computation. SAC2 is not a density statement on the full integer-current space.

Take the actual nonnegative completed density j_R, with fixed
\[
 0\le j_R\le B<\infty,\qquad m_R=E_{P_R}j_R\ge m_0>0.
 \tag{SAC3}
\]
Necessarily 0<m_0≤B. Its unnormalized physical density is exactly
\[
 g_R=h_{w_R}\,E_{P_R}[j_R\mid\sigma^1,\sigma^2],
 \qquad 0\le g_R\le B h_{w_R}.
 \tag{SAC4}
\]
The conditional expectation retains original marks and currents; selection can be strongly correlated with the physical spins. The second-moment argument uses only SAC3–4 and does not assume independence. The Gaussian-response application in Section 4 additionally retains SSG's original pre-color completed selection, and hence its replica-flip symmetry and independent appended noises.

## 2. The already proved scalar Gaussian implication

For a bounded symmetric positive Ising source, weighted Lee–Yang gives an entire moment generating function with imaginary zeros. The source is bounded at each fixed R by sum_z w_R(z), despite infinite support. First use finite source support in finite free outer boxes, pass the fixed-source spin law through outer boxes, and restore the summable source. Its deterministic source tail and common fixed-R exponential-type bound justify every moment and locally uniform transform limit.

The existing Lee–Yang repair, §§2–3, proves after variance normalization
\[
 \left|E_\mu e^{zX_R}-e^{z^2/2}\right|
 \le \frac{\delta_R}{12}|z|^4e^{|z|^2/2},
 \qquad z\in\mathbb C.
 \tag{SAC5}
\]
This is its repaired positive-source estimate (6), with d=2 delta_R V_R². It does not use the literal all-order ADC formula containing an actual lower Ising moment, which the old repair explicitly rejected as a general repeated-label input.

Consequently delta_R→0 on any already specified family implies X_R converges in distribution to a standard normal: apply SAC5 at each fixed z=it and the characteristic-function continuity theorem. Under eta_R the replicas are independent for every R, so their joint law converges to two independent standard normals G_1,G_2. In particular,
\[
 \eta_R\{|U_R|\le a\}\longrightarrow
 P(|G_1G_2|\le a)\quad(a>0),\qquad
 P(|G_1G_2|\le a)\longrightarrow0\quad(a\downarrow0).
 \tag{SAC6}
\]
The product has no atom at any fixed a≥0. This reasoning concerns one original positive smear and its raw reference pair. It does not construct a Gaussian field tangent or a covariance limit, and does not assert Gaussianity under the selected physical law.

Cauchy in SAC4 already yields the root-proposed qualitative payment:
\[
 E_{P_R}[j_R1_{\{|U_R|\le a\}}]
 \le B\sqrt2\,\eta_R\{|U_R|\le a\}^{1/2}.
 \tag{SAC7}
\]
Fix a>0 sufficiently small in SAC6, and only then send R through the given family. The right side is eventually below m_0/2. Thus E_P[j_R U_R²]≥a²m_0/2. No new family or intersection is selected.

## 3. A finite-defect Fejér estimate and explicit constants

For completeness the same old Lee–Yang product makes this payment quantitative. The normalized product, with the permitted Gaussian factor, is
\[
 E_\mu e^{zX_R}=e^{b_Rz^2}\prod_\ell(1+a_{\ell,R}z^2),\qquad
 b_R\ge0,\quad a_{\ell,R}>0,\quad
 b_R+\sum_\ell a_{\ell,R}=\frac12,\quad
 \sum_\ell a_{\ell,R}^2=\frac{\delta_R}{6}.
 \tag{SAC8}
\]
For bounded nonconstant sources b_R=0; retaining b_R also includes the Gaussian endpoint. This is the existing scalar Lee–Yang note (5)–(7), not a new independent-spin representation. Each product is locally uniform. The product factors individually need not be characteristic functions.

When delta_R>0 set T_0=(6/delta_R)^(1/4). Since max a_ell≤sqrt(delta_R/6), for real |t|≤T_0 each factor in the characteristic function is nonnegative, and
\[
 0\le\phi_R(t)=e^{-b_Rt^2}\prod_\ell(1-a_{\ell,R}t^2)
 \le e^{-t^2/2}.
 \tag{SAC9}
\]
The last inequality uses 1-u≤exp(-u) and the sum in SAC8. If delta_R=0, SAC8 is exactly the standard Gaussian product and T_0=infinity.

For r>0 take T=min{1/r,T_0}. The elementary identity
\[
 K_T(x)=\left(\frac{\sin(Tx/2)}{Tx/2}\right)^2
 =\frac1T\int_{-T}^{T}(1-|t|/T)e^{itx}\,dt
 \tag{SAC10}
\]
uses K_T(0)=1. On |x|≤r, |Tx/2|≤1/2 and K_T(x)≥1/2, for example by sin(u)/u≥1-u²/6 there. Taking expectations and using the bounded finite t-integral, SAC9 gives
\[
 \boxed{\quad
 P_\mu(|X_R|\le r)
 \le2E_\mu K_T(X_R)
 \le\frac{2\sqrt{2\pi}}T
 =2\sqrt{2\pi}\max\{r,(\delta_R/6)^{1/4}\}.
 \quad}
 \tag{SAC11}
\]
No density of X_R is assumed; the estimate allows atoms, including finite-source lattice atoms. The estimate can be read with the evident Gaussian convention at delta_R=0.

Under the independent reference pair, |X_R^1X_R^2|≤a implies |X_R^1|≤sqrt(a) or |X_R^2|≤sqrt(a). The union bound, SAC7 and SAC11 therefore give the fixed-scale estimate
\[
 \begin{split}
 \eta_R\{|U_R|\le a\}
 &\le4\sqrt{2\pi}\max\{\sqrt a,(\delta_R/6)^{1/4}\},\\
 E_{P_R}[j_R1_{\{|U_R|\le a\}}]
 &\le B\sqrt2\left[
 4\sqrt{2\pi}\max\{\sqrt a,(\delta_R/6)^{1/4}\}
 \right]^{1/2}.
 \end{split}
 \tag{SAC12}
\]
The right side may be replaced by its minimum with m_R, but this is unnecessary.

Define constants using only the retained bounds B,m_0:
\[
 r_*=\frac{m_0^2}{32\sqrt{2\pi}B^2},\qquad
 a_*=r_*^2,\qquad
 \delta_*=6r_*^4,\qquad
 c_*=\frac{m_0r_*^4}{2}>0.
 \tag{SAC13}
\]
If delta_R≤delta_*, SAC12 at a=a_* is at most m_0/2. Consequently
\[
 \boxed{\quad
 u_{2,R}:=E_{P_R}[j_R U_R^2]
 \ge a_*^2 E_{P_R}[j_R1_{\{|U_R|>a_*\}}]
 \ge \frac{m_0a_*^2}{2}=c_* .
 \quad}
 \tag{SAC14}
\]
This is a finite-defect theorem, uniform over all actual selectors satisfying SAC3. In particular, on any given fixed-B, mass-m_0 family with delta_R→0, it holds eventually on that same family. The constants are deliberately elementary; no sharp anti-concentration rate is claimed.

## 4. What this pays for the actual full Gaussian probe

Now retain SSG's original pre-color completed j_R, so the two global replica-flip symmetries survive. Append independent Gaussian noises on every original site, with exactly
\[
 \lambda_R=\sum_z w_R(z)G(0,z),\quad
 s_{z,R}=\alpha_R w_R(z)/\lambda_R,\quad
 Y_z^i=\sqrt{s_{z,R}}\sigma_z^i+Z_z^i,\quad\alpha_R>0.
 \tag{SAC15}
\]
SSG30's deterministic statistics and a bounded Lipschitz probe are
\[
 T_i=\sum_{z\in\mathbb Z^3}\sqrt{w_R(z)/W_R}\,Y_z^i,\quad
 W_R=\sum_z w_R(z),\qquad
 F_R(Y)=\tfrac12[1+\tanh(T_1)\tanh(T_2)].
 \tag{SAC16}
\]
The Gaussian coefficient vector has norm one. At each fixed R the countable sum exists in L2, and this probe reads no marks or current record. It reads all Gaussian sites; the coefficients outside E_beta are not deleted.

Let A_R=lambda_R W_R/alpha_R, and use exactly the positive source comparison V_R≥c_G W_R lambda_R from SSG31. SSG28–32, in the actual selected physical measure, give
\[
 \mathfrak r_R:=2E_P[j_R U_R F_R(Y)]
 \ge
 \frac{c_{\tanh}^2u_{2,R}^2}
      {u_{2,R}/(c_G\alpha_R)+u_{6,R}},
 \qquad
 u_{2,R}\le3\sqrt3B,\quad u_{6,R}\le3\sqrt{105}B.
 \tag{SAC17}
\]
Here u_6=E_P[j_R U_R²(M_1²+M_2²)/(2V_R)] and c_tanh=P(|Z|≤1)sech²(2)>0 are precisely SSG's quantities. They are not reference moments substituted for selected moments.

Thus on the same family, eventually, for every retained deterministic 0<alpha_R≤alpha_0<infinity,
\[
 \boxed{\quad
 \mathfrak r_R\ge k_*\alpha_R,\qquad
 k_*=\frac{c_{\tanh}^2 c_G c_*^2}
 {B(3\sqrt3+3\sqrt{105}c_G\alpha_0)}>0.
 \quad}
 \tag{SAC18}
\]
The unnormalized complete Gaussian-only energy accordingly satisfies
\[
 m_R E_{jP/m_R}
 \left(E_{jP/m_R}[U_R\mid Y_{\mathbb Z^3}^1,Y_{\mathbb Z^3}^2]\right)^2
 \ge \mathfrak r_R^2/m_R
 \ge k_*^2\alpha_R^2/B.
 \tag{SAC19}
\]
The first bound is SSG's finite-measure Cauchy argument, using E_P[j_R U_R]=0. At fixed positive strength both lower bounds are fixed positive constants. For alpha_R→0 their displayed factors remain. No selector-independent lower bound is asserted without fixed B and m_0; if either varies, retain SAC12 and the original SSG denominator.

## 5. Observer boundary, sources and duplicate scope

SSG §7.3, immediately after SSG30, expressly keeps all Gaussian sites available. SAC16 is consequently not established as measurable in the actual pool observer O_pool=sigma(beta,Y_E_beta^1,Y_E_beta^2). Its missing exterior coordinates cannot be restored by the selected u2 payment. Both O_pool and sigma(Y_all) lie in the larger common sigma(beta,Y_all), but neither comparison supplies a lower bound for O_pool from SAC19. The unnormalized physical second moment in SAC14 likewise is not a lower bound for its conditional-prediction energy.

This distinction prevents combining SAC19 with P62's original-pool upper bound to obtain a contradiction. SAC18 detects the existing global source signal even on a Gaussian collapse family. It does not prove positive original pool response J_R, a native/Binder surplus, or a field-level non-Gaussian conclusion. The actual pool's positive-response payment remains open.

Direct project sources are pinned to remote main 7ff512d8cf5a69fa91b8282a1420848d311578e8. SSG §§1–4 and complete §§7–8 were read; WPV §4 was read; the own Lee–Yang fourth-defect repair was read in full; the scalar calibration §§1–2 and operative source passages were read. The source ledger lists exact blobs and adoption ranges. The endpoint multiscale proof and any literal faulty all-order hierarchy are not dependencies of this candidate.

The only newly browsed primary premise is ordinary nonnegative weighted Ising Lee–Yang, checked directly in Newman–Wu, arXiv:1708.08820v3, §1 first paragraph; its Proposition 13 was also inspected for the standard product statement. The finite-source and summable-source limit order is explicitly retained above. Primary URL: https://arxiv.org/html/1708.08820v3 .

The bounded duplicate check found no anti-concentration / small-ball / Fejér occurrence in the hydrated own work files or current peer333 operative files, and the corresponding bounded GitHub default-branch searches returned no indexed matches. SSG already supplies all full-profile probe, density and sixth-moment estimates. The old own files already supply Lee–Yang's Gaussian implication. No repository-wide or literature-wide novelty certification is made; SAC7 is root's source-density application, while SAC9–14 is this author's explicit finite-defect payment.

All calculations here are analytic. No mathematical program, numerical simulation, enumeration or proof checker is used. Local scripts handle source bytes, metadata and text only. No original collapse family is newly asserted to exist. All original fixed-power, unique full-mesh, all-Schwartz-moment, non-Gaussian, OS/clustering and smooth Möbius/SCT obligations remain OPEN.

