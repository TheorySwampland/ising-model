# Stopped-core capacity and an odd-union collision remainder

> 第81批采用（2026-10-08 UTC）：SPC1–SPC16 及有序临界应用已经完整独立非作者审稿通过。原图停时预测预算、实际额外相交事件及正停时容量仍待支付；Gaussian cosh 窗口恒等式保留同行 SR20 的先发表归属。下面作者冻结正文逐字不变；来源、时间与角色见 [采用记录](../input/stopped-core-capacity-source-audit.md)。

2026-10-08 UTC. Unit **Ising 3.3.3**. Authors: coordinating root and retained_profile_continuation. This is a new author manuscript, not an independent review. Root proposed the DSS capacity comparison, its use with the actual stopped core, the higher-power avoidance question, and the Gaussian-window identity. The second author reconstructed the finite conditioning, the unchanged three-current law and its extra event, the fixed-order inclusion example, and the ordered passages. Neither author is an independent reviewer of this manuscript.

The original positive capture remains unproved. We prove a finite capacity charge to the **original-graph** hard-spin prediction energy of the actual stopped core. We also extend the credited native avoidance calculation to the complete two-color odd union: the same two powers occur, and its mean collision contains an additional nonnegative event that the fourth defect does not already pay. Every random set and kernel below keeps its original law.

## 1. Finite setup and the actual stopping experiment

Let \(G=(\mathcal V,E)\) be a finite loopless graph, with zero field and uniform finite coupling \(J>0\). Write
\[
 \omega_J(n)=\prod_{e\in E}\frac{J^{n_e}}{n_e!},\qquad
 Z_G=\sum_{\partial n=\varnothing}\omega_J(n),\qquad
 g_H(x,y)=E_H\sigma_x\sigma_y .
\]
An induced vertex deletion extends covariance by zero at missing vertices; an edge deletion retains every vertex. \(Z_H\) is the vacuum **integer-current** partition, including its hyperbolic factors. It is not the high-temperature even-subgraph partition used in SP2.

Fix \(0\ne w\ge0\), \(X_w=\sum_xw_x\sigma_x\), \(V=E_GX_w^2\), \(F_H(z)=\sum_xw_xg_H(x,z)\), and
\[
 \delta=-\kappa_{4,G}(X_w)/(2V^2),\qquad p=\tanh^2J,\qquad
 \mathscr P_H(B)=E_H\!\left[E_H(X_w\mid\sigma_B)^2\right].
 \tag{SPC1}
\]
The spin target is evaluated under the declared graph \(H\), with the original surviving coefficients \(w\). Zero field makes the displayed squared posterior its variance. Pins overlap the target without removing their coefficients.

Sample ordered marks \((a,b)\), one sourced current \(n_1\), and an independent vacuum \(n_2\), by the exact joint mass
\[
 {\bf Q}(a,b,n_1,n_2)=
 \frac{w_aw_b}{VZ_G^2}\omega_J(n_1)\omega_J(n_2),
 \qquad \partial n_1=\{a\}\triangle\{b\},\quad\partial n_2=\varnothing .
 \tag{SPC2}
\]
Summing the current weights gives the original endpoint mass \(w_aw_bg_G(a,b)/V\). Repeated marks are retained physically, even when parity cancels. Run SP's common parity query rule with fixed vertex/incident-edge orders, and let \(\mu\) be its pushforward law of the full stopped record \(\beta\). Use its exposed physical core \(A_\beta\), queried edges \(F_\beta\), actual \(H_\beta=G\setminus F_\beta\), and active pool
\[
 D_\beta=\{z:\deg_{H_\beta}(z)>0\}\cap[A_\beta\cup V(F_\beta)] .
\]
In particular SP3 proves every queried edge touches \(A_\beta\), and therefore \(G\setminus A_\beta\subset H_\beta\). The original complete positive-union component is denoted \(C\). The independent physical spin sample used for \(\mathscr P_G(A_\beta)\) is not selected or tilted by these currents.

We use the proved SP17–SP18 and SP10, with all their actual queried padding and isolated-root branches:
\[
 q_\beta=\frac1V\sup_{\substack{u\ge0,\ u\ne0\\\operatorname{supp}u\subset D_\beta}}
 \frac{(\sum_zu_zF_{H_\beta}(z))^2}{\sum_{z,z'}u_zu_{z'}g_{H_\beta}(z,z')},
 \qquad
 \delta\ge pE_\mu q_\beta,\qquad
 E_\mu\mathscr P_{H_\beta}(A_\beta)/V\le\delta .
 \tag{SPC3}
\]
Empty cone suprema are zero. The last inequality follows by \(A_\beta\subset T_{\beta,\xi}\), the actual padded observer, and projection contraction inside the same \(H_\beta\), then SP10. It does not change that spin law to \(G\).

## 2. A deterministic DSS capacity charge

For a deterministic vertex set \(B\), put
\[
 {\rm cap}_G(B)=
 \left[\min_{\substack{u\ge0,\ \sum_zu_z=1\\\operatorname{supp}u\subset B}}
 \sum_{z,z'}u_zu_{z'}g_G(z,z')\right]^{-1},
 \qquad {\rm cap}_G(\varnothing)=0.
 \tag{SPC4}
\]
For nonempty finite \(B\), full spin support gives a strictly positive Gram matrix, and the compact positive simplex attains this minimum. Positive cross-correlations imply capacity subadditivity: split a positive unit trial over disjoint pieces, discard its nonnegative cross term, and minimize \(x^2/c_1+(1-x)^2/c_2\). Thus \({\rm cap}_G(B_1\cup B_2)\le{\rm cap}_G(B_1)+{\rm cap}_G(B_2)\), after replacing overlapping pieces by a disjoint partition.

Let \(K\subset\mathcal V\) be deterministic, and let \(R_K=E_G[X_w\mid\sigma_K]\). For every \(z\),
\[
 \operatorname{Cov}_G(R_K,\sigma_z)\ge F_G(z)-F_{G\setminus K}(z).
 \tag{SPC5}
\]
Indeed, for \(z\notin K\), conditional on any pin pattern, the remaining spin law has the original pair couplings on \(G\setminus K\) and signed local fields \(\sum_{y\in K}J_{xy}\sigma_y\). DSS Corollary 1.3 bounds its covariance entrywise by the zero-field covariance on that induced graph. Sum with \(w_x\ge0\), average the pins, and use total covariance. For \(z\in K\), the conditional covariance is zero, \(F_{G\setminus K}(z)=0\), and equality holds. This uses no Loewner inequality, no sign restriction on the pin pattern, and no monotonicity of a covariance along a field ray.

If \(H\) is an edge-deleted graph and every deleted edge touches \(K\), then \(G\setminus K\subset H\), and positive-source GKS gives \(F_{G\setminus K}\le F_H\). Suppose \(F_G(z)\ge h>0\) on a finite deterministic window \(U\), and set
\[
 B_H=\{z\in U:F_H(z)<h/2\}.
\]
For every positive unit trial on \(B_H\), SPC5 and covariance Cauchy–Schwarz give
\[
 \frac h2\le
 \operatorname{Cov}_G\!\left(R_K,\sum_zu_z\sigma_z\right)
 \le \mathscr P_G(K)^{1/2}
       \left(\sum_{z,z'}u_zu_{z'}g_G(z,z')\right)^{1/2}.
\]
Consequently,
\[
 \boxed{\quad {\rm cap}_G(B_H)\le \frac4{h^2}\mathscr P_G(K).\quad}
 \tag{SPC6}
\]
The empty bad set is immediate. This is the finite deterministic comparison; no random-set energy bound has been inserted into it.

Apply SPC6 to \(K=A_\beta\), \(H=H_\beta\), and write \(B_\beta=B_{H_\beta}\), \(D=D_\beta\cap U\). On \(D\setminus B_\beta\), the actual \(F_{H_\beta}\) is at least \(h/2\). A positive equilibrium trial for its original-\(G\) capacity has \(H_\beta\)-energy at most its \(G\)-energy. The credited PC2–PC3 argument therefore gives
\[
 q_\beta\ge\frac{h^2}{4V}
 [\,{\rm cap}_G(D)-{\rm cap}_G(D\cap B_\beta)\,]
 \ge \frac{h^2}{4V}{\rm cap}_G(D)-\frac{\mathscr P_G(A_\beta)}V .
 \tag{SPC7}
\]
Define the two actual averaged quantities
\[
 b_G=E_\mu\mathscr P_G(A_\beta)/V,\qquad
 \kappa_U=\frac{h^2}{V}E_\mu{\rm cap}_G(D_\beta\cap U).
\]
Combining SPC3 and SPC7 proves
\[
 \boxed{\quad \delta+p b_G\ge\frac p4\kappa_U.\quad}
 \tag{SPC8}
\]
There is no factor \(h/\min_Uw\) in this charge. However \(b_G\) is not bounded by SPC3: that displayed known budget concerns \(\mathscr P_{H_\beta}(A_\beta)\), with a different conditional spin law. SPC8 is not yet a positive capture theorem.

## 3. Four sets and a genuine finite inclusion obstruction

Let \(S\) be the first current's complete marked odd-edge component. Let \(T\) be the single connected component containing \(a\), and hence the other physical source mark \(b\), in the union of the odd-edge graphs of \(n_1,n_2\). The root is retained when \(a=b\). This is not merely the union of the two separate root components: alternating connections can attach closed vacuum odd cycles and first-current odd cycles lying outside \(S\). Then
\[
 S\subset T\subset C,\qquad A_\beta\subset T\subset C .
 \tag{SPC9}
\]
To see the second inclusion, each nonzero queried parity attaches the new charge/vertex to an already exposed charged component; induction begins at the physical marks. A zero queried parity adds no exposed odd-core vertex. Thus the stopped exposed core lies in the full odd union. Completion of unqueried vacuum cycles is not part of the stopped record.

| Set | Underlying record | Available original-\(G\) hard-spin energy budget |
|---|---|---|
| \(S\) | One sourced current's complete marked odd component | Credited NP/NI: \(E\mathscr P_G(S)/V\le2\delta-\delta^2\) |
| \(T\) | Same sourced current plus vacuum, complete union of both odd graphs | SPC14 below retains a new collision remainder |
| \(C\) | Same pair's complete positive-union component | Original deletion/occupation statements do not replace the hard-spin prediction |
| \(A_\beta\) | Actual finite stopped exposed odd core | SPC8 requires \(b_G\); SP pays its prediction in \(H_\beta\) |

The inclusion \(A_\beta\subset S\) is false already in a finite induced cubic graph. Take
\[
 a=(0,0,0),\ b=(-1,0,0),\ v=(1,0,0),\
 u=(1,1,0),\ x=(0,1,0).
\]
Its nearest-neighbor edges are exactly \(ab,av,vu,ux,xa\): a square with one tail. Set \(n_1(ab)=1\), \(n_2(av)=n_2(vu)=n_2(ux)=n_2(xa)=1\), and every other count to zero. The two boundaries are \(ab,\varnothing\); for \(w_aw_b>0\) this is an event of positive original finite-current mass. All couplings may be the actual finite number \(J=\beta_c\).

Choose in advance vertex order \(a<v<u<x<b\), and at \(a\) query \(av,ax,ab\) in this order. The common rule queries \(av,ax,ab,vu,ux\). After the first two queries the second-color charges are \(v,x\); the third closes the first-color charges; the last two close the second color. Thus \(A_\beta\) contains all five vertices, whereas \(S=\{a,b\}\). This is an analytic counterexample only to that pointwise inclusion. It is neither an averaged prediction-budget counterexample nor an infinite critical scaling assertion.

## 4. Exact odd-union avoidance: the unpaid event

Retain the complete record \(\mathcal R=(a,b,T,\eta_1|_{E(T)},\eta_2|_{E(T)})\), where \(\eta_k=n_k\bmod2\), together with the fact that both crossing parities from \(T\) are zero. The internal union is connected and spans \(T\), with physical marks retained. Conditional on every feasible such record, on \(D=G\setminus T\) the two exterior currents are independent vacua; each crossing count in each color is an independent even Poisson count. These facts follow directly by factoring the edge current weights after the parity constraints: the two internal boundaries are \(ab,\varnothing\), so both exterior boundaries are empty. No integer count outside the conditioned parity record is fixed.

Now add a genuinely independent sourced current \(n_3\), with its own original ordered marks \((c,d)\) and the same source \(w\). The complete three-current joint mass, before any record is taken, is
\[
 {\bf P}(a,b,c,d,n_1,n_2,n_3)=
 \frac{w_aw_bw_cw_d}{V^2Z_G^3}
 \omega_J(n_1)\omega_J(n_2)\omega_J(n_3),
 \quad(\partial n_1,\partial n_2,\partial n_3)=(ab,\varnothing,cd).
 \tag{SPC10}
\]
Here \(ab,cd\) mean symmetric-difference parity boundaries. Its total mass is one: the three sums give \(VZ_G,Z_G,VZ_G\). This law shares the actual \(n_1\) between \(T\) and the new pair \(n_1+n_3\); they are not independent records.

Let \(K_{13}\) be the complete positive-union component of \(n_1+n_3\) rooted at \(c,d\). Put
\[
 \rho_T=P(K_{13}\cap T\ne\varnothing\mid\mathcal R),\qquad
 \varepsilon_T=P(K_{13}\cap T\ne\varnothing,\ a\notin K_{13}).
 \tag{SPC11}
\]
The notation \(\rho_T\) denotes the conditional probability, and \(\varepsilon_T\) denotes its unconditional excess event under SPC10. Since \(a\in T\), the physical meeting event \(\{a\in K_{13}\}\) is a subset of \(\{K_{13}\cap T\ne\varnothing\}\). Integrating out the unchanged independent \(n_2\), the former has exactly the original two-sourced-current switching probability \(\delta\). Thus
\[
 E\rho_T=\delta+\varepsilon_T\in[0,1].
 \tag{SPC12}
\]
This is a disjoint event decomposition with its original normalizer, including \(a=b\), \(c=d\), and overlaps of the two pairs. It does not identify the larger event with the fourth defect.

Here is the full finite factorization. If \(V_D=E_DX_{w|D}^2>0\), set \(s=V_D/V\). Under the normalized augmented experiment \(\mathcal A_D\), retain both internal integer currents of the marked positive component \(K\subset D\), and its ordered marks. For one complete inside record \(R\), let \(I_w(R)\) be its internal product weight including \(w_cw_d\). Set
\[
 r_U(K)=Z_{U\setminus K}/Z_U,\quad
 a_T(K)=r_G(K)/r_D(K),\quad
 b_T(K)=\prod_{e:K\leftrightarrow T}\operatorname{sech}J .
\]
The credited NA even-partition GKS argument gives \(0<a_T\le b_T\le1\): the ratio of even-subgraph insertion partitions is at least one, and cancellation of the full hyperbolic factors gives \(a_T=b_T/R_{\rm ev}(T,K)\). Therefore these are ratios of the original integer-current partitions.

Let \(h(T)\) be the probability that an independent **full-domain augmented** \(w\)-component hits the deterministic set \(T\). The inside record weights for that experiment and the deleted experiment are
\[
 \mathcal A_D(R)=\frac{I_w(R)}{V_D}r_D(K)^2,\qquad
 \mathcal A_G(R)=\frac{I_w(R)}V r_G(K)^2
              =s\,\mathcal A_D(R)a_T(K)^2 .
\]
For \(K_{13}\) to avoid \(T\), both currents must vanish on its boundary within \(D\); \(n_3\) must also vanish from \(K\) to \(T\), and the conditioned even \(n_1\)-crossings must vanish there. After exchanging the two internal color labels to put the source first, its complete inside weight is exactly
\[
 \frac{I_w(R)}V r_D(K)r_G(K)b_T(K)
   =s\,\mathcal A_D(R)a_T(K)b_T(K).
\]
The two exterior partitions are respectively \(Z_{D\setminus K}\) for \(n_1\) and \(Z_{G\setminus K}\) for \(n_3\). The extra zero probability of the even \(n_1\)-crossings is \(b_T\). The conditioned second current \(n_2\) has total probability one after integration. It supplies neither another \(a_T\) nor another \(b_T\).

Summing these *complete* inside records gives
\[
 1-h(T)=sE_{\mathcal A_D}a_T^2,\qquad
 1-\rho_T=sE_{\mathcal A_D}(a_Tb_T),\qquad
 h(T)\le 2\rho_T-\rho_T^2 .
 \tag{SPC13}
\]
Indeed Cauchy–Schwarz gives \((1-\rho_T)^2\le s(1-h(T))\le1-h(T)\). When \(V_D=0\), all positive source sites lie in \(T\), so \(h=\rho_T=1\); no quotient or inside law is needed. This is the valid extension of the NA calculation. Its collision is the larger event in SPC11, not the old native collision. A guessed higher power of \(a_T\) would have the wrong complete-record weight.

For each fixed \(T\), the credited HP/NP deterministic positive-source comparison gives \(\mathscr P_G(T)/V\le h(T)\). Use \(A_\beta\subset T\), then average under the original \({\bf Q}\), apply concavity to SPC13, and use SPC12:
\[
 \boxed{\quad
 b_G\le 2(\delta+\varepsilon_T)-(\delta+\varepsilon_T)^2
 \le 2\delta+2\varepsilon_T.
 \quad}
 \tag{SPC14}
\]
All averages use the same first pair of currents. In particular
\[
 \delta+p[2(\delta+\varepsilon_T)-(\delta+\varepsilon_T)^2]
 \ge \frac p4\kappa_U,\qquad
 (1+2p)\delta+2p\varepsilon_T\ge\frac p4\kappa_U.
 \tag{SPC15}
\]
No estimate making \(\varepsilon_T\) small, or giving it a positive scale-uniform lower bound, has been proved. SPC15 records exactly the additional event needed by this avoidance route.

## 5. Fixed real Gaussian scales and ordered limits

For the prescribed infinite critical free state, first fix finite source support and source marks, and exhaust free outer boxes. We use SP's adopted fixed-pair construction and NP §7's finite-component localization. Each pair \(n_1+n_2\) and \(n_1+n_3\) has finite marked components almost surely. At a fixed localization box, retain the first current's parity and positive support and the other two supports/parities needed by the respective events. Local finite-alphabet convergence gives the finite distribution; the escape probability for the two components is bounded by the sum of their two individual escape probabilities. This supplies joint tightness even though they share \(n_1\). No finiteness theorem for the component of the union of all three currents is used. The finite queried trace, \(A_\beta\), \(T\), and the events in SPC11 are then determined locally on the retained event.

For a fixed finite pin set, finite-spin marginal convergence and strictly positive limiting pin probabilities give convergence of \(\mathscr P_G(A)\). For a fixed finite trace, actual \(H_\beta\) is the same finite-edge deletion in each large box; its selected free covariances and finite pin marginals converge. The bounds \(0\le\mathscr P_G(A)/V\le1\), and localized finite families of traces/sets, pass the expectations by total variation/tightness. For a fixed window and desired \(h\le\min_U F_G\) in the limit, use the finite-box threshold \(h_L=\min\{h,\min_U F_{G_L}\}\), which is eventually positive and tends to \(h\). Capacity is continuous on the finite window's positive Gram matrix. The scalar inequalities SPC8 and SPC14–SPC15 and the event identity SPC12 therefore pass. We do not assign partition functions \(Z_G\) to an infinite graph: SPC13's displayed partition quotients are finite formulas, and its bounded comparison is what is passed.

At fixed real \(R>0\), use the full \(w_x=e^{-|x|^2/(2R^2)}\). Remove finite positive-source cutoffs **after** the outer limit. The ordered pair law changes by exactly \(1-V_{w^{(L)}}/V_w\); two independently selected pairs change by at most twice this quantity under the unchanged kernels. The uniform configuration bound \(\|X_w-X_{w^{(L)}}\|_\infty\le\sum_{x\notin\Lambda_L}w_x\) and projection contraction pass the target energies and fourth moments. This is a countable mixture of fixed-mark constructions, without a source-diameter-uniform localization rate.

After reaching that actual full source, translation invariance and evenness of \(g(y)=g(0,y)\) give an explicit deterministic potential lower bound. Set \(\lambda_R=\sum_yw_yg(y)\). Pair \(y,-y\) in the absolutely convergent sum:
\[
 F_G(z)=e^{-|z|^2/(2R^2)}
 \sum_y w_yg(y)\cosh(y\cdot z/R^2)
 \ge e^{-|z|^2/(2R^2)}\lambda_R .
\]
Thus on \(U_{R,a}=\{z:\|z\|_\infty\le aR\}\) one may take
\[
 h=e^{-3a^2/2}\lambda_R,\qquad
 \kappa_{U_{R,a}}=
 \frac{e^{-3a^2}\lambda_R^2}{V_R}
 E_{\mu_R}{\rm cap}_{G}(D_\beta\cap U_{R,a}).
 \tag{SPC16}
\]
This pays the original-\(G\) window potential bound at every fixed real \(R\), with no exponent hypothesis. At the infinite-state stage, SPC5 follows by the same fixed-pin/source limits and applies directly to the actual bad set; one need not interchange a strict threshold with an outer limit. Capacity minimization occurs on a fixed finite window with positive Gram matrix. The elementary capacity proof and the adopted SP infinite-state inequality give SPC8 with this \(h\).

Only now may \(R\) vary, including along the original same-SQ branch \(\delta_R\to0\). No rate for \(\delta_R\), positive lower bound for \(\kappa_{U_{R,a}}\), or estimate forcing \(b_{G,R}\) or \(\varepsilon_{T,R}\) to vanish is supplied. For example, a proved positive \(\kappa\) and vanishing \(b_G\) would contradict that branch by SPC8, but neither assertion is supplied by renaming the native set. The Gaussian-window identity does not turn volume, Newtonian capacity, or complete-cluster occupation into positive capture at the actual stopped pool.

## 6. Source credit and the precise remaining task

[SP] and its complete independent [P21 review] were read in full at the immutable pin listed below. Their original law, SP3 geometry, exact SP9–SP10 budget, and SP17–SP18 positive-cone bound are adopted, with authorship unchanged. The 71-LF [PC checkpoint] and complete RG/CAP manuscripts were read for the bad-potential capacity comparison and its prior limitations. SPC6–SPC8 replace PC's cardinality payment by the displayed actual hard-prediction charge; they do not assert that the charge has been paid.

The complete NI260/NIR245 and NA368/NA-review109 texts were read; NP finite §§1–4 and §7 and its review's corresponding finite/limit sections were reconstructed. NPR's stated native bridge was range-read. The ledger distinguishes these scopes from complete review claims. The original one-current native bound is retained as NP/NA/NI credit; our new conditional record is explicitly different.

DSS was freshly read from the official [v3 HTML](https://arxiv.org/html/2107.09243v3), finite setup/Theorem 1.1/Corollary 1.3 at renderer lines 45–84, and the full two proofs of Corollary 1.3 at lines 263–286. The version line is arXiv:2107.09243v3, 28 March 2022; a renderer template date is not a version change. This is not a fresh complete audit of the primary's Theorem 1.1 proof. Fixed-source critical current finiteness remains the explicitly adopted SP/NP input, not a new full-paper proof audit.

The unresolved quantitative task has two honest forms here: control \(E_\mu\mathscr P_G(A_\beta)/V\) in SPC8, or control the actual additional event \(\varepsilon_T\) in SPC15 together with the relevant stopped-pool capacity. Neither the old native initial energy nor the paid \(H_\beta\) prediction can be substituted for it. This work does not prove a positive capture/native/thermal floor, retained-boundary recovery, or the original non-Gaussian conformal scaling limit.

[SP]: https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md
[P21 review]: https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p21-stopping-interfaces.md
[PC checkpoint]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/137f717ec5b3e3f761a76a8d4878cbb13cc193de
