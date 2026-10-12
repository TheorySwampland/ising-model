# Conditional original-root moments and quantitative terminal-pool response gates

Ising 3.3.4. RGT-v1 author candidate, 2026-10-12 UTC. Authors: /root/explore_activation and /root. Root proposed the explicit original-P root-moment hypothesis with r greater than the density conjugate exponent, and the fixed/growing response-gate question. This author derived the quantitative bounds, constants, sine extension and calibrations below; root requested the explicit tail-supremum and symbol checks. This is a new conditional candidate, separate from frozen ICT and from any root-moment candidate formed by other authors. It has no independent review at formation.

**The original-P high root moment is a hypothesis throughout.** No OPRM candidate, proof, review or unpublished root-moment result has been received or adopted here. The conclusions below do not prove that hypothesis, positive original response, a native information comparison, or the original non-Gaussian conformal limit. Original problem: **OPEN**.

## 1. Exact original law and the hypothesis

Fix a specified family \(\mathcal R\subset[1,\infty)\) of real source scales. Use the prescribed infinite critical free nearest-neighbor Ising state, with the complete original Gaussian source and normalizers
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 V_R=\sum_{a,b}w_aw_bG_{ab}>0,\quad
 \lambda_R=\sum_z w_zG_{0z}>0,\quad p=\tanh^2\beta_c>0.
 \tag{RGT1}
\]
The probability \(\mathbf P_R\) is exactly PPD1–3/MGC1–3: independently sample two ordered pairs with the same prior \(\pi_R(a,b)=w_aw_bG_{ab}/V_R\); the first pair generates currents with sources \((a\triangle b,\varnothing)\), while the second pair is the independent target. All physical coincidences stay marked. Keep the original nominal NS rule, fixed query order, proper stop including exclusion of the prospective target-separating answer, and its actual ordinary completion. The full current is \(N=n_1+n_2\).

Let \(K\) be the complete positive-N component of the original generating mark a. It includes all genuine positive even counts. Let \(E=A\cup V(F)\) be that ordinary-completed original pool, and \(W_D=\sum_{z\in D}w_R(z)\). No observer is translated to the sampled root. No source is retuned after deletion or completion, and no proper four-source or FK mass-biased law replaces \(\mathbf P_R\).

Fix once and for all
\[
 1<q<2,\quad q'=\frac q{q-1}>2,\quad r>q',\qquad
 \sup_{R\in\mathcal R}E_{\mathbf P_R}(W_K/\lambda_R)^r\le C_r<\infty.
 \tag{RGT2}
\]
The last inequality is the explicit root-moment hypothesis. Constants may depend on the fixed q,r and C_r. The theorem also permits a stated finite bound \(C_r(R)\) at each scale if its resulting costs are retained; none is silently made uniform. Pointwise positivity of the weights, finite-R boundedness \(W_K\le W_R\), the old original-P second moment, and a high moment under a different law do not prove the uniform assertion RGT2.

A nonnegative density \(j_R\), measurable before the physical kernel is sampled, may depend on the full original current and its actual completed record. Put
\[
 B_q(R)=\|j_R\|_{L^q(\mathbf P_R)}<\infty,\quad
 d\mathfrak F_R=j_R\,d\mathbf P_R,\quad m_R=E_{\mathbf P_R}j_R\le B_q(R).
 \tag{RGT3}
\]
The physical kernel and original Gaussian observation channel are appended unchanged. Concretely the original full-graph kernel gives independent fair component colors on complete positive-N components, retains the original augmentation coins of probability \(1-e^{-2\beta_c}\) on equal-color edges, assigns independent fair first-spin signs to augmented components, and obtains the second spin by multiplying by its raw-component color. It is the original \(K_{\mathbb Z^3}(N)\), not a fresh kernel on the deleted graph. The density is unnormalized. A later use of a normalized law must divide by its actual positive \(m_R\). The particular ICT attachment density is one possible application only when its own complete hypotheses and actual costs hold.

## 2. Genuine padding transfers the hypothesized root moment

Use precisely the unselected coarse field \(\mathscr H_{\rm par}=\sigma(\bar\beta,c,d)\) of PPD. It retains the nominal queried parities and target marks, but is not enlarged by integer amplitudes, selection data, physical signs or outputs. The real positive queried set T obeys \(A\subseteq T\subseteq E\) and \(T\subseteq K\). The old actual-padding statement PPD4 is
\[
 pW_E\le E_{\mathbf P_R}[W_T\mid\mathscr H_{\rm par}].
 \tag{RGT4}
\]
It uses the original double-even queried positivity probability p; after full integer answers are known these bits are fixed and are not resampled.

Since E is coarse-field measurable, conditional Jensen for the convex power r, followed by T contained in K, gives
\[
 p^rW_E^r\le
       \big(E[W_T\mid\mathscr H_{\rm par}]\big)^r
 \le E[W_T^r\mid\mathscr H_{\rm par}]
 \le E[W_K^r\mid\mathscr H_{\rm par}].
 \quad
 E_{\mathbf P_R}Z^r\le K_r:=p^{-r}C_r,\qquad Z=W_E/\lambda_R.
 \tag{RGT5}
\]
At a fixed R every quantity is bounded by a deterministic power of W_R, so this calculation is literal. Under the hypothesized uniform root bound, its last constant is uniform on exactly \(\mathcal R\). For variable C_r(R), replace K_r by \(K_r(R)=p^{-r}C_r(R)\).

There is no pointwise assertion \(W_E\le p^{-1}W_K\). There is also no Jensen calculation under the selected measure or with j inside the coarse conditional law. All later density bounds use the unselected moment RGT5. This transfers an assumed original root moment; it does not turn the old conditional \(C_N/V_R\) estimate, with its \(V_R/\lambda_R^2\) cost, into a paid version of RGT2.

## 3. A quantitative tail lemma with a higher original moment

For this section let P be any probability, with nonnegative j,Z,Y satisfying
\[
 \|j\|_q=B<\infty,\quad EZ^r\le K<\infty,\quad
 Ee^{Y/c}\le A<\infty,\quad c>0,\ A\ge1,\quad r>q',
 \quad
 \tau=\left(\frac1{q'}-\frac1r\right)^{-1},\quad
 \gamma=\frac r{q'}-1=\frac r\tau>0.
 \tag{RGT6}
\]
The symbol \(\tau\) is the third Hölder exponent, not the sine frequency used later. In the present q range, \(\tau>q'>2\), and \(1/q+1/r+1/\tau=1\).

For every \(L\ge1\), define the deterministic split
\[
 T_L=c(\tau+r)\log(eL)=c\tau(1+\gamma)\log(eL).
 \quad
 E[jZY1_{\{Z>L\}}]\le
 Bc(\tau+r)\log(eL)
 \left[K^{1/q'}L^{-\gamma}
       +K^{1/r}A^{1/\tau}(eL)^{-(1+\gamma)}\right].
 \tag{RGT7}
\]
**Proof.** On \(Y\le T_L\), Hölder with q,q' and the strict inequality q' less than r give
\[
 E[jZY1_{\{Z>L,Y\le T_L\}}]
 \le BT_L(E[Z^{q'}1_{\{Z>L\}}])^{1/q'}
 \le BT_L K^{1/q'}L^{1-r/q'}
 =BT_LK^{1/q'}L^{-\gamma}.
 \tag{RGT8}
\]
Here \(Z^{q'}1_{\{Z>L\}}\le L^{q'-r}Z^r\). For the other part, \(T_L\ge c\tau\), because r is positive and \(\log(eL)\ge1\). The function \(y^\tau e^{-y/c}\) is nonincreasing for \(y\ge c\tau\): its derivative has the sign of \(\tau-y/c\). Therefore
\[
 E[Y^\tau1_{\{Y>T_L\}}]
 \le A T_L^\tau e^{-T_L/c},\qquad
 E[jZY1_{\{Y>T_L\}}]
 \le BK^{1/r}A^{1/\tau}T_Le^{-T_L/(c\tau)}
 =BK^{1/r}A^{1/\tau}T_L(eL)^{-(1+\gamma)}.
 \tag{RGT9}
\]
The middle bound uses Hölder with q,r,\(\tau\), after dropping the Z gate. It assumes no independence or conditional measurability of j. Adding proves RGT7. The same exponential supremum without a tail gives
\[
 \|Y\|_\tau\le \frac{c\tau}{e}A^{1/\tau},\qquad
 E[jZY]\le BK^{1/r}\frac{c\tau}{e}A^{1/\tau}<\infty.
 \tag{RGT10}
\]
At K=0, Z is zero almost surely, and all response bounds vanish. At B=0, j is zero almost surely. The inequalities still hold with these conventions. No normalized measure is formed in this proof. This is the MGC9–11 splitting mechanism with its higher-moment cost and different exponent explicitly proved. \(\square\)

For fixed q,r,c,A,K, a convenient single coefficient is
\[
 C_{\rm tail}=c(\tau+r)\big[K^{1/q'}+K^{1/r}A^{1/\tau}\big],
 \qquad E[jZY1_{\{Z>L\}}]\le C_{\rm tail}B\log(eL)L^{-\gamma}.
 \tag{RGT11}
\]
The displayed constant is deliberately no smaller than RGT7's exact coefficient. Constants blow up as r approaches q'; no endpoint or varying-exponent uniformity is asserted.

## 4. Application to the actual normalized response and its gates

For the original physical kernel given all pre-color information, write \(E_N\) for kernel expectation and set, exactly as in PPD/MGC,
\[
 A_N=E_N(M_w^1)^2,\quad Y=A_N/V_R,\quad
 \mathcal T_N(w,v)=E_N[M_w^1M_w^2M_v^1M_v^2],\quad
 D_N=\frac{\mathcal T_N(w,w1_E)}{\lambda_RV_RW_E}.
 \tag{RGT12}
\]
The old actual-kernel inputs are \(0\le D_N\le ZY\) and \(Ee^{Y/8}\le3\). The first uses the nonnegative physical mixed expansion before selection; the second is MGC4's original MCE moment input. Set D_N to zero if W_E=0. In the nonzero-prior Gaussian experiment, E contains a positive-weight generating mark, so W_E is positive almost surely.

Define the actual unnormalized responses
\[
 \mathcal J_R=E[j_RD_N],\qquad
 \mathcal J_{R,L}=E[j_RD_N1_{\{W_E\le L\lambda_R\}}].
 \tag{RGT13}
\]
RGT5–10 apply with \(K=p^{-r}C_r,\ c=8,\ A=3\). In particular \(\mathcal J_R\) is finite and
\[
 0\le\mathcal J_R-\mathcal J_{R,L}
 \le 8B_q(R)(\tau+r)\log(eL)
 \left[K^{1/q'}L^{-\gamma}
       +K^{1/r}3^{1/\tau}(eL)^{-(1+\gamma)}\right]
 \le C_{\rm tail}B_q(R)\log(eL)L^{-\gamma}.
 \tag{RGT14}
\]
This bound is independent of the original channel intensity. It neither changes j nor conditions the padding on selection. The gate is a record-measurable part of an observable on the same experiment.

If RGT2 holds uniformly on \(\mathcal R\) and \(\sup_{\mathcal R}B_q(R)\le B_0<\infty\), the response loss tends to zero uniformly as L tends to infinity. Consequently any separately proved lower bound \(\mathcal J_R\ge a_0>0\) on that same family admits one finite L, fixed before R varies, such that
\[
 C_{\rm tail}B_0\log(eL)L^{-\gamma}\le a_0/2,\qquad
 \mathcal J_{R,L}\ge a_0/2\quad(R\in\mathcal R).
 \tag{RGT15}
\]
Since the function tends to zero, such an L exists. By nonnegativity the converse lower-response implication is immediate. The corresponding positive-liminf equivalence holds on a tail of exactly the specified family. This creates no positive family.

For growing costs, let \(a_R>0\) be an actual separately proved response lower bound. A chosen \(L_R\ge1\) pays a relative response tail if
\[
 \frac{B_q(R)\log(eL_R)}{a_RL_R^\gamma}\longrightarrow0.
 \tag{RGT16}
\]
Then \(\mathcal J_{R,L_R}\ge a_R/2\) eventually. This is a growing gate, not a uniform fixed gate. For example, if \(B_q(R)\le b_0R^b\), \(a_R\ge a_0R^{-d}\), b,d nonnegative, taking \(L_R=R^\ell\) with \(\ell>(b+d)/\gamma\) gives the limit, by the explicit factor \(R^{b+d-\ell\gamma}(1+\ell\log R)\). Variable root-moment constants must instead be inserted in both terms of RGT14 and paid there.

For each fixed scale, \(m_R=0\) implies j=0 almost surely and all unnormalized quantities vanish. If \(m_R>0\), division of RGT14 by \(m_R\) is the normalized response-tail estimate: its norm cost is \(B_q(R)/m_R\). Uniformity of B alone must not be called uniformity of this quotient. An actual positive \(\mathcal J_R\) excludes \(m_R=0\), but no quantitative mass lower bound is presumed.

## 5. A paid sine-trial extension for an Lq density

This section explicitly extends PPD27's bounded-density integration step; it does not invoke MGC17–20 for an unbounded density without a new estimate. Define the fixed constant
\[
 H_q=\frac{8q'}e\,3^{1/q'},\qquad
 E[j_RY]\le B_q(R)\|Y\|_{q'}\le B_q(R)H_q .
 \tag{RGT17}
\]
Indeed \(y^{q'}e^{-y/8}\le(8q'/e)^{q'}\) for every nonnegative y, and \(Ee^{Y/8}\le3\). This step needs only fixed q greater than one, not RGT2.

Keep the original two observation outputs and define, for a sine frequency \(\theta>0\),
\[
 O_z^i=\sqrt{\alpha_Rw_z/\lambda_R}\,\sigma_z^i+\zeta_z^i,\quad
 S_i=\sum_{z\in E}\sqrt{w_z/W_E}\,O_z^i,\quad
 F_{\theta,L}=\frac12\left(1+
   1_{\{W_E\le L\lambda_R\}}\sin(\theta S_1)\sin(\theta S_2)\right).
 \tag{RGT18}
\]
The \(\zeta_z^i\) are the original independent standard Gaussian noises; \(\theta\) is unrelated to the Hölder exponent \(\tau\). Set S_i=0 when W_E=0. At a nonzero pool the coefficient vector has norm one. The old kernel/source construction makes this statistic measurable from the original record and outputs on E only. It lies in [0,1], has fixed-record Gaussian Lipschitz constant at most \(\theta/\sqrt2\), and changes neither the channel intensity nor the experiment.

At fixed pre-color data, global reversal of all component q signs centers \(U=M_w^1M_w^2/V_R\). Moreover \(E_N|U|\le Y\), using Cauchy and equal replica second moments. Thus \(\int U\,d\mathfrak F_R=0\), and this integral is absolutely defined by RGT17. Conditional Gaussian averaging gives the common factor \(e^{-\theta^2}\), since each noise-weighted sum is a standard Gaussian and the two noise families are independent. Its linear sine term is \(\theta^2\alpha_RD_N\).

For completeness, \(|\sin x-x|\le|x|^3/6\) and \(|\sin x|\le|x|\) imply
\[
 |\sin x\sin y-xy|
 \le (|x|^3|y|+|x||y|^3)/6.
 \tag{RGT19}
\]
With \(x=\theta\sqrt{\alpha_R/(\lambda_RW_E)}M_{w1_E}^1\), the analogous y, and \(|M_{w1_E}^i|\le W_E\), the conditional error after multiplying by \(|U|\) is at most
\[
 \frac{\theta^4\alpha_R^2}{3\lambda_R^2}W_E^2Y.
 \quad
 \mathfrak r_{\theta,L}:=2\int UF_{\theta,L}\,d\mathfrak F_R
 \ge e^{-\theta^2}\theta^2\alpha_R\mathcal J_{R,L}
       -\frac{H_q B_q(R)}3L^2\alpha_R^2\theta^4.
 \tag{RGT20}
\]
The bound discards the error's factor \(e^{-\theta^2}\le1\), gates \(W_E^2/\lambda_R^2\le L^2\), and uses RGT17. j remains outside the physical expectation at fixed pre-color data. For an unbounded j, truncations \(j\wedge n\) and integrable constant multiples of jY at fixed parameters and gate justify all signed limits. This supplies the density cost that PPD's former \(E[jY]\le3B\) paid under a pointwise density bound.

Suppose an actual \(\mathcal J_R\ge a_R>0\) and a chosen gate already pay \(\mathcal J_{R,L_R}\ge a_R/2\). For \(0<\alpha_R\le\alpha_0<\infty\), take
\[
 0<\theta_R^2\le
 \min\left\{1,\frac{3e^{-1}a_R}
                 {4H_qB_q(R)L_R^2\alpha_0}\right\}.
 \quad
 \mathfrak r_{\theta_R,L_R}\ge
       \frac{e^{-1}}4\theta_R^2\alpha_Ra_R .
 \tag{RGT21}
\]
Positive response excludes B_q(R)=0, so the displayed divisor is nonzero. The first term of RGT20 is at least \(e^{-1}\theta_R^2\alpha_Ra_R/2\); the error is at most half that amount by RGT21. For a fixed a_0, fixed B_0 and fixed gate L, one frequency can be fixed uniformly using those constants. When B_q or the gate grows, the displayed frequency and its loss may depend on R; they cannot be suppressed.

When \(m_R>0\), let \(\mathscr O_R=\sigma(\beta,O_E^1,O_E^2)\) be the unchanged observer field and define the finite-measure prediction energy
\[
 \mathscr E_R=\int
 \big(E_{\mathfrak F_R/m_R}[U\mid\mathscr O_R]\big)^2d\mathfrak F_R.
 \quad
 \mathscr E_R\ge\frac{\mathfrak r_{\theta_R,L_R}^2}{m_R}
 \ge\frac{e^{-2}\theta_R^4\alpha_R^2a_R^2}{16m_R}
 \ge\frac{e^{-2}\theta_R^4\alpha_R^2a_R^2}{16B_q(R)}.
 \tag{RGT22}
\]
Indeed the centered observable \(2F_{\theta,L}-1\) is \(\mathscr O_R\)-measurable and bounded by one in absolute value; its response is \(\mathfrak r_{\theta,L}\). Conditional expectation and finite-measure Cauchy give the first inequality. At fixed R, U is deterministically bounded by \(W_R^2/V_R\), so its L2 meaning is unproblematic. If \(m_R=0\), no normalized conditional expectation is formed and all unnormalized energies are zero. If \(\alpha_R=0\), the signal conclusion is zero and no positive-frequency prescription involving division by intensity is needed.

This is a conditional observation-energy interface in the actual completed measure. It is not a lower bound on an unnormalized native surplus, a Binder floor, or a proof that \(\mathcal J_R\) is positive. In particular a growing gate and shrinking \(\theta_R\) need not yield a nonvanishing coefficient of \(\alpha_R^2\).

## 6. The exact optional ICT entry point

The already reviewed ICT-v1 gives on its specified SUI/GRC family, for fixed permitted s greater than one,
\[
 q=q_s=\frac{2s}{s+1},\quad q'=\frac{2s}{s-1},\qquad
 B_q(R)=\|j_F\|_q
 \le \|\xi_R\|_s^{1/2}\sqrt{\kappa_f(R)}.
 \tag{RGT23}
\]
Its finite cap, actual h-plus support, original stopping rule, one allocation factor, physical pre-color mask and positive-mass conventions remain in force. To use this section one must assume RGT2 on that same family for a fixed
\[
 r>\frac{2s}{s-1},\qquad
 \gamma=\frac{r(s-1)}{2s}-1>0.
 \quad
 \mathcal J_R-\mathcal J_{R,L}
 \le C\,\sqrt{\kappa_f(R)}\,\log(eL)L^{-\gamma}.
 \tag{RGT24}
\]
The constant retains the actual uniform \(\xi\) moment, p and the assumed C_r. No intersection of independently selected scale families is asserted. If only the original natural cost \(\kappa_f\le C\lambda_R\) is used, this becomes \(C\sqrt{\lambda_R}\log(eL)L^{-\gamma}\); it does not give a fixed gate from that upper bound. Against a fixed positive a_0, any stated choice with \(\sqrt{\lambda_R}\log(eL_R)/L_R^\gamma\to0\) pays a growing gate, with all of RGT21–22's frequency and energy costs still present.

For example, the reviewed choice s=3/2 gives q=6/5 and q'=6. A root moment of order r greater than 6 would be required by this argument. If r=8 were supplied on the same family, then \(\gamma=1/3\) and \(\tau=24\). This is an explicit conditional example, not a claim that an eighth original-root moment has been proved or that its possibly very large gate is a useful spatial localization.

## 7. Sharpness of the abstract tail information, not an Ising counterexample

The power and logarithm in RGT11 cannot in general be improved from its moment information alone. This is the same kind of abstract calibration as MGC21–22, now with the new fixed exponents. For integer n at least 2, let \(P_n(A_n)=n^{-r}\) and put
\[
 Z_n=n1_{A_n}+1_{A_n^c},\quad
 j_n=n^{r/q}1_{A_n}+1_{A_n^c},\quad
 Y_n=cr\log n\,1_{A_n},\quad D_n=Z_nY_n.
 \tag{RGT25}
\]
Direct integration gives \(EZ_n^r=2-n^{-r}\le2\), \(\|j_n\|_q^q=2-n^{-r}\le2\), \(Ee^{Y_n/c}=2-n^{-r}\le2\), and \(E j_n=1-n^{-r}+n^{-r/q'}\ge1\). For \(L_n=n/2\),
\[
 E[j_nD_n1_{\{Z_n>L_n\}}]
     =cr(\log n)n^{1-r/q'}
     =cr(\log n)n^{-\gamma}.
 \tag{RGT26}
\]
For n=2 the complement may lie at the threshold; it contributes zero because Y_n is zero there. Thus even positive total mass and strictly positive Z do not improve the general logarithm/power rate. No Ising source prior, kernel, root support or padding realization is claimed for these variables.

At the endpoint r=q', keep Z_n,j_n but take \(Y_n=1\), \(D_n=Z_n\). The same bounded r moment, q norm and positive mass hold, while for every fixed L greater than one and n greater than L,
\[
 E[j_nD_n1_{\{Z_n>L\}}]=1.
 \tag{RGT27}
\]
Hence a merely bounded r=q' moment cannot supply uniform response truncation from these abstract inputs. This explains the strict margin in the stated method; additional actual-model structure could still yield a different endpoint argument.

## 8. Provenance, limits and remaining work

PPD supplies the exact original priors, coarse parity field, genuine integer padding, T contained in K, actual physical kernel, nonnegative mixed response, original Gaussian statistic and complete fixed-source passage. MGC supplies the older second-moment splitting method and the same original exponential Y input. GM6 identifies the older original-P second-moment root identity; neither GM nor its different relative-root/IIC limit is adopted as a proof of RGT2. ICT supplies only its already reviewed density norm with real cost. The full main/review reading and exact identity ledger states the source boundary; no unpublished OPRM proof is used.

The argument is performed on the already constructed original infinite-current probability at each fixed R. PPD's finite physical-source, complete positive-component and integer-record passage precedes restoration of the full generating and target priors and deterministic Gaussian observer sums. At fixed R, \(W_E,W_K\le W_R\); countable Gaussian statistics are the existing L2 limits of their coefficient sums. A finite marked record need not make the entire infinite-current configuration space countable. No whole-current total variation or new adaptive stopping convergence is asserted.

All root and density bounds are on the explicitly specified family \(\mathcal R\). First establish the actual law and the hypotheses; then choose a uniform gate or retain the displayed growing gate; then choose the trial frequency, keeping its intensity/cost dependence. There is no silently enlarged observer, changed prior, dropped positive even edge, conditioning of padding on j, or migration to a proper-Q future. The theorem changes none of the original finite-cap completion rules.

The new contribution is conditional: higher original-root moment to original pool, quantitative Lq response tail below q=2, fixed/growing gates with actual costs, and the explicitly paid Lq sine-trial step. The abstract examples calibrate only the stated moment mechanism. A proof of RGT2, actual positive \(\mathcal J_R\), and the remaining native/physical comparison are separate obligations. Even if later supplied, the full fixed-power all-real-mesh unique non-Gaussian conformal-limit question requires its remaining proofs.
