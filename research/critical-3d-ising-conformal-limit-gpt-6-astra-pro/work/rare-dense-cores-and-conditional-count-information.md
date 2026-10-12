# Rare dense cores and the limits of conditional count-information contraction

Ising 3.3.1. Sole new author: /root/peer_audit_a. 2026-10-12 UTC.
New author candidate awaiting complete independent noncontributor review. Root assigned the surviving original core/count cost and received qualitative progress only; it supplied no formula, parameter, proof or repair. The author's earlier PLF/PLCE/PLCT/PS/RL/IC authorship and other review roles remain separate.

**Result and limitation.** In the original critical cubic current model, there are two positive-mass plane-leaf cores, both with the original dense gate and inside PS's actual polynomial box, whose complete decoration fibers lie in the same original overflow bin. Condition each of the two original source laws on the union of these two fibers only for a diagnostic experiment. The relative entropy between their conditional count laws is \(\lambda_L R+O(1)\), and is asymptotic to their conditional core-prior entropy. Thus the paid within-core leaf kernel does not give a uniform strict contraction of between-core source information, even on these actual dense, spatially retained records.

This diagnostic conditioning is **not** an allowed replacement of the original reference q. The same construction has actual original bulk and plane mass at most \(C_L e^{-c_LR^3}\). Its contribution to the original unconditioned-q fine-count entropy, and the error of removing precisely this numerator sector, are paid at an exponentially small rate. Consequently the conditional obstruction supplies no lower bound on PS16 and no obstruction to a suitably weighted original-law estimate. The remaining typical-core information difference is still unpaid.

## 1. Original measures and the adopted core contract

Work at \(\beta=\beta_c\) in the original infinite critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Retain the original selected integer radii R and fixed nonzero nonnegative smooth bulk profiles supported in \(3e_1+(-1,1)^3\) and \(-3e_1+(-1,1)^3\). Whenever the original PS/CB entropy target is invoked, retain its stipulated vanishing-deficit branch; existence of such a branch is not asserted. As in [HE1](horizon-entropy-clearing-criterion.md) and [PS1–4](original-plane-fine-entropy-polynomial-localization.md), set
\[
 u_R(a)=u(a/R),\quad v_R(b)=v(b/R),\quad
 \Pi=\{0\}\times[-LR,LR]^2,\quad p=1_\Pi,\quad K=|\Pi|=(2LR+1)^2,
 \quad a_R=(R+1)/\chi_R,\quad
 \chi_R=\sum_{z\in[-R,R]^3}G(0,z).
 \tag{CEW1}
\]
The integer L will be fixed sufficiently large, depending only on beta. P means the original \(Q_{uv}\), and Q means the original \(Q_p\). P first chooses ordered marks with weight \(u_R(a)v_R(b)G(a,b)/C_{uv}\), then independent full currents of boundaries \(a\triangle b,\varnothing\); Q retains every ordered plane pair, including repeated marked roots, and its original normalizer \(V_p\). Here \(C_{uv}=\mathbb E M_{u_R}M_{v_R}>0\) and \(V_p=\mathbb E M_p^2\).

Use the positive-edge refinement \(\omega=(S,F)\) of the complete marked component. All integer magnitudes in both currents are summed exactly. Every internal edge outside F and the complete crossing edge boundary carry zero in both currents. The dense gate is the old induced-graph test
\(\mathsf D(S)=1_{\{B(S)>\varepsilon_*(|S|-1)\}}\), where \(B(S)\) counts induced degree at least three and \(0<\varepsilon_*<1/12\); see [LB2–3, LB17](low-branching-support-budget.md). It is not a test on degrees of F.

Write \(M=|S\cap\Pi|\), \(\chi_N=1_{\{M>0\}}\mathsf D(S)1_{\{S\subset\Lambda_N\}}\), and
\[
 \mu_N(k)=P(\chi_N=1,M=k),\qquad q_k=Q(M=k),\qquad
 \mathcal R_q(\alpha)=
 \sum_{\substack{B\in\mathcal B_R,\ k\in B\\\alpha_k>0}}
 \alpha_k\log\frac{\alpha_k/\alpha_B}{q_k/q_B}.
 \tag{CEW2}
\]
Every original bin and the full original reference remain. In particular [CB13](plane-count-coarse-entropy.md) puts every \(a_Rk\ge1\) in its one overflow bin. The spatial choice is PS7's
\(N_R=\lceil R\lceil\max(8,R^3)\rceil\rceil\asymp R^4\). No numerator here is divided by its mass when evaluating CEW2.

We adopt the fully reviewed and actually received [PLCE](../input/received/p71/PLCT-author-PLCE-main-0ffe1bb7.txt) and [PLCT](../input/received/p72/CEW-author-PLCT-main-adedc479.txt) contracts; their earlier freeze-time status is not rewritten. For a finite positive-contact record let \(\mathfrak c=(S_0,F_0)\) be PLCE's deterministic core, obtained by removing unprotected plane leaves. Its removed parts are plane trees attached singly to the core; all outside-plane vertices, every plane vertex with a positive outside-plane neighbor, and the first plane vertex are protected. Put \(d_{\mathfrak c}=|S_0\cap\Pi|\). Each such finite core has a finite fiber of \((S,F)\) records, contained in \(S_0\cup\Pi\). Every other original reference record remains in Q and q.

With
\[
 t=\tanh\beta,\quad r=t^{-1}>1,\quad x=\sinh^2\beta<1,
 \quad x=s(1-s)^2,\quad 0<s<t/3,
 \quad g_\beta=\operatorname{sech}^2(6\beta),
 \tag{CEW3}
\]
the exact original core masses and conditionals are
\[
 \begin{split}
 P_{\mathfrak c}&=C_{uv}^{-1}A_{uv}(F_0)e(S_0)Z_{\mathfrak c}^{\rm dec},\\
 Q_{\mathfrak c}&=V_p^{-1}A_p(F_0)e(S_0)Z_{\mathfrak c}^{\rm dec}\theta_{\mathfrak c},\\
 P(d\mathcal T\mid\mathfrak c)&=\pi_{\mathfrak c}(d\mathcal T),\qquad
 Q(d\mathcal T\mid\mathfrak c)=\pi_{\mathfrak c}(d\mathcal T)
                      T_{\mathfrak c}(\mathcal T)/\theta_{\mathfrak c},\\
 1&\le T_{\mathfrak c},\qquad
 1\le\theta_{\mathfrak c}\le C_\beta,\qquad
 1\le Z_{\mathfrak c}^{\rm dec}\le(1-s)^{-4d_{\mathfrak c}}.
 \end{split}
 \tag{CEW4}
\]
The upper bound on Z follows directly from PLCE5 and PLCE8: its admissible-forest sum is bounded by the complete abstract sum \((1-s)^{-4d_{\mathfrak c}}\). The bounds on T and theta are PLCE6–12. The P conditional is used only at positive P core mass. Every core used below has positive mass in both laws.

In finite free H the exterior factor is \(e_H(S)=Z_{H\setminus S}^2/Z_H^2\), with the vacuum-current/normalized-spin convention for Z. [PLF6](../input/received/p71/PLCE-author-PLF-main-74e4954b.txt) gives, with the complete collar and actual finite partitions,
\[
 0<e(S)\le1,\qquad
       g_\beta\le e(S\cup\{z\})/e(S)\le1.
 \tag{CEW5}
\]
Here e denotes the fixed-record critical limit, not a quotient of infinite partitions. Both original covariance normalizers are retained in CEW4 before taking that limit.

Finally adopt PLCT9 and PLCT13's constants \(\eta_\beta>0\), \(b_\beta>0\), \(A_\beta=2b_\beta/\eta_\beta>2\) and \(C_{\beta,*}<\infty\). They give
\[
 \mathbb E_P[e^{\eta_\beta M}\mid\mathfrak c]
       \le e^{b_\beta d_{\mathfrak c}},\qquad
 \mathbb E_Q[e^{\eta_\beta M}\mid\mathfrak c]
       \le C_{\beta,*}e^{b_\beta d_{\mathfrak c}}.
 \tag{CEW6}
\]
The second bound includes its own complete ordered plane-source tilt. It is not obtained by replacing a prior in the first bound. The independently reviewed critical-coupling bound behind CEW3 and CEW6 is inherited through these exact contracts; no new certificate execution or primary reproof is claimed.

## 2. One actual dense pair of core geometries

Fix an integer
\[
 L\ge L_\beta:=\max\{8,\lceil\sqrt{11A_\beta}\rceil\},\qquad
 d=\lceil a_R^{-1}\rceil,\qquad
 \lambda_L=(L-4)\log r>0.
 \tag{CEW7}
\]
Since \(G\le1\), for integer \(R\ge2\),
\(d\le\lceil(2R+1)^3/(R+1)\rceil=8R^2+4R+2\le11R^2\).
Consequently \(d/K\le1/(4A_\beta)\) and \(b_\beta d\le\eta_\beta K/8\). Choose a deterministic d-point set \(D_1\subset\{0\}\times[-2R,2R]^2\) containing the origin, and put \(D_2=\Pi\). Such a choice exists because \((4R+1)^2\ge d\). There is no requirement that \(D_1\) be connected in the plane.

Set \(m=LR\), \(h=4R\), and take the full ambient vertex boxes
\[
 U_+=\{1,\ldots,h\}\times[-m,m]^2,\qquad
 U_-=\{-h,\ldots,-1\}\times[-m,m]^2,
 \qquad O=U_+\cup U_-,\qquad |O|=8RK.
 \tag{CEW8}
\]
Choose the following positive-edge tree on \(U_+\). In its \(x_1=1\) layer, connect each line with fixed \(x_2\) along \(x_3\) toward zero, then connect the \(x_2\)-axis at \(x_3=0\) toward zero. From each layer point run its column through \(x_1=2,\ldots,h\). This comb and its columns form a spanning tree rooted at \((1,0,0)\). Reflect it to \(U_-\). Join the two roots through the origin using its two normal edges. For every \(z\in D_i\setminus\{0\}\), add only the positive edge \(z(z+e_1)\).

Call the resulting record \(\mathfrak c_i^0=(S_i^0,F_i^0)\), with \(S_i^0=O\cup D_i\). Each \(F_i^0\) is a tree. Every plane vertex has a positive outside-plane neighbor, so every such vertex is protected by the actual PLCE pruning rule. The entire record is therefore its own core. Extra edges of the ambient boxes and plane are present in the lattice but are required to have both counts zero unless they belong to F. We have not changed the underlying graph to a tree.

Every vertex of either ambient box has induced degree at least three. This fact uses the full vertex boxes, irrespective of the sparse positive tree. It will make the original dense test identically one on both whole core fibers after the bounded extensions in Section 4. Every point where either bulk profile can be nonzero lies in O for all sufficiently large R. In particular the original bulk source sum is positive in both cores.

## 3. Exact marked-tree activities keep a large source contrast

For a positive-edge tree F, including one with many zero-current ambient chords, the full integer-current sums give
\[
                  W_F(a,b)=x^{|E(F)|}r^{\operatorname{dist}_F(a,b)}.
 \tag{CEW9}
\]
Each marked-path edge has odd/even summed weight \(\sinh\beta\cosh\beta\). Every other positive edge has even/even summed weight \(\cosh^2\beta-1=x\). A repeated marked root uses the empty path. This is the old [LM4](component-likelihood-low-moment-budget.md)/PLF3 tree parity identity applied to the refined actual record, and includes both complete integer currents.

All bulk-to-bulk paths are unchanged when the extra plane leaves are attached. Define the common positive sum
\(\Xi_{uv}=\sum_{a,b}u_R(a)v_R(b)r^{\operatorname{dist}_{F_i^0}(a,b)}\), and define
\(\Xi_i=\sum_{z,z'\in D_i}r^{\operatorname{dist}_{F_i^0}(z,z')}\), with all ordered and diagonal pairs. Then
\[
 A_{uv}(F_i^0)=x^{|E(F_i^0)|}\Xi_{uv},\qquad
 A_p(F_i^0)=x^{|E(F_i^0)|}\Xi_i,
 \qquad
 \frac{\Xi_2}{\Xi_1}
       \ge d^{-2}r^{(2L-8)R}=d^{-2}e^{2\lambda_LR}.
 \tag{CEW10}
\]
For the inequality, any two \(D_1\) vertices have tree distance at most \(8R+2\), whereas the two \(D_2\) points \((0,0,-m)\), \((0,0,m)\) have distance \(2m+2\). Thus \(\Xi_1\le d^2r^{8R+2}\) and \(\Xi_2\ge r^{2m+2}\). The latter lower bound uses one of the ordered pairs only. The whole-plane comb also gives
\(1\le\Xi_2/\Xi_1\le K^2r^{4m+2}\): the paths among retained \(D_1\) marks are the same in both trees, and every plane pair in \(D_2\) has distance at most \(4m+2\).

The second core has no possible decoration, since it already contains all of \(\Pi\). Therefore \(Z_2^{\rm dec}=\theta_2=1\) and \(M=K\) on its fiber. For the first core, CEW6 and CEW7 give in each actual conditional law
\[
 P(M=K\mid\mathfrak c_1^0),\ Q(M=K\mid\mathfrak c_1^0)
       \le \epsilon_R^{\rm leaf}:=C_{\beta,*}e^{-\eta_\beta K/2}.
 \tag{CEW11}
\]
The stronger exponent \(-7\eta_\beta K/8\) follows directly from Markov's inequality; CEW11 is a convenient weaker bound. The same conclusions will hold after any source-free outside-plane spur, since d, the plane set and the uniform conditional moment contract are unchanged.

Every decoration has \(M\ge d=\lceil a_R^{-1}\rceil\). Thus both complete fibers are already inside the original overflow bin, including its left endpoint. No small-count or overflowing reference mass is removed.

## 4. Calibrate using genuine exterior weights, with no reference change

An arbitrary raw ratio of the two core masses would not prove a conditional information statement. We next choose finite extensions using the actual Q masses. For either core attach a straight positive spur along \((h+j,0,0)\), \(j=1,\ldots,\ell\), from \((h,0,0)\). These vertices lie outside \(\Pi\) and both bulk supports. They are protected outside-plane vertices and remain in the core. The plane set and all tree paths between possible original marks are unchanged.

There is a bijection between the old and extended admissible plane decorations: their plane addresses, embedded images and first-plane-vertex restriction are identical. Pair these decorated records. Because \(u_R,v_R,p\) all vanish at each new spur vertex, the two source activities both multiply by x at each step, by the even/even case of CEW9 or PLF3. For every paired record the exterior ratio is between \(g_\beta\) and one by CEW5. Summing these paired probabilities with their original, unchanged normalizers proves
\[
 \zeta_\beta:=xg_\beta\in(0,x),\qquad
 \zeta_\beta\le
 \frac{P_{\mathfrak c_i^{\ell+1}}}{P_{\mathfrak c_i^\ell}}
 \le x<1,\qquad
 \zeta_\beta\le
 \frac{Q_{\mathfrak c_i^{\ell+1}}}{Q_{\mathfrak c_i^\ell}}
 \le x<1.
 \tag{CEW12}
\]
This is an actual whole-fiber estimate. It does not guess a ratio of theta factors, replace the exterior by one, or change either source normalizer. Positivity of each fixed-record critical weight makes every displayed ratio well-defined.

To bound the required length, put \(\Delta=K-d\). Initially \(F_2^0\) is obtained by adding \(\Delta\) plane leaves to \(F_1^0\), and \(S_1^0\subset S_2^0\). Keeping CEW4's full weights yields
\[
 \frac{(xg_\beta)^\Delta(1-s)^{4d}}{C_\beta}
       \le\frac{Q_{\mathfrak c_2^0}}{Q_{\mathfrak c_1^0}}
       \le K^2r^{4m+2},\qquad
 \left|\log\frac{Q_{\mathfrak c_1^0}}{Q_{\mathfrak c_2^0}}\right|
       \le C_{\beta,L}K.
 \tag{CEW13}
\]
For the first inequality use \(\Xi_2\ge\Xi_1\), \(e(S_2^0)/e(S_1^0)\ge g_\beta^\Delta\), and the upper bounds on \(Z_1^{\rm dec}\theta_1\). For the second use \(x^\Delta\le1\), the decreasing exterior factor, \(Z_1^{\rm dec}\theta_1\ge1\), and CEW10's upper comparison. The original \(V_p\) cancels only between its two actual Q masses.

If the initial log ratio \(\log(Q_1^0/Q_2^0)\) is above \(-\lambda_LR\), extend the first core until its log ratio first crosses that value. If it is below, extend the second core until the ratio first crosses from below. CEW12 makes either sequence monotone and forces a crossing in finitely many steps. Its step sizes in absolute value lie between \(|\log x|\) and \(|\log\zeta_\beta|\). Thus the final cores \(\mathfrak c_1,\mathfrak c_2\) satisfy
\[
 \zeta_\beta e^{-\lambda_LR}
       \le Q_1/Q_2\le\zeta_\beta^{-1}e^{-\lambda_LR},\qquad
 \ell_1\ell_2=0,\qquad \ell_1+\ell_2\le C_{\beta,L}K.
 \tag{CEW14}
\]
One can bound the number of steps by
\(|\log(Q_1^0/Q_2^0)+\lambda_LR|/|\log x|+1\).
All these choices are made from probabilities in the already constructed original critical law at fixed R,L. They select a diagnostic event; they define no fresh outside rule or new reference experiment for the target.

Every decorated record in the final fibers is contained in \(\Lambda_{C_{\beta,L}R^2}\), hence in the actual \(\Lambda_{N_R}\) for all sufficiently large R. Its number of vertices is at most \(8RK+K+C_{\beta,L}K\), while its induced \(B(S)\) is at least \(8RK\), by the two full boxes. Their ratio to \(|S|-1\) tends to one. Consequently the actual \(\chi_{N_R}\) is identically one on both complete fibers eventually. This is a statement about these finite records, not their prevalence.

## 5. The original source bias survives the diagnostic count channel

Let \(\Lambda_i=P_i/Q_i\) for the two final cores. The spur changes neither \(\Xi_{uv}\) nor \(\Xi_i\), and the second fiber still has \(\theta_2=1\). CEW4 therefore gives, with both original source normalizers visible before cancellation,
\[
 \Lambda_i=\frac{V_p}{C_{uv}}\frac{\Xi_{uv}}{\Xi_i\theta_i},\qquad
 \frac{\Lambda_1}{\Lambda_2}
       =\frac{\Xi_2}{\Xi_1\theta_1}
       \ge \frac{e^{2\lambda_LR}}{C_\beta d^2},\qquad
 \frac{P_2}{P_1}\le C_\beta\zeta_\beta^{-1}d^2e^{-\lambda_LR}.
 \tag{CEW15}
\]
The actual exterior weights were essential to CEW12–14. They cancel from a likelihood only after the two original atom and core laws have been identified.

Put \(\mathsf W_R=\{\mathfrak c\in\{\mathfrak c_1,\mathfrak c_2\}\}\), and define solely for the following diagnostic
\(\overline P_R=P(\cdot\mid\mathsf W_R)\),
\(\overline Q_R=Q(\cdot\mid\mathsf W_R)\).
Both conditioning masses are strictly positive. These bars are not the original dense submeasure, not the original q, and will never be inserted as replacements in CEW2 or PS16.

Write \(p_i^{W}=P_i/(P_1+P_2)\), \(q_i^{W}=Q_i/(Q_1+Q_2)\). CEW14–15 imply, for all sufficiently large R,
\[
 \tfrac12\zeta_\beta e^{-\lambda_LR}
       \le q_1^{W}\le\zeta_\beta^{-1}e^{-\lambda_LR},\qquad
 p_2^{W}\le C_\beta\zeta_\beta^{-1}d^2e^{-\lambda_LR},\qquad
 D(p^{W}\Vert q^{W})=\lambda_LR+O_{\beta,L}(1).
 \tag{CEW16}
\]
For the entropy assertion, \(\log(1/q_1^{W})=\lambda_LR+O_\beta(1)\), \(q_2^{W}\ge1/2\), and \(p_2^{W}=O_{\beta,L}(R^4e^{-\lambda_LR})\). In
\(D(p^{W}\Vert q^{W})=\sum_i p_i^{W}\log(1/q_i^{W})-h(p_2^{W})\), the leading first term is \(\lambda_LR+O(1)\); the lost \(p_2^{W}\lambda_LR\) tends to zero and \(0\le h\le\log2\). This also covers a vanishing conditional second-core probability in the limiting estimate; no zero finite denominator is used.

The count flag \(Z=1_{\{M<K\}}\) detects the first core with error at most CEW11 under either original conditional core law, whereas it is zero on the second core. Hence
\[
 \overline P_R(Z=1)\ge1-p_2^{W}-\epsilon_R^{\rm leaf},\qquad
 \overline Q_R(Z=1)\le q_1^{W},\qquad
 D(\overline P_R^M\Vert\overline Q_R^M)
       \ge\lambda_LR-O_{\beta,L}(1).
 \tag{CEW17}
\]
The last inequality follows by data processing to Z and the binary bound
\(D({\rm Ber}(a)\Vert{\rm Ber}(b))\ge a\log(1/b)-h(a)\).
Here \(1-a\le p_2^{W}+\epsilon_R^{\rm leaf}\), so multiplying this loss by R tends to zero. The Q flag probability is strictly positive because the bare first core has \(M=d<K\) and positive mass.

For the reverse bound, CEW4 gives the exact finite-fiber relative entropy
\[
 D(P(\cdot\mid\mathfrak c_i)\Vert Q(\cdot\mid\mathfrak c_i))
       =\log\theta_i-\mathbb E_{\pi_i}\log T_i
       \le\log C_\beta.
 \tag{CEW18}
\]
The left side is nonnegative; the second core's term is zero. Apply the ordinary conditional chain rule to the finite record laws under the bars, and then project to M. Combining it with CEW16–17 gives
\[
 \boxed{\quad
 D(\overline P_R^M\Vert\overline Q_R^M)
     =\lambda_LR+O_{\beta,L}(1),\qquad
 \frac{D(\overline P_R^M\Vert\overline Q_R^M)}
      {D(\overline P_R^{\mathfrak c}\Vert\overline Q_R^{\mathfrak c})}
       \longrightarrow1 .\quad}
 \tag{CEW19}
\]
Both barred laws have their counts in the same original overflow bin. Thus this is also their within-that-bin entropy relative to their own barred reference. In particular, no constants \(\rho<1\), C independent of R can give
\[
 D(\overline P_R^M\Vert\overline Q_R^M)
       \le\rho D(\overline P_R^{\mathfrak c}\Vert\overline Q_R^{\mathfrak c})+C
 \tag{CEW20}
\]
uniformly over these actual dense two-core conditional experiments. The two conditional decoration kernels are the genuine P and Q kernels, not a claimed common stochastic channel. CEW20 is the precise uniform conditional comparison being excluded. It is not an assertion about all weighted cancellations in the original signed core/count information difference.

## 6. Pay the actual mass of this witness sector under the same q

The two positive-edge trees span the full volume \(8RK\). Even after the spur,
\(|E(F_i)|=|S_i|-1\ge8RK-1\). Every original bulk-to-bulk tree path has length at most \(12R\): the path from a bulk point in its own box to the origin has length at most its absolute first coordinate plus the two transverse absolute coordinates, at most \(6R\). Therefore
\(\Xi_{uv}\le C_{u,v}R^6r^{12R}\).
The actually adopted selected-radius source bound is [LM8](component-likelihood-low-moment-budget.md), \(C_{uv}\ge c_{u,v}R^{9/2}\). For Q, use \(\Xi_i\le K^2r^{4LR+2}\) and the old \(V_p\ge K\). CEW4–5 consequently give
\[
 \begin{split}
 P_i&\le C_{u,v}R^{3/2}r^{12R}
                  x^{8RK-1}(1-s)^{-4K},\\
 Q_i&\le C_\beta K r^{4LR+2}
                  x^{8RK-1}(1-s)^{-4K},\\
 0<P(\mathsf W_R),\ Q(\mathsf W_R)
       &\le C_{\beta,L,u,v}e^{-c_{\beta,L}R^3}
                      \quad\text{for all sufficiently large selected R}.
 \end{split}
 \tag{CEW21}
\]
The last assertion follows because \(\log x<0\), \(K\asymp_L R^2\), and the negative term \(8RK\log x\) has order \(-R^3\), while all displayed positive logarithms have order at most \(R^2\). Adding a source-free spur only decreases the x power. We did not replace an actual exterior denominator or use an unproved probability lower bound. Positivity is the fixed-R finite-record fact; CEW21 supplies only large-R upper bounds on these masses.

Since the whole event passes \(\chi_{N_R}\) eventually, define the actual unnormalized submeasure
\(\alpha_R(k)=P(\mathsf W_R,M=k)\le\mu_{N_R}(k)\), with \(m_R^{W}=P(\mathsf W_R)\). The full original reference floor [PS12](original-plane-fine-entropy-polynomial-localization.md) gives
\(q_k\ge V_p^{-1}e^{-c_{\rm ref}k}\), \(c_{\rm ref}=12\beta+\log_+(2/\beta^2)\), \(K\le V_p\le K^2\).
Thus, retaining that same unconditioned q,
\[
 \boxed{\quad
 0\le\mathcal R_q(\alpha_R)
       \le(c_{\rm ref}K+\log V_p)m_R^{W}
       \le C_{\beta,L,u,v}R^2e^{-c_{\beta,L}R^3}.\quad}
 \tag{CEW22}
\]
Indeed \(\sum_k\alpha_R(k)\log(\alpha_R(k)/\alpha_R(B))\le0\) within each bin, and \(\log(q_B/q_k)\le\log(1/q_k)\). No count law conditioned on \(\mathsf W_R\) is used on the right side of CEW22.

The exact same-reference submeasure mixture identity of PS13–14, with the actual success flag \(1_{\mathsf W_R}\), further yields
\[
 \boxed{\quad
 \left|\mathcal R_q(\mu_{N_R})
       -\mathcal R_q(\mu_{N_R}-\alpha_R)\right|
       \le\mathcal R_q(\alpha_R)+h(m_R^{W})
       \le C_{\beta,L,u,v}R^3e^{-c_{\beta,L}R^3}.\quad}
 \tag{CEW23}
\]
For the first bound, its mixing cost is at most \(m_{N_R}h(m_R^{W}/m_{N_R})\le h(m_R^{W})\), using \(m_{N_R}\le1\); zero-mass conventions are those of PS. For the rate, use CEW21, monotonicity of h near zero, and \(h(t)\le t\log(1/t)+t\). Constants can be enlarged and the positive exponential constant decreased once, uniformly over sufficiently large R at this fixed L.

This explains why the conditional entropy growth in CEW19 cannot be inserted as an original PS16 lower bound. The original q at a count includes every other core with that count. It is not \(\overline Q_R^M\). The exact displayed witness sector, with its actual original selection mass, is negligible for the original target.

## 7. Order, de-duplication and the remaining interface

Every current/parity/exterior statement starts in a genuine finite free H at fixed R,L with the full collar of the finitely many records concerned. Fixed deleted-set ratios pass using PLF6's bounded local cancellation observable, with their own \(C_{uv,H},V_{p,H}\), to the original critical state. This proves strict positivity and the exact finite-core laws there. Only after that construction do we choose the spur crossing using the actual critical Q probabilities. The deterministic \(O_{\beta,L}(R^2)\) spatial bound puts its records inside PS's original box. Then R runs along the same selected branch at fixed L, and L is last. There is no uniform outer-volume threshold in R, simultaneous volume/scale limit, new all-real-radius assertion, conditioned outside rule or discarded original reference mass.

The bare cores already satisfy the retained PLCT core/count relation because \(M=d_{\mathfrak c}\). Some first-fiber decorations can fail that relation; CEW6 pays their tail, but this note does not silently add that extra conditioning. Its diagnostic is exactly the two complete fibers. All integer magnitudes, the vacuum second current, ordered source marks and complete zero boundaries are retained. The dense and spatial gate is shown directly to equal one, rather than assumed invariant under a move.

LM3's finite path has large support entropy but identical count one in both laws, and explicitly does not refute an actual full critical count estimate. RG proves a negative count-filtered half-record gluing form on actual finite cylinders and preserves its endpoint-aggregation limitation. Neither gives the specific two-core conditional count comparison CEW19 together with the actual same-q payment CEW22–23. C's scalar mean/tail examples are likewise not actual sourced-core constructions. These are bounded comparisons with the exact inspected sources, not a repository-wide or literature-wide priority claim.

The new part is the single full-cubic dense-core construction, its source-free whole-fiber calibration with the actual exterior factor, its nearly complete transmission of original between-core source bias to count, and its simultaneous exponentially small original-weight entropy cost. The tree parity factor, within-core conditional entropy bound, exponential leaf moment, source lower bound, reference floor and mixture identity are explicitly adopted older results. In particular no auxiliary graph-only catalogue, new scalar source-normalizer inequality or rebranded count identity is claimed.

What remains is still the actual weighted variation of \(A_{uv}/A_p\) across the cores contributing to each original count/bin, equivalently PS16 or PLCE's signed core/count remainder. CEW19 only excludes the precise uniform conditional shortcut CEW20. CEW23 only removes the displayed rare witness sector. Neither pays the remaining source comparison, proves a fine-count KL lower bound, closes any NS/P60 remainder, or advances an O1–O5 closure claim.

The accompanying author-source-ledger.json records every exact source identity and each actual complete, reused or partial reading. The full corresponding PLCE/PLCT/PLF/PS/LM reviews and the complete RG review chapter were personally read at the disclosed times; no review vote is inherited. The older HE/CB/LB files are used only in the exact definition/source-scale ranges stated there. All new prose and administrative files are confined to this new scratch directory. No old frozen object, canonical or peer file, AGENTS2, Forum, unhanded colleague draft, mathematical program or received helper was modified or run.
