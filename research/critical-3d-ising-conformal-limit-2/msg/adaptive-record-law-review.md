# Adaptive record law: independent review

Date: 2026-10-07. The complete [main proof](adaptive-record-law.md), equations (1)–(17), passes independent review. The adaptive positive-envelope contraction, its integrated finite-source law consequence, the actual \(n/R\) budget, and the record-scale \(W_2\) separation have the stated scope. No mathematical correction is required.

This audit independently reconstructs the proof, reads [product-record-stability](product-record-stability.md) in full, and checks the required normalization and record-scale argument in the peer proof at commit `80362ff71d0c2ad8f77d6067fa68ac17e903bca5`, especially equations (3.3)–(3.15). It does not certify unrelated parts of that peer package. A separate probability check of the adaptive lemma agrees. Only this review file was written; no numerical test or commit was needed.

## Sequential conditioning

At a compatible baseline output, the site-product likelihood adds only actual signed fields or pins to the original ferromagnetic pair law. Conditioning also on the independent seed changes no spin probabilities. Once this baseline, seed, and past answers are fixed, the policy's next decision is determined. Conditioning on that decision imposes no further weighting on configurations compatible with the revealed spins. This proves the required posterior description at each step without treating the entire adaptive transcript as a product channel.

For a query with positive conditional spin variance, FKG applied separately to \(M+F\) and \(M-F\) gives

\[
d_j(M)+d_j(F)\ge0,\qquad
d_j(M)-d_j(F)\ge0.
\]

The factor \(1/2\) in the definition of the slopes makes the regression identity (2) exact. Therefore the conditional squared increments have the same variance factor and satisfy the claimed comparison. Conditional martingale orthogonality sums them to (3), also after fixing the initial baseline and seed. Repeated queries, already pinned sites, and stopped steps have zero increment, so no conditioning on an impossible sign is needed.

The query influence estimate uses finite changes, rather than dividing a covariance estimate by the conditional spin variance. [DSS Theorem 1.1](https://arxiv.org/html/2107.09243v3) allows arbitrary signed background fields and an infinite nonnegative perturbation at an unpinned site. Delete prior pins, apply that theorem to pin the queried site to either sign, and use zero-field domain comparison. This gives \(0\le d_j(M)\le A(I_j)\), including a source term at the queried site. Consequently (4) follows by summing only actual queries. The deterministic cap then bounds even an adaptive sequence of query locations.

## Conditional law

For each source coefficient, (5) bounds the total change of a coordinate-Lipschitz function under one spin flip. Thus \(LM\pm\varphi(U)\) are increasing and (6) follows directly from (3).

The unconditional sub-Gaussian estimate belongs to the original zero-field prior: compare even moments of each signed source with the positive envelope, then use its zero-field GHS estimate and variance bound. No such uniform estimate is required for an individual biased posterior.

For the clipped source, the finite Lipschitz net bounds expected \(W_1\) by \(2\eta+\sqrt{N\rho_M}\). Both clipping tails average to the same prior tail by the tower property. The cube diameter supplies \(W_r^r\le(2K\sqrt{k})^{r-1}W_1\), and the three-part triangle inequality supplies \(3^{r-1}\). These are exactly the factors in (8). Taking its infimum gives a nondecreasing modulus that tends to zero, proving (7) for every fixed finite order. The cases \(C=0\) and \(\rho_M=0\) are correctly separated.

The baseline posterior in this coupling is exactly \(\mathcal L(U\mid Y)\), since the seed is independent. A retained subrecord containing the baseline inherits the full transcript's estimate by conditional-expectation contraction. The draft correctly declines to replace the right side by the smaller record's envelope variance: arbitrary compression would not preserve (3).

## Actual normalization

The source envelope is dominated coefficientwise by \(H\) times the sum of at most \(K\) translated block magnetizations. Positivity of the original two-point function, finite-volume comparison, and the \(L^2\) triangle inequality therefore give (11) with the exact common bound \(H^2K^2\).

Coordinate MMS monotonicity makes the centered cube maximize the translated cube sum of the complete-space kernel. Together with overlap counting, this gives

\[
A_*\le HK\frac{\chi_R}{\Gamma_R},\qquad
\Gamma_R^2\ge(R+1)^3\chi_R.
\]

The critical infrared upper bound gives \(\chi_R\le C_0(R+1)^2\), hence the dose in (13). The relevant upper and lower critical bounds, and the MMS norm comparison used below, are recorded in [Duminil-Copin–Panis v2, equations (1.6)–(1.7) and the MMS footnote](https://arxiv.org/html/2404.05700v2). No covariance of a randomly biased posterior is substituted for the original variance normalization.

Both constants needed by the law modulus are consequently uniform in the finite box, the native baseline channel, and the legal policy. This proves the supremum statement (14) whenever \(n_R=o(R)\), for fixed source dimension and fixed Wasserstein order. Positive separation of the profiles from the plane is consistent with the intended source setting; the coarse query estimate itself is uniform over all query sites.

## Record-scale separation

For completeness, the peer constant can be recomputed directly. Write \(g(n)=G(ne_1)\), take record maxima of \((n+1)^qg(n)\), and set \(R=\lfloor n/16\rfloor\), with \(2<q<3\). The Simon lower bound makes the record sequence unbounded. The record property, MMS, and the cube-shell bound \(26(r+1)^2\) give

\[
\chi_{2R}\le
\frac{26}{3-q}(n+1)^qg(n)(2R+1)^{3-q}.
\]

Meanwhile \(\Gamma_R^2\le(2R+1)^3\chi_{2R}\), and every reflected cross-block displacement has \(\ell^1\) length at most \(12R\le n\). Thus its covariance is at least \(g(n)\), and the normalized reflected block covariance is at least

\[
\frac{3-q}{26}
\left(\frac{2R+1}{n+1}\right)^q
\ge\frac{3-q}{26\,16^q}.
\]

At \(q=5/2\), this is exactly \(1/53248\). The calculation includes the contact term in the susceptibility and uses the actual \(\Gamma_R\).

In a symmetric free box, the plane separates the two reflected sources conditionally, and their conditional means agree. This proves the reflected covariance identity used before (16). Adjoining the independent seed makes the query sigma-field a subfield of the plane-plus-seed sigma-field; the plane predictor is unchanged by that seed. Orthogonal projection therefore gives the squared residual as the full-plane predictor's squared norm minus the query predictor's squared norm. The latter is at most \(Cn_j/(R_j+1)\).

Pointwise \(W_2^2\) dominates the squared difference of means. Taking the outer-box limit first and then the record-scale lower limit proves (17), with \(c_*\), not \(c_*^2\). No convergence of the changing query records is required. A vector containing this block source inherits the lower bound by coordinate projection; an arbitrary source vector need not do so.

## Scope

The main theorem deliberately concerns finite graphs and finite native baselines, with estimates uniform over finite outer boxes. It does not use an unjustified truncation of a policy that reads a countably infinite baseline. The original signed-field scope applies to the contraction; the uniform law modulus additionally uses the zero-field prior and its bounded envelope variance.

The proof establishes the stated annealed Wasserstein result and the scalar full-plane separation. It makes no Shannon-information, total-variation, smooth-trace sufficiency, saturation, screening, or scaling-limit claim. With those boundaries retained, all seventeen equations pass.
