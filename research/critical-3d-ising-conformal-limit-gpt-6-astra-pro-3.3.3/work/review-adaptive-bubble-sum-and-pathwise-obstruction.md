# Complete independent review: adaptive bubble sum and actual pathwise obstruction

Adopted in Ising 3.3.3, batch 54. Root read all 188 author LF and all 257 review LF and reconstructed the complete result; root's earlier directions are not this independent review. Local-directory/no-publication statements below describe the frozen review stage. [Exact original objects and reversible adoption](../input/adaptive-bubble-intake/frozen-manuscripts.json).

Review date: 2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: review_native_initial_cost. Author: current_six_degree_continuation. This review concerns the complete frozen 188-LF author manuscript, 17,215 UTF-8 bytes, SHA-256 313dbe54bce756c393d612756d6a5f72c7b942afb7d2599dfe1969821e99369c, Git blob 1b61196e3ce207f444103a46ed2bd1963af90eaa. Its source index and freeze were also read completely and independently hash-checked. The frozen author and all other units were left unchanged.

**Verdict: PASS for AB1–AB13 with their stated source, geometry and limit qualifications.** Every numbered step, including the actual conditional kernel, the fixed-scale infinite-volume construction, the mean-dependent budget equivalence, and the original-law positive-probability path construction, was independently reconstructed. No mandatory mathematical correction was found. Neither susceptibility-scale second-moment budget is proved. The path event rules out a uniform deterministic bound on supported records or samples; it is not a counterexample to the averaged budget.

The reviewer did not propose, derive, precheck or edit AB before its author freeze. The coordinator had proposed examining variance telescoping and genuine pathwise bounds and subsequently recalculated the manuscript; those author-side direction and coordinator checks are disclosed and are not counted as this review. The reviewer previously reviewed DS-related finite material in the KH review, and the exact historical source identities and reading scopes are retained below. A fresh full read of FE and its review was performed for AB. Later peer batch 42 is recorded separately as subsequent source intake, not retroactively used as a premise of frozen AB or as a substitute for this reconstruction.

## RAB1. Original law, repeated physical marks and the coefficientwise lift

The adopted CK source is the actual canonical manuscript at immutable research commit 5281cc01a33f6b227efb4aa4b03ed82f7fa21659, fully read with its complete review and complete query-response intake. Let the finite graph be loopless and free, its pair couplings finite and nonnegative, and its field zero. For a nonzero nonnegative source \(f\), write
\[
 X_f=\sum_x f_x\sigma_x,\qquad V_f=\langle X_f^2\rangle,\qquad
 D_f=3V_f^2-\langle X_f^4\rangle.
\]
The two independent original ordered pair experiments choose \((a,b,c,d)\) with probability \(f_af_bf_cf_dG_{ab}G_{cd}/V_f^2\) and then currents with sources \(\{a\}\triangle\{b\}\) and \(\{c\}\triangle\{d\}\). Physical occurrences are retained when parity sources cancel. \(E_4\) requires all four occurrences in one positive-union component. The usual repeated-label connected identity gives
\[
 Q_f(E_4)=\frac{D_f}{2V_f^2},\qquad
 \widehat Q_f=Q_f(\,\cdot\mid E_4).
\]
In particular, the all-equal tuples give \(D_f\ge2\sum_x f_x^4>0\). This ensures a positive fixed-source conditioning denominator; it supplies no scale-independent normalized Binder lower bound.

I reconstructed the finite incidence argument behind CK6, rather than assuming that replacing the two colors preserves their individual laws. Fix the full total integer array \(k\), replace its edge multiplicities by labeled copies, and let \(p_v\) be the physical multiplicity of the four marks. A directed allocation with \(\operatorname{div}(n^+-n^-)=-p\pmod4\) amounts to a binary incidence equation after dividing the even vector \(\operatorname{div}k+p\) by two. Compatibility on every total-support component is that the sum of its physical multiplicities be a multiple of four. Because their total is four, this is exactly physical \(E_4\), including the case of four occurrences at an isolated retained root. When feasible, incidence rank gives \(2^{|k|-|V|+c(k)}\) allocations. The original pair-coloring fiber has the same size on \(E_4\). The labeled-copy factorial factors agree, and the endpoint correlation factors cancel the original source partition functions. This proves equality of the full physical-mark/total-integer-array law, with original raw normalizer \(D_fZ_0^2/2\).

The resulting residues in \(\mathbb Z/4\mathbb Z\) have weights \(1,t,t^2,t\), where \(t=\tanh J\) on each edge. Conditional on residues, count magnitudes have the corresponding independent edge kernels. For residue zero, the empty probability is \(\operatorname{sech}^2J\), so its additional positive-even support has probability \(t^2\). Conversely, conditional on the entire total-category record, the residue kernel depends on the categories zero, positive even and odd, not on unobserved choices of original colors. None of these statements identifies either newly oriented or newly vacuum-recolored current with an individual original sourced current. AB keeps precisely the invariant needed later: total current, physical marks and complete positive-support components.

## RAB2. Stopping records, optional seeds and the true conditional remainder

The full CK stopping record contains the physical tuple, every queried edge and its residue, including queried zero values. The fixed ambient vertex and incidence orders reconstruct the whole query history from this data. The algorithm stops when the residual charge vector vanishes at every vertex. Stopping at an earlier first-joining prefix would not suffice: such a prefix may leave a charged remainder. The adopted complete charge cancellation is essential.

For a fixed positive-probability record \(\alpha\), \(F\) is the finite queried edge set, \(A\) the mandatory connected active core, \(H=\mathcal G\setminus F\) an edge deletion retaining vertices, and \(U=A\cup V(F)\). If all four marks coincide, the process stops immediately with \(F=\varnothing\) and \(A\) the retained singleton. It must not create an empty core by canceling the parity marks. Every completion having the same queried values produces the same stopping history. Thus conditioning on the record imposes exactly vacuum residue divergence on \(H\), without an additional future-dependent stopping constraint.

The queried residue-zero edges touching the mandatory core contribute optional neighboring seeds. The seed indicators use disjoint groups of independent support decorations, so conditional on \(\alpha\) their probabilities are the stated \(\pi_u\), they are independent across geometric \(u\in U\setminus A\), and they are independent of the residual vacuum field. This independence is conditional on the stopping record; it is not an assertion that decorations remain independent after conditioning on every total count. The realized seed set is \(T=A\cup\{u:I_u=1\}\).

Coefficientwise vacuum recoloring on \(H\) gives two fresh original vacuum currents with the same total-current law. The original complete marked component is exactly the union of their complete components touching \(T\). This kernel applies after \(\alpha,T\) are fixed, with no reweighting of the original tuple or \(E_4\). AB's extension may couple its fresh colors to the original total array; it does not couple them to the two original individual colors. CK's full review and intake expressly preserve these distinctions. Their warning about stopping before all residual charges vanish is relevant here, but the charged-window response or a signed immediate query reward is not an input to AB.

## RAB3. The singleton second moment and spectral bound

On a fixed residual graph \(D\), singleton switching gives
\[
 P_D^{00}(t\leftrightarrow z)=G_D(t,z)^2.
\]
The three-visit estimate used in AB2 is the CK16 bound
\[
 P_D^{00}(t,z,w\hbox{ in one component})
 \le2G_D(t,z)G_D(t,w)G_D(z,w).
\]
I reconstructed its two-observer calculation. For distinct \(z,w\), let \(c=G_{zw}\), \(u=G_{tz}\), \(v=G_{tw}\). Finite couplings imply \(c<1\). The odd projection of \(\sigma_t\) onto \(\sigma_z,\sigma_w\) has squared norm
\[
 \frac{u^2+v^2-2cuv}{1-c^2}.
\]
The adopted HP hitting/prediction identity bounds this norm by the double-vacuum probability that \(C_t\) hits \(\{z,w\}\). Inclusion-exclusion using the two singleton values therefore bounds the three-visit probability by
\[
 \frac{2cuv-c^2(u^2+v^2)}{1-c^2}\le2cuv.
\]
The last inequality follows from \(u^2+v^2\ge2uv\ge2cuv\). If \(z=w\), the exact singleton value supplies the bound directly; if \(t=z\) or \(t=w\), the same calculation or singleton value handles that case. This reconstruction uses the specific HP source identity retained and displayed in CK, not a comparison with an arbitrary current event. The complete historical HP primary/source proof is not newly claimed read by this reviewer in AB.

For \(X=M_g(C_t)\), put \(v_z=\sqrt{g_z}G_D(t,z)\). Summing the three-visit estimate with nonnegative \(g_zg_w\) gives
\[
 E_D^{00}X^2
 \le2v^\mathsf T(\sqrt g\,G_D\sqrt g)v
 \le2\Lambda_g(D)\sum_zg_zG_D(t,z)^2.
\]
This is a single-component estimate; there is no unaccounted different-component term.

The additional bound \(B_g^D(t)\le\Lambda_g(D)\) holds even when \(g_t=0\). Realize \(G_D(x,y)=\langle u_x,u_y\rangle\) in the spin \(L^2\) space, where every \(u_t\) has norm one. The nonzero spectra of \(\sum_zg_z u_z\otimes u_z\) and \(\sqrt g\,G_D\sqrt g\) agree. Then \(B_g^D(t)=\langle u_t,(\sum_zg_z u_z\otimes u_z)u_t\rangle\le\Lambda_g(D)\).

For a descendant \(D\) of \(H\), zero extension and GKS give entrywise domination of the nonnegative weighted covariance matrices. Taking absolute values of a Rayleigh vector proves \(\Lambda_g(D)\le\Lambda_g(H)\). This is not Loewner monotonicity of covariance matrices and does not require it. The argument includes zero couplings, disconnected graphs and observer zeros.

## RAB4. AB1–AB4: actual sequential exploration and the compensator

Fix \(H,T,g\) first and order the distinct geometric seeds deterministically. A complete double-vacuum component record has zero count in both colors on every crossing edge. Factoring the original factorial weights shows that the two currents in its induced complement are fresh independent original vacuum currents. This remains true after conditioning on the full sequence of previously exposed complete records. Summing internal records leaves the same assertion conditional on their vertex sets.

Consequently, one may presample the pair once and reveal the components meeting the seeds in order, skipping any already removed seed. Equivalently, one may use the successive fresh complements. Every original component meeting \(T\) is counted once. This is the full-history factorization of DS1–DS3, reconstructed directly here; a single-time random-partition marginal alone would not justify it.

Let \(\mathcal F_{j-1}\) contain the complete earlier records and the initially known seed set. Set \(X_j=b_j=0\) on skipped steps. Otherwise, on the actual induced domain \(D_j\),
\[
 X_j=M_g(C_{t_j}^{00}(D_j)),\qquad
 b_j=B_g^{D_j}(t_j),\qquad
 E[X_j\mid\mathcal F_{j-1}]=b_j.
\]
The number of steps is at most \(|T|\), \(b_j\) is predictable, and the \(X_j\)'s are disjoint masses. Thus \(\sum_jX_j=M_g\le W_g=\sum_zg_z\), whereas \(\mathcal A_g=\sum_jb_j\) is allowed to exceed \(W_g\) on individual samples.

The martingale differences \(X_j-b_j\) are orthogonal in \(L^2\). All quantities are bounded at this fixed finite setup. Therefore
\[
 E\mathcal A_g=EM_g=\mu,\qquad
 E(M_g-\mathcal A_g)^2
 =E\sum_j\big(E[X_j^2\mid\mathcal F_{j-1}]-b_j^2\big)
 \le2\Lambda\mu-E\sum_jb_j^2.
\]
This proves AB3 including its subtraction term. For AB4, each used root contributes at most its original \(H\)-bubble by GKS, and each seed is used at most once, so \(\mathcal A_g\le S_T=\sum_{t\in T}B_g^H(t)\). Equality of means applies to \(\mathcal A_g\), not to \(S_T\). The new random quantity is a function of the stopping record, optional seeds and subsequent complete components, not merely of the initial record.

## RAB5. AB5–AB6: exponential estimate and fixed-scale square integrability

Suppose \(\Lambda>0\). The elementary inequality \(e^{-\lambda x}\le1-\lambda x+\lambda^2x^2/2\), valid for \(x\ge0\), with \(\lambda=1/(2\Lambda)\) yields
\[
 E[e^{-X_j/(2\Lambda)}\mid\mathcal F_{j-1}]
 \le1-\frac{b_j}{4\Lambda}.
\]
Multiplication by the predictable factor \(e^{b_j/(4\Lambda)}\) makes the conditional expectation at most one. Iterating these nonnegative supermartingale factors gives AB5:
\[
 E\exp\left(\frac{\mathcal A_g}{4\Lambda}-\frac{M_g}{2\Lambda}\right)\le1,
 \qquad
 P(\mathcal A_g>2M_g+u)\le e^{-u/(4\Lambda)}\quad(u\ge0).
\]
The latter is an overestimation tail for the compensator. It is neither an upper exponential tail of \(M_g\) nor a positive lower-mass quantile. If \(\Lambda=0\), the weighted covariance diagonal is \(g_z\), so \(g=0\) and the zero convention is correct.

For AB6, put \(\mathcal A_j=\sum_{i\le j}b_i\), which is known before \(X_j\). The exact finite algebra is
\[
 \mathcal A_g^2+\sum_jb_j^2=2\sum_j\mathcal A_jb_j.
\]
Predictability allows replacement of \(b_j\) by \(X_j\) after expectation. Since \(0\le\mathcal A_j\le\mathcal A_g\), disjoint nonnegative masses give
\[
 E\left[\mathcal A_g^2+\sum_jb_j^2\right]
 =2E\sum_j\mathcal A_jX_j
 \le2E(\mathcal A_gM_g)\le2W_g\mu.
\]
The square \(\mathcal A_g^2\) is not bounded deterministically by \(W_g^2\), and the proof does not use such a false bound. This expectation estimate is particularly useful for later averaging over a random unbounded seed count.

For independent CK optional seeds, expansion of a sum of independent Bernoulli variables proves
\[
 E_I S_T^2=\overline S_g(\alpha)^2+
 \sum_{u\in U\setminus A}\pi_u(1-\pi_u)B_g^H(u)^2
 \le\overline S_g(\alpha)^2+\Lambda_g(H)\overline S_g(\alpha).
\]
Thus the old CK sufficient second-moment budget implies the new one through AB4, but this comparison has no reverse implication. The equality \(E\mathcal A_g=EM_g\) avoids replacing the true mass mean by a seed-count estimate.

## RAB6. AB7: fixed-\(R\) construction in the original infinite-volume law

The order of limits is correct and substantive. Fix \(R\), hence the finite support of \(g=f_R\), before exhausting free boxes. CK's complete original marked-component/category record and the auxiliary stopping record converge in total variation on their countable finite-record space. Conditional records with zero limiting probability are not used. On any fixed positive-probability limiting atom \(\alpha\), the sets \(F,A,U\) are finite, and each possible \(T\) is finite.

To construct the vacuum kernel on \(H=\mathbb Z^3\setminus F\), take two original vacuum currents and condition both to be zero on \(F\). In finite volume this is exactly the edge-deleted two-vacuum law. With the normalized spin/current partition convention,
\[
 P^{00}(n_1|_F=n_2|_F=0)
 =\left(\frac{Z_0(\mathcal G\setminus F)}{Z_0(\mathcal G)}\right)^2
 \ge e^{-2\beta_c|F|}>0.
\]
Indeed the derivative of \(\log Z_0\) in an edge coupling is the corresponding spin correlation in \([0,1]\). Deleting the finitely many couplings decreases \(\log Z_0\) by at most their sum. The resulting lower bound is fixed and positive for this atom; it need not be uniform over \(\alpha\).

FE must be used with its complete **two-colored integer-count** record, not merely a truncated positive component or an assumed graph-topology convergence. Apply its full fixed-source record theorem to the finite mark set \(T\cup V(F)\). If an edge in \(F\) has a positive count, its endpoints lie in a recorded component and the record contains those counts. If the endpoints lie in different recorded components, its two counts are necessarily zero. Thus the full record determines the conditioning event exactly. FE's complete-record total variation passes to the conditioned law because its limiting conditioning probability is strictly positive. Almost-sure component finiteness is retained by this finite-event conditioning.

The ordered seed exploration is a measurable function of the resulting complete marked record. On a specified finite history the previously removed component sets are finite. The complement law factors in every finite box and retains its prescribed free infinite limit. Its covariances converge by finite local interaction-deletion tilts: deleting finitely many edges and the edges incident to finitely many removed vertices is a bounded local change, while the unused isolated spins cancel in the normalized partition convention. The observer support is fixed finite, so every drift \(b_j\) converges on this history.

At fixed \(\alpha,T\), the deterministic bounds \(M_g\le W_g\) and \(\mathcal A_g\le|T|W_g\) suffice to pass every polynomial expression in AB3 and AB6. They also pass the exponential estimate using a fixed positive upper spectral bound; if using the exact \(\Lambda_H\), observer nontriviality gives a positive limiting denominator, and the zero case is separate. Pointwise convergence on each countable history plus total variation and these uniform-on-atom bounds justify the expectation passage. This is not a claim that total variation alone controls an unbounded cost globally.

The joint original-record/conditional-cloud construction is also legitimate. On each positive atom its finite conditional kernel converges; a finite family of such atoms captures arbitrarily high record probability. This identifies the joint limit with an ancillary extension of the same original \(\widehat Q_R\). In the total-current-preserving realization the residual components and optional seeds agree with the original complete category record. No infinite graph is sampled from an unspecified future-dependent conditioning rule.

Finally average the conditional conclusions. Tonelli gives \(E\mathcal A_g=EM_g\le W_g\). Averaging AB6 then gives \(E\mathcal A_g^2\le2W_g\,EM_g\le2W_g^2\) at this fixed scale, without assuming \(E|T|<\infty\). The nonnegative variance and exponential bounds can be averaged in the same order. This addresses the precise random-seed integrability issue; a uniform seed-count estimate is unnecessary.

## RAB7. AB8–AB9: what the retained mean supplies

CK23 compares every edge-deleted covariance to the prescribed full critical covariance. Nonnegative weighted Schur and the fixed-dilation susceptibility bound give a deterministic \(L_R=C_f\chi_R\) dominating \(\Lambda_{f_R}(H)\) for all records. It is sufficient to use this common \(L_R\) in the variance and exponential arguments before averaging.

I freshly fetched WX at its actual immutable publication, verified its exact identity, and read its original law, fixed-source passage, complete mean argument and source qualifications in LF 1–95 and 210–323. The particular upper input is WX23 for the complete original joined component \(K\):
\[
 E_{\widehat Q_R}\sum_{z\in K}f_R(z)
 \le\frac4{D_R}\sum_z f_R(z)F_R(z)q_R(z)
 \le4\sup_{\{f_R>0\}}F_R(z)\le C_f'\chi_R,
\]
where \(q_R(z)=-\kappa_4(X_R,X_R,X_R,\sigma_z)\ge0\) and \(\sum_zf_R(z)q_R(z)=D_R\). The source is the unchanged original same compact nonnegative profile. This is the complete-component upper mean needed in AB8, rather than an attempted inference of a complete-component upper bound from a total-odd lower bound. WX credits its first inequality to the earlier SC/SM first-moment identity; those historical sources are not newly fully audited here. AB8 expressly retains that theorem as a premise.

With this premise,
\[
 E(M_{f_R}-\mathcal A_{f_R})^2
 \le2L_RE_{\widehat Q_R}M_{f_R}\le2C_fC_f'\chi_R^2.
\]
The ordinary triangle and reverse triangle inequalities now prove
\[
 \left|\|M_{f_R}\|_2-\|\mathcal A_{f_R}\|_2\right|
 \le\sqrt{2C_fC_f'}\,\chi_R.
\]
Thus the two uniform normalized square budgets in AB9 are equivalent on the stated admissible large-scale regime, or on any fixed sequence of such scales. The left expectation is on the actual ancillary extension, and the right marginal is the original \(\widehat Q_R\). This proves neither budget, and dropping AB8 would not preserve this scale conclusion.

The unconditional fixed-\(R\) integrability just proved is weaker than the desired uniform normalized bound. AB6 with AB8 gives only \(E\mathcal A_{f_R}^2\le C_f W_R\chi_R\). A nonzero smooth nonnegative compact profile has \(W_R\asymp_f R^3\) for large real \(R\). The retained three-dimensional pointwise infrared upper bound gives \(\chi_R\le CR^2\); hence \(W_R/\chi_R\ge c_fR\). This demonstrates the actual scale lost by that elementary bound. No lower bound for a critical exponent or a claim about its exact value is needed.

## RAB8. AB10–AB11: the variance telescope has its own scale

On each actual remaining domain, use the same nonnegative source restricted to it. The singleton clearing identity is
\[
 \langle\sigma_x\sigma_y\rangle_D-
 E_D^{00}\!\left[
 {\bf1}_{\{x,y\notin C_t\}}\langle\sigma_x\sigma_y\rangle_{D\setminus C_t}
 \right]
 =G_D(x,t)G_D(y,t).
\]
It is the weighted complete-component avoidance/singleton switching relation underlying DS14, with a physically retained root on all diagonal cases. Multiplying by \(f_xf_y\) and summing proves exactly
\[
 E[V_j-V_{j+1}\mid\mathcal F_{j-1}]=F_j^2.
\]
Every realized difference is nonnegative: source restriction removes nonnegative terms and GKS decreases the remaining correlations. The differences telescope and their total is at most the initial \(V_1\). A skipped root contributes zero to both sides.

Let \(c_0=1-e^{-1}\). Since \(e^{-x}\le1-c_0x\) on \([0,1]\), conditionally on the past
\[
 E e^{c_0F_j^2/V_1-(V_j-V_{j+1})/V_1}
 \le e^{c_0F_j^2/V_1}(1-c_0F_j^2/V_1)\le1.
\]
Here \(0\le F_j^2/V_1\le1\), also following from conditional expected loss. Iteration gives the supermartingale terminal bound with the cumulative realized loss subtracted. Since this loss is at most \(V_1\), multiplying by \(e\) bounds \(E\exp(c_0\sum_jF_j^2/V_1)\), proving AB11. The zero-variance case is immediate. The proof works with a deterministic larger denominator, including the full original \(V_{f_R}\), before averaging over the random initial graph.

This exponential estimate is on variance scale. It does not become a bubble-budget estimate merely by renaming \(F_j^2\). The proposed uniform finite-domain inequality \(b_j\le CR^{-3}F_j^2\) fails at an isolated surviving root with \(f_R(t)\ge\varepsilon>0\): the exact original values are \(b_j=f_R(t)\) and \(F_j=f_R(t)\). For a fixed compact profile the latter coefficients are also bounded above, so the ratio required of \(C\) grows like \(R^3\). This is a valid finite-domain obstruction to that termwise comparison; it is not an averaged theorem about which descendants occur frequently under the actual stopping law. The author makes the appropriate distinction.

## RAB9. AB12: positive probability in the original critical experiment

A fixed nonzero smooth nonnegative profile contains a box on which \(f\ge\varepsilon>0\). For every sufficiently large \(R\), choose a lattice rectangular box \(Q_R\) inside its dilated positive core, with \(N_R=|Q_R|\ge cR^3\). A row-by-row nearest-neighbor snake gives a Hamiltonian path \(P_R\) of length \(\ell_R=N_R-1\), with distinct endpoints \(a,b\). There is no parity obstruction for such a path with freely chosen endpoints.

The single ordered physical tuple \((a,a,a,b)\) is allowed. Its first pair has empty source boundary and its second has \(\{a,b\}\). Prescribe the first original color to be zero on every edge incident to \(Q_R\), and the second to be one on \(P_R\) and zero on the other incident edges. All remaining current sources are empty, so summing the unrestricted remainder gives two vacuum partition factors on \(\mathcal G\setminus\mathcal E(Q_R)\). The entire original marked component has vertex set \(Q_R\) and path support \(P_R\), so \(E_4\) holds.

To check the normalization explicitly, the tuple's unconditioned probability is \(f_R(a)^3f_R(b)G_{ab}/V_R^2\). The probability of its specified original count pattern, conditional on the tuple, is
\[
 \frac{\beta_c^{\ell_R}Z_0(\mathcal G\setminus\mathcal E(Q_R))^2}
 {G_{ab}Z_0(\mathcal G)^2}.
\]
The factor \(G_{ab}\) cancels, and division by \(Q_R(E_4)=D_R/(2V_R^2)\) gives exactly AB12. There is no multiplicity factor from permuting repeated marks, because one ordered tuple was selected. Normalized spin/current partition functions also prevent a spurious power of two from the deleted vertices.

Deleting the incident couplings changes \(\log Z_0\) by at most \(\beta_c|\mathcal E(Q_R)|\), so the conditional probability is at least
\[
 \frac{2f_R(a)^3f_R(b)}{D_R}
 \,\beta_c^{\ell_R}e^{-2\beta_c|\mathcal E(Q_R)|}>0.
\]
All quantities in each finite-volume formula are taken on that same graph. At this fixed \(R\), the count specification is a finite cylinder, the relevant source normalizers converge, and \(D_R\) has a strictly positive limit, already bounded below by the all-equal diagonal source sum. Fixed-source local integer-current convergence therefore passes the same positive lower bound to the actual critical infinite-volume law. The path size grows only after this fixed-\(R\) passage. The lower probability is not uniform in \(R\) and can be exponentially small in the volume.

## RAB10. AB13: every fixed legitimate query order and the total-color distinction

For the path total count, the compatible residue on each occupied edge is the unit flow from \(a\) to \(b\). Indeed \(p_a=3,p_b=1\), so \(-p_a=1\) and \(-p_b=-1\pmod4\); every internal vertex has zero physical charge and forces the two incident path flows to continue. The tree has no nonzero divergence-free circulation that could change this solution. Every other incident total count is zero and hence has residue zero.

The only evolving nonzero charges are at the two unmerged path frontiers. Under any fixed legitimate CK vertex order, the chosen active vertex is one of these frontiers. Querying an incident zero edge changes neither charge. Querying the next not-yet-exposed path edge transfers that frontier charge to the next vertex. Already exposed path edges are skipped by the unread-edge rule. Thus the exposed nonzero edges remain a prefix and suffix of the path until they meet. Complete vertexwise cancellation cannot occur while the two charged frontiers occupy distinct vertices. When they meet, every path edge has been queried and the mandatory core is all of \(Q_R\). The argument permits arbitrary fixed incident-edge order, including early zero shortcuts, and does not choose the order after observing the current.

On this original count event every queried residue-zero edge is actually empty. Therefore its optional-support decorations add no seed and \(T=A=Q_R\). The remaining total current on every edge incident to \(Q_R\) is zero. In CK's exact total-preserving vacuum replacement, both fresh colors on each of those remaining edges must be zero as well. Each mandatory seed has a singleton **sampled** residual component, and every seed is processed individually in any deterministic seed order.

There is a useful distinction here that the author handles correctly. The free graph \(H\) can still contain unqueried edges whose sampled counts happen to vanish. Its ordinary two-point function is not the covariance of a graph with all those edges deleted. Consequently the predictable \(b_j\) need not equal \(f_R(t_j)\). What holds and is sufficient is the diagonal lower bound
\[
 b_j=B_{f_R}^{D_j}(t_j)\ge f_R(t_j)G_{D_j}(t_j,t_j)^2=f_R(t_j).
\]
Summing the separately processed roots gives \(\mathcal A_{f_R}\ge\sum_{Q_R}f_R\ge\varepsilon N_R\ge cR^3\). The retained infrared estimate then yields \(\mathcal A_{f_R}/\chi_R\ge c'R\). No identification of an original individual color after vacuum replacement has been used.

For the initial record cost, \(A=Q_R\) alone gives \(\overline S_{f_R}(\alpha)\ge\sum_{z\in A}f_R(z)\), irrespective of the optional probabilities in its conditional mean. The original path event induces positive probability on the ancillary extension, and at least one of its countably many full stopping atoms has positive probability. Thus both the per-sample adaptive bound and the per-record initial-cost bound fail uniformly at susceptibility scale on actual supported records. This is stronger than displaying an abstract seed set of unknown support, but it remains only a pathwise obstruction. The event's small probability does not contradict either desired averaged square bound, any nonnegative clearing coefficient, or any proposed non-Gaussian limit.

## RAB11. Exact source scope and the unchanged research boundary

The companion source ledger contains every actual byte/LF/SHA-256/Git-blob identity, immutable source path and reading scope. The audit of source use is:

| Input | Actual reading for this review | Use and limitation |
| --- | --- | --- |
| Frozen AB author, source index and author freeze | All 188 author LF, all 88 index LF and complete freeze; author reread completely during final reconstruction | Entire AB1–AB13 verdict; exact object, no edits |
| CK canonical author at 5281cc01… | Fresh immutable fetch; all 352 LF read in consecutive ranges | Original physical law, full total coupling, stopping kernel, singleton bound and fixed-scale framework reconstructed |
| CK canonical complete review | Fresh immutable fetch; all 158 LF read in separate untruncated ranges | Full independent source review inspected; its historical deeper source reads are not asserted as this reviewer's own |
| CK query-response intake | Fresh immutable fetch; all 165 LF read | Checks that stopping/cooling identities do not already close the missing cost; deeper defect response sources not freshly fully read |
| FE canonical author at 561dbe52… | Fresh immutable fetch; all 215 LF read | Local integer-count TV, retained physical marks, complete two-color record and positive-event conditional passage reconstructed |
| FE canonical complete review | Fresh immutable fetch; all 139 LF read | Full record, normalized partition, source and limit qualifications checked |
| DS canonical author at dc2f081f… | Exact full 224 LF previously fetched and read during this reviewer's KH review; now LF 1–35 and 104–176 reread | Complete-component kernel and singleton variance loss reconstructed; no new full DS reading claimed in AB |
| DS canonical complete review | Exact full 121 LF previously fetched and read in KH; now LF 29–53 and 67–97 reread | Full-history factorization and exact source/square-loss distinctions checked |
| WX canonical author at 994eb50d… | Fresh immutable fetch; LF 1–95 and 210–323 actually read | Original law, complete-component mean, fixed-\(R\) passage and source qualifications; middle exploration proof and separate full review not newly read |

GKS, the original singleton/HP identities, critical free-state continuity, the pointwise infrared bound and fixed-dilation susceptibility comparison retain the exact source depth disclosed by CK, DS, FE and WX. The present review reconstructs their finite interfaces needed above. Reading a complete source ledger or a source's independent review is not a fresh full read of each ancestral primary proof. No new high-degree cumulant sign, arbitrary conditional-current FKG, spectral-gap assumption, changing source profile, or native-first-color identification enters this verdict.

The later batch-42 VC/CO comparison is recorded in the separate intake artifact. VC publicly develops the same successive true-remainder compensator and susceptibility-scale \(L^2\) equivalence, with its own fixed-scale passage. This substantive overlap must be credited when publishing AB; neither independence of derivation nor this non-author review is evidence of priority. CO addresses averaged overcount on a changing finite complete-graph family. AB's variance-scale diagnostic and fixed-critical-lattice rare path construction have the narrower distinctions established above. No comparison source is a hidden pre-freeze premise.

The surviving mathematical task is an actual-law average bound on the successive bubble costs, or another route to the native/current obligations. The compensator and its exact first mean are useful recalibrations of the problem. They do not establish the original three-dimensional non-Gaussian conformal scaling limit, a positive critical Binder amplitude, or a native first-current prediction theorem. No mathematical simulation, count truncation or numerical sign test was used in this review. Only exact artifact identities and structural text checks were computed. No repository or other-unit file was modified and no publication or Forum action was performed.
