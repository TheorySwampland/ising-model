# Independent review of the real magnetic bulk-response manuscript

Unit **Ising 3.3.8**, batch 05. Reviewer: geometry05.
Review date: 2026-10-09 UTC.

**Verdict: PASS.** The complete frozen
[physical-source-drift-batch-05.md](../work/physical-source-drift-batch-05.md)
was read and its mathematical claims PF1--PF40 were independently reconstructed. The reviewed file has **708 literal LF, 27,744 UTF-8 bytes**, and SHA-256

eb38d1a58b2dc4996f8c3d0f82f0867f941f4cf8413943ab06f47714ccebce59.

The reviewer did not develop or author this manuscript or its positive-field enlargement argument. The reviewer authored the separate pivotal-precision branch, which is not a premise here. Root's contribution to PF34--PF36 is explicitly disclosed in the author manuscript; this review is separate from that contributing author check. No mathematical repair, added hypothesis, or change of conclusion was required.

## 1. Reference normalization and the finite-strength scalar bounds

The original compact-reference normalizer Gamma_L is retained throughout. The Gaussian probe's variance v_L is bounded above and away from zero but is not set to one. The strict positivity of its fourth defect comes from the already established nonnegative zero-field four-point measure and the fully repeated origin term. None of the new lower bounds assumes that delta_L has a positive limit.

The complete RF manuscript was read; the scalar positive-source product and its fixed-source passage were checked in GD Sections 1--2. The finite summable source is bounded, so its even entire moment-generating function has exponential type. Pairing its Lee--Yang zeros removes the genus-one linear factors; a quadratic Gaussian exponential factor is not present at this fixed-source stage. The retained identities are

\[
 v=2\sum_j\lambda_j,\qquad
 \delta=12\sum_j\lambda_j^2.
\]

A hypothetical Gaussian factor in a limiting product would cancel from the deficits under review, but none is silently inserted here.

Direct differentiation of log(1+lambda theta^2) gives
2lambda(1-lambda theta^2)/(1+lambda theta^2)^2. Subtracting this from 2lambda yields exactly

\[
 2\theta^2\lambda^2
 \frac{3+\theta^2\lambda}{(1+\theta^2\lambda)^2}.
\]

The derivative of (3+q)/(1+q)^2 is -(5+q)/(1+q)^3, and
lambda_j <= sqrt(delta/12). Summing proves both sides of PF10 with their displayed factor 1/6 and the upper factor 1/2. The variance interpretation also gives S<=v. The looser constant c_A uses only the previously proved uniform upper v^*, so it has no hidden dependence on L.

The entropy is theta p'(theta)-p(theta). Therefore R''=S,
E=theta R'-R and E'=theta S, with R=E=0 at zero. Integrating the lower and upper theta^2 bounds for S gives exactly the four constants in PF14: c_A/12, 1/24, c_A/4 and 1/8. Spin-flip evenness handles negative magnetic strengths. These are fixed-strength witness comparisons and do not decide the scale dependence of delta_L.

## 2. The annealed pressure improvement really pays the fourth derivative

The relevant all-real cell argument was read in SR Sections 1--3, including its actual signed boundary fields, susceptibility budget, density ratio and true magnetic grid law. The source-envelope and normalization-jet proof was read in FT Section 2.

For every real additional cell source tilt, the DSS variance bound implies a centered sub-Gaussian proxy a_C. Integrating its tail gives the stated fourth moment bound 16a_C^2. Cauchy--Schwarz then bounds the third cumulant by 4a_C^(3/2), and the fourth cumulant has absolute value at most 19a_C^2. Consequently PF16, including the new fourth derivative bound on rho, follows by summing cells. The estimate
sum a_C^2 <= sqrt(sup a_C) sum a_C^(3/2)
has the correct direction and its supremum is uniformly bounded by the inherited cell budget.

Independent differentiation of log E exp V yields

\[
 (\log E e^V)''''=
 E V''''+4\operatorname{Cov}(V',V''')
 +3\operatorname{Var}(V'')
 +6\operatorname{cum}(V',V',V'')
 +\kappa_4(V').
\]

The formula applies to the random nonlinear exponent V(theta), not only to a linear exponential family. Its three-argument mixed cumulant and all numerical coefficients agree with PF18.

The exact exponent and its conditional Gaussian approximation differ by the pathwise bounded rho. Their normalized grid densities therefore differ by the factor in PF19, including both normalization factors and the exponent 2d_theta. Under the comparison grid law, the denominator is at least one by Jensen: E P=0 and Q>=0. Its numerator moments are bounded using Q<=v^* and the original sub-Gaussian envelope for P. The resulting fixed polynomial moments are uniform on every prescribed interval |theta|<=A. The true grid law inherits them through PF19.

Replacing the four derivatives of K_r by those of theta P+theta^2Q/2, and changing the grid law in each moment or cumulant, costs O_A(s_(L,r)). Products of several rho terms are still bounded by a constant times that budget because the budget is uniformly bounded. This proves PF20, rather than merely differentiating the older cubic pressure bound.

Both annealed pressures are even. At zero their values and first derivatives vanish; their second derivatives equal
E P^2+E Q=v_L; their third derivatives vanish. Four integrations of PF20 prove PF17 with powers |theta|^(4-j), including the Fisher error O_A(epsilon theta^2). A fixed mixed boundary need not have zero third cumulant, and no pathwise quartic claim is made. Thus the extra power is correctly obtained only after annealing with spin-flip symmetry.

For each fixed L, the absolute summability of the source permits truncation to finitely many cells, uniform convergence of the random bounded sources, and passage of all fixed real derivatives on compact magnetic intervals. The estimates are uniform in L only after the already established budgets are used; the large deterministic l1 norm of X_L is not substituted for those budgets.

## 3. The joint magnetic bulk functional and its true-law distinction

The compensated exponent is theta P-theta^2D/2. Its first and second derivatives are P-theta D and -D. The log-partition second derivative consequently yields exactly

\[
 -\partial_\theta^2\log A
 =E_{\widehat\nu_\theta}D
   -\operatorname{Var}_{\widehat\nu_\theta}(P-\theta D).
\]

The random variance Q, or equivalently D=v_L-Q, remains inside both the magnetic weight and the random score. There is no independence or concentration hypothesis for P and D.

Since log A=p_hat-theta^2v_L/2, the pressure derivative estimate from Section 2 gives PF22. Division by theta^2 and PF10 give PF23. At zero the Taylor coefficient is
-kappa_4(P+sqrt(Q)Z)/2=J(L,r)/2,
with the RF convention for the retained fourth functional. The factor 1/2 is correct.

The sufficient relative-error condition PF24 is necessary for the particular positive lower bound PF25. It is not replaced by the weaker statement epsilon->0 when delta_L might also tend to zero. Integrating PF25 gives c_A/24 and c_A/8 for the pressure and entropy witnesses, and c_A/6 for the signed score correction in PF28. The negative-theta form follows from evenness.

The actual magnetic grid marginal is pi_theta, whereas the displayed retained functional uses nu_hat_theta. In the true experiment the conditional mean and variance are K_r'(theta) and K_r''(theta), not P+theta Q and Q exactly. PF16--PF20 explicitly control the changes in derivatives and in the law. The closing exact total-variance formula therefore has the correct state and conditional law.

## 4. The physical entropy derivative is a signed original-state quantity

The derivative of the Gaussian profile with h=log L is
a_L(x)(2|x|^2/L^2-k_L), which gives PF29. The full exponential-family entropy derivative can be reconstructed without an additional measure comparison:

\[
 \partial_h p_L=\theta E_{L,\theta}Y_L,\qquad
 \partial_h p_L'=
 E_{L,\theta}Y_L+\theta\operatorname{Cov}_{L,\theta}(X_L,Y_L).
\]

Thus
partial_h(theta p_L'-p_L)
=theta^2 Cov_(L,theta)(X_L,Y_L).
The zero-field variance derivative is v_L'/2=Cov_0(X_L,Y_L). This independently checks the identity credited to SS26; no new source from a different observation experiment is needed.

DSS and FKG give 0<=H_(L,theta)<=G entrywise. The positive a_L weights make their sum equal to the strictly positive scalar S_L(theta) when theta is nonzero. They therefore define the probability in PF31. Because that probability is symmetric in x,y, averaging the multiplier 2|x|^2/L^2 replaces it by
(|x|^2+|y|^2)/L^2. The result is exactly PF32,

\[
 \partial_h E_L(\theta)=
 \theta^2 S_L(\theta)(m^{\rm def}_{L,\theta}-k_L).
\]

No Loewner order for H is required for this computation. Combining it with E_L'(theta)=theta S_L(theta) proves the compensated identity PF33. The uncompensated factor m^def-k_L is not assigned a sign.

## 5. Uniform control as magnetic strength tends to zero

The reviewer directly checked the finite graph model and Corollary 1.3 in
[Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3).
Its arbitrary real external fields apply to the conditional-cell estimates and to the fixed-source comparison. No high-temperature exponential-decay conclusion is imported.

The precise GHS statement was separately read in
[Camia--Garban--Newman, arXiv:1205.6610v5, Theorem 3.6](https://arxiv.org/html/1205.6610v5#S3.SS1).
It states the nonpositive three-spin cumulant for a finite pair ferromagnet with an arbitrary inhomogeneous nonnegative external field and any vertices. Thus the exact finite input covers the positive interpolation in PF34, including repeated labels. This review uses that fully displayed classical statement; it does not claim a new reading of every page of the original GHS papers, or adoption of any planar scaling theorem from the paper.

For theta>=0 and a_L<=b_L, differentiating a covariance along
theta[a_L+t(b_L-a_L)] gives a nonnegative linear combination of GHS three-cumulants. Hence the covariance decreases and

\[
 H_{\theta a_L}(x,y)\le H_{\theta b_L}(x,y).
\]

For negative theta, global spin flip gives the same covariance statement. The two sources use the same Gamma_L. In particular b_L is not the enlarged-scale source divided by Gamma_(sqrt2 L).

Multiplication of the original positive pair weights by exp(T_L/2) changes their source factor from a_L(x)a_L(y) to b_L(x)b_L(y). The GHS comparison bounds this enlarged-source quadratic form by the Fisher deficit of Z_L at its own true magnetic tilt theta b_L. The scalar PF10 upper bound therefore gives a numerator at most
(theta^2/2)(-kappa_4(Z_L)).
The tile envelope bounds the last defect uniformly by twice its uniformly bounded variance squared.

The lower Fisher bound c_A delta_L theta^2 now cancels theta^2 before division. This proves the C_A/delta_L exponential radial budget uniformly for
0<|theta|<=A. The tail bound
P(T>u)<=min(1,(C_A/delta_L)exp(-u/2))
and integration beyond twice the logarithmic budget prove PF35 for each fixed radial moment. Consequently PF36 has the displayed theta^4 factor and no logarithmic loss in magnetic strength.

The infinite-state passage uses finite free boxes at fixed finite source support, followed by deterministic l1 source tails. Source densities and the required fixed spin moments converge on compact real magnetic intervals. The pointwise GHS comparison and all positive weighted sums thus pass in the stated order. No uniform limit with both box and source radius growing is used as an unstated theorem.

The probability measure is undefined at theta=0, as the manuscript says; PF36 there is simply the zero identity. The proof does not differentiate the GHS inequality again or infer a higher physical-jet sign for -kappa_3.

## 6. Compensated paths, fixed entropy, and the remaining gap

For a general nonnegative summable field b,
dD(mu_b||mu_0)/db_x=sum_y C_b(x,y)b_y.
Subtracting from the derivative of bGb/2 gives exactly H_b b, which is entrywise nonnegative. This proves PF38 and the finite positive-field interpolation form of PF37. Along theta=c Gamma_L, the coefficient of the unnormalized Gaussian source remains fixed and the Gaussian profile broadens pointwise.

The all-strength compensated monotonicity uses the exact identity and the finite summable-field interpolation. It does not require constants in PF17 or PF34 to be uniform when theta=c Gamma_L grows. The fixed-A estimates and the all-strength path are not interchanged.

For a fixed L, the derivative of E_L(theta) is strictly positive for theta>0. The estimate
D(mu_(L,theta)||mu_0)<=theta||X_L||_infinity
uses p_L(theta)>=0 and shows that the positive quadratic term in E eventually dominates. Thus every positive entropy level is reached exactly once. The implicit derivative in PF39 follows by dividing PF32 by theta E_L'(theta)=theta^2 S_L(theta)>0.

On a branch with delta_L>=delta_0, the chosen upper magnetic endpoint exists: the explicit c_A decays as a constant times A^{-2}, so c_A delta_0 A^4/4 grows quadratically. The upper E bound and v^* give a positive lower endpoint. This justifies the stated compactness of the diagnostic magnetic strength on that branch.

None of this changes the target field normalization. The bare coefficient on a fixed-entropy curve is monotone, while the response of theta_L itself retains k_L-m^def. No integrable bound on that response over all logarithmic scales is proved. The manuscript correctly leaves fixed pure-power amplitude, a positive critical defect floor, full-sequence covariance/law selection, and conformal covariance open.

## 7. Checker inspection and final scope

The complete new checker and saved result were read without execution:

- check/check_physical_source_drift.py, SHA-256
  66ac36ed6fca3ffda170cc658c1a765941198fed44ce597b9d91cef8fd2bd673;
- check/physical-source-drift-result.json, SHA-256
  32fc1d8b9ef06cf62c6eea71fc48fd79ab9d51d9bd5ea41e16e84ca28cce03cb.

The saved result has **480 exact Fraction assertions**. The finite spin weights
product_e(1+t sigma_u sigma_v) have the correct homogeneous pair-ferromagnet marginal. At theta=log(2), integer positive source coefficients make the genuine tilted weights exactly rational. The checker separately constructs the conditional Gaussian moments and the compensated generating series; the derivative comparison ranges stay within the known formal series order after differentiation. The signed source-tangent calibration checks the coefficients and the factor of two in PF32 without pretending that those finite fixtures are physical critical lattices.

The finite positive lambda arrays test only the scalar product kernels and are explicitly not claimed to be moment-generating functions of probability laws. The GHS enlargement and the original infinite-state estimates are supported by the analytic proof and the checked primary theorem, not by extrapolating those arrays or graphs.

No discrepancy was found, so the completed 480-assertion run and older suites were not repeated. No frozen author file was modified. The PASS verdict applies to the exact manuscript hash stated at the beginning.
