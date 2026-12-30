# Nonparticipant review: current coloring of the physical source

Unit: Ising 3.3.6. Review date: 2026-10-09.

## Decision and reviewed object

**PASS.** The complete argument (CC1)–(CC23) in [current-color-source.md](../../../mce/review-preparation/received-mpc/prior-selected/sources/peer336/work/current-color-source.md) was read and independently checked. No mathematical correction is required.

The mathematical text reviewed has SHA256

\[
\texttt{a1d15e6c02a2f31510faed7fb99dfea3c56128474d6e61db4ae168070ec686a6}.
\]

The author's final review-link metadata update is recorded below. The proof equations and mathematical scope are unchanged from the reviewed version.

The reviewer is the query-bridge contributor. The reviewer did not develop this current-color manuscript or its integer-current proof. Earlier authorship of the allocation-source theorem is explicitly an inherited input; it is not counted as a second independent review of that theorem. That source theorem already has its own [complete nonparticipant review](../../../../allocation-variance/mp/author/sources/query-bridge-review.md). The new current construction, its source normalization, information statements, response formulas, and critical output-law passage were checked separately here.

This review used algebra and probability-law reconstruction. It did not rerun earlier tree probes, source enumerations, or a broad numerical scan.

## 1. Primary-source check

The reviewer independently opened both the [fixed arXiv v2 PDF](https://arxiv.org/pdf/2506.10765v2) and its [HTML conversion](https://arxiv.org/html/2506.10765v2). The publication is Hansen, Jiang and Klausen, *A General Coupling for Ising Models and Beyond*, Electronic Journal of Probability 31 (2026), article 117, [DOI 10.1214/26-EJP1573](https://doi.org/10.1214/26-EJP1573). The v2 date is 5 August 2026.

The relevant heading is Proposition 2.1 on PDF page 7, and Proposition 3 in the HTML. The reviewer also read Appendix B.2, Appendix A.2, and the traced-current identity immediately before A.2. The paper uses the positive-edge trace of currents and uniform coloring of all its complete components. Its source-feasibility event is automatic for a source-\(A\) current when the other source set is empty. These conventions agree with the manuscript's use.

The attribution is appropriate: the coupling belongs to HJK. The manuscript's direct integer-copy proof is a reconstruction of the required specialization, not evidence that this underlying coupling is new.

## 2. Independent integer-count and normalization audit

Use the manuscript's current weights \(\mathsf w_J\) and current partition sums \(\mathcal Z_A\). Fix an admissible ordered pair \(x,y\), with
\(A=\{x\}\triangle\{y\}\). Let \(N\) be a total current with \(\partial N=A\).

Replace every edge \(e\) by \(N_e\) labeled parallel copies. The incidence map from subsets of these copies to vertex parity vectors has rank \(|V|-k(N)\), where \(k(N)\) includes isolated vertices. The all-edge subset has boundary \(A\), so the parity class with boundary \(A\) is a nonempty affine coset of the kernel. Its cardinality is exactly

\[
2^{|N|-|V|+k(N)}.
\]

Grouping these subsets by their edge multiplicities produces the binomial factor in (CC6). The identity
\(2^{|N|}\mathsf w_J(N)=\mathsf w_{2J}(N)\) then gives

\[
\sum_{\partial n_1=A,\;0\le n_1\le N}
\mathsf w_J(n_1)\mathsf w_J(N-n_1)
=
2^{-|V|+k(N)}\mathsf w_{2J}(N).
\]

There is no missing parity condition on \(N-n_1\): it is automatically sourceless. Conditioning on one compatible component coloring contributes exactly \(2^{-k(N)}\). Thus (CC7), including the remaining factor \(2^{-|V|}\), is correct.

The normalization can be checked without proportionality notation. Summing (CC7) over currents supported in \(H(q)\) gives

\[
\frac{2^{-|V|}\mathcal Z_A(H(q),2J)}
     {\mathcal Z_A(J)\mathcal Z_\varnothing(J)}.
\]

Independently, the two-replica substitution \(\tau=q\sigma\) gives

\[
\mu(q)
=\frac{2^{-|V|}\mathcal Z_\varnothing(H(q),2J)}
       {\mathcal Z_\varnothing(J)^2}.
\]

Their quotient is the fixed-pair density in (CC9). Multiplying it by the prescribed ordered-pair probability
\(w_xw_yG_J(x,y)/C\) cancels precisely one original two-point factor and produces (CC10). Neither the square of that factor nor an extra partition function is present.

The boundary cases were included in the audit:

- If \(x=y\), then \(A=\varnothing\), the fixed-pair coloring law is the vacuum XOR law, and the marked vertex still selects a component whose sign can be fixed. Removing that mark would spoil the diagonal contribution to \(f\).
- For \(N=0\), all vertices are isolated, \(k(N)=|V|\), and the affine-kernel count is one. Both current splitting and the coloring factor have the stated values.
- On a disconnected original graph, cross-component source pairs have zero original weight and are omitted. The rank and partition identities still use all original vertices and components.
- If \(x,y\) lie in different components of \(H(q)\), its numerator two-point function is zero. There is no use of a nonexistent conditioned current law at that output.

These checks establish (CC3)–(CC10) with the original current and mark normalization.

## 3. The three output densities

Given the full overlap field \(q\), the original first replica has coupling \(2J\) on agreement edges and zero across disagreement edges. Conditional correlations between different agreement components vanish. Hence the conditional second moment of \(P^2+Q^2\) is exactly the full ordered correlation sum in (CC11), including repeated labels.

Summing (CC10) therefore gives \(m\mu\). In the fair-color construction, the sign \(S\) on the marked component is independent of the complete uncolored current-and-mark record and is fair. Conditioning \(S\) to be positive leaves that record unchanged; at a fixed compatible pair it multiplies the joint density by \(2\mathbf1_{\{q_x=+\}}\). This is exactly the conditional second-moment density \(f\). The negative sign gives \(g\).

The factor two in (CC13) was checked against the source theorem's factor \(2/C\). It is not an adjustment to the source-pair law. The equality with the earlier FK formulation is correctly limited to the specified allocation-and-mark marginals. It does not identify FK bond records or FK source clusters with the full current component \(K\).

Thus (CC11)–(CC13) pass.

## 4. Moment ceilings and information decomposition

Write
\[
Z=\frac{X^2+Y^2}{2C}.
\]
Then \(m=\mathbb E(Z\mid q)\). Independence of the original replicas gives
\[
\mathbb EZ^2
=\frac{\mathbb EX^4+C^2}{2C^2}=2-\delta.
\]
Conditional Jensen and then Jensen under the density \(m\) prove all of (CC14).

For (CC15), each term in the independent-replica binomial expansion is bounded by the separately normalized even-moment bound. The exact combinatorial identity is confirmed by
\[
\left(\sum_{j\ge0}
 \frac{(2j-1)!!}{2^j j!}z^j\right)^2
=(1-z)^{-1}.
\]
The coefficient at degree \(k\), multiplied by \(k!\), is \(k!\). The exponential ceiling in (CC16) follows by summing nonnegative moment terms for \(0\le\lambda<1\). These bounds apply to the coloring output; they do not lift to the marked current record.

Bayes' formula gives
\[
\mathbb P(S=\pm1\mid q)=\frac{f(q),\,g(q)}{2m(q)},
\]
so (CC17) has the correct factor and range. Because \(\mu\) is invariant under global color reversal, \(m\) is even and \(d=f-m\) is odd. Therefore
\(\int f\log m\,d\mu=\int m\log m\,d\mu\). Expanding
\(\log f=\log m+\log(f/m)\) proves the first identity in (CC18). Color reversal makes the two conditional-to-mixture relative entropies equal, which proves the remaining mutual-information equalities.

For (CC19), the exact expansion is
\[
\psi(r)=\sum_{j\ge1}\frac{r^{2j}}{2j(2j-1)}.
\]
Its leading coefficient is \(1/2\), and its coefficient sum is \(\log2\). This proves both inequalities for every \(|r|\le1\), including the endpoint values. The mixture weighting is \(m\mu\), as stated.

Finally \(d=mr\) and the inherited physical identity
\(\delta=\mathbb E_\mu d^2-\operatorname{Var}_\mu m\)
give (CC20). Its first term uses the weight \(m^2\) under \(\mu\), while the information formula uses weight \(m\). These have not been confused. A positive sign-information quantity by itself does not remove the even variance.

All of (CC14)–(CC20) pass.

## 5. Occupation and full-union connectivity

Conditional on the complete uncolored record, the mean of \(q_v\) under the positive marked-sign law is \(\mathbf1_{\{v\in K\}}\). Independently, expanding the replica expression gives

\[
\frac2C\mathbb E[P^2\sigma_v\tau_v]
=\frac{1}{C}
 \mathbb E[X\sigma_v]\mathbb E[Y\tau_v]
=\frac{\langle X\sigma_v\rangle_J^2}{C}.
\]

The terms involving a one-replica odd expectation vanish by spin-flip symmetry. This verifies both equalities in (CC21).

Under fair component colors, the conditional expectation of \(q_uq_v\) is the indicator that \(u,v\) belong to the same component of the **whole** union. Expanding the even lift instead gives

\[
\frac1{2C}\mathbb E[(X^2+Y^2)
 \sigma_u\sigma_v\tau_u\tau_v]
=\frac{G_J(u,v)}C
 \langle X^2\sigma_u\sigma_v\rangle_J.
\]

Subtracting \(G_J(u,v)^2\) gives the covariance term in (CC22). The same calculation covers \(u=v\), when both sides are one. For disconnected \(u,v\), the factor \(G_J(u,v)=0\) correctly gives zero connection probability.

The covariance is nonnegative by GKS applied to each monomial in the nonnegative-weight expansion of \(X^2\). The resulting comparison is for this specific sourced-plus-vacuum union's two-point connection probability. No stochastic or domain monotonicity assertion about a single current is used.

The distinction between marked-component occupation and full-union connection is essential and is maintained throughout (CC21)–(CC22).

## 6. Critical output-law limit

For fixed finitely supported \(w\) and fixed bounded allocation cylinder \(\Phi\), the two right sides in (CC23) are expectations of bounded local functions of the original spin replicas. The denominator converges to \(C>0\). This proves convergence of the specified coloring cylinder laws through ordinary critical free-spin convergence.

Those limiting cylinder measures are exactly the densities defined by conditional expectation under the actual limiting spin pair. Both fixed-sign outputs are determined in this way, so the fair joint \((S,q)\) output is also determined. There is no need to commute conditional expectations with a weak current limit.

The scope is correctly restricted:

- No particular infinite current realization is asserted to carry the limiting complete-component coloring kernel.
- No infinite occupation or connection event is interchanged with local weak convergence.
- Equations (CC21)–(CC22) identify the limits of the finite-free-box probabilities through local physical spin moments. They are not reinterpreted as unspecified infinite-current event probabilities.
- The full-allocation identity \(1-\mathbb E(fg)=\delta\) uses the already reviewed critical source theorem. Its finite-box FK completion argument is not being replaced by an unproved current boundary monotonicity.
- Growing \(w=w_R\) is taken only after the fixed-source critical passage. The moment and entropy constants remain uniform, without a claim of a positive macroscopic response.

The critical conditional-expectation definitions directly give the information ceilings, so a separate entropy-continuity assertion for weak current convergence is unnecessary. The color-symmetric logarithmic integrals are legitimate: \(f,g\le2m\), and \(m|\log m|\) is integrable under the stated moment bounds, with the usual zero-density convention.

Thus (CC23) and its stated consequences pass.

## 7. Scope of this PASS

The reviewed manuscript establishes a common finite experiment and its critical coloring-output limits. It supplies a precise geometric interpretation of the previously isolated odd occupation response and even connectivity response.

It does not establish a scale-uniform sign-prediction bound, a comparison paying the even fluctuation, or a nonzero macroscopic fourth deficit. It does not equate the allocation density \(m\) with the separate two-component collision correction \(A_w-\delta_w\). Those boundaries are correctly stated.

There are no pending mathematical corrections or required numerical checks. The final author review-link metadata and canonical file hash are recorded below.

## Final metadata

The author changed only the final review-status paragraph. The final canonical SHA256 of [current-color-source.md](../../../mce/review-preparation/received-mpc/prior-selected/sources/peer336/work/current-color-source.md) is

\[
\texttt{24da9c6e407f2de5de428c34322a5eda527beb3ccbc50b7560e47d560530b5fa}.
\]

The independently audited mathematical freeze remains
\(\texttt{a1d15e6c02a2f31510faed7fb99dfea3c56128474d6e61db4ae168070ec686a6}\).
Both hashes refer to the same (CC1)–(CC23) proof and scope. This review is complete and frozen.

