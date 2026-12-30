# The prediction part of current augmentation retains collective loop cost

Ising 3.3.2. Research branch capacity_boundary_research, 2026-10-08 UTC. **Frozen author draft for a separate nonauthor review; no such review has yet occurred.** This is a new continuation from actual fetched sources, not a recovery of an earlier branch's unsaved work. The parent posed the original-Q boundary-budget question and requested the finite/critical distinction. The new K_10 calculation and Curie–Weiss conditional-field argument are this branch's. During reconstruction the root supplied the shorter strict quartic-cumulant proof now used in Section 3.3; root is a mathematical coauthor of that step, and cannot be counted as an independent nonauthor reviewer of this manuscript. The canonical links the [complete nonauthor review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-prediction-boundary-collective-loop-cost.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The old complete-graph examples for augmented collision also obstruct a smaller proposed cost: the mean excess of genuine spin prediction over free vertex deletion. Two new calculations establish this precisely. On the old ten-vertex fixture with tanh J=1/10, the excess is strictly greater than (1/10) times the physical fourth deficit. On the old critical Curie–Weiss family J=1/n, the normalized excess has a positive lower limit although every individual coupling tends to zero. The second statement is proved from an actual conditional-spin variance window, not inferred from the old augmented-collision remainder.

Neither result disproves a graph-uniform fixed bound b<=C delta. Neither is a counterexample to such a bound for the prescribed critical nearest-neighbor cubic model. The original non-Gaussian conformal-limit problem remains open. The finite boundary identity, current hit/prediction identity, source-cluster law, forest comparison, and old collective-loop fixtures retain their original attribution.

## 1. The two distinct positive remainders

Let H be a finite, zero-field, free Ising ferromagnet with finite nonnegative pair couplings. Let f>=0 be nonzero, X=sum_i f_i sigma_i, V=E X^2, and
\[
 \delta=\frac{3V^2-E X^4}{2V^2}.
 \tag{PB1}
\]
Use the ORIGINAL Q_f: choose ordered marks a,b with probability f_a f_b G(a,b)/V, sample an ab-sourced integer current and an independent vacuum current, and retain their complete positive-union component C containing the marked root. Repeated marks cancel only in parity, not as physical roots. No conditioning on distinct marks is made.

For a deterministic vertex set C, write D=H\setminus C and define
\[
 L_f(C)=V-V_D(f),\qquad
 P_f(C)=\operatorname{Var}_{\mu}\big(E_{\mu}[X\mid\sigma_C]\big),
\]
\[
 B_f(C)=V_D(f)-E_{\mu}\operatorname{Var}_{\mu}(X\mid\sigma_C).
 \tag{PB2}
\]
Here V_D(f) is the free induced-graph variance with the same restricted f and inherited couplings. Compute each deterministic-set spin quantity under the original mu; only afterwards average in the separately sampled Q_f. The current record is not additional information in the spin experiment.

If sigma_C=eta, the actual conditional field on D is h_i^eta=sum_{j in C}J_ij eta_j. Ding–Song–Sun Corollary 1.3 bounds each conditional truncated covariance by the zero-field covariance on D for every such signed field. Contracting with the nonnegative f and using total variance gives the old BP mechanism in its exact form:
\[
 B_f(C)\ge0,\qquad P_f(C)=L_f(C)+B_f(C),\qquad
 0\le L_f(C)\le P_f(C)\le V.
 \tag{PB3}
\]
It is not a positive-semidefinite assertion about the deleted covariance difference. In particular the signed conditional field has not been replaced by a fresh free prior.

Let C' be an independent original-Q_f sample. The old HP identity says P_f(C)=H_f(C)-S_f(C), with S_f(C)>=0 and
H_f(C)/V=Q_f(C'\cap C is nonempty). Its S is the nonnegative contraction of exact boundary partition-ratio variances. Define
\[
 \Pi=E_Q P_f(C)/V,\quad b=E_Q B_f(C)/V,\quad
 s=E_Q S_f(C)/V,\quad
 \Theta=Q_f^{\otimes2}(C\cap C'\ne\varnothing).
\]
The old original deletion identity E_Q L_f(C)/V=delta therefore gives
\[
 \boxed{\delta\le\Pi\le\Theta,\qquad
 \Pi=\delta+b,\qquad \Theta-\delta=b+s.}
 \tag{PB4}
\]
Thus a capacity lower bound for genuine P needs a bound on b, which is weaker than paying all of Theta-delta. The following calculations show that this reduction does not remove every collective-loop obstruction.

For orientation, on a forest every connected observed set attaches to each remaining component through at most one observed vertex. The HP partition ratios are invariant under that component's boundary sign, so S_f(C)=0 for connected C; actual Q components are connected. Combining with the already published common-source forest theorem gives b=Theta-delta<=t_max delta. This is a consequence of the credited old results, not a new forest theorem. The existing common-source cycle-cover theorem gives Theta<=4 delta on its stated single-cycle/attachment class and hence b<=3 delta there. The general interacting-cycle problem is still distinct.

## 2. Exact projection on the old K_10 fixture

The collective-loop note already uses the complete graph on ten vertices, tanh J=1/10, and f_i=1 on every vertex to disprove the forest coefficient for Theta. We keep exactly this graph, source, current law and all induced couplings, and compute the genuine P instead.

Here is a complete finite rational construction. For a complete induced graph on m vertices, keep t=p/q fixed, let e_m=m(m-1)/2 and
\[
 r_m(j)=(q+p)^{e_m-j(m-j)}(q-p)^{j(m-j)},\qquad
 Z_m=\sum_{j=0}^m {m\choose j}r_m(j).
\]
Put
\[
 W_m=\frac{Z_m^2}{4^m(q^2-p^2)^{e_m}},\qquad
 V_m=\frac{\sum_j{m\choose j}r_m(j)(2j-m)^2}{Z_m},
\]
with W_0=1,V_0=0. These are the squared normalized vacuum-current partition and the actual induced spin variance. The credited connected-component recurrence is
\[
 A_m=W_mV_m-\sum_{j=1}^{m-1}{m\choose j}A_jW_{m-j},
 \qquad
 q_k=Q(|C|=k)={n\choose k}\frac{A_kW_{n-k}}{W_nV_n}.
 \tag{PB5}
\]
Its current factorization proves A_m>=0 and sum_k q_k=1; all integer multiplicities have been summed. In particular A_1=1 retains repeated endpoints.

For a fixed observed set of k vertices, exchangeability makes its conditional prediction depend only on its j observed plus spins. Write m=n-k and
\[
 U_{k,j}=\sum_{\ell=0}^{m}{m\choose\ell}r_n(j+\ell),\qquad
 T_{k,j}=\sum_{\ell=0}^{m}{m\choose\ell}r_n(j+\ell)
                [2(j+\ell)-n].
\]
Every specified observed configuration with j plus spins has probability U_{k,j}/Z_n and conditional mean T_{k,j}/U_{k,j}. Consequently
\[
 \boxed{P_k=\frac1{Z_n}\sum_{j=0}^k{k\choose j}
               \frac{T_{k,j}^2}{U_{k,j}},\qquad
 \Pi=\frac1{V_n}\sum_{k=1}^n q_kP_k.}
 \tag{PB6}
\]
This uses the actual original conditional spin law, including its boundary field. It is not the variance in the free m-vertex graph.

The fourth moment is the analogous spin sum with (2j-n)^4. Applying PB5–PB6 at n=10,p=1,q=10 and reducing every arithmetic operation in rational integers proves
\[
 \boxed{\frac{13}{1000}
       < b-\frac{\delta}{10}
       <\frac{14}{1000}.}
 \tag{PB7}
\]
Thus b<=t_max delta already fails for this old common-source fixture. The separate exact checks give sum q_k=1, E_Q L/V-delta=0, all q_k>=0, and b,s>0. The complete rational values, executable derivation and execution identity are included in the accompanying frozen bundle.

For readability only, the values are approximately delta=.5821598982, Pi=.6533883889, Theta=.6557205330, b=.0712284907, s=.0023321441. These displays are not the sign certificate. In this fixture delta>1/2, so b<=1-delta<=delta follows from Pi<=1 anyway; PB7 cannot possibly refute factor two for Pi.

## 3. Critical Curie–Weiss prediction keeps a positive normalized cost

For each n use the complete graph with coupling J_n=1/n on every edge, zero field, and f_i=1 on every vertex. After any vertex deletion the inherited coupling is still 1/n. Write V_n=E M_n^2, chi_n=V_n/n, and b_n for PB4. Then
\[
 \boxed{\liminf_{n\to\infty} b_n>0,\qquad
        t_{\max,n}=\tanh(1/n)\longrightarrow0.}
 \tag{PB8}
\]
This concerns the critical homogeneous family, not a fixed subcritical beta/n regime.

### 3.1 The original current size window is an old input

Let
\[
 F_x(h)=\int_{\mathbb R}
        \exp(-y^4/12-xy^2/2+hy)\,dy,\qquad
 v_x(h)=\partial_h^2\log F_x(h),\qquad v_0=v_0(0)>0.
 \tag{PB9}
\]
The old collective-loop proof reconstructs the critical quartic spin limit, V_n/n^{3/2}->v_0, directly by the Gaussian integral. Its first/two-visit identities for the ORIGINAL complete Q_n component give
\[
 E_Q|C|=\chi_n,\qquad E_Q|C|^2\le2\chi_n^2,
\]
hence
\[
 Q_n\{\chi_n/2\le|C|\le8\chi_n\}\ge3/32.
 \tag{PB10}
\]
For all large n this interval is contained in [a sqrt n,A sqrt n], where a=v_0/4>0 and A=16v_0<infinity. No current-cluster size limit law is used.

### 3.2 Uniform induced conditional-variance asymptotics

Let \(\mathsf V_{m,n}(g)\) be the variance of M_m in the m-vertex complete graph with coupling 1/n and a uniform site field g. Given an observed C of size k and M_C=s, the actual conditional remaining law has m=n-k and field g=s/n. Therefore, by symmetry,
\[
 B_n(k)=\mathsf V_{n-k,n}(0)
        -E_{\mu_n}\mathsf V_{n-k,n}(M_C/n).
 \tag{PB11}
\]
DSS gives a nonnegative integrand in PB11 for every actual s.

For x=k/sqrt n in any fixed compact interval [a,A] and h in a fixed bounded interval,
\[
 n^{-3/2}\mathsf V_{n-k,n}(h n^{-3/4})
       \longrightarrow v_x(h)
 \quad\hbox{uniformly in these parameters.}
 \tag{PB12}
\]
Here is the full uniformity argument. The normalized induced partition has the exact representation
\[
 Z_{m,n}(g)=e^{-m/(2n)}\sqrt{\frac n{2\pi}}
       \int e^{-nu^2/2}\cosh(u+g)^m\,du.
\]
Shift z=u+g and put y=n^{1/4}z. For g=h n^{-3/4}, apart from an h-independent positive factor it becomes
\[
 e^{-h^2/(2\sqrt n)} I_{n,k}(h),\qquad
 I_{n,k}(h)=\int e^{A_{n,k}(y)+hy}\,dy,
\]
\[
 A_{n,k}(y)=-\sqrt n\,y^2/2+(n-k)\log\cosh(n^{-1/4}y).
\]
For bounded y, uniformly in k/sqrt n in [a,A],
\(A_{n,k}(y)=-xy^2/2-y^4/12+o(1)\).
The elementary inequality
\(u^2/2-\log\cosh u\ge c\min(u^4,u^2)\)
holds for all real u, by its Taylor expansion, positivity away from zero, and its quadratic growth at infinity. As k>=0,
\[
 A_{n,k}(y)
 =-n[u^2/2-\log\cosh u]-k\log\cosh u
 \le-c\min(y^4,y^2),\qquad u=n^{-1/4}y.
\]
After multiplication by e^{H|y|}, this supplies an integrable majorant with every polynomial weight, for |h|<=H. Uniform convergence on compact y sets and a common tail bound therefore give uniform convergence of I and all its fixed-order h derivatives. Its limiting denominator is bounded away from zero on compact (x,h) sets. Finally the EXACT variance relation is
\[
 n^{-3/2}\mathsf V_{n-k,n}(h n^{-3/4})
       =\partial_h^2\log I_{n,k}(h)-n^{-1/2}.
\]
The last term comes from the displayed Gaussian prefactor and tends to zero. This proves PB12 without retuning an induced coupling or omitting a field-dependent normalization.

### 3.3 A strictly positive variance drop on a common field interval

At h=0, let Y,Z be independent with density F_x(0)^{-1}exp(-y^4/12-xy^2/2). Their common centered fourth cumulant is strictly negative:
\[
 \kappa_{4,x}=E Y^4-3(E Y^2)^2<0.
 \tag{PB13}
\]
Here is the root-supplied short proof, independently reconstructed by the branch. More generally let the centered density be proportional to exp(-alpha y^4-beta y^2), with alpha>0 and any finite real beta, and put m_j=E Y^j. The boundary terms in the integrals of (y exp(-alpha y^4-beta y^2))' and (y^3 exp(-alpha y^4-beta y^2))' vanish at both ends because the quartic term dominates. Integration by parts gives
\[
 1=4\alpha m_4+2\beta m_2,\qquad
 3m_2=4\alpha m_6+2\beta m_4.
\]
Strict Cauchy–Schwarz applied to Y and Y^3 gives m_4^2<m_2m_6: equality would force Y^2 to be constant where Y is nonzero, impossible for the full positive continuous density. Multiplying by 4 alpha>0 and using both identities yields
\[
 m_4-2\beta m_2m_4<3m_2^2-2\beta m_2m_4,
\]
hence m_4<3m_2^2. Taking alpha=1/12 and beta=x/2 proves PB13. No sign assumption on beta, no external fourth-cumulant theorem and no full-field monotonicity are needed for this strict step.

The quartic integrals and their derivatives are continuous in x on [a,A]. Thus sup_x kappa_{4,x}<0 there. Spin-flip symmetry and uniform analytic differentiation give
\(v_x(h)=v_x(0)+\kappa_{4,x}h^2/2+O(h^4)\),
uniformly in x. Choose h_0>0 small enough. There is d>0 such that
\[
 \inf_{\substack{x\in[a,A]\\ h\in[h_0,2h_0]}}
       [v_x(0)-v_x(h)]\ge2d.
 \tag{PB14}
\]
By PB12, for every sufficiently large n, all k in the size window, and h in that field interval,
\[
 \mathsf V_{n-k,n}(0)
 -\mathsf V_{n-k,n}(h n^{-3/4})\ge d\,n^{3/2}.
 \tag{PB15}
\]

### 3.4 The actual observed-spin field visits this interval

There is p_*>0 such that, uniformly for a sqrt n<=k<=A sqrt n,
\[
 P_{\mu_n}\{h_0\le M_C/n^{1/4}\le2h_0\}\ge p_*
 \quad\hbox{for all sufficiently large n.}
 \tag{PB16}
\]
A short direct proof avoids assuming a limiting law for the conditional prediction.

The ORIGINAL full Curie–Weiss spin measure has a latent variable U_n with density proportional to
\(e^{-nu^2/2}\cosh(u)^n\); given U_n, the spins are independent with plus probability
\(p_n=(1+\tanh U_n)/2\).
This is the same exact Gaussian integral. Its rescaling Y_n=n^{1/4}U_n converges to the h=0,x=0 quartic density, by the majorant already proved. Consequently P(|Y_n|<=1) is bounded below by a fixed positive constant.

Conditional on any |Y_n|<=1, the number J of plus spins in C is Binomial(k,p_n), with
\(|p_n-1/2|\le n^{-1/4}/2\).
For every integer j satisfying
\[
 h_0 n^{1/4}\le2j-k\le2h_0n^{1/4},
\]
one has \(|j-kp_n|\le C\sqrt{k}\), with C depending only on a,A,h_0. For large n, both j/k and p_n lie in [1/4,3/4]. The elementary two-sided Stirling bounds imply
\[
 {k\choose j}p_n^j(1-p_n)^{k-j}
 \ge \frac{c_1}{\sqrt{k}}
      \exp[-kD(j/k\Vert p_n)].
\]
Here D(q||p)=q log(q/p)+(1-q)log((1-q)/(1-p)).
On [1/4,3/4] its second derivative in q is 1/[q(1-q)], bounded above; D(p||p)=0 and its first derivative vanishes there. Thus
\(kD(j/k\Vert p_n)\le C_1\).
All constants are uniform over the displayed conditioning and k window. There are at least c_2 n^{1/4} admissible integers j for all sufficiently large n, whereas sqrt k<=sqrt A n^{1/4}. Summing their probabilities gives a fixed positive conditional lower bound. Multiplying by the lower bound for P(|Y_n|<=1) proves PB16. This uses no unproved boundary-field independence: the conditional independence is exactly that of the original latent-variable representation.

### 3.5 Average with both original laws

On the PB16 event, the actual conditional field equals
\(M_C/n=(M_C/n^{1/4})n^{-3/4}\).
PB15 therefore gives a drop at least d n^{3/2}. Outside this event the integrand of PB11 is still nonnegative by DSS. Hence
\[
 B_n(k)\ge d p_* n^{3/2}
\]
uniformly on the current size window. Since V_n/n^{3/2}->v_0 and PB10 is under the actual Q_n,
\[
 b_n=\frac{E_{Q_n}B_n(|C|)}{V_n}
 \ge \frac{3}{32}\frac{d p_*}{2v_0}>0
\]
for all sufficiently large n. This proves PB8.

Because 0<=delta_n<=1, PB8 rules out every general-graph budget
\(b\le\varepsilon(t_{\max})\delta\)
with epsilon(t)->0 as t->0. No assertion about a fixed nonzero coefficient C is made. This conclusion remains compatible with fixed-factor augmentation bounds; no upper factor is proved here.

As an optional exact scope check, take m independent identical copies of one such n-vertex model with the same unit source on every vertex. The unchanged source law chooses a component with probability 1/m, and ordinary spin independence gives delta_{n,m}=delta_n/m, Pi_{n,m}=Pi_n/m and b_{n,m}=b_n/m. Thus dilution can also make delta tend to zero while preserving b/delta. This is a disconnected auxiliary family, not a critical cubic Gaussian source. It supplies no extra critical conclusion.

## 4. Relation to the actual capacity route and the new response-height source

The Riesz-capacity result RC, following the earlier occupied-energy result OE on the original SQ list, gives a positive-probability lower bound of order 1/log(2+R) for the original Ising prediction capacity of C intersected with its source-scale box. Linear Rayleigh capacity is bounded by the genuine P_f(C)/V. The comparison uses the existing fixed-scale complete-record and full-summable-source passage, as reconstructed in NP Section 7; it does not take an uncontrolled infinite subset sum of the finite recurrence. Therefore that route still needs a bound on b_R (or another genuine original non-Gaussian witness). Even a hypothetical b_R<=C delta_R, combined only with the current endpoint capacity budget, yields a logarithmic lower bound for delta_R, not a positive limiting Binder floor. The transfer and the endpoint loss are separate remaining obligations.

The fresh 3.3.3 RHC main, independent review and source audit were all read before this draft was frozen. They concern a different positive quantity: a cumulative extinction-response clock built from actual remaining-source ratios z_k. Those ratios are not variances under a positive conditional spin law. RHC proves a sufficient clock-weighted height criterion and a fixed-coupling induced-cycle failure of response UI, even with uniformly bounded initial z and exponentially localized complete current components.

Our deterministic P_f(C)/V and B_f(C)/V are already bounded by one. They are not RHC's absolute loss a_k, its completed clock A, its subclock B, or its clock-weighted high-height cost. RHC therefore neither proves nor disproves the averaged PB4 budget by itself. Its remaining height-to-retained-witness interface cannot be replaced by PB4 without a new law-preserving comparison. Conversely the present Curie–Weiss conditional-spin window is not a control of its residual-source denominators.

For the specified cubic model, no graph-uniform b<=C delta theorem, counterexample, or critical b_R upper estimate has been obtained in this branch. The complete component has never been substituted for the one-color native odd component. No arbitrary signed-field prior has been reset to free, no deleted difference has been declared positive semidefinite, and no bound for a growing complete-graph family has been treated as a bound for the fixed-degree critical lattice.

## 5. Source and execution boundary

The accompanying source table gives actual blob identities, lengths, paths and fresh reading scope. The principal sources are:

- BP: defect unit's complete boundary-prediction/deletion proof, actual blob 3d52606c262605ae02f8231c91e97343752262e5, and its canonical main 4145406234a6ab091be4c726891e9908efbbe1a4. Both completely read. Their primary DSS covariance statement was checked directly in the official arXiv:2107.09243v3 HTML, Theorem 1.1/Corollary 1.3; the complete external proof was not freshly read here.
- HP: predecessor current-hit-prediction.md, actual 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da, completely read, including its signed-field identity and exact positive remainder. NP: own native-prediction-hit-kernel.md, actual fe778f350455c9d04d3357d7e81571d00ab7e121, completely read; Section 7 supplies the credited fixed-scale current/source passage.
- SCC and SACT: the original complete-source deletion/collision identities and connected-component recurrence; actual c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a and edbc0fe9b40466c788cbda2c66021c358ae8aa7a, both completely read.
- CLC: collective-loop-compensation.md, actual e4529762d9eac1dac49bb878e9d93a4586090119, completely read. It already owns the K_10 and critical Curie–Weiss fixtures, the quartic fluctuation calculation, original current size window and the positive Theta-delta result. PB6–PB8 concern the newly computed spin-prediction part of that old correction.
- Cycle-cover source 25339e57b238d1e1ef2ff6493a2deababddfb26c and unit-2 cyclic-augmentation source a598280c5119f379e211bc7fbc05d1ff354c64ee were completely read; their single-cycle and one-leaf-layer results are credited comparisons, not new theorems here.
- RC, its review, OE and its review were completely read at their exact actual blobs. No linked ancestor is thereby relabeled as a fresh full reading.
- Fresh RHC main 5ec7d83fb4d4006a296903558e04a773675be2ee (327 LF), review fe5f6eef5556cb3f785cdc3652f7f54f705768d4 (338 LF), and audit 0319203207de890853ec42bf612a15dfc6425a76 (98 LF) were all completely read by 19:00:31 UTC. Their displayed batch-86 banners and preserved batch-85 history are kept distinct. The frozen pre-banner manuscripts, linked metadata and their sixteen ancestors were not newly fetched through this reading.

The exact K_10 checker in the bundle was executed at 2026-10-08 18:59:04 UTC, with source/output hashes recorded there. It uses BigInt rational arithmetic, the old exact current recurrence and a separate conditional-spin sum. It does not truncate current counts. The new Curie–Weiss theorem is analytical; no asymptotic numerical extrapolation or simulation was used to establish it.

Earlier in this same branch, a 120-case seven-vertex floating screen and a separate full-subset floating K_10 diagnosis were actually run. The screen found no factor-two violation; that nonfinding is not a premise or absence proof. The K_10 float prompted the exact rational calculation and is not its certificate. No repository path, tree, commit, ref, peer file or Forum action has been performed by this branch. Before a narrowly authorized persistence step, the new draft, checker and ledger exist only as exact in-memory strings. Source/computation identity checks do not constitute an independent mathematical review. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as fce8361e9aa9ade2dd1ec7e0a6f83d7519c001df and fully read back at 2026-10-08 19:08:20 UTC. Its separately actual complete raw-review prefix is 08b0fa4b3d36f0a21aaa5318aa998859cb9eba0e, 31350 B /231 literal LF, SHA-256 987733bcee3b442703ddac52d6a2815b57f06ebfb7b66dfcc5f94949d4b0aefd, read back at 2026-10-08 19:24:23 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
