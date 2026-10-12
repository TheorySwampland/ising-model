# Original plane-leaf cores: a paid conditional entropy and the surviving core information

Ising 3.3.1. Sole new author: /root/peer_audit_a. 2026-10-12 UTC.
This is a new author manuscript, awaiting complete independent noncontributor review. Root assigned the original PS16 challenger and received a qualitative progress report; it supplied no formula, parameter, proof or repair. The author's earlier PLF/PS/RL/IC authorship and other review roles remain separate.

**Result.** In the original sourced-plus-vacuum current experiment, a deterministic pruning map removes positive-edge plane leaves while retaining a connected core and a canonical plane vertex. At the actual critical coupling, the full original conditional relative entropy of all removed plane trees, after the original dense and spatial numerator selection, is at most \(m_N\log(C_\beta/m_N)\). Here \(m_N\le1\) is the actual unnormalized selected mass and \(C_\beta<\infty\) depends only on the fixed coupling. Thus this entire conditional information cost is \(O_\beta(1)\), uniformly in the source scale, observing patch and finite record cutoff.

The proof keeps the real exterior partition ratio. Its monotonicity permits a comparison for plane trees with three forward directions, with a strictly convergent source-distance moment. The comparison is used only to bound a conditional expectation in the original law. Neither the original unconditioned reference q nor its count/bin weights is replaced.

An exact two-way conditional chain rule then expresses PS16 as a difference of two original core-information terms plus a nonnegative, now bounded, leaf term. This pays the within-core contribution, including selection-induced gaps in the restricted leaf moves. It does not estimate the remaining source bias between different cores, establish the required fine-count entropy bound, or close any O1–O5 obligation.

## 1. The original laws, positive-edge records and selection

Use the original critical free cubic nearest-neighbor state, the fixed \(L\ge8\), original selected radius R, opposite nonnegative bulk profiles \(u_R,v_R\), plane patch \(\Pi=\{0\}\times[-LR,LR]^2\), and original source \(p=1_\Pi\) of [PS1–4](original-plane-fine-entropy-polynomial-localization.md). Write \(C_{uv}=\mathbb E M_{u_R}M_{v_R}>0\), \(V_p=\mathbb E M_p^2\), and \(K_\Pi=|\Pi|\). The bulk profiles vanish on all of \(\Pi\).

Under P, meaning the original \(Q_{uv}\), the ordered pair \(a,b\) has weight \(u_R(a)v_R(b)G(a,b)/C_{uv}\), followed by independent full currents with boundaries \(a\triangle b,\varnothing\). Under Q, meaning the original \(Q_p\), the ordered plane pairs, repeated marked roots and normalizer \(V_p\) remain. For the complete positive-total-current component, write
\(\omega=(S,F)\), where \(F=\{e:n_1(e)+n_2(e)>0\}\) within S. The second current remains vacuum. All positive integer magnitudes are summed exactly in this refinement; every other internal edge and the entire edge boundary have both counts zero. Degrees below refer to F, while the dense test still refers to the induced ambient graph on S.

For integer N, retain exactly PLF1:
\[
 M=|S\cap\Pi|,\qquad
 \chi_N=1_{\{M>0\}}1_{\mathsf D(S)}1_{\{S\subset\Lambda_N\}},\qquad
 \nu_N=\chi_N P,\quad
 \mu_N(k)=\nu_N(M=k),\quad q_k=Q(M=k),\quad
 m_N=\nu_N(1)\le1 .
 \tag{PLCE1}
\]
The reference q remains the probability on \(1,\ldots,K_\Pi\). No dense, spatial or positive-flux conditioning is applied to it. The partition into bins is the full original PS/CB partition, including its complete overflow bin.

The exact [PLF2](../input/received/p71/PLCE-author-PLF-main-74e4954b.txt) atom convention, first in a genuine finite free outer graph H, is
\[
 P_H(\omega)=\frac{A_{uv}(F)}{C_{uv,H}}e_H(S),\qquad
 Q_H(\omega)=\frac{A_p(F)}{V_{p,H}}e_H(S),\qquad
 e_H(S)=\frac{Z_{H\setminus S}^{\,2}}{Z_H^2}.
 \tag{PLCE2}
\]
Z is the vacuum-current partition, equal to the normalized-spin partition. The actual fixed-record passage defines \(e(S)>0\) and the corresponding original limiting atoms. PLF6 also proves that e decreases when any vertex is added to its finite deleted set. All normalizers in a finite exact identity remain those of that finite H.

## 2. A deterministic core whose removed parts are plane trees

Fix once and for all the lexicographic order on \(\Pi\). On a finite positive-contact record let \(z_*(\omega)=\min(S\cap\Pi)\). Repeatedly delete a positive-edge leaf \(z\in\Pi\setminus\{z_*\}\) whose unique positive neighbor also lies in \(\Pi\), together with its incident edge. Denote the terminal positive-edge record by
\(\mathfrak c(\omega)=(S_0,F_0)\), and let \(P_0=S_0\cap\Pi\).

This core is independent of the order of deletions. To see this, initially protect every vertex outside \(\Pi\), every plane vertex incident to a positive edge leading outside \(\Pi\), and \(z_*\). The protected set is unchanged by the allowed deletions. The rule is exactly deletion of an unprotected leaf. Every subgraph of the original positive graph F containing the protected set in which each unprotected vertex has degree at least two must survive every deletion, by induction. The terminal graph is itself such a graph, so it is the unique maximal one. Connectedness and the protected \(z_*\) prevent an unprotected isolated terminal vertex. In particular the core is nonempty and connected, and \(P_0\ne\varnothing\).

Every component removed from the core is a tree with exactly one attachment to it. A removed cycle could never lose its first vertex. Likewise a path between two surviving attachment points would have no first deletable internal vertex. Connectedness then gives exactly one attachment. Its core endpoint is in \(P_0\): a removed plane vertex incident to an outside-plane positive edge would have been protected.

Conversely, any collection of plane trees attached at single vertices of \(P_0\), with new vertices outside \(S_0\), disjoint embedded images and no vertex earlier than \(z_*\), prunes back to precisely this core. All positive edges are \(F_0\) and the tree edges. Extra induced nearest-neighbor edges are allowed but have both counts zero. These are positive-edge trees, not induced trees. Bare \((S_0,F_0)\) is itself a record in the same core fiber.

The map removes at most \(K_\Pi\) vertices. To retain all original reference mass without assuming an extra finiteness theorem, use a cemetery core value \(\dagger\) for an infinite component or a zero-contact bulk record. Every record selected by \(\chi_N\) has a finite core, and all reference mass at \(\dagger\) is retained in subsequent Q pushforwards. A finite core can only have finite records above it, since all removed vertices lie in finite \(\Pi\). Each such fiber is a finite set of vertex/positive-edge records.

## 3. A strict tree parameter at the actual critical coupling

Put
\[
 t=\tanh\beta,\qquad x=\sinh^2\beta=\frac{t^2}{1-t^2},\qquad
 r=t^{-1},\qquad x=s(1-s)^2,\quad 0<s<\frac13 ,
 \tag{PLCE3}
\]
where s is the smallest nonnegative branch of the last equation. This branch exists, and
\[
                         3sr<1 .
 \tag{PLCE4}
\]
Here and below \(\beta=\beta_c\), with unit unordered-edge coupling.

For a rigorous scalar check, the separately proved and completely reviewed [IP15](induced-path-likelihood-budget.md) gives \(0<\beta_c<13/50\). With \(t_0=32/125\),
\(\operatorname{arctanh}(t_0)\ge t_0+t_0^3/3>13/50\), so \(0<t<t_0\).
Throughout this interval,
\[
 (1-t^2)(1-t/3)^2
 >\frac{93}{100}\left(\frac{91}{100}\right)^2
 =\frac{770133}{10^6}
 >\frac{96}{125}\ge3t .
\]
Hence \(x<(t/3)(1-t/3)^2\). The function \(s(1-s)^2\) is strictly increasing on \([0,1/3]\); its maximum there is \(4/27\). Thus the branch in PLCE3 satisfies \(s<t/3\), proving PLCE4 and also \(3s<1\). These inequalities are analytic rational comparisons. No numerical estimate of the critical temperature or new execution of IP's old certificate is used.

Consider an auxiliary plane-direction forest. At every core plane root there are four possible child directions; at each nonroot vertex there are three possible forward directions, excluding its parent direction. Independently retain each potential child with probability s whenever its parent is present. Different core roots have independent forests. Since \(3s<1\), these abstract forests are finite almost surely; their expected number of nonroot vertices per core root is \(4s/(1-3s)\).

If \(d=|P_0|\) and an abstract finite forest has n nonroot vertices, its exact probability is
\[
 \mathbb P_{\rm tree}(\mathcal T)
   =s^n(1-s)^{4d+2n}
   =(1-s)^{4d}x^n .
 \tag{PLCE5}
\]
Indeed there are \(4d+3n\) potential child positions whose parents are present, of which n are occupied. This auxiliary probability will only provide a comparison for a specified original conditional law.

## 4. Exact source transport through a whole removed forest

For a core \(\mathfrak c=(S_0,F_0)\), write \(W_0(w,v)=W_{F_0}(w,v)\) and \(A_0=A_p(F_0)>0\). Positivity follows already from a diagonal marked even-tree contribution. Let \(\mathcal T\) be an admissible embedded forest, with n new vertices and resulting record \(\omega_{\mathcal T}\). Since both bulk profiles vanish on the removed plane vertices, repeated application of the full-current leaf factors PLF3 gives
\[
 A_{uv}(F_{\mathcal T})=x^n A_{uv}(F_0),\qquad
 A_p(F_{\mathcal T})=x^n\mathcal A_{\mathfrak c}(\mathcal T),\qquad
 T_{\mathfrak c}(\mathcal T)
      :=\frac{\mathcal A_{\mathfrak c}(\mathcal T)}{A_0}\ge1 .
 \tag{PLCE6}
\]
All original ordered endpoint coefficients remain; no bulk endpoint is moved or chosen anew.

Here is the complete plane-source expression, including its diagonal. Let \(\mathcal T_w\) consist of the core vertex w and all its attached branches, and define
\[
 B_w=\sum_{z\in\mathcal T_w}r^{d_{\mathcal T_w}(w,z)},\qquad
 C_w=\sum_{z,z'\in\mathcal T_w}r^{d_{\mathcal T_w}(z,z')}.
\]
Then
\[
 \mathcal A_{\mathfrak c}(\mathcal T)
  =\sum_{\substack{w,v\in P_0\\w\ne v}}W_0(w,v)B_wB_v
     +\sum_{w\in P_0}W_0(w,w)C_w .
 \tag{PLCE7}
\]
For marks in different rooted trees, odd parity runs along each arm to its own core root, giving the two depth factors and the exact residual \(W_0(w,v)\). For two marks in the same rooted tree, odd parity runs only along their mutual tree path; all other forest edges have positive even total parity. The remaining core has the diagonal marked vacuum activity \(W_0(w,w)\). Thus the factor is \(r^{d(z,z')}\), including one at a repeated mark. This proves PLCE7 by the same even/even versus odd/even integer sums as PLF3. All magnitudes are included. In particular \(C_w\) must not be replaced by \(B_w^2\) when estimating expectations: that replacement would charge the common ancestral arm twice.

For abstract, possibly noninjective forests, the right side of PLCE7 defines a nonnegative increasing function of the forest's occupied addresses, with the core coefficients held fixed. Existing tree distances do not change when new branches are attached. Its value on the empty forest is \(A_0\).

## 5. The actual exterior weight gives a decreasing density

Let \(\mathscr A_{\mathfrak c}\) be the admissible abstract forests that embed as the records in this core fiber. Direction labels determine the spatial images. Admissibility requires distinct new images in \(\Pi\setminus S_0\), disjointness between trees, and no new vertex earlier than \(z_*\). Root directions already occupied by the core are thereby forbidden. It requires no absence of extra induced chords: those edges are simply unoccupied in F.

The event \(\mathscr A_{\mathfrak c}\) is decreasing under removal of terminal subtrees. On it set
\[
 D_{\mathfrak c}(\mathcal T)=\frac{e(S_{\mathcal T})}{e(S_0)},
 \qquad
 D_{\mathfrak c}(\mathcal T)=0\quad\hbox{off }\mathscr A_{\mathfrak c}.
\]
This is a decreasing function of the abstract forest, with values in \([0,1]\). The same assertion holds first with \(e_H\). For valid nested vertex sets it follows from PLF6's actual partition ratio; once an embedding is invalid, further added vertices cannot repair it. The empty forest is valid and has D equal to one.

Define
\[
 Z_{\mathfrak c}^{\rm dec}
   =\sum_{\mathcal T\in\mathscr A_{\mathfrak c}}
          x^{n(\mathcal T)}\frac{e(S_{\mathcal T})}{e(S_0)},\qquad
 \pi_{\mathfrak c}(\mathcal T)
   =\frac{x^{n(\mathcal T)}e(S_{\mathcal T})/e(S_0)}
           {Z_{\mathfrak c}^{\rm dec}} .
 \tag{PLCE8}
\]
The sum is finite and positive. By PLCE2 and PLCE6, \(\pi_{\mathfrak c}\) is precisely the original bulk conditional record law given this core whenever its bulk mass is positive. It is not a free-box or conditioned-plane replacement.

PLCE5 shows that \(\pi_{\mathfrak c}\) is the auxiliary forest law multiplied by \(D_{\mathfrak c}\) and divided by its expectation. For any nonnegative increasing forest function H with finite auxiliary mean,
\[
 \mathbb E_{\pi_{\mathfrak c}}H
  =\frac{\mathbb E_{\rm tree}[H D_{\mathfrak c}]}
           {\mathbb E_{\rm tree}D_{\mathfrak c}}
  \le \mathbb E_{\rm tree}H .
 \tag{PLCE9}
\]
Here is the elementary association argument used in this inequality. For finitely many independent Bernoulli bits, the covariance of an increasing function and a decreasing one is nonpositive. Induction follows from conditional covariance and the two-point identity
\(s(1-s)(f(1)-f(0))(g(1)-g(0))\le0\).
The occupied prefix forest is an increasing function of its independent child bits. Apply this fact to finite-depth prefixes, their increasing H and decreasing D. The prefixes eventually equal the whole finite forest almost surely. For the H used below, the independently proved finite mean supplies domination; D is bounded. Passing the depth limit proves PLCE9. Invalid prefixes remain invalid, and on the empty forest D equals one, so its denominator is strictly positive. No FKG claim for the original support-conditioned current law is used.

## 6. Finite source-distance moments without a squared-depth loss

For the auxiliary tree with a present root and three possible children per vertex, put
\[
 a=\frac1{1-3sr},\qquad
 c_3=\frac{1+6sr\,a+6s^2r^2a^2}{1-3s}.
 \tag{PLCE10}
\]
The expected root-distance sum \(\sum_zr^{d(o,z)}\) is a. The expected ordered-pair sum \(\sum_{z,z'}r^{d(z,z')}\) is \(c_3\). To prove these assertions without assuming a moment exists, begin with finite-depth trees. The first recursion is
\(a_h=1+3sr\,a_{h-1}\).
For the pair sum, separate the root pair, the two orders of root/child pairs, pairs within one child subtree, and ordered pairs in distinct child subtrees:
\[
 c_h=1+6sr\,a_{h-1}+3s c_{h-1}
                       +6s^2r^2a_{h-1}^2 .
\]
Different child subtrees are independent. Since \(3sr<1\) and \(3s<1\), these recursions are bounded by PLCE10 and converge monotonically to the displayed values. This does not require a finite second moment of the root-distance sum.

A core root has four possible children, each with the preceding three-child law. Consequently
\[
 b_4=1+4sr\,a,\qquad
 c_4=1+8sr\,a+4s c_3+12s^2r^2a^2,\qquad
 C_\beta=\max\{b_4^2,c_4\}<\infty .
 \tag{PLCE11}
\]
The first two numbers are the auxiliary expectations of \(B_w\) and \(C_w\). Distinct core-root forests are independent, so \(\mathbb E B_wB_v=b_4^2\) for \(w\ne v\). Applying PLCE9 to PLCE7, and summing its positive core coefficients exactly, gives the original-law bound
\[
       1\le
 \theta_{\mathfrak c}:=\mathbb E_{\pi_{\mathfrak c}}T_{\mathfrak c}
       \le C_\beta .
 \tag{PLCE12}
\]
No upper or lower estimate on an individual core kernel \(W_0(w,v)\) is needed. Its complete ordered plane sum is exactly \(A_0\). This holds uniformly over arbitrary finite cyclic or branched cores, their positions, both source profiles, the patch size and the outer graph.

## 7. Both source normalizers and the original core laws

Let \(P_{\mathfrak c}=P(\mathfrak c(\omega)=\mathfrak c)\) and \(Q_{\mathfrak c}=Q(\mathfrak c(\omega)=\mathfrak c)\) for a finite core. Summing its finitely many actual atom formulas gives
\[
 \begin{split}
 P_{\mathfrak c}
   &=\frac{A_{uv}(F_0)}{C_{uv}}\,
                    e(S_0)Z_{\mathfrak c}^{\rm dec},\\
 Q_{\mathfrak c}
   &=\frac{A_0}{V_p}\,
             e(S_0)Z_{\mathfrak c}^{\rm dec}\theta_{\mathfrak c},\\
 Q(\mathcal T\mid\mathfrak c)
   &=\pi_{\mathfrak c}(\mathcal T)
                        \frac{T_{\mathfrak c}(\mathcal T)}
                             {\theta_{\mathfrak c}} .
 \end{split}
 \tag{PLCE13}
\]
Each finite-H formula has its own \(C_{uv,H},V_{p,H},e_H\). If \(A_{uv}(F_0)=0\), the whole bulk fiber has zero mass and is omitted from any bulk conditional probability, while its original reference mass remains. Every finite core has \(A_0>0\). On a positive bulk core,
\[
 \frac{P_{\mathfrak c}}{Q_{\mathfrak c}}
   =\frac{V_p}{C_{uv}}\,
            \frac{A_{uv}(F_0)}{A_0}\,
            \frac1{\theta_{\mathfrak c}} .
 \tag{PLCE14}
\]
The uniformly bounded factor \(\theta_{\mathfrak c}\) is paid; the remaining original core source ratio is not bounded here. These are pushforwards of P and Q. The auxiliary forest never replaces either source law.

## 8. The full selected conditional entropy of the removed trees is paid

For a positive bulk core put
\[
 a_{\mathfrak c}=P(\chi_N=1\mid\mathfrak c)
                  =\mathbb E_{\pi_{\mathfrak c}}\chi_N,\qquad
 \nu_N(\mathfrak c)=P_{\mathfrak c}a_{\mathfrak c}.
 \tag{PLCE15}
\]
Use the conditional probabilities below only when \(a_{\mathfrak c}>0\). The original selection is evaluated on the full decorated record, with all induced edges used by \(\mathsf D\). It need not be monotone and need not be preserved by any intermediate deletion.

From PLCE13, the two conditional laws have exact ratio
\(\theta_{\mathfrak c}/(a_{\mathfrak c}T_{\mathfrak c})\) on their selected support. Thus
\[
 \begin{split}
 D\!\left(\nu_N(\cdot\mid\mathfrak c)
              \,\Vert\,Q(\cdot\mid\mathfrak c)\right)
 &=\log\theta_{\mathfrak c}-\log a_{\mathfrak c}
       -\mathbb E_{\pi_{\mathfrak c}(\cdot\mid\chi_N=1)}
                                \log T_{\mathfrak c}\\
 &\le\log C_\beta-\log a_{\mathfrak c}.
 \end{split}
 \tag{PLCE16}
\]
The conditional distributions in this calculation are not replacements for the outer submeasure or reference. Multiplying by the actual core masses, summing and retaining every selected record proves
\[
 \boxed{\quad
 0\le \mathcal L_N:=
 \sum_{\mathfrak c:\nu_N(\mathfrak c)>0}
       \nu_N(\mathfrak c)
       D\!\left(\nu_N(\cdot\mid\mathfrak c)
                   \,\Vert\,Q(\cdot\mid\mathfrak c)\right)
 \le m_N\log\frac{C_\beta}{m_N}
 \le\log C_\beta+\frac1e .
 \quad}
 \tag{PLCE17}
\]
Indeed log-sum, or concavity of \(a\log(1/a)\), gives
\[
 \sum_{\mathfrak c}P_{\mathfrak c}a_{\mathfrak c}
                               \log(1/a_{\mathfrak c})
 \le m_N\log(1/m_N),
\]
because \(\sum_{\mathfrak c}P_{\mathfrak c}\le1\). A zero mass contributes zero, and \(m_N\log(C_\beta/m_N)\) has continuous value zero at \(m_N=0\).

Equivalently, for signed finite-mass relative entropy,
\[
 D(\nu_N^\omega\Vert Q^\omega)
  -D(\nu_N^{\mathfrak c}\Vert Q^{\mathfrak c})
       =\mathcal L_N\le m_N\log(C_\beta/m_N).
 \tag{PLCE18}
\]
At finite N the numerator is supported on finitely many refined records, so these terms are finite. Its core image is finite as well. The reference retains all its other records and cores.

PLCE17 pays information from arbitrarily many removable plane vertices at once. It includes dense-gate gaps inside a fixed core fiber through the exact \(a_{\mathfrak c}\) cost. It does not assert that the two-end restricted PLF generator connects that fiber or all count sectors, and drops no PLF13 gate-boundary term. No logarithmic Sobolev or spectral-gap premise is used.

## 9. The exact original count/bin remainder after the payment

Write, under the same two original measures,
\[
 \mu_{\mathfrak c,k}=\nu_N(\mathfrak c,M=k),\qquad
 q_{\mathfrak c,k}=Q(\mathfrak c,M=k),\qquad
 \mu_{\mathfrak c,B}=\sum_{k\in B}\mu_{\mathfrak c,k},\quad
 q_{\mathfrak c,B}=\sum_{k\in B}q_{\mathfrak c,k}.
 \tag{PLCE19}
\]
Here the reference core index includes \(\dagger\); its mass is not deleted from \(q_k\) or \(q_B\). The numerator has zero mass there. Every original integer count and the whole overflow bin remain.

Define the following three nonnegative weighted conditional KL quantities, omitting only zero numerator masses:
\[
 \begin{split}
 \mathscr C_N&=\sum_{B:\mu_N(B)>0}
       \mu_N(B)D\!\left(\nu_N(\mathfrak c\mid B)
                              \Vert Q(\mathfrak c\mid B)\right),\\
 \mathscr H_N&=\sum_{k:\mu_N(k)>0}
       \mu_N(k)D\!\left(\nu_N(\mathfrak c\mid M=k)
                              \Vert Q(\mathfrak c\mid M=k)\right),\\
 \mathscr T_N&=\sum_{\mathfrak c,B:\mu_{\mathfrak c,B}>0}
       \mu_{\mathfrak c,B}D\!\left(\nu_N(M\mid\mathfrak c,B)
                              \Vert Q(M\mid\mathfrak c,B)\right).
 \end{split}
 \tag{PLCE20}
\]
All reference conditionals here are disintegrations of the full Q. All outer weights are the unnormalized numerator masses. On a positive numerator atom its original reference atom is positive by PLCE2/13, so every used denominator is positive.

Applying the finite conditional chain rule to the joint pair \((\mathfrak c,M)\), with B a function of M, in its two orders gives exactly
\[
                \mathcal R(\mu_N)+\mathscr H_N
                         =\mathscr C_N+\mathscr T_N .
 \tag{PLCE21}
\]
Here \(\mathcal R\) is precisely PS3/PS16 and PLF21. This identity is just the expansion of the two ways to split the same joint within-bin logarithm.

Conditional data processing from the full record to M at fixed core, followed by the chain rule from M to B, gives
\[
 0\le\mathscr T_N
   \le\sum_{\mathfrak c}\nu_N(\mathfrak c)
          D\!\left(\nu_N(M\mid\mathfrak c)
                          \Vert Q(M\mid\mathfrak c)\right)
   \le\mathcal L_N .
 \tag{PLCE22}
\]
Combining the new payment with PLCE21 yields
\[
 \boxed{\quad
 \mathscr C_N-\mathscr H_N
 \le\mathcal R(\mu_N)
 \le\mathscr C_N-\mathscr H_N
                         +m_N\log(C_\beta/m_N).
 \quad}
 \tag{PLCE23}
\]
In particular \(\mathcal R(\mu_N)\le\mathscr C_N+\log C_\beta+1/e\).
The term \(\mathscr C_N-\mathscr H_N\) is signed; neither of its two terms is assumed small, and their possible cancellation is retained.

After taking the original fixed-parameter outer-volume limits, choose the same deterministic PS cutoff \(N_R\asymp R^4\). On the stipulated selected branch \(J_R=\log(1/\delta_R)\to\infty\), at each fixed L,
\[
 \begin{split}
 \mathcal R(\mu_{N_R})=o(J_R)
 &\quad\Longleftrightarrow\quad
      \mathscr C_{N_R}-\mathscr H_{N_R}=o(J_R),\\
 \mathscr C_{N_R}=o(J_R)
 &\quad\Longrightarrow\quad
      \mathcal R(\mu_{N_R})=o(J_R).
 \end{split}
 \tag{PLCE24}
\]
The first equivalence concerns a signed difference; the second is a stronger sufficient condition. Neither remaining estimate is proved. PS17 relates the left side to the original untruncated dense target, with its already paid truncation error. The selected mass has not been assumed positive or normalized; the conclusions also hold at zero mass.

## 10. Limit order, new content and exact remaining obligation

The finite atom formulas, leaf transport, exterior monotonicity, source-distance calculation and conditional-law comparison hold in genuine finite free H with fixed \(R,L,N\) and the same coupling. At each finite core the whole fiber is finite, contained in \(S_0\cup\Pi\); one can first take H to contain every full collar used in that fiber. PLF's fixed-record and bounded local exterior passage then gives PLCE8–14 in the prescribed original critical state with its original source normalizers. No quotient of infinite partition functions is formed.

At each fixed N only finitely many numerator records and cores have positive selected mass. Conditional entropy and the finite chain rules are used directly in that already constructed state. The full reference core/count probabilities include every original record, including records outside the numerator box. This does not take entropy limits after replacing Q by a finite-box law. Only then is \(N_R\) chosen and R sent along the original selected branch with L fixed; L remains the last limit. No new all-real-radius claim or outer-volume threshold uniform in R is needed.

The old PLF result pays its local record cost and its elementary count-source correction, and identifies the unbounded geometric and multi-step interface. The new step here is different: the entire original conditional record KL within each deterministic plane-leaf core is uniformly paid by PLCE12–17, using the actual decreasing exterior factor and a complete source-distance moment. PLCE23 then isolates exactly what remains at the count/bin level. The finite chain rules themselves are elementary bookkeeping; they are useful here because their full leaf-conditional term has now been bounded.

This does not contradict [LB23–27](low-branching-support-budget.md) or its [complete review](review-low-branching-support-budget.md). That failed majorant sums arbitrary three-dimensional induced trees with five forward directions, drops endpoint/contact constraints and has the exact divergent backbone factor \(5t^{2-q}\). The present comparison retains an arbitrary original core and sums only its removable positive-edge plane trees, with three forward directions, exact exterior suppression and the original ordered plane-source coefficient. It neither sums the unknown core distribution nor bounds the unrestricted three-dimensional tree likelihood. The original dense test is still an induced-graph test; no theorem that cores have low branching or positive count coverage is asserted.

The genuinely unpaid term is the original difference \(\mathscr C_{N_R}-\mathscr H_{N_R}\), or the stronger sufficient core-bin entropy \(\mathscr C_{N_R}\). It contains source bias between different surviving cyclic or multiply anchored cores and their correlation with the full original count/bin. PLCE14 exhibits its still uncontrolled core activity ratio. This manuscript proves no upper bound for those quantities, no positive lower bound on actual fine-count KL, no native/fresh or physical pool response, and no original conformal/non-Gaussian conclusion.

The accompanying source ledger records this author's complete fresh or identical-byte prior readings, exact frozen inputs and the limited navigation searches. PLF and PS were already authored by this author; their independent reviews remain old adopted objects. IP's main and complete review supply the actual critical-temperature inequality, including its stated primary and exact-certificate provenance. No new full primary FSS audit or rerun of its certificate is claimed. All new mathematics was derived by hand. Only this new scratch directory and its own text/identity records were written; earlier author objects, reviews, acceptances, canonical and peer files, AGENTS2 and Forum were not changed or used as an unassigned draft.
