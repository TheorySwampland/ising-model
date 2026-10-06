# Independent source audit: convex order and moments of local odd observables

Reviewed main note: [convex moment comparison](lipschitz-local-odd-moment-comparison.md).

Reviewed main-note SHA-256: `9936e75dfc7d9e9dbe6ea63eba0898f0ee491fe1a523d885d419cf301dd20906`.

Also reviewed the independent proof supplement [independent proof supplement](review-lipschitz-moments-full-sequence.md), initially SHA-256 `5c0fca1597f96f8bd67c8ccc8747a500539ca87db4fd6c459a7fa67f53ea3507`. Its later Section 7 replica extension was independently checked as recorded in Section 9 below; the reviewed full supplement then had SHA-256 `8d296027cd5a8d076068bd254a126c99eee8ef0cfad28b8e8d2f04794f1d8e01`.

Reviewer: the source-audit agent, 2026-10-06. This is a distinct proof review. The existing research units remained read only. The original heat-bath claim, the sharpened odd-function claim, and the later convex-order and exact-moment refinements were each challenged separately before the final written version was reviewed.

## Verdict

The complete revised main note and the supplement pass this audit. No mathematical correction remains outstanding. The requested explicit positive update probability in the finite-chain argument has been incorporated by choosing the common site uniformly.

For an odd real spin function \(F\), let \(a_i\) be its half coordinate oscillations and \(H=\sum_i a_i\sigma_i\). The following conclusions are proved:

\[
\mathbb E\Phi(F)\le\mathbb E\Phi(H)
\quad\text{for every finite convex }\Phi,
\]

\[
\mathbb EF^{2m}\le\mathbb EH^{2m}
\le(2m-1)!!(\operatorname{Var}H)^m,
\qquad
\mathbb Ee^{sF}\le\mathbb Ee^{sH}
\le e^{s^2\operatorname{Var}H/2}.
\]

The first comparison needs only spin-flip symmetry and FKG positive association. The last Gaussian bounds also use the ordinary Ising pairing inequality for a nonnegative linear source. Neither comparison requires coordinate monotonicity of \(F\).

For local odd observables, signed Schwartz smearing, infinite free-state passage, and the convolution variance estimate are valid. The earlier inverse-correlation Walsh constant can be replaced by the sum of coordinate oscillations. This yields polynomial majority moment constants, including after normalization by the microscopic spin-projection amplitude.

The result improves moment control. It supplies no rate for a growing-window IIC projection error and does not remove the previously proved macroscopic convolution obstruction.

## 1. Primary FKG input and precise hypotheses

The reviewer independently opened and inspected Fortuin–Kasteleyn–Ginibre, [*Correlation Inequalities on Some Partially Ordered Sets*](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf), Commun. Math. Phys. 22 (1971), 89–103, DOI [10.1007/BF01651330](https://doi.org/10.1007/BF01651330). Proposition 1 is on p. 91; its induction proof occupies pp. 91–93. The two-body Ising verification is in Section 3.1, pp. 98–99. The theorem assumes a finite distributive lattice and a positive measure satisfying its lattice condition, and concludes positive covariance of increasing real functions. The Ising specialization requires nonnegative pair couplings and permits arbitrary external fields. The zero-field restriction here supplies the additional spin-flip symmetry.

The hypothesis can also be checked directly for the present graph. Write the unnormalized log weight as \(\sum_{i<j}J_{ij}\sigma_i\sigma_j\). For two configurations, let \(P\) and \(M\) be the coordinates where their signs disagree in the two respective directions. Then

\[
\log\mu(\sigma\vee\tau)+\log\mu(\sigma\wedge\tau)
-\log\mu(\sigma)-\log\mu(\tau)
=4\sum_{\substack{i\in P,\ j\in M}}J_{ij}\ge0,
\]

where each unordered cross edge is counted once. Normalization cancels. Thus FKG applies on the full finite spin cube. Its applications below are always to increasing combinations or increasing compositions; FKG is never applied to a nonlinear tilt whose association has not been established.

## 2. Convex-order proof

Set

\[
A=(H+F)/2,\qquad B=(H-F)/2.
\]

For every coordinate, the increments of \(A\) and \(B\) are \((2a_i\pm\Delta_iF)/2\), hence nonnegative. Both functions are increasing. Both are also odd, so each has a symmetric distribution; in particular \(B\) and \(-B\) have the same law.

For all real \(u,v\), the event indicator of \(A>u\) is increasing, as is that of \(B>v\). The event indicator of \(-B>v\) is decreasing. Positive association therefore gives the complete comparison

\[
\mathbb P(A>u,B>v)
\ge\mathbb P(A>u)\mathbb P(B>v)
=\mathbb P(A>u)\mathbb P(-B>v)
\ge\mathbb P(A>u,-B>v).
\]

No joint symmetry beyond spin flip is needed. The two vectors \((A,B)\) and \((A,-B)\) have identical corresponding one-dimensional marginals, which is exactly what is required in the next step.

Choose a compact rectangle containing both vectors. For a smooth function \(h\), its two-variable integral identity expresses \(h(a,b)\) as the sum of one-coordinate boundary terms and the double integral of \(h_{12}\). After taking expectations under the two vectors and subtracting, the boundary terms cancel because their marginals agree. Fubini gives

\[
\begin{aligned}
\mathbb Eh(A,B)-\mathbb Eh(A,-B)
={}&\iint h_{12}(u,v)\,
\big[\mathbb P(A>u,B>v)\\
&\hspace{48mm}-\mathbb P(A>u,-B>v)\big]\,dv\,du.
\end{aligned}
\]

For \(h(a,b)=\Phi(a+b)\) with smooth convex \(\Phi\), its mixed derivative is \(\Phi''(a+b)\ge0\). The joint-tail comparison makes the entire difference nonnegative. Since \(A+B=H\) and \(A-B=F\), this proves the asserted convex order. Every finite convex function on the line is continuous and admits uniform smooth convex approximation on the compact interval of relevant values, so the passage to general finite convex \(\Phi\) is valid.

The strict tail inequalities in the integral formula cause no atom problem. On the finite cube there are only finitely many levels at which strict and non-strict indicators differ; these have zero Lebesgue measure in the integration variables. The same proof applies to finite-support observables in an infinite spin-flip-invariant FKG state, by applying association to its finite marginal. The stronger abstract scope stated in the supplement is therefore correct.

## 3. Exact even moments have a separate direct proof

The even-moment conclusion does not depend on differentiating an inequality of moment-generating functions. The identity

\[
\mathbb EH^{2m}-\mathbb EF^{2m}
=2\sum_{\substack{1\le j\le2m-1\\j\text{ odd}}}
\binom{2m}{j}\mathbb E[A^{2m-j}B^j]
\]

provides a short independent proof. For each summand, both exponents are odd. An odd positive integer power is an increasing function on the whole real line. Thus both powered functions are increasing in the spins and odd under spin flip. Their means vanish, and FKG makes their product expectation nonnegative. Every summand has the correct sign.

Combining this with the already audited Ising pairing inequality for the positive linear source \(H\) gives the exact Gaussian even-moment envelope in the revised note. Repeated spin indices and overlapping supports cause no additional difficulty: the comparison is applied to the complete function \(F\), and the linear-source pairing theorem already covers repeated indices.

The direct FKG proof of the exponential comparison is also correct:

\[
\begin{aligned}
\mathbb Ee^{sF}
&=\mathbb E[e^{sA}e^{-sB}]
\le\mathbb Ee^{sA}\,\mathbb Ee^{-sB}\\
&=\mathbb Ee^{sA}\,\mathbb Ee^{sB}
\le\mathbb E[e^{sA}e^{sB}]
=\mathbb Ee^{sH}
\qquad(s\ge0).
\end{aligned}
\]

The first inequality uses opposite monotonicities, the equality uses symmetry of \(B\), and the second inequality uses two increasing functions. Both moment-generating functions are even, covering negative \(s\). Summing the linear-source pairing bounds gives \(e^{s^2\operatorname{Var}H/2}\).

The tail integration formula in the note remains correct for arbitrary real \(p>0\):

\[
\mathbb E|F|^p\le2(2\operatorname{Var}H)^{p/2}\Gamma(1+p/2).
\]

For even integers, the newly proved direct comparison gives the sharper constant. If \(\operatorname{Var}H=0\), the covariance comparison below and oddness force \(F=0\) almost surely, so the zero-proxy case is covered.

## 4. Independent audit of the heat-bath sandwich

Although the main odd-function theorem now has a shorter FKG proof, the heat-bath construction is valid and proves the additional centered result for arbitrary \(F\).

For \(s\ge0\), the conditional effective field of the nonlinear tilted measure \(\mu_{sF}\) at coordinate \(i\) is

\[
\sum_{j\ne i}J_{ij}\xi_j+sD_iF(\xi),
\qquad |D_iF(\xi)|\le a_i.
\]

If \(\xi^-\le\xi\le\xi^+\), ferromagnetism orders the baseline local fields. Consequently this field is between the effective fields of \(\mu_{-sH}\) at \(\xi^-\) and \(\mu_{sH}\) at \(\xi^+\). The same comparison holds for \(-sF\), and also for the untilted measure. It does not require the conditional field of \(\mu_{sF}\) itself to be increasing in \(\xi\).

Using a common uniformly selected site and a common uniform random variable preserves the order of a lower chain and upper chain around two unordered middle chains. All single-site conditional probabilities are strictly between zero and one because the graph, couplings, and tilts are finite. Every marginal chain is therefore irreducible and has its specified unique invariant measure. A stationary distribution of the finite joint chain exists, for example as a subsequential limit of time-averaged laws; its marginals must be those unique measures. The preserved ordering survives that limit. This justifies a simultaneous coupling without invoking attractiveness of either middle chain or a separate Holley theorem.

For the middle laws \(\mu_{sF}\) and \(\mu\), the coordinate Lipschitz inequality bounds the difference of the expectations of \(F\) by the extreme-chain difference of \(H\):

\[
\mathbb E_{sF}F-\mathbb EF
\le\mathbb E_{sH}H-\mathbb E_{-sH}H
=2\mathbb E_{sH}H.
\]

Pointwise integration in the scalar parameter proves

\[
\mathbb Ee^{s(F-\mathbb EF)}
\le(\mathbb Ee^{sH})^2
\le e^{s^2\operatorname{Var}H}.
\]

There is no need to couple the chains jointly across all values of \(s\). The finite-volume logarithmic moment-generating functions are differentiable, and the expectation bound holds at every parameter. Applying it to \(-F\) covers \(s<0\).

With the two middle laws \(\mu_{sF}\) and \(\mu_{-sF}\), oddness halves the resulting bound by spin flip and recovers the single-source moment-generating-function comparison. The main note has correctly retained the distinction between the odd theorem and the weaker general centered theorem.

## 5. Covariance comparison

For arbitrary real functions \(F,K\), each of \(H_F\pm F\) and \(H_K\pm K\) is increasing. Adding the two equal-sign FKG covariance inequalities gives

\[
2\operatorname{Cov}(H_F,H_K)+2\operatorname{Cov}(F,K)\ge0.
\]

Adding the two opposite-sign inequalities gives the same statement with the second term negated. Therefore

\[
|\operatorname{Cov}(F,K)|\le\operatorname{Cov}(H_F,H_K).
\]

At zero field the last expression is \(\sum_{i,j}a_i(F)a_j(K)\mathbb E\sigma_i\sigma_j\). All cross terms cancel exactly. This comparison needs no oddness; in particular it gives the sharper variance inequality for arbitrary \(F\). The stronger single-copy even-moment and convex-order claims continue to require oddness; Section 9 records a two-copy extension for general centered functions.

## 6. Infinite state and signed weighted local fields

For finite-support functions, the finite-volume comparison passes to the prescribed infinite free state through growing free boxes. All functions involved are bounded cylinder functions, and all finitely supported linear covariance sums converge. No infinite-volume uniqueness theorem for a nonlinear tilted Gibbs specification is being assumed. The convex-order argument alternatively applies directly to the infinite state's finite marginal, since association and spin-flip symmetry pass to that marginal.

Let \(O\) be local and odd, and let \(A_O=\sum_z a_z(O)\). For a finite signed real weight sequence \(w\), the full function

\[
F_w=\sum_xw_x\tau_xO
\]

is odd. Its half coordinate oscillations are bounded by
\(c_y=\sum_z a_z(O)|w_{y-z}|\). These upper bounds may replace the least oscillations in every comparison: they still make the corresponding \(H_c\pm F_w\) increasing and bound every conditional tilt increment in the coupling argument.

The rearrangement

\[
H_c=\sum_z a_z(O)\sum_x|w_x|\sigma_{x+z}
\]

is exact. Each inner sum is a lattice translate of the same centered linear source. Stationarity and the Hilbert-space triangle inequality give

\[
\operatorname{Var}H_c
\le A_O^2\sum_{x,y}|w_x||w_y|G(x-y).
\]

This step is valid for any support size or shape and uses no approximate continuum translation. It proves the stated sub-Gaussian estimate and, using the exact moment comparison, the full bound

\[
\mathbb E|F_w|^{2m}
\le(2m-1)!!A_O^{2m}
\left(\sum_{x,y}|w_x||w_y|G(x-y)\right)^m.
\]

For absolutely summable weights, finite truncations converge uniformly because \(O\) is bounded. The positive linear majorants also converge uniformly, since their coefficient sums are bounded by \(A_O\sum_x|w_x|\). All covariance sums converge absolutely by \(G\le1\). Thus exponential, finite-moment, and convex-function comparisons pass at each fixed observation scale. Schwartz lattice weights are absolutely summable for every positive real scale, so there is no restriction to integer scales.

Applying the established normalized covariance envelope gives (4.5), uniformly over real \(N\ge2\). For \(2m\ge p\), the exact admissible constant is \([(2m-1)!!]^{1/(2m)}\); for \(p=2\) it is one. When \(A_O\) remains bounded over a changing family of local observables, the common covariance seminorm gives uniform moment bounds and tightness of the corresponding fields. It supplies no covariance cancellation merely from this boundedness.

## 7. Projection amplitude and majority

Applying the covariance bound to \(O\) and one remote spin gives

\[
|\langle O\sigma_x\rangle|
\le\sum_z a_z(O)G(x-z).
\]

The previously proved fixed-local IIC amplitude limit and fixed-translation ratio limit then yield \(|L(O)|\le A_O\). The order of limits is correct: \(O\) and its finite support are fixed before \(|x|\to\infty\). It follows that

\[
A_{O-L(O)\sigma_0}\le A_O+|L(O)|\le2A_O.
\]

For majority on \(m\) odd spins, every coordinate can be pivotal. Its half oscillation at each coordinate is exactly one, so \(A_{\mathrm{Maj}}=m\). Combining this with the separately proved bound \(L(\mathrm{Maj})\ge1/m\) gives

\[
A_{\mathrm{Maj}/L(\mathrm{Maj})}\le m^2,
\qquad
A_{\mathrm{Maj}/L(\mathrm{Maj})-\sigma_0}\le m^2+1.
\]

The earlier Walsh sum is still exponentially large as a coefficient calculation. It has now been superseded as a bound needed for moments of these observables. The new main note and the revised interpretation correctly distinguish these statements.

## 8. Limits of the strengthened result

The convex order is between \(F\) and its positive Ising linear majorant \(H\). It should not be described as full convex domination by a Gaussian variable of variance \(\operatorname{Var}H\): even a single symmetric spin has a larger absolute first moment than that Gaussian. The Gaussian conclusions proved here are the stated even-moment and exponential bounds.

The argument also does not establish a Lee–Yang zero theorem for a nonlinear odd observable. Its uses in this batch are moment control, covariance bounds, tightness, and control of the local projection functional. Any later canonical-product argument for nonlinear sources would need its own justification.

Most directly, the linear cube averages have \(A=L=1\) at every radius while their macroscopic projection residual is already proved nonvanishing. Consequently these strong support-independent moment constants cannot imply that growing-support projection errors vanish. For nonlinear majority the newly polynomial constants can assist an interpolation argument once a sufficiently strong quantitative covariance cancellation rate is proved. They do not provide that rate, pure-power amplitude convergence, full-sequence field convergence, or conformal invariance.

## 9. Checked supplement: a replica extension for general centered functions

The supplement's new Section 7 is also correct. Let \(\sigma,\tau\) be independent samples from any finite associated spin measure, and order the product by increasing \(\sigma\) and decreasing \(\tau\). This product is associated: conditional covariance in \(\sigma\) is nonnegative, and the two conditional means are decreasing functions of \(\tau\), whose covariance is also nonnegative. Spin-flip symmetry is not required for this step.

For arbitrary \(F\), put \(G=F(\sigma)-F(\tau)\) and \(K=H(\sigma)-H(\tau)\). Since \(H\pm F\) is increasing in the original order, both \((K+G)/2\) and \((K-G)/2\) are increasing in the mixed order. Exchanging the replicas preserves the product law and negates both functions. The convex-order proof above therefore applies and gives \(G\le_{\rm cx}K\). Conditional Jensen gives \(F-\mathbb EF\le_{\rm cx}G\). Hence

\[
\mathbb E\Phi(F-\mathbb EF)
\le\mathbb E\Phi(H(\sigma)-H(\tau))
\]

for every finite convex function. In the zero-field Ising case, flipping the independent second replica makes the majorant a positive linear source on the disjoint union of two ferromagnetic graphs. Its variance is \(2\operatorname{Var}H\), so ordinary pairing yields

\[
\mathbb E(F-\mathbb EF)^{2m}
\le(2m-1)!![2\operatorname{Var}H]^m.
\]

This exact centered even-moment bound is justified by the replica convex order and linear-source pairing. The single-copy FKG covariance argument still gives the sharper second-moment bound. The extension is valid independently of the heat-bath proof and does not weaken the stronger single-copy comparison for odd observables.
