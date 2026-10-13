# All-real tails of the original initial and guarded likelihoods

Ising 3.3.1. IGT-v1 is a complete single-author candidate by `/root/peer_audit_c`, formed after the separate bounded attachment-cost attempt was frozen. The original non-Gaussian conformal-limit problem remains **OPEN**. This manuscript has no independent review yet.

The estimates below concern the actual four-mark initial likelihood and the proper stopped likelihood of the existing covariance-guarded NS observation. They give explicit all-real scale bounds, including an all-real logarithmic ceiling for its whole information and a quantitative terminal overshoot tail. No target-blind replacement of an attachment density is used. The scale losses are essential: no fixed-threshold uniform integrability, full attachment-cost payment, positive response, or completion of O1–O5 follows.

## 1. Original law and inherited contracts

Use the prescribed infinite-volume free critical zero-field nearest-neighbor Ising state on \(\mathbb Z^3\). At every real \(R\ge1\), retain
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 G_{uv}=\langle\sigma_u\sigma_v\rangle,\quad
 F_R(u)=\sum_v w_R(v)G_{uv},\quad
 \lambda_R=F_R(0),\quad V_R=\sum_u w_R(u)F_R(u).
 \tag{IGT1}
\]
The original ordered pair prior, full probability, initial density, and finite initial source measure are
\[
 \pi_R(a,b)=\frac{w_aw_bG_{ab}}{V_R},\qquad
 P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},\qquad
 \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}{G_{ab}G_{xy}},\qquad
 d\Gamma_R=\xi_R\,d(P_R)_U.
 \tag{IGT2}
\]
Here \(U=(a,b,x,y)\). Ordered repeated physical labels are included; symmetric difference changes source parity only. Both full integer currents, all positive even counts, the original NS rule, the ordinary completion and any already appended original physical probability kernel remain. The displayed probability kernel integrates to one at each U; it is not the proper four-source law. Positivity of every original covariance follows from a finite positive path. The original source mass is
\[
 c_R=\Gamma_R(1)=E_{P_R}\xi_R
 =\frac{\langle M_{w_R}^4\rangle}{V_R^2}\in[1,3],\qquad \xi_R\ge1.
 \tag{IGT3}
\]
It is never silently normalized to one.

The first direct input is the already reviewed and actually accepted peer333 [SPL](../input/received/p81/75f82c49e6631a16ab084631f202283ceb12099d-SPL-main.md.txt), with its [whole review](../input/received/p81/0e39ae905d8d9ae85ccf3af530a5c46745797fb8-SPL-review.md.txt) and [actual author response](../input/received/p81/9f0b7de75851e87fea6f8ccdbb16cde31b1f77db-SPL-actual-acceptance.md.txt), at the fixed commit recorded in the source ledger. In particular SPL7,11,13 and its explicitly proved coarse comparison give fixed positive constants such that
\[
 F_R(u)\le\lambda_R,\quad V_R\ge c_G W_R\lambda_R,
 \quad W_R\asymp R^3,\quad 1\le\lambda_R\le C_I R^2,
 \quad W_{s}\le(s/R)^3W_R\quad(s\ge R),
 \tag{IGT4}
\]
\[
 \frac1{G_{xy}}\le C_D\{\lambda_R(1+n/R)^3
              +n\sqrt{\lambda_R}(1+n/R)^{3/2}\},\qquad
 \frac1{G_{xy}}\le C_D'(1+n)^2,
 \quad n=|x-y|_1 .
 \tag{IGT5}
\]
These are original homogeneous-lattice bounds, including the diagonal and every real R. SPL obtains them from the stated Duminil-Copin–Panis critical lower bound, MMS and infrared input. Its shell calculation and Gaussian dilation are credited to SPL; they are not new here. No original-lattice lower bound is applied to a random deleted graph.

The second direct input is own [GI](ns-covariance-guarded-information-bound.md), the complete P32 guarded-information theorem and its [complete nonauthor review](review-p32-guarded-information.md). Let \(\sigma\le T\) be precisely a legitimate common stopped observation of the original NS record, with its original local kernels, such that for a fixed \(0<\rho_0<1\)
\[
 \frac{G_{H_\sigma}(x,y)}{G_{xy}}\ge\rho_0.
 \tag{IGT6}
\]
The original CR observation with its prospective covariance guard is an instance; its physical likelihood cap is not changed here. Deletion monotonicity preserves this guard at every preceding prefix, including a read crossing answer. GI's proper first-source finite measure \(N_1^\sigma\) has density and initial marginal
\[
 \frac{dN_1^\sigma}{dP_R}=Z_\sigma,\quad
 Z_k=\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
                {g_{H_k}(S_{1,k})G_{xy}},\quad
 Z_0=\xi_R,\quad (N_1^\sigma)_U=\Gamma_R .
 \tag{IGT7}
\]
In this density formula P_R is restricted to the stopped observation; expectations of stopped functions may equivalently be taken under the full original P_R. No proper-law future kernel beyond that observation is asserted. The first-source likelihood is a proper stopped density, not an assumed terminal moment of the initial variable. Its fixed-U conditional normalization is \(Z_\sigma/\xi_R\). GI proves the pathwise marked ceiling
\[
 \rho_0\le Z_{k\wedge\sigma}\le
 B_{xy}(\rho_0):=\frac1{\rho_0G_{xy}^2},\qquad
 1\le\xi_R\le G_{xy}^{-2}.
 \tag{IGT8}
\]
For clarity, the finite ingredient is GKS applied in both directions:
\(G_H(x,y)\le g_H(S\triangle xy)/g_H(S)\le G_H(x,y)^{-1}\).
The second inequality applies GKS to \(S\triangle xy\) and xy. Feasible factors in other components cancel. Repeated target marks give ratio one. GI's fixed-source critical passage and proper stopped construction are retained, not reconstructed from mere cylinder convergence in this note.

## 2. Actual source-measure Gaussian integrability

Write \(\mu_R(z)=w_R(z)F_R(z)/V_R\), and define the deterministic mark function
\[
 Q_R(x,y)=\frac{|x|_2^2+|y|_2^2}{R^2}.
 \tag{IGT9}
\]
The all-label four-spin upper pairing bound is
\(g(a\triangle b\triangle x\triangle y)\le G_{ab}G_{xy}+G_{ax}G_{by}+G_{ay}G_{bx}\).
Summing the other three labels with their original Gaussian coefficients shows, term by term, that
\[
 \Gamma_R\{x=z\}\le3\mu_R(z),\qquad
 \Gamma_R\{y=z\}\le3\mu_R(z),\qquad
 \mu_R(z)\le\frac{w_R(z)}{c_GW_R}.
 \tag{IGT10}
\]
Each pairing has the same one-mark marginal \(\mu_R\). This is GI18–20's existing source marginal, reproduced to identify the original measure. It does not make x and y independent under \(\Gamma_R\).

Put \(\theta=1/8\). The pointwise arithmetic-geometric-mean inequality gives
\(e^{Q_R/8}\le\{e^{|x|_2^2/(4R^2)}+e^{|y|_2^2/(4R^2)}\}/2\).
Using IGT4 and10, therefore,
\[
 \int e^{\theta Q_R}\,d\Gamma_R
 \le\frac3{c_G}\frac{W_{\sqrt2R}}{W_R}
 \le\frac{3\,2^{3/2}}{c_G}=:C_0,
 \qquad \int Q_R\,d\Gamma_R\le C_0/\theta.
 \tag{IGT11}
\]
The last inequality uses \(u\le e^u\) for \(u\ge0\). All four source coefficients and the actual \(V_R^2\) are retained until their exact one-coordinate marginal has been computed. There is no change to \(P_R\), \(\Gamma_R\), source width, or conditional current law.

## 3. Two paid all-real marked ceilings

There is one fixed \(C_*\ge1\), depending only on the original model, such that with
\[
 A_R=R^2\lambda_R,\qquad
 K_R(\rho_0)=C_*A_R/\rho_0,\qquad
 \widehat K_R(\rho_0)=C_*R^4/\rho_0,
 \tag{IGT12}
\]
the following two bounds hold simultaneously for every ordered target pair:
\[
 B_{xy}(\rho_0)\le K_R(\rho_0)(1+Q_R)^3,
 \qquad B_{xy}(\rho_0)\le\widehat K_R(\rho_0)(1+Q_R)^2.
 \tag{IGT13}
\]
Here is the entire deduction. In IGT5, \(\lambda_R\le\sqrt{C_I}R\sqrt{\lambda_R}\), while
\(n(1+n/R)^{3/2}\le R(1+n/R)^{5/2}\le R(1+n/R)^3\).
Thus \(G_{xy}^{-1}\le C R\sqrt{\lambda_R}(1+n/R)^3\).
Also \(n/R\le\sqrt6\sqrt{Q_R}\), so
\((1+n/R)^2\le12(1+Q_R)\).
Squaring the first covariance bound proves the first IGT13 after fixing a large enough C_*. For the second use the coarse IGT5, \(1+n\le R(1+n/R)\) since \(R\ge1\), and the same squared-distance comparison. No unproved source envelope or H-scale selection has entered.

IGT11–13 imply, separately for the pairs \((K,d)=(K_R,3)\) and \((\widehat K_R,2)\),
\[
 \int \exp\{\theta(B_{xy}/K)^{1/d}\}\,d\Gamma_R
 \le e^\theta C_0=:C_1.
 \tag{IGT14}
\]
The constants \(C_*,C_0,C_1,\theta\) are independent of R, the physical cap, the observation, its duration and \(\rho_0\). Dependence on the guard is displayed in K. A smaller K in one formula does not justify replacing the other formula's exponent.

## 4. True initial and stopped tails, including the whole observed maximum

Let \(Z_*^\sigma=\sup_{k\ge0}Z_{k\wedge\sigma}\). This is a measurable function of the actual stopped record. IGT8 bounds it by the same mark function B, without a mean-lifetime assumption. Proper change of measure, not a Doob estimate applied to \(\xi_R\), gives
\[
 E_{P_R}\!\left[Z_\sigma
   \exp\{\theta(Z_*^\sigma/K)^{1/d}\}\right]
 =\int \exp\{\theta(Z_*^\sigma/K)^{1/d}\}\,dN_1^\sigma
 \le C_1
 \tag{IGT15}
\]
for both pairs in IGT14. Consequently, for every \(u\ge0\),
\[
 N_1^\sigma\{Z_*^\sigma>u\}
 \le C_1 e^{-\theta(u/K)^{1/d}},\qquad
 E_{P_R}[Z_\sigma\mathbf1_{\{Z_\sigma>u\}}]
 \le C_1 e^{-\theta(u/K)^{1/d}}.
 \tag{IGT16}
\]
The total finite mass is still c_R, and the bounds may exceed it for small u. For every fixed real \(p>1\), maximizing \(v^{p-1}e^{-\theta v^{1/d}}\) for \(v\ge0\) shows
\[
 E_{P_R}Z_\sigma^p\le C_{p,d}K^{p-1},
 \qquad E_{P_R}Z_\sigma=c_R.
 \tag{IGT17}
\]
The maximum is finite (substitute \(s=v^{1/d}\)); there is no uniform-in-order assertion. These bounds retain the original crossing overshoot.

For the initial variable only, use the last inequality of IGT8 and repeat IGT11–14 with \(\rho_0=1\). This does not impose a new guard-one later observation. Since \(d\Gamma_R=\xi_Rd(P_R)_U\), it gives in particular
\[
 \begin{split}
 &E_{P_R}\!\left[\xi_R
   e^{\theta(\xi_R/(C_*R^2\lambda_R))^{1/3}}\right]\le C_1,
 \qquad
 E_{P_R}\!\left[\xi_R
   e^{\theta\sqrt{\xi_R/(C_*R^4)}}\right]\le C_1,\\
 &H_R(u):=E_{P_R}[\xi_R\mathbf1_{\{\xi_R>u\}}]
 \le C_1\min\left\{
 e^{-\theta(u/(C_*R^2\lambda_R))^{1/3}},
 e^{-\theta\sqrt{u/(C_*R^4)}}\right\}.
 \end{split}
 \tag{IGT18}
\]
This estimates \(\xi_R\) itself, not its conditional target mean. Thus it does not require a target-blind event inside \(H_R\). Appending the unchanged complete current or physical kernel does not change IGT18. For example, \(u_R=C_*R^4s_R^2\) with any deterministic \(s_R\to\infty\) makes \(H_R(u_R)\to0\) at every real scale. This is a moving-threshold statement, not fixed-threshold uniform integrability.

## 5. Whole guarded information at every real scale

Retain GI's actual first-color conditional-history cost for an arbitrary initial event \(D\subseteq\{U\}\):
\[
 \mathcal C_D^\sigma
 =E_{P_R}\mathbf1_D\sum_{k<\sigma}
       Z_k\,d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k}).
 \tag{IGT19}
\]
The second-color kernel is unchanged. GI proves its finite entropy identity and its old-normal-completion refinement. If \(\Gamma_E\le\Gamma_R\) is the initial marginal of the old full-T successful submeasure and \(m_D=\Gamma_E(D)\), the precise inherited inequality is
\[
 \mathcal C_D^\sigma+\int_D\log\xi_R\,d\Gamma_R
 \le\int_D\log B_{xy}\,d\Gamma_E+\Gamma_R(D)/e.
 \tag{IGT20}
\]
The old successful mass m_D is neither the full source mass c_R nor a newly observed crossing mass. This decomposition does not reveal the old future success flag at \(\sigma\) or change any original transition kernel. GI already establishes integrability before subtracting the initial entropy.

By the first IGT13, \(\log B_{xy}\le\log K_R+3\log(1+Q_R)\). Now \(\Gamma_E\le\Gamma_R\), \(\log(1+Q_R)\le Q_R\), and IGT11 give the all-real bound
\[
 \boxed{\quad
 \mathcal C_D^\sigma+\int_D\log\xi_R\,d\Gamma_R
 \le m_D\log\!\left(\frac{C_*R^2\lambda_R}{\rho_0}\right)+C_2.
 \quad}
 \tag{IGT21}
\]
One may take \(C_2=3C_0/\theta+3/e\). The constant is uniform over the initial event, every admitted observation, its cap and its guard; guard dependence is already in the logarithm. The nonnegative initial entropy term can be dropped, since \(\xi_R\ge1\). As \(\lambda_R\le C_I R^2\), this is an \(O(1+\log R+\log(1/\rho_0))\) whole-information ceiling at every real scale, with its actual m_D retained. It improves GI21's unconditional O(R) bound and does not replace GI's possibly stronger bound on its separately stipulated H family. It is not asserted to be \(o(\log(1/\delta_R))\).

## 6. Paid large overshoots of that same observation

For any actual terminal event \(O\subseteq\{Z_\sigma>\Lambda\}\), \(\Lambda>1\), put
\[
 \Omega_O(\Lambda)=\int_O
   \left[\log(Z_\sigma/\Lambda)-1+\Lambda/Z_\sigma\right]dN_1^\sigma.
 \tag{IGT22}
\]
The nonnegative bracket is at most \(\log(Z_\sigma/\Lambda)\) on O. Dropping O before integrating the nonnegative mark function is therefore legitimate:
\[
 0\le\Omega_O(\Lambda)
 \le\int[\log(B_{xy}/\Lambda)]_+\,d\Gamma_R
 \le\frac{dC_1}{\theta u_0}e^{-\theta u_0},
 \quad u_0=(\Lambda/K)^{1/d},\quad \Lambda\ge K,
 \tag{IGT23}
\]
for either \((K,d)\) of IGT14. To check the last inequality, the middle integral equals
\(\int_0^\infty\Gamma_R(B_{xy}>\Lambda e^v)\,dv\).
IGT14 bounds it by
\(C_1\int_0^\infty e^{-\theta u_0e^{v/d}}dv
=dC_1\int_{u_0}^\infty e^{-\theta t}dt/t
\le dC_1e^{-\theta u_0}/(\theta u_0)\).
Tonelli applies to nonnegative integrands, including atoms. This estimates the exact retained terminal functional; it does not introduce a new cap or assert that a given original cap is above K. It gives no small bound in the unproved complementary range merely by changing the notation for \(\Lambda\).

## 7. Original-law limits, attribution and remaining gap

Every new estimate is made on the already constructed original critical law, at one fixed real R first. IGT4–5 concern its true covariance. GI provides the proper finite-source/free-box and fixed-deletion passage and the actual stopped law; we do not assert a finite-volume version of the critical lower bound uniformly over all free boxes. The full Gaussian sums are restored at that fixed R and are estimated by nonnegative summation. IGT11–18 provide their displayed finite integrability directly. Only then does R vary through all real radii, or do the stated numerical thresholds move. No H/SQ/collapse family is selected or intersected, no presumed power normalization is substituted, and no physical cap is sent to infinity inside a process.

The direct new deductions are the quantitative all-real marked ceilings and their original likelihood/source-mass tails, maximum and moment bounds, the same-observation whole-information improvement, and the paid above-scale overshoot. Reverse GKS, the actual stopped density and initial marginal, proper whole entropy, old-success refinement and Gaussian one-mark domination are GI's earlier results. SPL owns the new critical inverse-covariance estimates. Its own logarithmic first-power pool estimates concern different observables and are not presented as IGT18. The earlier ICT result already identifies the original initial likelihood tail and transfers it to the actual attachment density; its fixed-R integrability and selected-scale moments are not claimed anew.

There remains a material distinction from the original attachment problem. Actual \(j_F\) includes the original allocation \(m_k\omega_k/\varpi_k\), its exterior source square, restored hit and completed future masks. It is not generally bounded by \(\xi_R\), and IGT18 cannot be integrated against it by dropping those factors. The old inequality \(j_F^2\le\xi_RY_f\) still leaves its actual \(E Y_f\) cost. No bound on that cost, common-output inverse moment, positive selected mass, positive scalar/restoration response or complete unguarded/low-covariance history is proved here. The actual guarded likelihood Z is not the physical Gaussian output likelihood occurring in a \(p^{-3}\) fee.

The exploratory source check also read older path-capacity/Binder material. A proposed bounded-source Binder floor was already known and was rejected as new work; no such argument is a premise. The preceding source-projection, target-blind and inverse-output shortcuts remain excluded as recorded in the separately frozen failed attempt. The present estimate retains the actual initial density throughout instead of applying any of those shortcuts.

All mathematics was derived manually by the sole author. Parent supplied the research objective and navigation, not the present formulas, constants, proof or repairs. The author has prior ASP/TCL authorship and other disclosed review roles, but none is an independent vote on IGT. Root's earlier GI authorship is a dependency role, not a contribution to this later deduction. Other units were read only. No numerical, symbolic, simulation or received helper program was run. Complete new-manuscript review, actual author reception and adoption are future steps; this author-stage manuscript does not pre-certify them.

Direct readable source copies and exact immutable paths are in `sources/` and the accompanying personal ledger. SPL's main, whole review and actual author response, and GI's main, whole review and historical adoption/source records were personally read. Older source readers' ranges are not inherited as this author's reading. External primary ancestry is adopted through the explicit reviewed SPL contract; no new whole-primary audit or new ancestor review vote is claimed. All original O1–O5 remain OPEN.
