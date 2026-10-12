# Root cardinality and exponential-fee obstructions for the original pool response

Ising 3.3.3. RCE-v1, 2026-10-12 UTC. Sole new proof author: **/root/main_frontier_audit**. Root supplied the research question, scope and coordination, without a formula, proof step or repair. This is an author candidate requiring a complete independent review; author checking is not such a review. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. What is proved, and which shortcut is excluded

For the actual bounded IRM selectors, the part of the whole-pool mixed coefficient carried by complete raw roots of at most \(h\) vertices is at most \(42Bh/\lambda_R\). Thus roots of size \(o(\lambda_R)\), including all bounded-cardinality roots at arbitrary locations on the fixed corridor below, cannot carry a nondecaying coefficient. This is a restriction on contributions to the actual coefficient, not a new selector or an extra observation.

A second result concerns the coarsest lower certificate in RPC: replace the exact internal connectivity probability by the cost of forcing a spanning tree on every vertex of the complete root. Even after averaging all roots, this certificate is \(O(B/\lambda_R)\), uniformly over the original deterministic pool gates and exterior cut thresholds. On any one fixed IRM corridor it is \(O_{D_0}(BR^{-3/2})\). Hence complete-root finiteness and this particular strictly positive atomwise fee cannot establish a nondecaying response. The exact connectivity tilt, RPC's finer forced-odd-component fee, and the actual whole-pool coefficient are not upper-bounded by that decaying certificate.

These are geometric applications to the unchanged nearest-neighbor experiment. The WPV sign and source-bias bounds, BCR exterior construction, RPC conditional law, and PCR surviving-response comparison are credited old inputs. This paper proves no positive response, no new retained mass, and no Gaussian-to-native surplus.

## 2. Original law, completion, kernel and scale

Work in the critical zero-field free Ising state on the original nearest-neighbor graph \(G=\mathbb Z^3\). At every real \(R\ge1\), use the same full Gaussian source and its original normalizers:
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 G(u,v)=\mu_G(\sigma_u\sigma_v),\quad
 \lambda_R=\sum_z w_R(z)G(0,z),\quad
 V_R=\mu_G(M_{w_R}^2),\quad
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G(a,b)}{V_R}.
 \tag{RCE1}
\]
The original \(P_R\) samples an ordered generating pair \((a,b)\) from \(\pi_R\), independent currents \(n_1\sim P_G^{a\triangle b}\), \(n_2\sim P_G^\varnothing\) conditional on that pair, and an independent ordered target pair \((x,y)\) from the same full \(\pi_R\). Repeated physical labels stay in both priors. Only current boundaries use symmetric difference. Set \(N=n_1+n_2\), and let \(K\ni a,b\) be its complete generating component, with the marked singleton convention. Its almost-sure finiteness and its complete-component physical kernel are the existing CFK/BCR/RPF contracts.

Run the unchanged nominal synchronous NS exploration through ordinary completion, retaining the proper prospective-answer exclusion and all queried integers. At a live prefix with queried set \(F_k\) and counts \(z^i_{F_k}\), the actual future remains
\[
 S_{1,k}=(a\triangle b)\triangle\partial z^1_{F_k},\qquad
 S_{2,k}=\partial z^2_{F_k},\qquad
 (m_1,m_2)\mid\beta_k
 \sim P_{G\setminus F_k}^{S_{1,k}}\otimes
       P_{G\setminus F_k}^{S_{2,k}} .
 \tag{RCE2}
\]
Only at ordinary completion are both residual sources empty. The final physical kernel still uses the full original \(N=z^1_F+z^2_F+m_1+m_2\) on \(G\). No fresh deleted-graph physical kernel replaces it.

Fix one IRM corridor \(\mathcal U_{D_0}\), with \(D_0<\infty\) and its original choices fixed. The actual selectors are precisely BCR3/RPF2:
\[
 j^\chi_R=\sum_k d_k\gamma_k\chi_k,\qquad
 j^{\min}_R=\sum_k d_k\gamma_k\chi_k\omega_k,\qquad
 0\le j^{\min}_R\le j^\chi_R\le1_{A_s}\xi_R\le B=K_0,
 \qquad m_R=E_{P_R}j_R .
 \tag{RCE3}
\]
Here \(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\) is the genuine answered loss, and \(\omega_k=(m_k^{\rm aux}-M_{0,k})_+/m_k^{\rm aux}\), with zero when its denominator is zero. The original late mask, cap, guard, image-sector event, retained mask and normalized prefix hit rate remain. Auxiliary randomness is integrated into that rate; the actual future is not replaced by an auxiliary one. Permitted parity-measurable restrictions stay permitted; no integer-sensitive extension of genuine padding is asserted.

Write \(w=w_R\), \(\beta\) for the true complete observer record, \(E=E_\beta\) for its actual pool and \(W_E=\sum_{z\in E}w_R(z)\). Append the original physical kernel: independent fair raw-component colors, independent original coins of probability \(1-e^{-2\beta_c}\) retained on equal-color edges, and independent fair first-spin signs \(\epsilon_C\) on the complete components of the augmented graph \(\Omega\). On such a component set \(\sigma^1=\epsilon_C\), \(\sigma^2=q_C\epsilon_C\). Write \(\overline P_R\) for this extension and \(E_N\) for this whole kernel with every pre-color datum held fixed. The coefficient and observation remain
\[
 \mathcal T_N=E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2],\qquad
 \mathcal J_R=E_{P_R}\frac{j_R\mathcal T_N}{\lambda_RV_RW_E},
 \qquad
 Y_z^i=\sqrt{\alpha_Rw_R(z)/\lambda_R}\,\sigma_z^i+G_z^i,
 \quad z\in E .
 \tag{RCE4}
\]
Here \(\alpha_R\ge0\), and all \(G_z^i\) are independent standard Gaussians independent of the original currents and physical kernel; the observer knows only \(\beta\) and these records. Use zero in a zero-\(W_E\) sector. The positive Gaussian source gives \(W_E>0\) on a supported record. Neither \(K\), exterior colors, augmentation, nor an unrevealed part of the currents is added to the observer.

## 3. A nearest-neighbor bound on the actual pool

SP's geometry, restated and proved usable in BCR2/5 and PCR section 2, gives \(E=A\cup V(F)\), \(A\subseteq T\subseteq K\), and every queried edge touches the charged core \(A\). Let \(\partial_{\rm out}D\) be the vertices outside a finite set \(D\) adjacent to it, and \(D^+=D\cup\partial_{\rm out}D\). Then
\[
 E\subseteq K^+,\qquad
 |\partial_{\rm out}D|\le6|D|,\qquad
 |D^+|\le7|D|,\qquad
 W_E\le W_{K^+}\le7|K|.
 \tag{RCE5}
\]
Indeed a queried edge has one endpoint in \(K\), so both its endpoints belong to \(K^+\); the last inequality uses \(0<w_R\le1\). This does not say \(E\subseteq K\), or identify the completed positive block \(T\) with the complete raw root. Unqueried parts of \(K\) remain latent.

The same deterministic conclusion holds when RPC reconstructs the original trace at fixed supported \(D\), marks and internal parity. Every reference parity has a connected integer representative, since its \(r_D^{\rm conn}\) is strictly positive. Internal queried parities and the double-zero cross-boundary answers determine the original coarse trace, so its \(E\) is the same for all those representatives. Correlation ratios, masks and rates are still evaluated on the original graph, not by rerunning an algorithm on the induced graph \(G[D]\).

## 4. Small complete roots cannot carry the whole coefficient

The old averaged mixed-polynomial positivity in PCR6–7 gives \(\mathcal T_N\ge0\) for every fixed pre-color datum and nonnegative pool source. It follows after the complete color/coin/sign average; the analogous integrand with the colored graph fixed need not be positive. For a deterministic real \(h\ge1\), define only an analytic piece of the same integral:
\[
 \mathcal J_R^{\le h}
 :=E_{P_R}\frac{j_R1_{\{|K|\le h\}}\mathcal T_N}
                   {\lambda_RV_RW_E},\qquad
 0\le\mathcal J_R^{\le h}\le\mathcal J_R,\qquad
 \mathcal J_R^{>h}:=\mathcal J_R-\mathcal J_R^{\le h}\ge0 .
 \tag{RCE6}
\]
This definition does not claim that the size event is record-measurable, parity-measurable or available to the Gaussian observer. It also does not apply genuine padding to the newly multiplied weight.

For completeness, let \(\mathscr A\) retain all pre-color data and the complete \((q,\Omega)\), and set \(F_{\mathscr A}=E_\epsilon[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2\mid\mathscr A]\). The exact old WPV9 bound uses complete augmented components \(C\), their masses \(a_C=W_C\), and
\[
 \rho=\frac{\sum_Ca_C^2}{V_R},\qquad
 d=\frac{\sum_Cq_Ca_C^2}{V_R},\qquad
 a_\star=\sup_C\frac{a_C^2}{V_R},\qquad
 |F_{\mathscr A}|\le V_RW_E^2(|d|+2a_\star)
                  \le3V_RW_E^2\rho .
 \tag{RCE7, credited WPV}
\]
The first estimate is WPV's independent-first-sign expansion and triangle inequality; \(|d|\le\rho\) and \(a_\star\le\rho\) give the second. It requires only pre-color measurability of the current weight, which is valid for the analytic restriction in RCE6.

The original output density and second moment in WPV12–14 are
\[
 \overline P_R(dq,d\Omega)=\rho\,\mathcal B_G(dq,d\Omega),\qquad
 E_{\overline P_R}\rho
   =E_{\mathcal B_G}\rho^2\le2-\delta_R\le2 .
 \tag{RCE8, credited WPV}
\]
Here \(\delta_R=(3V_R^2-\mu_G M_w^4)/(2V_R^2)\ge0\) is the original fourth-moment deficit. RCE8 is the hidden-mark output marginal, not a density for the entire integer sample space. The independent target prior integrates to one only after the bounded selector and pool-size factor below have been removed by a pointwise estimate. There is no independence assertion for \(j_R\), \(K\) and \(\rho\).

Apply the absolute estimate in RCE7 to the RCE6 integral, and then use RCE5 and \(j_R\le B\). It gives the first new bound:
\[
 \boxed{\quad
 0\le\mathcal J_R^{\le h}
 \le3E_{\overline P_R}
       \left[j_R1_{\{|K|\le h\}}\frac{W_E}{\lambda_R}\rho\right]
 \le \frac{21Bh}{\lambda_R}E_{\overline P_R}\rho
 \le\frac{42Bh}{\lambda_R}.
 \quad}
 \tag{RCE9}
\]
This argument uses the unchanged two-prior law. In particular it does not integrate \(j_R\) and \(\rho\) separately, and does not normalize by the retained mass.

On any prescribed scale family, if \(h_R=o(\lambda_R)\) and \(\liminf\mathcal J_R=j_0>0\), then
\[
 \mathcal J_R^{\le h_R}\longrightarrow0,\qquad
 \liminf\mathcal J_R^{>h_R}\ge j_0 .
 \tag{RCE10}
\]
More quantitatively \(\mathcal J_R^{\le\varepsilon\lambda_R}\le42B\varepsilon\) whenever that cutoff is at least one. If the eventual full coefficient is at least \(j_*>0\), choosing \(42B\varepsilon\le j_*/2\) forces an eventual contribution of at least \(j_*/2\) from larger roots. These statements concern coefficient weight, not the ordinary probability of a large root. No tightness or growth law for \(|K|\) has been proved or assumed.

When \(m_R>0\), the corresponding normalized contribution is exactly \(\mathcal J_R^{\le h}/m_R\), so the bound is \(42(B/m_R)h/\lambda_R\). A uniform version requires an actual lower bound \(m_R\ge m_0>0\) on that same family. IRM provides retention only under its own stipulated hypotheses; this paper does not remove them.

## 5. The actual exterior pair kernel has a polynomial cardinality bound

Fix a supported finite root set \(D\), put \(H_D=G\setminus D\), \(B_D=\partial_{\rm out}D\), and \(b_D=|B_D|\). Only after conditioning on the complete original root, both internal integer arrays, all marks and the double-zero boundary does BCR5 identify the exterior currents as two independent vacua on \(H_D\). Its restricted original kernel gives the genuine joint law \(\mathcal B_{H_D}\).

Let \(C_z\) be the complete exterior augmented component containing \(z\in H_D\). Conditional on its complete graph and colors, the first physical signs are independent fair component signs. The vacuum identity identifies their marginal with the free Ising state on \(H_D\). Consequently
\[
 E_{\mathcal B_{H_D}}1_{\{z\leftrightarrow u\text{ in }\Omega\}}
 =G_{H_D}(z,u),\qquad z,u\in H_D .
 \tag{RCE11}
\]
No independence of component colors conditional on \(\Omega\) is used. In particular \(\mathcal B_{H_D}^{\Omega}\) is the actual uncolored marginal, not a newly sampled ordinary FK model. The signs used in RCE11 are those of the restricted exterior kernel for evaluating \(g\), not the restriction of the final full-graph spins after components may join through \(K\). The response in RCE4 continues to use the full \(K_G\).

At fixed \(R\), the source is summable and nonnegative. Ferromagnetic spin-correlation monotonicity under deleting the vertices of \(D\) gives \(G_{H_D}(z,u)\le G_G(z,u)\). The original homogeneous Gaussian bound is \(F_R(z):=\sum_u w_R(u)G_G(z,u)\le\lambda_R\), as explicitly recorded in BCR section 9 from GM5. Thus
\[
 E_{\mathcal B_{H_D}}W_{C_z}
 =\sum_{u\in H_D}w_R(u)G_{H_D}(z,u)\le F_R(z)\le\lambda_R,
 \qquad
 E_{\mathcal B_{H_D}}W_{C_z}^2\le W_R\lambda_R .
 \tag{RCE12}
\]
The square bound uses only \(W_{C_z}\le W_R\). We compare the hole state to the original state before using its Gaussian estimate. There is no translation-invariant estimate assumed inside a hole.

Use exactly RPC18's kernel \(g_{R,t}(D)\), with unordered distinct exterior components touching \(B_D\), masses \(W_CW_{C'}\), the original factor \(1/V_R\), and the BCO graph-measurable cut gate \(c_\Omega(C,C')\le t\). Every such component has a boundary anchor; counting it once for each of its anchors only enlarges the following sums:
\[
 \begin{split}
 V_R g_{R,t}(D)
 &\le\frac12E_{\mathcal B_{H_D}}\!
       \left(\sum_{C:C\cap B_D\ne\varnothing}W_C\right)^2\\
 &\le\frac12E_{\mathcal B_{H_D}}\!
       \left(\sum_{z\in B_D}W_{C_z}\right)^2
 \le\frac{b_D}{2}\sum_{z\in B_D}E_{\mathcal B_{H_D}}W_{C_z}^2 .
 \end{split}
 \tag{RCE13}
\]
Empty boundary or an empty pair sum causes no division. The cut can be any nonnegative deterministic number or infinity; discarding it is an upper bound.

The original all-real Gaussian comparison \(V_R\ge c_G\lambda_RW_R\), \(c_G>0\), is the SSG31 bound recorded in BCR section 9. Combining it with RCE12–13 and \(b_D\le6|D|\) gives
\[
 \boxed{\quad
 0\le g_{R,t}(D)
 \le\frac{b_D^2W_R\lambda_R}{2V_R}
 \le\frac{b_D^2}{2c_G}
 \le\frac{18}{c_G}|D|^2 .
 \quad}
 \tag{RCE14}
\]
This is uniform in all finite supported \(D\), all real \(R\ge1\), and all such \(t\). On a finite arbitrary ferromagnetic graph the preceding proof gives the exact bound \(g(D)\le b_DW(2V)^{-1}\sum_{z\in B_D}F_G(z)\). The particular critical Gaussian constant is not asserted there.

## 6. Why the coarsest internal spanning-tree certificate always decays

Retain RPC's reference probability \(\nu_{D,R}\): its generating marks and allowed two internal parity arrays carry the weights \(w_R(a)w_R(b)A_D(\eta)\), normalized by \(\mathcal A_{D,R}\); its independent target pair retains the full original \(\pi_R(x,y)\). It is a reference for an exact sum, not a replacement for \(P_R\). The connected conditional law and original pool factor are
\[
 X_R^\Lambda(D;a,b,\eta,x,y)
 =j_R\frac{W_E}{\lambda_R}1_{\{W_E\le\Lambda_R\lambda_R\}},
 \qquad
 \Theta_R^\Lambda(D)
 =\frac{E_{\nu_{D,R}}[r_D^{\rm conn}(\eta)X_R^\Lambda]}
        {E_{\nu_{D,R}}r_D^{\rm conn}(\eta)} .
 \tag{RCE15, credited RPC}
\]
The deterministic gate \(\Lambda_R\) can be any positive finite value or infinity. The actual \(j_R,E\) are the original-graph reconstruction described above, with all their targets, source ratios and restrictions. Since every supported reference parity admits a connected integer representative and the reconstruction is parity-measurable, RCE3/5 hold there as well. Hence
\[
 0\le X_R^\Lambda\le\frac{7B|D|}{\lambda_R}
 \quad \nu_{D,R}\text{-almost surely}.
 \tag{RCE16}
\]
This pointwise estimate, rather than an original-\(P_R\) moment transferred to \(\nu_{D,R}\), is what will be used.

Set \(p=\tanh^2\beta_c\in(0,1)\). RPC10–15 prove
\[
 r_D^{\rm conn}(\eta)
 \ge p^{\,n_D(\eta)-1}\ge p^{|D|-1}>0,\qquad
 \Theta_R^\Lambda(D)
 \ge p^{|D|-1}E_{\nu_{D,R}}X_R^\Lambda .
 \tag{RCE17, credited RPC}
\]
Here \(n_D(\eta)\) counts the components of the already forced-positive odd support, including isolates. The first inequality follows by forcing the remaining double-even edges of a quotient spanning tree. Those edges are independent only before connectivity conditioning. The displayed estimate is not an independence statement under the complete-root conditional law. The denominator in RCE15 is bounded above by one, which is the correct direction for the lower bound.

Let \(P_{K,R}\) be the unchanged distribution of the complete original root. Define the size-only lower certificate
\[
 \mathcal C_{R,\rm size}^{\Lambda,t}
 :=E_{P_{K,R}}\!\left[
       g_{R,t}(K)p^{|K|-1}
       E_{\nu_{K,R}}X_R^\Lambda\right],
 \qquad
 0\le\mathcal C_{R,\rm size}^{\Lambda,t}
       \le\mathcal U_R^\Lambda(t)
       =E_{P_{K,R}}[g_{R,t}(K)\Theta_R^\Lambda(K)] .
 \tag{RCE18}
\]
The final equality and comparison are the old RPC17–19 joint integral. The two original priors and both normalizers stay in that integral; the outer measure is a probability, not an independently selected root law.

RCE14 and RCE16 now give, with \(S_p=\sup_{n\ge1}n^3p^{n-1}<\infty\),
\[
 \boxed{\quad
 0\le\mathcal C_{R,\rm size}^{\Lambda,t}
 \le\frac{126B}{c_G\lambda_R}
       E_{P_{K,R}}\!\left[|K|^3p^{|K|-1}\right]
 \le\frac{126BS_p}{c_G\lambda_R}.
 \quad}
 \tag{RCE19}
\]
For an explicit finite ceiling one may use \(S_p\le\sum_{n\ge1}n^3p^{n-1}=(1+4p+p^2)/(1-p)^4\), obtained by differentiating the geometric series. No moment of \(|K|\) is assumed. The estimate is uniform over every stated \(\Lambda_R\) and \(t_R\), even if they vary with \(R\).

IRM7 is an all-displacement estimate on the one fixed corridor. Evaluating its inside-radius part at the origin, where \(G(0,0)=1\), gives for all sufficiently large \(R\in\mathcal U_{D_0}\)
\[
 \lambda_R\ge H_{D_0}^{-1}R^{3/2},\qquad
 \mathcal C_{R,\rm size}^{\Lambda_R,t_R}
 \le\frac{126BH_{D_0}S_p}{c_G}R^{-3/2}\longrightarrow0 .
 \tag{RCE20}
\]
The corridor width, its old SQ choices and \(B\) are fixed. No Binder-collapse assumption is needed for this implication once that corridor is stipulated. The same bound in RCE9 shows that any \(h_R=o(R^{3/2})\) contributes vanishing actual coefficient on this corridor. It does not show that the actual roots have such a size.

A slightly more general version clarifies the cost: for any deterministic nonnegative function \(f_R(n)\), if \(A=\sup_{R,n\ge1}n^3f_R(n)<\infty\), then
\[
 E_{P_{K,R}}\!\left[g_{R,t}(K)f_R(|K|)
                    E_{\nu_{K,R}}X_R^\Lambda\right]
 \le\frac{126BA}{c_G\lambda_R}.
 \tag{RCE21}
\]
This is an upper bound for the displayed reference integral. Calling that integral a lower certificate requires separately proving \(f_R(|D|)\le r_D^{\rm conn}(\eta)\) on the relevant support. RCE21 grants no such probability comparison.

RPC's finer quantity \(p^{n_D(\eta)-1}\) is deliberately outside RCE19: \(n_D(\eta)\) can equal one while \(|D|\) is large. The exact connectivity probability can then be one. Nor does RCE19 upper-bound \(\Theta_R^\Lambda\), \(\mathcal U_R^\Lambda\), actual same-color boundary mass, or \(\mathcal J_R\). Multiplying the size-only certificate by the old positive attachment, padding and cut-odds factors cannot remove its decay; abandoning its coarse size fee might.

## 7. The remaining actual interface, credited to the old sources

For the same actual parity selectors, let \(\mathcal R_R\) be the original generating-root response, \(\mathcal B_R^\partial\ge0\) BCR's weighted same-color distinct exterior-pair term, and \(\mathcal J_R^{(4)}\ge0\) PCR's exact four-distinct-raw-component remainder. BCR20 and PCR1 already give
\[
 0\le\mathcal R_R-\mathcal B_R^\partial\le\varepsilon_R^B,\qquad
 p^2\mathcal R_R+\mathcal J_R^{(4)}
 \le\mathcal J_R
 \le p^{-1}\mathcal R_R+\mathcal J_R^{(4)}+\varepsilon_R^P,
 \qquad \varepsilon_R^B,\varepsilon_R^P\longrightarrow0 .
 \tag{RCE22, credited old composition}
\]
Both errors have their existing fixed-\(B\), original critical Gaussian, all-real scope. Neither comparison is justified for a new arbitrary latent gate by invoking parity padding.

Writing \(\mathcal W_R=\mathcal B_R^\partial+\mathcal J_R^{(4)}\), the same old inequalities imply
\[
 p^2\mathcal W_R\le\mathcal J_R
 \le p^{-1}\mathcal W_R+p^{-1}\varepsilon_R^B+\varepsilon_R^P,
 \qquad
 \liminf\mathcal J_R>0
 \ \Longleftrightarrow\ \liminf\mathcal W_R>0 .
 \tag{RCE23, credited old composition}
\]
The equivalence refers to one and the same prescribed unbounded scale family and the same actual \(j_R\). It is an existing unpaid joint-response condition, not a newly proved positive mass. The new obstruction says that finite-root atomwise positivity and the size-only spanning-tree certificate cannot supply it. A successful argument could instead control the finer actual internal parity geometry together with exterior contacts, or the four-distinct term; neither is paid here.

## 8. Passage, overlaps and exact nonconclusions

The set inclusion \(E\subseteq K^+\) and the independent-sign inequalities hold on an original finite graph with its own normalizers. The constants six and seven additionally require maximum degree at most six, and the source mass bound uses \(w\le1\). For the critical statement, use the already constructed original complete-current/physical law and BCR's actual fixed-hole kernel first. Spin-correlation deletion monotonicity can be proved in finite free boxes by decreasing incident couplings to zero and then taking the free limits. It is not a stochastic domain-monotonicity assertion for currents.

The identification in RCE11 uses the complete exterior kernel and its first-spin marginal. It does not pass a complete connectivity event by bare cylinder total variation. At each fixed finite hole the old nonpercolation and complete-component construction supplies that kernel. The estimates RCE12–14 are then direct inequalities in that law. Their constants are uniform in \(D\) because boundary cardinality is retained explicitly; no growing-hole lower bound on a conditioning probability is required.

Restore the summable source and both full ordered priors at each fixed real \(R\). All exterior masses are at most \(W_R\), and \(j_R\le B\); countable component, root and source sums use nonnegativity, boundedness at that fixed \(R\), and Tonelli. Actual caps and equality thresholds are evaluated on the already constructed critical experiment, not transported by an assumed continuity of finite-box stopping events. Only afterward take the specified real-scale limit. The corridor parameter and completion bound never grow with \(R\).

The precise overlap is as follows. WPV supplies the four-sign/source-bias estimates, not the cardinality restriction RCE9. RPC already supplies the exact reference law and both connectivity fees, not the uniform vanishing bound RCE19 after the original exterior geometry is paid. BCO already proves that a crude certificate with a growing *external cut threshold* decays; RCE19 concerns the separate *internal root-cardinality fee* and is uniform in that external threshold. BCR/PCR already supply RCE22–23. QSR's original finite-scale positive certificate is neither repeated nor contradicted. This check covers these complete old bodies and their complete matching reviews; it is not an exhaustive repository or literature priority assertion.

Zero mass is never normalized; \(B=0\) gives zero throughout. Supported singletons have the actual empty answered trace and zero \(j^\chi,j^{\min}\), as RPC22 states. Empty boundary or pair sets give zero kernels. The proofs require fixed \(0<\beta_c<\infty\); no uniform endpoint constant in \(p\) is asserted. A normalized response needs its actual factor \(1/m_R\). Gaussian observations retain their actual \(\alpha_R\), and no positive signal is claimed at zero intensity or without controlling their old denominator.

There is no claim that \(\mathcal J_R\) tends to zero, that the original response is positive, that every retained root is large, or that the optimal Gaussian predictor is bounded by these pieces. The complete colored field, complete raw root and full histories remain analytic variables. CMU and the author's earlier LTS are not premises; unhanded FEP or other forming manuscripts have not been consulted. The original pure-power exponent, full-mesh uniqueness, all Schwartz mixed moments, OS/clustering, non-Gaussianity and full Möbius/SCT covariance remain unproved. Original problem: **OPEN**.

## Sources and review status

The exact main/review objects, immutable source authorities, own current full rereads and accurate same-actor reuse are listed in the source-reading register. Source review conclusions are not substituted for checking the used old proofs, and source review votes are not counted as RCE votes. The complete independent review request covers RCE1–23 and every unnumbered argument. This author candidate presently has **zero complete independent reviews**.

[BCR main](../post-lts-peer-response-intake/sources/bcr-main.md) and [complete review](../post-lts-peer-response-intake/sources/bcr-review.md);
[RPC main](../post-lts-peer-response-intake/sources/rpc-main.md) and [complete review](../post-lts-peer-response-intake/sources/rpc-review.md);
[BCO main](../post-lts-peer-response-intake/sources/bco-main.md) and [complete review](../post-lts-peer-response-intake/sources/bco-review.md);
[QSR main](../post-lts-peer-response-intake/sources/qsr-main.md) and [complete review](../post-lts-peer-response-intake/sources/qsr-review.md);
[IRM main](../rpf-review-preparation/sources/IRM-main.md) and [complete review](../rpf-review-preparation/sources/IRM-review.md);
[RPF main](../rpf-review/received-rpf/root-fusion-and-parity-measurable-irm-pool-response.md) and [complete review](../rpf-review/complete-independent-review.md);
[WPV main](../wpv-review/received-wpv/whole-pool-response-and-colored-fk-variance.md) and [complete review](../wpv-review/complete-independent-review.md);
[PCR main](../pcr-review/received-candidate/original-unit-pool-collisions-and-two-surviving-responses.md) and [complete review](../pcr-review/complete-independent-review.md).
