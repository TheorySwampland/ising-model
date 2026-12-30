# Source response height and a cycle obstruction

> Adopted in Ising 3.3.3 batch 86 after the complete independent nonauthor [review](../../../../../quotient-and-source-payment/ra/history/sources/review-source-response-height-and-cycle-obstruction.md). The frozen author body, including its historical pending-review statement, is unchanged; removing published LF3–4 recovers the exact 325-LF original. [Provenance and open critical height](../../../../../response-height-cycle-source-audit.md).

Ising 3.3.3 — author current_six_degree_continuation, 2026-10-08 UTC. New continuation after the frozen XC review and the separate P23 intake. This manuscript is a new proof, not a recovery or modification of an earlier file. Root posed the response-amplitude question and requested the complete original-mixture and geometric scope; the derivations below are this author's. Independent review is pending.

The first result is an explicit height criterion for converting XC's positive weighted clock mass to an event of positive probability in the **same original experiment**. Its critical height hypothesis is still unproved. The second result rules out obtaining that hypothesis merely from bounded initial response and strong localization of the original complete current component: an exact family of induced cubic cycles has both, while its cumulative first-color response is not uniformly integrable. The source in that family is supported on two adjacent vertices. The family is not the full Gaussian critical-lattice experiment and has neither a vanishing fourth deficit nor XC's macroscopic pair separation.

## 1. The unchanged response process

Use the original synchronous NS experiment of [SP] and [SE]: on a finite connected free graph with uniform finite coupling \(J>0\), put \(t=\tanh J\), choose ordered physical marks with probability
\[
 \pi(a,b)=\frac{w_aw_bG_G(a,b)}{V},\qquad
 V=\sum_{x,y}w_xw_yG_G(x,y),\quad 0\ne w\ge0.
 \tag{RHC1}
\]
Sample independent currents with sources \((a\triangle b,\varnothing)\). At the first charged vertex, query both colors on its first unread incident edge. All vertex and edge orders are fixed before sampling. Stop when both residual source sets vanish. No new vacuum is sampled during a prefix. Integer multiplicities, unused vacuum loops, and labels with \(a=b\) remain in their original law.

Let \(H_k\) and \(S_k=S_{1,k}\) be the actual remaining graph and first-color residual source immediately before query \(k\). For parity partitions and the full, unchanged target \(w\), set
\[
 \mathcal Z_S(H)=\sum_{\partial\eta=S}t^{|\eta|},\qquad
 N_S(H;w)=\sum_{x,y}w_xw_y\mathcal Z_{S\triangle x\triangle y}(H).
\]
On every actual prefix \(\mathcal Z_{S_k}(H_k)>0\). Define
\[
 z_k=\frac{N_{S_k}(H_k;w)}{V\mathcal Z_{S_k}(H_k)},\qquad
 a_k=\frac{\mathcal L_{1,k}}V,\qquad
 A_n=\sum_{k<n}a_k,\qquad A=A_\tau=\frac{\mathcal X_1}V.
 \tag{RHC2}
\]
Freeze \(z_k=z_\tau=V_{H_\tau}(w)/V=:v\) and \(a_k=0\) after stopping. In particular \(0\le v\le1\). The source-inserted \(z_k\) is not a variance under a positive spin probability measure.

In infinite volume the definition uses only the correlation ratio from [KS] (KS2):
\(z_k=V^{-1}\sum_{x,y}w_xw_y g_{H_k}(S_k\triangle x\triangle y)/g_{H_k}(S_k)\).
No infinite parity partition sum is assigned a value. The finite edge-deleted free correlations and the positivity of the feasible denominator are those of KS §2.

The edge partition recurrence, including shifted numerators on originally infeasible branches, gives the already established [SE] (SE3–5) identity
\[
 E[z_{k+1}\mid\mathcal F_k]=z_k-a_k,\qquad
 M_k=z_k+A_k\ \text{is a nonnegative martingale}.
 \tag{RHC3}
\]
The filtration includes the complete initial physical pair and the preceding query answers. All ratios above use the first color's actual residual sources; a nonempty source is never replaced by vacuum.

For the original critical lattice at each fixed real Gaussian scale \(R\), [KS] (KS7–11) supplies \(\tau<\infty\) almost surely and the no-loss equality
\[
 E z_0=E(v+A),\qquad
 E z_0=3-2\delta,\qquad EA=2-2\delta+E\ell\le2,\qquad
 0\le E\ell\le\delta.
 \tag{RHC4}
\]
Here \(\ell=1-v\) and \(\delta=-\kappa_4(M_w)/(2V^2)\). The finite connected-graph versions use finite optional stopping and the original complete-component deletion bound SP8. The critical statement first fixes the sources and target, takes true free outer boxes, restores the summable Gaussian at that fixed \(R\), and only then allows \(R\) to grow. No uniform-in-\(R\) tail estimate is contained in (RHC4).

Because \(M_k\to v+A\) almost surely and its nonnegative limit retains its expectation, (RHC4) implies uniform integrability of \(M_k\) in the **query index at this fixed law**. Consequently
\[
 E\!\left[\sum_{i\ge k}a_i\mid\mathcal F_k\right]
 =z_k-E[v\mid\mathcal F_k]\le z_k.
 \tag{RHC5}
\]
This conditional statement follows from the proved no-loss equality; it does not exchange the query-index limit with the source-scale limit.

## 2. A height budget for a predictable part of the original clock

Let \(0\le g_k^{xy}\le1\) be any nonnegative test measurable before query \(k\), including its ordered target marks. In particular it may be XC's good-clock test: its remaining-graph bridge, source mismatch, charged-origin location, and physical mark restrictions are all predictable. With [XC] (XC3)'s nonnegative per-target loss \(d_k^{xy}\), put
\[
 b_k=\frac1V\sum_{x,y}w_xw_y d_k^{xy}g_k^{xy},\qquad
 B=\sum_k b_k,\qquad
 \mathcal K_g(f)=E\sum_k b_k f_k.
 \tag{RHC6}
\]
Thus \(0\le b_k\le a_k\), \(0\le B\le A\), and \(EB=\mathcal K(g)\). The clock is a finite weighted measure, not a replacement probability on original records.

For \(1<p\le2\), the following concrete sufficient budget holds, allowing an infinite right side:
\[
 \boxed{\quad
 E B^p\le p\,\mathcal K_g(z^{p-1}).
 \quad}
 \tag{RHC7}
\]
Indeed, with \(T_k=\sum_{i\ge k}b_i\), the scalar inequality
\(T_k^p-T_{k+1}^p\le p\,b_kT_k^{p-1}\) telescopes to \(B^p\).
By (RHC5), \(E[T_k\mid\mathcal F_k]\le z_k\). Conditional Jensen applies to the concave power \(p-1\), and \(b_k\) is predictable. Tonelli proves (RHC7), also for countably many queries. No moment of the query count is used.

For the entire clock there is the more precise second-moment identity
\[
 2E\sum_k a_kz_k
 =EA^2+E\sum_k a_k^2+2E(Av).
 \tag{RHC8}
\]
It is an equality of nonnegative extended quantities. To see it, use
\(A^2+\sum_ka_k^2=2\sum_ka_k(A-A_k)\),
then (RHC5) with equality, and Tonelli. Since \(v\le1\), the last term is at most \(2EA\). This identifies the extra source-normalized height which a second-moment proof must pay. The identity alone supplies no new critical upper bound.

A height cutoff requires less than a moment hypothesis. For \(H>0\), write
\[
 B_H=\sum_k b_k\mathbf1_{\{z_k\le H\}},\qquad
 \varepsilon_H=\mathcal K_g(\mathbf1_{\{z>H\}}).
\]
Then
\[
 E(B-B_H)=\varepsilon_H,\qquad
 E B_H^2\le2H\,E B_H\le4H.
 \tag{RHC9}
\]
These statements retain the actual source \(w\), variance \(V\), original law, and actual remaining graph.

Here is an explicit positive-mass interface for XC. Suppose along the stated critical scale family its good clock satisfies \(EB\ge1\), as XC26 supplies on the hypothetical \(\delta_R\to0\) branch after fixing its geometric constants. If, for one fixed \(H<\infty\), a new estimate gave \(\varepsilon_H\le1/2\), then
\[
 E[B;\ A\le128H]\ge\frac14,\qquad
 P_\mu\{B\ge1/8,\ A\le128H\}\ge\frac1{1024H}.
 \tag{RHC10}
\]
Proof: \(EB_H\ge1/2\). By (RHC9), Markov for \(A\), and Cauchy–Schwarz,
\[
 E[B_H;\ A>L]\le
 (E B_H^2)^{1/2}P(A>L)^{1/2}
 \le\sqrt{8H/L}.
\]
Set \(L=128H\). Subtracting the contribution \(B<1/8\) and using \(B\le A\le128H\) proves the probability bound. The restrictions by the **completed** \(A\) in (RHC10) are made directly under \(\mu\); they are not inserted into the predictable first-kill identity.

For clarity, height tightness and response uniform integrability cannot be interchanged for free. Doob's nonnegative-supermartingale inequality and \(E z_0\le3\) give
\[
 \begin{aligned}
 \mathcal K_g(\mathbf1_{\{z>H\}})
 &\le E[B;\ B>L]+\frac{3L}{H},\\
 E[B;\ B>L]&\le\sqrt{8H/L}
       +\mathcal K_g(\mathbf1_{\{z>H\}}).
 \end{aligned}
 \tag{RHC11}
\]
For the first bound use
\(\sum_kb_k\mathbf1_{\{z_k>H\}}\le B\mathbf1_{\{\sup_kz_k>H\}}\);
for the second split \(B=B_H+(B-B_H)\), use (RHC9) and
\(P(B>L)\le2/L\).
Thus across a scale family the two tightness requirements are equivalent after their proper successive cutoff limits. In (RHC10) only a positive amount of clock at one fixed finite height is needed. Neither that positive amount nor full height tightness is proved here for XC's good clock.

## 3. The uncancelled source denominator

The unpaid factor can be displayed before any limiting argument. On a finite original live feasible prefix \(\beta_k\), put \(n(\beta_k)=\sum_{e\in F_k}(\eta_1(e)+\eta_2(e))\), \(S=S_{1,k}\), and \(T=S_{2,k}\). Its original probability is
\[
 \mu(\beta_k)=
 \frac{w_aw_b}{V}\,
 t^{n(\beta_k)}
 \frac{\mathcal Z_S(H_k)\mathcal Z_T(H_k)}
      {\mathcal Z_0(G)^2}.
 \tag{RHC12}
\]
This is the prefix version of SP2, before both residual source sets have vanished.

Let
\[
 D_k^g=
 \sum_{x,y}w_xw_y g_k^{xy}
 \sum_{\epsilon:\,\mathcal Z_{S\triangle\epsilon\partial e_k}(H_k\setminus e_k)=0}
 t^\epsilon\mathcal Z_{S\triangle\epsilon\partial e_k\triangle x\triangle y}
       (H_k\setminus e_k).
\]
Then \(b_k=D_k^g/[V\mathcal Z_S(H_k)]\). At this prefix its contribution to the height moment is exactly
\[
 \mu(\beta_k)b_kz_k^{p-1}
 =
 \frac{w_aw_b\,t^{n(\beta_k)}\mathcal Z_T(H_k)}
      {V^{p+1}\mathcal Z_0(G)^2}
 D_k^g\,N_S(H_k;w)^{p-1}
 \mathcal Z_S(H_k)^{\,1-p}.
 \tag{RHC13}
\]
For \(p=1\) the original source denominator cancels, as in the killed-source first-moment argument. For every \(p>1\) the displayed inverse power remains. In particular the second-moment integrand has one inverse \(\mathcal Z_S(H_k)\). A first-moment cancellation is therefore not itself a six-source or higher-moment estimate. No arbitrary-spectator cumulant sign or domination is used to remove this factor.

## 4. An exact induced-cycle family with bounded initial height

Fix \(0<t<1\); it may be exactly \(t=\tanh\beta_c\). Let \(C_N\) be a simple cycle with \(N\) vertices, choose an edge \(e_0=ab\), and put
\[
 w=\mathbf1_{\{a\}}+\mathbf1_{\{b\}},\qquad
 u_N=t^{N-1},\qquad
 g_N=G_{C_N}(a,b)=\frac{t+u_N}{1+t^N},\qquad
 V_N=2(1+g_N).
 \tag{RHC14}
\]
The same two supported physical vertices are used for every \(N\). Take a fixed preassigned order which selects \(a\) first when \(a,b\) are charged and selects \(e_0\) first there.

This can be realized with no change of coupling as a sequence of induced nearest-neighbor subgraphs of \(\mathbb Z^3\). For each integer \(L\ge2\), take the boundary lattice vertices of the rectangle \([0,L]\times[0,2]\times\{0\}\), retaining its induced edges. They form a cycle with \(N=2L+4\). Choose \(a=(0,0,0)\), \(b=(1,0,0)\). One preassigned order has \(a\) first and the edge \(ab\) before \(a(0,1,0)\), uniformly in \(L\). These are induced finite graphs at the critical coupling, not free outer boxes of the three-dimensional lattice.

There are only two odd-edge classes for each boundary on a cycle: vacuum has the empty set or the whole cycle; the boundary \(ab\) has the short edge \(e_0\) or its long complementary arc. Hence
\[
 \mathcal Z_0(C_N)=1+t^N,\qquad
 \mathcal Z_{ab}(C_N)=t+t^{N-1}.
\]
This also derives (RHC14) from the original integer-current law: each parity class has factor \((\cosh J)^N t^{|\eta|}\), and the common factor cancels in each conditional parity law. No integer-current support or multiplicity is discarded.

For a diagonal original ordered pair, \(\tau=0\), \(A=0\), and \(z_0=1\). The two diagonal pairs have total original mass \(2/V_N\). For either ordered off-diagonal pair,
\[
 z_0=\frac{2+2/g_N}{2+2g_N}=\frac1{g_N}\le\frac1t.
 \tag{RHC15}
\]
Thus the first-color initial response is uniformly bounded on **every original initial atom**. The initially vacuum color has height one as well.

Define \(E_N\) in the complete original mixture as follows: the physical pair is either \((a,b)\) or \((b,a)\); the first current's odd set is the long arc; and the second current's odd set is empty. Equivalently, after the fixed first query at \(e_0\), both queried parities are zero on an off-diagonal source branch. Conditional integer counts within those parity classes are unrestricted. The original event probability, including both ordered source orientations, is
\[
 \boxed{\quad
 \mu_N(E_N)
 =\frac{2g_N}{V_N}
   \frac{t^{N-1}}{t+t^{N-1}}\frac1{1+t^N}
 =\frac{2t^{N-1}}{V_N(1+t^N)^2}.
 \quad}
 \tag{RHC16}
\]

The first query is a nonbridge of \(C_N\), so its extinction loss is zero. On \(E_N\) the actual remaining graph is the long path of \(N-1\) edges from \(a\) to \(b\), with residual sources \((ab,\varnothing)\). The next queried edge is its endpoint edge at \(a\). It is a bridge of this **remaining graph**, and its deletion isolates \(a\). The first color is forced to be odd; its originally impossible even branch retains the two ordered target pairs \((a,b)\), \((b,a)\). Their shifted vacuum numerator is \(2\), while the original path source partition is \(t^{N-1}\). Therefore
\[
 \mathcal L_{1,1}=2t^{-(N-1)},\qquad
 z_1=\frac{2+2t^{-(N-1)}}{V_N}.
\]
After that query the two supported target vertices lie in different remaining components. Their cross insertion is infeasible, the response is exactly \(2\), and every later first-color extinction loss is zero. Other subsequent queries and their order do not alter this conclusion. Thus on the whole event
\[
 \boxed{\qquad A=\frac{2}{V_Nt^{N-1}}.\qquad}
 \tag{RHC17}
\]
This is a large martingale increase after the first, non-extinguishing query, followed by extinction at the second query. It is not an initial large response in the original endpoint mixture.

Combining (RHC16)–(RHC17) gives
\[
 \boxed{\quad
 E_{\mu_N}[A;\ E_N]
 =\frac4{V_N^2(1+t^N)^2}
 =\frac1{(1+t)^2(1+t^{N-1})^2}
 \longrightarrow\frac1{(1+t)^2}>0.
 \quad}
 \tag{RHC18}
\]
Meanwhile \(\mu_N(E_N)\to0\). With \(h_N^\star=t^{-(N-1)/2}\), (RHC17) exceeds \(h_N^\star\) for all sufficiently large \(N\), so (RHC18) disproves uniform integrability of \(A\). More precisely, for every \(p>1\),
\[
 E_{\mu_N}A^p\ge
 \frac{(1+t^N)^{p-1}\,t^{-(p-1)(N-1)}}
      {[(1+t)(1+t^{N-1})]^{p+1}}
 \longrightarrow\infty .
 \tag{RHC19}
\]
All statements are under the original unconditioned ordered-source mixture. The conditional branch is used only to compute its exact contribution.

There is also direct failure of a fixed amplitude truncation. A diagonal source stops at time zero. On an off-diagonal source, the first short-arc parity together with an empty vacuum gives first-query bits \((1,0)\), so the procedure stops immediately after a nonbridge query and \(A=0\). Therefore \(A>0\) requires a long first-color arc or a full vacuum cycle, and
\[
 P_{\mu_N}(A>0)\le t^{N-2}+t^N\le2t^{N-2}.
\]
For every fixed finite \(K\),
\[
 A\longrightarrow0\ \text{in original probability},\qquad
 E_{\mu_N}[A;\ A\le K]\le2K t^{N-2}\longrightarrow0,
 \quad\text{while }\liminf_N EA\ge(1+t)^{-2}.
 \tag{RHC19b}
\]
The small-probability assertion concerns the original endpoint mixture, not a response-weighted law.

## 5. Even the original complete component is uniformly localized

Let \(K_N\) be the full positive-union component of the original two integer currents containing the first physical source mark. It includes unqueried currents and singleton roots, not merely the exposed odd trace. It has a uniform exponential size moment in this family.

Call a parity configuration exceptional if, on an off-diagonal source branch, the first current uses the long arc or the vacuum current uses the full cycle; on a diagonal branch, call it exceptional if either vacuum uses the full cycle. Uniformly over the original source atoms,
\[
 P(\text{exceptional})\le2t^{N-2}.
\]
Outside this event all non-\(e_0\) edges are double even. Their positive-union indicators are independent Bernoulli variables with parameter \(p_{\rm pad}=t^2\), since
\(P(n_1=n_2=0\mid\text{both even})=\cosh(J)^{-2}=1-t^2\).
The edge \(e_0\) is forced positive on an off-diagonal branch. On diagonal branches, forcing it positive only enlarges \(K_N\).

For this enlarged component, let \(L_a,L_b\) be the lengths of consecutive open padding edges from the two ends of the long arc. Irrespective of whether those runs meet,
\(|K_N|\le2+L_a+L_b\), and
\(P(L_a\ge r),P(L_b\ge r)\le p_{\rm pad}^r\).
For every integer \(m\ge3\), the nonexceptional contribution to \(P(|K_N|\ge m)\) is at most \(2t^{m-2}\). The exceptional contribution is zero if \(N<m\), and at most \(2t^{N-2}\le2t^{m-2}\) otherwise. Hence
\[
 \boxed{\quad
 \sup_N P_{\mu_N}(|K_N|\ge m)\le4t^{m-2},\qquad m\ge3.
 \quad}
 \tag{RHC20}
\]
For example with \(c=\tfrac12\log(1/t)>0\),
\[
 \sup_N E_{\mu_N}e^{c|K_N|}
 \le t^{-1}+\frac{4t^{-1/2}}{1-\sqrt t}<\infty.
 \tag{RHC21}
\]
The displayed bound follows by summing the integer tail; optimizing it is unnecessary. Euclidean radius is bounded by the size of a connected nearest-neighbor component plus the fixed root displacement, so spatial exponential tightness follows as well.

The nonzero extinction targets lie at \(a,b\), and on \(E_N\) its charged origin is \(a\). Thus the positive non-UI contribution in (RHC18) already has all its physical clock marks and its charged origin in one fixed microscopic box. Both bounded initial height and uniform exponential localization of the **original complete current component** coexist with the failure of response UI. Its uniform integrability or any fixed moment of order greater than one therefore cannot be inferred merely from a uniform upper bound on a fixed polynomial moment of that component.

## 6. What this closes and what it does not

The cycle result excludes a general implication from bounded initial source response, local clock marks, or strong complete-component moment bounds to response-amplitude uniform integrability. It differs from the existing P23 ME32–33 long-path example: the latter places positive mass on an exponentially rare initial far-source density; the present example has the uniform atomwise bound (RHC15) and creates the large ratio only after a legal nonbridge query. This is a bounded comparison with those actual sources, not a repository-wide novelty claim.

The family keeps \(J=\beta_c\) if desired and is an exact induced cubic-current model, but its source is the two-point \(w\) in (RHC14), not \(w_R(x)=e^{-|x|^2/(2R^2)}\). Its deficit satisfies
\[
 \delta_N=\frac32-\frac2{V_N}
 =\frac32-\frac1{1+g_N}
 \longrightarrow\frac32-\frac1{1+t}>0.
 \tag{RHC22}
\]
The physical source and target pair separation is one, so the family does not satisfy XC's fixed positive macroscopic pair separation at growing Gaussian scales. The cycle domains also do not form a true free-box exhaustion of \(\mathbb Z^3\); no fixed-\(R\) KS limit is contradicted.

For the actual critical full Gaussian good clock, the unproved task is a finite-height positive mass such as \(\mathcal K_g(z\le H)\ge1/2\), or another direct bound paying the high-response part of (RHC13). Macro pair separation and the original geometry may matter there; this manuscript does not show that they remove the inverse remaining-source partition. FI's ordinary fixed-marginal finite-island bounds do not themselves estimate this clock-weighted quantity. Even a positive clock event would still need its stated interface to a retained prediction or another original non-Gaussianity witness.

## 7. The subsequently read 3.3.5 batch-18 interfaces

Before this new manuscript was frozen, all six batch-18 author/review objects were fetched and read completely at commit 2f7d2bc576685074d4002ebfeace05434dacd59c: SH 190 LF and its review 111 LF, ES 304 LF and its review 276 LF, TI 256 LF and its review 140 LF. The 1277-LF reading and exact file identities are recorded in the ledger. They supply existing results to distinguish, not additional independent-review votes.

[SH] combines P23's geometric first-kill bound with an existing local SQ covariance envelope. On that same SQ it excludes every sublinear selected-query horizon \(n_R=o(R)\) in the extinction-weighted measure, and on a vanishing-deficit subsequence leaves positive mass beyond a small fixed multiple of \(R\). It makes no unweighted original-record probability inference and gives no upper tail for the absolute response height.

[ES] proves the complete colored changed-experiment sector identity, beyond P23's four-mark marginal: first killing is the disjoint union of the two alternative pairing sectors and killed all-four-connected records. The latter have mass \(l/(3-2\delta)\), and the exact conditional-law TV error is \(l/(2-2\delta+l)\). It also proves that \(L_1/L_2\) escapes bounded thresholds in the explicitly extinction-weighted measure on a \(\delta\to0\) branch. These existing statements are not rederived or claimed here. That **ratio of color losses** is different from \(z_k=R_{1,k}/V\), from one absolute loss \(a_k\), and from the completed \(A\) in (RHC2). ES does not bound the height integrand (RHC13).

[TI] establishes an actual full-trajectory hard-native entropy trace, and separates it from the source-direction covariance integral, with its own exact product-spin counterexample. Its fresh-spin/native/Gaussian trajectory is not the P22 synchronous current history. Neither its positive microscopic entropy nor its finite benchmark is substituted for the original \(\mu\) in this manuscript. No statement about a universal transfer from microscopic information to the original source is being asserted anew here.

## Sources, reading and frozen boundary

[SP] is the complete original one-stop law and prediction budget. [SE] supplies the exact response recurrence and finite budgets; [KS] pays the original critical fixed-scale tail. These texts and their complete P22 review were fully read in the preceding XC audit. This continuation reread SP1–SP8, SE's source definitions and the full one-step recurrence, and all of KS. The full frozen XC author manuscript and its completed independent review were already reconstructed before this new derivation. No second review vote is being assigned to any of them.

The four P23 objects were independently fetched, hash-bound and fully read after the XC review freeze; their exact scope is recorded in the separate P23 intake and in this manuscript's source ledger. No P23 or batch-18 numerical checker, output, external primary paper, or unlisted ancestor was newly fetched or executed here. The cycle proof is symbolic; no numerical enumeration or mathematical testing program was run. The only computational operations are exact-string identity checking and authorized new orphan-blob persistence.

All earlier author manuscripts, reviews, their frozen metadata, peer paths, trees, commits, refs and Forum remain unchanged. This new author's frozen objects may be reviewed separately.

[SP]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md
[SE]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md
[KS]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md
[XC]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/b969cab94f66755a9c9ccb0e8ac2c3528c541c82
[ME]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-marked-extinction-localization.md
[FI]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-finite-island-retention.md
[SH]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/source-extinction-sq-horizon.md
[ES]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/source-extinction-pairing-separation.md
[TI]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/trajectory-information-source-gap.md
