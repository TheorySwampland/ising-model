# Tip-priority likelihood crossing and the retained core information budget

Publication navigation: [batch report](../../../../../output/continuation-retained-query-information-2026-10-09.md) · [complete nonauthor review](review-tip-priority-retained-crossing-information.md) · [exact frozen originals](../../../../retained-query-information-intake/frozen-manuscripts.json). Historical author-stage statements below retain their original freeze scope.

Ising 3.3.3. Author: native_query_intake. Complete new author candidate, 2026-10-09 UTC. The coordinating root requested the policy-specific transfer and source checks; no substantive proof from the root's separate affinity-to-KL candidate is used here. This manuscript requires a complete nonauthor review before adoption. Its source intake is not a review of this new theorem.

This note constructs the P31 crossing observation on the actual first-color-priority TIP current experiment. It proves the retained response mass, initial-mark control, conditional-history information, and the exact probability-normalized deletion/core/branch/tail allocation. In particular the paid terms have the factor 1/c required by TIP's probability Q1. It does not identify TIP with the old NS/MC record law. The time-integrated core and jointly long-and-extreme tail remain without a useful uniform upper bound.

## 1. Actual experiment and the result's scope

Use the zero-field critical free nearest-neighbor Ising state on the original cubic lattice, with t=tanh(beta_c) in (0,1). At each fixed real R>=1 retain the full original source
\[
 w_R(x)=\exp(-|x|_2^2/(2R^2)),\quad X_w=\sum_xw_x\sigma_x,\quad
 V=E X_w^2,\quad
 \delta=\frac{3V^2-E X_w^4}{2V^2},\quad c=3-2\delta.
 \tag{TPC1}
\]
All marks are ordered physical occurrences, including coincidences; only current boundaries and spin products use symmetric difference. V>0 and 1<=c<=3. For a fixed nonzero source, the coefficientwise Lebowitz sign and the all-equal contribution give delta>=sum_x w_x^4/V^2>0. Small deficit means a sequence of these actual quantities tending to zero.

Write G0(x,y) for the original covariance and
\[
 \vartheta(a,b)=\frac{w_aw_bG_0(a,b)}V,\qquad
 P_0=\vartheta_{ab}\otimes\vartheta_{xy}.
 \tag{TPC2}
\]
The symbol pi below denotes the TIP policy, never an endpoint prior. TIP's original generating-pair/current probability mu_pi samples (a,b) from vartheta and two independent genuine integer currents with boundaries (ab,empty). Its nominal sources begin at (ab,empty). At every active prefix it chooses the first nominal first-color charge if one exists, otherwise the first second-color charge, and then the first unread incident edge in the fixed ambient orders. It reveals both parities, deletes the edge, updates the two nominal boundaries, and normally stops at tau_pi when both are empty. The parity-conditioned integer multiplicity kernels are unchanged.

TIP proves that the first nominal source is always empty or a pair. When it is a pair, the queried edge meets a pair endpoint. Its original remainder at normal completion is genuinely two vacuum currents on the common edge-deleted graph. Let H_k denote that graph. All its vertices remain; this is not the vertex complement of a complete current cluster. Define the actual ordinary loss
\[
 l_\pi=E_{\mu_\pi}\left[1-\frac{V_{H_{\tau_\pi}}(w)}V\right],
 \qquad 0\le l_\pi\le\delta.
 \tag{TPC3}
\]
The inequality is TIP's actual complete-component comparison, not an assertion about a single sourced current plus FK complement.

P_pi is mu_pi with an independent target pair vartheta_xy. Q1_pi samples the four marks with probability w_aw_bw_xw_y G0(ab triangle xy)/(cV^2), and independent actual currents with boundaries (ab triangle xy,empty). Q2_pi keeps P0 as its initial marks and has actual boundaries (ab,xy). Each shifted experiment uses the same original nominal initialization and TIP edge choices; the actual shifted sources do not drive the policy.

The common observation T first tests nominal normal completion. Otherwise it determines the next TIP edge and stops before its answer if deleting that edge disconnects x,y; it answers only when neither test stops it. E denotes the separating type. TIP's actual full critical construction supplies almost surely finite T under all three probabilities and the terminal densities
\[
 \frac{dQ1_\pi^{\,T}}{dP_\pi^{\,T}}
       =\frac{R_T}{c},\qquad
 \frac{dQ2_\pi^{\,T}}{dP_\pi^{\,T}}
       =\frac{r_{2,T}}{G_0(x,y)},\qquad
 R_k=\frac{r_{1,k}}{G_0(x,y)},\quad
 r_{j,k}=\frac{g_{H_k}(S_{j,k}\triangle xy)}{g_{H_k}(S_{j,k})}.
 \tag{TPC4}
\]
Here and below the density process is padded at T. These are proper terminal densities of the specified probabilities. In particular R_{k wedge T}=E_P[R_T|F_{k wedge T}] is uniformly integrable and has total expectation c.

Set
\[
 N_\pi=cQ1_\pi,\quad
 \xi(U)=R_0=\frac{G_0(ab\triangle xy)}{G_0(a,b)G_0(x,y)},\quad
 d\Gamma=\xi\,dP_0,\quad \Gamma(1)=c,
 \tag{TPC5}
\]
where U=(a,b,x,y). The conditional probability likelihood at fixed U is R_k/xi(U). R itself is the density of the finite measure N_pi on the full four-mark mixture; it is neither a probability nor a mean-one conditional likelihood with unchanged marks.

At normal completion the two source ratios equal G_{H_tau_pi}(x,y). Thus TIP proves
\[
 N_\pi|_{E^c}=zP_\pi,\quad
 z=\mathbf1_{E^c}\frac{G_{H_{\tau_\pi}}(x,y)}{G_0(x,y)}\in[0,1],
 \quad
 N_\pi(E)=m_\pi=c-1+l_\pi=2-2\delta+l_\pi,
 \quad Q2_\pi(E)=l_\pi.
 \tag{TPC6}
\]
Writing d_pi=P_pi(E), one also has d_pi<=l_pi. The original complete path gives the exact nonnegative target cancellation and telescope
\[
 \kappa_k=\frac{G_{H_k}(x,y)}{G_0(x,y)},\quad
 E_{P_\pi}(1-\kappa_{\tau_\pi})=l_\pi,\qquad
 E_{\mu_\pi}\sum_{k<\tau_\pi}\sum_{x,y}w_xw_y
       [G_{H_k}(x,y)-G_{H_{k+1}}(x,y)]=Vl_\pi.
 \tag{TPC7}
\]
Kappa begins at one and decreases; after tau_pi it is padded constantly. TPC3--7 are adopted from the completely read and checked actual TIP source, with its proofs and exact critical scope, not from its review verdict alone.

For uniform entropy bounds use exactly the original H family: one constant A_H works for every R in the family in
\[
 G_0(0,z)\le
 \begin{cases}
 A_H\lambda_R R^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
 A_H\lambda_R R^{-3},&|z|_\infty>R,
 \end{cases}
 \quad F_x=\sum_yw_yG_0(x,y),\quad\lambda_R=F_0.
 \tag{TPC8}
\]
The existing own SQ list meets this exact envelope. Indeed its R=floor(n/16), h=G0(0,ne1), record bound q(r)<=C_rec h[(n+1)/(r+1)]^(3/2) for r<=n, and lambda_R comparable to hR^3 imply the first line through upper MMS. For |z|_infinity>R, upper MMS and axial monotonicity give G0(0,z)<=q(R)<=C h, proving the second. These are the existing SQ normalizers and list, with no new scale intersection. An all-real delta_R->0 hypothesis therefore also tends to zero along this list. Collapse on an unrelated sequence alone does not imply simultaneous H regularity.

The main conclusion below holds along any such fixed H family with delta_R->0. At every fixed scale all probability and mass statements require only the actual TIP premises, not H. The full original Gaussian remains unchanged throughout.

## 2. Policy-independent control of the initial four-mark density

Here is a direct proof from the actually read IM/PR/SL initial-prior estimates, so that no old-policy success law is used to justify a new TIP initial bound. Let
\[
 \rho(x)=w_xF_x/V,\quad \nu_2=\rho^{\otimes2},\quad
 \nu_4=\rho^{\otimes4},\quad
 t_{ab}=\frac{F_aF_b}{VG_0(a,b)}=\frac{d\nu_2}{d\vartheta}(a,b),
 \quad T_0=t_{ab}t_{xy}.
 \tag{TPC9}
\]
The letter t without subscripts remains tanh(beta_c); t_ab is a different initial density. All these atoms are positive by the original finite-path GKS bound. IM gives uniform E_vartheta t_ab^s for every fixed finite s>=1 on TPC8; PR gives uniform E_nu2 t_ab^(-q) for 1<=q<2.

The initial measure Gamma is the original four-source measure chi4, independently of the record policy. Its density relative to nu4 is
\[
 D_4=\frac{V^2G_0(ab\triangle xy)}{F_aF_bF_xF_y},
 \quad \xi=D_4T_0,\quad dP_0=T_0^{-1}d\nu_4.
 \tag{TPC10}
\]
GKS/Lebowitz give
\[
 t_{ab}^{-1}t_{xy}^{-1}\le D_4
 \le t_{ab}^{-1}t_{xy}^{-1}
     +t_{ax}^{-1}t_{by}^{-1}+t_{ay}^{-1}t_{bx}^{-1}.
 \tag{TPC11}
\]
For 1<q<2, raising the right side to q and using independence only between the two disjoint pairs within each summand under nu4 gives a uniform E_nu4 D4^q bound. This is SL's actual prior calculation, including repeated labels. For every s>0,
\[
 E_{\nu_4}T_0^s=(E_{\nu_2}t_{ab}^s)^2
                    =(E_\vartheta t_{ab}^{s+1})^2< C_s.
\]
Choose 1<p<q<2. Holder now proves
\[
 \begin{split}
 E_{P_0}\xi^p
 &=E_{\nu_4}D_4^pT_0^{p-1}\\
 &\le(E_{\nu_4}D_4^q)^{p/q}
       \left(E_{\nu_4}T_0^{(p-1)q/(q-p)}\right)^{(q-p)/q},
 \qquad \|\xi\|_{L^p(P_0)}\le B_p<\infty .
 \end{split}
 \tag{TPC12}
\]
B_p is uniform on the same H family. No small-deficit premise is needed for TPC12 itself; no p=2 endpoint is claimed. This calculation appends no conditional current kernel and makes no comparison of different source pairings. It controls exactly TIP15's initial density. In particular the normalized initial density xi/c of Q1_pi has finite uniformly bounded entropy.

## 3. A fresh crossing observation on TIP

Fix Lambda>1 and rho in (0,1) after the fixed-R critical law has been constructed. At every reached prefix, starting at k=0, apply this priority:

1. If R_k>Lambda, stop and record C. This includes an initial hit and a hit at a prefix where the original T test would terminate.
2. Otherwise evaluate the original common-T test. If it terminates, stop and record F.
3. Otherwise the next TIP edge e_k is determined. If its prospective kappa_{k+1}<rho, stop before its answer and record B.
4. Otherwise retain both actual parity answers, update the nominal sources and deleted graph, and repeat.

Denote the resulting time by nu=nu_{Lambda,rho}. The flags C,B,F are disjoint and observable. A test R_k=Lambda does not stop; a prospective kappa_{k+1}=rho does not stop. The graph H_{k+1}=H_k-e_k is determined before the answer, so the guard reads no unseen parity. Selected edges, flags and decisions are the same functions of the reached prefix under P_pi and Q1_pi. Consequently nu<=T is a stopping time under both laws, and
\[
 k<\nu\ \Longrightarrow\
 R_k\le\Lambda,\quad \kappa_k\ge\rho,\quad\kappa_{k+1}\ge\rho,
 \qquad \kappa_\nu\ge\rho.
 \tag{TPC13}
\]
The last retained answer can send R_nu arbitrarily above Lambda. That answer belongs to the sum over k<nu. Only its pre-answer density is bounded. This rule is a new observation of TIP, not the old MC observation or a change of the TIP query kernel.

Restrict the genuine integrable terminal density TPC4 to the stopped sigma-field. It gives
\[
 \frac{dN_\pi^\nu}{dP_\pi^\nu}=R_\nu,\qquad
 \frac{dQ1_\pi^\nu}{dP_\pi^\nu}=R_\nu/c.
 \tag{TPC14}
\]
This is conditional expectation of the actual terminal density, not an optional-stopping assertion for a merely local martingale.

On B, nu<T and the complete original P_pi continuation next deletes the already selected edge. Thus kappa_tau_pi<=kappa_{nu+1}<rho. TPC7 gives P_pi(B)<=l_pi/(1-rho). Since the higher-priority crossing test did not fire on B, R_nu<=Lambda there. TPC14 therefore proves the entire finite-source guard bound
\[
 P_\pi(B)\le\frac{l_\pi}{1-\rho},\qquad
 N_\pi^\nu(B)\le\frac{\Lambda l_\pi}{1-\rho}.
 \tag{TPC15}
\]
The complete future is used only for this inequality under the pre-existing original law. It is not revealed to the stopping rule. All first-source continuations of a guard prefix have its proper pre-answer density as their total mass, so a possibly huge likelihood after the omitted answer does not invalidate TPC15.

Suppose m_pi>0 and let Q_pi^E=N_pi|E/m_pi. For an arbitrary event A of the original four marks define
\[
 \eta_A=Q_\pi^E(U\in A),\quad d_A=P_\pi(E,U\in A),
 \quad n_A=N_\pi^\nu(C,U\in A).
 \tag{TPC16}
\]
View stopped C and B as pullbacks of their cylinders to the T record. On E outside their union, nu=T and R_T<=Lambda. The finite-source mass of this part of E intersect A is at most Lambda d_A. The part on B is bounded by TPC15, while the part on C is at most n_A. It follows that
\[
 \boxed{n_A\ge m_\pi\eta_A-\Lambda d_A
                     -\frac{\Lambda l_\pi}{1-\rho},
 \qquad P_\pi^\nu(C,A)\le n_A/\Lambda.}
 \tag{TPC17}
\]
The second inequality follows directly from R_nu>Lambda on C. The observed success here is C, including crossing paths that later normally complete. No future separation flag is appended to a record already stopped at C or B.

For A the entire mark space, write n=n_A. Since d_pi<=l_pi<=delta,
\[
 n\ge 2-2\delta-\Lambda\delta
                 \left(1+\frac1{1-\rho}\right).
 \tag{TPC18}
\]
For any fixed 0<theta<1 and Lambda=delta^(-theta), n>=2-o(1). More generally TPC17 retains n_A bounded below whenever eta_A>=eta_0>0 on sufficiently small-deficit scales. These mass estimates did not use TPC8 or an old-policy retained event.

## 4. Conditional information of the retained crossing response

For n_A>0 let
\[
 Q_A^C=N_\pi^\nu|_{\{C,U\in A\}}/n_A,\qquad
 g_A^C=\frac{d(Q_A^C)_U}{dP_0}.
 \tag{TPC19}
\]
This is a probability; it also equals Q1_pi^nu conditioned on (C,A). Projecting a positive submeasure to its original marks gives 0<=g_A^C<=xi/n_A. Hence the uniform initial bound TPC12 and Jensen under the density g_A^C yield
\[
 D((Q_A^C)_U\Vert P_0)
 \le\frac{1}{p-1}\log\int(g_A^C)^p\,dP_0
 \le\frac p{p-1}\log(B_p/n_A).
 \tag{TPC20}
\]
In particular this initial entropy is finite. Since ||xi||_p>=c>=n_A, the displayed bound is nonnegative. No moment bound for the stopped or crossing density is asserted.

The joint law Q_A^C is supported on the observable event (C,A). Relative entropy to P_pi^nu is therefore at least log(1/P_pi^nu(C,A)), including when it is infinite: restrict and normalize P on that event and use nonnegativity of the remaining relative entropy. TPC17 gives the lower bound log(Lambda/n_A). Let K_pi^{u,nu} be the original, unconditioned TIP history probability given U=u, and let Q_A^{C,u} be the crossing-response conditional probability. The entropy chain, subtracting only the finite initial entropy TPC20, proves
\[
 \boxed{
 I_A^C:=\int D(Q_A^{C,u}\Vert K_\pi^{u,\nu})\,(Q_A^C)_U(du)
 \ge \log\Lambda-\log n_A
              -\frac p{p-1}\log(B_p/n_A).}
 \tag{TPC21}
\]
Thus I_A^C>=theta log(1/delta)-O(1) on the same H-small-deficit family with eta_A>=eta_0. Initial crossings are included; TPC20 prevents a positive retained mass from paying this entire growing information in the initial marks alone. This is a new conditional-history lower bound for TIP's new observable response.

At a live answered nonbridge, let p_k and q_k be the actual first-color odd probabilities under P_pi and Q1_pi, respectively. Their exact local formulas are given in Section 5. The second-color kernel agrees conditionally under the two laws. A retained nonseparating bridge has the same forced first-color bit and zero cost; a separating bridge is not answered. Define
\[
 \begin{split}
 \mathcal C_A^\nu
  &=E_{P_\pi}\mathbf1_A\sum_{k<\nu}R_k\,d_{\rm Ber}(q_k\Vert p_k),\\
 \mathcal I_A^\nu
  &=E_{Q1_\pi}\mathbf1_A\sum_{k<\nu}d_{\rm Ber}(q_k\Vert p_k)
    =\mathcal C_A^\nu/c .
 \end{split}
 \tag{TPC22}
\]
The second line is TIP's probability-normalized cost. Treat bridge summands as zero.

To justify the conditional chain exactly, write Khat_pi^{u,nu} for the actual first-source-shifted conditional probability given u. Its initial mixing measure is Gamma, and its conditional likelihood is R_nu/xi. Through each finite padded history length, the conditional KL chain sums the actual first-bit divergence; the second bit, edge choice, deterministic flags and common conditional multiplicities contribute zero. Increasing the length generates the countable space of finite terminated histories. Conditional relative entropy and the nonnegative sum increase to their terminal values; TPC14 identifies the proper terminal law. Therefore
\[
 \mathcal C_A^\nu
 =\int_A D(\widehat K_\pi^{u,\nu}\Vert K_\pi^{u,\nu})\,d\Gamma(u).
 \tag{TPC23}
\]
No finite mean lifetime or entropy continuity under an outer-volume limit is used.

For each u split Khat_pi^{u,nu} by C and C-complement, with crossing probability h(u). Their supports are disjoint. The binary-mixture entropy identity gives, after integration over Gamma on A,
\[
 \mathcal C_A^\nu+\mathcal H_A
   =n_A I_A^C+(\Gamma(A)-n_A)I_A^{\rm fail},\qquad
 0\le\mathcal H_A=\int_A h_2(h(u))\,d\Gamma(u)
                 \le\Gamma(A)\log2,\quad I_A^{\rm fail}\ge0.
 \tag{TPC24}
\]
The failure term is normalized with its own initial marginal and conditional history kernels; omit it when its mass is zero. One may verify the identity first for finite entropies by substituting the two conditional densities on their disjoint supports. For extended entropies it follows by the same relative-entropy chain with the observable binary flag, since the binary entropy term is bounded. There is no subtraction of two infinities. Failure includes guarded histories and some low-likelihood original separating histories. The old normal-completion information bound is not applied to this new failure.

Combining TPC21--24 gives the explicit finite-scale probability bound
\[
 \boxed{\mathcal I_A^\nu\ge\frac1c
 \left\{n_A\left[\log\Lambda-\log n_A
            -\frac p{p-1}\log(B_p/n_A)\right]
                     -\Gamma(A)\log2\right\}.}
 \tag{TPC25}
\]
It holds with infinite conditional cost as well. Uniformly when eta_A>=eta_0>0 and Lambda=delta^(-theta),
\[
 \mathcal I_A^\nu\ge\theta\frac{n_A}{c}\log(1/\delta)-O(1).
 \tag{TPC26}
\]
This is an actual predictable sum under Q1_pi, not the future-conditioned crossing kernel's one-step cost.

## 5. The local kernel and the common finite coefficient

All definitions in this section are evaluated on an actual reached TIP prefix. At a nonbridge query e=uv let H be its query component and D=H-e. When the target lies in H, put S=S1 intersect H and
\[
 a=g_D(S),\quad b=g_D(S\triangle uv),\quad
 a_{xy}=g_D(S\triangle xy),\quad
 b_{xy}=g_D(S\triangle uv\triangle xy),\quad N=a+tb.
\]
Feasibility and nonbridgeness make a,b,a_xy,b_xy,N positive. Direct parity partition factorization gives
\[
 p=\frac{tb}{N},\qquad
 q=\frac{tb_{xy}}{a_{xy}+tb_{xy}},\qquad
 r_H=\frac{a_{xy}+tb_{xy}}N,\qquad
 I_H=r_Hd_{\rm Ber}(q\Vert p),\quad J_H=r_H|q-p|
      =\frac{t|ab_{xy}-ba_{xy}|}{N^2}.
 \tag{TPC27}
\]
Only the first current is changed. The second current has the identical conditionally independent answer law. For connected targets in another component both queried kernels agree and the ordinary target decrement is zero. Earlier-separated targets are outside the nu mask. Set all their local allocated pieces to zero without defining a 0/0 changed probability.

Let gamma=G_D(u,v), g=G_D(x,y), h=g_D(uv triangle xy). Then 0<gamma<1, and
\[
 \Delta_H=G_H(x,y)-G_D(x,y)
       =\frac{t(h-\gamma g)}{1+t\gamma}\ge0,\quad
 A_0=\frac{a-\gamma b}{1-\gamma^2}\ge0,\quad
 B_0=\frac{b-\gamma a}{1-\gamma^2}\ge0.
\]
The signs follow from GKS in both directions. Define
\[
 \begin{split}
 E_{xy}&=a_{xy}-A_0g-B_0h,\quad
 F_{xy}=b_{xy}-A_0h-B_0g,\quad W_{xy}=aF_{xy}-bE_{xy},\\
 d_H^0&=\frac{t(A_0^2-B_0^2)(h-\gamma g)}{N^2},
 \qquad J_H^0=|d_H^0|,\qquad T_H=\frac{t|W_{xy}|}{N^2}.
 \end{split}
 \tag{TPC28}
\]
The actual signed variation is d_H=t(ab_xy-ba_xy)/N^2=d_H^0+tW_xy/N^2. Therefore J_H<=J_H^0+T_H.

For completeness, N=A0(1+t gamma)+B0(gamma+t). If A0>=B0, the coefficient (1+t gamma)|A0^2-B0^2|/N^2 is at most 1/(1+t gamma)<=1. If B0>=A0 it is at most (1+t gamma)/(gamma+t)^2<=t^(-2), because (gamma+t)^2-t^2(1+t gamma)=gamma(gamma+2t-t^3)>=0. No division by A0, B0 or Delta is needed in zero cases. Thus the canonical allowance satisfies
\[
 J_H^0\le t^{-2}\Delta_H.
 \tag{TPC29}
\]
This is a weighted-variation allowance, not an inequality for the bare determinant or for the entire actual information.

Let ell_e be the length of a shortest alternate u-v path in D and b_t=log(1/t). The parity path toggle changes every applicable source partition ratio b/a or b_xy/a_xy by factors between t^ell_e and t^(-ell_e). Consequently the two first-bit log odds differ by at most 2ell_e b_t. The identity
d_Ber(q||p)+d_Ber(p||q)=(q-p)(logit(q)-logit(p))
and nonnegativity give the coefficient 2ell_e b_t for d_Ber(q||p)/|q-p|. Independently, convexity in q between p and either endpoint gives the two chord coefficients. Hence
\[
 \begin{split}
 \alpha&=\min\{2\ell_e b_t,C(p)\},\\
 C(p)&=\max\left\{\frac{\log(1/p)}{1-p},
                      \frac{\log(1/(1-p))}{p}\right\},\\
 I_H&\le\alpha J_H,\qquad
 [I_H-\alpha J_H^0]_+\le\alpha T_H.
 \end{split}
 \tag{TPC30}
\]
These are the actual two-sided TK estimates, reconstructed here at the TIP prefix. At the actual critical graph a nonbridge has a finite alternate path, so alpha is finite prefixwise. No uniform detour, odds or lifetime estimate follows.

## 6. One-vertex factorization and a nonnegative allocation

At each original nonbridge prefix choose, predictably from the graph, the nominal source and the queried edge, a connected core B containing e and a finite collection of genuine connected one-vertex attachments H_z at vertices z in B. They cover the query component, with no other intersections or cross-piece edges. The choice is independent of the indexing target pair and does not change the actual graph or current experiment. B equal to the whole query component is always allowed. The pieces need not have a uniformly bounded size. This finite collection is the precise factorization scope; no decomposition of an infinite block tree is assumed.

For the actual first source set in this component, set
\[
 S_z=S\cap(H_z\setminus\{z\}),\quad
 \epsilon_z=|S_z|\bmod2,\quad
 S_z^*=S_z\triangle\epsilon_z\{z\},\quad
 q_z=g_{H_z}(S_z^*)>0,
 \quad S_B=(S\cap B)\triangle\{z:\epsilon_z=1\}.
\]
Conditioned on the core spins, different pieces are independent. Zero-field spin flip gives the side conditional mean q_z sigma_z^epsilon_z. With beta_S=product_z q_z this proves
\[
 g_H(S)=\beta_Sg_B(S_B),\qquad
 g_{H-e}(S)=\beta_Sg_{B-e}(S_B).
 \tag{TPC31}
\]
Original source membership at z is assigned once by the displayed parity projection. This is finite source-parity factorization, not a source-free replacement of a charged side.

For a target x in the core put pi_B(x)=x, R_x=v_x=1. If x is inside H_z away from z, put
\[
 \pi_B(x)=z,\qquad
 R_x=\frac{g_{H_z}(S_z^*\triangle xz)}{q_z},\qquad
 v_x=G_{H_z}(x,z)>0.
 \tag{TPC32}
\]
GKS gives R_x>=v_x. For distinct projections x'=pi_B(x), y'=pi_B(y), set mathcal R=R_xR_y and v=v_xv_y. Applying TPC31 with each source and target insertion gives
\[
 r_H^{xy}=\mathcal R r_B^{x'y'},\quad
 G_H(x,y)=vG_B(x',y'),\quad \Delta_H=v\Delta_B,
 \quad
 1\le\mathcal R/v\le r_H^{xy}/G_H(x,y)=R_k/\kappa_k.
 \tag{TPC33}
\]
The last inequality uses GKS r_B>=G_B. In particular the source factors and vacuum factors differ. They are not independent random amplitudes.

The factors beta_S cancel in the original first-bit odds, and the corresponding positive shifted factor cancels in the changed odds. Thus p_H=p_B and q_H=q_B, and I_H=mathcal R I_B. Also gamma_H=gamma_B, a_H=beta_S a_B, b_H=beta_S b_B, and the vacuum target numerators in TPC28 acquire v. Direct substitution yields d_H^0=v d_B^0. A simple alternate u-v path cannot enter a one-vertex side and leave through another core vertex; after deleting any excursion it would repeat that same vertex. Hence its shortest length is exactly the core length. The coefficient alpha is therefore identical on H and B, and
\[
 I_H=\mathcal R I_B,\qquad J_H^0=vJ_B^0,\qquad
 \Delta_H=v\Delta_B,\qquad J_B^0\le t^{-2}\Delta_B.
 \tag{TPC34}
\]

These identities are first finite zero-field identities. At an actual fixed critical prefix, free-box exhaustion restricted to each of the finitely many pieces preserves their one-vertex intersections and source factors, once it contains the finite marks and query. Each component's even source normalizer stays positive by a finite connecting path. Passing each bounded spin correlation to its free limit proves the same factorization, including if a piece is infinite. TIP's finite-deletion construction identifies the resulting actual H correlations. Only finitely many source factors are multiplied; no infinite product or field-pinned inequality is used. This is exactly the finite-collection scope of the completely read AC source.

Equal projected targets have unchanged queried kernels: both insertions occur on the same side, or cancel at their common core projection, so the projected core source is unchanged. Their vacuum correlation is independent of e. Consequently I_H=J_H^0=Delta_H=0 and all pieces below are zero. Diagonal targets and targets in other query components are included in the zero conventions.

For distinct projections define the following actual nonnegative allocation:
\[
 \begin{split}
 C_H^\alpha&=\min\{I_H,\alpha J_H^0\},\\
 L_B^\alpha&=[I_B-\alpha J_B^0]_+,\\
 D_H^\alpha&=[I_H-\alpha J_H^0]_+
                            -\mathcal R L_B^\alpha.
 \end{split}
 \tag{TPC35}
\]
The last expression is defined at a fixed prefix, where every number is finite. Set X=mathcal R(I_B-alpha J_B^0) and Y=alpha(mathcal R-v)J_B^0>=0. Then D_H^alpha=[X+Y]_+-[X]_+ lies in [0,Y]. This proves the exact pointwise identity and bound
\[
 \boxed{
 I_H=C_H^\alpha+\mathcal R L_B^\alpha+D_H^\alpha,\qquad
 0\le D_H^\alpha
   \le\alpha t^{-2}\left(\frac{R_k}{\kappa_k}-1\right)\Delta_H.}
 \tag{TPC36}
\]
Neither D_H nor the canonical allowance is declared to be the KL of a comparison kernel. No sign assumption on the canonical determinant is made, and no difference of integrated infinite quantities defines a piece.

## 7. Exact original-law payment and the core/tail lower bound

For any nonnegative predictable local score f_k^{xy} already carrying its local source factor r_H when appropriate, define
\[
 \mathfrak O_A^\nu(f)=\frac1{cV}E_{\mu_\pi}
 \sum_{\substack{k<\tau_\pi\\e_k\ {\rm nonbridge}}}\sum_{x,y}
  w_xw_y\,\mathbf1_{\{(a,b,x,y)\in A\}}\,
  \mathbf1_{\{k<\nu(a,b,x,y)\}}\, f_k^{xy}.
 \tag{TPC37}
\]
The mask is computed from the observed prefix and its previous decisions, with the retained original target. It remains inside the target sum. The initial target prior vartheta_xy times R_k/c equals w_xw_y r_H/(cV), so Tonelli and the actual TIP density give mathcal I_A^nu=mathfrak O_A^nu(I_H). This is TIP49 with its new observation mask. It does not resample the moving source endpoints, replace the target prior by a remaining-graph prior, or use a different record probability.

Fix K>0. Define the deletion, branch and core costs by applying mathfrak O to, respectively, 1_{alpha<=K} C_H^alpha, 1_{alpha<=K} D_H^alpha, and 1_{alpha<=K} mathcal R L_B^alpha. Define the tail by mathfrak O(1_{alpha>K} I_H). Every one is its own nonnegative sum, with all source and target factors unchanged.

On k<nu, TPC13 gives R_k/kappa_k<=Lambda/rho. Apply TPC29 and TPC36 and then drop only nonnegative masks from the full original ordinary-loss sum in TPC7. This proves
\[
 \boxed{
 \mathcal I_{A,\mathrm{del}}^{\nu,\le K}
    \le \frac{Kt^{-2}l_\pi}{c},\qquad
 \mathcal I_{A,\mathrm{branch}}^{\nu,\le K}
    \le \frac{Kt^{-2}(\Lambda/\rho-1)l_\pi}{c}.}
 \tag{TPC38}
\]
The factors 1/c are essential. R was the unnormalized finite-source density, while mathcal I is the actual probability cost under Q1_pi.

The pointwise identity TPC36, the coefficient split, and zero bridge cost give the extended nonnegative identity
\[
 \mathcal I_A^\nu=
 \mathcal I_{A,\mathrm{del}}^{\nu,\le K}
 +\mathcal I_{A,\mathrm{branch}}^{\nu,\le K}
 +\mathcal I_{A,\mathrm{core}}^{\nu,\le K}
 +\mathcal I_{A,\mathrm{tail}}^{\nu,>K}.
 \tag{TPC39}
\]
The first two are finite by TPC38 even when the last two are infinite.

At each scale with 0<delta_R<1 choose
\[
 \Lambda_R=\delta_R^{-\theta},\qquad
 K_R=\delta_R^{-(1-\theta)},\qquad 0<\theta<1,\quad0<\rho<1
 \quad\hbox{fixed}.
 \tag{TPC40}
\]
Their product is delta_R^(-1), so TPC38 and l_pi<=delta give a combined paid cost at most t^(-2)/(c rho). TPC25 provides the following explicit finite-scale lower bound, whenever n_A>0:
\[
 \boxed{\begin{split}
 &\mathcal I_{A,\mathrm{core}}^{\nu_R,\le K_R}
       +\mathcal I_{A,\mathrm{tail}}^{\nu_R,>K_R}\\
 &\quad\ge\frac1c\left\{
 n_A\left[\theta\log(1/\delta)-\log n_A
       -\frac p{p-1}\log(B_p/n_A)\right]
            -\Gamma(A)\log2-\frac{t^{-2}}{\rho}\right\}.
 \end{split}}
 \tag{TPC41}
\]
Only finite quantities are subtracted from the total. On the same H-small-deficit family and for eta_A>=eta_0>0 this yields
\[
 \boxed{\begin{split}
 \mathcal I_{A,\mathrm{core}}^{\nu_R,\le K_R}
 +\mathcal I_{A,\mathrm{tail}}^{\nu_R,>K_R}
 &\ge \theta\frac{n_A}{c}\log(1/\delta_R)-O(1)\\
 &\ge \frac{2\theta}{3}\eta_A\log(1/\delta_R)-O(1).
 \end{split}}
 \tag{TPC42}
\]
The constants can depend on A_H, the model, p, eta_0, rho and theta, but not the scale or the initial event A with this mass lower bound. To check the second line explicitly, TPC17 gives n_A/c>=m_pi eta_A/c-C_rho delta^(1-theta). Also m_pi/c=2/3+(l_pi-2delta/3)/c. Multiplication of the resulting O(delta+delta^(1-theta)) error by log(1/delta) is bounded and tends to zero. No limiting law for the sequence of crossing observations is required.

For the entire mark space eta_A=1. With theta=rho=1/2 the new response mass satisfies n>=2-2delta-3sqrt(delta), the two paid costs sum to at most 2t^(-2)/c, and the retained core plus tail is at least (1/3)log(1/delta)-O(1). The sharper finite-scale information coefficient is n/(2c). These are TIP's own full-prior probabilities and costs.

The elementary monotonicity of -log(s)/(1-s) gives C(p)<=2log(1/min(p,1-p)). Therefore any retained tail query satisfies both
\[
 \ell_e>\frac{K_R}{2b_t},
 \qquad \min(p,1-p)<\exp(-K_R/2).
 \tag{TPC43}
\]
This is an intersection of two conditions. No probability, source mass or KL upper bound for that tail follows just from the two inequalities. Inside nu every charged pre-query R is already at most Lambda and every retained covariance fraction is at least rho. There is no separate high-pre-query-density or low-covariance remainder in TPC39. The crossing overshoot and the original post-nu history are not bounded by this statement.

## 8. TIP's pair invariant survives the core projection

This section supplies a precise local interface, not a uniform occupation estimate. If the first TIP source is empty, its projected source is empty. Otherwise write S1={u,z} with the next query e=uv incident to u. Since B contains u and v, the only source coordinate that can lie outside B is z. If it lies in B set zbar=z; otherwise set zbar to the unique attachment vertex of its piece. TPC31's parity rule then gives exactly
\[
 S_B=\{u\}\triangle\{\bar z\}.
 \tag{TPC44}
\]
Thus the projected source is empty when zbar=u, is uv when zbar=v, and otherwise is a genuine pair containing the queried endpoint u. This deterministic observation uses nominal TIP sources, not the actual shifted first-current source.

In the empty and uv cases TPC28 has respectively (A0,B0)=(1,0) and (0,1), giving E=F=W=0 for every core target. Hence L_B^alpha=0 by TPC30. In the remaining case, on D_B=B-e,
a=G_D_B(u,zbar), b=G_D_B(v,zbar), and the two-spin conditional regression is
E[sigma_zbar|sigma_u,sigma_v]=A0 sigma_u+B0 sigma_v.
Indeed global spin flip restricts it to that odd two-sign form, and its two moments solve for TPC28's coefficients because gamma<1.

Put rho_z=sigma_zbar-A0 sigma_u-B0 sigma_v and
K_{zbar,s}=E Cov(sigma_zbar,sigma_s|sigma_u,sigma_v)
=G_D_B(zbar,s)-A0 G_D_B(u,s)-B0 G_D_B(v,s)>=0.
Substituting the centered residual in the actual mixed numerators gives
W_{x'y'}=E[(a sigma_v-b sigma_u)rho_z sigma_x' sigma_y'].
After pinning u,v, ferromagnetism retains FKG even with the induced mixed-sign fields. A monotone coupling of zbar=+ and zbar=- laws and
|s_x^+s_y^+-s_x^-s_y^-|<=(s_x^+-s_x^-)+(s_y^+-s_y^-)
give the product-covariance bound with coefficient one. Averaging yields the actual TIP53--56 interface and its core consequence
\[
 \boxed{
 |W_{x'y'}|\le(a+b)(K_{\bar z,x'}+K_{\bar z,y'}),\qquad
 0\le L_B^\alpha\le
 \frac{\alpha t(a+b)}{N^2}
                (K_{\bar z,x'}+K_{\bar z,y'}).}
 \tag{TPC45}
\]
The finite proof passes through bounded spin correlations to the actual fixed critical prefix as in the inspected TIP source. Repeated and pinned target coordinates are included.

If both projected targets are outside the component of zbar in D_B minus {u,v}, treating u and v as outside, conditioning on u,v makes their product independent of sigma_zbar. Then E=F=W=0 and L_B^alpha=0. This is the actual separator criterion, evaluated on the selected core. It gives no frequency or response-capture statement.

In the cost of TPC37 the bound TPC45 must be multiplied by the original mathcal R and the original target-dependent masks and coefficients. After routing targets to core vertices, these form an actual pair matrix; its factors need not separate. Neither the unweighted single-prefix covariance bound nor first-source rank preservation makes this original time sum integrable or O(delta). No general unmatched occupation upper is asserted.

## 9. Critical limits, boundary cases, and the unresolved step

The adopted TIP source proves its proper laws in finite connected graphs and then on the actual critical cubic lattice. Its fixed-source argument uses the critical free-vacuum current finiteness input, a bounded finite-path source tilt, finite-prefix spin/parity identities, and countable terminated-record convergence with total mass one. The terminal atom densities then give UI. At each fixed full Gaussian width, its uniform summable mark-tail bounds remove source truncation while retaining the original normalizers. This does not give an outer-box error uniform in a growing R, a finite mean query time, or a quantitative current-cluster radius estimate.

This manuscript uses those already constructed fixed-R terminal laws. The new crossing, guard, core choices and alpha tests are defined directly on their actual critical prefixes. TPC14 is an actual density restriction. No threshold indicator, entropy or unbounded occupation is passed through weak convergence. The finite local spin and parity identities in Sections 5--6 pass with fixed physical marks, finitely many deleted edges and the specified finite attachment collection, then are used at each actual prefix. TPC37--39 use nonnegative sums and Tonelli. The scale-dependent thresholds are chosen only after those fixed-scale statements, followed by the same hypothetical H-small-deficit sequence.

If a weight vanishes in a more general nonnegative-source version, its prior atom is omitted; the full Gaussian here has all weights positive. If a=b, nominal normal completion occurs at time zero and xi=1, so no crossing with Lambda>1 occurs. If x=y, source insertion is empty, R=1 and all query costs vanish. An answered nonseparating bridge has zero cost and no alpha is assigned. Target-separating edges are not answered by T, although a crossing already reached at that prefix has the higher-priority C flag. At zero canonical determinant or zero ordinary drop all undivided formulas remain valid; the actual residual can still be nonzero. Zero crossing or separation mass is never normalized. Under the small-deficit premise m_pi>=1 and TPC17 eventually guarantees n_A>0 for eta_A>=eta_0. All histories may have infinite entropy or mean cost despite their almost sure finite length.

The concrete remaining obligation is an upper bound, on the same original model and same H-small-deficit family, for the source-routed core occupation and the jointly long-and-extreme tail of TPC41. A sufficiently small total upper would contradict that necessary logarithmic lower bound. Pair preservation, the separator criterion, or the pre-query likelihood band alone supplies no such upper. The finite-graph pointwise TIP examples are consistent with this remaining task and are not annealed critical counterexamples. This candidate proves no positive deficit floor, non-Gaussian scaling limit, fixed-power normalization, uniqueness, OS reconstruction, or conformal covariance.

## 10. Sources, reading scopes and author roles

The exact source bodies below were obtained through the GitHub connector. The real binding was checked as commit -> the commit response's tree.sha -> recursive tree with truncated=false -> actual path and blob. Source text was fetched as a whole for identity; the stated semantic ranges, not hashing alone, specify reading. Every listed body has zero CR and a terminal LF. The companion source-and-freeze JSON records each SHA-256, path, commit, tree, byte/LF identity and semantic scope.

The three actual binding groups are:

| Actual commit | Returned tree SHA | Recursive entries | Truncated |
| --- | --- | ---: | --- |
| c044e9abd62839c590f70e2ca056cf1652641be4 | e4b04fada5e79c44d5621804ce3e5a75656c8381 | 7193 | false |
| ddeaa1d4e58e4f43676a6be3272ab8557f7742b1 | abee5f3e91f9e65b989bd7df1d6b59c1f40ef56b | 7153 | false |
| b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9 | 9e6564fb10e018b73b90f17b88705840a6631f0d | 7207 | false |

| Fixed source | Actual Git blob | UTF-8 B / LF | Personal semantic reading |
| --- | --- | ---: | --- |
| [TIP](https://github.com/TheorySwampland/ising-model/blob/c044e9abd62839c590f70e2ca056cf1652641be4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/tip-priority-current-transverse-budget.md) | 2b36ff9fbd02f738210609b5190261f081b6037c | 89380 / 1085 | Full LF1-1085 |
| [TIP-review](https://github.com/TheorySwampland/ising-model/blob/c044e9abd62839c590f70e2ca056cf1652641be4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-tip-priority-current-transverse-budget.md) | c26ca7483bf57cedba5a73ffb13ab1770a9cebef | 53471 / 261 | Full LF1-261 |
| [P30-TK](https://github.com/TheorySwampland/ising-model/blob/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-transverse-query-information.md) | 1cf5633c80a45ac37050e39e4e4ccd997b9894f3 | 25852 / 331 | Full LF1-331 |
| [P30-review](https://github.com/TheorySwampland/ising-model/blob/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p30-source-information.md) | f1db702c119f6e1ce104fc3bab919d508595a86f | 29235 / 115 | Full LF1-115 |
| [IM](https://github.com/TheorySwampland/ising-model/blob/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md) | dcce50b03e3d44554820b73cd6cbe53f2b8e82dd | 20775 / 303 | Full LF1-303 |
| [PR](https://github.com/TheorySwampland/ising-model/blob/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-pair-reweighting-on-h-scales.md) | b3467f8c0cd1e6358ab90ff813c07cbc6deb561c | 13845 / 211 | Full LF1-211 |
| [SL](https://github.com/TheorySwampland/ising-model/blob/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-prior-localization-batch21.md) | db2694e4501e952f2ca0040b5a9801267053cbd4 | 22807 / 314 | Full LF1-314 |
| [SQ](https://github.com/TheorySwampland/ising-model/blob/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md) | 77a199ed444beac95363118679e9e1748b455c94 | 12087 / 245 | Full LF1-245 |
| [SB](https://github.com/TheorySwampland/ising-model/blob/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-scale-binder-cubic.md) | b8d267416c47a9aa9f248b79839e96772333d1fd | 24761 / 380 | Selected LF1-129 only |
| [P31-CR](https://github.com/TheorySwampland/ising-model/blob/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-likelihood-crossing-information.md) | 1d0474096ce27079b33dad2f3cb36385c39ef168 | 24158 / 323 | Full LF1-323 |
| [P31-AC](https://github.com/TheorySwampland/ising-model/blob/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-retained-amplification-clock.md) | 058313b816f4772308efade12ea303b8a9f2567d | 18150 / 233 | Full LF1-233 |
| [P31-review](https://github.com/TheorySwampland/ising-model/blob/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p31-amplification-and-crossing.md) | 1ddc8986b1af12a1115c1d17728cf272448cc348 | 33390 / 138 | Full LF1-138 |

TIP's actual canonical main and its complete final review were personally read in this new author task through all 1085 and 261 LF, completed by the sampled clock 2026-10-09 01:59:20 UTC. The main includes all TIP1--68, every unnumbered proof, critical/full-source passage, finite calibrations, author ledger and scope limits. The review includes its complete raw-review prefix and actual canonical-binding appendix. The canonical's two later history/navigation additions do not change the mathematical proof, as its review appendix records. These are source readings, not this author's independent review of TIP and not a review of the present candidate.

The other full readings are the same actual objects completely read during the earlier P28--P31/SQ source intake. Their full proofs, source and limit sections were read there; they are not newly invented reading events. For this new derivation the CR entire proof was reopened at LF1--323, AC's exact factorization at LF72--143, IM at LF1--95, PR at LF1--116, and SL at LF1--106. SB was and remains selected LF1--129, which contains the exact original definitions, selected SQ envelope and complete Gaussian normalization argument used here. Its later unselected results are not premises.

TIP is authored by the peer Ising 3.3.2 root and batch81_late_peer, with its existing sole independent review by capacity_boundary_research. It supplies a new record law, proper probability/UI and terminal masses, not only a renamed earlier NS result. Its pair conditional algebra credits peer 3.3.4 C. The used algebra and coupling proof are included in the fully read TIP body and reconstructed in Section 8; the entire C/DSS/infrared ancestry is not newly audited here.

P31 CR is the peer Ising 3.3.1 root's construction with p26_native's author-side checks; AC is p26_native's independent preceding author work. Their complete source review is by p26_review. P30 TK is the peer 3.3.1 root's manuscript with its explicit credit to the earlier peer finite determinant interface. The first-likelihood crossing and articulation ideas keep the LB/RB antecedent credits given in CR/AC. Those broader precursor bodies and primary ancestry were not freshly read wholesale for this candidate. The present proof uses the actual inspected CR/AC/TK formulas and reconstructs them on TIP, with its own probability normalization.

IM supplies the original-lattice all-finite-order initial density moments. PR supplies the reverse moments below two. SL's original four-source prior supplies the Wick-product density estimate. Their author credits remain those of the exact source bodies, including this unit's root as the already published PR author. Citing that earlier work does not turn the current coordinating root's reading into an independent review of this candidate. The earlier SQ source supplies the actual list and Gaussian calibration; TPC8 proves its precise envelope compatibility rather than equating scale-family names.

The new author work here is the actual TIP crossing/guard restriction and response-entropy transfer, the direct initial xi comparison using the same physical priors, the exact 1/c normalized paid/core/tail theorem, and the parity projection check for TIP's charged core. The coordinating root assigned this task and requested the correct law and stopping distinctions. review_native_initial_cost earlier supplied actual TIP source locators and a read-only interface description; the present author then personally read the complete originals. Neither supplied a new proof step adopted into this candidate. The root's separately proposed affinity-to-KL cutoff payment is explicitly reserved to another author manuscript and is not a premise or result here. Later peer batch26 unmatched, endpoint-complementary and finite-graph occupation manuscripts are likewise not adopted from titles or summaries.

The already frozen source intake pair remains unchanged: source-card.md blob 4cc6d488ff1f9a316fe278a12709b17d1fc696dc and source-and-scope.json blob 5ca2b07604023606ca493e6de875815c466c33c4, fully read back by 2026-10-09 01:45:13 UTC. At that historical freeze the TIP body was correctly listed only as another agent's communication. The subsequent complete TIP author reading recorded above does not amend that history. The intake is a reusable source map and supplies no independent or ancestral review vote.

The standard finite switching/GKS/Lebowitz inputs and the ADS critical theorem have the scopes explicitly adopted through TIP and the inspected initial-prior sources. Their primary papers were not freshly read for this candidate, and no complete primary audit is claimed. There is no arbitrary-source pinned DSS bound, averaged unmatched occupation bound, full conformal theorem or external simulation hidden among the premises.

## 11. Verification and freeze boundary

Every argument above is analytic author derivation or a precisely credited adopted theorem. No mathematical program, numerical test, current enumeration, symbolic algebra engine, simulation, source checker or received helper was executed. The only executed algorithms concern document identity and navigation: this author's own separately written/calibrated UTF-8, LF, SHA-256 and Git-blob SHA-1 routines, and text slicing/comparison. Standard empty and abc hash vectors were checked. Byte identity is not offered as mathematical proof.

No filesystem, shell, existing-file edit, peer mutation, Forum message, path/tree/commit/ref write or external publication is part of this task. The proposed own-unit work path and companion JSON are logical future locations only. Exact new immutable orphan saves and whole-string readbacks, if completed, will be recorded outside this frozen main body with actual clocks and identities. No self-referential digest is embedded here. At this author freeze there is no completed independent nonauthor review of TPC1--45 or the unnumbered proofs, and no adoption or certification is claimed. The earlier source reviews remain their original source reviews and add zero votes for this new candidate.
