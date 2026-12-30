# Independent review of the current path comparisons

Reviewed 2026-10-06 by an agent separate from both proof authors. This review covers [simultaneous-current-paths.md](simultaneous-current-paths.md), including its ordered-limit amendment and its obstruction to universal source-motion decorrelation, and [current-endpoint-response.md](current-endpoint-response.md), including the support, total variation, second-moment and entropy estimates. The conclusions below come from checking the proofs and their hypotheses. Finite enumeration is a separate regression check.

**Conclusion.** The finite-graph identities and inequalities are valid. The macroscopic consequences are valid under their explicitly stated two-point ratio assumptions and the order of limits in simultaneous Eq. (12a) and endpoint Eq. (12). These results control the connections added by deterministic paths. They do not control the change of probability measure caused by the factorial tilt, establish the assumed two-point scaling, or prove conformal covariance. Two citation/wording corrections and one substantive clarification of limit quantifiers were identified; their status is recorded in §7.

## 1. Component factorization and source hypotheses

For a finite connected graph with strictly positive couplings, all even-source current partition functions used as denominators are positive. Zero field is needed for the displayed even-source current convention. No infinite-volume assertion is needed in the finite proofs.

In simultaneous Eq. (2), fix a component \(C\) containing \(s,t\) and excluding the two sources of \(A\). Every crossing edge has zero count in both currents. The constrained inside sum is the same for source laws \((A,B)\) and \((\varnothing,B)\): its source sets are \(\varnothing,B\). The exterior sums differ by

\[
\frac{Z_A(G\setminus C)Z_\varnothing(G\setminus C)}{Z_A(G)Z_B(G)}
\quad\hbox{versus}\quad
\frac{Z_\varnothing(G\setminus C)^2}{Z_\varnothing(G)Z_B(G)}.
\]

Their ratio is exactly \(g_A(G\setminus C)/g_A(G)\). There is no missing partition factor. If the deleted graph has a component containing an odd number of \(A\)-sources, its numerator vanishes, as required. The corresponding statement for a component avoiding all four sources produces the product of the two correlation ratios in simultaneous Eq. (3).

GKS applies because deleting the component can be implemented by decreasing incident nonnegative couplings to zero while all sources of the retained spin monomial remain outside it. Integrating out the resulting independent deleted spins leaves the required induced graph. This establishes the correlation-ratio upper bounds without assuming stochastic monotonicity under changing current sources. The same argument covers an arbitrary even \(A\) in endpoint Eq. (2).

The two rooted identities are correctly normalized:

\[
\mathbb P^{\varnothing,st}(z\leftrightarrow s)
=\frac{G_{zs}G_{zt}}{G_{st}},
\qquad
\mathbb P^{\varnothing,\varnothing}(u\leftrightarrow v)=G_{uv}^2.
\]

For the first identity, currents with sources \(\{s,z\},\{z,t\}\) already connect the three roots in their union. Switching to \(\varnothing,\{s,t\}\) retains precisely the event that \(z\) joins the sourced component. The second is switching from two copies of \(\{u,v\}\). When roots coincide, the stated \(G_{uu}=1\) convention gives the correct probability one. The finite-set union bounds therefore remain valid for sets containing roots, although such intersections make the resulting estimate uninformative for scaling.

The rooted first identity is also stated in Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Eq. (A.10). The cluster-removal argument is an application of the same finite-current factorization used in that paper's Appendix A.1; it should not be presented as a claim of literature priority. The paper's four-dimensional limit results are not inputs here.

## 2. The simultaneous topology requires the sourceless term

On the failure of the original connection event, there are two distinct sourced union components \(C_1,C_2\). Each contains its entire designated pair, because an individual current with exactly two sources connects those sources. Every other union component is source-free.

Contract all original union components. Let \(S_\alpha\) be the set of contracted vertices met by \(\Gamma_\alpha\), together with the vertex for \(C_\alpha\). The assumption that every connected component of \(\Gamma_\alpha\) contains a source from its own pair makes all vertices of \(S_\alpha\) connected by that family of added edges. All new edges belong to one of these two families. Hence the added graph connects \(C_1\) to \(C_2\) only if \(S_1\cap S_2\ne\varnothing\).

An intersection at \(C_2\) means that \(\Gamma_1\) meets the opposite sourced component; an intersection at \(C_1\) gives the symmetric event. Every other intersection is an original source-free component meeting both path families. This proves completeness of the three cases in simultaneous §2. In particular, two families can meet different vertices of the same source-free component while neither meets the opposite sourced component. Such configurations are not covered by the first two cases.

For fixed vertices \(u,v\) in the third case, component factorization followed by the sourceless rooted identity bounds the probability by \(G_{uv}^2\). Summing over both vertex sets yields the third term of simultaneous Eq. (5). The cross term is necessary in this proof; it cannot be dropped on the ground that each path already attaches to its own source pair.

A deterministic intersection of the two families is included. The common vertex belongs either to a sourced component, giving one of the first cases, or to a source-free component. The latter case has \(u=v\) and upper bound \(G_{uu}^2=1\). Thus intersections do not invalidate the finite theorem. Positive separation of the two families is an extra hypothesis for the subsequent smallness result.

For a single connected walk anchored at the final source, every added vertex is attached to the first sourced component. A connection is created precisely when the original opposite sourced component meets that walk. Source-free components cannot create a new fourth possibility. This validates the sharper endpoint Eq. (8) and its exclusion of final first-pair source vertices from the union bound.

## 3. Factorial reweighting, parity, and the sign of the error

For any fixed nonnegative integer edge array \(k\), the decisive identity is

\[
w(n)\prod_e\frac{(n_e)_{k_e}}{J_e^{k_e}}
=w(n-k)\mathbf1_{\{n\ge k\}}.
\]

On its nonzero support, \(n\mapsto m=n-k\) is a bijection between the original source constraint and the constraint with sources toggled by \(\partial k\). The parity boundary of the traversal count of a walk is its two endpoints, with cancellation for a closed walk. Adding two walks uses symmetric difference of all endpoints, including any coincidences between original and final labels.

It follows that the normalization is \(Z_{A_0}/Z_{A_1}=g_{A_0}/g_{A_1}\), as in simultaneous Eq. (6), rather than its reciprocal. The two independent normalized tilts have product expectation one. Endpoint Eq. (6) and simultaneous Eq. (7) are the same identity with the test function evaluated before or after the shift. Negative entries of \(n-k\) are never evaluated on a nonzero-weight term.

Repeated traversals, backward traversals and closed walks cause no problem because the boundary uses parity and the weight uses the full integer count. Replacing falling factorials by ordinary powers would fail already for an edge traversed twice. A stationary label must still be included as a vertex when checking the attachment assumptions, as the simultaneous note does.

After adding the walks to final currents, each old source is joined to its corresponding final source. Thus the original anchor event evaluated on the shifted currents is the final anchor event after adding the deterministic support. Writing its extra probability as \(R_\Gamma\ge0\) gives

\[
\mathbb E_0[L\mathbf1_{E_0}]=p_1+R_\Gamma,
\qquad
p_1-p_0=\operatorname{Cov}_0(L,\mathbf1_{E_0})-R_\Gamma.
\]

Both the sign and the probability law of the remainder in simultaneous Eq. (8) are correct: it is evaluated under the **final** source laws. The one-path formula has the same sign. For a closed path, the two source sets agree and the covariance equals the nonnegative geometric gain. None of these identities bounds the covariance for an open path by the geometric gain alone.

For one edge, deleting one quantum changes the union support only when the moved current has count one and the other current has count zero on that edge. Its occupation factor is then exactly one. Consequently the original deletion-pivotal probability is \(m_eR_e\), with \(m_e=\mathbb E^A n_e\), exactly as in endpoint Eq. (13).

Conditioned on all other edge counts, the count on \(e\) is a Poisson weight restricted to one parity. Its conditional mean is \(J_e\tanh J_e\) or \(J_e\coth J_e\). Averaging proves the asserted source- and volume-uniform bound \(m_e\le J_e\coth J_e\). This checks the one-edge prefactor without assuming a uniform correlation ratio for adjacent source positions.

## 4. Critical passage and the strength of the error estimates

Under the explicitly assumed upper and lower bounds, each source-to-opposite-path summand is \(O(a^{2\Delta})\). The source-free summand is \(O(a^{4\Delta})\). With \(O(a^{-1})\) vertices in each family, simultaneous Eq. (12) follows with precisely the two powers stated. The more general vertex-count exponents in Eq. (13) also follow directly.

For fixed \(a\), all paths and endpoints are finite. In sufficiently large free boxes, GKS bounds numerator correlations by their infinite-volume values. Convergence of the two final-pair denominators gives a lower bound at least half the prescribed critical lower bound. All finite-box connection probabilities \(p_j^\Lambda(a)\) converge through their four-spin ratio, whose two denominators are positive. Therefore

\[
\begin{aligned}
&\left|\operatorname{Cov}_{\Lambda}(L,\mathbf1_{E_0})
 -[p_1^{\rm crit}(a)-p_0^{\rm crit}(a)]\right|\\
&\qquad\le R_\Gamma^\Lambda
 +|p_1^\Lambda(a)-p_1^{\rm crit}(a)|
 +|p_0^\Lambda(a)-p_0^{\rm crit}(a)|.
\end{aligned}
\]

This proves the revised ordered limsup in simultaneous Eq. (12a). Endpoint Eq. (12) is justified in the same way. It is not necessary to identify an infinite-volume limit of the separate nonlocal gain event, or of a current tilt with growing support. The earlier loose formulation using an arbitrary sequence of boxes approximating vanishing correlations was insufficient: absolute correlation errors do not ensure convergence of their normalized ratios. The revised paragraph correctly requires the appropriate ratio and relative-denominator control for a diagonal sequence.

The one-edge error is \(O(a^{2\Delta})\), so a fixed finite sum with uniformly bounded signed coefficients remains negligible after division by \(a\), for \(\Delta>1/2\). This removes the pivotal term from the previously defined first-order fourth-current response under the retained separated scaling hypotheses.

The full macroscopic path error is only \(O(a^{2\Delta-1})+O(a^{4\Delta-2})=o(1)\). That estimate must not be divided by another power of \(a\) to claim an infinitesimal Ward bound. The finite-motion and one-edge consequences have different error scales. The notes' displayed conclusions respect that distinction.

The two-point hypotheses remain unproved for the actual three-dimensional critical model. Neither an arbitrary-subsequence magnetization limit nor the ordinary infrared upper bound by itself supplies the required locally uniform positive ratios. The finite bound remains valid without those hypotheses, but its three explicit sums would then need an independent estimate.

## 5. Likelihood singularity and the restriction to conformal motions

The entropy addition in endpoint §5 is correct. The tilted measure has density \(\widehat T_\gamma\) on the original source space and is supported on \(S_\gamma=\{n\ge k\}\). With \(\varrho=Z_{A'}/Z_A\), the exact change of variables gives

\[
\mu(S_\gamma)
=\varrho\,\mathbb E^{A'}\prod_e
\frac{J_e^{k_e}m_e!}{(m_e+k_e)!}
\le\varrho\prod_e\frac{J_e^{k_e}}{k_e!}.
\]

The subsequent bounds on total variation, second moment and relative entropy follow from \(\nu(S_\gamma)=1\), Cauchy–Schwarz, and conditioning \(\mu\) on \(S_\gamma\), respectively. All factorial tilts have finite polynomial moments and entropy in a finite graph. No asymptotic interchange is used to prove these inequalities.

At uniform \(0<J<1\), the displayed \(J^\ell\) bound follows even with repeated edges, since all \(k_e!\ge1\). For a closed path \(\varrho=1\) exactly. For an open path the stated conclusion requires bounded \(\varrho\), as the note says. The use of \(\beta_c(\mathbb Z^3)<1\) is justified by ferromagnetic comparison with a coordinate plane and the square-lattice critical value; it does not assume a three-dimensional critical exponent. Thus a small full likelihood distance is demonstrably unavailable for these deterministic tilts, even when their covariance with this particular connection event vanishes.

The added argument in simultaneous §5 also passes. If every separated deterministic motion gave vanishing tilt covariance, the finite transport formula and vanishing gain would make a continuous limiting \(p\) constant on the connected configuration space of four distinct points in three dimensions. Switching the pairing bounds this constant by the cross-pair correlation product divided by the within-pair product. For a positive Riesz two-point limit, separating the two pairs by \(R\to\infty\) forces that bound to zero. The conclusion is that such universal decorrelation annihilates the connected four-point sector. It is not used as an unsupported general theorem that every limiting law with zero fourth cumulant is Gaussian.

Accordingly, the unproved cancellation must distinguish conformal motions from arbitrary source movements. A positive four-point defect may depend on conformal cross ratios. Closed-path insensitivity alone cannot establish the required open-path invariance.

## 6. Comparison with read-only predecessor work

The comparison here is against the pinned baseline `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`; it is not an exhaustive literature novelty claim.

| Read-only predecessor | Relevant proof content | Difference from the present path result |
| --- | --- | --- |
| [current-source-transport.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/current-source-transport.md), Eqs. (2), (7), (8), (12), critical passage | One-edge factorial source transport, covariance minus deletion pivot, incident-edge pivotal budget, exact fourth-order difference | These ingredients were already proved. The present quantitative component bound improves the pivotal size under the candidate exponent and controls entire simultaneous paths, including a sourceless bridge. |
| [sparse-interface-current-decoupling.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/sparse-interface-current-decoupling.md), Eqs. (12), (13) and surrounding source average | Source-averaged graph-block comparison through sparse terminals, with nonnegative sector weights and square-correlation connection budgets | Its averaging cancels rare-sector denominators and is essential. It does not state the fixed-endpoint factorial transport identity under the unchanged graph, nor justify removing fixed-source denominators. |
| [sparse-bond-response.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/sparse-bond-response.md) | Source-weighted non-Gaussian defect bounds from sparse bond weakening, with the needed second-order response distinction | This is a coupling perturbation and a source average, not simultaneous endpoint motion. |
| [sparse-deletion.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/sparse-deletion.md), thinning and hole-response sections | Random component thinning, local deletion effects and pair-hole remainders | These do not supply the new fixed-endpoint path-gain estimate. |
| [current-occupation-restart.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/current-occupation-restart.md) | Obstructions to uniform conditional restart and unsuppressed source occupation budgets | These reinforce the need to control the specified centered response; they do not make the factorial likelihood close to one. |

The source copies used for this comparison have Git blob hashes, respectively, `2beace67bf155cf0aff62f71cf0e680e7b92a04c`, `de14aca85e8ef66214f6b34225c36fe22873941d`, `d560d6a3ea6ec847adf9a8c42180d88468a1023b`, `4a9bf77bd81374764d10db088e57396a55b498f5`, and `33a9eea76729e0260d23679ac5459092931f4f28`. No predecessor file was modified.

## 7. Corrections and verification scope

The mathematical review identified one quantifier issue, now repaired: simultaneous §4 needed the free-box limit before the mesh limit, or an explicit relative-accuracy condition for a diagonal sequence. Equation (12a) and its following paragraph incorporate that repair.

The switching reference in the simultaneous note originally named Lemma 3.1 in arXiv:1912.07973v4. The correct reference is Lemma 3.3, Eq. (3.6), now incorporated. Endpoint §1 has an additional bibliographic precision to apply: the presently linked [arXiv:1607.06933v2 PDF](https://arxiv.org/pdf/1607.06933v2) states Lemma 3.1 on PDF page 9; pages 10–11 do not contain the claimed counting proof. A safe citation names that statement and uses Aizenman–Duminil-Copin v4 Lemma 3.3 for its combinatorial proof. The endpoint phrase “positive with mean one” should read “nonnegative with mean one,” because the tilt vanishes outside \(S_\gamma\). These are citation and wording corrections, with no change to the established inequalities.

The coordinating author reports that the exact simultaneous checker passes on an eight-cycle, including positive gain exclusively through a source-free component, repeated traversals and overlapping path supports. Its abandoned six-vertex geometry did not isolate the source-free branch and is recorded as such. This review's proof conclusions do not rely on those calculations. The computations test finite algebra and selected topologies; they do not certify a critical two-point estimate, a source-tilt cancellation or any infinite-volume conformal limit.

What remains open is explicit: establish the needed two-point input for the prescribed critical state; prove cancellation of the centered factorial response for conformally related source tuples; extend an actual mechanism to the full even-moment hierarchy; and construct the required full-sequence non-Gaussian random-distribution limit with the original normalization, OS properties and Möbius quantifiers. The present results close a conditional geometric part of that program, not those remaining steps.
