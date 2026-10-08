# Independent boundary-prediction deletion review

Research date: 2026-10-08. The complete saved manuscript [boundary-prediction-deletion.md](boundary-prediction-deletion.md), equations (BP1)–(BP16), was read and reconstructed independently. The added calibration (BP11a) was then read from the updated file and checked as well. The accepted [separator and critical stopping-entropy note](stopping-core-separator-cost.md) was read for its exact definitions and identities; the [linear-capacity obstruction](linear-capacity-obstruction.md) was read to check the scope of the excluded singleton substitution. The primary Ding–Song–Sun statements were reopened directly. **The mathematical audit passes. No correction to the manuscript is required.**

## Primary interface

[Ding–Song–Sun, arXiv:2107.09243v3, page 2](https://arxiv.org/pdf/2107.09243v3#page=2), allows arbitrary-sign background fields. Corollary 1.3, equation (1.4), bounds truncated covariance by the zero-field two-point function on the same graph. Theorem 1.1, equation (1.3), bounds the magnetization difference under opposite nonnegative field perturbations by its zero-background counterpart. Its admissibility condition permits infinite pinning at one vertex when the background field there is finite. The paper's remarks explicitly distinguish these comparisons from monotonicity under scaling a mixed-sign field. The manuscript uses exactly these interfaces and does not assert the latter monotonicity.

For (BP2), conditioning the boundary spins removes their vertices and leaves the same nonnegative pair couplings on the remaining graph, together with finite fields of arbitrary sign. The covariance corollary therefore compares with the correct induced zero-field graph. FKG supplies the lower bound even for these mixed fields. For (BP6), the previously revealed vertices are removed before applying the singleton-pin comparison; its reference two-point function is consequently on \(G\setminus B_{<j}\), as displayed.

## Finite covariance and martingale identity

The total-covariance formula gives

\[
\Delta_B^G(x,y)
=P_B^G(x,y)
+\mathbb E\operatorname{Cov}(\sigma_x,\sigma_y\mid\sigma_B)
-G_{G\setminus B}(x,y)
\le P_B^G(x,y).
\]

GKS supplies \(\Delta_B^G\ge0\), and nonnegative conditional covariance supplies \(P_B^G(x,y)\le G_G(x,y)\). This reconstructs every entrywise comparison in (BP3). Independently, conditional expectation is an orthogonal projection, so its covariance matrix is positive semidefinite and is dominated in Loewner order by the original covariance matrix. Nothing identifies the deletion-difference matrix with a positive semidefinite matrix. The manuscript keeps these two orders separate.

For a fixed revealed past, any function of the next binary spin has the form \(A+a\sigma_{b_j}\). Taking its conditional expectation gives (BP5) exactly, with the half-difference coefficient in (BP4). The two conditional signs have positive probability because the finite couplings and induced fields are finite. The singleton boundary theorem bounds the half-difference by \(G_{G\setminus B_{<j}}(x,b_j)\); the factor two cancels correctly. Ferromagnetic boundary monotonicity makes this coefficient nonnegative.

For distinct revelation times \(i<j\), a time-\(i\) martingale increment is measurable with respect to \(\mathcal F_{j-1}\), whereas the conditional mean of the time-\(j\) increment is zero. Both cross-time products therefore vanish. At a common time, conditioning on the past gives precisely

\[
\mathbb E[(M_{x,j}-M_{x,j-1})(M_{y,j}-M_{y,j-1})]
=\mathbb E[a_{x,j}a_{y,j}(1-\mu_j^2)].
\]

This proves (BP7), including its nonnegative summands and its conditional-variance factor. Bounding that variance by one and then using the deterministic deleted-domain estimates proves the first inequality of (BP8) for every order. GKS compares those zero-field deleted-domain correlations with the original ones and proves the second inequality. No conditional covariance matrix order, exchange of revelation rules, or modified charge-record law enters this step.

As an independent finite check of the constants, take the path \(x-b_1-b_2-y\) with edge tangents \(p,t,q\in(0,1)\), and let \(B=\{b_1,b_2\}\). Then

\[
\Delta_B^G(x,y)=P_B^G(x,y)=ptq,
\qquad
\sum_{b\in B}G_G(x,b)G_G(y,b)=2ptq.
\]

Revealing \(b_1\) first gives the entire projection covariance in the first increment and zero in the second, since \(x\) is conditionally independent of \(b_2\) given \(b_1\). The reverse order gives the analogous identity. Thus the coefficient-one sequential bound and a strict finite improvement over the original sum are consistent without asserting any new critical-scale gain.

## Complete odd projection

Spin-flip symmetry makes the boundary conditional mean odd. The odd subset monomials form a basis of the whole odd-function space on \(\{\pm1\}^B\). Because the boundary marginal has full support, their Gram matrix is positive definite. The tower property gives

\[
\langle m_x^B\sigma_I\rangle
=\langle\sigma_x\sigma_I\rangle=v_x(I),
\]

so the coefficient equation is \(Kc_x=v_x\). Contracting the two coefficient vectors with their actual Gram matrix gives \(P_B^G(x,y)=v_x^{\mathsf T}K^{-1}v_y\), with no centering term because all odd means vanish. This verifies (BP9)–(BP10).

For two boundary vertices the odd basis consists of their two individual spins, and inversion of the matrix with diagonal one and off-diagonal \(g\) gives (BP11). For three or more boundary vertices, singleton projection is a projection onto a potentially proper subspace. Its deficit from the full projection is positive semidefinite as a matrix, which does not give the entrywise upper bound on deletion loss needed here. The linked \(K_{2,3}\) obstruction has a nonzero cubic term and exhibits the claimed failure. The manuscript retains the complete odd basis rather than treating that basis as Gaussian or orthogonal under the interacting law.

The added (BP11a) is also correct. Conditional independence of the two endpoints given the three intermediate spins gives \(P_B^G(x,y)=G_G(x,y)=a\), since deleting those intermediate vertices disconnects the endpoints. Using the companion's exact \(a\) and \(g\), direct subtraction gives

\[
3g^2-a
=\frac{q\{3(1+q)^4-(3+q^2)(1+3q^2)\}}{(1+3q^2)^2}
=\frac{4q^2(3+2q+3q^2)}{(1+3q^2)^2}>0.
\]

The subdivision preserves the joint marginal of the endpoints and the three boundary spins, as well as the disconnection after their deletion. Hence it preserves this prediction covariance and strict comparison at effective \(t=\tanh^2\beta_c\in(0,1)\). The manuscript correctly confines this calibration to the stated finite induced cubic graph and claims no full-lattice asymptotic consequence.

## Fixed-set critical limit

For a fixed finite \(B\), condition on all spins outside \(B\). The interaction energy involving \(B\) lies between \(-J_B\) and \(J_B\), independently of the exterior spin values. Hence every pattern has conditional, and therefore marginal, probability at least \(2^{-|B|}e^{-2J_B}\). This bound is uniform over all sufficiently large free boxes for that fixed set.

For a coefficient vector \(c\) in the odd basis, orthogonality under the uniform cube measure then gives

\[
c^{\mathsf T}Kc
\ge2^{-|B|}e^{-2J_B}\sum_{s\in\{\pm1\}^B}
\left(\sum_Ic_I\sigma_I(s)\right)^2
=e^{-2J_B}\lVert c\rVert_2^2.
\]

Thus the stated Gram eigenvalue bound is correct. Local-moment convergence, fixed dimension, and continuity of inversion pass (BP10) to the critical state. Conditional pattern probabilities and finite conditional expectations also converge because their denominators stay positive, so the sequential formulas pass for each fixed ordering.

Removing the fixed set's incident edges is a bounded positive local Boltzmann tilt; the isolated deleted spins do not affect exterior correlations. The free-box covariance limits on every fixed deleted graph therefore agree with the tilt construction used in the manuscript. This verifies the passage of (BP1)–(BP11). The eigenvalue bound can decay rapidly with \(|B|\), but no uniform estimate for growing sets is used. Each record and each enclosing set are fixed before their thermodynamic limit.

## Separator and entropy normalization

For an enclosing set \(D\supseteq V(F)\), the accepted separator identity leaves the exterior graph unchanged when the internal deleted edges are restored after deleting \(\Sigma_D\). GKS therefore gives the precise comparison in (BP13), and (BP3) applies with \(B=\Sigma_D\). Both response endpoints are outside \(D\), hence outside this deletion boundary.

For exterior response edges, the baseline tangent remains \(t_c\) after deleting \(F\). Their two vacuum means therefore differ by exactly \(2a_c\) times the corresponding two-point difference; the common \(-t_c\) term cancels. Edges meeting \(D\) pay at most \(m_*\). These facts establish the pathwise upper bound by \(\mathfrak B_W^{\rm pred}(D)\) with the constants in (BP12)–(BP14).

The inequality holds for every fixed finite \(D\), so the infimum can be taken after the critical limit. The family is countable, making the resulting record functional measurable. The entrywise bound (BP8) compares each prediction cost with the old separator cost on the same \(D\), and infima preserve that inequality. Choosing \(D\supseteq V(F)\cup V(W)\) yields the uniform bound \(m_*|W|\). This proves the full chain (BP15) without interchanging a volume limit and a domain optimization or imposing a moment bound on the random record size.

Finally, accepted equations (17)–(18) of the stopping-entropy note imply exactly

\[
L(\tau)+\mathcal K(\tau)
=\tau\delta_0
+\tau\mathbb E_{\zeta_0}\mathcal M_W(0,F)
-\mathbb E_{\zeta_0}\int_0^\tau\mathcal M_W(u,F)\,du.
\]

Dropping the nonnegative final integral, applying (BP15), dividing by \(\tau>0\), and using the accepted \(\delta_0\ge0\) gives (BP16) with its stated positive part. The cost is bounded under the actual original critical record law. The original four profiles and their common normalization occur in every charged normalizer and record law used here. The argument only estimates the baseline cost; it neither compares the projection across cooled models nor invokes a domain-monotonicity property of \(P_B\).

## Scope

The audit verifies the new finite prediction bound, the complete finite-moment representation, and the improved actual-critical endpoint certificate. It supplies no upper bound on the optimized average at growing source scale and no nonzero continuum fourth amplitude. No numerical scan, script, accepted-proof rerun, navigation edit, or commit was used. Only this review file was written.

## Canonical consistency

The complete canonical consolidation [Boundary prediction bounds the deletion cost](../work/boundary-prediction-deletion.md), equations (1)–(8), was subsequently read against the audited source. **Canonical consistency and scope review passes.**

Equations (1)–(4) preserve the entrywise deletion theorem, the separate Loewner projection statement, the exact martingale variance factor, every-order deleted-domain bound, complete odd-monomial Gram formula, and fixed-set critical passage. The counterexample gap (5) matches (LC8), and its strict nonlinear improvement (6) matches (BP11a). The finite induced cubic realization retains its effective tangent and its finite-graph scope. Equations (7)–(8) retain the baseline critical degree constants, the countable separator infimum, the bounded actual-law average, and the original-source entropy normalization. No full-lattice counterexample, monotonicity under cooling, growing-set inverse estimate, or continuum amplitude claim was introduced.

One wording correction was requested during this read: the quantity below one in the one-pair-current diagnostic is the **expected** weighted occupation, not the occupation in every configuration. That word was added by the canonical author and reread in the saved canonical file. The finite nonnegative coupling assumption was also made explicit and reread. No formula required correction. This was a consolidation check; no proofs or scripts were rerun, and only the present review file was edited by the reviewer.
