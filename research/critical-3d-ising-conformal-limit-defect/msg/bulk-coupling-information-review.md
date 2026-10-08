# Independent spatial coupling information review

Research date: 2026-10-08. Read the complete actual [source theorem](bulk-coupling-information.md), equations (1)–(20), and reconstructed its new information bounds, induced-matching argument, and infinite-law passages. Also checked the physical interfaces (LE4)–(LE6) and the required maximal estimate in [local-vacuum-entropy.md](local-vacuum-entropy.md). Result: approved without mathematical correction. The established signed energy comparison, canonical uniqueness, finite local tilt, and critical free-cube error were accepted through their stated interfaces; their earlier proofs were not rerun. The separate full audit of the local thermal note is not duplicated here.

## Signed quadratic upper bound

In (1), the off-diagonal edge sum is ordered, matching the covariance expansion of the finite score variance. Every endpoint separation appearing in either critical crossing product is at least \(\operatorname{dist}_\infty(e,f)\). Consequently each product is at most \(K^2/(1+\operatorname{dist}_\infty(e,f))^2\), and the sum of two products gives the displayed coefficient \(2K^2\). Enlarging the standing propagator constant to the stated \(1+\|x-y\|_\infty\) normalization is valid. Shared endpoints cause no exception, and diagonal variance is bounded by one. This proves (2).

For a finite coupling change, convex interpolation of the actual real couplings remains inside \([-\beta_c,\beta_c]\). The bounded local tilt is identified with the corresponding canonical state, so its logarithmic second derivative is the actual score variance. Integrating the upper bound gives \(\mathcal Q(d)/2\) in each entropy direction. The midpoint convexity gap gives \(\mathcal Q(d)/8\) in the affinity exponent. Thus all of (3), including its factors, is correct. The model is zero external magnetic field; the signed domain here refers to the physical edge couplings.

## Induced matching and two-spin convexity

For fixed orientation \(i\), two distinct anchors in the same mod-three class differ by a nonzero vector in \(3\mathbb Z^3\). Their endpoint pairs cannot overlap. In a differing transverse coordinate their endpoints are at least three apart, and in the edge coordinate their minimum separation is at least two. Thus no nearest-neighbor edge joins two distinct pairs. The \(3\cdot3^3=81\) classes in (4) really are induced matchings.

Conditioning on the complement of any finite selected class leaves independent two-spin blocks. Each endpoint has at most five exterior neighbors, giving \(|A|,|B|\le5\beta_c\), while the internal coupling has magnitude at most \(\beta_c\). Hence each unnormalized energy lies in \([-11\beta_c,11\beta_c]\), and every atom in (5) is at least \(e^{-22\beta_c}/4\).

For \(F(s,t)=v_1s+v_2t+v_3st\),

\[
\operatorname{Var}_\pi F
=\inf_b\sum_{s,t}\pi(s,t)[F(s,t)-b]^2
\ge\frac{e^{-22\beta_c}}4\inf_b\sum_{s,t}[F(s,t)-b]^2
=e^{-22\beta_c}|v|^2.
\]

The last equality uses the centered orthonormal characters under the uniform four-state law. This verifies (6) and the Hessian floor \(c_{\rm fe}I\) for the two-spin log normalizer throughout the convex parameter box.

Both conditional parameter triples are evaluated at the same exterior configuration. Their exterior-field differences can be arbitrary within this box, but their third-coordinate difference is exactly \(d_e\). Strong convexity therefore gives \(c_{\rm fe}d_e^2/2\) for each directed conditional entropy and \(c_{\rm fe}d_e^2/8\) for the negative logarithmic conditional affinity, proving (7). The field coordinates cannot cancel this contribution because the Hessian lower bound is a Euclidean quadratic-form bound on all three characters.

## Complete-law separation and Fisher lower bound

Entropy chain rule over the exterior adds the conditional pair entropies; conditional affinity factorizes over the independent pairs. Affinity disintegration then multiplies the uniform conditional upper bound by an exterior affinity at most one. This proves (8).

If an exterior relative entropy is infinite, the corresponding full entropy lower bound is automatic. Otherwise the relevant exterior absolute continuity allows the two DLR kernels to be compared on a common full-measure set. For affinity, its common exterior square-root measure is absolutely continuous with respect to both exterior marginals, so their different null sets cause no gap. The source correctly notes this issue.

For a finite edge window, one class carries at least \(1/81\) of its squared coupling change. Exhausting the edge windows gives exactly

\[
\frac{c_{\rm fe}}{2\cdot81}=\frac{c_{\rm fe}}{162},
\qquad
\frac{c_{\rm fe}}{8\cdot81}=\frac{c_{\rm fe}}{648}
\]

in (9). If the square sum diverges, the affinity is zero; this, rather than infinite entropy alone, proves mutual singularity.

For a finite score, conditioning on the complement of a selected induced matching leaves on each pair a linear combination of \(s,t,st\). The coefficient of \(st\) is exactly the selected \(a_e\). Other score edges either become constants or contribute only to a pair's linear terms, since no edge joins distinct pairs. Conditional variances add, (6) bounds each by at least \(c_{\rm fe}a_e^2\), and total variance plus the maximal class gives (10) with factor \(1/81\).

The lower argument uses only bounded nearest-neighbor couplings and the DLR property. It does not require criticality, ferromagnetism, or a line-supported change.

## Infinite quadratic-budget passage

For finite truncations, Pinsker and (3) give \(\operatorname{TV}\le\sqrt{\mathcal Q}/2\), as in (11). Convergence of the nonnegative full double sum in (1) makes the budget of every truncation difference tend to zero. The finite-tilt densities are therefore Cauchy in \(L^1(\mu_0)\), giving a mean-one limiting density and total-variation convergence.

Every fixed DLR region eventually sees the limiting couplings on all incident edges. Passing its bounded finite-range kernel identity identifies the limiting law with \(\mu_1\) by canonical uniqueness. Lower semicontinuity passes both relative-entropy upper bounds. Finite reverse entropy then proves the remaining absolute-continuity direction. Affinity continuity under total variation passes its lower bound. Thus (12) is justified, and the unresolved \(\mathcal S<\infty=\mathcal Q\) regime is stated correctly. The line theorem's stronger classification relies on summability along its support and is not imported into three-dimensional edge space.

## Positive local comparison and nonlinear information

The nonlinear part has the narrower domain \(\kappa^0_e=\beta_c\), \(\kappa^1_e=\beta_c-r_e\), with \(0\le r_e\le\beta_c\). In this domain the decreased full ferromagnet dominates the decreased free interior cube. The accepted critical free-cube error and finite interior interpolation therefore give (LE4). The edge covariance used there is controlled by the signed energy theorem specialized to positive couplings, and its reference propagators are bounded by the full critical ones. Shared endpoints and the diagonal source edge are allowed.

For an edge anchored at \(z\), its distance from the observed edge anchored at \(x\) is at least \(\max\{0,\|z-x\|_\infty-2\}\). Thus the kernel can be replaced by \(9/(1+\|z-x\|_\infty)^2\). Dyadic shells bound the interior weighted aggregate by \(CL\,\mathsf MR(x)\). Balancing this with \(C/L\), and clipping by the correlation bound one, gives (14) from (LE4)–(LE6). The comparison includes perturbations outside the chosen cube through the full-model/free-cube ordering; they are not silently omitted. No rate for plus-boundary magnetization or monotonicity of energy covariance is assumed.

For completeness, the maximal-function interface has the claimed strong \(\ell^{3/2}\) scope. The disjoint largest-radius cube selection and triple-radius cover give weak constant 27. Splitting the function at \(\lambda/2\) gives 54, and layer cake gives

\[
\frac{54p\,2^{p-1}}{p-1},
\]

which is \(162\sqrt2\) at \(p=3/2\). This is sufficient for (16); no maximal inequality is assumed for signed aggregate data.

The exact finite physical tilt has source \(-\sum_er_e\sigma_e\). Adding its two directed entropy identities cancels its log normalizer and gives exactly (15). Grouping by the unique positive-orientation anchor yields \(\sum_xR(x)\sqrt{\mathsf MR(x)}\). Hölder with exponents \(3/2,3\), the strong maximal bound, and \((a+b+c)^{3/2}\le\sqrt3\sum a_i^{3/2}\) prove (16). The constant has no support-size, diameter, or amplitude loss within the stated interval.

Adding the signed quadratic entropy bounds gives \(J\le\mathcal Q(r)\); combining it with (16) proves (17). Each entropy separately retains quadratic bound \(\mathcal Q(r)/2\), and each is bounded by the nonlinear Jeffreys budget.

For (18), the midpoint convexity gap is the integral of the log-normalizer second derivative against a triangular kernel of height \(1/4\). The endpoint derivative difference is its unweighted integral, equal to \(J\). Thus \(-\log\mathcal A\le J/4\). Pinsker in both directions gives \(J\ge4\operatorname{TV}^2\). These facts give the exact displayed affinity and total-variation constants with the same nonlinear budget constant.

## Infinite positive change and window scope

Finite truncations of an \(\ell^{3/2}\) positive decrease converge locally to the actual canonical law by compactness, finite-range DLR passage, and critically dominated uniqueness. For each fixed finite spin observation, all limiting atoms are positive by finite energy, so both relative entropies are continuous in that finite marginal. Apply data processing to their **sum** in (17) before passing the truncation limit; this retains the same nonlinear Jeffreys constant. Increasing the finite spin observations then gives the full sum of both relative entropies, each finite. Thus mutual absolute continuity and the infinite nonlinear information bound follow without an assumed infinite exponential density.

The finite-observation affinity lower bound passes first through local convergence and then through observation exhaustion. Total variation is the supremum over the increasing finite observation sigma-fields. These passages establish the infinite versions of (18) without needing total-variation convergence of the coupling truncations in this part of the proof. If the quadratic budget is also finite, the already proved signed result supplies its additional bound, so the minimum remains available. Equation (19) retains the distinct sufficient \(\ell^{3/2}\) and necessary \(\ell^2\) regimes.

In a diameter-\(R\) window, the inverse-square edge kernel has row sum \(O(R)\), while the edge count is \(O(R^3)\). The quadratic budget is therefore \(O(s^2R^4)\), and the nonlinear budget is \(O(s^{3/2}R^3)\), as in (20). The condition \(s_RR^2\to0\) makes the information cost vanish. Conversely \(s_R^2V_R\to\infty\) makes the affinity tend to zero by (9), so complete-law testing becomes asymptotically distinguishing. No equality of these regimes or thermal critical exponent is claimed.

## Verdict

All source equations (1)–(20), constants, signed and positive-cooling domains, finite-source orders of limits, and complete-law information claims pass. The nonlinear theorem is correctly not asserted for arbitrary signed baselines or arbitrary differences of two inhomogeneous cooled models. Neither the physical-spin entropy statements nor their vacuum-normalization interface supplies a positive fourth-deficit amplitude, a continuum energy field, a full mesh limit, or conformal covariance. No source, navigation file, or commit was changed by this review.

## Final prose clarification

Read the saved clarification in the infinite positive-decrease paragraph after completing the review. It now explicitly applies data processing to the sum of the two directed finite-observation entropies, then takes their monotone observation limits. This accurately states the same-constant Jeffreys passage reconstructed above. No equation changed; the complete source remains approved.

The additional saved precision after (14) was also checked: GKS compares the response-edge correlation in the decreased full model with its free-cube value. The revised wording correctly excludes stochastic ordering of the full spin laws and monotonicity of energy covariance. This is a scope clarification of the already reviewed comparison, with no mathematical change.

## Canonical promotion review

Read the complete actual [canonical theorem](../work/bulk-coupling-information.md) and compared it with the final reviewed source. Approved without correction. All twenty equations and their proof text, including the two final precision edits, are preserved. The differences are destination-relative links and review provenance. The dependency and review links point to their intended saved files.

Also read the newly appended paragraph in [line-coupling-equivalence.md](../work/line-coupling-equivalence.md). It correctly distinguishes the sufficient spatial inverse-square quadratic budget from the universal divergent-square-sum singularity condition, retains their gap in general geometry, and limits the nonlinear three-halves bound to positive decreases from the homogeneous critical ferromagnet. It preserves the earlier exact line classification's line-support scope. This was a saved-file promotion and pointer check; the completed proof audit was not repeated. No source, canonical file, navigation file, or commit was changed by this check.
