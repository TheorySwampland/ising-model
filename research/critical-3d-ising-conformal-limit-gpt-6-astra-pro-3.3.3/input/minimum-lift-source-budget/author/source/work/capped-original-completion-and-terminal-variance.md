**Publication record, batch124:** The unchanged CD-v2 author manuscript below passed the [complete nonauthor review](../../../review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-capped-original-completion-and-terminal-variance.md). One mandatory v1 clarification concerning arbitrary future restrictions was resolved in v2; zero mandatory issues and zero objections remain. NI is the sole new author and root the complete nonauthor reviewer. The original frozen status and both versions are preserved in the [source and identity ledger](../../../../capped-terminal-mismatch/source-identities.json).

**Adopted scope:** The bound applies to the actual original completed density under the stated pre-query likelihood cap. It retains the coefficient Lambda, the original common/ordinary stopping distinction, and all hypotheses of any separately invoked positive-mass lower bound. The fresh-spin mechanism and earlier source-tail passage remain credited to their existing sources; the original conformal-limit goal is OPEN.

# Capped original completion pays terminal variance without an initial Lp assumption

Ising 3.3.3. New author manuscript, version 2, 2026-10-09 UTC. Author: review_native_initial_cost (NI). Status: frozen author candidate; complete independent review is pending. Root supplied the research question and published-source navigation, but no proof step for this manuscript. No other agent received this new proof before the v1 author freeze; the v2 scope clarification below responds to root's subsequent independent review.

The existing CR observation stops before answering a query whose current first-source likelihood is already above a deterministic threshold. Combining that exact rule with FD's decreasing common-prefix density gives a bound on OC's **actual completed mismatch density**. This pays the original terminal variance loss linearly in the deficit, with the threshold as coefficient, without an initial Lp hypothesis or an inverse late-source moment. It strengthens the previously stated OC/CGP whole-completion Holder budget on this particular capped experiment. It does not change the original record law, prove positive mismatch mass without its old assumptions, or identify fresh spins with a spin conditioned on the currents.

## 1. Original laws, completion, and the paid terminal score

First take a finite connected free nearest-neighbor subgraph of the cubic lattice with uniform coupling beta>0 and a nonzero nonnegative source w. Write M_w=sum_z w_z sigma_z and
\[
 V=\langle M_w^2\rangle>0,\qquad
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2},\qquad
 c=3-2\delta=\frac{\langle M_w^4\rangle}{V^2}\in[1,3],
 \qquad t=\tanh\beta.
 \tag{CD1}
\]
The inequalities for c follow from Jensen and the zero-field ferromagnetic fourth-moment inequality. All source coefficients below and every normalization V are those of the original graph, not those of a deleted graph.

Let mu be the original law that chooses an ordered generating pair (a,b) with pi(a,b)=w_a w_b G_0(a,b)/V, samples currents with boundaries (a triangle b, empty), and follows the unchanged fixed-order nominal two-colour NS rule to ordinary completion tau. Its complete parity record is denoted b_rec. Independently add an ordered target pair (x,y) with the same pi. Thus
\[
 P(d b_{\rm rec},dx\,dy)=\mu(d b_{\rm rec})\,\pi(dx\,dy).
 \tag{CD2}
\]
The marks a,b are already in b_rec. Ordered physical repetitions are retained; only current source boundaries use symmetric difference. The initial graph is connected, so every pair with positive source weight has G_0(x,y)>0.

Let H_k remove precisely the first k physically queried edges, retaining all vertices and all original source weights. Let T be normal completion or the prefix before the next query separates x,y. No such separating answer is included at T. Use the inherited proper finite changed-source measure N=cQ, where Q has four-mark weights w_a w_b w_x w_y g_0(abxy)/(cV^2), currents (abxy,empty), and the same nominal rule initialized at (ab,empty). On the common stopped record,
\[
 \frac{dN|_{\mathcal F_{k\wedge T}}}
      {dP|_{\mathcal F_{k\wedge T}}}=R_{k\wedge T},\qquad
 R_k=\frac{g_{H_k}(S_{1,k}\triangle xy)}
            {g_{H_k}(S_{1,k})G_0(x,y)},\qquad
 R_0=\xi,\quad E_P\xi=c.
 \tag{CD3}
\]
These are CR/IH/KS's proper laws. In this note Q means N/c, not CR's separately normalized successful-event law. On supported common records through T the nominal source is feasible and the targets are still connected; toggling xy preserves feasibility, so R_T>0. Zero-density branches are assigned the usual zero integrand. No inverse-moment claim follows.

Fix Lambda>1 and 0<rho<1, and take exactly CR's observation nu=nu_(Lambda,rho)<=T. At every reached prefix it tests, in order: R_k>Lambda (crossing, including k=0 and k=T); k=T (normal common termination); the known prospective target-covariance fraction below rho (guard); otherwise it reads and retains the actual next two-colour answer. Equality R_k=Lambda and equality with rho are allowed. In particular
\[
 k<\nu\ \Longrightarrow\ R_k\le\Lambda .
 \tag{CD4}
\]
The answer that produces a crossing is retained. Its post-answer likelihood need not be bounded by Lambda. Any smaller common stopping time preserving (CD4) is also allowed; no other alteration of the physical query rule is made.

Let A be an event of the initial four marks. At a live common prefix let p_k(z),q_k(z) be the original and shifted joint answer kernels and v_k=TV(p_k,q_k). FD's common-prefix density is
\[
 L_0=\mathbf1_A\xi,\qquad
 L_{k+1}=L_k\min\{1,q_k(z_k)/p_k(z_k)\}\quad(k<\nu),
 \qquad 0\le L_k\le\mathbf1_A\min\{\xi,R_k\}.
 \tag{CD5}
\]
It is frozen after nu. Only original-supported answers are evaluated. A zero common density stays zero; v_k=0 contributes no mismatch. The product of factors in [0,1] makes L pathwise nonincreasing. This is an auxiliary comparison density, not a newly sampled current or a probability density of mean one.

For a predictable restriction 0<=g_k<=1, OC's genuine original-heavy first-mismatch completion is the positive finite measure
\[
 \mathfrak F_g(F)
  =E_P\sum_{k<\nu}g_k(L_k-L_{k+1})F(k,b_{\rm rec},x,y),
 \qquad
 J_g=\sum_{k<\nu}g_k(L_k-L_{k+1}),\qquad
 m_g=E_PJ_g .
 \tag{CD6}
\]
Conditional on mismatch at a prefix, the original answer has law (p_k-q_k)_+/v_k; the subsequent record continues under the unchanged original law to tau. The full-record pushforward of this measure has density J_g against (CD2). Conditional expectation against a predictable h_k gives
\[
 E_P\sum_{k<\nu}g_k(L_k-L_{k+1})h_k
   =E_P\sum_{k<\nu}g_kL_kv_k h_k .
 \tag{CD7}
\]
An arbitrary terminal function cannot be inserted into this compensator identity. All terminal estimates below retain the actual decrements in (CD6).

Define
\[
 \ell_k=1-\frac{V_{H_k}(w)}V,\qquad
 \ell_\tau=1-\frac{V_{H_\tau}(w)}V .
\]
The original SP18/OC4 budget, including its original independent-padding constant, is
\[
 E_\mu[\ell_\tau+t^2q_\tau]\le\delta,\qquad
 0\le\ell_\tau+t^2q_\tau\le1,\qquad
 0\le\ell_T\le\ell_\tau .
 \tag{CD8}
\]
Here A_(b_rec) is SP's exposed physical core (the original marked vertex is retained for an empty trace), F_(b_rec) is its queried edge set, and D_(b_rec) consists of the vertices in A_(b_rec) union V(F_(b_rec)) that have positive degree in H_tau. The quantity q_tau is SP's positive-cone prediction energy on this actual active pool, divided by V:
q_tau=sup_{a>=0, a not zero, supp a subset D} C_(H_tau)(w,a)^2/[V V_(H_tau)(a)], with empty supremum zero. Its bound q_tau<=V_(H_tau)(w)/V gives the pointwise inequality in (CD8). The stronger nonnegative isolated-spin term in SP18 may be discarded. No covariance in H_tau is replaced by a covariance in the initial graph.

## 2. A pathwise cap on the actual completed density

The new bound is
\[
 \boxed{\,0\le J_g\le\mathbf1_A\min\{\xi,\Lambda\}\le\Lambda.\,}
 \tag{CD9}
\]
To prove it, fix one complete original record. If every selected decrement is zero, the claim holds. Otherwise let j be the first index k<nu with g_k>0 and L_k-L_(k+1)>0. Then L_j<=Lambda by (CD4)-(CD5), and nonnegative telescoping gives
\[
 J_g\le\sum_{k=j}^{\nu-1}(L_k-L_{k+1})
      =L_j-L_\nu\le L_j\le\Lambda .
 \tag{CD10}
\]
Separately the entire loss is at most L_0=1_A xi. The same argument works for an infinite countable loss series by taking increasing finite sums; no lifetime expectation is used. For exactly CR's priority rule there is a second quick check: xi>Lambda forces nu=0 and J_g=0, whereas xi<=Lambda gives J_g<=xi. The first-selected-index argument makes explicit why only a pre-query cap is needed and why a last-answer overshoot is harmless.

Nothing here bounds the predictable sum sum g_k L_k v_k pathwise by Lambda. Its expectation equals m_g, but its full-record dependence differs. Nor does (CD9) say J_g/R_T<=Lambda: R_T may be small after the mismatch and its later original continuation.

For every nonnegative measurable score F of the entire original completed record, including all four marks,
\[
 \boxed{\quad
 \int F\,d\mathfrak F_g=E_P[J_gF]\le\Lambda E_PF.
 \quad}
 \tag{CD11}
\]
If F also depends on the mismatch index, its integral is bounded by Lambda E_P sup_k F(k,b_rec,x,y). A further measurable multiplier u(k,b_rec,x,y) in [0,1] gives a restricted measure whose full-record density is at most J_g. It therefore inherits the following P-based nonnegative terminal upper bounds with its own mass, and their fresh-spin consequences. Such a future restriction need not be predictable and is not given (CD7). Its completed density need not be F_T-measurable: the unchanged proper-Q identity (CD14) applies to J_g from the stated predictable g, or to a further restriction with an explicitly F_T-measurable completed density, not to an arbitrary future-restricted density.

## 3. Whole-completion variance, capture, and the exact proper-Q weight

Apply (CD11) to (CD8). The target prior in (CD2) is a probability and the score in (CD8) depends only on b_rec, so
\[
 \boxed{\quad
 \int(\ell_\tau+t^2q_\tau)\,d\mathfrak F_g
   \le\min\{m_g,\Lambda\delta\}.
 \quad}
 \tag{CD12}
\]
In particular the later **ordinary terminal** loss, not only the first-mismatch-query loss, has this linear-in-delta budget. The same inequality with the restricted mass holds after any further full-record [0,1] restriction. Markov's inequality gives, for epsilon>0,
\[
 \mathfrak F_g\{\ell_\tau+t^2q_\tau>\varepsilon\}
 \le\min\{m_g,\Lambda\delta/\varepsilon\}.
 \tag{CD13}
\]
This is an upper budget for actual terminal capture. Positive mismatch mass does not supply a positive capture floor.

The density J_g is measurable through nu and hence through T. Thus the exact proper-Q change of measure on the common T-observation, followed by (CD12), gives the requested weighted terminal estimate
\[
 \boxed{\quad
 cE_Q\!\left[\frac{J_g}{R_T}\ell_T\right]
   =E_P[J_g\ell_T]
   =\int\ell_T\,d\mathfrak F_g
   \le\min\{m_g,\Lambda\delta\}.
 \quad}
 \tag{CD14}
\]
This is a nonnegative Radon--Nikodym integral, not Holder applied to an unproved inverse moment. Strictly positive R_T on the supported common records justifies the equality; there is no contribution off that support. All original four marks, the original normalization c, and the last retained answer are unchanged. QVL's unweighted proper-Q loss theorem is consistent with (CD14), but is not used to prove it. The additional payment comes from the actual original-completion density cap and the original-P terminal budget.

For clarity (CD14) does not change N's law after T or treat the P-continuation to tau as a Q-continuation. We evaluate the T-measurable density and score on their common record, and use the original completion only for the comparison ell_T<=ell_tau. The inequality for ell_tau itself is the P-based (CD12), not the result of changing measure on a nonexistent common post-T law.

The old OC/CGP bound remains separately available when ||xi||_(Lp(P_U))<=B_p:
\[
 \int\ell_\tau\,d\mathfrak F_g
 \le\min\{m_g,\Lambda\delta,B_p\delta^{\,1-1/p}\}.
 \tag{CD15}
\]
That estimate is cap-independent and can be sharper when Lambda grows fast. The new linear statement retains an explicit Lambda; it is not a uniform assertion over uncapped nu=T or all thresholds. No initial Lp assumption is needed for (CD9)-(CD14).

## 4. A credited fresh-spin consequence at the full original terminal graph

At fixed finite deleted edge set F, MC's source-adapted FK coupling, with QVL's explicit edge-deletion specialization, couples a fresh free spin on H=G minus F to an upper spin of the original free law. One coupling works for all deterministic probes |f_i|<=A_i w and satisfies
\[
 E\sum_i\left|
 \frac{M_{f_i}(\sigma)-M_{f_i}(\tau^{\rm fresh}_H)}{\sqrt V}
 \right|^2
 \le A_*^2\,\frac{V-V_H(w)}V,\qquad A_*^2=\sum_iA_i^2 .
 \tag{CD16}
\]
For reference, monotone FK clusters have lower children inside each upper cluster. Independent fair lower signs are assigned; a positive-w-mass upper cluster inherits a child's sign with probability equal to that child's w-mass divided by the upper mass. Zero-mass clusters use fresh fair signs. The two spin marginals are correct. The error covariance is entrywise nonnegative, and its w-contraction is exactly V-V_H(w); this proves the simultaneous dominated-probe inequality. This inherited coupling is not a new theorem here and is not a spin conditional on the sampled currents.

If m_g>0, choose the entire record and mismatch index under the actual measure F_g/m_g, then choose the above coupling for H_tau of that record. Its upper marginal is the same original spin law for every record, hence independent of the entire record. With Y=(M_fi/sqrt V)_i, (CD12) gives
\[
 \boxed{\quad
 W_2^2\!\left(\mathcal L_{\mathfrak F_g/m_g}
             (Y^{\rm fresh}_{H_\tau}),\mathcal L_G(Y)\right)
 \le A_*^2\min\{1,\Lambda\delta/m_g\}.
 \quad}
 \tag{CD17}
\]
For every bounded measurable Z of that entire record, marks and mismatch index, and every Lipschitz vector functional Phi,
\[
 \left|E_{\mathfrak F_g/m_g}
          [Z\Phi(Y^{\rm fresh}_{H_\tau})]
       -E_{\mathfrak F_g/m_g}Z\,E_G\Phi(Y)\right|
 \le\|Z\|_\infty\operatorname{Lip}(\Phi)A_*
       \sqrt{\min\{1,\Lambda\delta/m_g\}} .
 \tag{CD18}
\]
This follows from the fixed conditional upper marginal and Cauchy--Schwarz. The formulas apply to full-record restrictions using their own nonzero masses. When that mass is zero only the unnormalized positive-measure statements are asserted. No extra normalization by n_A, c or a crossing probability is inserted.

These results concern finite fixed probe families with the stated envelope. B39 SFC already provides the separate deterministic Schwartz-tail completion under its precise relative-source-tail hypotheses; that previously paid extension is not claimed new here. There is no unproved uniformity over adaptive probe profiles or over the original current-conditioned spin field.

## 5. Critical and countable passage without changing the stop

Use the actual free critical nearest-neighbor Z3 law and any fixed real Gaussian scale R, with w_R(z)=exp(-|z|^2/(2R^2)). The established original laws are constructed with fixed physical marks and finite source support through genuine free outer boxes, then the full summable source is restored at fixed R, before any R-limit. KS/OC supply an almost surely finite original completion and the proper common density through T. SP18 supplies (CD8) in this actual limiting law. All correlations, source weights and V in the theorem are those of that law.

We then define the CR stopping rule and the minimum products directly with those limiting correlations. We do not infer convergence of strict threshold indicators from weak convergence of finite-box correlations, and we do not couple a finite-box cap to the limiting cap by an unstated continuity argument. At bounded query horizons (CD5)-(CD11) are just algebra on finitely many actual answers. Nonnegative sums and L<=xi with E_Pxi=c pass to all queries. The stronger bound (CD9) passes pathwise. This establishes (CD12)-(CD15) directly in the actual fixed-R law, without requiring a mean query lifetime, a uniform-in-R volume cutoff, or an inverse source moment.

For (CD16), every actual terminal queried edge set is finite. For each such deterministic set, finite-box spin couplings pass to the critical limit: deleting finitely many edges is a bounded positive local tilt; the spin marginals converge; the fixed ell1 source and dominated probes approximate the quadratic cost uniformly by finite-coordinate functions. There are countably many finite edge sets, so select one valid coupling for each and then condition on the entire original completed record and mismatch index. Tonelli and (CD12) give (CD17)-(CD18). This is not a construction of a free field on an unspecified infinite terminal deletion.

The same argument works for a fixed nonnegative ell1 source whenever the cited original law and SP budget apply, retaining the original V throughout. Repeated marks a=b may stop normally at zero; x=y removes the target source change. In either case the formulas keep the full physical labels and zero-query contributions. Feasibility is checked componentwise in residual graphs, which may be disconnected, although the initial graph here is connected. Zero source coefficients simply remove the corresponding initial mark weights. No omitted diagonal sector or missing initial mass is added later.

If a specified original collapse family has delta_R->0 and fixed Lambda, the upper budgets in (CD12) and (CD14) are O(delta_R) without a family assumption H/SQ or an initial Lp bound. If in addition an already proved PCC choice gives m_g>=m_0>0, its original initial-Lp, occupation and optional late-index assumptions remain fully required for that **lower** statement. The normalized squared transport error is then O(delta_R), and (CD18) is O(sqrt(delta_R)). We do not derive m_g>=m_0 from the upper theorem.

For the existing growing CR choice Lambda_R=delta_R^(-theta), 0<theta<1, the displayed unnormalized budget is delta_R^(1-theta). This is conditional on that same proposed collapse branch and the stated observation at each R; no branch existence is claimed. A fixed-scale zero deficit is handled by the inequalities themselves, without defining a negative power of zero. None of these upper bounds supplies an odd-response lower bound, a native capture floor, a nonzero Binder amplitude, fixed pure-power normalization, all-real field uniqueness or SCT covariance.

## 6. Source ownership and bounded novelty claim

CR owns the exact upper-likelihood stopping priority and live-prefix cap. FD owns the minimum-kernel alive density and decreasing loss. OC owns the original-heavy mismatch answer, its unchanged original continuation, and the actual density J_g. SP owns the terminal loss/active-capture budget. PCC independently used L<=Lambda for a local occupation estimate and proved its conditional positive mismatch mass. CGP and OC already gave the whole-completion Holder/fresh-spin consequence. FMV gave a no-Lp linear bound at the earlier mismatch-query graph and isolated the later terminal weighted quantity. MC/QVL own the source-adapted fresh-spin mechanism and its edge specialization. B39 QST/SFC already treat complete fresh-spin and deterministic source-tail passage; B91 BFA already treats bounded terminal/future source-response alternatives. Their conclusions are neither new premises invented here nor new ancestor review votes.

In the actual source scopes recorded in the companion ledger, the pathwise **completed** cap J_g<=Lambda and its resulting whole-terminal no-Lp Lambda-delta bound were not stated. The new proof is precisely their short combination (CD9)-(CD14), with the explicitly credited transport consequence. This is a bounded source comparison, not an exhaustive priority claim or a new construction of an infinite current law. A proper-Q unweighted variance bound is not silently transported by changing the current law.

NI previously independently reviewed QVL, CGP and CQT and has other disclosed earlier author/reviewer roles in this unit; those do not constitute a new review of these ancestors or of this manuscript. This manuscript has not yet received a nonauthor review. It contains no mathematical program, numerical test, received-helper execution or filesystem operation. All source bodies and earlier frozen manuscripts remain unchanged. The original research problem remains open.
