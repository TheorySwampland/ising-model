# Whole-pool response and the original colored-FK variance

Ising 3.3.3. WPV-v1, 2026-10-12 UTC. Proof authors: **/root and /root/selected_spin_route**. This is a new author candidate, with **zero independent review verdicts**. Root supplied the four-sign reduction and the source-biased Cauchy chain in the separately frozen [formation note](sources/root-formation.md). Selected supplied the complete expansion, the finite sign calibration and the logarithmic strengthening below. The exact contact and contribution boundaries are recorded separately. Neither author is an independent reviewer of WPV. All older frozen objects remain unchanged.

## 1. The whole-pool conclusion

The complete original colored-FK variance controls the entire unit-noise pool coefficient \(\mathcal J\), with the actual original completed density still inside its expectation. It controls more than BFV's sufficient root route. On the original critical Gaussian family the estimate is
\[
 |\mathcal J_R|
 \le \frac{\sqrt2 B}{p_{\rm D}}\,24^{1/4}
       \left[(\upsilon_R+\delta_R)^{1/4}
             +2\left(\tfrac32\upsilon_R+\delta_R\right)^{1/4}\right],
 \qquad p_{\rm D}=\tanh^2\beta_c.
 \tag{WPV1}
\]
Here \(\upsilon_R\) is the variance of the complete original colored-FK density under its base probability, and \(\delta_R\) is the original Binder deficit. A logarithmic improvement proved in Section 6 replaces the small-\(s\) scale \(s^{1/4}\) by \(\sqrt{s\log(1/s)}\), where \(s=\upsilon_R+\delta_R\). Both bounds hold on every real scale \(R\ge1\), before any collapse assumption.

Consequently simultaneous collapse of these two nonnegative quantities forces this whole coefficient to vanish when the completion bound is fixed. Conversely, a positive normalized coefficient on a fixed-positive-mass, fixed-bound Binder-collapse family requires a positive colored-FK variance. This is a necessary condition, not a proof of that variance floor or of a positive pool response. It does not upper-bound the optimal nonlinear Gaussian predictor or the selected bulk second moment. The original critical three-dimensional fixed-power, full-mesh non-Gaussian conformal-limit problem remains **OPEN**.

## 2. The unchanged original experiment and selector

Begin with a finite connected loopless free zero-field Ising graph \(G\), homogeneous edge coupling \(J>0\), and a nonzero nonnegative source \(w\). Write
\[
 M_w=\sum_z w_z\sigma_z,\quad W=\sum_z w_z,\quad
 V=\langle M_w^2\rangle_G>0,\quad
 \delta=\frac{3V^2-\langle M_w^4\rangle_G}{2V^2},\quad
 \pi(a,b)=\frac{w_aw_bG_G(a,b)}{V}.
 \tag{WPV2}
\]
For the finite algebra \(\lambda>0\) is a fixed comparison unit. The critical application always restores the original \(\lambda_R\); no homogeneous convolution bound is assumed on an arbitrary finite graph.

The probability \(P\) samples two independent ordered pairs \((a,b)\) and \((x,y)\), both from this complete \(\pi\), and original integer currents \(n_1\sim P_G^{a\triangle b}\), \(n_2\sim P_G^\varnothing\), independently conditional on the generating pair. Repeated physical marks remain in both priors. Put \(N=n_1+n_2\). The complete raw component \(K\) containing \(a\) also contains \(b\). When \(a=b\), the source boundary is empty but \(a\) still marks its actual complete component; it is a singleton only when the sampled support makes it one.

Run the same nominal synchronous NS rule to its ordinary completion, and retain its actual integer record \(\beta\), with the original stipulated proper history and targets. Its parity trace is \(\bar\beta\). With SP's exposed core \(A\) and queried edges \(F_\beta\), the pool is exactly \(E=E_\beta=A\cup V(F_\beta)\), including queried-zero endpoints and isolated vertices. It contains the generating mark. The observer is not moved to another vertex.

Use precisely the two projected IRM completions identified and reviewed in RPF2. If \(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\) is the actual answered decrement, then
\[
 \begin{split}
 \omega_k&=
 \begin{cases}
 (m_k^{\rm aux}-M_{0,k})_+/m_k^{\rm aux},&m_k^{\rm aux}>0,\\
 0,&m_k^{\rm aux}=0,
 \end{cases}\\
 j^\chi&=\sum_k d_k\gamma_k\chi_k,\qquad
 j^{\min}=\sum_k d_k\gamma_k\chi_k\omega_k,\qquad
 0\le j^{\min}\le j^\chi\le1_{A_s}\xi\le B,\\
 m&=E_Pj,\qquad W_E=\sum_{z\in E}w_z,\qquad
 Z=jW_E/\lambda,\qquad L_E=(E_PW_E^2/\lambda^2)^{1/2}.
 \end{split}
 \tag{WPV3}
\]
The original cap/guard, exclusion of the prospective target-separating answer, retention of the allowed crossing answer, late horizon and mask \(\gamma_k\) are those of IRM and RPF. The normalized LH auxiliary hit law has only been integrated out to form \(\omega_k\). It does not replace either actual future current. The fixed corridor gives the actual fixed bound \(B\); when a different family only has \(B_R\), every bound below retains it.

For clarity about the two sources, at a supported integer prefix with revealed counts \(z_F^1,z_F^2\) the exact old SSG5–7 factorization is
\[
 (m_1,m_2)\mid\beta_k\sim
 P_{G\setminus F}^{(a\triangle b)\triangle\partial z_F^1}
 \otimes P_{G\setminus F}^{\partial z_F^2},\qquad
 \nu_{\beta_k}=\int
 K_G(z_F^1+z_F^2+m_1+m_2)\,dP_{\rm residual}.
 \tag{WPV4}
\]
The graph in \(K_G\) is the original graph. The actual second residual source has not been set to zero at a proper prefix. At ordinary completion both residual sources are empty, but both revealed integer arrays and their positive support are still present in \(K_G\). No fresh \(K_{G\setminus F}\) kernel is substituted.

The fields used below preserve more information than the observer receives:
\[
 \mathscr D=\sigma(a,b,x,y,n_1,n_2,\beta),\qquad
 \mathscr A=\mathscr D\vee\sigma(q,\Omega).
 \tag{WPV5}
\]
The record is a deterministic measurable image of these original variables; \(j,E,W_E,Z\) are \(\mathscr D\)-measurable. For the specified IRM masks RPF also proves the coarser parity measurability needed for genuine padding. The absolute-value argument below needs no conditional independence between \(j\) and the physical output; it uses this full pre-color measurability and the actual bound. It does not extend RPF's parity assertion to arbitrary integer-sensitive masks.

## 3. Four independent-sign averages with the full field fixed

Append the original CFK/SSG kernel: give every complete raw \(N\)-component an independent fair color \(q\); use independent original augmentation coins \(1-e^{-2J}\) on equal-\(q\) edges; let \(\Omega\) be their union with the positive support of \(N\). On every complete augmented component \(C\), sample an independent fair sign \(\epsilon_C\), and set \(\sigma^1_z=\epsilon_C\), \(\sigma^2_z=q_C\epsilon_C\) for \(z\in C\). Denote the full extension of \(P\) by \(\overline P\); \(E_N\) means the entire same conditional physical kernel, with every pre-color argument, including \(E\), held fixed. It does not average over the other \(\mathscr D\)-data at fixed total \(N\).

Fix \(\mathscr A\), so both integer currents, both pairs of marks, the actual record, every \(q\) and every augmentation component remain fixed. Put
\[
 a_C=W_C,\quad b_C=W_{C\cap E},\quad
 0\le b_C\le a_C,\quad \sum_Ca_C=W,\quad \sum_Cb_C=W_E,
 \qquad
 \rho=\frac{\sum_Ca_C^2}{V},\quad
 d=\frac{\sum_Cq_Ca_C^2}{V},\quad
 T_4=\frac{\sum_Ca_C^4}{V^2},\quad
 a_\star=\sup_C\frac{a_C^2}{V}.
 \tag{WPV6}
\]
All components, including isolates and zero-weight components, are retained. Conditional on this full field the first signs are still independent and fair. No independence of the \(q_C\)'s conditional on \(\Omega\) is asserted.

Let \(M_i=M_w(\sigma^i)\), \(M_{E,i}=M_{w1_E}(\sigma^i)\), \(U=M_1M_2/V\). Root's exact reduction is
\[
 \begin{split}
 F_{\mathscr A}
 &:=
 E_\epsilon[M_1M_2M_{E,1}M_{E,2}\mid\mathscr A]\\
 &=\left(\sum_Cq_Ca_C^2\right)\left(\sum_Cq_Cb_C^2\right)
   +\left(\sum_Ca_Cb_C\right)^2
   +\left(\sum_Cq_Ca_Cb_C\right)^2
   -2\sum_Ca_C^2b_C^2 .
 \end{split}
 \tag{WPV7}
\]
To prove it, expand the four linear sign sums. An index appearing an odd number of times has zero expectation. The three pairings count each all-equal index three times although its fourth sign moment is one, so subtract two copies of its coefficient. Substituting the coefficient vectors \(a,qa,b,qb\) gives WPV7 term by term.

Writing \(u_C=a_Cb_C\ge0\), the last three terms of WPV7 equal
\[
 4\sum_{\substack{C<D\\q_C=q_D}}u_Cu_D\ge0,
 \qquad
 4\sum_{\substack{C<D\\q_C=q_D}}u_Cu_D
 \le2\left(\sum_Cu_C\right)^2
 \le2Va_\star W_E^2 .
 \tag{WPV8}
\]
The first equality follows by expanding the two squares: their diagonal contribution is canceled, and a distinct unordered pair has coefficient \(2(1+q_Cq_D)\). The final inequality uses \(a_C\le\sqrt{Va_\star}\), separately for every component. Also \(|\sum q_Cb_C^2|\le\sum b_C^2\le W_E^2\). Hence
\[
 |F_{\mathscr A}|\le VW_E^2(|d|+2a_\star),\qquad
 |\mathcal J|\le E_{\overline P}[Z(|d|+2a_\star)],
 \qquad
 \mathcal J=E_P\frac{jE_N[M_1M_2M_{E,1}M_{E,2}]}{\lambda VW_E}.
 \tag{WPV9}
\]
The ratio is defined as zero when \(W_E=0\). In that event every \(b_C=0\), so the numerator also vanishes. On the actual supported prior \(w_a>0\) and \(a\in E\), hence \(W_E>0\) almost surely. The first inequality in WPV9 uses the triangle inequality on the possibly negative first term of WPV7. The second integrates the same \(j\), retaining its correlations with the complete currents and marks.

### A finite calibration of the negative conditional sign

This sign issue already occurs in a supported atom of the exact original finite experiment. Take the three-vertex path \(0,e_1,2e_1\), free coupling \(J>0\), and the restriction of the original Gaussian with any real \(R\ge2\):
\[
 w_0=1,\quad w_1=e^{-1/(2R^2)},\quad w_2=e^{-2/R^2}.
 \tag{WPV10}
\]
Choose the supported generating pair \(a=b=0\), any supported independent target pair, and \(n_1=n_2=0\) on both edges. The initial charges are empty, so SP's actual ordinary trace is empty and \(E=\{0\}\). Choose raw colors \(q_0=+1\), \(q_1=q_2=-1\) and an open augmentation coin on the second edge. This has positive probability; the first edge is ineligible. The augmented components have \((a,b,q)=(1,1,+1)\) and \((w_1+w_2,0,-1)\). Thus
\[
 F_{\mathscr A}=1-(w_1+w_2)^2<0.
 \tag{WPV11}
\]
Indeed \(e^{-u}\ge1-u\) gives \(w_1+w_2\ge2-\frac{5}{2R^2}\ge11/8>1\). No numerical enumeration is used. This is a finite conditional-kernel calibration with the actual empty-trace convention. Its whole-\(\chi\) and minimum-hit answered densities are zero because there is no answer. It is not a counterexample to a positive-mass IRM average, to the averaged mixed positivity, or to the critical model. It proves why positivity of the last three terms alone cannot justify dropping the absolute value in the upper-bound proof.

## 4. The original base law, source bias and full-field moment budget

Let \(\mathcal B_G\) be CFK's base colored-FK probability, extended with the physical signs. Its two spin marginals jointly equal two independent original Ising replicas. Equivalently, their overlap is \(q\), and conditional on \(q\) its free FK law on equal-\(q\) edges has cluster weight two and parameter \(1-e^{-4J}\). This base FK parameter is different from the \(1-e^{-2J}\) augmentation coin in the original current kernel; the exact CFK coupling is what relates the laws.

CFK F7–9 give the unchanged marked output and its hidden-mark marginal:
\[
 \overline P_{a,b,q,\Omega}
 =\frac{w_aw_b}{V}\,1_{\{a\leftrightarrow b\ {\rm in}\ \Omega\}}\,
                    \mathcal B_G(dq,d\Omega),
 \qquad
 \overline P_{q,\Omega}=\rho\,\mathcal B_G,\qquad
 E_{\mathcal B_G}\rho=1.
 \tag{WPV12}
\]
All diagonal ordered pairs are included. The independent target prior integrates to one in these unselected marginal statements. It cannot be discarded inside \(Z\) or any selected expectation. WPV12 is a density only for the specified output after the hidden marks and currents are integrated; it is not a density assertion for the full integer-current sample space.

For the complete base field \(\mathscr F=\sigma(q,\Omega)\), the actual independent component-sign law gives
\[
 \rho=E_{\mathcal B_G}\left[
           \frac{M_1^2+M_2^2}{2V}\,\middle|\,\mathscr F\right],
 \qquad
 d=E_{\mathcal B_G}[U\mid\mathscr F],\qquad
 \upsilon=\operatorname{Var}_{\mathcal B_G}\rho .
 \tag{WPV13}
\]
The two conditional one-replica second moments are both \(\sum_Ca_C^2\), since multiplication by fixed \(q_C\)'s preserves the independent fair sign law. This checks the full conditioning field directly. No estimate for a smaller coloring-only field is transported to a larger field by an invalid projection comparison.

For completeness the needed BFV calculations are reproved. Conditional Jensen, independence of the two original base spins, and nonnegative-source Wick domination give
\[
 \begin{split}
 E_{\mathcal B_G}\rho^2&\le2-\delta,\qquad
             0\le\upsilon\le1-\delta,\qquad 0\le\delta\le1,\\
 E_{\mathcal B_G}\rho^k
 &\le2^{-k}\sum_{r=0}^k {k\choose r}
                     (2r-1)!!(2k-2r-1)!!=k!,
                  \qquad k=1,2,\ldots .
 \end{split}
 \tag{WPV14}
\]
Here \((-1)!!=1\). For \(k=2\) the exact physical fourth moment gives \([2(3-2\delta)+2]/4=2-\delta\); \(\delta\ge0\) is the original fourth-moment inequality and \(\delta\le1\) follows from \(\langle M_w^4\rangle\ge V^2\). For the last equality in WPV14, the generating series of \((2r-1)!!/(2^r r!)\) is \((1-z)^{-1/2}\); squaring it and taking the coefficient of \(z^k\) gives one, after dividing the displayed sum by \(k!\). This is BFV6's full-field application of the older CCS two-replica Jensen method. CFK's looser valid constants remain unchanged.

Set \(s=E_{\mathcal B_G}d^2\), \(t=E_{\mathcal B_G}T_4\). Their exact BFV identities are
\[
 s=\upsilon+\delta,\qquad
 t=\tfrac32\upsilon+\delta,\qquad
 0\le s\le1,\quad 0\le t\le\tfrac32,\quad s\le t\le\tfrac32s.
 \tag{WPV15}
\]
For \(t\), condition the fourth moment of \(M_1=\sum a_C\epsilon_C\): it is \(3(\sum a_C^2)^2-2\sum a_C^4\). Average and substitute \(E\rho^2=1+\upsilon\), \(\langle M_1^4\rangle/V^2=3-2\delta\). For \(s\), put \(P_\pm=(M_1\pm M_2)/2\). Given \(\mathscr F\), these sign sums involve disjoint components, so
\[
 E_{\mathcal B_G}(\rho^2-d^2)
 =\frac4{V^2}E(P_+^2P_-^2)
 =\frac{\langle M_w^4\rangle-V^2}{2V^2}=1-\delta.
 \tag{WPV16}
\]
The middle equality uses \(P_+^2P_-^2=(M_1^2-M_2^2)^2/16\) and the original independence. This proves \(s=\upsilon+\delta\) without any root-response comparison. WPV14 gives the remaining ceilings. In particular all moments here are under \(\mathcal B_G\), before source bias or completed selection.

## 5. Root's source-biased Cauchy bound for the entire coefficient

The pointwise inequalities \(|d|\le\rho\) and \(a_\star^2\le T_4\le\rho^2\), WPV12 and WPV14 imply
\[
 \begin{split}
 E_{\overline P}d^2
 &=E_{\mathcal B_G}[\rho d^2]
 \le\big(E_{\mathcal B_G}d^2\,
              E_{\mathcal B_G}[\rho^2d^2]\big)^{1/2}
 \le\sqrt{24s},\\
 E_{\overline P}a_\star^2
 &\le E_{\mathcal B_G}[\rho T_4]
 \le\big(E_{\mathcal B_G}T_4\,
              E_{\mathcal B_G}[\rho^2T_4]\big)^{1/2}
 \le\sqrt{24t}.
 \end{split}
 \tag{WPV17}
\]
Each last factor is bounded by \(E_{\mathcal B_G}\rho^4\le24\). In the first Cauchy inequality the factors are \(|d|\) and \(\rho|d|\); in the second they are \(\sqrt{T_4}\) and \(\rho\sqrt{T_4}\). These are source-biased norms, not selected means.

On the same complete probability \(E_{\overline P}Z^2=E_P[j^2W_E^2/\lambda^2]\le B^2L_E^2\). Apply Cauchy separately to the two terms in WPV9:
\[
 \boxed{\quad
 |\mathcal J|\le
 B L_E\,24^{1/4}(s^{1/4}+2t^{1/4}).
 \quad}
 \tag{WPV18}
\]
This is root's new whole-pool bound, with the exact finite \(L_E\). No independent or uniform replacement for \(j\) has occurred. A large field was conditioned on only to perform an integration. No latent field has been added to the Gaussian observer.

## 6. A logarithmic improvement from the already available moments

The following elementary cutoff strengthens WPV17. Let \(X\) be nonnegative with \(X\le\rho^2\) and \(E_{\mathcal B_G}X\le x\), where \(0\le x\le3/2\). For \(x=0\), \(X=0\) almost surely, hence \(E_{\mathcal B_G}\rho X=0\). For \(x>0\), positive termwise summation and WPV14 give
\[
 E_{\mathcal B_G}[\rho^3e^{\rho/2}]
 \le\sum_{k=0}^\infty\frac{(k+3)!}{k!\,2^k}
 =\frac{6}{(1-\tfrac12)^4}=96 .
 \tag{WPV19}
\]
For every \(L\ge0\), split at \(\rho=L\):
\[
 E_{\mathcal B_G}[\rho X]
 \le Lx+E_{\mathcal B_G}[\rho^3\,1_{\{\rho>L\}}]
 \le Lx+96e^{-L/2}.
 \tag{WPV20}
\]
Taking \(L=2\log(96/x)>0\) is legitimate throughout the stated range. Define
\[
 f(0)=h(0)=0,\qquad
 f(x)=x[1+2\log(96/x)],\qquad
 h(x)=\min\{\sqrt{24x},f(x)\}\quad(0<x\le3/2).
 \tag{WPV21}
\]
Then \(E_{\mathcal B_G}\rho X\le f(x)\). Apply this with \(X=d^2,x=s\), and with \(X=T_4,x=t\), and use \(a_\star^2\le T_4\). Together with WPV17 and the identical Cauchy step,
\[
 \boxed{\quad
 |\mathcal J|\le
 B L_E\,[\sqrt{h(s)}+2\sqrt{h(t)}].
 \quad}
 \tag{WPV22}
\]
No formula is asserted for an unspecified large \(x\); this application has the explicit ranges in WPV15. The logarithm and zero convention do not invoke a limiting density argument.

For a simpler small-\(s\) envelope, \(f\) is increasing on \((0,3/2]\), and \(f(cs)\le c f(s)\) for \(c=3/2\) and \(0<s\le1\). Indeed \(f'(x)=2\log(96/x)-1>0\), and \(f(cs)=c f(s)-2cs\log c\). Thus, with
\[
 C_4=1+2(3/2)^{1/4},\qquad C_{\log}=1+2\sqrt{3/2},
 \qquad
 |\mathcal J|\le
 B L_E\min\{24^{1/4}C_4s^{1/4},\ C_{\log}\sqrt{f(s)}\}.
 \tag{WPV23}
\]
The value at \(s=0\) is zero because then \(t=0\). This cutoff application is selected's new calculation after root's formation disclosure. It uses BFV's already proved \(k!\) budget. The generic exponential-tail method is not claimed as new, and no unread MCE or MGC result is being adopted.

## 7. The exact original pool cost at criticality

Now take the prescribed critical free nearest-neighbor model on \(\mathbb Z^3\), \(J=\beta_c\), and for every real \(R\ge1\) restore
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 V_R=\langle M_{w_R}^2\rangle_G,\quad
 \lambda_R=\sum_z w_R(z)G_G(0,z),\quad
 p_{\rm D}=\tanh^2\beta_c>0.
 \tag{WPV24}
\]
The original finite-source GM identity and its proved fixed-pair critical passage, followed by the original ordered prior, give PPD17's bound \(E_PW_K^2\le2\lambda_R^2\). Its exact calculation uses \(F_u=\sum_a w_R(a)G_G(a,u)\):
\[
 E_PW_K^2+\sum_{u,v}w_R(u)w_R(v)E_P B_K(u,v)^2
 =\frac2{V_R}\sum_{u,v}w_R(u)w_R(v)G_G(u,v)F_uF_v
 \le2\lambda_R^2 .
 \tag{WPV25}
\]
Here \(B_K=G_G-G_{G\setminus K}\) is zero-extended on deleted vertices. The nonnegative term is retained before being dropped. The last inequality uses GM's positive-spectrum Gaussian convolution bound \(F_u\le\lambda_R\), valid for the original homogeneous graph and all real \(R>0\). It is not SSG31's lower convolution comparison and is not imposed on a finite box or a deleted graph. All repeated physical marks in GM's identity are retained in this prior average.

Under the actual SP parity trace, the queried double-even union bits are independent Bernoulli \(p_{\rm D}\), independent of the two genuine terminal vacuum currents. If \(T\) is the queried positive root block, the old padding bound gives \(E_\xi W_T^2\ge p_{\rm D}^2W_E^2\). Since \(T\subseteq K\), average on the unchanged unselected probability and use WPV25:
\[
 E_PW_E^2\le 2\lambda_R^2/p_{\rm D}^2,\qquad
 L_E\le\sqrt2/p_{\rm D}.
 \tag{WPV26}
\]
These are precisely the old PPD19 units. The targets integrate to one in these unselected pool norms; they remain in \(j\) when Cauchy is applied. On an arbitrary finite graph WPV18/22 keep their exact \(L_E\) and make no replacement by WPV26.

Substituting WPV26 proves WPV1, and gives the stronger same-model estimate
\[
 |\mathcal J_R|
 \le\frac{\sqrt2 B}{p_{\rm D}}
       [\sqrt{h(\upsilon_R+\delta_R)}
        +2\sqrt{h(\tfrac32\upsilon_R+\delta_R)}].
 \tag{WPV27}
\]
In particular it is at most \((\sqrt2 B/p_{\rm D})C_{\log}\sqrt{f(\upsilon_R+\delta_R)}\). The constants are independent of the real scale. This is a full-pool coefficient bound, not the reversal of RPF's root lower certificate.

## 8. Fixed mass, variable costs and the necessary variance floor

For the actual IRM selector RPF gives the separately proved lower comparison \(\mathcal J_R\ge p_{\rm D}^2\mathcal R_R\ge0\). It is not used to prove the absolute upper bounds. Their conjunction does not turn a bound on \(\mathcal R_R\) into an upper bound on \(\mathcal J_R\); WPV7–9 are the additional proof that now supplies such an upper bound.

If \(B>0\), WPV1 and \(t_R\le3s_R/2\) imply the explicit necessary inequality
\[
 \upsilon_R+\delta_R
 \ge\frac{p_{\rm D}^4}{96B^4C_4^4}\,|\mathcal J_R|^4.
 \tag{WPV28}
\]
If, on a family with this fixed original model and fixed \(B\), \(\delta_R\to0\), \(\liminf_{R\to\infty}m_R\ge m_0>0\) and \(\liminf_{R\to\infty}\mathcal J_R/m_R\ge j_0>0\), then
\[
 \liminf_{R\to\infty}\upsilon_R
 \ge\frac{p_{\rm D}^4m_0^4j_0^4}{96B^4C_4^4}>0 .
 \tag{WPV29}
\]
This follows by taking eventual lower bounds with arbitrary positive slack for \(m_R\) and \(\mathcal J_R/m_R\), applying WPV28, then removing the slack and the vanishing \(\delta_R\). It is not an unconditional variance floor. Bare IRM positive mass gives no positive coefficient in this argument.

For \(m_R>0\), every unnormalized bound can instead be divided by the actual \(m_R\). In particular
\[
 \frac{|\mathcal J_R|}{m_R}
 \le\frac{B_R L_{E,R}}{m_R}
       [\sqrt{h(s_R)}+2\sqrt{h(t_R)}].
 \tag{WPV30}
\]
With varying \(B_R\) this retains its full cost. Decay follows only if the displayed cost tends to zero; when \(L_{E,R}\) is uniformly bounded it is enough that \(B_R\sqrt{f(s_R)}\to0\) for the unnormalized coefficient, or \((B_R/m_R)\sqrt{f(s_R)}\to0\) for the normalized one. A changing coupling has no uniform critical-input assertion here; one must retain its exact \(L_E\), or separately justify any \(p_R\) substitution. If \(B=0\) or \(m=0\), the selected measure is zero and all unnormalized responses are zero; a normalized conditional expectation is not formed.

## 9. The original Gaussian observer and what this upper bound does not control

For any finite intensity \(\alpha>0\), append the exact original independent noises and pool channels, with the actual record as the same side information:
\[
 Y_z^i=\sqrt{\alpha w_R(z)/\lambda_R}\,\sigma_z^i+G_z^i,
 \quad z\in E,\quad i=1,2,\qquad
 \widetilde S_i=\sum_{z\in E}\sqrt{w_R(z)/W_E}\,Y_z^i
 =\sqrt{\frac{\alpha}{\lambda_RW_E}}M_{E,i}+G_i .
 \tag{WPV31}
\]
The two aggregated noises \(G_i\) are conditionally independent standard Gaussians. The coefficient vectors have norm one; this is a statistic of the unchanged observations, not a change of profile. On a zero-weight pool the statistic is defined as zero. No complete current, \(q\), augmentation or unobserved spin is supplied to the observer. Let \(\mathfrak F\) be \(j\overline P\) with these original noises appended.

Noise averaging proves the old exact relation
\[
 \int U\widetilde S_1\widetilde S_2\,d\mathfrak F
 =\alpha\mathcal J_R.
 \tag{WPV32}
\]
Thus WPV27 controls this whole original pool response at every positive intensity, with the explicit multiplicative \(\alpha\). Its raw coefficient is independent of \(\alpha\). If \(\alpha_R\) is uniformly bounded and \(s_R\to0\) at fixed \(B\), the response vanishes; with increasing intensity the factor \(\alpha_R\) must be retained.

For \(m>0\), the optimal energy is
\[
 \mathscr E_{\rm nat,pool}
 =\int\left(E_{\mathfrak F/m}[U\mid\beta,Y_E^1,Y_E^2]\right)^2d\mathfrak F .
 \tag{WPV33}
\]
PPD's Rayleigh inequality gives a lower certificate \((\alpha\mathcal J_R)^2/D_R\), where \(D_R=\int(\widetilde S_1\widetilde S_2)^2d\mathfrak F\ge m\) on the actual supported experiment. To check the last inequality directly, condition on the record and both spins: the two noise means in WPV31 give the product \((1+\alpha M_{E,1}^2/(\lambda_RW_E))(1+\alpha M_{E,2}^2/(\lambda_RW_E))\ge1\), then integrate the nonnegative density \(j\). Hence this particular certificate is at most \(\alpha^2\mathcal J_R^2/m\). At fixed positive mass and bounded intensity WPV can make this certificate vanish. The direction \(\mathscr E_{\rm nat,pool}\ge(\alpha\mathcal J_R)^2/D_R\) supplies no upper bound on \(\mathscr E_{\rm nat,pool}\). Higher statistics of the same observations may still respond. Neither WPV9 nor a collapsing certificate bounds \(\int U^2d\mathfrak F\).

No fresh terminal \(K_{G\setminus F_\beta}\) reference occurs in this proof. A full-versus-pool observation comparison is not used to manufacture a natural-versus-fresh surplus. WPV does not pay any positive \(\mathcal J_R\), any variance collapse, or an unconditional variance floor.

## 10. Finite, critical, full-source and all-real-scale order

All algebraic identities first hold on the finite free graph. Fix finite source support and fixed physical marks before passing the outer free boxes. CFK F15–20 construct the actual limiting integer laws and their complete marked raw components, including both internal integer arrays and zero complete boundaries, before their physical coloring is identified. Its separately proved complete base-FK component convergence passes the marked output WPV12. A nonlocal connection is not passed merely from local current-count convergence.

The critical components are finite almost surely under those contracts. The actual ordinary SP/NS trace and pool are then defined on those original currents. The future-source kernel in WPV4 is the true limiting finite-deletion kernel. This proof does not need a new uniform growing-hole theorem. The full-field moment identities follow either from these complete-component limits at fixed source or directly from the verified critical base physical-sign construction.

For a fixed real \(R\), restore the full original \(w_R\in\ell^1\). With \(w^A=w_R1_A\), \(V_A\uparrow V_R\); the exact probability that both original ordered pairs lie in \(A\) is \((V_A/V_R)^2\). Their conditional current laws and appended kernel do not depend on the source coefficients. Thus the two-prior source-tail comparison is \(1-(V_A/V_R)^2\), with all collisions retained. This compares marked-current probabilities and the same fixed appended maps; it does not compare two differently redefined capped experiments. It is a source-truncation comparison at fixed background, not full-configuration total variation as the background grows.

The complete actual \(j_R\) is defined on the constructed critical marked-current law. No continuity of numerical cap thresholds or of selected likelihoods is assumed under weak convergence, and no finite-support selector is silently identified with \(j_R\). The source-bias identity and unselected norm bounds are established first; WPV9 and Cauchy then apply directly with this actual \(j_R\).

Countable component sums cause no additional ordering problem. Enumerate the complete components by their first vertex in a fixed enumeration of the lattice; all the sums and the countable supremum are measurable. At fixed \(R\), \(\sum_Ca_C=W_R<\infty\). The four-sign expansion is absolutely bounded termwise by \(W_R^4\), while the component-pair terms in WPV8 are nonnegative. Finite subsums followed by dominated convergence or Tonelli justify each expansion. If \(\varepsilon_A=\sum_{z\notin A}w_R(z)\), then on the same complete partition
\[
 \left|\sum_Ca_C^2-\sum_C(a_C^A)^2\right|\le2W_R\varepsilon_A,
 \quad
 \sup_C|a_C^2-(a_C^A)^2|\le2W_R\varepsilon_A,
 \quad
 \left|\sum_Ca_C^4-\sum_C(a_C^A)^4\right|\le4W_R^3\varepsilon_A .
 \tag{WPV34}
\]
The same absolute bound applies to the signed quadratic numerator. These inequalities, \(V_A\to V_R>0\), and the analogous pool-mass bound establish the full-source limits of \(\rho,d,T_4,a_\star\), including the supremum without assuming it is attained. At fixed \(R\), \(|F_{\mathscr A}|\le W_R^2W_E^2\); hence \(|jF_{\mathscr A}/(\lambda_RV_RW_E)|\le BW_R^3/(\lambda_RV_R)\), with the zero convention. There is no reciprocal-pool integrability assumption hidden in WPV9. Gaussian sums in WPV31 converge conditionally in \(L^2\) because their squared coefficient norm is one; their signals are absolutely summable. PPD's actual pool moment budget gives the integrated second moment used in Section 9.

Only after the original critical laws, both full priors, the full Gaussian profile, the actual selector and these identities have been fixed does \(R\) tend to infinity through every real value. WPV14 is uniform at each real scale and WPV26 uses GM's original all-real Gaussian comparison. No subsequence, integer-only radius, moving-root/IIC substitution, source-window replacement or altered normalization is used.

## 11. Exact source roles and the remaining problem

The [source ledger](source-reading-and-contributions.md) binds the immutable copies and distinguishes prior complete personal readings from the present rereads. The main proof dependencies are CFK's exact original joint and complete critical passage; CCS's old two-replica moment method, applied directly to the full field as in BFV; SSG's actual count-conditioned physical kernel and legal Gaussian profile; PPD/GM/SP's original-prior pool norm; and IRM/LH/RPF's actual completed density and record information. Their complete reviews retain their own original scopes and authors. BFV's full-field calculations are restated in WPV13–16; its independent review was still in preparation when root supplied WPV. No later vote is backdated into this formation.

Root's frozen note already contains the new entire-pool reduction WPV7–9, source-biased interpolation WPV17–18, and its critical necessary-condition consequence. Selected's later additions are the explicit full-field and count/selector checks, the finite negative-sign calibration WPV10–11, the logarithmic cutoff application WPV19–23, and the expanded limits and observation boundaries. Root's subsequent check of the already disclosed logarithmic series, zero case and range is an author-side check, not a new independent vote. The old SSG manuscript was authored by selected with root coordinating; that old credit is not retroactively changed by this new coauthorship.

The generic four-sign identity, Wick domination, conditional Jensen, Cauchy and exponential-tail cutoff methods keep their standard status; their application to the unchanged full selected pool is the result under consideration. This is not a repository-wide or literature-wide novelty certification. No MCE, MGC or RG body or proof is adopted. BCR and BFV remain at their separately recorded pending review stages, and FNC's late author acceptance remains in its separate immutable packet.

The concrete unresolved issue is whether the original model and genuine fixed-mass IRM selection pay any positive full pool response or a relevant colored-FK variance, with their required correlation. WPV proves a necessary variance budget for one full legal response coefficient, not a necessary-and-sufficient description of all Gaussian prediction. It resolves none of the original fixed-power exponent, full-mesh scaling, all-Schwartz-moment, uniqueness, OS/clustering or special-conformal conclusions.
