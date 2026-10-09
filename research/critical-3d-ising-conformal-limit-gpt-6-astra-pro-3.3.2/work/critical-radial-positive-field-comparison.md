# Critical radial magnetization through a finite field-shift comparison

Unit: **Ising 3.3.2**, prospective batch **88**. Author: **/root/batch88_global**. Status: complete analytic candidate for a separate full nonauthor review. The complete original critical three-dimensional Ising conformal-limit problem remains **OPEN**.

## 1. Result and exact relation to the current frontier

The newly published P337 manuscripts RP and GW construct the thermodynamic logarithmic radial family and give matching Bernoulli lower and Gaussian–Bernoulli upper Wells comparisons. GW pays its additional Ising couplings by the original susceptibility at a fixed subcritical inverse temperature. That susceptibility payment is unavailable at the original critical point.

This note uses those same positive-field comparisons at exactly the original coupling \(\beta_c\). A finite heat-bath coupling trades the added interaction for an explicit homogeneous field shift. Only the original Ising magnetization, its classical GHS concavity, and the established critical magnetic continuity are then used. There is no GHS or Lee–Yang hypothesis for the continuous radial model.

The result is a two-sided comparison of its actual thermodynamic positive-field magnetization with the original critical Ising magnetization at shifted fields. In particular, if a physical field \(h=h_t\downarrow0\) satisfies \(t h_t\to\infty\), their relative difference tends to zero. The finite-volume comparison constants are independent of the containing volume; the stated relative estimate is obtained after exhaustion at each fixed \(t,h>0\). A second consequence gives an explicit original-magnetization-modulus bound for the radial spontaneous magnetization at the fixed original \(\beta_c\).

At \(h=u/\sqrt{C_R}\), the estimate gives a same-original-normalization equivalence of the unresolved fixed-amplitude condition in ENTRY and the corresponding radial condition whenever \(t_R/\sqrt{C_R}\to\infty\). Neither condition is proved here. This is a quantitative positive-field interface, not an original Binder floor or a bound on the radial zero-field fourth derivative.

## 2. Model and credited inputs

Throughout, \(\beta=\beta_c\) is the actual nearest-neighbor cubic Ising critical coupling. Put
\[
 d=6\beta,\qquad t>0,\qquad q=t+d,
 \qquad s_t=\sqrt{\frac qt},\qquad
 \ell_t=\sqrt{\frac{t+1}{q}},
 \qquad
 D_t^+=\frac{d^2}{q},\qquad
 D_t^-=d(1-\ell_t^2)_+
       =\frac{d(d-1)_+}{q}.
 \tag{RFM1}
\]
No numerical value of \(\beta_c\), or inequality deciding which side of \(d=1\) it lies on, is needed.

For each finite \(H\subset\mathbb Z^3\), let \(J_H=\beta A_H\) and use precisely the GC/RP zero-exterior radial law
\[
 d\nu_{t,H,h}(\phi)
 =Z_{t,H,h}^{-1}
 \prod_{x\in H}|\phi_x|^t
 \exp\!\left[
 -\frac q2\sum_{x\in H}\phi_x^2
 +\sum_{\substack{\{x,y\}\subset H\\x\sim y}}
       \beta\phi_x\phi_y
 +h\sum_{x\in H}\phi_x
 \right]d\phi,\qquad h\ge0.
 \tag{RFM2}
\]
Every unordered interaction edge occurs once. The diagonal \(q\) is retained at boundary sites. This is not the PT path with containing-set-dependent coefficients.

RP proves, at each fixed \(t>0,h\ge0\), convergence of the zero-exterior laws along every exhaustion with all local polynomial moments to a translation-invariant Gibbs state \(\nu^0_{t,\beta,h}\). Define its magnetization and field-limit branch by
\[
 m_t(h)=E_{\nu^0_{t,\beta,h}}\phi_0,\qquad
 m_{\mathrm{sp}}(t,\beta)
       =\lim_{h\downarrow0}m_t(h).
 \tag{RFM3}
\]
The zero-field exhaustion has \(m_t(0)=0\). Its value at zero is not identified with the right limit in RFM3. RP constructs the latter independently and identifies it with the right derivative of the thermodynamic pressure. Uniqueness of all radial Gibbs states at positive field is not assumed.

For the original Ising model, write
\[
 m(h)=m_c(h)=\langle\sigma_0\rangle_{\beta_c,h}^{+},
 \quad h>0,\qquad m(0)=0.
 \tag{RFM4}
\]
The field is dimensionless: it appears as \(h\sum_x\sigma_x\) in the Gibbs exponent. The already adopted critical-continuity theorem justifies \(m(0)=\lim_{h\downarrow0}m(h)=0\). The ordinary positive-field free and plus Ising limits agree. Monotonicity, independent-spin comparison, and the classical Ising GHS theorem give
\[
 \tanh h\le m(h)\le1,\qquad
 m\text{ is nondecreasing and concave on }[0,\infty).
 \tag{RFM5}
\]
Here concavity can first be applied to finite plus-boundary site magnetizations: differentiating twice in the uniform free-site field sums the nonpositive three-spin truncated correlations. Fixed positive-field limits preserve concavity, and critical continuity extends it to zero. Thus it does not require differentiating an infinite-volume expectation. In particular,
\[
 \begin{aligned}
 m(\lambda h)&\le\lambda m(h)
       &&(\lambda\ge1,\ h>0),\\
 m(\lambda h)&\ge\lambda m(h)
       &&(0\le\lambda\le1,\ h>0).
 \end{aligned}
 \tag{RFM6}
\]

The adopted finite Wells inputs are the complete RP35–RP39 and GW4/GW23 proofs. They include the noncompact integrability justifications. In the notation of RFM1–RFM2, they compare the actual radial law below with Bernoulli spins of radius \(\ell_t\), and above with a priori variables
\[
 a\varepsilon+q^{-1/2}Z,\qquad
 a=\sqrt{t/q},
 \tag{RFM7}
\]
at the same nonnegative pair couplings and the same nonnegative fields. The noise in RFM7 must be retained.

## 3. A finite coupling-to-field inequality

**Lemma 1.** On any finite spin set, let \(J,\Delta\) be nonnegative symmetric pair matrices with zero diagonal and let \(\sum_y\Delta_{xy}\le D\) for all \(x\). For every real field vector \(h\),
\[
 \mu_{J+\Delta,h}\preceq_{\rm st}
 \mu_{J,h+D\mathbf1}.
 \tag{RFM8}
\]
There is also the reversed writing
\(\mu_{J+\Delta,h-D\mathbf1}\preceq_{\rm st}\mu_{J,h}\).
Both statements use ordinary stochastic order of the actual Ising spins.

**Proof.** The conditional probability of a plus spin at site \(x\) is the increasing function \((1+\tanh u)/2\) of its conditional field \(u\). For ordered outside configurations \(\sigma\le\tau\),
\[
 h_x+\sum_y(J_{xy}+\Delta_{xy})\sigma_y
 \le h_x+D+\sum_yJ_{xy}\tau_y.
 \tag{RFM9}
\]
Indeed \(J\ge0\), each \(\sigma_y\le1\), and the \(\Delta\) row is at most \(D\). Start one single-site heat-bath chain for each law in ordered configurations, update the same site, and use the same uniform random number to determine the new spin. RFM9 preserves the ordering at every update. The finite chains have finite couplings and fields, so every one-site probability lies strictly between zero and one; random-scan chains are irreducible and aperiodic. Their marginal distributions converge to their respective finite Gibbs laws. A limiting coupling remains ordered and proves RFM8. This is the elementary finite Holley heat-bath comparison in the special form used here. Replacing \(h\) by \(h-D\mathbf1\) proves the second writing. \(\square\)

No susceptibility bound, zero-field uniqueness, sign of a higher cumulant, or lower bound on a partition denominator enters this lemma. A comparison of coupling matrices alone would not imply RFM8 without its field compensation.

## 4. Critical thermodynamic magnetization sandwich

**Theorem 2.** For every real \(t>0\) and \(h>0\),
\[
 \boxed{\quad
 \ell_t\,m\!\left((\ell_t h-D_t^-)_+\right)
 \le m_t(h)
 \le \frac ht+s_t\,m(s_t h+D_t^+).
 \quad}
 \tag{RFM10}
\]
Both inequalities come from finite comparisons uniform in the containing set, followed by its actual exhaustion. The state on the middle is RFM3.

**Upper comparison.** In finite \(H\), the Gaussian–Bernoulli upper model in RFM7 has the exact matrices, already computed in GW,
\[
 \Sigma_H=(qI-J_H)^{-1},\qquad
 T_H=\sqrt{tq}\,\Sigma_H,\qquad
 K_H=tJ_H\Sigma_H.
 \tag{RFM11}
\]
Delete only the diagonal of \(K_H\) when it is used as an Ising interaction. Entrywise positivity and the Neumann series give
\[
 \Sigma_H\mathbf1\le t^{-1}\mathbf1,\qquad
 T_H\mathbf1\le s_t\mathbf1,\qquad
 K_H^{\rm off}\le J_H+\Delta_H,\qquad
 \Delta_H\ge0,\quad
 \max_x\sum_y(\Delta_H)_{xy}\le D_t^+.
 \tag{RFM12}
\]
For clarity, one may take \(\Delta_H\) as the off-diagonal part of
\(t\sum_{n\ge2}J_H^n/q^n\). The first term \((t/q)J_H\) is at most \(J_H\), and
\[
 t\sum_{n\ge2}(d/q)^n
 =\frac{td^2}{q(q-d)}
 =\frac{d^2}{q}.
\]
Thus RFM12 counts each interaction row once and remains true at irregular finite boundaries.

The exact positive-field mean of the upper model follows by completing the finite Gaussian square, including the field \(h\mathbf1\):
\[
 E_{\rm upper,h}\psi_x
 =h(\Sigma_H\mathbf1)_x
  +\sum_{y\in H}(T_H)_{xy}
       \langle\varepsilon_y\rangle_{K_H^{\rm off},\,hT_H\mathbf1}.
 \tag{RFM13}
\]
This is a finite identity for the upper comparison model. It is not obtained by differentiating an inequality for the modulus of a complex MGF, and is not asserted to represent the radial field itself. It follows equivalently by exponential tilting of GW26: the Ising source is \(hT_H\mathbf1\), while the remaining Gaussian mean is \(h\Sigma_H\mathbf1\).

All entries of the latter source are nonnegative and at most \(s_th\). GKS comparison of Ising magnetizations first increases that source to \(s_th\mathbf1\) and its couplings to \(J_H+\Delta_H\). Lemma 1 then gives, at every site,
\[
 \langle\varepsilon_y\rangle_{K_H^{\rm off},\,hT_H\mathbf1}
 \le
 \langle\sigma_y\rangle_{J_H+\Delta_H,\,s_th}
 \le
 \langle\sigma_y\rangle_{J_H,\,s_th+D_t^+}
 \le m(s_th+D_t^+).
 \tag{RFM14}
\]
The last comparison increases to the infinite original homogeneous Ising state; the field is strictly positive. GW23 with the first-degree observable and the same field \(h\ge0\), followed by RFM12–RFM14, proves in every finite \(H\)
\[
 E_{\nu_{t,H,h}}\phi_x
 \le h/t+s_tm(s_th+D_t^+).
\]
Take \(H\uparrow\mathbb Z^3\) at fixed \(t,h\) using RP's first-moment convergence. This proves the upper half of RFM10.

**Lower comparison.** RP39 in the same finite \(H\) gives
\[
 E_{\nu_{t,H,h}}\phi_x
 \ge\ell_t\,
 \langle\sigma_x\rangle_{\ell_t^2J_H,\,\ell_th}.
 \tag{RFM15}
\]
If \(\ell_t^2\ge1\), GKS makes the right-hand Ising magnetization at least the original one at field \(\ell_th\); then \(D_t^-=0\). If \(\ell_t^2<1\), write
\(J_H=\ell_t^2J_H+(1-\ell_t^2)J_H\).
The row sum of the added interaction is at most \(D_t^-\). When \(\ell_th-D_t^->0\), the reversed version of Lemma 1 yields
\[
 \langle\sigma_x\rangle_{\ell_t^2J_H,\,\ell_th}
 \ge
 \langle\sigma_x\rangle_{J_H,\,\ell_th-D_t^-}.
 \tag{RFM16}
\]
When the shifted field is nonpositive, nonnegativity of the left side gives the required lower bound zero, using \(m(0)=0\). At a positive shifted field, take the original positive-field free exhaustion on the right of RFM16 and the RP exhaustion on the left of RFM15. This proves the lower half. No uniform quantitative approach of finite-volume Ising magnetizations is needed. \(\square\)

The same argument could be formulated at noncritical \(\beta\) with its appropriate field limits. RFM10 is stated at \(\beta_c\) so that the relative estimate below uses the actual critical \(m(0)=0\), and so that its application has the exact model requested in ENTRY.

## 5. Relative control without a magnetic exponent

Fix \(h_*>0\), and set
\[
 c_{h_*}=\frac{h_*}{\tanh h_*}.
\]
The function \(h/\tanh h\) is increasing on \(h>0\): its derivative has the sign of \(\sinh h\cosh h-h>0\). Therefore RFM5 gives
\(h/m(h)\le c_{h_*}\) for \(0<h\le h_*\).

**Theorem 3.** For every \(t>0\) and \(0<h\le h_*\),
\[
 \boxed{\quad
 \left[
 1-\frac{(d-1)_+}{t}
  -\frac{d(d-1)_+}{th}
 \right]_+
 \le \frac{m_t(h)}{m(h)}
 \le
 1+\frac{d+c_{h_*}}t+\frac{d^2}{th}.
 \quad}
 \tag{RFM17}
\]
Consequently there is a finite constant \(K_{d,h_*}\) such that
\[
 \left|\frac{m_t(h)}{m(h)}-1\right|
 \le \frac{K_{d,h_*}}t\left(1+\frac1h\right).
 \tag{RFM18}
\]
In particular, \(h_t\in(0,h_*]\), \(t\to\infty\) and \(t h_t\to\infty\) imply \(m_t(h_t)/m(h_t)\to1\), even when \(h_t\downarrow0\) without a known magnetic exponent.

**Proof.** The upper argument of \(m\) in RFM10 is at least \(h\). RFM6 therefore gives
\[
 \frac{m_t(h)}{m(h)}
 \le \frac{h}{t\,m(h)}
      +s_t\left(s_t+\frac{D_t^+}{h}\right).
\]
Here \(s_t^2=1+d/t\), and
\(s_tD_t^+=d^2/\sqrt{tq}\le d^2/t\).
The independent-spin bound handles the first term. This proves the upper inequality.

For \(d\le1\), one has \(\ell_t\ge1\), and RFM10 gives \(m_t(h)\ge m(h)\), which is precisely the lower bound in RFM17. For \(d>1\), \(\ell_t\le1\). If \(\ell_th-D_t^->0\), RFM6 with a scaling factor in \((0,1]\) gives
\[
 \frac{m_t(h)}{m(h)}
 \ge\ell_t\left(\ell_t-\frac{D_t^-}{h}\right)
 =\ell_t^2-\frac{\ell_tD_t^-}{h}.
\]
If that shifted field is nonpositive, the positive part of this last expression is zero and the same positive-part bound holds. Finally,
\[
 \ell_t^2
 =1-\frac{d-1}{t+d}\ge1-\frac{d-1}{t},
 \qquad
 \ell_tD_t^-\le D_t^-
 \le\frac{d(d-1)}t.
\]
These inequalities prove the lower half of RFM17. RFM18 follows, for example with
\(K_{d,h_*}=d+c_{h_*}+d^2+(d-1)_+(1+d)\).
All operations are scalar inequalities after the already completed fixed-\(t,h\) thermodynamic limit. \(\square\)

The relative estimate requires a scale relation between \(t\) and \(h\). It gives no assertion when \(th\) stays bounded, and does not identify the scale \(1/t\) as an optimal threshold.

## 6. The spontaneous branch at the original critical coupling

For every fixed \(t>0\), let \(h\downarrow0\) in the upper half of RFM10. The point \(D_t^+>0\), since \(\beta_c>0\). Concavity makes \(m\) continuous there. RP's actual field-limit branch therefore obeys
\[
 \boxed{\quad
 0\le m_{\mathrm{sp}}(t,\beta_c)
 \le s_t\,m_c(D_t^+)
 =\sqrt{\frac{t+6\beta_c}{t}}\,
   m_c\!\left(\frac{36\beta_c^2}{t+6\beta_c}\right).
 \quad}
 \tag{RFM19}
\]
Its right side tends to zero by the established original critical continuity. This supplies an explicit modulus version of RP44, which already proves qualitative decay by local radius and boundary control.

RFM19 permits a positive radial spontaneous magnetization at every finite \(t\). Neither a value nor a rate for the original modulus is inserted. The statement does not establish that \(\beta_c\) equals the radial magnetic transition point at any finite \(t\), and it does not move the radial family to the curve \(\beta_{\rm sp}(t)\).

## 7. Same-normalization matched-amplitude interface

Use the exact original full Gaussian source from MR/LC and the current ENTRY:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 W_R=\sum_xw_R(x),\quad M_R=\sum_xw_R(x)\sigma_x,\quad
 C_R=E_{\beta_c}^{\rm f}M_R^2,
 \qquad R\ge1\text{ real}.
 \tag{RFM20}
\]
The complete source is restored before any large-\(R\) limit. In particular \(C_R\to\infty\), already from nonnegative original correlations and \(\sum_xw_R(x)^2\asymp R^3\). Retain the original normalization and define
\[
 E_R(u)=\frac{W_R}{u\sqrt{C_R}}\,
          m_c(u/\sqrt{C_R}),\qquad
 E^{\rm rad}_{R,t}(u)
   =\frac{W_R}{u\sqrt{C_R}}\,
          m_t(u/\sqrt{C_R}),\qquad u>0.
 \tag{RFM21}
\]
The second definition uses the same deterministic original \(W_R,C_R\). It is a homogeneous magnetic observable of the actual radial Gibbs state. It is not normalized by the radial Gaussian-source variance, and it is not being presented as the derivative of a radial Gaussian-source MGF.

**Corollary 4.** Let \(t_R>0\) satisfy
\[
 \frac{t_R}{\sqrt{C_R}}\longrightarrow\infty
 \quad\text{as all real }R\to\infty.
\]
For every compact interval \(0<u_-\le u\le u_+<\infty\),
\[
 \boxed{\quad
 \sup_{u\in[u_-,u_+]}
 \left|
   \frac{E^{\rm rad}_{R,t_R}(u)}{E_R(u)}-1
 \right|
 \le C_{d,u_-,u_+}\frac{\sqrt{C_R}}{t_R}
 \longrightarrow0
 \quad\text{for all sufficiently large }R.
 \quad}
 \tag{RFM22}
\]
Every denominator is positive by \(m_c(h)\ge\tanh h>0\). This follows immediately from RFM18 at \(h=u/\sqrt{C_R}\), after choosing any fixed positive \(h_*\) and taking \(R\) large enough. The term \(1/t_R\) is absorbed by \(\sqrt{C_R}/t_R\).

Consequently the following two existence statements are equivalent for any such deterministic choice \(t_R\):

* There exist fixed \(u_0\ge2\), \(0<\theta<1\), and \(R_0\) such that \(E_R(u_0)\le\theta\) for all real \(R\ge R_0\).
* There exist fixed \(u_0\ge2\), \(0<\widetilde\theta<1\), and \(\widetilde R_0\) such that \(E^{\rm rad}_{R,t_R}(u_0)\le\widetilde\theta\) for all real \(R\ge\widetilde R_0\).

The margins need not be identical. If either response is eventually bounded by a fixed number below one, choose any strictly larger number still below one and use RFM22 in the appropriate direction. This proves the equivalence without asserting either premise.

The retained all-real-scale infrared bound \(C_R=O(R^5)\), already explicit in MR5, provides the sufficient deterministic example \(t_R=R^{5/2+\varepsilon}\) for any fixed \(\varepsilon>0\). The intrinsic condition in RFM22 is stronger information about its actual source normalization and assumes no variance exponent. This exponent example belongs only to homogeneous magnetic transfer. It is not a replacement for the different volume/pinning condition in WC's global four-point comparison.

For clarity about what remains unpaid, LC7 and the original homogeneous-field domination already imply
\[
 E_R(u_0)\le\theta<1
 \quad\Longrightarrow\quad
 \delta_R\ge\frac3{u_0^2}(\theta^{-1}-1)>0,
 \qquad
 \delta_R=\frac{3C_R^2-E M_R^4}{2C_R^2}.
 \tag{RFM23}
\]
The implication is credited prior work and follows at each fixed real \(R\) by finite positive-source Lee–Yang Jensen, then the original summable-source passage. RFM22 supplies a quantitative alternative representation of its premise. It does not supply that premise or a new lower bound on \(\delta_R\).

## 8. Separation from RS, SRT and the remaining original problem

The complete batch87 RS/RA and SRT manuscripts were read before this route was selected. RS/RA proves necessary local-channel costs for a complete odd posterior. SRT proves exact population fourth-moment transport for a different, one-replica sampled-spin variable; the sub-\(b_R\) schedule retains a calibrated numerator while its same-configuration quadratic risk diverges. Neither statement bounds \(m_c(u/\sqrt{C_R})\) above. Equating that sampled population deficit with a positive posterior-energy certificate would change both the observed quantity and the experiment.

The proof here instead adopts the actual RP/GW continuous Gibbs construction at positive parameter and its finite Wells comparisons. Its scale relation \(t_R\gg\sqrt{C_R}\) is a radial pinning requirement, not a spin query budget. No current transcript, FK root bias, conditional free-spin graph, or sample count is identified with that parameter.

The original target remains open. In particular:

* A fixed magnetic matching margin in RFM23 has not been proved for either side of RFM22.
* The result uses the original \(\beta_c\), not an identified critical radial state for each \(t\). A scale-uniform signed fourth-point response along a critically tuned radial path remains unavailable.
* The positive-field comparisons do not justify differentiating a limiting inequality four times at zero field, or interchanging its shrinking field with a zero-field derivative.
* There is no new fixed pure-power exponent or amplitude, full-real-mesh field-law selection, smooth separated-point kernel, complete OS/clustering argument or Möbius/SCT theorem. The original Schwartz mixed moments retain their already paid implication once the required field-law convergence exists.

## 9. Actual source and formation record

Every repository source below was fetched read-only at actual main **9e3c4db3b879bb5690167c51f7c30336b57948de**. Exact blob identities are given to make the adopted text unambiguous. Reading a complete prior review is source intake, not a new review vote.

| Source | Actual blob | Actual reading and use |
| --- | --- | --- |
| P337 work/radial-phase.md | f32b8eb45ab8e253c9229f15a6eac0782b6c4221 | Complete main proof; actual density, thermodynamic moment exhaustion, field-limit branch, finite Wells lower comparison RP35–RP39 and the scope of RP44 |
| P337 msg/review-radial-phase.md | a36d76f75356ef18b684ee694d57f6a314b108b9 | Complete direct review; source and exact corrected-main binding checked; no new vote |
| P337 work/gaussian-wells.md | 7c07936884c3886826403f28cd5f2f535b5981fd | Complete main proof; full Wells upper cone, noncompact finite positive-field comparison, Gaussian integration and added interaction row budget |
| P337 msg/review-gaussian-wells.md | 13d8598daf0bb4cee40c4475c28afe0da84b30fd | Complete direct review; exact main identity and all-real-parameter scope checked; no checker rerun |
| P336 work/batch15-spatial-magnetic-response.md | 656b67288e43c8fc86d6941276f735e669c8e25b | Complete main proof; original field convention, full Gaussian source, critical continuity input, fixed-amplitude obligation and all-real-scale variance bounds |
| P336 work/batch15-relative-deficit-capture.md | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | Complete main proof; actual Jensen response and its source/volume order; RFM23 is an adopted implication |
| Own work/raw-spin-complete-overlap-budget.md | 2e42e0748c8757cfe099e0e44734b3fbd59c19ef | Complete main proof for route comparison only; not a premise |
| Own work/relative-binder-random-spin-queries.md | c075a6c95e3f36cea42518b1eff70d98efdc7fd5 | Complete main proof for route comparison only; not a premise |
| Own work/balanced-source-radial-curvature.md | e85006e1a83a67c7b0e62e5c4c97c2a9ef4812e9 | Complete main proof for route comparison; its auxiliary zero-time coefficient is not used at positive \(t\) |
| Own output/batch87-report.md and current ENTRY | a6b6d66b378121ef0baa7b086f631fdd79c25da0; e431d8b613f38c0c8827c39f5d0b446830d1bd4d | Complete report and complete new batch87 ENTRY segment; source history and unresolved fixed-amplitude condition |
| P337 work/radial-matching.md | 5ae5a64cfe2becb8ac182b0165c91289592431b2 | Complete main proof for adjacent-route comparison only; no matching inequality used |
| P337 output/batch-008.md and input/source-008.json | 5eb6b072e46678f08522723d2e69fdc37d5493fe; 2192952304ba9c7f55e7cee0120e06b0dab97028 | Report opening and RP/GW sections; source results/identity entries inspected. No complete report/index audit is claimed |
| P337 work/matching-currents.md | 5e6ed169f313c247fddfea9dc572405d68e18bda | Opening statement through part of its actual-covariance section, approximately first 8000 characters; only comparison-scope context, no proof premise |

The classical GHS input was checked against the original publisher record for R. B. Griffiths, C. A. Hurst and S. Sherman, “Concavity of Magnetization of an Ising Ferromagnet in a Positive External Field,” Journal of Mathematical Physics 11 (1970), 790–795, DOI https://doi.org/10.1063/1.1665211. The opened publisher page supplied its statement and bibliographic scope, not the complete paper proof. The general finite-graph inequality was also read as Theorem 1.5 and its derivative Corollary 1.6 in the primary research paper F. Camia, C. Garban and C. M. Newman, https://arxiv.org/pdf/1205.6612v4, pp. 3–4, together with its field convention. The planar magnetic exponent and RSW estimates of that paper are not adopted. The complete GHS proof is credited classical input, not claimed reconstructed here. Critical Ising continuity and positive-field state identification are retained in the complete MR/RP source scope; their long primary proofs were not newly audited by this author.

Lemma 1 includes the complete finite heat-bath proof needed here. The remaining new work consists of applying that field compensation to both actual finite Wells comparisons, retaining the Gaussian mean in the upper model, passing the positive-field thermodynamic limits, and deriving the explicit relative and original-normalization estimates. The earlier RP/GW authors supplied those already published inputs; no contribution to this new formation is inferred from their source authorship.

This author did not contribute to the concurrent root, boundary or current branches' prospective batch88 manuscripts. Root received only an early direction/status message and no root mathematical amendment had been incorporated at this freeze. A separate complete nonauthor reviewer must assess this whole candidate before adoption. No mathematical program, numerical integral, simulation, symbolic checker or previous checker was run. Code was used only for source retrieval, manuscript saving and text identity. All changes are confined to the assigned scratch intake directory; no repository tree, commit or ref was written.

