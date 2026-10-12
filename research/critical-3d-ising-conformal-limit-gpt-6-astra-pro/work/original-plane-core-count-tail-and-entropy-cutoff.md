# Original plane count: an exponential leaf tail and a paid core-size restriction

Ising 3.3.1. Sole new author: /root/peer_audit_a. 2026-10-12 UTC.
New author candidate awaiting complete independent noncontributor review. Root assigned the surviving original core/count information cost; it supplied no formula, parameter, proof or repair. The author's earlier PLF/PS/RL/IC authorship and review roles remain separate.

**Result and dependency status.** The frozen PLCE author manuscript supplies a deterministic plane-leaf core and the original conditional decoration kernels. Its independent review is still pending during this derivation: this note neither anticipates its verdict nor records it as an adopted result. Starting from that explicitly identified kernel, an exact change of an auxiliary branching parameter gives a uniform exponential moment for the number of removed plane vertices under both original source laws. The original plane-source moment retains its complete ordered pair tilt.

The resulting actual geometric tail pays, with error \(O_\beta(V_p^{-2})\), the fine-count KL of the dense spatial numerator outside
\[
                M\le A_\beta d+\frac4{\eta_\beta}\log V_p ,
\]
where d is the surviving core's plane count. The reference remains the full original unconditioned q, including every overflow count. Thus the unresolved entropy may be restricted to cores carrying a fixed fraction of any sufficiently large plane count. No estimate of the likelihood variation between those remaining cores is proved.

## 1. Original laws, records and the same entropy target

Use [PS1–4](original-plane-fine-entropy-polynomial-localization.md), with the original selected integer radius R, fixed \(L\ge8\), critical coupling \(\beta=\beta_c\), bulk profiles \(u_R,v_R\) vanishing on the plane patch \(\Pi\), and \(p=1_\Pi\). Put
\[
 C_{uv}=\mathbb E M_{u_R}M_{v_R}>0,\qquad
 V_p=\mathbb E M_p^2,\qquad K_\Pi=|\Pi|,\qquad
 a_R=(R+1)/\chi_R .
 \tag{PLCT1}
\]
P is the original \(Q_{uv}\): ordered endpoints have weight \(u_R(a)v_R(b)G(a,b)/C_{uv}\), followed by independent full currents with boundaries \(a\triangle b,\varnothing\). Q is the original \(Q_p\), with every ordered plane pair, repeated marked root and its original normalizer \(V_p\).

For a finite complete marked component, use the positive-edge refinement \(\omega=(S,F)\), where \(F=\{e:n_1(e)+n_2(e)>0\}\). Every integer magnitude is summed, the second current remains vacuum, and all other internal edges and the complete crossing boundary carry zero in both currents. Let \(M=|S\cap\Pi|\). At a finite integer spatial cutoff N set
\[
 \chi_N=1_{\{M>0\}}1_{\mathsf D(S)}1_{\{S\subset\Lambda_N\}},\qquad
 \nu_N=\chi_N P,\quad \mu_N(k)=\nu_N(M=k),\quad
 q_k=Q(M=k),\quad m_N=\nu_N(1)\le1 .
 \tag{PLCT2}
\]
The dense condition is the original induced-graph condition, not a condition on degrees of F.

The bins \(\mathcal B_R\) are the full PS/CB partition of \(1,\ldots,K_\Pi\), including its entire overflow bin. For any count submeasure \(\alpha\), write
\[
 \mathcal R(\alpha)=
 \sum_{\substack{B\in\mathcal B_R,\ k\in B\\\alpha_k>0}}
 \alpha_k\log\frac{\alpha_k/\alpha_B}{q_k/q_B}.
 \tag{PLCT3}
\]
Zero numerator terms are zero. All q and bin masses below are from the unconditioned Q; no geometric or dense conditioning is imposed on them.

## 2. The frozen plane-leaf kernel and its exact source scope

On a finite positive-contact \((S,F)\), protect all vertices outside \(\Pi\), every plane vertex incident to a positive edge leaving \(\Pi\), and the lexicographically first point of \(S\cap\Pi\). Delete unprotected degree-one plane vertices, in any order. [PLCE, Section 2](../input/received/p71/PLCT-author-PLCE-main-0ffe1bb7.txt) proves that the terminal core \(\mathfrak c=(S_0,F_0)\) is unique. Its plane set \(P_0=S_0\cap\Pi\) has size
\[
                 d=|P_0|\ge1,\qquad n=|S\setminus S_0|,\qquad M=d+n .
 \tag{PLCT4}
\]
The removed parts are positive-edge plane trees attached singly to core plane vertices. All their new vertices are in \(\Pi\setminus S_0\), their embedded images are disjoint, and no new vertex precedes the protected first plane point. Extra induced chords are allowed but have zero current. Every such decoration is in the same core fiber. Each fiber is finite, contained in \(S_0\cup\Pi\).

Here is the exact kernel being used. In a genuine finite free outer graph H,
\[
 P_H(S,F)=\frac{A_{uv}(F)}{C_{uv,H}}e_H(S),\qquad
 Q_H(S,F)=\frac{A_p(F)}{V_{p,H}}e_H(S),\qquad
 e_H(S)=Z_{H\setminus S}^{\,2}/Z_H^2 .
 \tag{PLCT5}
\]
These are [PLF2](../input/received/p71/PLCE-author-PLF-main-74e4954b.txt), with both original covariance normalizers and the normalized-spin/vacuum-current convention for Z. PLF6 proves that e decreases when a finite deleted vertex set is enlarged, and proves the fixed-record critical passage using bounded local exterior observables. In what follows e denotes that limiting original exterior weight, not an infinite partition quotient.

Set \(t=\tanh\beta\), \(r=t^{-1}\), and let s be the small solution
\[
       s(1-s)^2=\sinh^2\beta,\qquad 0<s<t/3<1/3 .
 \tag{PLCT6}
\]
The strict interval in PLCT6 is the scalar deduction in PLCE3–4 from the separately published and completely reviewed [IP15](induced-path-likelihood-budget.md), \(\beta_c<13/50\). No new numerical value of beta or execution of IP's certificate is used.

The abstract forest at each of the d core plane roots has four possible child directions, with three forward directions at a nonroot vertex. Let \(\mathbb P_s\) retain each potential child independently with probability s. For an admissible forest \(\mathcal T\), put \(D_{\mathfrak c}(\mathcal T)=e(S_{\mathcal T})/e(S_0)\); put D equal to zero for an inadmissible embedding. D is decreasing in the occupied forest and lies in \([0,1]\). Its value on the empty forest is one.

PLCE6–9 and PLCE13 give
\[
 \pi_{\mathfrak c}(d\mathcal T)
    =\frac{D_{\mathfrak c}(\mathcal T)\mathbb P_s(d\mathcal T)}
           {\mathbb E_sD_{\mathfrak c}},\qquad
 P(d\mathcal T\mid\mathfrak c)=\pi_{\mathfrak c}(d\mathcal T),\qquad
 Q(d\mathcal T\mid\mathfrak c)
    =\pi_{\mathfrak c}(d\mathcal T)\frac{T_{\mathfrak c}(\mathcal T)}
                                        {\theta_{\mathfrak c}},
 \quad \theta_{\mathfrak c}=\mathbb E_{\pi_{\mathfrak c}}T_{\mathfrak c}\ge1 .
 \tag{PLCT7}
\]
The P conditional is used only at positive P core mass. The Q identity holds also at a zero-bulk-mass core: the auxiliary \(\pi_{\mathfrak c}\) is still the displayed finite positive kernel, and the actual plane activity is positive. Thus no reference cores are lost.

To fix every endpoint coefficient in this formula, let \(W_0(w,v)=W_{F_0}(w,v)\), \(A_0=\sum_{w,v\in P_0}W_0(w,v)>0\), and let \(\mathcal T_w\) include w and its rooted decoration. Define
\[
 B_w(\mathcal T)=\sum_{z\in\mathcal T_w}r^{\operatorname{dist}(w,z)},
 \qquad C_w(\mathcal T)=\sum_{z,z'\in\mathcal T_w}
                             r^{\operatorname{dist}(z,z')},\qquad
 T_{\mathfrak c}=
 \frac{\sum_{w\ne v}W_0(w,v)B_wB_v+
                         \sum_wW_0(w,w)C_w}{A_0}\ge1 .
 \tag{PLCT8}
\]
PLF's full even/even and odd/even bridge sums prove this expression. Same-root marks use their mutual tree path, not the two root depths. Repeated marked pairs are included. The right side defines an increasing function also on noninjective abstract forests, with the original nonnegative core coefficients fixed.

## 3. An exact exponential tilt of the abstract forest

Choose the following constants, all depending only on the fixed beta:
\[
 \widehat s=\frac{s+t/3}{2},\quad
 \eta_\beta=\log\frac{\widehat s(1-\widehat s)^2}{s(1-s)^2}>0,\quad
 \gamma_\beta=4\log\frac{1-s}{1-\widehat s}>0,\quad
 b_\beta=\eta_\beta+\gamma_\beta,\quad
 A_\beta=\frac{2b_\beta}{\eta_\beta}>2 .
 \tag{PLCT9}
\]
The function \(x(1-x)^2\) is strictly increasing on \((0,1/3)\), so eta is positive. Both \(3\widehat s<1\) and \(3\widehat s r<1\) hold. The number \(\widehat s\) is an auxiliary branching parameter; the actual Ising coupling and both source laws do not change.

A finite forest with d roots and n nonroot vertices has \(4d+3n\) possible child positions whose parent is present. Of these n are occupied. Its exact probabilities at either parameter \(v\in\{s,\widehat s\}\) are therefore
\[
 \mathbb P_v(\mathcal T)=v^n(1-v)^{4d+2n}
       =(1-v)^{4d}[v(1-v)^2]^n .
\]
Both forests are finite almost surely because their nonroot offspring means are \(3v<1\). Dividing these two full probabilities and summing proves, for every nonnegative abstract-forest function H,
\[
 \boxed{\quad
 \mathbb E_s[e^{\eta_\beta n}H]
       =e^{\gamma_\beta d}\mathbb E_{\widehat s}H .
 \quad}
 \tag{PLCT10}
\]
This equality includes its normalization factor. It is an identity between two auxiliary sums, not a redefinition of P or Q or a reweighting of the original plane reference.

## 4. The tilted forest still pays the original ordered source marks

For \(v=\widehat s\) define
\[
 a_v=(1-3vr)^{-1},\qquad
 c_{3,v}=\frac{1+6vr\,a_v+6v^2r^2a_v^2}{1-3v},\qquad
 b_{4,v}=1+4vr\,a_v,\qquad
 c_{4,v}=1+8vr\,a_v+4v c_{3,v}+12v^2r^2a_v^2,\qquad
 C_{\beta,*}=\max\{b_{4,v}^2,c_{4,v}\}<\infty .
 \tag{PLCT11}
\]
These are the finite-depth tree calculations of PLCE10–11 at the new parameter. Explicitly the three-child root-distance recursion is \(a_h=1+3vr a_{h-1}\); its ordered-pair recursion is \(c_h=1+6vr a_{h-1}+3v c_{h-1}+6v^2r^2a_{h-1}^2\). In the same-child term the two descendants retain their mutual distance. The root has four children, yielding the displayed four-child expressions. The strict two gaps prove convergence from the finite-depth recursions, without assuming any squared root-distance moment.

Different core-root abstract forests are independent, so the expectation of \(B_wB_{w'}\), \(w\ne w'\), is \(b_{4,v}^2\), while that of \(C_w\) is \(c_{4,v}\). Their nonnegative ordered core coefficients sum to exactly \(A_0\). Hence
\[
 \mathbb E_{\widehat s}T_{\mathfrak c}\le C_{\beta,*},\qquad
 \mathbb E_s e^{\eta_\beta n}=e^{\gamma_\beta d},\qquad
 \mathbb E_s[e^{\eta_\beta n}T_{\mathfrak c}]
                \le C_{\beta,*}e^{\gamma_\beta d}.
 \tag{PLCT12}
\]
In particular the last integrable function is increasing. No estimate of an individual \(W_0(w,v)\) has entered.

## 5. Uniform exponential moments in the two original conditional laws

For a nonnegative increasing H with finite \(\mathbb E_sH\), the decreasing D in PLCT7 gives
\(\mathbb E_{\pi_{\mathfrak c}}H\le\mathbb E_sH\).
The proof used here is PLCE9's independent-bit association, not FKG for current supports: finite Bernoulli-product increasing/decreasing covariance is nonpositive, and finite-depth prefixes pass by domination from the finite expectation. The denominator \(\mathbb E_sD>0\) is retained through that argument.

Apply this comparison first to \(e^{\eta_\beta n}\), and then to \(e^{\eta_\beta n}T_{\mathfrak c}\). Their integrability was proved before this application in PLCT12. PLCT7 and \(\theta_{\mathfrak c}\ge1\) yield
\[
 \boxed{\begin{split}
 \mathbb E_P[e^{\eta_\beta M}\mid\mathfrak c]
      &\le e^{b_\beta d}
                   &&(P_{\mathfrak c}>0),\\
 \mathbb E_Q[e^{\eta_\beta M}\mid\mathfrak c]
      &\le C_{\beta,*}e^{b_\beta d}
                   &&(Q_{\mathfrak c}>0,\ \mathfrak c\hbox{ finite}).
 \end{split}}
 \tag{PLCT13}
\]
The second line is not inferred from the first by changing a prior: its extra ordered-source factor was separately integrated in PLCT11–12. All original covariance normalizers in PLCT5 cancel only inside their own true conditional core law.

## 6. A real geometric tail, with its count-weighted cost

Let \(\mathsf E_u\) be the event that the marked component is finite, has positive plane contact, and
\[
                         M>A_\beta d+u,\qquad u\ge0 .
\]
This is a test event under the original laws. Infinite-component and zero-contact records are outside this event; they are not discarded from either law or from q. Every record selected by \(\chi_N\) is in the finite domain where d is defined.

At a finite core, Markov's inequality and \(\eta_\beta A_\beta=2b_\beta\) give a probability bound \(e^{-b_\beta d-\eta_\beta u}\) under P, with the additional factor \(C_{\beta,*}\) under Q. For its first count moment, use
\[
 M\le\frac{2}{e\eta_\beta}e^{\eta_\beta M/2},\qquad
 e^{\eta_\beta M/2}1_{\mathsf E_u}
 \le e^{\eta_\beta M}e^{-b_\beta d-\eta_\beta u/2}.
\]
After conditioning and then summing the actual core masses, whose total is at most one,
\[
 \boxed{\begin{split}
 P(\mathsf E_u)&\le e^{-\eta_\beta u},&
 \mathbb E_P[M1_{\mathsf E_u}]
      &\le K_\beta e^{-\eta_\beta u/2},\\
 Q(\mathsf E_u)&\le C_{\beta,*}e^{-\eta_\beta u},&
 \mathbb E_Q[M1_{\mathsf E_u}]
      &\le C_{\beta,*}K_\beta e^{-\eta_\beta u/2},\qquad
 K_\beta=\frac{2}{e\eta_\beta}.
 \end{split}}
 \tag{PLCT14}
\]
Restricting either expectation further by the actual \(\chi_N\) can only decrease it. No lower bound on \(m_N\), no distribution of d, and no post-selection independence were used.

## 7. Pay the entropy of precisely that original numerator tail

Split only the numerator:
\[
 \mu_N^{\mathrm{good},u}(k)=\nu_N(M=k,\mathsf E_u^c),\qquad
 \zeta_N^u(k)=\nu_N(M=k,\mathsf E_u),\qquad
 \mu_N=\mu_N^{\mathrm{good},u}+\zeta_N^u,\quad
 \varepsilon_N^u=\zeta_N^u(1)\le e^{-\eta_\beta u}.
 \tag{PLCT15}
\]
The reference remains the original q, including its mass on \(\mathsf E_u\), on other cores, on infinite records if any, and on every original overflow count.

The adopted [PS12](original-plane-fine-entropy-polynomial-localization.md) every-integer floor is
\[
 q_k\ge V_p^{-1}e^{-c_{\rm ref}k},\qquad
 c_{\rm ref}=12\beta+\log_+(2/\beta^2),\qquad
 K_\Pi\le V_p\le K_\Pi^2.
\]
Thus \(\log(q_B/q_k)\le c_{\rm ref}k+\log V_p\), because \(q_B\le1\). Dropping only the nonpositive numerator Shannon term in the conditional KL, and then using PLCT14, proves
\[
 0\le\mathcal R(\zeta_N^u)
 \le c_{\rm ref}\mathbb E_{\nu_N}[M1_{\mathsf E_u}]
                      +(\log V_p)\varepsilon_N^u
 \le c_{\rm ref}K_\beta e^{-\eta_\beta u/2}
                      +(\log V_p)e^{-\eta_\beta u}.
 \tag{PLCT16}
\]
This retains the count-dependent floor. Replacing it at the outset by its worst \(O(R^2)\) value is unnecessary.

The exact same-reference mixture identity of PS13–14 is
\(\mathcal R(\mu_N)=\mathcal R(\mu_N^{\mathrm{good},u})+
\mathcal R(\zeta_N^u)-\mathcal I\), with
\(0\le\mathcal I\le m_Nh(\varepsilon_N^u/m_N)\le h(\varepsilon_N^u)\).
At zero mass use the continuous zero convention. If \(e^{-\eta_\beta u}\le1/2\), monotonicity of h on \([0,1/2]\) therefore gives
\[
 \mathcal R(\mu_N^{\mathrm{good},u})-h(e^{-\eta_\beta u})
 \le\mathcal R(\mu_N)
 \le\mathcal R(\mu_N^{\mathrm{good},u})
       +c_{\rm ref}K_\beta e^{-\eta_\beta u/2}
       +(\log V_p)e^{-\eta_\beta u}.
 \tag{PLCT17}
\]
This uses the absolute tail mass, not a fictitious bound proportional to the selected mass. It holds for the complete original partition, with no omission at either count endpoint.

## 8. A logarithmic additive threshold and the still unpaid core information

For \(V_p\ge2\), choose
\[
 u_R=\frac4{\eta_\beta}\log V_p,\qquad
 \mathsf G_R=\{\,\omega\hbox{ finite, positive contact}:
                      M\le A_\beta d+u_R\,\},\qquad
 \widehat\mu_N(k)=\nu_N(M=k,\mathsf G_R).
\]
In PLCT17 the tail mass is at most \(V_p^{-4}\), and the first-moment cost is at most \(K_\beta V_p^{-2}\). The elementary bound \(h(x)\le x\log(1/x)+x\) gives
\[
 \boxed{\quad
 |\mathcal R(\mu_N)-\mathcal R(\widehat\mu_N)|
     \le c_{\rm ref}K_\beta V_p^{-2}
                      +(5\log V_p+1)V_p^{-4}
     \le C_\beta'V_p^{-2}.
 \quad}
 \tag{PLCT18}
\]
The bound is uniform in N. Since \(V_p\ge|\Pi|\), it tends to zero along the original growing patches at fixed L. This pays a new geometric restriction in the original law, beyond the old integer cap and spatial cutoff.

At the stipulated \(N_R\asymp R^4\), PS8 and PLCT18 give
\[
 \left|\mathcal R(\mu_{\rm dense})-\mathcal R(\widehat\mu_{N_R})\right|
                  \le C_L/R+C_\beta'V_p^{-2}.
 \tag{PLCT19}
\]
All selected weights remain unnormalized. In particular the fine-count target can be tested on \(\mathsf G_R\), where \(d\ge(M-u_R)/A_\beta\), without losing any uncontrolled entropy allowance.

For precision about the surviving information, define \(\widehat{\mathscr C}_N,\widehat{\mathscr H}_N\) exactly as PLCE20, using numerator \(\chi_N1_{\mathsf G_R}P\) and the unchanged joint core/count pushforwards of Q. The proof of PLCE16–23 applies to any record selection, including this one. Hence, writing \(\widehat m_N=\widehat\mu_N(1)\),
\[
 \widehat{\mathscr C}_N-\widehat{\mathscr H}_N
 \le\mathcal R(\widehat\mu_N)
 \le\widehat{\mathscr C}_N-\widehat{\mathscr H}_N
             +\widehat m_N\log(C_\beta/\widehat m_N).
 \tag{PLCT20}
\]
Here \(C_\beta\) is PLCE's original s-parameter constant, distinct from \(C_{\beta,*}\) in PLCT11. No estimate of either signed difference is claimed. Subject to the same explicitly stated frozen PLCE dependency, on the stipulated branch \(J_R\to\infty\), at each fixed L,
\[
 \mathcal R(\mu_{\rm dense})=o(J_R)
 \quad\Longleftrightarrow\quad
 \widehat{\mathscr C}_{N_R}-\widehat{\mathscr H}_{N_R}=o(J_R).
 \tag{PLCT21}
\]
This is a quantitative restriction of the remaining original-model obligation, not its solution.

## 9. Macroscopic implication and exact limit order

For any \(\epsilon>0\), a finite positive-contact record with
\(a_RM\ge\epsilon\) and \(a_Rd\le\epsilon/(2A_\beta)\) satisfies
\(M-A_\beta d\ge\epsilon/(2a_R)\). Consequently
\[
 \begin{split}
 P(\omega\hbox{ finite},\ a_RM\ge\epsilon,\
                         a_Rd\le\epsilon/(2A_\beta))
       &\le e^{-\eta_\beta\epsilon/(2a_R)},\\
 Q(\omega\hbox{ finite},\ a_RM\ge\epsilon,\
                         a_Rd\le\epsilon/(2A_\beta))
       &\le C_{\beta,*}e^{-\eta_\beta\epsilon/(2a_R)} .
 \end{split}
 \tag{PLCT22}
\]
For the weak inequalities in this display, apply PLCT14 at every smaller u and pass upwards, or apply its Markov proof directly with a non-strict threshold. This is an actual source-weighted geometric estimate. It does not assert positive mass of a macroscopic-count sector, finiteness of every unselected component, or a new relation between \(J_R\) and \(a_R\).

The current atom identities and their exterior weights are first taken in genuine finite H at fixed R,L,N. At each finite core the whole decoration fiber and all its collars are finite; the original PLF passage gives its limiting kernel before any changing-scale choice. All auxiliary moments are just countable sums over abstract finite forests; their use does not exchange an unbounded current observable with a weak current limit. PLCT13 is then used directly in the constructed original state. Summing the masses of finite cores contributing to the test event is a nonnegative countable sum; all other Q mass remains in the reference and is never renormalized away.

Entropy is computed directly on the original finite count alphabet after that passage. Only then choose \(u_R,N_R\), take the original selected R limit at fixed L, and take L last. No new all-real-radius assertion, change of observation patch, uniform outer-volume threshold in R, or entropy limit through a fresh finite-box model is asserted.

## 10. New payment, bounded comparison and remaining boundary

PLCE paid the full conditional record entropy inside a core through the first ordered-source-distance moment. It did not provide an exponential moment of the total removed count or a quantitative cutoff comparing d with M. PLCT10–18 supply those new steps: an exact auxiliary parameter tilt, its source-weighted integrability, actual P/Q geometric tails, and a vanishing same-q entropy allowance. The old PS reference floor and mixture identity are used with their original attribution.

The frozen PLCE proof is an explicit pending dependency, not a new independent vote or a silently accepted theorem. PLF, PS and IP have their separate complete reviews in the source ledger. None of those reviews is inherited as a review of this manuscript.

The fully read [fixed-count source-product obstruction](fixed-count-source-comparison-audit.md) concerns an attempted graph-uniform product closure and its missing conditional covariance. This proof uses no such closure or sign: it bounds an actual decoration expectation before summing the original core masses. That old finite-tree example is not being promoted to an original critical-law counterexample.

Protected plane vertices incident to outside-plane edges, surviving cycles and multiply anchored paths remain in the core. A record may have d=M, in which case this theorem supplies no smallness. It gives no lower bound on fine-count KL and no control of the distribution of the remaining core source ratio \(A_{uv}(F_0)/A_p(F_0)\) inside count bins. In particular it does not justify independent conditional geometry, replace a count average by a pointwise source bound, or bound the signed difference in PLCT21.

All new mathematics was derived by hand. No numerical enumeration, simulation, CAS, mathematical script or received helper was run. The companion ledger distinguishes fresh full reads, fresh partial reads and identical-byte personal full readings reused from prior frozen work. PLCE, PLF, QEC, all other frozen objects, canonical unit files, peer files, AGENTS2 and Forum were not modified; no unhanded-off review or colleague draft was opened.
