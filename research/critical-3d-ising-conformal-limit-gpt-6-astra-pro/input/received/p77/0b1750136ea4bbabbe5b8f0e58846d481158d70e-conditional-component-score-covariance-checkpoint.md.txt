# A conditional component-score covariance bound in the actual channel

Ising **3.3.9**, 2026-10-12 UTC. Sole mathematical author: **/root/repeated_sector_bounds**. This is the bounded author checkpoint **CCS-v1**, with **0 completed reviews** and no adoption claim. Root assigned the actual positive-time mass or signed cumulative remainder as the target and supplied no new formula, proof step or repair. No future reviewer was selected or consulted during formation.

The general actual first-mass input in RSM17/22 is **not paid here**. The proved subresult controls the *conditional covariance* of the deletion score under the exact finite component normalization. It gives an actual-output multiplier for every varying finite-energy test, with a dimension-independent gradient coefficient of order \(t^2\). The full Hilbert–Schmidt curl requires a separate conditional matrix-variance contraction; that contraction is displayed and left unpaid. This checkpoint does not promote the operator bound to a complete curl or likelihood bound.

## 1. Original experiment and inherited inputs

Use precisely [RSM1–5](actual-root-score-multiplier-and-variable-curl.md): a finite free zero-field pair-Ising ferromagnet, finite \(J_e\ge0\), full finite source \(X=\sum_xw_x\sigma_x\), \(w\ge0\), \(F=Gw\), and fixed rates \(q_i\ge0\) satisfying \(q_iF_i\le w_i\). On the entire observed space \(I=\{q_i>0\}\), set \(s_i=\sqrt{q_i}\sigma_i\), \(A=E_0ss^{\mathsf T}\), and assume the explicit full-space cap \(0<\rho=\|A\|_{\rm op}\le1\). Unrelated source-free observed blocks remain; their cap is not inferred from a vacuous adaptation inequality. Only roots \(f_k=\sqrt{q_k}F_k>0\) enter normalized sums. Without an active root the raw source tensors vanish, and no normalized assertion is formed.

The unchanged complete factorial sourced-plus-vacuum component law is
\[
 Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{C^c}(0)}{Z_\Lambda(0)}\right]^2,
 \qquad R_C(z)=\frac{\zeta_{C^c}(z)}{\zeta_\Lambda(z)},
 \qquad \zeta_U(z)=\frac{Z_U(\sqrt q\,z)}{Z_U(0)} .
 \tag{CCS1}
\]
Here \(Z_U=2^{-|U|}\sum_{\sigma_U}e^{\sum J_e\sigma_e+\sum h_i\sigma_i}\), and \(Z_\varnothing=1\). The same \(W_{xk}\) as RSM2 retains both full integer currents, their positive even occupations, and the physical root when \(x=k\), including its singleton. There is no new endpoint or component law.

Write \(\mathsf C(z)=\operatorname{Cov}_h(s)\), \(\mathsf C_C(z)=\widetilde{\operatorname{Cov}}_{C^c,h}(s)\), \(\Delta_C=\mathsf C-\mathsf C_C\), and \(d_C=E_hs-\widetilde E_{C^c,h}s\). All deleted coordinates are extended by zero. Keep
\[
 a_k=E_{Q_k}R_C^2\in(0,1],\quad
 \pi_{k,z}(C)=Q_k(C)R_C(z)^2/a_k(z),\quad Y_k=-\log a_k\ge0,
 \qquad \Sigma_k(z)=\operatorname{Cov}_{\pi_{k,z}}(d_C).
 \tag{CCS2}
\]
The covariance is of the vector \(d_C(z)\), over the finite component sum at that one fixed output. It is distinct from both the spin covariance and \(\widehat d_k\widehat d_k^{\mathsf T}\), where \(\widehat d_k=E_\pi d_C\).

The outer law is always the original \(O_t=t s+B_t^{\rm raw}\), with one original spin sample and independent Brownian noise. Thus
\[
 p_tR_C^2R_D^2=\varphi_t e^{-tq_\Sigma/2}
                \zeta_{C^c}^{2}\zeta_{D^c}^{2}\zeta_\Lambda^{-3},
 \qquad q_\Sigma=\sum_Iq_i .
 \tag{CCS3}
\]
At zero time use the actual point mass at zero. No bound on \(q_\Sigma\) is used. The finite normalization \(\pi\) is algebra inside these unchanged sums, not an alternative outer observation law.

## 2. A pointwise directional exponential bound

The already scoped DSS/RNI covariance input gives \(0\preceq\mathsf C,\mathsf C_C\preceq\rho I\), hence \(\Delta_C\preceq\rho I\). Consequently
\(\nabla^2\log R_C^2=-2\Delta_C\succeq-2\rho I\).
Taylor's integral formula on the whole line segment from \(z\) to \(z+u\) yields
\[
 R_C(z+u)^2\ge R_C(z)^2
       \exp\{-2u\cdot d_C(z)-\rho\|u\|^2\}.
\]
Sum under the original \(Q_k\), use \(a_k(z+u)\le1\), and then divide by the strictly positive \(a_k(z)\). Replacing \(u\) by \(-v/2\) proves
\[
 \boxed{\quad
 E_{\pi_{k,z}}e^{v\cdot d_C(z)}
 \le\exp\{Y_k(z)+\rho\|v\|^2/4\},\qquad v\in\mathbb R^I .
 \quad}
 \tag{CCS4}
\]
This uses the original unmarked root ceiling at *all* finite shifted real fields. It is not component FKG, a signed-field monotonicity assertion, or a pointwise bound on an individual \(R_C\).

For a unit vector \(e\) and \(0\le\eta<1/\rho\), the scalar Gaussian integral identity \(e^{\eta x^2}=E_Ze^{\sqrt{2\eta}Zx}\), obtained by completing the square with \(Z\sim N(0,1)\), and CCS4 give
\[
 E_\pi e^{\eta(e\cdot d_C)^2}
 \le e^{Y_k}(1-\rho\eta)^{-1/2}.
\]
This one-dimensional auxiliary integral is only a proof identity; it neither resamples the actual output nor changes a current law. Jensen, at \(\eta=1/(2\rho)\), now gives
\[
 \boxed{\quad
 0\preceq\Sigma_k(z)\preceq E_\pi[d_Cd_C^{\mathsf T}]
 \preceq\rho(\log2+2Y_k(z))I .
 \quad}
 \tag{CCS5}
\]
The argument holds for every unit vector at the fixed \(z\), so taking the operator supremum uses no dimension-dependent net. The same bound therefore permits output-dependent test directions. It is an operator bound; its trace would incur the number of observed coordinates. At \(z=0\), the actual covariance is exactly zero, whereas the displayed upper bound is deliberately not sharp.

## 3. Actual moments and a varying-test multiplier

Put \(\delta_\rho(t)=e^{2\rho t}-1\). RNI11/13 already give \(E_{P_t}Y_k\le\delta_\rho(t)/(2\rho)\) and the strict-range inverse-\(a\) moment. Hence, for every finite \(t\ge0\),
\[
 E_{P_t}\|\Sigma_k\|_{\rm op}\le\rho\log2+\delta_\rho(t),
\]
and, for \(\theta>0\) with \(2\theta\rho\delta_\rho(t)<1\),
\[
 E_{P_t}e^{\theta\|\Sigma_k\|_{\rm op}}
 \le2^{\theta\rho}
       [1-2\theta\rho\delta_\rho(t)]^{-1/(2\rho)} .
 \tag{CCS6}
\]
These are actual-channel moments of the conditional score covariance, not of \(M_C\), not of a moving deletion Hilbert–Schmidt norm, and not of the complete tensor. At \(t=0\) its exponential moment is one; at \(\theta=0\) use the identity one for all times. No finite claim is made at the positive-denominator endpoint. At fixed finite \(t,\theta\), the first-moment upper bound tends to zero and the exponential upper bound tends to one as \(\rho\downarrow0\); no normalized active \(\rho=0\) model exists.

For \(0<t\rho<1\), recall RSM9's coefficients
\[
 \mathfrak a_\rho(t)=\frac{4\rho t\delta_\rho(t)}{1-\rho t},
 \qquad \mathfrak b_\rho(t)=\delta_\rho(t)\log2 .
\]
Every smooth finite-dimensional tensor test \(\mathsf F(z)\) with \(E_{P_t}\|\mathsf F\|^2<\infty\) and \(E_{P_t}\|\nabla\mathsf F\|^2<\infty\) satisfies
\[
 \boxed{\quad
 E_{P_t}[\|\Sigma_k\|_{\rm op}\|\mathsf F\|^2]
 \le2\mathfrak a_\rho(t)E_{P_t}\|\nabla\mathsf F\|^2
   +[\rho\log2+2\mathfrak b_\rho(t)]E_{P_t}\|\mathsf F\|^2 .
 \quad}
 \tag{CCS7}
\]
Indeed, apply the already proved actual RSM7–8 entropy inequalities to \(Y_k\), with \(p=[2\delta_\rho(t)]^{-1}\). Their inverse-moment logarithm is \((\log2)/(2\rho)\), so
\(2\rho E[Y_k\|\mathsf F\|^2]\le2\mathfrak a_\rho E\|\nabla\mathsf F\|^2+2\mathfrak b_\rho E\|\mathsf F\|^2\).
Combine this with CCS5. This proof uses the entropy estimate on \(Y_k\), not the invalid reverse of \(\|\widehat d_k\|^2\le\rho Y_k\). Truncation and lower semicontinuity have exactly RSM's accepted finite-energy meaning. At zero time the left side is zero; define \(\mathfrak a_\rho(0)=\mathfrak b_\rho(0)=0\), and the resulting inequality remains valid. The gradient coefficient is \(16\rho^2t^2+O_\rho(t^3)\); the non-gradient coefficient need not vanish at zero.

## 4. Exact placement and the contraction which remains unpaid

Keep the original \(B_C=A-\widetilde{\operatorname{Cov}}_{C^c,0}(s)\), \(\bar B_k^0=E_QB_C\), \(b_k=E_\pi B_C\), \(U_k=a_kb_k\), \(\beta_k=4f_k^2/T_0\), and \(T_0=4\sum_kf_k^2\|\bar B_k^0\|_{\rm HS}^2\). Define only the bookkeeping quantities
\[
 V_k(z)=E_\pi\|B_C-b_k\|_{\rm HS}^2,
 \quad K_{k,\ell}=\operatorname{Cov}_\pi(B_C,(d_C)_\ell),
 \quad (\mathcal J_k)_{ij\ell}=(K_{k,\ell})_{ij}-(K_{k,j})_{i\ell}.
\]
Flatten \(B_C\) with all ordered entries. The joint covariance block of its flattened vector and \(d_C\) is PSD by the definition of covariance; this does not require \(B_C\) itself to be PSD. Scalar covariance Cauchy–Schwarz, first against an arbitrary flattened test and then a unit direction, gives \(KK^{\mathsf T}\preceq\|\Sigma_k\|_{\rm op}\operatorname{Cov}_\pi(\operatorname{vec}B_C)\). Taking the *full* trace and using the index-swap isometry proves
\[
 \sum_\ell\|K_{k,\ell}\|_{\rm HS}^2
 \le\|\Sigma_k\|_{\rm op}V_k,
 \qquad \|\mathcal J_k\|^2\le4\|\Sigma_k\|_{\rm op}V_k .
 \tag{CCS8}
\]
In particular the operator bound has not silently become a dimension-free bound on \(V_k\).

Set \(F_k=a_k\sqrt{V_k}\), \(\mathcal V=\sum_k\beta_kE F_k^2\), \(\mathcal D_V=\sum_k\beta_kE\|\nabla F_k\|^2\), and \(\mathcal J=2\sum_k\beta_kE a_k^2\|\mathcal J_k\|^2\). If the original component matrices at a root are all identical, \(F_k=0\) and every \(K_{k,\ell}=0\). Otherwise every supported component has positive \(\pi\) weight at finite \(z\), so \(V_k>0\) everywhere and \(F_k\) is smooth. In each fixed finite model these fields and their derivatives have finite exponential-linear envelopes, hence belong to the actual finite-energy domain. Multiplying CCS7 by the fixed nonnegative \(\beta_k\) and using CCS8 yields
\[
 \mathcal J(t)\le16\mathfrak a_\rho(t)\mathcal D_V(t)
       +8[\rho\log2+2\mathfrak b_\rho(t)]\mathcal V(t).
 \tag{CCS9}
\]
The weights \(\beta_k\) are not asserted to sum to one.

To identify this new fee without changing laws, keep \(g(C,D)=\langle B_C,B_D\rangle\) and the original \(d\Pi_0=\beta_k g(C,D)dQ_k(C)dQ_k(D)\). Expanding the finite variance gives exactly
\[
 \boxed{\quad
 \mathcal V(t)=\frac12E_{\Pi_0}E_{P_t}
  \left[R_C^2R_D^2\frac{\|B_C-B_D\|_{\rm HS}^2}{g(C,D)}\right],
 \qquad
 \mathcal V(0)=\sum_k\beta_kE_{Q_k}\|B_C\|_{\rm HS}^2-1 .
 \quad}
 \tag{CCS10}
\]
The root gives \(g\ge q_k^2>0\); its inverse is retained and cancels only inside the original exact sum. CCS3 is the common output density in CCS10. No estimate for this inverse-Gram variance, its energy \(\mathcal D_V\), or even a uniform initial value is obtained here. In particular initial PT bounds for \(E_{\Pi_0}\tau_C\) are different from the displayed single-\(Q\), full-\(T_0\) expression. No divergence of \(\mathcal V(0)\) is asserted either.

Finally RSM19 has \(\mathcal H_k=\mathcal J_k-\Xi_kz\). With the already paid original \(\mathcal B_\Xi=2\sum\beta_kEa_k^2\|\Xi_kO_t\|^2\), the complete square inequality, including its cross-term cost, gives
\[
 \widehat{\mathcal R}_{\rm cov}
 \le8\mathcal J+8\mathcal B_\Xi
  -2\sum_k\beta_kE a_k^2
   [\gamma_k\|\widetilde B_k\|^2
       +\langle\widetilde B_k,K_k-K_k^0\rangle],
 \quad \widetilde B_k=b_k-\bar B_k^0 .
 \tag{CCS11}
\]
Here \(K_k=\operatorname{Cov}_\pi(B_C,M_C-\|d_C\|^2)\) and \(K_k^0=\operatorname{Cov}_Q(B_C,M_C)\), as in RSM. Neither signed term is discarded or given a new sign. CCS9 can be substituted in this finite inequality, but does not pay its remaining cumulative inputs. GCL17's payment of \(\mathcal B_\Xi\) is prior mathematics.

## 5. Bounded source check and stopping point

The operative inputs are RNI6/8/11/13, the accepted RSM actual finite-energy entropy interface and original normalizations, and GCL15–20 for the retained curl. This stage actually reread RSM all 311 LF and its actual acceptance all 101 LF, RNI70–204, and GCL140–251. Earlier personal complete authorship/self-read and complete-review reception of RNI/GCL/RSM remain their historical records, not new ancestor votes. The finite covariance cap is the same already scoped DSS Corollary 1.3 input; no new full-paper read is claimed. The directional exponential argument in section 2 and its conditional-score use are the new calculation. Classical covariance Cauchy–Schwarz, Gaussian completion of the square and RSM's entropy theorem retain their own attribution.

A fixed read-only public check at main **869846e616eb950a2b424c19e75acb100560e449** followed the earlier RSM cut. The compare was ahead by 12 commits but returned only 300 paths, and was not a complete changed-file inventory. The 3.3.5 README requested lines 1–95 and the 3.3.1 README requested lines 1–85 were navigation reads of the returned excerpts. I actually read new PT main all 587 LF, its complete review all 484 LF (1–245,246–484), and actual author acceptance all 135 LF. These three exact copies are in [postrsm-peer-reference-869846](postrsm-peer-reference-869846/). PT pays original *initial* Gram joint mass/trace moments and stretched exponentials, not actual positive time. Its root/RCO authors and CO's one nonauthor review retain their roles; PT source/freeze/evidence were not newly fully read here. No PT theorem is required for CCS4–11.

I also actually read the P74 report all 47 LF and synthesis all 153 LF, BGL main all 307 LF and its complete review all 101 LF, at that same cut. BGL17 really pays the actual original mass budget on its stated finite-block-cost class, via original increasing-mark propagation. The general-block cost is not uniformly paid on growing cubic cores. Its actual author acceptance was reported by the P74 synthesis but was not independently located/read in this checkpoint; no complete BGL reception chain or new BGL review is claimed here. BGL is a deduplication boundary, not a CCS premise. GDB's old main was additionally reread all 220 LF; it retains the general positive-time mass input. GMR78–213 was a narrow reading of the old exact one-\(g\) projection and its qualified source-ratio interface, not adoption of a new unconditional moment result.

The bounded textual overlap check covered the named RNI/RSM/GCL, AC v2, MC, FCM and GDB files at their old frozen locations. Keyword inspection of the latter files is not new complete reading. No identical conditional-score covariance multiplier was located in this stated scope; no whole-repository priority claim follows. The exchange with source_split_review in this phase sent only the already public PT locator. Root did receive pre-freeze progress including the conditional-score operator and multiplier formulas, but did not open the forming checkpoint or provide proof steps or repair; root explicitly withheld mathematical feedback until a complete freeze. Receiving that progress is not a review or formation contribution. No new proof assistance or forming draft was exchanged, and no future reviewer was preselected.

The original \(\mathcal M_1(t)\), CCS10's variance/energy contraction and the full signed cumulative bound in RSM22 remain unestimated on the general finite class. The actual covariance at zero, or any fixed-model Taylor expansion, supplies no common positive time window. This checkpoint therefore stops at CCS4–11 and the explicit unpaid placement. It adds no static cut-fee obstruction, no finite-graph counterexample, no general actual \(\mathcal L\) bound, no moving-tensor or infinite-current-law passage, and no positive original amplitude or solution of the three-dimensional all-real-scale/all-real-Schwartz non-Gaussian conformal-limit problem. The original problem remains **OPEN**.

All mathematics was derived analytically. No mathematical program, CAS, enumeration, simulation or numerical test ran. Tools were used only for read-only public/old-source retrieval, text writing and administrative bytes/JSON/hash/time work. Only new scratch files were written; all existing frozen files, repo/remote, other units and shared paths remain unchanged. AGENTS2's body was not read. This author checkpoint and its companion freeze require a separately designated complete nonauthor review before any adoption of the new lemma.
