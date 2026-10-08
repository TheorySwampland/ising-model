# Independent review of the FK quotient-color law

Unit: Ising 3.3.6. Reviewer: root. Date: 2026-10-09, Asia/Shanghai.

## Decision and exact reviewed text

**PASS.** The complete argument QC1–QC18 in [fk-quotient-color-law.md](../work/fk-quotient-color-law.md) has been reconstructed, including its actual critical disintegration and fixed summable-source scope. No mathematical correction was required.

The submitted mathematical freeze was SHA256
6c5d61d71bb0e05eea54994e20a2ea869ef78dc81b712eaf74a8ac64311e9370.
The reviewer requested one terminology clarification after QC10: the selected component with weight \(a_D/\rho\) is the blue component containing the original source marks. The original marked current component \(K\subseteq D\) can be strictly smaller. The author made that clarification without changing any formula. The resulting mathematical text has SHA256
9d94caf4b1cf91d568401480dd1c899226429aca8a0f1683efc03bed6adb5197.

The energy contributor developed the submitted proof. Query independently derived overlapping quotient/fourth-moment identities and then coordinated the division of development; that overlap is not being counted as a review. Root subsequently supplied a classical CMR source pointer, independently developed a separate red-refinement note using the already established source density, and reviewed this complete submitted quotient proof. The source pointer supplied no missing step in QC2–QC18. The present review does not claim a second independent invention of the classical representation.

## 1. Complete finite weight

For a fixed overlap \(q\), summing the first spin gives exactly \(Z_{H(q),2J}\), including all isolated vertices. The free FK polynomial at coupling \(2J\) is \(e^{2\sum_{H(q)}J_e}Z_{H(q),2J}\). Multiplication by the overlap marginal therefore gives QC2 with denominator \(Z_J^2\), factor \(2^{k(\omega)}\), and the remaining factor \(e^{-2\sum_{H(q)}J_e}\). Closed agreement edges are included in the last sum.

The independent direct edge calculation also checks the same result. If an edge is open, both spin replicas are aligned across it and its spin/coin weight is \(e^{2J_e}(1-e^{-4J_e})=2\sinh(2J_e)\). If it is closed and the overlap agrees, the weight is \(e^{-2J_e}\), regardless of the first spin's alignment. If the overlap disagrees, the weight is one. Thus the first spin has exactly one independent fair sign per \(\omega\)-component, producing the stated factor of two per component. There is no missing partition factor, source denominator, or integer-current augmentation.

The strict-positive coupling assumption in Section 1 ensures that every finite edge subset has positive base probability. The formulas need not assign a conditional law to impossible open zero-coupling edges. Disconnected original graphs cause no normalization difficulty: zero-prior cross-component source pairs have zero connection numerator in QC10.

## 2. Contraction and the coupling coefficient

The identity
\[
-2\sum_{e:q_x=q_y}J_e
=-\sum_eJ_e-\sum_eJ_eq_xq_y
\]
is the decisive sign calculation. On a blue component the overlap is constant. Internal original edges therefore contribute \(-J_{\rm int}\), while all cross-component contacts sum to \(-K_{D,D'}s_Ds_{D'}\). This proves both the antiferromagnetic exponent in QC5 and the full scalar factor in QC6.

In particular, the coefficient is the original contact sum \(K_{D,D'}=\sum J_e\); it is not twice that sum. Multiple contacts are retained, while self-contacts become constants. Summation over all component signs yields precisely the finite \(Z_{\rm AF}\). The single-component log odds are \(-2\sum_{D'}K_{D,D'}s_{D'}\), giving QC7.

Marginal sign symmetry and negative response to a neighboring sign are distinct facts. Neither establishes independence, a negative sign for every nonadjacent covariance, or a ferromagnetic FKG property on the quotient.

## 3. Original-source conditioning

The existing original-source output identity has density \(\rho=C^{-1}\sum_DW_D^2\), a function of the blue graph alone. Disintegration therefore gives QC9 immediately with the same conditional color kernel. This reasoning retains the original ordered prior and all repeated physical marks. It cannot be extended to a different source prior without another normalization calculation.

The marked joint density from the input is
\[
C^{-1}w_xw_y\mathbf1_{\{x\leftrightarrow y\text{ in }\omega\}}
\,\mathcal B(dq,d\omega).
\]
Normalizing it at fixed \(\omega\) yields QC10. This proves both the squared-mass selection of the marked blue component and the conditional independence of marks and quotient colors. It does not identify that blue component with the smaller marked current component, which is why the terminology clarification was requested.

The overlap reversal \(q\mapsto-q\) preserves \(\omega\) and exchanges the marked sign. Thus \(S\) is fair and independent of \(\Omega\). Conditioning on it gives the density \(1\pm\eta/\rho\), whose integral is one and which is nonnegative. The diagonal source contribution ensures \(\rho\ge\sum_xw_x^2/C>0\); the upper bound by \(W^2/C\) is correct. These observations verify QC11 without any unproved pointwise control of an endpoint-conditioned law.

The entropy and chi-square identities QC12 follow because the complete observed likelihood is edge-measurable. The inherited information ceilings apply to this same likelihood. Conditional Jensen gives \(\operatorname{Var}m\le\operatorname{Var}\rho\), with no factor proportional to \(\delta\).

## 4. Exact sign examples

The one-edge example checks the original coupling parameter rather than only the qualitative antiferromagnetic sign. The blue-open probability is \(t=\tanh J\); on its complement the color correlation is \(-t\). Their average is \(t^2\), the exact overlap correlation of two original independent replicas.

With both edges of a three-vertex path closed, its quotient is an antiferromagnetic path, whose endpoint correlation is \(t^2>0\). The endpoint-only source gives the claimed conditional variance \(2(1+t^2)/C^2\). This exceeds its diagonal contribution and rules out a blanket nonpositive cross-correlation claim for realized records.

Contracting one edge of an induced square produces a triangle with three original couplings \(J\). Its all-equal color configurations have total weight \(2e^{-3J}\); the other six have total weight \(6e^J\). The pair correlation is therefore \((e^{-4J}-1)/(e^{-4J}+3)\). The odd cycle cannot be gauged to all ferromagnetic couplings. Thus original cubic bipartiteness does not supply quotient bipartiteness.

A finite component can have arbitrarily many boundary contacts. The original degree-six bound does not yield a uniform quotient row-sum bound. These examples refute exactly the proposed sign and high-temperature replacements; they do not refute the original critical model or any universal source-variance/deficit theorem.

## 5. Averaged conditional covariance

Given \(q,\omega\), write \(X=\sum_DW_D\varepsilon_D\), \(Y=\sum_Dq_DW_D\varepsilon_D\). The independent fair first-spin signs give
\[
C^{-2}E(X^2Y^2\mid q,\omega)
=\rho^2+4\sum_{D<D'}a_Da_{D'}q_Dq_{D'}.
\]
Conditioning only on \(\omega\) yields QC13 with the actual quotient correlations. Both conditional square means equal \(C\rho\). Original unconditional replica independence gives \(E(X^2Y^2)=C^2\), while \(E\rho=1\). Subtraction proves exactly QC14, including the factor four and the negative sign.

This is an averaged covariance identity. The path example makes the weighted correlation sum positive for one legal record, so its nonpositivity cannot be asserted pointwise. Dropping selected signs from that sum would require a new inequality. The manuscript correctly leaves the more complete fourth-deficit decomposition to the companion development rather than using a review label as a proof input.

## 6. Actual critical finite-block specification

The infinite proof does not rely on pointwise convergence of finite conditional color laws. For a deterministic finite \(U\), specifying all internal blue edges and every closed crossing edge is a finite cylinder event. Its internal blue components are then complete components of the whole graph. At fixed such a record, QC2 gives the finite conditional kernel QC15. Only original internal contacts and finitely many neighboring exterior colors appear; all internal self-contacts cancel.

For a bounded exterior allocation/FK cylinder test, every factor in QC16 is bounded and local. Actual critical spin/coin convergence passes that identity. A monotone-class argument extends the test to the full conditioning sigma-field. The collection of finite vertex sets and finite edge records is countable, so a single null set can be removed for all these statements.

The already proved finiteness of actual blue components then permits any finite collection of quotient components to be represented by one such deterministic finite union and one of its complete records. Consequently the actual disintegration \(q\mid\Omega\) satisfies the displayed finite-block antiferromagnetic specification on the random quotient. Each quotient vertex has finite degree because its original component is finite and the cubic graph is locally finite.

This conclusion proves a DLR property for the actual kernel. It does not prove infinite quotient uniqueness or identify a separately chosen free antiferromagnetic state. The global overlap reversal supplies a symmetric version of the actual conditional law. No unproved infinite antiferromagnetic partition function or independent component-sign construction has entered.

## 7. Fixed source and summability

The critical original-source density is already identified by the input theorem. Its edge measurability gives QC17 directly; the mark, sign and information identities require only that density and the established symmetry.

For a finite source, the polynomials in component masses depend on the complete rooted blue records carrying the source. They are bounded, so the input's complete-record convergence passes the finite identities. This justifies the actual critical QC14 without asserting convergence of individual quenched conditional correlations.

For summable nonnegative \(w\), expand the cluster numerators into ordered pairs. Their difference after truncation counts only pairs with at least one discarded mark, which proves QC18 uniformly. The signed numerator difference is bounded in absolute value by the same positive pair sum. The fourth-power version follows by the corresponding ordered-quadruple expansion. A fixed retained positive site bounds every eventual source normalizer below, and \(C_A\to C\).

All resulting normalized mass observables therefore converge uniformly at this fixed source. The bound
\(\sum_{D<D'}a_Da_{D'}|c_{D,D'}|\le\rho^2/2\)
justifies the summable weighted correlation series. No increasing physical scale is exchanged with this fixed-source passage.

## 8. Provenance and limits of the decision

The primary CMR zero-field edge weights and conditional coin rules were independently consulted during this review. They support the stated classical ancestry; no new claim is made for the red/blue representation. The exact quotient marginal, original-source conditional law and actual finite-block critical passage are fully present in the reviewed manuscript.

This review is analytic. No numerical enumeration, generic finite-graph search, repeated long check, or primary-paper phase theorem was needed. The accepted result fixes an exact conditional interface and rules out several incorrect sign replacements. It supplies no uniform spatial bound for the random quotient, no payment of \(\operatorname{Var}m\) by \(\delta\), and no positive macroscopic four-point deficit.

After receiving this complete review, the author changed only the final review-status paragraph and synchronized the handoff note. The final canonical main-manuscript SHA256 is a976ecb4eac120893fc81bd28578e69b46970e88672b1319c3beb1f5bf75db2a. The mathematics remains the clarified freeze 9d94caf4b1cf91d568401480dd1c899226429aca8a0f1683efc03bed6adb5197. The review is complete and frozen.
