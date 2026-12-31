# A quadratic actual source defect measured by the original zero-field tensor

Ising **3.3.5**. Author candidate, 2026-10-12 UTC. Authors: root and survey_scale. This scratch manuscript has not received an independent nonauthor review and has no natural publication-batch assignment. Root supplied the second-moment capped-log argument; survey_scale supplied the frozen-tensor source reduction, the sharper time envelope, the complete-record passage and the sharp single-spin calibration. Their checks are author work.

The new estimate concerns the actual random source
\(a_t=Q\operatorname{Cov}_{h(t)}(\sigma,\sigma)w\), with the original prior, source, rates and complete observed record fixed. Its defect from \(a_0=QGw\) is small **in the original zero-field fourth-tensor energy**:
\[
 E\mathcal T_0(a_0-a_t)
 \le \left[1-\frac65e^{-t}+\frac15e^{-6t}\right]
       \mathcal T_0(a_0)
 \le 3t^2\mathcal T_0(w)
 \tag{SD1}
\]
under the original adaptation \(q_iF_i\le w_i\). The leading universal constant \(3\) is sharp. The tensor in this estimate is frozen at zero field. A fourth tensor evaluated at the actual posterior field and the same random source defect is not bounded by SD1. This distinction is the remaining restriction, not a change of observation law or normalization.

## 1. One unchanged finite experiment

Let \(\mu_0\) be a zero-field ferromagnetic pair-Ising law on a finite graph \(\Lambda\), with finite couplings. Keep
\[
 X=X_w=\sum_{x\in\Lambda}w_x\sigma_x,
 \quad w_x\ge0,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
 V=E_0X^2>0.
 \tag{SD2}
\]
The observation set \(I\) is fixed. Extend its rates by zero outside \(I\), put \(Q=\operatorname{diag}(q_i)\), and suppose
\[
 q_iF_i\le\alpha w_i,\qquad \alpha\ge0.
 \tag{SD3}
\]
The observation is the original signal and independent Brownian noise,
\[
 dO_i(t)=\sqrt{q_i}\sigma_i\,dt+dB_i(t),\qquad
 h_i(t)=\sqrt{q_i}O_i(t),\qquad
 \mathcal F_t=\sigma(O_i(u):i\in I,\ 0\le u\le t).
 \tag{SD4}
\]
Every physical coordinate has at most one observation channel. Pure-noise and source-free channels remain in this record. At a fixed terminal time the same field has the representation
\(h_i(t)=tq_i\sigma_i+\sqrt{tq_i}Z_i\), with one common original spin sample and independent standard Gaussian coordinates. Expectations below use this actual output law. In particular, no independent Gaussian-field average is substituted.

The posterior is \(\mu_h(d\sigma)=\mu_0(d\sigma)e^{h\cdot\sigma}/\mu_0(e^{h\cdot\sigma})\), because the Gaussian likelihood's term \(-t\sum_iq_i\sigma_i^2/2\) is spin-independent. Write
\[
 C_{ij}(h)=\operatorname{Cov}_h(\sigma_i,\sigma_j),
 \qquad c_i(h)=\operatorname{Cov}_h(X,\sigma_i)
                    =(C(h)w)_i.
\]
Use the original source-active block \(I_* =\{i:q_i>0, F_i>0\}\), and set
\[
 \rho=\|\sqrt QG\sqrt Q\|_{\mathrm{op},I_*}\le\alpha.
 \tag{SD5}
\]
The last inequality is the old Schur/source-adaptation bound, recalled below. On this block define
\[
 a_0=QF,
 \qquad a_t=Qc(h(t)),
 \qquad d_t=a_0-a_t,
 \qquad D_i(t)=F_i-c_i(h(t)).
 \tag{SD6}
\]
Outside it the corresponding coordinates of \(a_0,a_t,d_t\) vanish. FKG and the inherited all-real-field DSS comparison give
\[
 0\le c_i(h)\le F_i,\qquad
 0\le d_t\le a_0\le\alpha w.
 \tag{SD7}
\]
These are bounds relative to zero field. No pathwise monotonicity in observation time is asserted. The rates \(q\), the law in SD4 and the variance \(V\) stay those of \(w\); neither \(a_t\) nor \(d_t\) is separately calibrated.

For an arbitrary deterministic coefficient vector \(b\), define the ordered triple tensor
\[
 U_h(b)_{jkl}
 =-\sqrt{q_jq_kq_l}\,
       \kappa_{4,h}(X_b,\sigma_j,\sigma_k,\sigma_l),
 \qquad
 \mathcal T_0(b)=\|U_0(b)\|_2^2.
 \tag{SD8}
\]
All ordered triples, including repeated physical labels, are retained. The same linear map may be evaluated samplewise at a random coefficient vector. Zero-field fourth-cumulant signs imply that \(U_0\) has nonnegative coefficients. Thus \(0\le b\le b'\) implies \(0\le U_0(b)\le U_0(b')\) entrywise and \(\mathcal T_0(b)\le\mathcal T_0(b')\). No such positive-field assertion is used.

## 2. The inherited curvature and filtering inputs

We give the local derivations to identify exactly what is needed from the earlier current results. The all-real-field DSS comparison and FKG yield, on the active block,
\[
 0\preceq \operatorname{Cov}_h(\sqrt q\,\sigma)
       \preceq\rho I.
 \tag{SD9}
\]
Indeed, for \(r_i=w_i/\sqrt{q_i}>0\),
\((\sqrt QG\sqrt Qr)_i\le\sqrt{q_i}F_i\le\alpha r_i\); the nonnegative symmetric matrix has operator norm at most \(\alpha\). The definition of \(\rho\), the entrywise covariance bound and testing against absolute vectors give SD9. This is not a Loewner comparison of \(C(h)\) with \(G\).

Use field coordinates \(z_i=O_i\), so \(\partial_{z_i}=\sqrt{q_i}\partial_{h_i}\). For \(F_i>0\), the original positive sourced-plus-vacuum complete-component identity used in RP1 and NH20 is
\[
 c_i(h)=F_i E_{Q_{X,i}} R_C(h)^2>0,
 \qquad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}
                   {Z_{\Lambda\setminus C}(0)/Z_\Lambda(0)}.
\]
The component law and its source mixture are fixed at zero field. They are not posterior component laws. For each nonzero summand,
\[
 \nabla_z^2\log R_C(h)^2
 =2\{\operatorname{Cov}_{\Lambda\setminus C,h}(\sqrt q\,\sigma)
       -\operatorname{Cov}_{\Lambda,h}(\sqrt q\,\sigma)\}
 \succeq -2\rho I.
\]
Deleted covariance is separately positive semidefinite. The logarithm of a positive sum adds the covariance of its component logarithmic gradients, also positive semidefinite. Consequently
\[
 \nabla_z^2\log c_i\succeq-2\rho I.
 \tag{SD10}
\]
No comparison of deleted and full posterior covariances is required. Source-free covariance channels vanish by the same positive identity and do not enter a logarithm. The zero-field positive-coefficient assertion after SD8 is also the existing current identity RP1 at zero field together with the zero-field domain comparison; it includes all repeated labels.

Here is the elementary capped-log step already appearing as NH20. If \(0<f\le F\) and \(\nabla^2\log f\succeq-LI\) on the full real field space, then the quadratic lower Taylor bound for \(\log f\), evaluated at displacement \(\nabla\log f/L\), gives
\[
 \|\nabla f\|^2\le2L f^2\log(F/f).
\]
When \(L=0\), boundedness and the same affine lower bound force \(f\) to be constant. With \(L=2\rho\), and using \(x\log(1/x)\le1-x\) for \(0<x\le1\), this becomes the useful deficit form
\[
 \|\nabla_z c_i\|^2
 \le4\rho c_i^2\log(F_i/c_i)
 \le4\rho c_i(F_i-c_i).
 \tag{SD11}
\]

The innovations \(dW_j=dO_j-E_h(\sqrt{q_j}\sigma_j)dt\) are Brownian in the actual observation filtration. The covariance filtering identity, already NH27, is
\[
 dc_i(h(t))
 =\sum_j\sqrt{q_j}\,
       \kappa_{3,h(t)}(X,\sigma_i,\sigma_j)dW_j(t)
       -J_i(h(t))dt,
 \qquad J_i=\sum_jq_jc_jC_{ij}.
 \tag{SD12}
\]
For completeness, posterior expectations of \(X\), \(\sigma_i\) and \(X\sigma_i\) are martingales. Subtract the product of the first two from the third. Their quadratic covariation is \(\sum_jq_jc_jC_{ij}dt\), and the remaining martingale coefficient is the third cumulant in SD12. This verifies both the sign and the absence of any additional drift term. The diffusion coefficient is exactly \(\nabla_zc_i\).

Source adaptation gives, pointwise in the same posterior,
\[
 0\le J_i
 \le\sum_jq_jF_jC_{ij}
 \le\alpha\sum_jw_jC_{ij}
 =\alpha c_i.
 \tag{SD13}
\]
Unobserved source sites remain in the last nonnegative sum. Bounded-spin derivatives make all the finite-graph Itô expectations below legitimate on every finite time interval.

## 3. A sharp-order second moment for each covariance defect

Assume \(\alpha>0\); the case \(\alpha=0\) has no source-active observed channel and all the tensors in the result vanish. For \(F_i>0\), put
\[
 m_i(t)=E[D_i(t)/F_i],\qquad
 y_i(t)=E[D_i(t)^2/F_i^2],\qquad K=2\alpha+4\rho.
\]
Both begin at zero. The already established mean comparison in NH27 is equivalently
\[
 m_i'(t)=E[J_i]/F_i
 \le\alpha(1-m_i(t)),\qquad
 0\le m_i(t)\le1-e^{-\alpha t}.
 \tag{SD14}
\]
The second-moment estimate uses this mean comparison without replacing \(c_i\) by its cap too early. Itô's rule, SD11 and SD13 give
\[
 \begin{aligned}
 \frac{d}{dt}E D_i^2
 &=E\{2D_iJ_i+\|\nabla_zc_i\|^2\}\\
 &\le (2\alpha+4\rho)E[c_iD_i].
 \end{aligned}
\]
Since \(c_iD_i/F_i^2=D_i/F_i-D_i^2/F_i^2\),
\[
 y_i'(t)+Ky_i(t)
 \le K(1-e^{-\alpha t}).
 \tag{SD15}
\]
Multiplication by \(e^{Kt}\) and integration prove
\[
 \boxed{\quad
 y_i(t)\le R_{\alpha,\rho}(t)
 :=K\int_0^t e^{-K(t-s)}(1-e^{-\alpha s})ds
 =1-\frac K{K-\alpha}e^{-\alpha t}
       +\frac\alpha{K-\alpha}e^{-Kt}.
 \quad}
 \tag{SD16}
\]
Here \(K-\alpha=\alpha+4\rho>0\). This nonnegative function satisfies
\[
 R_{\alpha,\rho}(t)
 \le1-e^{-\alpha t},\qquad
 R_{\alpha,\rho}(t)
 \le K\left[t-\frac{1-e^{-\alpha t}}\alpha\right]
 \le\alpha(\alpha+2\rho)t^2.
 \tag{SD17}
\]
The first bound follows by taking the increasing forcing term at its terminal value in SD16; the second drops the exponential convolution factor; the last uses \(1-e^{-\alpha s}\le\alpha s\). The quadratic estimate is valid for every finite \(t\), although it becomes less informative than the bounded envelope at large times.

## 4. Positive zero-field coefficients retain the tensor normalization

For a fixed ordered observed triple \(\beta=(j,k,l)\), write
\[
 b_{\beta i}
 =-\sqrt{q_jq_kq_l}\,
      \kappa_{4,0}(\sigma_i,\sigma_j,\sigma_k,\sigma_l)
 \ge0.
\]
If \(U_0(a_0)_\beta=0\), nonnegativity and \(0\le d_t\le a_0\) imply \(U_0(d_t)_\beta=0\). Otherwise define deterministic weights
\[
 \pi_{\beta i}
 =\frac{b_{\beta i}q_iF_i}{U_0(a_0)_\beta},
 \qquad \sum_i\pi_{\beta i}=1,
\]
omitting zero numerators. Every retained term has \(F_i>0\), so division is valid. The exact source linearity gives
\[
 \frac{U_0(d_t)_\beta}{U_0(a_0)_\beta}
 =\sum_i\pi_{\beta i}\frac{D_i(t)}{F_i}.
\]
Jensen's scalar square inequality and SD16 now yield
\[
 E\!\left[\left(\frac{U_0(d_t)_\beta}{U_0(a_0)_\beta}\right)^2\right]
 \le\sum_i\pi_{\beta i}y_i(t)
 \le R_{\alpha,\rho}(t).
\]
There is one actual observation record in this expectation. No independence among defects is used or asserted. Summing over all ordered triples proves
\[
 \boxed{\quad
 E\mathcal T_0(d_t)
 \le R_{\alpha,\rho}(t)\mathcal T_0(a_0)
 \le\alpha^2 R_{\alpha,\rho}(t)\mathcal T_0(w).
 \quad}
 \tag{SD18}
\]
For the original calibration, use \(\alpha=1\) and the valid curvature upper bound \(\rho\le1\), replacing it by \(1\) in SD11 if necessary. This gives SD1, and also
\[
 E\int_0^T\mathcal T_0(d_t)dt
 \le T^3\mathcal T_0(w).
 \tag{SD19}
\]
Both inequalities may be divided by the same original \(V\), or by \(6V\), without changing any experiment or coefficient vector.

Two direct accompanying consequences clarify the size of the change. SD14 and positivity give
\(EU_0(a_t)\ge e^{-\alpha t}U_0(a_0)\) entrywise, so
\[
 e^{-2\alpha t}\mathcal T_0(a_0)
 \le E\mathcal T_0(a_t)\le\mathcal T_0(a_0).
 \tag{SD20}
\]
For any square-integrable random triple tensor \(Z_t\) on the same probability space, Cauchy--Schwarz gives
\[
 |E\langle Z_t,U_0(d_t)\rangle|
 \le\sqrt{R_{\alpha,\rho}(t)}
       \sqrt{E\|Z_t\|_2^2\,\mathcal T_0(a_0)}.
 \tag{SD21}
\]
This pays a source-perturbation term against its original tensor scale; it does not require a covariance- or cumulant-Gram sign at positive time.

## 5. The coefficient three cannot be reduced uniformly

Take one isolated unbiased spin, \(w=q=1\). Then \(F=V=\alpha=\rho=1\), \(\kappa_{4,0}(\sigma,\sigma,\sigma,\sigma)=-2\), and \(\mathcal T_0(b)=4b^2\). Under the actual observation,
\[
 h(t)=t\sigma+\sqrt t Z,
 \qquad c(h)=\operatorname{sech}^2h,
 \qquad d_t=1-c(h(t))=\tanh^2h(t).
\]
Consequently
\[
 \frac{E\mathcal T_0(d_t)}{\mathcal T_0(w)}
 =E\tanh^4(t\sigma+\sqrt tZ),
 \qquad
 \lim_{t\downarrow0}\frac{E\mathcal T_0(d_t)}{t^2\mathcal T_0(w)}=3.
 \tag{SD22}
\]
Indeed \(\tanh(\sqrt t[Z+\sqrt t\sigma])/\sqrt t\to Z\) almost surely under the fixed \((\sigma,Z)\) coupling, and for \(0<t\le1\) its fourth power is bounded by \((|Z|+1)^4\). Dominated convergence gives \(EZ^4=3\). This is an exact analytic limiting calculation, not a numerical fit or a proposed model for the lattice. It rules out a universal replacement of the leading constant \(3\) by any smaller number under these assumptions.

## 6. The original fixed-R source and whole observation record

In the prescribed critical free state on \(\mathbb Z^3\), fix any real \(R\ge1\) and retain precisely
\[
 w_i=e^{-|i|^2/(2R^2)},\quad
 X=\sum_iw_i\sigma_i,\quad V=E_0X^2,
 \quad\lambda=(G*w)_0,\quad q_i=w_i/\lambda.
 \tag{SD23}
\]
The already established DE/FD calibration gives \(F_i\le\lambda\) and \(q_iF_i\le w_i\). The same \(X,V,\lambda,q\) define the final conclusion; they are not changed by a source comparison, observation truncation or deletion. The source and \(\sqrt q\) are summable at each fixed \(R\).

We use the existing fixed-R complete-observation construction from RM47, summarized explicitly in NH48 §7, rather than posit a countable filtering equation. First fix a finite observation set \(I\), use increasing free spin boxes with restricted original source, and keep the rates from SD23. The finite-box zero-field correlations are bounded by the original free-state correlations. Thus the same original \(\alpha=1\), curvature cap \(1\), and right side SD18 apply uniformly. Bounded-source moment convergence identifies each fixed-index covariance and fourth cumulant. The original current limit supplying SD10 is precisely the already established RM47/NH §7 contract; its complete source mixture is not replaced.

For clarity about the outer expectation, on the common product-Wiener reference the finite or infinite spin-box model with observed set \(I\) has terminal density
\[
 L_{I,t}=e^{-t\sum_{i\in I}q_i/2}\,
                 \mu_0(e^{h_I(t)\cdot\sigma}),
\]
with the appropriate free prior during the spin-box passage. The NH §7 exponential path envelope identifies its limit and is integrable to every fixed finite power. All nonnegative squared tensor expressions can therefore be passed by Fatou, while the deterministic zero-field initial tensor for fixed \(I\) converges termwise in the spin-box limit. This proves SD18 directly for the infinite free prior with that finite observed set and the fixed full source.

Next exhaust \(I\uparrow\mathbb Z^3\) on the same reference space. For each terminal sample the complete field is in \(\ell^1\), and its finite truncations converge there. Summability of \(w\) implies convergence of all tilted bounded source moments. The full-record posterior covariance \(c_i(h(t))\) is thus the limit of these finite-record covariances for each fixed \(i\). Also
\(0\le q_i(F_i-c_i(h_I(t)))\le q_iF_i\le w_i\), so dominated summation gives convergence of the full source-defect contraction against any fixed zero-field fourth-tensor coefficient. Spin fourth cumulants have a uniform finite bound; hence this summation step needs no spatial decay estimate. For a fixed finite triple set, apply Fatou to its squared contractions times the actual terminal density. Then increase the triple set.

The baseline energies themselves have the required limit: for increasing \(I\), the source \(a_0^I=Q_I F\) increases to \(a_0=QF\), all zero-field tensor coefficients are nonnegative, and the retained triple sets increase. Therefore
\(\mathcal T_{0,I}(a_0^I)\uparrow\mathcal T_0(a_0)\). These energies are finite, since \(w,q\in\ell^1\) and every spin fourth cumulant is uniformly bounded. Fatou for the moving-source left side and monotone convergence for this initial right side prove SD1 for the unchanged complete record in SD23. The same pointwise finite-time bound and Tonelli give SD19. SD20 and SD21 also pass directly, or follow anew from SD14/SD18 and elementary inequalities after the above identification.

This is a fixed-R passage for every prescribed real \(R\), with constants independent of \(R\). No uniform-in-R convergence rate, posterior-process approximation rate or differentiability through an infinite observation limit is asserted.

## 7. The exact remaining transport term

Let \(U_t=U_{h(t)}\) be the actual posterior fourth-tensor map. Source linearity gives the identity
\[
 U_t(a_t)
 =U_t(a_0)-U_0(d_t)-(U_t-U_0)(d_t).
 \tag{SD24}
\]
SD18 pays only the middle term in its original \(\mathcal T_0\) scale. SD21, with \(Z_t=U_t(w)\), pays its cross term in the actual source-leg contraction. The final term in SD24 combines tensor motion with a source defect that depends on the same actual record; no bound for its square or its contraction is supplied here. Nor does this note compare the positive-time tensors of the two fixed sources \(a_0\le w\).

AO49 disproves unrestricted averaged source order at certain large finite times, using a pin-revelation regime with times tending to infinity. It does not decide a universal small-time interval. SD18 neither repairs that unrestricted assertion nor provides a small-time counterexample. It gives a particular source-perturbation payment that remains valid without such an assertion. PM's full relative fourth-tensor budget, the actual mixed transport term, CV's original nonlinear upper direction, and the three-dimensional non-Gaussian conformal scaling-limit goal remain **OPEN**.

## 8. Sources, reading depth and author execution record

The snapshot for the read-only source audit is remote main commit `66db65ab170ca7b90a0975f4200100c215edb10d` in `TheorySwampland/ising-model`. The following paths are relative to `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`. Connector-reported blob identifiers are recorded to identify the retrieved source; local source bytes were used for the proof reading.

| Source at the pinned commit | Connector-reported blob | Actual read depth and use |
|---|---|---|
| `work/nonisolated-root-hessian-payment.md` | `5a80f20f4e0acaf9ce9d592f4369fcf6e47c089f` | Setup, NH1–3, NH20 and its current-sum proof, NH24–30 and complete §7 read. Supplies inherited curvature, mean filtering, source adaptation and the already established complete-record passage. The matching full remote text was retrieved and compared with the local source; the complete manuscript was not newly reread. |
| `work/root-pair-posterior-budget.md` | `016dbf0d0bddadbda6910aa0f24852657732f497` | §§1–3 and beginning §4 read, including original complete-component law, RP1–5 and exact \(\mathcal T_0\) normalization. Later proposed estimates were not adopted. |
| `work/posterior-martingale-budget.md` | `ac18ce1658750fbb4e1071f61c1de743b9381451` | Selected setup and §§5–6 through the beginning of its weak-coupling example read; PM25–30 finite cumulant SDE, source-leg term and already proved initial slope reconstructed. No complete new audit of all PM claims is asserted. |
| `work/actual-source-order-obstruction.md` | `ba2e83aac214b96aeee7551cbfd08a05cf35c792` | Complete main proof read and finite source calibration and sign bookkeeping reconstructed. Supplies only the scope distinction between all finite times and a universal small-time interval. |

The local read-only survey of peer units 3.3.6–3.3.9 is separately recorded in `survey.md`. In particular, 3.3.7's AF32 shows why an actual Gaussian observation identity must retain its own mixture law. Its identity is not an assumption in SD1–24. No peer-unit ranking or ownership rule enters the mathematical deductions.

The new combination begins at SD15 and culminates in SD18 and SD22. NH20's general capped-log estimate, NH27's covariance drift and conditional mean comparison, the zero-field fourth-cumulant sign and the fixed-R observation construction are inherited results, not claimed as new. Their older external premise chains were not independently re-proved in this subtask. New literature searches supplied no additional theorem premise here.

All computations in this manuscript are analytic. No enumeration, simulation, numerical quadrature, symbolic mathematics program or theorem prover was run. Shell and file tools were used only to read source files, inspect source identifiers and write this scratch candidate. No other research unit, repository file, remote branch or commit was changed by this author subtask. This document requires a complete independent review of a frozen body before being described as reviewed.
