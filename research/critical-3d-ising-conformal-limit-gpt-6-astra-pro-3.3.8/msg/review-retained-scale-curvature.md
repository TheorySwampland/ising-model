# Independent review of the retained-scale curvature target

Date: 2026-10-08 UTC. Reviewer: root. Reviewed complete manuscript: [retained-scale-curvature.md](../work/retained-scale-curvature.md), including the plateau convention. Reviewed SHA-256: `21a6cb3c8fdf99a6aeeb369ba61b9cf767d2c49593a7e89a4f1b9e367ef8ac32`.

**Verdict: the transfer theorem and the conditional sufficient implication pass. The native curvature decay/integrability assumption remains unproved.** This review does not change that status.

## Direct reconstruction

The reviewer independently proposed the formula in RC4 before reading the completed manuscript, then read all sections and checked the complete argument. The same formula being independently proposed is not itself the basis of acceptance; the checks below are.

1. The finite-cell conditional expectation is exactly the spin average in the original cell with its revealed signed boundary field. For each fixed observation scale the compact probes involve finitely many cells, so the three response sums are actual finite functions of the retained original spin configuration. Their zero means follow from spin-flip symmetry.

2. With \(F_i=P_rM_L(A^i\psi)\) and \(D=\mathbb EF_0^2\), the two-copy numerator in RC5 has expectation

   \[
   D(\mathbb EF_1^2+\mathbb EF_0F_2)-2(\mathbb EF_0F_1)^2.
   \]

   Independent copies of the same retained marginal justify factorization. Division by \(D^2\) gives RC4. The required future control is on this signed expectation; no estimate on the absolute random polynomial is asserted.

3. For fixed \(r\), differentiation in \(t=\log L\) commutes with the fixed conditional projection and gives \(\dot F_0=F_1\), \(\dot F_1=F_2\). Thus \(\partial_t\log\sqrt D=K\) and \(\dot K=\mathcal C\). The same calculation without projection gives \(k'=q_{11}+q_{02}-2q_{01}^2\). All sums can be differentiated locally because the probes are smooth and compactly supported.

4. For the fixed three-probe list, conditional orthogonality bounds the original-minus-projected covariance by \(O(e_{L,r})\) after original variance normalization. Since \(D/\Gamma_L^2=1-d\) and \(d=O(e)\), changing the denominator also costs \(O(e)\) once \(d\le1/2\). Uniform signed covariance bounds control the difference of the two squared mixed covariances. This proves RC10 with no sign assumption on the annular probes.

5. RC10 is an estimate at each pair \((L,r)\). Substituting the dyadic floor choice of \(r(L)\) therefore proves RC12 for every sufficiently large real \(L\). It does not differentiate the discontinuous function \(r(L)\) or treat the changing conditional projection as fixed.

6. If the weighted absolute retained curvature is integrable, then the sum of that absolute value and the known \(e^{-2\delta t}\) comparison error is an integrable majorant \(g(t)\) for \(|k'(t)|\), also with finite first moment. The first integration yields finite \(\kappa=\lim k(t)\). Tonelli gives

   \[
   \int_{t_0}^{\infty}|k(t)-\kappa|\,dt
   \le\int_{t_0}^{\infty}(s-t_0)g(s)\,ds<\infty.
   \]

   The second integration yields a finite real limit of \(\log\Gamma_{e^t}-\kappa t\), hence a finite strictly positive amplitude. RC16 is precisely the resulting integrated tail bound. Under the uniform real-scale power hypothesis, integrating \(e^{-\epsilon t}\) once and twice gives RC18. No lattice interpolation estimate has been assumed.

7. The example \(\Gamma_L=L^\kappa(\log L)^\alpha\) has finite unweighted variation of \(k\) but no finite positive amplitude for nonzero \(\alpha\); this checks the necessity of paying for the second integration within this sufficient route. The oscillatory example \(\Gamma_L=L^\kappa\exp(\sin(\log L)/\log L)\) has amplitude one but fails the proposed weighted absolute curvature condition. Thus that condition is stronger than the conclusion, as stated.

The radial compact plateau selected in the final version is inside the previously allowed reference-source class. It makes the annular interpretation of \(A\psi\) and \(A^2\psi\) accurate; no unmentioned plateau property is imposed on all allowed sources.

## Limits and decision

The curvature comparison is a proved quantitative transfer of a previously known smooth scale derivative to a newly controlled retained record. It does not produce the cancellation required in RC13 or RC17. Applying existing unsigned covariance bounds to the two terms separately gives order-one control, which is insufficient. The exact exponent interval required by the problem, full field-law uniqueness, non-Gaussianity, and conformal covariance are separate obligations even if the conditional scalar-amplitude implication is later activated.

No numerical check was run for this elementary differentiation and integration proof. There was no concrete algebraic uncertainty requiring one; the internal review reconstructs the symbolic steps and quantifiers directly.
