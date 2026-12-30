# Late original-record Hellinger energy with a paid lower-likelihood stop

Unit: **Ising 3.3.2**, batch85. Authors: root and current_frontier. Frozen source main: 2b63a3ed6ada2947a7ee7d42574695effad34a52; own predecessor: d644833256279f9ba6697932b6be90ba5f07629c. This complete author candidate requires a separate complete nonauthor review. The original fixed-lattice non-Gaussian conformal-limit proposition remains open.

The result keeps the original NS currents, marks, source normalization and conditional first-source comparison from CED/FQD. It adds an earlier normalized lower-likelihood stop. A fixed small lower threshold loses at most that threshold times the original four-mark mass under the comparison law. On the remaining observation, affinity kernels have a source-weighted budget paid by the existing ordinary deletion loss. Positive upper-crossing mass forces positive late weak-core Hellinger loss, and a positive original-P probability of nonzero accumulated **quadratic conditional parity information**. This improves the previous accumulated one-sided variation conclusion, but supplies no residual-spin energy or Binder floor.

## 1. Original experiment and adopted input

At each fixed real \(R\), keep the original critical free nearest-neighbor Ising state on \(\mathbb Z^3\), the full coefficients \(w_R(z)=\exp(-|z|_2^2/(2R^2))\), and

\[
 X_w=\sum_z w_z\sigma_z,\qquad V=EX_w^2,\qquad
 \delta=-\frac{\kappa_4(X_w)}{2V^2},\qquad
 c=\frac{EX_w^4}{V^2}=3-2\delta\in[1,3].
 \tag{HLE1}
\]

The original marked probability \(P\) has two independent ordered pair marks with prior \(\pi_{ab}=w_aw_bG_0(a,b)/V\). Its first current has source \(a\triangle b\), and its second is vacuum. The independent targets are \(x,y\). All repeated physical marks remain. The nominal fixed-order synchronous NS policy is initialized with sources \(a\triangle b,\varnothing\), also when it observes the proper first-shift law \(Q\). The latter has four-mark prior \(w_aw_bw_xw_y g_0(a\triangle b\triangle x\triangle y)/(cV^2)\), first-current source \(a\triangle b\triangle x\triangle y\), and the same vacuum second current.

Write \(N_1=cQ\). Its prefix density relative to \(P\), and its initial four-mark measure, are

\[
 \mathcal R_k=\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
 {G_0(x,y)\,g_{H_k}(S_{1,k})},\qquad
 \xi=\mathcal R_0>0,\qquad d\Gamma=\xi\,dP_U,\qquad \Gamma(1)=c.
 \tag{HLE2}
\]

Here \(U=(a,b,x,y)\), \(H_k\) is the actual remaining graph and \(S_{1,k}\) the nominal residual source. Let \(\nu\) be exactly CED's CR stop: the first strict crossing \(\mathcal R>\Lambda\) has priority, including time zero and reached terminal prefixes; otherwise nominal completion, pre-target-separation and the prospective covariance guard have their inherited order. The last answer causing a crossing is included. If \(C\) is the observed upper-crossing event and \(A\) an initial four-mark event, then

\[
 n_A=N_1(A\cap C),\qquad P(A\cap C)\le c/\Lambda.
 \tag{HLE3}
\]

The stopped laws are proper laws on the actual finite stopped record. In particular, conditional on every supported \(U\),

\[
 \mathcal Z_k=\frac{\mathcal R_{k\wedge\nu}}{\xi}
 =\frac{dQ^U|_{\mathcal F_{k\wedge\nu}}}
 {dP^U|_{\mathcal F_{k\wedge\nu}}},\qquad \mathcal Z_0=1
 \tag{HLE4}
\]

is a nonnegative uniformly integrable \(P^U\)-martingale. This is the proper stopped-density input of CED2–6 and FQD2–4. Both laws stop almost surely; no finite mean query count is assumed. The bare initial reweighting \(\xi P\) is a different law from \(N_1\).

At a counted prefix let \(p_k(z),q_k(z)\) be the two-color answer kernels. Their second-color conditional kernel is identical, and

\[
 v_k=\operatorname{TV}(p_k,q_k)=|p_k^{(1)}-q_k^{(1)}|.
 \tag{HLE5}
\]

Common forced answers have \(v_k=0\). Before the target-separating query the allowed original and shifted answers have common support. Common zero-probability answers use the usual zero convention below.

The exact source input is CED15–19. At each prefix let \(\mathscr B_k\) be CED's countable catalogue of all finite sequences of genuine target- and query-retaining one-vertex articulation erasures. For a core \(B\), put \(s_B=g_B(A_B)\), with the actual projected source \(A_B\), and \(S_k^\star=\sup_Bs_B\). Define

\[
 \Psi_k=\sup_{B\in\mathscr B_k}
 \max_{\eta\in\{0,1\}}g_{B-e_k}(A_B\triangle\eta\partial e_k),
 \qquad C_t=(1+t)^2/t^2,\quad t=\tanh\beta_c.
 \tag{HLE6}
\]

Set these envelopes to zero on zero-TV or stopped sectors. With \(\gamma_k=G_{H_k-e_k}(e_k)\), \(b_0=G_0(x,y)\), and \(\Delta_{xy,k}=G_{H_k}(x,y)-G_{H_k-e_k}(x,y)\), the common scalar majorant is

\[
 \mathcal R_kv_k(S_k^\star)^2
 \le\frac{\Delta_{xy,k}}{b_0(1+t\gamma_k)},\qquad
 \Psi_k^2\le C_t(S_k^\star)^2.
 \tag{HLE7}
\]

Integration of its right side under the original target prior, and extension of the nonnegative sum to ordinary original NS completion \(\tau\), are paid by

\[
 \ell=\frac1V E_\mu\sum_{k<\tau}
 [V_{H_k}(w)-V_{H_k-e_k}(w)]\le\delta.
 \tag{HLE8}
\]

This is an original-law deletion budget, without a source-conditioned lower bound on an arbitrary residual graph.

## 2. The lower normalized-likelihood stop

Fix \(0<\epsilon<1\). On the same physical record define

\[
 \sigma_\epsilon=\inf\{k\le\nu:\mathcal Z_k\le\epsilon\},
 \quad\inf\varnothing=\infty,\qquad
 \nu_\epsilon=\nu\wedge\sigma_\epsilon.
 \tag{HLE9}
\]

The new test uses a reached prefix; the answer causing it is retained. Hence every counted query \(k<\nu_\epsilon\) has \(\mathcal Z_k>\epsilon\). The retained upper event and its two finite measures are

\[
 C_\epsilon=C\cap\{\nu\le\sigma_\epsilon\},\qquad
 n_A^\epsilon=N_1(A\cap C_\epsilon),\qquad
 b_A^\epsilon=E_P[\mathbf1_A\xi\mathbf1_{C_\epsilon}].
 \tag{HLE10}
\]

The inherited time-zero upper priority in fact rules out simultaneous upper and lower crossings. If \(\xi>\Lambda\), then \(\nu=0\) and \(\mathcal Z_0=1>\epsilon\). Otherwise \(\xi\le\Lambda\), so an upper crossing has \(\mathcal Z_\nu=\mathcal R_\nu/\xi>\Lambda/\xi\ge1>\epsilon\). The weak inequality in the definition of \(C_\epsilon\) is harmless; the original upper priority is retained.

Under the proper comparison law, a normalized lower crossing costs at most \(\epsilon\Gamma(A)\). The stopped density identity gives

\[
 N_1(A\cap\{\sigma_\epsilon\le\nu\})
 =E_P[\mathbf1_A\mathcal R_{\sigma_\epsilon}
       \mathbf1_{\{\sigma_\epsilon\le\nu\}}]
 \le\epsilon\Gamma(A).
 \tag{HLE11}
\]

Apply the identity first on the event that the first lower occurrence is also at most \(m\), and then use monotone convergence. It follows that

\[
 n_A^\epsilon\ge n_A-\epsilon\Gamma(A).
 \tag{HLE12}
\]

Whenever the same initial moment input as CED8 holds,

\[
 \|\xi\|_{L^p(P_U)}\le B_p,\qquad
 1<p<2,\qquad r_p=1-1/p,
 \tag{HLE13}
\]

Hölder and HLE3 give

\[
 b_A^\epsilon\le B_pP(A\cap C_\epsilon)^{r_p}
 \le B_p(c/\Lambda)^{r_p}.
 \tag{HLE14}
\]

HLE12–14 compare \(N_1\) and \(\xi P\), which have the same initial measure \(\Gamma\), at the new common stop. The final probability result below is under the original \(P\).

## 3. The finite affinity-loss measure

Define the conditional affinity and its loss by

\[
 \rho_k=\sum_z\sqrt{p_k(z)q_k(z)},\qquad
 h_k=1-\rho_k
 =\frac12\sum_z(\sqrt{p_k(z)}-\sqrt{q_k(z)})^2.
 \tag{HLE15}
\]

Then \(0\le h_k\le v_k\le1\), and \(h_k=0\) exactly when the answer laws agree. The identical independent second color cancels from \(\rho_k\).

The substochastic transition \(\sqrt{p_kq_k}\), begun with mass \(\mathbf1_A\Gamma\), has alive density against \(P\)

\[
 M_k=\mathbf1_A\xi\sqrt{\mathcal Z_{k\wedge\nu_\epsilon}},
 \quad M_0=\mathbf1_A\xi,\qquad
 E_P[M_{k+1}\mid\mathcal F_k]=M_k(1-h_k)
 \quad(k<\nu_\epsilon).
 \tag{HLE16}
\]

Hold it fixed after stopping. It is a supermartingale, although a realized answer can increase it. For a predictable query class \(J\), set

\[
 \mathfrak H_A^\epsilon(J)
 =E_P\sum_{k<\nu_\epsilon}M_kh_k\mathbf1_{J_k}.
 \tag{HLE17}
\]

Conditional Jensen applied to HLE4 gives, for every stopping time \(\zeta\),

\[
 E_PM_\zeta^p
 =E_{P_U}\!\left[\mathbf1_A\xi^p
 E_{P^U}(\mathcal Z_{\zeta\wedge\nu_\epsilon}^{p/2})\right]
 \le E_{P_U}[\mathbf1_A\xi^p]\le B_p^p.
 \tag{HLE18}
\]

The unbounded-stop inequality follows from bounded stopping and Fatou. Thus the alive family is uniformly integrable. Telescoping HLE16 gives

\[
 \mathfrak H_A^\epsilon(1)
 =\Gamma(A)-E_PM_{\nu_\epsilon}\le\Gamma(A)\le3.
 \tag{HLE19}
\]

Even without HLE13, the identity follows by conditioning on \(U\): \(\sqrt{\mathcal Z}\) has uniformly bounded second moment, so its conditional terminal passage is valid, and its conditional loss is bounded by one before integration under \(\Gamma\).

On the terminal record, let \(\alpha=\mathbf1_A\xi P\) and \(\beta=\mathbf1_A N_1\), both stopped at \(\nu_\epsilon\). Each has mass \(\Gamma(A)\), and their affinity is \(E_PM_{\nu_\epsilon}\). For any terminal event \(E\), Cauchy–Schwarz on \(E\) gives

\[
 \int_E(\sqrt{d\alpha}-\sqrt{d\beta})^2
 \ge(\sqrt{\alpha(E)}-\sqrt{\beta(E)})^2.
 \tag{HLE20}
\]

Using the retained upper event proves

\[
 \boxed{\quad
 \mathfrak H_A^\epsilon(1)
 \ge\frac12(\sqrt{n_A^\epsilon}-\sqrt{b_A^\epsilon})^2
 \ge\frac12\left[
 \sqrt{(n_A-\epsilon\Gamma(A))_+}
 -\sqrt{B_p(c/\Lambda)^{r_p}}\right]_+^2.
 \quad}
 \tag{HLE21}
\]

This is a terminal Hellinger bound, not an inference from positive sequential minimum-kernel loss.

## 4. A paid source envelope and the inherited late horizon

At every counted prefix,

\[
 \frac{M_k}{\mathcal R_k}
 =\mathbf1_A\mathcal Z_k^{-1/2}\le\epsilon^{-1/2}.
 \tag{HLE22}
\]

Multiply HLE7 by this ratio, use \(h_k\le v_k\), integrate under unchanged \(P\), and use HLE8:

\[
 \boxed{\quad
 \int(S^\star)^2\,d\mathfrak H_A^\epsilon
 \le\epsilon^{-1/2}\ell,\qquad
 \int\Psi^2\,d\mathfrak H_A^\epsilon
 \le C_t\epsilon^{-1/2}\delta.
 \quad}
 \tag{HLE23}
\]

Therefore

\[
 \mathfrak H_A^\epsilon\{\Psi\ge u\}
 \le C_t\epsilon^{-1/2}\delta/u^2
 \quad(0<u\le1).
 \tag{HLE24}
\]

The lower stop pays the otherwise uncontrolled factor \(\sqrt{\xi/\mathcal R_k}\), with its lost upper-event mass accounted for in HLE11.

Let \(\mathfrak D_A\) be the old CED/FQD minimum-kernel measure at stop \(\nu\). For every deterministic integer \(m\),

\[
 \boxed{\quad
 \mathfrak H_A^\epsilon\{k<m\}
 \le\mathfrak D_A\{k<m\}.
 \quad}
 \tag{HLE25}
\]

Stop both constructions at \(\nu_\epsilon\wedge m\). On each resulting path,
\(\prod\min(1,q/p)\le\prod\sqrt{q/p}\).
Thus terminal minimum-kernel mass is no larger than terminal affinity mass. Subtracting from their common initial mass bounds total affinity loss by total minimum-kernel loss at this additional stop. The latter is a nonnegative subsum of the old loss up to \(\nu\wedge m\). This proves HLE25; no pointwise inequality between the two time-loss densities is asserted.

Consequently the same FQD44 deterministic sequence \(m_n\to\infty\) on any prescribed H/IP-H collapse sequence satisfies

\[
 \mathfrak H_{A,n}^\epsilon\{k<m_n\}\le1/m_n\longrightarrow0.
 \tag{HLE26}
\]

There is no new quantitative mixing input or growth rate. FQD's finite-horizon result, with its recorded primary-source qualification, is the only delay input. Also, for any initial marked event \(B\), HLE19 applied to \(A\cap B\) gives \(\mathfrak H_A^\epsilon(B)\le\Gamma(A\cap B)\). Initial exclusions therefore retain CED's already paid costs.

## 5. A quadratic occupation quantile under original P

For any predictable \(J\), define its actual original-record conditional Hellinger occupation

\[
 \mathcal E_J=\sum_{k<\nu_\epsilon}\mathbf1_{J_k}h_k.
 \tag{HLE27}
\]

It uses only the retained marks, observed prefixes and their genuine two source kernels. It needs no auxiliary mismatch coin or future crossing flag. The finite stopped record makes it finite pathwise, without a deterministic query-count bound.

For every \(\kappa>0\), the following original-probability estimate holds:

\[
 \boxed{\quad
 d:=\mathfrak H_A^\epsilon(J)
 \le2\Gamma(A)\kappa+
 B_pP(A\cap\{\mathcal E_J>\kappa\})^{r_p}.
 \quad}
 \tag{HLE28}
\]

Conditional on \(U\), the nonnegative martingale \(\mathcal Z\) starts at one. Its elementary maximal inequality gives
\(P^U(\sup_k\sqrt{\mathcal Z_{k\wedge\nu_\epsilon}}>u)\le\min(1,u^{-2})\).
Integrating this tail yields

\[
 E_P\sup_kM_k\le2\Gamma(A).
 \tag{HLE29}
\]

Let \(\zeta\) be the first pre-answer prefix \(k<\nu_\epsilon\) at which the previously accumulated selected hazard plus \(\mathbf1_{J_k}h_k\) would exceed \(\kappa\); set \(\zeta=\nu_\epsilon\) if there is no such prefix. This is a stopping time because the next hazard is already \(\mathcal F_k\)-measurable. Its hit event is exactly \(\{\mathcal E_J>\kappa\}\), and the selected hazard strictly before it is at most \(\kappa\). The expected loss before \(\zeta\) is at most \(\kappa E\sup M\).

On a hit, the expected sum of all subsequent affinity losses, including the prospective query at \(\zeta\), is at most \(M_\zeta\), by HLE16 and nonnegative telescoping. HLE18 and Hölder give

\[
 E_P[M_\zeta\mathbf1_{A\cap\{\zeta<\nu_\epsilon\}}]
 \le B_pP(A\cap\{\mathcal E_J>\kappa\})^{r_p}.
 \tag{HLE30}
\]

These estimates prove HLE28. Stopping after an already crossed hazard budget would incur an overshoot; the prospective stop is essential for these constants. No estimate for \(E\nu_\epsilon\) was used.

The barrier also gives a finite mean under the unchanged initial reweighting:

\[
 E_P[\mathbf1_A\xi\mathcal E_J]
 \le\epsilon^{-1/2}\mathfrak H_A^\epsilon(J)
 \le\epsilon^{-1/2}\Gamma(A).
 \tag{HLE31}
\]

Indeed \(M_k\ge\mathbf1_A\xi\sqrt\epsilon\) before the stop. This is a \(\xi P\) mean bound, not a uniform unweighted \(P\) mean bound or a bound vanishing with \(\delta\).

To state the quadratic content without assuming source-kernel finite energy, define

\[
 T_k=\sum_{z:p_k(z)+q_k(z)>0}
 \frac{(p_k(z)-q_k(z))^2}{p_k(z)+q_k(z)}.
 \tag{HLE32}
\]

Since \((\sqrt p+\sqrt q)^2\) lies between \(p+q\) and \(2(p+q)\),

\[
 \frac14T_k\le h_k\le\frac12T_k.
 \tag{HLE33}
\]

The identical second color cancels from \(T_k\). For first-color one-probabilities \(p,q\),

\[
 T_k=\frac{(p-q)^2}{p+q}+\frac{(p-q)^2}{2-p-q},
 \tag{HLE34}
\]

with common-zero terms zero. Positive \(\mathcal E_J\) therefore forces positive accumulated standardized quadratic probability differences. Without uniform control away from 0 and 1, no positive unstandardized \(\sum(p-q)^2\) follows.

## 6. Critical-sequence consequence

Assume one prescribed H/IP-H sequence from CED/FQD with \(0<\delta_n\to0\), uniform HLE13, the original CR threshold \(\Lambda_n=\delta_n^{-\theta}\), \(0<\theta<1\), and initial events \(A_n\) with original crossing mass \(n_{A,n}\ge n_0>0\). The last inequality is an explicit premise, not a conclusion on every potential bad scale. Necessarily \(n_0\le3\).

Fix

\[
 \epsilon=n_0/12,\qquad 0<s<1/2.
 \tag{HLE35}
\]

HLE12 retains upper mass at least \(3n_0/4\). HLE14 tends to zero, so HLE21 gives total affinity loss at least \(3n_0/8-o(1)\). HLE24 removes all \(\Psi_k\ge\delta_n^s\) at cost at most \(C_t\epsilon^{-1/2}\delta_n^{1-2s}=o(1)\). HLE26 removes all \(k<m_n\). Thus, for

\[
 J_{n,k}=\{k\ge m_n,\ v_k>0,\ \Psi_k<\delta_n^s\},
 \quad k<\nu_{\epsilon,n},
 \tag{HLE36}
\]

the zero-TV sector costs no affinity loss, and

\[
 \mathfrak H_{A,n}^\epsilon(J_n)\ge3n_0/8-o(1)
 \ge n_0/4
 \quad\text{eventually}.
 \tag{HLE37}
\]

The low-initial-correlation restriction \(G_0(x,y)<\delta_n^{\alpha+\theta/2}\), \(0\le\alpha<1-\theta/2\), may be included: CED's marked estimate costs \(C_H\delta_n^{1-\alpha-\theta/2}=o(1)\). A fixed compact separated macrosector may also be included if its \(\Gamma\)-error is chosen strictly below \(n_0/8\), followed by a sufficiently large sequence index. These restrictions locate the initial marks, not later query edges.

Apply HLE28 with \(\kappa=n_0/48\), using \(\Gamma(A)\le3\):

\[
 \boxed{\quad
 P_n\!\left(A_n\cap
 \left\{\sum_{k<\nu_{\epsilon,n}}\mathbf1_{J_{n,k}}h_k>n_0/48\right\}\right)
 \ge\left(\frac{n_0}{8B_p}\right)^{p/(p-1)}
 =:a_0>0
 \quad\text{eventually}.
 \quad}
 \tag{HLE38}
\]

On the same event,

\[
 \sum_{k<\nu_{\epsilon,n}}\mathbf1_{J_{n,k}}T_k>n_0/24.
 \tag{HLE39}
\]

Every contributing query is after \(m_n\), and every allowed frozen post-query core has both prospective original source correlations below \(\delta_n^s\). CED23–24 implies that every finite T-join of either such source has length greater than \(s\log(1/\delta_n)/\log(1/t)\). The assertion is simultaneous over the full finite-erasure catalogue. Later answer-dependent erasures are not these frozen cores.

The score is measurable from the complete ordinary original NS record through \(\tau\), because that record reconstructs the earlier stop, targets and selected prefixes. The physical currents, original Gaussian normalization and original probability \(P\) are unchanged.

## 7. A calibration and the remaining original gap

Positive sequential minimum-kernel loss alone can coexist with vanishing quadratic information. Take \(m\) independent Bernoulli answers with \(P(1)=1/2\) and \(Q(1)=1/2+a/m\), for fixed \(a>0\) and \(m>2a\). Beginning with mass one, the exact total losses are

\[
 D_m=1-(1-a/m)^m\longrightarrow1-e^{-a}>0,\qquad
 H_m=1-\left[
 \frac{\sqrt{1+2a/m}+\sqrt{1-2a/m}}2
 \right]^m\longrightarrow0.
 \tag{HLE40}
\]

Each minimum-kernel row sum is \(1-a/m\), whereas each affinity row sum is \(1-a^2/(2m^2)+O(m^{-4})\). The accumulated triangular discrimination tends to zero as well. This is a finite probability example, not a critical Ising counterexample. It explains why CED's linear-loss statistic alone does not imply HLE38; the additional terminal upper-event comparison HLE21 is substantive.

A further original-model step would need a vanishing upper bound on \(\mathcal E_{J_n}\) strong enough to contradict HLE38, or a proved transfer of this conditional parity information to a positive legal residual-spin energy. Neither follows here. The source envelope still leaves the weak-source region, with no inverse-source estimate, microscopic kernel finite-energy bound, useful count or macroscopic location. No first-priority TIP law is substituted.

The score concerns conditional current answers. The spin source whose variance enters HLE8 is a different object. In particular it cannot be relabelled as the odd residual-spin overlap left unpaid by OC's original-completion energy audit.

The original pure-power normalization, full real-mesh uniqueness, positive Binder amplitude, non-Gaussian field law, all required moment/smoothness/OS properties together, and full admissible Möbius covariance remain open.

## 8. Passage, source and review boundary

The proof first holds on finite free graphs with the genuine original and first-shift laws. For the critical lattice it is applied directly to CED/FQD's constructed proper countable finite-prefix laws at each fixed \(R\), with the full Gaussian marks. The lower and hazard stops are defined on that actual law; threshold indicators are not passed through an unspecified finite-volume weak limit.

HLE7 is CED's fixed-deletion theorem: each finite articulation list is passed first, then its countable numerical envelope is taken. HLE23 uses nonnegative original target/time sums and the fixed-\(R\) loss. HLE18 gives the terminal uniform integrability, and HLE29–30 handle unbounded stops without an expected lifetime. Only Section 6 uses a collapse sequence. FQD's deterministic cutoff has no quantitative lower growth rate relative to \(R_n\).

Direct sources, frozen at 2b63a3ed6ada2947a7ee7d42574695effad34a52, are:

* [CED full proof](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/scalar-core-envelope-first-disagreement-drawdown.md), blob 8605b9933ec2d4ce22461819027219749dd98a16: original laws, source-core majorant, deletion budget, initial moment and marked exclusions. Root read the complete proof. Attribution to its SFN/CP/FD/ID/OC antecedents is retained.
* [FQD full proof](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fixed-query-source-disagreement-delay.md), blob f50174a532ee2c5ca5f17cac90fc2a078f6d72cc: original-law fixed-query disappearance and FQD44 diagonal. Root read the complete proof. Its pair-current mixing and finite signed-correlation inputs are not strengthened to arbitrary four-source mixing.
* [Batch84 primary and peer audit](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch84-late-peer-primary-audit.md): P39 overlap attribution and the fixed-\(M\) repair to Panis (5.23). The present fresh primary read checked Theorem 2.5 and its qualitative three-dimensional scope; it is not a re-audit of all of Section 5.

The elementary affinity, Jensen, maximal and eventwise inequalities are proved here. No mathematical simulation, symbolic computation, current enumeration or formal checker was used. Metadata checks do not verify the mathematical theorem.

Root derived the lower-stop construction, terminal affinity bound, source envelope transfer, finite-horizon comparison and prospective hazard argument, and wrote the manuscript. current_frontier independently checked those conceptual interfaces before the freeze, emphasized the stopped \(L^p\) justification, upper-crossing tie priority and standardized-quadratic scope, and supplied HLE31. Both roles are authorship/contribution; neither counts as the required separate complete review. A later nonauthor review must bind the actual final subject and record every required correction. No completed review or publication is claimed by this author freeze.
