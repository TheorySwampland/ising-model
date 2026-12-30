# Nonparticipant review of exact noisy-output block cancellation

Unit: Ising 3.3.6. Reviewer: research coordinator. Developer: query contributor. Verdict: **PASS** for the complete LB1–LB11 manuscript and its stated limitation. No mathematical change is requested.

Reviewed [weak-observation-linked-blocks.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-observation-linked-blocks.md), mathematical freeze SHA-256 a91072407eb19b261bc95b9c767500bdaf11be8fbb15e02df1960a76875a1137. The coordinator requested preservation after the contributor communicated the complete example, without supplying the example or its proof. The reviewer did participate in the earlier abstract weak-channel framework; this review independently reconstructs the new physical block calibration and does not count that shared framework as a new independent proof.

Final canonical manuscript SHA-256: 377627141075b77f514733a7d119a64a5a77b45f27bdfe501b1f29d0d16b57db. The author changed only header and closing review metadata after this review; the mathematical freeze remains as recorded above.

Every identity is a finite exact moment or a two-sign average. No numerical experiment, graph sweep, or rechecking of older finite certificates was needed.

## 1. Physical source and admissible normalization

For one free ferromagnetic edge, write \(\kappa=\tanh J\in(0,1)\). The original pair correlation is \(\kappa\); multiplying independent replicas gives allocation pair correlation \(c=\kappa^2\). Each allocation bit has zero mean and variance one. The original product decomposition over disjoint edges therefore gives exactly the block-diagonal covariance in LB2.

For the source on the first edge,
\[
X^2=2+2\sigma_{11}\sigma_{12},\qquad
X^4=8+8\sigma_{11}\sigma_{12}.
\]
This gives \(C=2(1+\kappa)\), \(EX^4=8(1+\kappa)\), and
\[
\frac{3C^2-EX^4}{2C^2}
=\frac{1+3\kappa}{2(1+\kappa)}.
\]
The source is unchanged when edges are added. Both replica source functions depend only on their first physical block, so conditioning on allocations in the other independent blocks cannot change their posterior. Replica interchange also gives the usual \(m=E(X^2\mid q)/C\).

On the first block \(E(X\sigma_{1j})=1+\kappa\), hence \(s_{1j}=(1+\kappa)/2\). On every other block that mixed correlation is zero, by independence and zero single-spin means. The uniform strength \(u^2=(1+c)^{-1}\) makes the two eigenvalues of every weighted covariance block equal to \(1\) and \((1-c)/(1+c)\). Thus the full normalization has operator norm one, with no dependence on the number of blocks. Summing the only two nonzero \(u^2s_i^2\) gives LB5 exactly.

The distinction from the source-adapted convention is real and explicitly retained: source-adapted zero strengths would remove the added output coordinates in this example. This example is a calibration of all admissible windows with the displayed uniform strengths, not a counterexample to that more restrictive choice.

## 2. Complete likelihood and its centered source coefficient

Writing \(r=tu^2\), the complete two-bit channel likelihood is
\[
1+\sqrt r\,(\xi_1q_1+\xi_2q_2)+r\xi_1\xi_2q_1q_2.
\]
Averaging under the actual allocation leaves \(1+rc\,\xi_1\xi_2\). Independence of physical blocks gives \(Z_n=\prod_b(1+z\varepsilon_b)\), with \(z=rc\). Under the uniform output reference, the \(\varepsilon_b\) are independent fair signs. Because \(0<z<1\), every density and inverse appearing in the proof is well defined. The actual output measure is \(Z_n\nu\), and not \(\nu\).

The empty and odd coefficients of \(m-1\) vanish. The remaining first-block coefficient is
\[
E[(m-1)q_{11}q_{12}]
=\frac{\kappa}{C}\operatorname{Cov}(X^2,\sigma_{11}\sigma_{12}).
\]
Since \(E(X^2\sigma_{11}\sigma_{12})=C\), this equals \(\kappa(1-\kappa)=\ell\). It follows that the full first-block centered numerator is \(r\ell\varepsilon_1\). Every other block contributes its unchanged base likelihood average. This proves
\[
E_n=r\ell\varepsilon_1\prod_{b=2}^nZ_b,\qquad
\frac{E_n}{Z_n}=\frac{r\ell\varepsilon_1}{Z_1}.
\]
This is pointwise cancellation, before any output expectation is taken.

## 3. Two failed factors and the correct posterior variance

The required uniform-reference averages are
\[
E_\nu Z_b=1,\qquad
E_\nu Z_b^2=1+z^2,\qquad
E_\nu Z_b^{-1}=\frac1{1-z^2}.
\]
Block independence therefore proves both identities in LB9, including the exponent \(n-1\) in the numerator square:
\[
E_\nu Z_n^{-1}=(1-z^2)^{-n},\qquad
E_\nu E_n^2=(r\ell)^2(1+z^2)^{n-1}.
\]
For the fixed positive parameters allowed in the manuscript these quantities grow exponentially, while \(A\) and the actual physical source remain fixed. This rejects a uniform inverse-density first moment and a uniform unweighted Parseval estimate of the stated form.

The mean of \(m_t\) under the actual output is one. Consequently its variance is \(E_\nu(E_n^2/Z_n)\). Substitution of the pointwise cancellation leaves one inverse density on the first block and one ordinary density on every other block. Their expectations are respectively \((1-z^2)^{-1}\) and one, giving
\[
\operatorname{Var}(m_t)=\frac{(r\ell)^2}{1-z^2}.
\]
Dividing by \(t^2A\) and inserting \(u,\ell,A\) gives LB11:
\[
\frac{2\kappa^2(1-\kappa)^2}
{(1+\kappa^2)(1+\kappa)^2
[1-t^2\kappa^4/(1+\kappa^2)^2]}.
\]
For fixed \(0<\kappa<1\), the last denominator stays strictly positive even as \(t\) tends to one. The correct posterior variance ratio does not diverge with the block count. No proposed posterior bound is refuted by either divergent auxiliary factor.

## 4. Scope and decision

All equations LB1–LB11 are verified at the exact finite free ferromagnetic scope stated. The disconnected geometry, fixed first-block source, zero source response on added blocks, and distinction between uniform and source-adapted strengths are all disclosed. No passage to the critical cubic model, fixed bulk smearing, positive scale-independent deficit, or all-coupling counterexample is inferred.

The useful conclusion is an exact failure mechanism for splitting the posterior denominator from its numerator: independent likelihood factors cancel in the actual source posterior, while either isolated factor can accumulate volume. The example motivates retaining this cancellation or an equivalent connected estimate. It does not assert that every use of Hölder's inequality, all possible coefficient estimates, or the intended uniform even-mode estimate must fail.

**Final decision: PASS.** A later change limited to author/review metadata may be bound below to its final canonical hash; it does not alter the mathematical freeze reviewed here.
