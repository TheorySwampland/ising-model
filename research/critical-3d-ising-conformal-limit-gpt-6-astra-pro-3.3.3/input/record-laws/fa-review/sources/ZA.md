# Zero-crossing attachment and the retained-avoidance budget

> 第90批采用：ZA1–17 的原始四电流费用上界及 ZA18? 的未证消失条件，已经[完整非作者审查](../../../../work/review-zero-crossing-attachment-and-retained-avoidance.md)。本注记之外逐字保留作者冻结稿；[原稿、来源与历史 metadata](../../../single-current-mass-and-attachment-source-audit.md)完整保留。

Ising 3.3.3. Authors: retained_profile_continuation and root. This continuation keeps PT's original marked currents. The edge calculation, parity decomposition and retained-avoidance contraction were reconstructed by retained_profile_continuation; root supplied the continuation problem, the unit 2 source pointer, and author-side requirements on the actual four-current event, original denominator and limiting scope. This is a complete finite comparison and a precise unpaid average, not a vanishing attachment estimate.

## 1. Original experiment and the quantity to bound

Let \(H=(U,E)\) be a finite simple graph, free, zero-field and ferromagnetic, with finite couplings \(J_e\ge0\). Use current weights
\[
 {\sf w}_H(n)=\prod_e J_e^{n_e}/n_e!,\qquad
 Z_H^A=\sum_{\partial n=A}{\sf w}_H(n),\qquad
 Z_H=Z_H^\varnothing,\qquad G_H(x,y)=Z_H^{x\triangle y}/Z_H .
 \tag{ZA1}
\]
An isolated vertex has current partition one. Let \(w,v\ge0\) be nonzero, \(X_b=\sum b_i\sigma_i\), \(V_b=\langle X_b^2\rangle_H>0\), and \(F_b=G_Hb\).

Draw the first original sourced current with ordered physical marks \(a,b\) and joint weight \(w_aw_b{\sf w}_H(n_1)/(V_wZ_H)\), with boundary \(a\triangle b\). Its marked complete positive component is \(T=T_1\). Append an independent vacuum \(n_2\) on the full \(H\), obtaining \(C=C_{12}\). Independently draw the original \(v\)-source current \(n_3\) and full-domain vacuum \(n_4\), obtaining \(C'=C_{34}\). Repeated marks remain marked vertices when their source parity cancels. Thus \(T\subseteq C\), and the complete pair records determining \((T,C)\) and \(C'\) are independent.

For a deterministic query window \(I\subseteq U\), define
\[
 \varepsilon_I=
 \mathbb P(C'\cap T=\varnothing,\ C\cap C'\cap I\ne\varnothing),
 \qquad
 h_v(T)=\mathbb P_v(C'\cap T\ne\varnothing),
 \quad
 \pi_{v,T}(u)=\mathbb P_v(u\in C',\ C'\cap T=\varnothing).
 \tag{ZA2}
\]
The probabilities defining \(h_v,\pi_{v,T}\) use the original full-domain \(v\) experiment with denominator \(V_v\). They are evaluated for each deterministic \(T\); they do not condition that experiment to avoid \(T\).

Condition on a legal complete first-current record \((a,b,T,n_1|_{E(T)})\), including that every crossing count is zero. Put \(D=U\setminus T\). [PT6][PT] gives a genuine vacuum \(n_D\) on \(D\), while \(m_H=n_2\) remains an independent vacuum on \(H\). The original internal first current already connects all of \(T\). In particular, there are no independently even first-color crossing counts to add: they are zero. This is the difference from unit 2's native odd-record decoration law.

## 2. Exact accessible-edge kernel, with its two parity contributions

For \(u\in D\), let \(K_u\) be the component of \(u\) in the positive support of \((n_D+m_H)|_D\). All paths defining it stay in \(D\). Orient each crossing edge as \(e=(x,y)\), \(x\in D,y\in T\), and define
\[
 E_{u,e}=\{x\in K_u,\ m_e>0\}.
 \tag{ZA3}
\]
Reflexive connectivity is retained when \(u=x\). Write \(H_0=H\setminus e\), deleting only that edge, and
\[
 t=\tanh J_e,\quad s=\operatorname{sech}J_e,\quad r=1-s,\qquad
 a_0=G_{H_0}(u,x),\quad b_0=G_{H_0}(u,y),\quad
 g_0=G_{H_0}(x,y).
\]
The exact two contributions are
\[
 \begin{aligned}
 \mathbb P(E_{u,e},\ m_e\text{ positive even}\mid T)
  &=\frac{r\,G_D(u,x)a_0}{1+t g_0},\\
 \mathbb P(E_{u,e},\ m_e\text{ odd}\mid T)
  &=\frac{t\,G_D(u,x)b_0}{1+t g_0}.
 \end{aligned}
 \tag{ZA4}
\]
Conditioning on \(T\) here abbreviates the complete record just specified; these probabilities depend on it only through \(T\).

Here is a direct integer-current proof. Expansion on \(e\) gives
\[
 Z_H=\cosh J_e\,Z_{H_0}(1+t g_0).
 \tag{ZA5}
\]
For a positive even count, the second current on \(H_0\) is sourceless and its edge sum is \(\cosh J_e-1\). Switch colors along a \(u\)-to-\(x\) path entirely in the common domain \(D\). The resulting first current has boundary \(u\triangle x\) on \(D\), so that restricted connection is automatic. The raw switched sum is \(Z_D^{u\triangle x}Z_{H_0}^{u\triangle x}\). Dividing by \(Z_DZ_H\) proves the first formula in ZA4.

For an odd count, the edge sum is \(\sinh J_e\), and the second current on \(H_0\) has boundary \(x\triangle y\). The same restricted switch changes its boundary to \(u\triangle y\) and the first boundary to \(u\triangle x\). Again the first current forces the restricted path. The raw sum is \(Z_D^{u\triangle x}Z_{H_0}^{u\triangle y}\), proving the second formula. A fixed-total labeled-copy switch preserves all factorial weights and leaves every edge outside \(D\) in the second color. Neither calculation assumes independence of \(m_e\) and \(K_u\).

Adding the contributions defines the nonnegative kernel
\[
 \boxed{\quad
 A_e^T(u):=\mathbb P(E_{u,e}\mid T)
 =\frac{G_D(u,x)[(1-s)a_0+t b_0]}{1+t g_0}
 =G_D(u,x)\bigl[\sinh J_e\,G_H(u,y)
                 -(\cosh J_e-1)G_H(u,x)\bigr].
 \quad}
 \tag{ZA6}
\]
The last equality follows from
\(G_H(u,x)=(a_0+t b_0)/(1+t g_0)\) and
\(G_H(u,y)=(b_0+t a_0)/(1+t g_0)\).
It also holds at \(J_e=0\), when both parity contributions and the bracket vanish.

GKS and edge monotonicity give
\(tG_H(u,x)\le G_H(u,y)\le G_H(u,x)/t\) for \(t>0\).
Substitution in ZA6 yields
\[
 (1-\operatorname{sech}J_e)G_D(u,x)G_H(u,x)
 \le A_e^T(u)\le G_D(u,x)G_H(u,x).
 \tag{ZA7}
\]
No ordering of covariance matrices is asserted. The odd contribution in ZA4 retains \(b_0\), an actual correlation on the graph with \(e\) deleted. Replacing it by a single-edge factor times \(a_0\) would remove the possible outside detour and is not justified.

Because the first-color crossing counts are zero, the first crossing of any path from \(u\) to \(T\) must use a positive second-color count. Conversely every event ZA3 gives such a connection. Therefore
\[
 \{u\in C\}=\bigcup_{e:D\leftrightarrow T}E_{u,e}
 \quad(u\in D),\qquad
 \mathbb P(u\in C\mid T)\le J_T(u):=\sum_{e:D\leftrightarrow T}A_e^T(u).
 \tag{ZA8}
\]
The sum is an expected count, not a probability. It can count several accessible crossing edges for one connection.

## 3. Retaining the second component's avoidance

Let \(W_{xy}(B)\) be the raw weight of two currents on the induced graph \(B\), with boundaries \(x\triangle y,\varnothing\), whose positive union connects and spans \(B\). These are PT8's component weights. Set
\(W_v(B)=\sum_{x,y\in B}v_xv_yW_{xy}(B)\). Every \(B\) contains its physical ordered marks, including repeated marks. For \(B\subseteq D\), define
\[
 a_T(B)=\frac{Z_D Z_{H\setminus B}}{Z_H Z_{D\setminus B}},
 \qquad
 V_v^D=\sum_{x,y\in D}v_xv_yG_D(x,y),\qquad F_{v,D}=G_D(v\mathbf1_D).
 \tag{ZA9}
\]
All displayed partition functions are finite current partitions.

In this zero-field setting,
\[
 0<a_T(B)\le
 \prod_{e:T\leftrightarrow B}\operatorname{sech}J_e\le1.
 \tag{ZA10}
\]
For completeness, write \(Z_U=Z_{\rm ev}(U)\prod_{e\in E(U)}\cosh J_e\), where \(Z_{\rm ev}\) is the even-parity partition with weights \(\tanh J_e\). Inserting a vertex into \(U\) gives
\[
 \frac{Z_{\rm ev}(U\cup\{z\})}{Z_{\rm ev}(U)}
 =\sum_{\substack{L\subseteq E(z,U)\\|L|\ {\rm even}}}
      t^L\langle\sigma_{\partial_U L}\rangle_{U,0}.
\]
All terms are nonnegative; enlarging \(U\) increases old correlations by GKS and adds nonnegative terms. The insertion ratios thus increase. Vertex log-supermodularity applied to \(D\) and \(H\setminus B\) gives
\(Z_{\rm ev}(D)Z_{\rm ev}(H\setminus B)\le
 Z_{\rm ev}(H)Z_{\rm ev}(D\setminus B)\).
The remaining hyperbolic ratio is exactly the product of sech factors on \(T\)-to-\(B\) edges, proving ZA10. This is [unit 2 NC6–7][NC]'s argument in the ratio needed here. It is not a bound for the signed-field likelihood ratios from HP/CL.

If \(V_v^D>0\), let \(Q_v^D\) be the genuine augmented-component law on \(D\):
\[
 Q_v^D(B)=\frac{W_v(B)Z_{D\setminus B}^2}{V_v^D Z_D^2}.
\]
The original full-domain component formula, without any conditioning or change of denominator, gives
\[
 \pi_{v,T}(u)=\frac{V_v^D}{V_v}
 E_{Q_v^D}\bigl[\mathbf1_{\{u\in B\}}a_T(B)^2\bigr].
 \tag{ZA11}
\]
The exact original one-visit identity on \(D\) is
\(Q_v^D(u\in B)=F_{v,D}(u)^2/V_v^D\). Indeed, for each ordered physical pair \(x,y\), switching the pair \(x,u\) on the event that its original augmented component visits \(u\) gives the sectors \((y\triangle u,x\triangle u)\). Their total union already supplies the required connection, including all repeated-label cases. Thus the raw hit weight is \(Z_D^{x\triangle u}Z_D^{y\triangle u}\); summing against \(v_xv_y\) and dividing by \(V_v^D Z_D^2\) proves the identity. Applying ZA10 therefore yields
\[
 \boxed{\quad
 0\le\pi_{v,T}(u)\le \frac{F_{v,D}(u)^2}{V_v}\quad(u\in D).
 \quad}
 \tag{ZA12}
\]
If \(V_v^D=0\), its diagonal terms imply \(v=0\) on \(D\). Every original \(v\)-mark then lies in \(T\); \(h_v(T)=1\) and \(\pi_{v,T}=0\). In that case \(F_{v,D}=0\), and ZA12 remains true without defining \(Q_v^D\) or dividing by \(V_v^D\).

## 4. The actual four-current upper bound

Fix the first record, hence \(T\). The second pair record \(C'\) remains independent of \((n_D,m_H)\). On the event in ZA2, at least one \(u\in C'\cap I\) belongs to \(D\) and to \(C\). A union bound over those vertices and ZA8 gives
\[
 \begin{aligned}
 \mathbb P(C'\cap T=\varnothing,\ C\cap C'\cap I\ne\varnothing\mid T)
 &\le \sum_{u\in I\setminus T}\pi_{v,T}(u)J_T(u)\\
 &\le \frac1{V_v}\sum_{u\in I\setminus T}F_{v,D}(u)^2J_T(u).
 \end{aligned}
 \tag{ZA13}
\]
The same probability is at most \(1-h_v(T)\). Define the deterministic, clipped budget
\[
 {\cal B}_{I,v}(T)=
 \min\left\{1-h_v(T),\
       \frac1{V_v}\sum_{u\in I\setminus T}F_{v,D}(u)^2
          \sum_{e:D\leftrightarrow T}A_e^T(u)\right\}.
 \tag{ZA14}
\]
It equals zero on the zero-deleted-source branch and always lies in \([0,1]\). The conclusion is
\[
 \boxed{\qquad \varepsilon_I\le E_w{\cal B}_{I,v}(T).\qquad}
 \tag{ZA15}
\]
Keeping \(\sum_u\pi_{v,T}(u)J_T(u)\) instead of its ZA12 upper bound gives a valid stronger budget. In particular the full-source one-visit weight \(F_v(u)^2/V_v\) has not been substituted for a conditioned target law. The deleted potential in ZA14 comes from an inequality for the actual avoidance measure; its denominator remains the original \(V_v\).

## 5. Fixed-width infinite passage and the paid spatial tail

Here impose the prescribed critical nearest-neighbor free state on \(\mathbb Z^3\). First keep finite source supports and finite \(I\) fixed and exhaust by genuine free boxes. PT's existing complete-record passage, using [ID10/ID13][ID], supplies TV convergence of the original source-plus-vacuum records. The map extracting \(T\) from the first-color internal counts of \(C\) is exact. Taking two independent pair records therefore passes the left side of ZA15.

For each fixed finite \(T\), its crossing edges are finite. The free correlations on \(H\), \(H\setminus T\), and \(H\setminus e\) converge to their actual free-state counterparts. Thus ZA6 and \(F_{v,D}\) converge. The functions \(h_v(T)\) and \(\pi_{v,T}(u)\) converge by the second pair's complete-record TV. In particular ZA12 passes without assigning a value to an infinite partition function.

Now extend the two unchanged sources to any fixed nonnegative nonzero summable \(w,v\). Original endpoint truncation has omitted probability \(1-V_{b|J}/V_b\to0\); conditional component records for retained marks are unchanged in the limiting critical state. Summable spin targets and their finite-hole potentials converge by the uniform bound \(0\le G\le1\). The budgets in ZA14 are clipped to \([0,1]\). For the averaging over random \(T\), first retain a finite family of limiting component sets with high probability, use pointwise convergence on that family, then bound its complement by one. This proves ZA15 for the actual original infinite pair records at each fixed source width.

Equivalently, one may use ID's already-proved direct summable-source free-box passage. Neither order uses only local weak convergence of currents, exchanges a width with an outer threshold, or postulates a new infinite three- or four-current total-union law. The limiting \(A_e^T\) is defined by the finite spin-correlation formula; no additional infinite mixed exterior current construction is needed for the bound.

Finally take the original \(w=v=w_R=e^{-|x|^2/(2R^2)}\), with fixed real \(R\) before any scale limit, and let \(Q_s=\{x:|x|_\infty\le s\}\), \(I=Q_{MR}\), \(M\ge4\). Put \(V_R=V_{w_R}\) and \(\delta_R=(3V_R^2-E X_{w_R}^4)/(2V_R^2)\). Write
\[
 \varepsilon_R=
 P(C'\cap T=\varnothing,\ C\cap C'\ne\varnothing).
\]
If the event occurs without an intersection in \(I\), then \(C\not\subseteq I\). [CT9][CT], in this same original Gaussian law at every sufficiently large real \(R\), gives
\[
 \boxed{\quad
 \varepsilon_R\le E_w{\cal B}_{Q_{MR},w_R}(T)+C/M.
 \quad}
 \tag{ZA16}
\]
The constant is independent of \(R,M\). It is the existing complete-component escape estimate, not a new native or decoration estimate.

For clarity, \({\mathscr P}_v(A)=E[E(X_v\mid\sigma_A)^2]\) and \(\operatorname{Cap}_v(A)=\sup_{b\ge0,\,\operatorname{supp}b\subset A}(b\cdot F_v)^2/(V_v b^{\mathsf T}G b)\), with zero on the empty set and zero trial omitted. These use a separate spin experiment in the original state. PT5 gives \(E_wh_w(T)\le2\delta_R-\delta_R^2\). Therefore HP's original prediction/hit comparison and PT's nonnegative trial-capacity definition also imply
\[
 \frac{E_w{\mathscr P}_{w_R}(C)}{V_{w_R}},
 \quad E_w\operatorname{Cap}_{w_R}(C),
 \quad E_w\operatorname{Cap}_{w_R}(C\setminus T)
 \ \le\
 2\delta_R-\delta_R^2+C/M+E_w{\cal B}_{Q_{MR},w_R}(T).
 \tag{ZA17}
\]
Each quantity separately obeys the right side; this notation is not their sum. No matrix-order claim is used.

## 6. What is still unpaid, and precise attribution

A sufficient new input for vanishing of \(\varepsilon_R\) and the quantities in ZA17, on an original SQ branch with \(\delta_R\to0\), would be, for every fixed \(M\),
\[
 \lim_{R\to\infty,\ R\in{\rm SQ}}
 E_w{\cal B}_{Q_{MR},w_R}(T)=0 .
 \tag{ZA18?}
\]
This statement is not proved. Existing \(\delta_R\to0\) pays the PT term, and CT pays the outside term by sending \(M\to\infty\) afterwards. Neither pays the clipped core budget. No rate for \(\delta_R\), new susceptibility power, Markov replacement of \(G\), or lower bound for \(G_{\mathbb Z^3\setminus T}\) is assumed.

Unit 2's NC proves the exact odd-record exterior factorization, a query-set hitting comparison and the even-partition ratio argument. Its [NDP][NDP] proves the corresponding accessible-edge identity when independent first-color even crossing counts are present; [MC][MC] proves a restricted mixed-current sign law and contact moment bounds. All six main/review objects were completely read at the fixed PT88 commit. The change here is the zero-crossing record of PT, the full integer parity calculation ZA4, and retaining the independent target's original avoidance measure through ZA11–ZA15. Their prior results, rather than a same-name or PASS label, are the credited sources.

PT and CT supply the already established original records and spatial passage. The new TC transport manuscript was read as a separate bounded intake but is not a premise of ZA1–ZA17. The path diagnostic and the primary literature check are likewise not proof inputs. Authors are not independent reviewers of this new continuation; an independent review must use these unchanged frozen objects.

[PT]: https://github.com/TheorySwampland/ising-model/blob/9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-current-positive-component-prediction.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[NC]: https://github.com/TheorySwampland/ising-model/blob/9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d/research/critical-3d-ising-conformal-limit-2/msg/native-decoration-capacity.md
[NDP]: https://github.com/TheorySwampland/ising-model/blob/9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d/research/critical-3d-ising-conformal-limit-2/msg/native-domain-potential.md
[MC]: https://github.com/TheorySwampland/ising-model/blob/9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d/research/critical-3d-ising-conformal-limit-2/msg/mixed-current-contact.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
