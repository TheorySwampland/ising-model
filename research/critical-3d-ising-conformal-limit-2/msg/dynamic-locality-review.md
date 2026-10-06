# Heat-bath locality audit

Date: 2026-10-06. This audit checks [the complete heat-bath note](dynamic-locality.md), including the force factorization in equation (20). The review concerns validity of the displayed arguments, not a literature novelty claim.

**Verdict: pass.** The exact covariance, strict covariance sum, drift scaling, and energy-lowering correction are valid in the stated Gibbs state. The cylinder-form limit and force central-limit statement retain their explicit static hypotheses. Neither argument identifies a dynamical scaling limit or excludes the Gaussian static branch.

## Exact estimate

* The binary conditional identity gives \(\mathbb E[\eta_xF]=\mathbb E[v_xD_xF]\). It yields diagonal covariance \(q\), nearest-neighbor covariance \(-b\), and zero covariance at every other separation. Counting each unoriented edge once gives exactly \(r_0=q-6b\) in (6), including edges leaving the weight support.
* The residue condition modulo seven has minimum nonzero lattice distance three. Therefore the selected spins are conditionally independent, and each nearest-neighbor star contains at most one selected spin. The distance-two shell contains eighteen sites, all outside the selected set. Its all-plus probability is at least \(p_\beta^{18}\), while its coefficient obeys \(A_\beta\ge1/4\). The selected-site density \(1/7\) gives \(r_0\ge v_*p_\beta^{18}/(16\cdot7)\). An additional independent check confirmed this entire argument.
* The identities \(\tau_aw_a^2=c^2a^3\) and \(w_a^2a^{-3}=c^2a^{3-p}\) give (11)–(13). The edge-square sum is \(O(a^{-1})\), two powers below the diagonal sum. The squared accelerated drift therefore grows as \(c^2r_0a^{p-3}\int f^2\).
* The seven-point convolution bound gives \(\mathcal E(LX_a,LX_a)\le49w_a^2\sum_xf(ax)^2\). Together with \(\mathcal E(X_a,LX_a)=-\|LX_a\|_2^2\), the choice \(\epsilon=r_0/49\) proves the energy reduction \(r_0^2/49\) in (15). The correction tends to zero in \(L^2\) for every \(p<3\).

## Limit passage

For (16), evaluating the first derivative at the actual spin configuration gives a one-spin remainder \(O(w_a^2)\). The product remainder, multiplied by the acceleration and summed over the support, is \(O(\tau_aw_a^3a^{-3})=O(w_a)\). No unproved dynamical replacement is used.

For every bounded local function \(V\), a sufficiently large positive spin sum \(A\) makes \(A\pm V\) increasing. Adding the two same-sign and the two opposite-sign FKG inequalities separately gives \(|\operatorname{Cov}(V_x,V_y)|\le\operatorname{Cov}(A_x,A_y)\). The power envelope then bounds the variance of each compact weighted average by \(O(a^p)\). This applies both to \(v_x\) and to the signed radius-two function \(K_x\). It justifies both replacement steps without assuming independence from the field observables.

The force characteristic-function proof also passes. Its summed binary-expansion error is \(O(a^{3/2})\); its static-field cross term is \(O(a^{(3-p)/2})\); replacing neighboring smooth weights costs \(O(a)\). Since \(\mathbb E K_x=r_0\), the weighted-average error is \(O(a^{p/2}+a)\) in \(L^2\). These bounds are uniform for bounded \(t\), so integrating the approximate scalar equation proves the stated quantitative factorization (20), also for negative \(t\). Linear combinations of tests give the claimed joint Gaussian smears and independence from any convergent static vector. The rate simplifies to \(O(a^{p/2})\) throughout the displayed interval \(1<p\le3/2\).

## Scope

The Mosco obstruction is correctly conditional on an identification under which \(X_a\) strongly converges to the proposed limiting observable. The vanishing correction preserves that strong limit, and its strictly smaller upper energy violates the candidate liminf inequality. Small lattice \(L^2\) distance alone does not construct the static limit or the identification. No value of the fully relaxed coefficient follows.

With the specified unitary Fourier convention, the **negative** right time derivative of (18) is \(m\int fg\). The positive Gaussian covariance therefore supplies the claimed gradient form with fractional precision \(A^{-1}|\xi|^{3-p}\). Its existence establishes compatibility, not convergence of the Ising dynamics to this comparison process.

The force theorem states equal-time finite-dimensional convergence. It does not claim time-white noise, distribution-valued tightness, convergence of integrated forces, or a Markovian limiting field dynamics. The exact identity relating \(R_a(f)\) to the accelerated drift also implies divergence of the latter's magnitude in probability under the force theorem's power-envelope premise: a shrinking interval around zero has vanishing probability for a sequence converging to the nondegenerate Gaussian residual. This does not obstruct temporal averaging.

The added unconditional force-only corollary also passes. The native critical bound \(q(n)\le C(1+n)^{-1}\), together with MMS \(G(x)\le q(|x|_\infty)\), supplies the required \(p=1\) envelope in the specified critical free state; these inputs are explicitly recorded in [the cited provenance](scale-conformal.md#provenance). Setting \(\theta=0\) in (20) removes every static-field premise, and its error is \(O(a^{1/2}+a)=O(a^{1/2})\). The force normalization is independent of \(p\), so this establishes the stated actual-model white-noise smear limit without a hypothetical scaling law.
