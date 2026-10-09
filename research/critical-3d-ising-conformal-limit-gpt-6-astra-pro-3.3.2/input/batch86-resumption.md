# Batch86 resumption: actual cut response and the remaining covariance cancellation

Unit: **Ising 3.3.2**. Date: 2026-10-09. The original [fixed-lattice non-Gaussian conformal-limit proposition](problem.md) remains **OPEN**. This batch follows a completed, separately verified batch85 publication. It improves the exact FK boundary representation and separately combines a newly published proper-Q budget with the existing HLE information measure.

## Actual continuation point

Batch85 research commit 00f3793f368641bd326e46221a00b3a1157aa4fc was published on main with parent 92e1ceff2d5ab6aa278c5110da264c4088cf60c2. All 18 changed files, totaling 1215454 bytes, were completely read back at that actual commit. Its two-file handoff is 63307cc9e30dc2cd49854d19ecb8934f53028236, completely read back at 2026-10-09 08:01:33 UTC. The intervening peer commit 7eda9250d4137e7fb19d04c4a293441e532de9d0 was preserved as that handoff's parent.

The initial actual main for this batch was the same 63307cc9e30dc2cd49854d19ecb8934f53028236. Its untruncated full tree contains 1025 own blob files, all matching the verified handoff. The root guide remains a25aef365903faa0f4faed1f8b6255385620b25d; it is not changed. No other unit is writable, and the batch85 proof, review, report, source-index and revision files remain immutable. Only the three current overviews receive a new continuation section.

The full thirteen-unit objective/progress comparison remains in [batch85 resumption](batch85-resumption.md) and its three explicitly scoped intakes. The later 3.3.3 proper-Q result is recorded in the separate [QVL intake](batch86-qvl-intake.md). It is not an assumption inserted into the independently frozen NBB proof.

## Question selected after BMQ

BMQ showed that the exact FBR17 deterministic full-space Lebowitz sum over all incident edges E_K has no bounded positive quantile under the actual finite-free FK root-mass law. This ruled out a specific upper-bound strategy. It did not prove the true boundary cost was large.

The next test was therefore concrete: can all couplings internal to K be left unchanged, so that the exact cost only uses the smaller cut-edge set? If so, can that improvement provide the missing positive bounded-cost event? The [NBB proof](../work/fk-cut-edge-response-and-boundary-density.md) answers the first question affirmatively and proves why the same deterministic-product substitution still fails after the improvement.

## Exact cut-edge identity

Use the physical FK parameter p=1-exp(-2 beta_c), q=2, the original finite free cube B_T, its actual root cluster K_T, and

\[
 W_R=|K_T\cap B_R|,\qquad
 d\nu_{R,T}^{\rm f}
 =\frac{W_R}{\chi_{R,T}^{\rm f}}d\phi_T^{\rm f}.
\]

The root mass and denominator are unchanged. The true FBR probability-ratio cost is defined only on positive-probability root sets, which here are the connected vertex sets containing zero.

Let partial_E K be the full-lattice edge boundary of K, including edges to neighbors outside the finite free box. Scale outer-box crossing couplings by t and K cut couplings by u, keeping every internal K coupling at beta_c. An edge common to both cut sets has coupling ut beta_c and u derivative t beta_c.

At u=0, K remains an interacting zero-field block but is independent of its complement. An outer edge with an endpoint in K has zero correlation, and one entirely outside K has exactly the deleted-graph correlation. This is precisely the FBR convention. Consequently

\[
 L_T(K)=\beta_cN_T(K)+\mathcal C_T(K),
\]

where N_T counts the direct outer edges incident to K and

\[
 \mathcal C_T(K)=
 \int_0^1\!\!\int_0^1
 \sum_{e\in\partial_EB_T}\sum_{f\in\partial_EK}
 \beta_cJ_f(t)\,
 \operatorname{Cov}_{t,u;K}
 (\sigma_{e_-}\sigma_{e_+},
  \sigma_{f_-}\sigma_{f_+})\,du\,dt .
\]

The law inside this integral is the actual cut-interpolated free Ising law. It differs from BMQ's all-incident-edge interpolation. The passage to the infinite exterior is performed at fixed T and K with finite edge lists before any critical-scale limit.

The deterministic cut majorant J_T^cut replaces each actual edge covariance by the two original full-space two-point products. It obeys L_T<=B_T^cut=beta_c N_T+J_T^cut, and J_T^cut<=J_T. This is a real reduction of the edge list. A deterministic linear lower bound on the cut size cannot replace the old incident-edge count; filled cubes disprove such a bound.

## Paid probability estimate for the actual root cluster

The independent geometric part supplies the necessary probabilistic replacement. It holds for every finite free cube at the fixed physical p in (0,1), without SQ, a critical exponent, a collapse assumption or a current-law substitution.

There exist epsilon>0, gamma>0 and finite constants C,C_0, depending only on p, such that

\[
 \boxed{
 \phi_T^{\rm f}\bigl(|K_T|\ge n,\,
 |\partial_EK_T|\le\epsilon|K_T|\bigr)
 \le C e^{-\gamma n}
 }
\]

for every positive integer n. In particular,

\[
 E_{\phi_T^{\rm f}}
 [|K_T|;\ |\partial_EK_T|\le\epsilon|K_T|]\le C_0,
\qquad
 \nu_{R,T}^{\rm f}
 (|\partial_EK_T|\le\epsilon|K_T|)
 \le \frac{C_0}{\chi_{R,T}^{\rm f}}.
\]

The complete proof explicitly pays the entropy of large cluster shapes. Every actual edge has conditional open probability at most p, so an actual incident star is completely closed with conditional probability at least (1-p)^6. Set rho=1-(1-p)^6<1. For deterministic disjoint stars, the probability that all have an open edge is at most rho raised to their number; no independence is asserted.

Partition the full lattice into cubes of side L=3 ell. If an animal visits N blocks, every partial block contains a full-lattice cut edge, and |K|<=NL³. For epsilon=1/(2L³), a low-cut cluster therefore fills at least N/2 blocks. Each full block contributes ell³ disjoint deterministic star centers. The 36^N bound for rooted block animals and the 2^N choice of full-block subsets yield the total bound

\[
 [72\rho^{\ell^3/2}]^N.
\]

Choose ell so this base is at most 1/2, then sum the exponential tail. The argument first fixes the animal and the subset and only then bounds their unconditional probability. It never applies finite energy after conditioning on K or on block fullness. Edges outside B_T enter the geometric cut count, while only genuine finite-box edge variables enter the probabilistic star estimate.

## The smaller majorant still loses every bounded positive quantile

Return to the original SQ list, with no deficit-collapse premise, and fix one sufficiently large c. The inherited original-lattice lower covariance envelope and free susceptibility comparison give lambda_R>=aR^(3/2), chi^f_{R,cR}>=b lambda_R, and

\[
 \mathcal J_{cR}^{\rm cut}(K)
 \ge d_c^{\rm cut}\frac{\lambda_R^2}{R^4}
 |\partial_EK|.
\]

The coefficient is 12 beta_c² c² g_c². The old factor 36 used an additional incident-edge count and is not reused here.

Split according to the low-cut event, whose root-mass probability has just been paid. For every M>=0,

\[
 \boxed{
 \nu_{R,cR}^{\rm f}(\mathcal J_{cR}^{\rm cut}\le M)
 \le
 \min\!\left(1,\frac{C}{\lambda_R}
       +C_cM\frac{R^4}{\lambda_R^3}\right).
 }
\]

For fixed M this tends to zero at the stated bound O_c(R^(-3/2)+MR^(-1/2)). It also holds, after division by the sector mass, conditional on any event with a uniform positive probability. No such positive probability is asserted for a proposed separated sector.

For every alpha>0,

\[
 E_{\nu_{R,cR}^{\rm f}}e^{-\alpha\mathcal J_{cR}^{\rm cut}}
 \le
 \min\!\left(1,\frac{C}{\lambda_R}
       +C_c\alpha^{-1}\frac{R^4}{\lambda_R^3}\right).
\]

At alpha=1 this is O_c(R^(-1/2)). Every fixed positive moment diverges at least as a constant times R^(theta/2), eventually. Constants may depend on the fixed c; no growing-c uniformity is proved.

These statements concern the deterministic majorant. They do not lower-bound the actual mixed covariance, do not prove that L_T diverges, and do not disprove actual root confinement.

## Exact mathematical limitation after the improvement

The actual covariance retains the identity

\[
 \operatorname{Cov}_{t,u;K}(\sigma_a\sigma_b,\sigma_c\sigma_d)
 =
 G_{t,u;K}(a,c)G_{t,u;K}(b,d)
 +G_{t,u;K}(a,d)G_{t,u;K}(b,c)
 +\kappa_{4;t,u;K}(a,b,c,d).
\]

The fourth cumulant is nonpositive; the total covariance is nonnegative. The deterministic product substitution loses both this subtraction and the dependence of the weakened two-point functions on K,t,u. The finite-energy estimate shows that removing redundant internal edges alone does not fix that loss.

The concrete unpaid statement is a bounded positive quantile of the actual beta_c N_T+C_T in the actual nu^f law, at one fixed enlarged ratio, along the original SQ list. A new bound must concern this response before the substitution. Partitioning it into shells only partitions nonnegative costs; an inverse-distance two-scale product bound cancels the boundary-area power and supplies no small factor. The proof records these limits without declaring all possible geometric or growing-ratio methods impossible.

The original HLE information-to-spin transfer, fixed pure-power amplitude, full-field-law uniqueness, positive non-Gaussian amplitude and the complete Ward/OS/Möbius conjunction also remain open. This batch has not redefined any of those goals as the geometric lemma.

## ARV: a linear affinity-weighted ordinary-variance budget

The late [QVL source](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md) at 7eda9250d4137e7fb19d04c4a293441e532de9d0 supplies a new unconditional bound in exactly HLE's proper four-source Q law:

\[
 E_Q\sum_{k<T}
 \frac{V_w(H_k)-V_w(H_{k+1})}{V}
 \le\mathcal B(\delta)
 =\min\{1,3(2\delta-\delta^2)/c\}
 \le6\delta/c.
\]

Here T is the same nominal-completion/pre-target-separation stop, c=3-2 delta is the fourth-moment mass, and the variance is the ordinary free-spin variance with the original full Gaussian source. This c is unrelated to the enlarged-box ratio in NBB. Root and the ARV author read QVL's complete proof, including its fixed-prefix/source-cutoff passage and its distinction between fresh free fields and actual source-conditioned spins.

The [ARV proof](../work/affinity-retained-free-variance.md) keeps the HLE lower stop and writes

\[
 d_k=1-\frac{V_w(H_{k\wedge\nu_\epsilon})}{V},
 \qquad a_k=d_{k+1}-d_k\ge0.
\]

At a counted query both possible answers delete the same already selected edge. Therefore a_k and d_(k+1), despite the latter's index, are known before that answer. The pre-answer ratio M_k/R_k<=epsilon^(-1/2) gives

\[
 E_P\sum_{k<\nu_\epsilon}M_ka_k
 \le c\epsilon^{-1/2}\mathcal B(\delta).
\]

The factor c is retained because R is the prefix density of cQ, not Q. This application drops nonnegative initial-event and stopping restrictions; it does not condition the QVL theorem on a reached history.

The exact finite stopped product identity is

\[
 E_P[M_m d_m]+\sum_{k<m}E_P[M_kh_kd_{k+1}]
 =\sum_{k<m}E_P[M_ka_k].
\]

Conditional uniform integrability of M and boundedness of d justify the terminal passage without a mean query count. The resulting new linear budget is

\[
 \boxed{
 E_P[M_{\nu_\epsilon}d_{\nu_\epsilon}]
 +\int d_{k+1}\,d\mathfrak H_A^\epsilon
 \le\min\{\Gamma(A),c\epsilon^{-1/2}\mathcal B(\delta)\}
 \le\frac{6\delta}{\sqrt\epsilon}.
 }
\]

The linear budget itself needs no uniform initial Lp hypothesis. It holds at each fixed real Gaussian scale and uses no H/SQ or collapse premise. Those hypotheses enter only when composing it with HLE's lower-tail theorem.

For every eta>0 it pays

\[
 \mathfrak H_A^\epsilon\{d_{k+1}\ge\eta\}
 \le\frac{6\delta}{\sqrt\epsilon\,\eta}.
\]

On the same HLE H/IP-H collapse family, fixed 1<p<2 and uniform B_p, threshold Lambda=delta^(-theta) with 0<theta<1, and explicit retained crossing mass n_A>=n_0>0, let epsilon=n_0/12. For any fixed 0<zeta<1, the late weak-core class may additionally require

\[
 V_w(H_{k+1})>(1-\delta^{\zeta})V.
\]

The removed affinity mass is O(delta^(1-zeta)). HLE's proof-level lower bound 3n_0/8-o(1) therefore still leaves n_0/4 eventually, preserving the original-P occupation threshold n_0/48 and probability bound (n_0/(8B_p))^(p/(p-1)). No constant is retained by subtracting an error from an already exhausted final bound.

The new content is the linear density-specific budget. Original-P Markov already gave unweighted variance retention; that consequence alone is not counted as a new mechanism. HLE's initial Lp bound plus the old P loss provides an affinity-increment bound of order delta^(1-1/p). ARV improves that directly available bound to the stated linear one using the actual shifted-Q expectation; it makes no optimality claim about all possible earlier arguments.

The free variance retained by the whole graph need not be captured by the active odd block. Fresh/free graph covariance is still not a covariance of actual spins conditioned on sourced-current observations. Neither a legal positive spin-energy trial nor a Binder floor follows. The Q current-deletion geometry is also distinct from NBB's finite-free FK root-mass geometry; ARV does not bound its completion logarithm.

## Review and adoption

Boundary_frontier authored NBB. Global_frontier performed its separate complete independent nonauthor review. Current_frontier's earlier bounded check concerned the coarse-block argument and is not a full review or an adoption vote. Root selected the continuation question and read the complete final proof and review for adoption; no additional independent vote is claimed.

Current_frontier independently proposed and authored the ARV combination. Global_frontier supplied its separate complete nonauthor review after the freeze. Root supplied the comparison task and source-interface check, not an ARV proof step; root is not an ARV coauthor and supplies no additional review vote. Current_frontier's earlier HLE coauthorship is disclosed, not counted as ARV independence.

The complete [NBB review](../work/review-fk-cut-edge-response-and-boundary-density.md), [ARV review](../work/review-affinity-retained-free-variance.md) and [source index](batch86-source-index.json) bind the exact accepted bodies, reading depth and actual correction status. The [NBB author freeze](batch86-author-freeze.md) and [revision archive](batch86-revision.json) preserve the actual first candidates. Canonical proof/review files are exact copies; historical scratch and pending-review wording inside them is left unchanged.

NBB's author-side report check found two omitted plus signs in this resumption's quantile and Laplace displays. They were corrected with exact before/after evidence, separately from the main-proof review history. It was one class of report repair, not a correction to the already frozen NBB manuscript.

No mathematical program, finite-graph enumeration, simulation or formal checker was run. Artifact checks verify identities, expected relative links, the exact overview update and publication scope. A later receipt records actual publication and complete changed-body readback, without self-certifying its own future handoff.
