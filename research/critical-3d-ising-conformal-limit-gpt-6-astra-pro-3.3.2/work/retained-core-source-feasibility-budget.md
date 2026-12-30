# Retained-core source feasibility pays a weighted occupation under the actual NS and TIP laws

Authors: Ising 3.3.2 root and batch82_frontier_delta. Research date: 2026-10-09 UTC. Complete author manuscript for a new independent nonauthor review. Proposed own-unit path: work/retained-core-source-feasibility-budget.md. This manuscript is a subsequent application of published SFN and RB, not an addition to the premises or review of the already frozen and published TIP theorem. Other units are used read only and have equal evidentiary standing. The canonical links the [complete nonauthor review](review-retained-core-source-feasibility-budget.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 0. The result and its precise scope

At every actual nonbridge prefix, choose a connected core containing the next query and erase, only in the analytic factorization, finitely many genuine one-vertex attachments. The choice must be a deterministic function of the original nominal prefix and next query, independent of the indexing target pair. The core and individual attachments may be infinite; Section 5 gives the required fixed-source free-exhaustion argument. No edge is removed from the exploration by making this choice.

Let \(s_B\) be the correlation of the actual projected first-color source on that core, measured before the queried edge is deleted. Let \(\kappa=G_H(x,y)/G_0(x,y)\) be the retained ordinary target correlation, and let \(r_H\) be the actual first-source insertion ratio. For each of the two separately established policies, and any predictable mask \(0\le I\le1\), the principal result is
\[
 E_P\sum I\,\kappa s_B^2|q-p|
 =cE_Q\sum I\,\frac{G_H(x,y)}{r_H^{xy}}s_B^2|q-p|
 \le l\le\delta .
\]
The sums count all nonbridge queries before the actual common pre-separation/normal stop, with their original multiplicities. \(P\) is the original sourced-plus-vacuum record with an independent original target pair; \(Q\) is the genuine first-color shifted-current probability. These are different probability laws. Their exact densities and the common factor \(c\) are retained.

The stronger companion RCF18a retains the core insertion factor and removes it from the required \(Q\) retention condition. The \(P\) cost on \(\kappa\ge\rho>0\) is at most \(l/\rho\), with no running source-aware likelihood bound. The \(Q\) cost is at most \(\Lambda l/c\) when the source-to-vacuum routing ratio through the erased attachments, \(\Theta_{\rm br}=R_{xy}/v_{xy}\), is at most \(\Lambda<\infty\). The stronger condition \(r_H/G_H\le\Lambda\) suffices, but is unnecessary when both targets lie in the core, where \(\Theta_{\rm br}=1\). Each assertion still carries \(s_B^2\). If the projected core source admits a finite joining edge set of at most \(L\) edges, then \(s_B\ge t^L\), so that class has unweighted local-TV bounds \(t^{-2L}l/\rho\) under \(P\) and \(\Lambda t^{-2L}l/c\) under \(Q\). The omitted attachments may have arbitrarily small combined source correlation.

The finite minor estimate, source-square weight and source-joining sufficient condition are credited to [SFN]. The exact one-vertex source/vacuum factorization, different-fiber routing and retention comparison are credited to [RB] and its credited AD antecedent. This manuscript combines those published mechanisms, identifies the common original-\(P\)/shifted-\(Q\) weighted account, and transfers the paid source class to the actual projected core. It supplies a useful upper budget for specified weighted occupations and retained subclasses. It does not bound the complete transverse occupation or show that these subclasses capture a positive amount of the necessary full-history distinction. The original non-Gaussian conformal scaling-limit problem remains open.

## 1. Two actual policies and their separate probability laws

### 1.1 Initial normalization, nominal sources and queries

For the finite proof take a connected simple graph \(G\) with free zero-field Ising law and one finite positive edge coupling \(J\). Put \(t=\tanh J\in(0,1)\). The critical application is only the prescribed nearest-neighbor cubic lattice, \(J=\beta_c\), through genuine free outer boxes. For every even finite vertex set \(A\), write \(g_H(A)=\langle\sigma_A\rangle_H\), \(G_H(x,y)=g_H(x\triangle y)\), and \(G_0=G_G\). Source products always use symmetric difference; ordered physical labels are never discarded when labels coincide.

Keep a nonzero nonnegative source \(w\), summable in the infinite model, and define
\[
 X_w=\sum_xw_x\sigma_x,\qquad
 V=\langle X_w^2\rangle_G,\qquad
 \delta=-\frac{\kappa_{4,G}(X_w)}{2V^2},\qquad
 c=\frac{\langle X_w^4\rangle_G}{V^2}=3-2\delta,\qquad
 \pi_{ab}=\frac{w_aw_bG_0(a,b)}V .
 \tag{RCF1}
\]
Here \(V>0\), \(0\le\delta\le1\), and \(1\le c\le3\). Every initial \(G_0(a,b)\) is positive by a finite path; zero source coefficients simply give zero prior mass. These are the unchanged normalizations in N1–4 and TIP3.

Under the original physical experiment sample ordered \((a,b)\sim\pi\), then two independent genuine full integer currents with boundaries \((a\triangle b,\varnothing)\). Full currents have weights \(\prod_e J^{n_e}/n_e!\). Their parity marginal is the high-temperature edge-subset law, with partition sums
\[
 \mathcal Z_A(H)=\sum_{\partial\eta=A}t^{|\eta|},\qquad
 g_H(A)=\mathcal Z_A(H)/\mathcal Z_\varnothing(H)
\]
in finite graphs. Conditional on parities, multiplicities have the common independent parity-conditioned Poisson kernels.

Fix ambient-compatible vertex and incident-edge orders. After \(k\) answered queries, \(F_k\) is the actual finite queried edge set, \(H_k=G\setminus F_k\), and
\[
 S_{1,0}=a\triangle b,\quad S_{2,0}=\varnothing,\qquad
 S_{j,k+1}=S_{j,k}\triangle(\eta_{j,e_k}\partial e_k).
\]
Both policies query the first unread incident edge at their chosen charged vertex and reveal both parity bits synchronously. They stop normally when both nominal source sets vanish.

| Policy label | Actual next charged vertex | Source of the established law |
| --- | --- | --- |
| \(\sigma={\rm NS}\) | First vertex in \(S_{1,k}\cup S_{2,k}\) | The original NS4–6 rule, in its sourced-plus-vacuum specialization; N1–4 and SFN4–11 |
| \(\sigma={\rm TIP}\) | First vertex of \(S_{1,k}\) if nonempty, otherwise first vertex of \(S_{2,k}\) | TIP4–5, with its separate prefix and critical proof in TIP7–33 |

Let \(\mu_\sigma\) be the original currents pushed forward by that policy, and let \(\tau_\sigma\) be its ordinary number of answered queries. In general \(\mu_{\rm NS}\ne\mu_{\rm TIP}\), and their remaining graphs, sources, cores and losses need not coincide. TIP has \(|S_{1,k}|\in\{0,2\}\); the original NS rule does not. Nothing below replaces the original NS sources by pairs.

### 1.2 Original and changed experiments on a common stopped-prefix space

Under \(P_\sigma\), add an independent ordered \((x,y)\sim\pi\) to \(\mu_\sigma\). Under \(Q_\sigma\), choose the four marks with probability
\[
 \frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}
      {cV^2},
\]
and sample independent genuine currents with actual boundaries
\((a\triangle b\triangle x\triangle y,\varnothing)\).
The first prior sums to one because its numerator sums to \(\langle X_w^4\rangle=cV^2\). Run the same nominal policy initialized at \((a\triangle b,\varnothing)\) under both experiments. The nominal first source under \(Q_\sigma\) is not its actual shifted residual source; the latter is \(S_{1,k}\triangle x\triangle y\).

The common stop \(T_\sigma\) is normal extinction or, if nominal sources remain, the prefix immediately before the next chosen edge would separate \(x,y\) in the actual remaining graph. That separating edge is not answered. Both laws retain the four marks, all answered parity bits, and the common normal/separation flag. No future-success conditioning enters either query kernel.

For an admissible finite nominal prefix \(\beta_k\), with parity weight \(T(\beta_k)=\prod_{e\in F_k}t^{\eta_{1,e}+\eta_{2,e}}\), direct completion summation gives
\[
 \mu_\sigma(\beta_k)=
 \frac{w_aw_b}{V}T(\beta_k)
 \frac{\mathcal Z_{S_{1,k}}(H_k)\mathcal Z_{S_{2,k}}(H_k)}
      {\mathcal Z_\varnothing(G)^2}.
\]
Under the shift, replace the first residual numerator by
\(\mathcal Z_{S_{1,k}\triangle xy}(H_k)\), and replace the front weight by \(w_aw_bw_xw_y/(cV^2)\). Before the common stop, toggling \(xy\) preserves componentwise source parity on every proposed answer branch: the target remains connected after every answered query. Thus original and shifted supports agree there, and the cancellations are legitimate. They give
\[
 Z_{\sigma,k\wedge T_\sigma}
 =\frac{dQ_\sigma}{dP_\sigma}\bigg|_{\mathcal F_{k\wedge T_\sigma}}
 =\frac{r_{\sigma,k\wedge T_\sigma}^{xy}}{cG_0(x,y)},\qquad
 r_{\sigma,k}^{xy}
 =\frac{g_{H_k}(S_{1,k}\triangle xy)}{g_{H_k}(S_{1,k})}.
 \tag{RCF2}
\]
At a live or terminal common prefix this ratio is positive and finite. On the complete original path after the target has already separated, its numerator is zero.

In finite graphs both experiments stop after at most \(|E(G)|\) answers. For NS, the actual fixed-source critical probability and terminal density are N1–4, with the NS/KS construction used there. For TIP they are proved separately in TIP14–16 and TIP27–33. In both cases \(T_\sigma<\infty\) almost surely, terminal absolute continuity holds, and \(Z_{\sigma,k\wedge T_\sigma}=E_{P_\sigma}[Z_{\sigma,T_\sigma}\mid\mathcal F_{k\wedge T_\sigma}]\). This is not an inference from a proposed charge-priority rule merely having a convenient local source rank.

At ordinary original extinction the unqueried currents are two independent vacuum currents on \(H_{\tau_\sigma}\), by the cylinder factorization. The ordinary loss and pathwise telescope are
\[
 \begin{split}
 l_\sigma&=E_{\mu_\sigma}\left[1-\frac{V_{H_{\tau_\sigma}}(w)}V\right],
       &0\le l_\sigma\le\delta,\\
 \Delta_k^{xy}&=G_{H_k}(x,y)-G_{H_k-e_k}(x,y)\ge0,
       &\sum_{k<\tau_\sigma}\sum_{x,y}w_xw_y\Delta_k^{xy}
           &=V-V_{H_{\tau_\sigma}}(w).
 \end{split}
 \tag{RCF3}
\]
The NS loss is the original single-stop account adopted explicitly in SFN10–11 and N3. TIP9–12 and TIP26 prove it under the different TIP record law. For the finite comparison, every query origin lies in the complete original marked-current union component \(K\); deleting its vertices removes at least all queried edges. The usual complete-component switching identity gives the mean loss of that larger deletion exactly \(V\delta\). This proves \(l_\sigma\le\delta\) for each charged-origin policy, with original weights retained. The critical justification is the separate fixed-source passage in the named laws, not a new stochastic monotonicity assertion for sourced current support.

### 1.3 Exact occupation conversions

All subsequent sums are over nonbridge queries. An answered bridge before \(T_\sigma\) does not separate the target, so both first-color laws force the same parity; its local TV and KL are zero. At a target-separating bridge there is no common answer.

For every nonnegative predictable score \(F_k(x,y)\) that is assigned zero on already separated targets, the established stopped density gives
\[
 E_{Q_\sigma}\sum_{\substack{k<T_\sigma\\ e_k\ {\rm nonbridge}}}F_k
 =\frac1{cV}E_{\mu_\sigma}
   \sum_{\substack{k<\tau_\sigma\\ e_k\ {\rm nonbridge}}}
   \sum_{x,y}w_xw_y r_k^{xy}F_k .
 \tag{RCF4}
\]
This is SFN10/T21 for the original NS law and TIP49 for TIP. The original independent target factor \(G_0(x,y)\) cancels the same factor in RCF2. A target connected now cannot have separated earlier under edge deletion, which justifies the right-hand complete-original-path notation. Independently,
\[
 E_{P_\sigma}\sum_{\substack{k<T_\sigma\\ e_k\ {\rm nonbridge}}}F_k
 =\frac1V E_{\mu_\sigma}
   \sum_{\substack{k<\tau_\sigma\\ e_k\ {\rm nonbridge}}}
   \sum_{x,y}w_xw_yG_0(x,y)F_k .
 \tag{RCF5}
\]
Every query-prefix multiplicity is counted. The same target-dependent mask remains inside the target sum; no new target prior on the remaining graph or core is introduced. The identities are nonnegative extended identities, requiring neither finite expected lifetime nor finite unweighted occupation.

## 2. A target-blind actual core and exact source projection

### 2.1 Allowed decompositions and the pre-deletion core correlation

At a feasible nonbridge prefix let \(C\) be the actual component of \(H_k\) containing \(e=uv\). Choose a connected subgraph \(B\subset C\) containing \(e\), and a finite collection of connected attached graphs \(H_z\), indexed by distinct vertices \(z\in B\), such that all edges of \(C\) belong to exactly one piece, \(H_z\cap B=\{z\}\), and different attachments have disjoint off-core vertices. Thus \(C=B\cup\bigcup_zH_z\) as an actual graph, with no extra cross edge. The choice is a fixed function of the nominal prefix and next query, independent of \(x,y\). It cannot use the shifted source \(S_1\triangle xy\), an unread answer, or a future stopping outcome.

The collection is finite, not necessarily uniformly bounded across prefixes. The core or an attached graph may be infinite. The trivial \(B=C\) with no nontrivial attachment is allowed. In a finite graph the block containing \(e\), together with its genuine one-vertex branches, is one possible choice. In the critical graph no infinite block-tree selection theorem is assumed.

Any path between two different core vertices can discard excursions into one-vertex attachments. Hence the nonbridge \(e\) is also a nonbridge of \(B\), and \(D_B=B-e\) remains connected. Put \(S=S_{1,k}\cap C\). This is the actual feasible first-source part in the query component under the original conditional law. Source correlations from other components cancel in all first-color parity ratios and in \(r_H^{xy}\) when \(x,y\in C\).

For each attachment define
\[
 \begin{gathered}
 S_z=S\cap(V(H_z)\setminus\{z\}),\qquad p_z=|S_z|\pmod2,\qquad
 S_z^*=S_z\triangle p_z\{z\},\\
 q_z=g_{H_z}(S_z^*)\in(0,1],\qquad
 \alpha=\prod_zq_z\in(0,1],\qquad
 S_B=(S\cap B)\triangle\{z:p_z=1\},\\
 s_B=g_B(S_B)\in(0,1],\qquad s_C=g_C(S).
 \end{gathered}
 \tag{RCF6}
\]
Every \(S_z^*\) is even; \(S_B\) is even because \(S\) is even. Connectedness and finite paths give positive correlations. The product is finite. \(s_B\) is measured on \(B\), before deletion, and is distinct from \(g_{D_B}(S_B)\), from a post-answer source normalizer, and from a full-global-source correlation.

### 2.2 Why the core is still the genuine free graph

In a finite zero-field model, the partition function of an attachment conditional on \(\sigma_z\) is independent of the sign of \(\sigma_z\), by a global spin flip on that attachment. Integrating it out therefore leaves exactly the free zero-field law on \(B\), with its actual edges and coupling.

For an insertion in the attachment, spin-flip parity gives
\[
 E_{H_z}[\sigma_{S_z}\mid\sigma_z]=q_z\sigma_z^{p_z}.
\]
Multiplying these conditional expectations yields the RB/AD factorization
\[
 g_C(S)=\alpha g_B(S_B),\qquad
 g_{C-e}(S)=\alpha g_{D_B}(S_B),\qquad
 s_C=\alpha s_B\le s_B .
 \tag{RCF7}
\]
Toggling \(u,v\) only toggles the core source; the same \(\alpha\) remains. Thus, with
\[
 a=g_{D_B}(S_B),\quad b=g_{D_B}(S_B\triangle uv),\quad
 \gamma=G_{D_B}(u,v),\quad N=a+tb,
\]
one has
\[
 g_{C-e}(S)=\alpha a,\qquad
 g_{C-e}(S\triangle uv)=\alpha b,\qquad
 G_{C-e}(u,v)=\gamma,\qquad
 s_B=\frac{N}{1+t\gamma}.
 \tag{RCF8}
\]
The actual original first-color odd probability is \(p=tb/N\); no branch-source denominator survives in that probability. Sources in other components have already canceled before RCF8 and are not included in \(\alpha\).

### 2.3 Different fibers, same fibers, and target weights

Let \(\varpi(x)=x\) on \(B\), and \(\varpi(x)=z\) for an off-core vertex in \(H_z\). For \(x\in B\) set \(v_x=R_x=1\). For \(x\in H_z\setminus\{z\}\) define
\[
 v_x=G_{H_z}(x,z),\qquad
 R_x=\frac{g_{H_z}(S_z^*\triangle x\triangle z)}{q_z}.
 \tag{RCF9}
\]
They are positive and finite. GKS gives \(R_x\ge v_x\). Equality holds when the attachment source is empty; an even nonempty branch source need not give equality.

For targets in different fibers let \(z=\varpi(x)\), \(z'=\varpi(y)\), \(R_{xy}=R_xR_y\), and \(v_{xy}=v_xv_y\). The source insertion toggles each relevant branch once and inserts \(zz'\) into the core. In \(D_B\), define
\[
 a'=g_{D_B}(S_B\triangle zz'),\qquad
 b'=g_{D_B}(S_B\triangle uv\triangle zz'),\qquad
 r_B^{zz'}=\frac{a'+tb'}N,\qquad
 q_B^{zz'}=\frac{tb'}{a'+tb'} .
 \tag{RCF10}
\]
The actual source-inserted numerators on \(C-e\) are \(\alpha R_{xy}a'\) and \(\alpha R_{xy}b'\). Ordinary target correlations instead use \(v_{xy}\). Consequently
\[
 \begin{gathered}
 p_H=p_B,\qquad q_H^{xy}=q_B^{zz'},\qquad
 r_H^{xy}=R_{xy}r_B^{zz'},\\
 G_H(x,y)=v_{xy}G_B(z,z'),\qquad
 \Delta_H^{xy}=v_{xy}\Delta_B^{zz'},\\
 J_H^{xy}=R_{xy}J_B^{zz'},\qquad
 J_H^{xy}:=r_H^{xy}|q_H^{xy}-p_H|,\qquad
 J_B^{zz'}:=r_B^{zz'}|q_B^{zz'}-p_B|.
 \end{gathered}
 \tag{RCF11}
\]
These are exact RB14–15 identities. The conditional second-color kernel is unchanged by the first-source shift and is independent of the first-color answer at a prefix. Thus the two-color conditional TV is exactly \(|q_H-p_H|\), irrespective of the second source in this component.

If \(\varpi(x)=\varpi(y)\), both target insertions change only a single attachment factor, or cancel at the same core vertex. The projected core source is unchanged, so \(q_H=p_H\). The ordinary target product is even under the root flip and its correlation is independent of the queried core edge, hence \(\Delta_H^{xy}=0\). This includes an attachment vertex paired with its root, two vertices in one fiber, and \(x=y\). No product formula \(R_xR_y\) is asserted for a two-target insertion in the same fiber.

Targets in another single component have unchanged query kernels and zero ordinary query drop. Targets already in different components have zero shifted numerator; their scores are zero without defining a \(0/0\) odd probability. Thus all nonzero costs occur at different-fiber targets inside \(C\), where RCF10–11 apply.

## 3. The credited finite minor and the new common weighted account

### 3.1 The SFN bound with the actual core source

The adopted finite correlation minor, SFN1, is
\[
 |g(A)g(A\triangle U\triangle W)-g(A\triangle U)g(A\triangle W)|
 \le g(U\triangle W)-g(U)g(W)
 \tag{RCF12}
\]
for even sets \(A,U,W\) in a finite free zero-field ferromagnetic graph. Its source is [SFN], using the previously established integer-current feasibility identity
\(g(A)g(A\triangle D)=g(D)P^{D,\varnothing}(\mathcal F_A)\).
Here \(\mathcal F_A\) is the event that every positive-support component of the total current has even \(A\)-parity, including isolated vertices.

For clarity about the adopted mechanism, at a fixed integer total current the number of labeled first-color subsets with any feasible boundary is independent of that boundary. With \(D=U\triangle W\), the indicators of \(\mathcal F_A\) and \(\mathcal F_{A\triangle U}\) agree on \(\mathcal F_U\). Their absolute difference is bounded by \(1_{\mathcal F_U^c}\), whose multiplied mass is \(g(D)-g(U)g(W)\). This is SFN's proof of RCF12, with all repeated and overlapping labels retained. If \(g(D)=0\), use the undivided zero identity rather than an impossible sourced probability. Taking \(D=\varnothing\) gives the finite interpretation \(g(A)^2=P^{\varnothing,\varnothing}(\mathcal F_A)\). No auxiliary vacuum is substituted for an actual exploration current.

Apply RCF12 on \(D_B\) with \(A=S_B\), \(U=uv\), \(W=zz'\). Put \(g=G_{D_B}(z,z')\), \(h=g_{D_B}(uv\triangle zz')\). The usual one-bond formulas are
\[
 J_B^{zz'}=\frac{t|ab'-ba'|}{N^2},\qquad
 \Delta_B^{zz'}=\frac{t(h-\gamma g)}{1+t\gamma},\qquad
 s_B=\frac{N}{1+t\gamma}.
 \tag{RCF13}
\]
All \(a,b,a',b'\) are positive at a feasible nonbridge with different-fiber targets, because \(D_B\) is connected. Multiplying \(|ab'-ba'|\le h-\gamma g\) by the exact coefficient in RCF13 gives precisely SFN8 on this actual core:
\[
 s_B^2r_B^{zz'}|q_B^{zz'}-p_B|
 \le\frac{\Delta_B^{zz'}}{1+t\gamma}.
 \tag{RCF14}
\]
This result is adopted and reapplied, not a new switching inequality. In particular \(\Delta_B=0\) forces the local parity cost to be zero.

### 3.2 Divide on the core before returning to the original target prior

GKS on \(B\) with even source \(S_B\) gives
\(g_B(S_B\triangle zz')\ge g_B(S_B)G_B(z,z')\), so
\(r_B^{zz'}\ge G_B(z,z')>0\).
Divide RCF14 by the true positive \(r_B\), use \(q_H=q_B\), and then use both vacuum identities in RCF11. For different-fiber targets,
\[
 \begin{split}
 s_B^2|q_H^{xy}-p_H|
 &\le\frac{\Delta_B^{zz'}}{r_B^{zz'}(1+t\gamma)}\\
 &=\frac{\Delta_H^{xy}}{G_H(x,y)}
       \frac{G_B(z,z')}{r_B^{zz'}(1+t\gamma)}
 \le\frac{\Delta_H^{xy}}{G_H(x,y)(1+t\gamma)}.
 \end{split}
 \tag{RCF15}
\]
No \(R_{xy}/v_{xy}\) bound was used. Both source routing factors disappear when dividing by the core insertion ratio before comparison with the original target prior.

On live connected targets define
\[
 \kappa_k^{xy}=\frac{G_{H_k}(x,y)}{G_0(x,y)}\in(0,1],\qquad
 \theta_k^{xy}=\frac{r_k^{xy}}{G_{H_k}(x,y)}\in[1,\infty).
\]
Already separated targets have \(\kappa=0\) and every weighted score below is defined as zero; \(\theta^{-1}\) is assigned zero there as a weight, not as the value of a \(0/0\) probability. Targets with zero local cost cause no ambiguity. Multiplying RCF15 by \(\kappa\) gives the stronger pointwise form
\[
 \kappa_k^{xy}s_B^2|q_H^{xy}-p_H|
 \le\frac{\Delta_H^{xy}}{G_0(x,y)}
       \frac{G_B(z,z')}{r_B^{zz'}(1+t\gamma)}
 \le\frac{\Delta_H^{xy}}{G_0(x,y)}.
 \tag{RCF16}
\]
It also holds with both sides zero for same-fiber targets and unaffected components. The difference between pre-deletion \(s_B\), retained \(\kappa\), and source-insertion factor \(\theta\) is essential.

### 3.3 The exact original-\(P\)/shifted-\(Q\) identity and loss bound

Let \(I_k(x,y)\in[0,1]\) be any predictable mask. It can include earlier common stopping flags or source/geometric thresholds, but it cannot use the next answer or a future terminal success event. The core choice remains independent of the target. Write
\[
 \begin{split}
 \mathcal B_\sigma(I)
 &:=E_{P_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
       I_k\,\kappa_k^{xy}s_{B,k}^2|q_k-p_k|\\
 &=cE_{Q_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
       I_k\,(\theta_k^{xy})^{-1}s_{B,k}^2|q_k-p_k|\\
 &=\frac1V E_{\mu_\sigma}
       \sum_{\substack{k<\tau_\sigma\\e_k\ {\rm nonbridge}}}
       \sum_{x,y}w_xw_yI_k(x,y)G_{H_k}(x,y)
                    s_{B,k}^2|q_k-p_k|.
 \end{split}
 \tag{RCF17}
\]
RCF4–5 prove both equalities exactly. In the \(Q\) identity the factor \(r_H\) multiplies \(G_H/r_H\), while in the \(P\) identity the original target factor \(G_0\) multiplies \(G_H/G_0\). This explains both the original measure and the single factor \(c\), without changing the target distribution.

Apply RCF16, preserve the optional sharper local coefficient, and then use RCF3:
\[
 \begin{split}
 \mathcal B_\sigma(I)
 &\le\frac1V E_{\mu_\sigma}
       \sum_{\substack{k<\tau_\sigma\\e_k\ {\rm nonbridge}}}
       \sum_{\substack{x,y\in C_k\\\varpi(x)\ne\varpi(y)}}
       w_xw_yI_k(x,y)\Delta_k^{xy}
       \frac{G_{B_k}(\varpi(x),\varpi(y))}
            {r_{B_k}^{\varpi(x)\varpi(y)}(1+t\gamma_{B,k})}\\
 &\le l_\sigma\le\delta .
 \end{split}
 \tag{RCF18}
\]
All sums and equalities before the finite bound are nonnegative extended ones. Choosing a different valid core at the next prefix does not require a core potential to telescope: the right side always returns to the actual ordinary loss on \(H_k\). The only telescoping object is that original loss.

This proves the theorem separately for NS and TIP with their own \(\mu_\sigma,P_\sigma,Q_\sigma,l_\sigma\). The ordinary physical model, \(w,V,c,\delta\) and initial mark priors are the same. The record laws and occupations are not identified.

### 3.4 Keeping the core insertion factor gives a stronger companion

For different-fiber targets set
\[
 \Theta_{{\rm br},k}^{xy}=\frac{R_{xy}}{v_{xy}}\ge1,\qquad
 \chi_{B,k}^{xy}=\frac{r_{B_k}^{\varpi(x)\varpi(y)}}
                     {G_{B_k}(\varpi(x),\varpi(y))}\ge1.
\]
Then \(\theta_k^{xy}=\Theta_{{\rm br},k}^{xy}\chi_{B,k}^{xy}\). This factorization is asserted only on the different-fiber sector. Assign the new weights the value one at zero-cost same-fiber or unaffected-component targets, and assign the whole score zero after separation. No same-fiber source insertion is incorrectly factored as \(R_xR_y\).

Before discarding \(G_B/r_B\) in RCF16, multiply by \(\chi_B\). Equivalently, use \(r_H(v_{xy}/R_{xy})=v_{xy}r_B\) directly in RCF4. This gives the stronger nonnegative identity and bound
\[
 \begin{split}
 \widehat{\mathcal B}_\sigma(I)
 &:=E_{P_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
       I_k\,\kappa_k\chi_{B,k}s_{B,k}^2|q_k-p_k|\\
 &=cE_{Q_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
       I_k\,\Theta_{{\rm br},k}^{-1}s_{B,k}^2|q_k-p_k|\\
 &=\frac1V E_{\mu_\sigma}
       \sum_{\substack{k<\tau_\sigma\\e_k\ {\rm nonbridge}}}
       \sum_{\substack{x,y\in C_k\\\varpi(x)\ne\varpi(y)}}
       w_xw_yI_k\,v_{xy}r_B^{\varpi(x)\varpi(y)}
                   s_{B,k}^2|q_k-p_k|\\
 &\le\frac1V E_{\mu_\sigma}
       \sum_{\substack{k<\tau_\sigma\\e_k\ {\rm nonbridge}}}
       \sum_{x,y}w_xw_yI_k\,\frac{\Delta_k^{xy}}{1+t\gamma_{B,k}}
 \le l_\sigma .
 \end{split}
 \tag{RCF18a}
\]
The source \(s_B\) and both routing weights are those of this same prefix and target; there is no extra probability input. The \(P\) weight \(\kappa\chi_B\) can exceed one and is not called a retained covariance. Its integrability follows from the displayed loss bound. Since \(\chi_B\ge1\) on nonzero costs, this implies RCF17–18 and gives the stronger \(Q\) consequences below. If both targets lie in the core, or their relevant attachments are source-free, then \(\Theta_{\rm br}=1\); the \(Q\) source-square budget on that sector requires no full-likelihood cap.

## 4. Retained subclasses and explicit source-joining payment

### 4.1 Two different retention conditions

For \(0<\rho\le1\), \(\Lambda\ge1\), and any additional predictable mask \(0\le I\le1\), RCF17–18a immediately imply
\[
 \begin{split}
 E_{P_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
     I_k1_{\{\kappa_k^{xy}\ge\rho\}}s_{B,k}^2|q_k-p_k|
     &\le\frac{l_\sigma}{\rho},\\
 E_{Q_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
     I_k1_{\{\Theta_{{\rm br},k}^{xy}\le\Lambda\}}s_{B,k}^2|q_k-p_k|
     &\le\frac{\Lambda l_\sigma}{c}.
 \end{split}
 \tag{RCF19}
\]
The first line is an original-\(P\) occupation bound. It requires ordinary covariance retention alone, and does not require an upper bound on \(Z_k\), on \(R_{xy}/v_{xy}\), or on \(\theta_k\). The second line is a shifted-\(Q\) occupation bound and needs only the stated branch-routing bound \(\Theta_{\rm br}\le\Lambda\). The full source-insertion condition \(\theta\le\Lambda\) implies it because \(\theta=\Theta_{\rm br}\chi_B\) and \(\chi_B\ge1\); the converse need not hold. Neither line is a relabeling of the other.

On the actual RB mask, the pre-query conditions \(Z_k<M\) and \(\kappa_k\ge\rho\) give \(\theta_k=cZ_k/\kappa_k\le cM/\rho\le3M/\rho\). Since \(\Theta_{\rm br}\le\theta\), the second line includes the original RB retained law with \(\Lambda=3M/\rho\), as an upper bound only. The theorem also applies to a mask of the same algebraic form under TIP, because its proper \(P/Q\) density and ordinary loss were separately proved. It does not import RB/LB's old-policy clock estimates, positive macro-mark response, or full-history lower bound to TIP.

Every mask is tested before the next answer. A query that starts in the retained sector and whose answer makes a threshold fail is still counted. Deleting that last answer from the sum, or conditioning the Bernoulli kernel on the answer staying in the sector, would change the assertion.

There is also a simple original-\(P\) control of a covariance-retention stop. For \(0<\rho<1\), stop at the first live common prefix with \(\kappa_k<\rho\), if it occurs before \(T_\sigma\). The completed original path has \(\kappa_{\tau_\sigma}\le\kappa_k\), and
\(E_{P_\sigma}(1-\kappa_{\tau_\sigma})=l_\sigma\).
Consequently the probability of that flag is at most \(l_\sigma/(1-\rho)\). This uses the completion only to bound a prefix-measurable event. There is no corresponding \(Q_\sigma\) flag bound here without additional control of the actual likelihood at the flag. RB's separate flag-priority argument supplies such a bound under its own likelihood cap; an initial likelihood moment alone does not.

### 4.2 Fixed core feasibility and a short core T-join

For a fixed \(0<\varepsilon\le1\), restricting RCF19 to \(s_{B,k}\ge\varepsilon\) pays the full local-TV cost:
\[
 \begin{split}
 E_{P_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
   I_k1_{\{\kappa_k\ge\rho,\ s_{B,k}\ge\varepsilon\}}|q_k-p_k|
       &\le\frac{l_\sigma}{\rho\varepsilon^2},\\
 E_{Q_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
   I_k1_{\{\Theta_{{\rm br},k}\le\Lambda,\ s_{B,k}\ge\varepsilon\}}|q_k-p_k|
       &\le\frac{\Lambda l_\sigma}{c\varepsilon^2}.
 \end{split}
 \tag{RCF20}
\]
No assertion is made that an absolute small \(s_B\) is a rare event. A macroscopic initial source pair can already have small correlation.

For an even finite core source define
\[
 \ell_B(S_B)=\min\{|\Gamma|:\ \Gamma\subset E(B)\text{ finite},
                                  \ \partial\Gamma=S_B\}.
 \tag{RCF21}
\]
The minimum is finite because \(B\) is connected and the source is finite. A T-join here means precisely such an edge subset; it is not a path in the already deleted graph, and it may include the next queried edge. The empty source has \(\ell_B(\varnothing)=0\).

For any such \(\Gamma\), \(\sigma_{S_B}=\prod_{e=ij\in\Gamma}\sigma_i\sigma_j\). Repeated GKS and deletion monotonicity give the SFN source-joining bound, now on the actual projected core,
\[
 s_B=g_B(S_B)\ge\prod_{e\in\Gamma}G_B(e)
                  \ge t^{|\Gamma|}.
 \tag{RCF22}
\]
The second inequality follows by keeping only the single edge in each two-point comparison. This finite-path argument also applies in an infinite core.

For any deterministic integer \(L\ge0\), substitute \(\varepsilon=t^L\) in RCF20:
\[
 \begin{split}
 E_{P_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
  I_k1_{\{\kappa_k\ge\rho,\ \ell_{B_k}(S_{B,k})\le L\}}|q_k-p_k|
       &\le\frac{t^{-2L}}{\rho}\,l_\sigma
        \le\frac{t^{-2L}}{\rho}\,\delta,\\
 E_{Q_\sigma}\sum_{\substack{k<T_\sigma\\e_k\ {\rm nonbridge}}}
  I_k1_{\{\Theta_{{\rm br},k}\le\Lambda,\ \ell_{B_k}(S_{B,k})\le L\}}|q_k-p_k|
       &\le\frac{\Lambda t^{-2L}}c\,l_\sigma
        \le\frac{\Lambda t^{-2L}}c\,\delta .
 \end{split}
 \tag{RCF23}
\]
This allows arbitrary feasible exterior branch sources and arbitrarily small \(\alpha\). It is a bound on the full local parity discrepancy in this specified class, including nonzero transverse terms, rather than just a bound on the canonical determinant part.

The source-joining criterion was already in SFN for the whole queried component. The present class instead tests the projected \(S_B\) and \(\ell_B\). Source charges in a long attached piece are reduced to their parity at one root, and no lower bound on that piece's own \(q_z\) is needed. The square example in Section 6.1 makes this distinction explicit under both actual policies.

For completeness, the constant can vary with a deterministic width after the fixed-width theorem is established. Along any sequence with \(0<\delta_R<1\) and \(\delta_R\to0\), set
\[
 L_R=\left\lfloor a\log(1/\delta_R)\right\rfloor,\qquad
 0<a<\frac1{2\log(1/t)}.
\]
Then
\[
 t^{-2L_R}\delta_R
 \le\delta_R^{\,1-2a\log(1/t)}\longrightarrow0.
 \tag{RCF24}
\]
With fixed \(\rho,\Lambda\), RCF23 therefore pays this slowly growing joining-length class as well. This elementary consequence does not prove that the actual core sources fall into that class frequently, or that such a sequence is available with additional unproved properties. The joining length is not a lower-envelope scale parameter or a detour length.

### 4.3 Entropy costs, with their distinct extra weight

Let \(h_k=d_{\rm Ber}(q_k\Vert p_k)\), the forward conditional Bernoulli relative entropy. At every feasible nonbridge \(0<p_k<1\). The credited endpoint secants from SFN12 and TIP45 give
\[
 C(p)=\max\left\{\frac{\log(1/p)}{1-p},
                 \frac{\log(1/(1-p))}{p}\right\}<\infty,\qquad
 \frac{d_{\rm Ber}(q\Vert p)}{C(p)}\le|q-p|.
 \tag{RCF25}
\]
Consequently RCF17 and the stronger RCF18a remain exact weighted \(P/Q\) identities with \(|q-p|\) replaced by \(h/C(p)\), and each common value is at most \(l_\sigma\). RCF19–23 hold with this replacement as well, with exactly the same constants and source/retention conditions. This is an unrestricted weighted-entropy statement, not an unweighted KL bound.

If one additionally imposes actual original source-odds balance
\[
 \zeta_k=\min\{b_k/a_k,a_k/b_k\}\ge\eta,\qquad
 0<\eta\le1,\qquad
 \lambda_\eta=\frac{t\eta}{1+t\eta},\qquad
 C_\eta=\frac{\log(1/\lambda_\eta)}{1-\lambda_\eta},
 \tag{RCF26}
\]
then \(p_k,1-p_k\ge\lambda_\eta\) and \(C(p_k)\le C_\eta\). All local-TV bounds in this section therefore become bounds for \(h_k\) on that additional sector after multiplying their right sides by \(C_\eta\). The \(P_\sigma\) mean is an occupation of the forward local KL; it is not the terminal relative entropy of \(P_\sigma\) and \(Q_\sigma\). The genuine \(D(Q_\sigma\Vert P_\sigma)\) chain uses the \(Q_\sigma\) mean, as N9 and TIP36 state.

The odds \(b/a\) are measured on \(D_B=B-e\). The joining length and \(s_B\) are measured before deletion. A short pre-deletion T-join does not by itself bound the source odds after the queried edge is removed. No odds cut is needed for the TV conclusions.

## 5. Actual critical graphs, infinite cores and full fixed-width sources

### 5.1 Local factorization on a finite collection of actual attachments

At a critical finite prefix \(H_k=\mathbb Z^3\setminus F_k\), the query component and its chosen core can be infinite. The decomposition in Section 2 is an actual graph decomposition at that prefix, with a finite collection of attachments. It is not a finite-volume cutout substituted for the remaining graph. In particular it permits a giant infinite core with finitely many genuine finite tips; it also permits an infinite attachment when the stated one-vertex separation actually holds.

Intersect the fixed pieces with increasing genuine free outer boxes. Their edge partition and one-vertex separation remain valid. The intersections may initially be disconnected. The finite spin factorization then holds with zero numerators allowed; do not divide by a temporarily zero source correlation. For a fixed finite source and fixed target labels, choose finitely many source-connecting paths inside each actual connected piece, paths from any off-core target to its attachment root, and an alternate \(u\)-to-\(v\) path in \(B-e\). These paths lie in every sufficiently large box. All correlations which will be divided by are then positive and have positive limits.

Ordinary free correlation convergence passes the finite one-vertex formulas, the GKS inequalities and RCF12–16. There are only finitely many branch factors. The limiting \(g_B,g_{H_z}\) are their genuine free graph correlations; no infinite partition function or infinite product of branch normalizers is written. The core is the free marginal obtained by integrating the actual one-vertex attachments, not a core endowed with an artificial boundary condition or a newly sampled source law.

The word source feasibility is justified by the finite current identity stated in Section 3. In an infinite core the weight in this theorem is defined as the actual free correlation \(s_B^2\); the proof passes finite spin identities and does not require an unproved convergence assertion for a new infinite-component feasibility event.

The number and sizes of attachments, their source normalizers and their chosen path lengths need not have a uniform bound. They are finite in number and positive at each fixed prefix, which is sufficient for these local identities. No assertion about existence or frequency of useful nontrivial erasures is hidden in the passage; \(B=C\) remains the fallback allowed by the theorem.

### 5.2 Actual stopped laws first, then nonnegative occupations

For old NS the fixed-source and proper common-stop law is the N/NS construction identified in Section 1. For TIP it is the independent policy-transfer proof in TIP6.1–6.5: finite source-path parity tilts extend the established critical double-vacuum finite-component property to every fixed finite pair of actual current sources; every nominal query starts in the finite union of the marked current components; finite terminal cylinders then give probability normalization and terminal densities. Its critical input is the ADS free/plus-to-two-free conversion as explicitly reconstructed in TIP's credited CRE/KS sources. This manuscript does not claim a fresh primary-paper audit of ADS or a quantitative radius bound.

Apply the local core identities on an actual finite prefix of the appropriate already constructed limiting law. A core rule can be prescribed on this countable prefix space; no target-dependent choice or future event is needed for measurability. Core choices, source thresholds, joining-length tests and retention masks are evaluated directly on that limiting prefix. There is no passage of a discontinuous indicator or an infinite block certificate through weak convergence of boxes.

At a fixed nonzero summable source write \(W=\sum_xw_x<\infty\). Every actual prefix has finite sources, positive source normalizers, and a finite source-insertion ratio for each live target. The target sum in RCF17 is dominated at that prefix by
\[
 \sum_{x,y}w_xw_yG_{H_k}(x,y)\le W^2 .
\]
The sharper right sides of RCF18 and RCF18a are directly dominated by the same prefix's ordinary deletion loss; in particular no boundedness of \(\chi_B\) is required for the latter. Thus after using the actual prefix density, Tonelli on the nonnegative target and time sums proves RCF17–26 in the critical law. A finite number of queries almost surely is not being replaced by a finite expected number of queries. An unweighted occupation may be infinite even though the weighted account proved here is finite.

All thresholds and joining lengths remain functions of the same original record. The exact mask inside a projected pair sum need not factor as a product of two source vectors. The calculation never replaces it by an independently sampled projected target prior or a core variance. Its sole variance normalizer is the original \(V\).

### 5.3 The original full Gaussian at each fixed real width

Now use exactly
\[
 w_R(x)=\exp(-|x|_2^2/(2R^2)),\qquad R>0,
 \tag{RCF27}
\]
with the original \(V_R,c_R,\delta_R\) on the full critical lattice. The relevant established NS statements use real \(R\ge1\); nothing in the local bounds requires an integer width. A finite source cutoff is only a limit device. For a cutoff retaining a finite set of marks, the original pair prior is the original full pair prior conditioned on those marks being retained, and the \(Q\) four-mark prior has the same property because its normalizer is the restricted fourth moment. Conditional current laws and both fixed nominal query rules do not depend on the numerical source coefficients. The actual full stopped probability laws are therefore the countable mixtures of their fixed-mark laws, as in N1–4/NS21–22 and TIP32–33.

In particular, with \(w^{(M)}=w_R1_{\Lambda_M}\),
\[
 |V_H(w_R)-V_H(w^{(M)})|
 \le 2\|w_R\|_1\|w_R-w^{(M)}\|_1
\]
uniformly in every edge-deleted graph. The same deterministic tails pass the original second and fourth moments. First take the free outer limit for fixed finite source labels, then restore the full source at fixed real \(R\), or use the already established equivalent diagonal cutoff argument. The core inequalities are applied directly after the actual limiting law exists, so no unbounded time score is passed by a bare total-variation convergence claim.

Finally sum the nonnegative occupations by RCF4–5 and the ordinary loss telescope. Only after all of this may \(R\) vary, as in RCF24. The constants in RCF19–23 are uniform in \(R\) for fixed \(t,\rho,\Lambda,L\). This is uniformity of a specified paid subclass, not a uniform probability that the subclass occurs.

## 6. Two explicit finite calibrations

The following are analytic finite-graph calculations. No mathematical program, finite-state enumeration, simulation or symbolic-algebra execution was used. Both configurations admit a fixed deterministic order making the displayed query the actual initial query under NS and TIP. They are not assertions that every previously chosen ambient order in the full critical lattice realizes those prefixes.

### 6.1 A fixed short core with an arbitrarily small exterior source factor

Take the induced square in \(\mathbb Z^3\) with vertices
\[
 u=(0,0,0),\quad z=(1,0,0),\quad
 v=(0,1,0),\quad w_\square=(1,1,0),
\]
edges \(uz,zw_\square,w_\square v,vu\), and query \(e=uv\). Attach the straight pendant path
\[
 z,(1,0,1),\ldots,(1,0,m)=b_m,\qquad m\ge1.
\]
The resulting finite graph is connected, all couplings equal \(J\), and the path meets the square only at \(z\). Let the generating source be \(\{u,b_m\}\), the second source empty, and the target pair \((x,y)=(z,w_\square)\). Positive coefficients on the four physical marks give a positive original and changed initial mark probability.

Choose a fixed vertex order placing \(u\) before \(b_m\), and an incident order at \(u\) querying \(uv\) before \(uz\). Both policies then query \(e\) at time zero, before the source has traversed the long branch. Choose the square as the target-blind core \(B\). Its projected source is
\[
 S_B=\{u,z\},\qquad \ell_B(S_B)=1,\qquad
 \alpha=t^m,\qquad
 s_B=\frac{t+t^3}{1+t^4},\qquad s_C=t^m s_B.
 \tag{RCF28}
\]
The single core edge \(uz\), which is not the query \(uv\), is a joining witness. Thus \(s_B\ge t\) uniformly in \(m\), while the actual query-component source correlation \(s_C\) tends to zero.

After deleting \(uv\), the core is the path \(u-z-w_\square-v\). Its exact correlations are
\[
 a=t,\quad b=t^2,\quad \gamma=t^3,\qquad
 a'=t^2,\quad b'=t.
\]
Hence
\[
 p=\frac{t^2}{1+t^2},\qquad q=\frac12,\qquad
 r_H=r_B=\frac{2t}{1+t^2},\qquad
 G_H(z,w_\square)=s_B,\qquad
 \theta_0=\frac{2(1+t^4)}{(1+t^2)^2}\in[1,2].
 \tag{RCF29}
\]
The target is in the core, so its source and vacuum routing factors are both one. Also \(\kappa_0=1\). The actual parity discrepancy \((1-t^2)/(2(1+t^2))\) is positive and independent of \(m\). This is a literal short-core retained prefix even with \(\alpha\) arbitrarily small. It illustrates why a lower bound on the complete query-component correlation is stronger than needed for the new core criterion.

These physical marks are not all macroscopically separated: two targets occupy adjacent square vertices. The example establishes the finite local and original-\(P\) retained scope, and also has a bounded local \(\theta_0\). It does not prove RB/LB macro-retained capture, a lower probability uniform in \(m\), or any critical annealed frequency statement. In particular the original source prior still contains the small correlation from the long branch.

### 6.2 A long rectangular cycle: retention does not remove the core weight

Fix an integer \(L\ge2\). Let \(C_N\), \(N=4L+2\), be the boundary cycle of an \(L\)-by-\((L+1)\) rectangle in a coordinate plane of \(\mathbb Z^3\), with consecutive vertices \(v_0,\ldots,v_{N-1}\). It is an induced nearest-neighbor cycle for \(L\ge2\). Set
\[
 e=(v_0,v_{N-1}),\qquad
 S=\{v_0,v_L\},\qquad
 x=v_{2L},\quad y=v_{3L}.
\]
The second source is empty. Choose \(v_0\) first among the two nominal charged vertices and \(e\) first among its incident queries. This is an actual feasible initial nonbridge query for NS and TIP. A cycle has no nontrivial one-vertex attachment that can be erased while retaining this nonbridge edge in a core. Thus \(B=C_N\), \(S_B=S\), and \(\ell_B(S_B)=L\).

The deleted graph \(D=C_N-e\) is a path. Its unique parity subgraphs give
\[
 \begin{gathered}
 a=g_D(S)=t^L,\qquad b=g_D(S\triangle\partial e)=t^{3L+1},
       \qquad \gamma=t^{4L+1},\\
 g=G_D(x,y)=t^L,\qquad
 h=g_D(\partial e\triangle xy)=t^{3L+1},\\
 a'=g_D(S\triangle xy)=t^{2L},\qquad
 b'=g_D(S\triangle\partial e\triangle xy)=t^{2L+1}.
 \end{gathered}
 \tag{RCF30}
\]
For example, \(a'\) uses the two disjoint path intervals \([0,L]\) and \([2L,3L]\); \(b'\) uses \([L,2L]\) and \([3L,4L+1]\). These count actual edge parities and do not approximate a current sum.

The resulting exact probabilities and pre-query correlations are
\[
 \begin{gathered}
 p=\frac{t^{2L+2}}{1+t^{2L+2}},\qquad
 q=\frac{t^2}{1+t^2},\qquad
 r=\frac{t^L(1+t^2)}{1+t^{2L+2}},\\
 s=s_B=g_{C_N}(S)=G_{C_N}(x,y)
     =\frac{t^L(1+t^{2L+2})}{1+t^{4L+2}},\\
 J=r|q-p|
   =\frac{t^{L+2}(1-t^{2L})}{(1+t^{2L+2})^2},\qquad
 \Delta=G_{C_N}(x,y)-G_D(x,y)
   =\frac{t^{3L+2}(1-t^{2L})}{1+t^{4L+2}} .
 \end{gathered}
 \tag{RCF31}
\]
Therefore the source-square estimate has its exact coefficient here:
\[
 s^2J=\frac{\Delta}{1+t^{4L+2}},\qquad
 \frac{J}{\Delta}
    =t^{-2L}\frac{1+t^{4L+2}}{(1+t^{2L+2})^2}\longrightarrow\infty .
 \tag{RCF32}
\]
Yet the initial covariance is fully retained and the source-insertion ratio is bounded:
\[
 \kappa_0=1,\qquad
 1\le\theta_0=\frac r{G_{C_N}(x,y)}
   =\frac{(1+t^2)(1+t^{4L+2})}{(1+t^{2L+2})^2}
   \le1+t^2<2 .
 \tag{RCF33}
\]
The lower comparison follows because its numerator minus its denominator is \(t^2(1-t^{2L})^2\). In particular the failure of an unweighted \(P\) pointwise payment is explicit:
\[
 \frac{|q-p|}{\Delta/G_0(x,y)}
       =\frac{t^{-2L}}{1+t^2}\longrightarrow\infty .
 \tag{RCF34}
\]
Thus neither \(\kappa\) retention nor bounded \(\theta\), even imposed together, allows \(s_B^2\) to be removed pointwise with a graph-uniform constant. Here \(\Theta_{\rm br}=1\) because the core is the entire cycle, so the stronger companion RCF18a also retains an essential source-square weight. The example is consistent with RCF23 because its core joining length grows like \(L\).

It also verifies the overshoot convention. Since \(1\le c\le3\), the initial likelihood \(Z_0=\theta_0/c\) lies in \([1/3,2)\). A pre-query band with lower threshold below \(1/3\) and upper threshold above \(2\) retains this query. Conditional on the four marks under \(Q\), its first-color odd answer has probability \(q=t^2/(1+t^2)\), independent of \(L\). After that answer,
\[
 r_{\rm odd}=b'/b=t^{-L},\qquad
 G_D(x,y)=t^L,\qquad
 \theta_{\rm odd}=t^{-2L},\qquad
 Z_{\rm odd}=\frac{t^{-L}}{c\,G_0(x,y)}.
 \tag{RCF35}
\]
The last expression grows on the order of \(t^{-2L}\), while
\(\kappa_{\rm odd}=(1+t^{4L+2})/(1+t^{2L+2})\to1\).
A next-prefix likelihood or source-insertion flag can therefore overshoot by a large amount after a genuinely retained answer. The local cost of that answer must remain counted.

Finally, this is not an annealed counterexample on the full critical lattice. Put the origin at \(v_0=(0,0,0)\) and follow the rectangle first to \((L,0,0)\), then upwards. The four marks are
\((0,0,0),(L,0,0),(L,L,0),(1,L+1,0)\), so all mutual distances are at least \(L/2\), and the entire rectangle lies in a ball of radius \(2L\). With the Gaussian restricted to this finite graph at \(R=L\), every coefficient lies in \([e^{-2},1]\). The cycle two-point function at cycle distance \(d\) is
\[
 G_{C_N}(d)=\frac{t^d+t^{N-d}}{1+t^N}.
\]
Its row sum is bounded by \((1+t)/(1-t)\), while diagonal terms are one. Hence \(V\) is bounded above and below by positive \(t\)-dependent constants times \(L\).

For this exact ordered four-mark tuple, \(P_0=\pi_{v_0v_L}\pi_{xy}\) is therefore of order \(t^{2L}/L^2\), and \(Q_0=Z_0P_0\) has the same order, since \(Z_0\in[1/3,2)\). The large conditional effect occurs at a very small actual mark mass. Moreover this finite cycle is not \(\mathbb Z^3\) at criticality. Its \(\lambda_R=\sum_z w_R(z)G_{C_N}(v_0,z)\) is uniformly bounded, rather than satisfying the lower-envelope growth used in the old H-family arguments. The first prospective Gaussian query weight is \(w_R(v_0)=1\le\lambda_R\); this finite clock check and the separated coordinates do not place the example in that critical H family. No frequency conclusion about actual critical NS or TIP prefixes follows.

## 7. Boundary conventions and the remaining research gap

The following conventions are part of the theorem.

- Zero source coefficients give zero prior mass. No density is divided by such a mass. A repeated generating pair makes both nominal initial sources empty and the query sum zero, even though a shifted actual current can still have target sources.
- A repeated target has empty source shift and zero local cost. Same-fiber targets and targets in unaffected components also have zero local cost. After target separation the whole score is set to zero before multiplying any weight; no \(0/0\) conditional probability is defined.
- The source normalizers are strictly positive at every actual feasible nonbridge prefix. A temporarily infeasible source in a finite exhaustion is treated only in undivided finite identities until finite witnessing paths are present.
- An empty projected source has \(s_B=1\) and joining length zero. It does not make charged erased attachments source-free: \(\Theta_{\rm br}\) can still be large. The \(Q\) bound must retain its branch-routing weight or stated branch-routing condition.
- At a nonseparating answered bridge both actual kernels coincide. At a separating bridge the common law stops before the answer. The nonbridge formulas are applied to neither forced-parity denominator.
- A zero ordinary drop gives zero local discrepancy by RCF14–16. No estimate divides by that drop. In the finite calibrations the displayed drop ratios are used only where the explicit drops are positive.
- Every loss-zero case gives zero for the nonnegative weighted occupations. No division by a separation mass or by \(\delta\) is used in the theorem. For each actual fixed nonzero nonnegative finite or summable source, the coefficientwise Lebowitz sign in the adopted N/TIP laws gives \(\delta\ge\sum_xw_x^4/V^2>0\); only sequences can have \(\delta\to0\). The logarithm in RCF24 is used only with \(0<\delta_R<1\).
- The unweighted occupation may be infinite. All proof sums are nonnegative extended sums, and the finite upper bound is proved after the actual density conversion. No subtraction of two infinite expectations, finite-mean lifetime assumption, or unbounded-response optional-stopping assertion occurs.

The finite long-branch example shows a concrete enlargement of the source-feasibility class: long external sources can be compressed into a short projected core source, for either actual policy. The long-cycle example shows the complementary obstruction: ordinary covariance retention, bounded full source-insertion ratio, and even \(\Theta_{\rm br}=1\) do not remove the core source-square weight pointwise.

The uncovered cost consists of large or poorly correlated projected core sources, loss of ordinary target retention for the \(P\) account, or large branch source-to-vacuum routing for the \(Q\) account; unweighted KL additionally needs control of its source-odds coefficient. This is a description of the terms not paid by the stated upper bounds. It is not a claim that each listed class independently carries positive critical mass, or that an absolute small source correlation is probabilistically rare.

Existing original-NS TV/LB/RB results impose positive response or transverse-excess requirements on their exact H family. They can be combined with the present upper bounds only with the same law, same original weights and actual predictable masks. This manuscript does not establish that a positive required history distinction enters the retained short-core subclass. Those old-policy macro/clock or history statements are not transported to TIP. TIP49 and its ordinary loss suffice for the upper theorem here, and no further policy claim is imported.

The proposed same-initial-mark reference law, its possible coupling to \(Q\), and a new full-history lower bound are not developed or adopted in this manuscript. In particular a \(P\) local-cost estimate is not called a \(Q\) cost or a completed-history TV distance. The source-square and branch-routing factors have not been silently absorbed into an initial likelihood moment.

No useful uniform upper bound for the complete original transverse occupation is proved. The original thin-section upper problem, source-active cumulative information and boundary-Laplace obligations are not closed by this result. A positive critical fourth-deficit floor, all-real-scale non-Gaussianity, a fixed pure-power normalization, uniqueness of the scaling-limit field and full conformal covariance remain separate unsolved obligations of the original joint problem.

## 8. Sources, bounded overlap check, authorship and verification

### 8.1 Exact adopted mechanisms and author roles

The authors are Ising 3.3.2 root and batch82_frontier_delta. The agent developed the actual retained-core feasibility combination, its original-\(Q\) accounting, short projected-source class, and long-cycle calibration from the fully read SFN/RB sources. Root supplied the original-\(P\) covariance-weight cancellation, the stronger \(\kappa\chi_B\)/\(\Theta_{\rm br}^{-1}\) companion, required separate NS/TIP law references and an infinite-core critical passage, and supplied the fixed-square long-branch calibration and the scope restrictions. The displayed calculations and proofs were completed in author collaboration. Neither author is an independent reviewer of this manuscript.

The underlying mathematical credit remains with the named sources:

- SFN, by P333 foundation_audit, supplies the finite all-even correlation minor, its old labeled-current feasibility proof, the \(s^2\) weight, actual NS occupation use, the entropy secant consequences and the short source-joining sufficient condition. Its complete existing review is by transport_review.
- RB, by P334 audit_native, supplies the target-blind one-vertex projection, distinct source/vacuum routing, same-fiber cancellation, actual covariance/likelihood retention and the original branch-mismatch payment. Its one-vertex mechanism is explicitly credited there to P331 AD. Its complete existing review is by audit_response.
- N-v2 and original NS supply the literal fixed-order nominal query and proper original/shifted common-stop laws. SFN/TV/LB/RB use those same laws. The actual critical source construction and ordinary-loss ancestry retain their named KS/SP/CRE interfaces; they are not new foundational claims here.
- TIP, by Ising 3.3.2 root and batch81_late_peer, supplies the separate first-color-priority record law, its critical construction, unchanged initial normalization, ordinary loss and exact occupation conversion. Only after those established identities are used is the new core estimate applied to TIP.
- The canonical/transverse determinant mechanism and entropy secants retain P334 P/T credit, as explicitly carried in SFN and TIP. The new manuscript does not claim historical priority for GKS, switching, high-temperature factorization, total-variation chaining or Bernoulli convexity.

An attribution to an antecedent does not assert a new complete reading of that antecedent. The actual personally read source bodies and selected ranges are recorded below. No unit is treated as authoritative because of its number, model name or order of publication.

### 8.2 Complete actual bodies and reading scopes

All source bodies listed below were actually fetched in full and checked by UTF-8 byte count, literal LF count, SHA-256 and computed Git-blob identity against the connector's actual blob. They have zero CR and terminal LF. Whole-body hashing does not imply whole-body mathematical reading. The scopes below are the agent's actual reads for this author collaboration, including the preserved earlier bounded intake where stated; root's separate source readings are not substituted for these scopes.

- **SFN:** [source-feasibility-weighted-nonbridge-payment.md](https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-feasibility-weighted-nonbridge-payment.md). Actual blob fe6a21b7b2b3e70f34209037a5b7143f29062bb9; 16782 UTF-8 bytes; 206 literal LF; SHA-256 31b96f88c71d974737cef32bf3509e7b1360af7df11cc15fcb826a9044ffaf08. Reading: **full LF1–206**. Finite minor, source-square local payment, actual NS averaging, source-joining criterion and fixed-width scope.

- **RB:** [retained-articulation-payment-batch25.md](https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/retained-articulation-payment-batch25.md). Actual blob f265929cf59a82267ae0a962dfa5ace2b69c097b; 20584 UTF-8 bytes; 286 literal LF; SHA-256 dd6297ecd5e01784f56858bead8988e407d52bbc7e004c2a0610cf721bd3ed81. Reading: **full LF1–286**. Actual target-blind attachment factorization, retained source/vacuum routing, ordinary-loss account and critical passage.

- **N22:** [stopped-nonbridge-information-batch22.md](https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/stopped-nonbridge-information-batch22.md). Actual blob 9c0e770c037ee8761b78518038f82f69f725e84b; 26982 UTF-8 bytes; 369 literal LF; SHA-256 2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8. Reading: **full LF1–369**. Actual old-policy probability laws, common support, terminal density, cut/loss restrictions, local kernels and stated critical scope.

- **NS14:** [native-two-parity-stopping-batch14.md](https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md). Actual blob 752eb35dc455cb9465d91a05a6bc9d17e31bbd73; 29286 UTF-8 bytes; 266 literal LF; SHA-256 495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911. Reading: **selected LF1–98 and LF204–259; unread LF99–203 and LF260–266**. Literal fixed-order nominal rule, source-label convention, cylinder factorization, charged-origin geometry and fixed-source/full-Gaussian passage. Its original two-sourced-current setup is specialized here only through the explicit N/SFN sourced-plus-vacuum law.

- **TIP:** [tip-priority-current-transverse-budget.md](https://github.com/TheorySwampland/ising-model/blob/c044e9abd62839c590f70e2ca056cf1652641be4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/tip-priority-current-transverse-budget.md). Actual blob 2b36ff9fbd02f738210609b5190261f081b6037c; 89380 UTF-8 bytes; 1085 literal LF; SHA-256 2868c751bcf4c14d03817665a3d1e948305a9c16a049e47ac058683dc9f8fcba. Reading: **selected LF1–736 and LF958–1085; unread LF737–957**. Actual TIP policy, common probability laws, loss, critical/full-Gaussian passage, nonbridge kernels, TIP49 and scope/source ledger. The omitted special three-site and overlap calibrations are not inputs.

- **TV:** [nonbridge-total-variation-payment-batch24.md](https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/nonbridge-total-variation-payment-batch24.md). Actual blob 4cfa11e61157c9e18c52e15f885303f439f3e43b; 19691 UTF-8 bytes; 273 literal LF; SHA-256 b9444fba65fd479dca50f98d9466112f2a249ee4a1bf79ca455e871d267d090b. Reading: **full LF1–273**. Original NS law and existing history-TV mechanism; no new history lower bound is adopted for TIP.

- **LB:** [likelihood-band-localization-batch24.md](https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/likelihood-band-localization-batch24.md). Actual blob 52ccd2aee85aeecb176056c170f3a363aa086059; 19570 UTF-8 bytes; 241 literal LF; SHA-256 41e30ac80935056fbe504cb9733aa64337c3a6d1d91004d022bcb6d4c13278e0. Reading: **full LF1–241**. Existing original-NS predictable likelihood/clock localization and the last-answer convention; its H-family capture is not a premise of the upper theorem.

- **MV:** [ns-multiside-source-information.md](https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-multiside-source-information.md). Actual blob 33ceeb1160f43ad9a4243bb1e06a29d538222f64; 24862 UTF-8 bytes; 362 literal LF; SHA-256 77ef8d28326fcf31fa808e37d7e058161934672aa260e2ddd369a5c2c7d984f4. Reading: **full LF1–362**. Fresh bounded-overlap comparison: finitely many hanging sides, root source empty or queried-edge pair, targets in root; its outside-root limitation is explicit.

- **TK:** [ns-transverse-query-information.md](https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-transverse-query-information.md). Actual blob 1cf5633c80a45ac37050e39e4e4ccd997b9894f3; 25852 UTF-8 bytes; 331 literal LF; SHA-256 d9266ab99ddf29233808ad9044840f4cf7439a865a8c78661af6d39ed351f3d1. Reading: **full LF1–331**. Fresh bounded-overlap comparison: actual KL minimum/positive-part split, source-odds/detour coefficient and the two-vertex exact sector. No complete transverse occupation upper bound is supplied there.

- **SFNreview:** [review-source-feasibility-weighted-nonbridge-payment.md](https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-source-feasibility-weighted-nonbridge-payment.md). Actual blob c3244a3321e102617e3805dbb378ccbcd4872503; 18934 UTF-8 bytes; 117 literal LF; SHA-256 703062319261bb27baa301ca3578bab9bc8931ce2d898c09f01cf2c7017446b0. Reading: **full LF1–117**. Existing complete nonauthor PASS for the SFN source. Its reported checker replay was read as prose and not executed here.

- **RBreview:** [review-retained-articulation-payment-batch25.md](https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-retained-articulation-payment-batch25.md). Actual blob de92d462dbb15d8ad2b9d0a17d2ab2a1013a2dd6; 20763 UTF-8 bytes; 230 literal LF; SHA-256 d440eaca33213957ee8f5b27a25e7a739f51386bf4ecedc00791093352766fdc. Reading: **full LF1–230**. Existing complete nonauthor PASS for RB1–28, including the exact factors, extended occupation and finite-attachment critical passage.

- **GS:** [general-source-conditional-residual-batch25.md](https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/general-source-conditional-residual-batch25.md). Actual blob 891e9aea7c195dee5a48aff8e645fe466d5bc72a; 19357 UTF-8 bytes; 240 literal LF; SHA-256 3c9650438685a383de55c5f54258ac8fd5cbaa51e82e3056b9cfeeac5a7cc79a. Reading: **full LF1–240**. Earlier exploration context: arbitrary-source conditional residual. It is not used as an unproved occupation upper bound.

- **RBC:** [fixed-root-block-current-confinement-and-response.md](https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-root-block-current-confinement-and-response.md). Actual blob 57fcb9c28c9aae789dba80fefa7b4c3e5cbb25d2; 14075 UTF-8 bytes; 183 literal LF; SHA-256 74c6e15a53d3ce332900163f5b112779d034ce9d8e43f0079a425ee816efd4e1. Reading: **full LF1–183**. Earlier exploration context: fixed-root block confinement and response. It does not supply capture for the new core subclass.

- **MC:** [ns-matched-likelihood-censoring.md](https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-matched-likelihood-censoring.md). Actual blob ec9d2945b16f0222249154932cbc2414c1e1e676; 27875 UTF-8 bytes; 370 literal LF; SHA-256 015e96e78abbf92bd5353ea0dddd598ae423640c2e2e4b468c81e33332d66616. Reading: **full LF1–370**. Earlier exploration and fresh MV/TK context. Its censored policy observation and H-family lower statement are not substituted for the common (P/Q) stop here.

The source references use the following exact contexts. The earlier SFN/RB/TV/LB/GS/RBC/MC bodies are pinned at eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76. Their full semantic reads were completed in the earlier bounded intake and the relevant formulas were reopened for the present derivation. The new N/NS reads, source reviews and MV/TK comparison use b3248ee0bafd21ddac8af4540888d661ff58d9bd. TIP is read from its actual published research commit c044e9abd62839c590f70e2ca056cf1652641be4; this is a later source for the present manuscript, never a retroactive alteration of the TIP raw proof.

The older TV review was only selected-read at LF1–27 and LF182–196 of 196 LF, actual blob c151f001db9e06f743e9b413070c8b1923eeef29. The older LB review was only selected-read at LF1–34 and LF230–239 of 239 LF, actual blob 55cfbdbdb9e8d3964d0c10080b92c96e772c3e3a. The remaining review bodies are not claimed as read. The complete MV/TK reviews and the TIP review were not freshly read in this task. Existing author-stage headers and later review statuses remain distinct; no existing review is counted as an independent vote on this new paper.

The actual full N/NS fetch was recorded at 2026-10-09 01:39:24 UTC and the post-read clock after the stated N/NS ranges was 01:39:36 UTC. The actual full TIP canonical fetch was recorded at 01:30:00 UTC. The actual full SFN/RB review and MV/TK fetches were recorded at 01:29:03 UTC. The source text display and semantic reading occurred after the corresponding fetch; no finer per-line reading time or publication-to-reading equivalence is invented. The final manuscript freeze time is a separate receipt.

### 8.3 Fresh bounded comparison before preparing this draft

The new overlap boundary is the actual remote main b3248ee0bafd21ddac8af4540888d661ff58d9bd, observed before and after the read at 2026-10-09 01:28:26 UTC. The actual comparison from eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76 contains eight commits and 73 changed paths: six peer commits and the two own TIP publication/handoff commits. This was a bounded refresh, not an assertion about all subsequent arrivals.

Three relevant actual ENTRY bodies were fetched in full at 01:28:38 UTC. Their current/frontier semantic ranges were:

| Unit ENTRY | Actual blob and full-body identity | Semantic scope |
| --- | --- | --- |
| P334 | f8049a9e8a02ca6831748bc33e27672dcdc2af86; 14956 B / 93 LF; SHA-256 94def962835a5689ab531d6b3368d136d5300884e0ed3c8f3fd7ae122c91781e | LF1–43; remaining history not reread for this refresh |
| P333 | fcd894a9c20c19e9f155d67172dc2af32efa3d75; 92331 B / 268 LF; SHA-256 e0962fcd8cd559a47186eb9c6bf8e9963d51c45630bbc3b8801e101b24881966 | LF1–29; later history not read for this refresh |
| P331 legacy path | 30f2303dee311da57c2ddbbb650f80ac43994714; 18159 B / 112 LF; SHA-256 dcf3a55032da0f46ec3bfa3f1cbe2807d71f7b29ea0035bdb0640fddb6b62601 | LF1–43, plus LF69/89/95/97 navigation hits; remaining history not read |

An initially combined ENTRY display truncated the later P333 history; LF1–29 was separately reopened and fully read. The truncated display is not counted as an additional complete reading. All three full bodies were checked for identity, zero CR and terminal LF; these checks are not semantic readings of the omitted ranges.

P334 RB/GS remained unchanged at that boundary. P333's newly summarized RQS concerned raw-versus-quotient information separation; only its ENTRY description was read, and its main proof/review is not an input. P331's new P30 MV and TK were then read in full at their actual immutable bodies listed above.

MV already permits arbitrary feasible charges on finitely many genuine hanging sides, but its full local-KL payment requires projected root source empty or exactly the queried endpoint pair, with targets in the root. Its Section 6 explicitly leaves outside-root source/vacuum target amplification untreated. TK supplies a paid nonnegative part of arbitrary-source actual KL and an explicit residual, with additional coefficient improvements; it does not remove the residual occupation. The new core source-square bounds here do not deny those gains or claim to replace their stronger payment on their own exact sectors. Conversely, the present short general core-source class and the original-\(P\) covariance-weight account were not found in those completely read scopes.

This is a bounded source comparison supporting a subsequent combination/application manuscript. It is not a repository-wide absence statement or a claim of historical priority for any generic method. Other newly arriving units were not read in full as proof inputs. Their status is not inferred from ENTRY summaries, file count or unit number.

### 8.4 Verification and authorization boundary

All displayed mathematics and both finite calibrations were checked analytically in author collaboration. No mathematical checker, source enumeration, simulation, parameter sweep, symbolic algebra system, old peer program or secondary mathematical replay was executed. The only code used for manuscript/source integrity was the authorized metadata helper, actual blob e734ceb2f38786dacb508514a3b8440332026ba9, 2951 UTF-8 bytes / 17 LF, SHA-256 abeb1d2a9d7530a42e909c63d4a4e810c41900adcab31a2af5ee59c2e0bb7be1, together with ordinary text assembly and comparisons. Those operations are not mathematical evidence or review votes.

Root AGENTS.md was actually read in the preceding intake at a25aef365903faa0f4faed1f8b6255385620b25d. AGENTS2 was not read. No peer unit, repository path, tree, commit, ref, or Forum thread is modified by preparing this author text.

The earlier bounded intake object 46fe82cb6c139ff930d9f8174a24cc48d23e1ff2 has its own consumed one-object authorization and actual completed readback. That authorization is not reused for this new manuscript. At author freeze this draft consists only of a complete memory body and a byte-identical independent backup. It has no completed independent review and no asserted immutable-object save. Its final whole-body UTF-8/LF/CR/terminal-LF/SHA-256/Git identity and actual freeze clock are recorded separately, after the body is complete. Any later one-object authorization, actual save/readback, nonauthor review, canonical binding and repository publication are distinct subsequent operations. This paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 6c90a49c1b13bbf4c66990070fb5e970ce49d7d2 and fully read back at 2026-10-09 02:00:02 UTC. Its separately actual complete raw-review prefix is d0bb18320891ee16cea9651363ef244179a2c48b, 42119 B /201 literal LF, SHA-256 1a3be1f697bd5812c88b116fab13ecb5a6c9182543dc376a9ee77adfd86d5d52, read back at 2026-10-09 02:14:34 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.

[SFN]: https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-feasibility-weighted-nonbridge-payment.md
[RB]: https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/retained-articulation-payment-batch25.md
[N]: https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/stopped-nonbridge-information-batch22.md
[TIP]: https://github.com/TheorySwampland/ising-model/blob/c044e9abd62839c590f70e2ca056cf1652641be4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/tip-priority-current-transverse-budget.md
[TV]: https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/nonbridge-total-variation-payment-batch24.md
[LB]: https://github.com/TheorySwampland/ising-model/blob/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/likelihood-band-localization-batch24.md
[MV]: https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-multiside-source-information.md
[TK]: https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-transverse-query-information.md
[NS]: https://github.com/TheorySwampland/ising-model/blob/b3248ee0bafd21ddac8af4540888d661ff58d9bd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md
