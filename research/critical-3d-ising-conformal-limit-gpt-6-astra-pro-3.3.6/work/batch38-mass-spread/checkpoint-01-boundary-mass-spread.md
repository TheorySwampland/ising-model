# Boundary mass spread on the actual completed original law

**OWC research checkpoint, Ising 3.3.6, 2026-10-12 UTC. Sole author of the new mass-spread and weighted-transfer deductions: /root/noncollision_response_review. Root assigned the problem and scope, without supplying these deductions. Zero independent review votes.** All mathematics below is hand-derived. Earlier WE and other review or writing roles contribute no vote. The original critical non-Gaussian conformal-limit target remains **OPEN**.

The new lower criterion retains the collective mass of *all* exterior fragments touching the complete original root. It does not require two individual fragments of order \(\sqrt{V_R}\). If their total mass has that order and their squared masses do not concentrate in at most two fragments, a fixed part of the total pair mass has the root-compatible color. This is a pointwise two-color fact applied inside the actual conditional vacuum exterior. It gives an explicit original-model lower bound and a quantitative sufficient condition for transferring IRM's positive completed mass. The additional geometric condition is **not paid** by this checkpoint.

## 1. The unchanged experiment and the exact conditional field

Fix an original real radius \(R\ge1\). Use the critical free zero-field nearest-neighbor state on \(\mathbb Z^3\), the full Gaussian \(w_R\), original \(V_R,\lambda_R\), and the two independent ordered priors
\[
 \pi_R(a,b)\pi_R(x,y)
 =\frac{w_R(a)w_R(b)G_c(a,b)}{V_R}
  \frac{w_R(x)w_R(y)G_c(x,y)}{V_R}.
 \tag{OWC1}
\]
Only the first original current has source \(a\triangle b\); the second is originally vacuum. Both follow the actual nominal policy through ordinary completion. All physical repeated labels and the original source normalizers remain. The target marks do not become exterior sources when the full root is conditioned on.

Let \(K=K_a(n_1+n_2)\) be the finite complete positive-support root, and let \(\mathscr K\) retain the four marks, this complete root, both internal integer arrays, and the two zero arrays on its entire edge boundary. Put \(X_R=W_E/\lambda_R\) for the actual ordinary completed pool, including queried-zero endpoints. The genuine RPF completed density is \(j_R=j_R^\chi\) or \(j_R^{\min}\), with exactly its stipulated corridor/image, cap/guard, input late horizon and retained mask. An allowed extra parity-measurable mask may be retained. Write \(0\le j_R\le B\) and \(m_R=E_{P_R}j_R\).

RPF2 and RPF14 prove that \(j_R,X_R\) are \(\mathscr K\)-measurable. On every supported complete-root record, the original exterior currents are independent vacua on \(H_K=G\setminus K\). Denote by \(\mathcal B_{H_K}\) these two vacua with their actual raw-component colors and original internal augmentation. This notation specifies that joint law; it does not declare its graph marginal to be an ordinary one-replica FK measure, or its colors independent conditional on the augmented graph.

Set \(\eta=1-e^{-2\beta_c}\) and \(p=\tanh^2\beta_c\). They are respectively the original augmentation success probability and the genuine queried-padding probability. OSF3–6 define the actual unordered distinct-exterior-fragment mass \(\mathfrak M_K\) and establish
\[
 \mathcal C_R=\frac{2}{V_R}E_{\overline P_R}[j_RX_R\mathfrak M_K],
 \qquad \mathcal J_R\ge p^2\mathcal C_R.
 \tag{OWC2}
\]
The first identity and the lower criteria below also hold for bounded nonnegative \(\mathscr K\)-measurable \(j_R\). Transmission to the original scalar \(\mathcal J_R\) uses the narrower genuine RPF class just stated. No complete-root information is added to the observer.

## 2. What is background, and what is new here

For a fixed exterior realization \((q,\Omega_H)\), let \(\mathcal A_K\) be its distinct augmented components having at least one original lattice edge to \(K\). This is a finite collection, since \(K\) has a finite edge boundary, even if an exterior component has infinitely many vertices. For \(C\in\mathcal A_K\), write
\[
 d_C=\sum_{z\in C}w_R(z),\qquad
 n_C=|E(K,C)|\ge1,\qquad
 a_C=1-(1-\eta)^{n_C}\in[\eta,1].
 \tag{OWC3}
\]
The root color is fair and independent of this exterior realization. The edge-coin sets belonging to distinct components are disjoint. Consequently the elementary boundary/root-color average is
\[
 E[\mathfrak M_K\mid\mathscr K,q,\Omega_H]
 =\frac12\sum_{C<C'}1_{\{q_C=q_{C'}\}}a_Ca_{C'}d_Cd_{C'}.
 \tag{background}
\]
Here \(C<C'\) means each unordered pair once. This identity counts each component once regardless of how many of its cut edges succeed. It does not condition the completed density on later colors. RPF's original vacuum disintegration and OSF's definition supply the proof setting.

**Deduplication.** During this investigation root and /root/conformal_os_bridge reported that Bridge had independently saved this same saturation formula and the \(\eta^2\) contact comparison in a separate pending checkpoint. I had reached the same formula before that notification, but claim no new result or priority for it here. Bridge explicitly confirmed that the mass-spread criterion below was not developed in that checkpoint. The pending Bridge manuscript, its peer2 sources and its separate opposite-color comparison have not been read or adopted as theorem premises here; no verdict is inherited from the communication.

## 3. A pointwise collective lower bound, with no color independence

Define the total touching mass, its sum of squared fragment masses, and its signed sum by
\[
 S_K=\sum_{C\in\mathcal A_K}d_C,\qquad
 Q_K=\sum_{C\in\mathcal A_K}d_C^2,\qquad
 D_K=\sum_{C\in\mathcal A_K}q_Cd_C.
 \tag{OWC4}
\]
All three sums use the exterior graph *before* root-boundary augmentation. Expanding the two squares gives the exact finite-sum identity
\[
 \sum_{C<C'}1_{\{q_C=q_{C'}\}}d_Cd_{C'}
 =\frac{S_K^2+D_K^2-2Q_K}{4}
 \ge\frac{(S_K^2-2Q_K)_+}{4}.
 \tag{OWC5}
\]
For the last inequality, if \(S_K^2-2Q_K\ge0\), discard \(D_K^2\ge0\); otherwise use the nonnegative left side. No probability or averaging is used in OWC5. It is valid for every assignment of the two colors, including assignments favored by dependence in the actual exterior law.

The background identity and \(a_Ca_{C'}\ge\eta^2\) therefore prove
\[
 \boxed{
 E[\mathfrak M_K\mid\mathscr K,q,\Omega_H]
 \ge\frac{\eta^2}{8}(S_K^2-2Q_K)_+ .}
 \tag{OWC6}
\]
Define the deterministic free-hole functional
\[
 \Psi_R(K)=\frac1{V_R}E_{\mathcal B_{H_K}}(S_K^2-2Q_K)_+\ge0.
 \tag{OWC7}
\]
It depends on the finite vertex set \(K\), the original source and the fixed original interaction; it does not depend on which internal counts or marked endpoints gave that same root set. It is not an auxiliary query-root-current expectation. Conditioning first on \(\mathscr K\), then integrating the two original priors, yields the new actual-law lower bridge
\[
 \boxed{
 \mathcal C_R\ge\frac{\eta^2}{4}E_{P_R}[j_RX_R\Psi_R(K)],
 \qquad
 \mathcal J_R\ge\frac{p^2\eta^2}{4}E_{P_R}[j_RX_R\Psi_R(K)].}
 \tag{OWC8}
\]
In particular, the first expectation on the right is literally
\(\sum_{a,b,x,y}\pi_R(a,b)\pi_R(x,y)E_G^{a\triangle b,\varnothing}[j_RX_R\Psi_R(K_a(N))]\).
There is no additional \(G_c(a,b)\), target normalizer or mass division. The same \(j_R\) and original future occur on both sides.

## 4. A quantitative mass-spread event

Fix \(s>0\) and \(0\le\theta<1/2\), independent of \(R\). Let
\[
 \mathsf G_R(K)=\{S_K\ge s\sqrt{V_R},\quad Q_K\le\theta S_K^2\},
 \qquad g_R(K)=\mathcal B_{H_K}(\mathsf G_R(K))\in[0,1].
 \tag{OWC9}
\]
The event is evaluated in the true exterior vacuum/physical extension. Its definition uses the exterior augmented partition and mass but not the root color or the later boundary coins. Dependence of that partition on exterior colors is retained. The conditional probability \(g_R(K)\) is a deterministic function of the complete root set, used analytically rather than exposed to the observer or inserted as a new selector.

On \(\mathsf G_R\), \((S_K^2-2Q_K)_+\ge(1-2\theta)s^2V_R\). Hence
\[
 \boxed{
 \mathcal C_R\ge c_{s,\theta}E_{P_R}[j_RX_Rg_R(K)],\qquad
 \mathcal J_R\ge p^2c_{s,\theta}E_{P_R}[j_RX_Rg_R(K)],
 \quad c_{s,\theta}=\frac{\eta^2(1-2\theta)s^2}{4}>0.}
 \tag{OWC10}
\]
This permits the mass to be spread among many smaller components. Neither OWC9 nor OWC10 requires any individual \(d_C\ge t\sqrt{V_R}\) for a fixed \(t>0\). Thus this is a different sufficient event from OSF9's two specified macroscopic fragments. It does not assert that either event actually occurs with a uniform selected probability. The criterion is sufficient, not an if-and-only-if test for positive coalescence.

## 5. Exactly what is needed to transfer the already paid late mass

For any fixed \(x_0>0\), introduce two *actual original* costs
\[
 b_R^{\rm pool}=E_{P_R}[j_R1_{\{X_R<x_0\}}],\qquad
 b_R^{\rm spread}=E_{P_R}[j_R(1-g_R(K))].
 \tag{OWC11}
\]
These are unnormalized completed masses, not probabilities under a replaced future. Since \(0\le g_R\le1\), direct subtraction gives
\[
 E_{P_R}[j_RX_Rg_R(K)]
 \ge x_0[\,m_R-b_R^{\rm pool}-b_R^{\rm spread}\,]_+ .
 \tag{OWC12}
\]
Indeed restrict to \(X_R\ge x_0\), replace \(X_R\) there by \(x_0\), and bound the two excluded nonnegative masses by OWC11. Nonnegativity justifies the positive part. This step assumes no sign of a selection/geometry covariance. A sufficient unselected formulation, using only the already valid fixed bound \(j_R\le B\), replaces the two costs by \(B P_R(X_R<x_0)\) and \(B E_{P_R}[1-g_R(K)]\). No estimate for either unselected probability is asserted.

Combining OWC10 and OWC12 shows the precise additional payment that would turn the retained positive mass into a floor. On an already stipulated IRM collapse family with \(\liminf m_R\ge m_*>0\), it is enough to prove for fixed \(s,\theta,x_0\) that
\[
 \limsup_R\bigl(b_R^{\rm pool}+b_R^{\rm spread}\bigr)<m_*.
 \tag{OWC13: unpaid sufficient contract}
\]
Then the lower liminf of \(\mathcal J_R\) is at least \(p^2c_{s,\theta}x_0\) times that strictly positive margin. No existence of the collapse family, fixed thresholds satisfying OWC13, or new estimate for its costs has been proved here.

There is an exact branch version of the remaining question. Insert the nonnegative pre-color terminal score \(X_R\Psi_R(K)\) in RPF Section 8's fully stated old LPO6 completion expansion. For the minimum-hit choice, every original prefix weight, both priors, \(L_k\gamma_k\chi_k\), factor \(tH_{\rm aux}(m^{\rm aux}-M_0)_+/(\mathcal N\mathcal N')\), and original-heavy answer remains. The branch still draws the two actual residual source currents, retains the common second answer with its true source and magnitude, and completes the original ordinary future. Only the score is specialized. IRM's positive retained mass is that same expansion with score one; it supplies no lower bound for this new score. The auxiliary hit kernel does not generate \(\mathcal B_{H_K}\) or the completed root in the branch.

## 6. What the currently read inputs do and do not pay

IRM15–17 pay the bounded-sector original late mass, conditional on their exact fixed corridor/image and collapse assumptions. They do not give either term in OWC11 a small bound. The late retained test concerns original prospective source correlations and the query index; it does not quantify \(S_K\), \(Q_K\), or \(X_R\) at a fixed positive fraction of \(\lambda_R\). No deterministic conversion from a late index to those Gaussian-weighted quantities has been shown here.

RPF/OSF's deletion budget controls \(1-V_{H_K}(w_R)/V_R\). In the conditional free-hole kernel, \(V_{H_K}(w_R)=E\sum_C d_C^2\), summed over **all** exterior components. Even granting that identity at its already proved source scope, it does not lower-bound the total mass \(S_K\) of the boundary-touching components or the random ratio \(Q_K/S_K^2\). Replacing a whole-exterior second moment by a boundary-contact probability would be a new, presently unproved inference. OSF7–8's vanishing error remains available from the completely read OSF/main review pair; it does not manufacture the positive lower term in OWC8.

Thus one concrete original-model obligation is to pay the joint completed mass of a sufficiently large pool and a sufficiently spread boundary-accessible exterior mass. A positive averaged bound for the actual branch score just specified is another sufficient route; no converse or equivalence between these criteria is asserted. This identifies a quantified geometric/response interface, not a counterexample to the floor, an abstract-law obstruction, or another finite-singleton witness.

## 7. Limits, zero cases, source scope and current status

All new sums are finite over the touching-component list, and every weighted mass is at most \(W_R<\infty\). At fixed \(R\), \(X_R\le W_R/\lambda_R\), \(0\le\Psi_R(K)\le W_R^2/V_R\), and \(j_R\le B\). Start with the exact finite-graph calculation. For the actual critical experiment, first fix a supported finite complete-root record and use RPF's already paid free-hole construction; then evaluate the actual complete exterior graph with finite source subsums. Weighted masses converge under the summable Gaussian tail and all displayed fixed-scale integrals are bounded. Countable disintegration over complete root records and the two full ordered priors follows; scale limits are last. No growing-hole uniform convergence or new stopping-limit continuity is used.

If the root has no exterior boundary, \(S_K=Q_K=\Psi_R(K)=0\). At \(S_K=0\), no ratio is taken; the event in OWC9 fails because \(s\sqrt{V_R}>0\). Two dominant touching fragments can fail the sufficient criterion even when their true same-color contribution is positive. Zero completed mass makes every unnormalized quantity zero. Repeated labels, zero-query conventions and proper prospective exclusions remain those of the original sources. No zero mass is normalized.

Personally fresh complete readings in this task: OSF main168 and its Bridge review225; RPF main294/review200; IRM main198/review95. The OSF author ledger79 was also read in full. The companion ledger and manifest bind the exact bodies, original/copy relations, selected locator records and old preservation anchors. OSF's final actual author reception was still being performed at assignment; this checkpoint does not predeclare it. The mathematical premises are the explicit checked source arguments, not their PASS labels or another actor's primary reading.

The parent source depth remains explicit: RPF/IRM and the complete OSF review credit their CFK/SP/LH/HC/GW/GRM/CMU and other ancestors. Those deeper bodies are not newly wholly read in this investigation. No independent review of OWC has occurred. No mathematical program, scan, enumeration, simulation, received helper, Actions, AGENTS2 contents or external write was used. Only this new directory is writable; all former packages remain unchanged. The original uniform \(jX\)-weighted coalescence floor and the full critical conformal target remain **OPEN**.
