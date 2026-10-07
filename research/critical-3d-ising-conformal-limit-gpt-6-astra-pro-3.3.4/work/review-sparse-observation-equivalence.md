# Review of sparse observation and Gaussian precision

Date: 2026-10-07, batch 10. Reviewer: weak_noise, a non-author of the SO manuscript. **Verdict: PASS after two corrections, both read back.** The complete finite relative inequality, actual spectral calibration, fixed-polynomial observation comparison, selected-scale complete linear comparison and magnetic-defect implication are valid at their stated quantifiers.

## 1. Reviewed object and independence boundary

The entire SO1–SO37 manuscript was read, and every displayed derivation was independently recalculated. The final reviewed mathematical text is [sparse-observation-equivalence.md](sparse-observation-equivalence.md):

| Property | Value |
| --- | --- |
| Bytes | 21,293 |
| Newline count | 356 |
| SHA256 | 81209660bd97373fb80242c09614c882c8d5a34a759acad4e5d548d4fdd4366c |
| Git blob | 30818ec743a03bb6faeefd42ceec0cc7c0adfb9e |

The first complete read bound SHA256 106e28f43070ddabdead2673368f962d008880f5b894f54262629471f1e502e2, 21,207 bytes. Two issues were sent to the author; the reviewer did not modify the main text.

1. SO16 initially used exp(-|x| squared/N squared), while the original source in PB29 and GP1 is exp(-|x| squared/(2N squared)). The author restored the latter source. This makes SO36's identification with the original same-scale full-Gaussian deficit exact; its estimates do not change.
2. SO10 initially introduced lambda_N for every real N>=2. For an arbitrary positive compact smooth patch, I_N can be empty at small N. The author restricted the definition to sufficiently large real N>=N_0(rho). The positive patch then contains the required square. No large-scale conclusion changes.

The Gaussian companion [weak-noise-transfer.md](weak-noise-transfer.md) was developed by this reviewer. The reviewer also proposed the translation/Cauchy patch mechanism reused in SO. Consequently this document is a non-author audit of the SO manuscript and its new mask comparison; it is not represented as an independent review of the reviewer's own WT manuscript or as a new independent discovery of that patch mechanism. Root's separate WT review provides the non-author check of those companion deductions.

WN's main text and complete review were read independently at the fixed peer version recorded in WT. The full SM main/review source pair was not newly opened by this reviewer. All finite mask identities needed for this review were instead reconstructed directly from SO's complete proof. The selected susceptibility lower bound and earlier block/Gaussian comparison retain SO's historical audit boundary. The relevant PB/GP source definition and Gaussian bounds were checked directly in the local files.

The primary [DSS Corollary 1.3](https://arxiv.org/html/2107.09243v3) was reopened at its full statement. [ADC v4, Theorem 5.6 and (5.36)–(5.37)](https://arxiv.org/html/1912.07973v4) were reopened at the displayed statements and their surrounding dimension assumptions. No full primary-paper proof is newly claimed reviewed.

## 2. Complete mask optimization and the exact relative cost

The checkerboard coercivity constant in SO1 is correct. Conditioning on the complement of one parity leaves that parity independent, with conditional variances at least sech squared(6 beta_c). The two bounds add to twice the total variance, leaving the factor one half in eta. The argument applies to every principal observed-spin covariance matrix before the mask is revealed.

For positive diagonal Pi, the similarity transform of A=I-Pi+G Pi is
K=I-Pi+sqrt(Pi)G sqrt(Pi). Since G>=eta I in the positive-semidefinite order and eta<=1,
K>=I-Pi+eta Pi>=eta I. This validates SO3 even when some probabilities equal one. Sites of probability zero are removed; the empty observed mask is treated separately.

The normal equation gives

\[
 E[XT_B]=E[T_B^2]
 =F^{\mathsf T}\Pi u
 =\sum_i\pi_i(1-\pi_i)u_i^2
     +(\Pi u)^{\mathsf T}G(\Pi u).
\]

This is the optimum among deterministic coefficient arrays u, not among mask-dependent arrays. The nonnegative first summand is bounded by q and q<=EX squared. Neither F nor u needs to be nonnegative.

Conditional on B_i=1, the diagonal G_ii=1 cancels exactly:

\[
 F_i-(G_Bu_B)_i
 =\sum_{j\ne i}(\pi_j-B_j)G_{ij}u_j.
\]

The conditional mean is zero, and independence of all remaining mask bits gives SO5's weighted variance. In particular, the external factor is pi_i, while the internal fluctuation factor is pi_j(1-pi_j). Their order is not interchangeable before summing.

Completing the finite quadratic form for each mask gives

\[
 Q_B^{\rm av}-q
 =E_B[r_B^{\mathsf T}G_B^{-1}r_B]
 \le\eta^{-1}\beta_I\sum_j\pi_j(1-\pi_j)u_j^2
 \le\eta^{-1}\beta_Iq.
\]

This is SO6–SO7 with the full random inverse retained. Deterministic masks have zero fluctuation cost. Affine functions of the mask do not improve the centered source by spin-flip symmetry. The admissible full linear class has an arbitrary coefficient vector for every complete mask, so no smaller conditional information set is used.

For the Gaussian record in SO8, multiplication of its covariance by Pi gives

\[
 [G+\Pi^{-1}-I]\Pi=G\Pi+I-\Pi=A.
\]

Its optimal coefficient is therefore Pi u, and its complete linear energy is exactly q. This identity includes noiseless coordinates when pi_i=1, because G remains coercive. It equates linear prediction energies; it does not equate nonlinear posteriors.

## 3. Actual plane calibration and bounded covariance profiles

The positive patch in SO10 exists for every sufficiently large real N because rho is smooth, nonnegative and not identically zero. The Rayleigh vector 1_B/sqrt(rho) has squared Euclidean norm at most |B|/rho_0 and quadratic form Var(Y), yielding SO12 in the stated direction.

For every normal shift t and tangential shift u, translation invariance gives identical variances for Y and its translated copy. Cauchy–Schwarz bounds their covariance by Var(Y). Its terms are nonnegative. The triangular overlap is at least a constant times |B| on the stated smaller square, so the unweighted covariance mass of each shifted plane window is bounded by C Var(Y)/|B| and therefore by C_rho lambda_N.

A fixed number of those windows covers the observation support after any translation. This proves the full plane-row bound, including external indices i outside I_N. Covering a three-dimensional radius-R box at each of its O(N) heights proves chi_R<=C_rho N lambda_N. The independent upper bound lambda_N<=C_rho N follows from the three-dimensional infrared kernel restricted to the two-dimensional plane. The diagonal contributes a bounded amount and does not change this order.

The finite C_{N,H} is positive self-adjoint in the weighted Hilbert space. Its norm bound by one follows from

\[
 \langle g,C_{N,H}g\rangle
 \le\langle |g|,C_{N,\infty}|g|\rangle\le\|g\|^2.
\]

This is valid for signed g, using entrywise GKS only inside the absolute-coefficient envelope. It does not rely on a Loewner comparison of two different Ising covariance matrices. The plane-row estimate also controls C_{N,H} in the supremum norm, uniformly in the free outer box.

With the repaired full Gaussian source, SO17 gives bounded bulk variance and F_i<=C chi_R/Gamma_R. The algebra behind SO19 is

\[
 v_i\le C\frac{N\chi_R}{\Gamma_R\sqrt{\lambda_N}}
 \le C\sqrt{\frac{\chi_R}{N\lambda_N}}\le C_\rho.
\]

Here R/N is bounded away from zero for large real N, and Gamma_R squared is comparable to N cubed chi_R. Applying the plane row estimate proves the same bound for Cv. Thus the actual two covariance-generated tests are uniformly bounded deterministic arrays, although they can depend on N and H. The third sampled smooth h is bounded by construction. Their Hilbert norms and all fixed joint spin moments are uniformly bounded through the valid positive Wick envelope. This justifies using them in SO25; no derivative bound or smooth convergence of the first two arrays is assumed.

## 4. Exact matched noise and the polynomial estimate

The probability pi_i=t_i/(1+t_i) is essential: it gives (1-pi_i)/pi_i=1/t_i exactly. With t_i=alpha rho_i/lambda_N and b_N squared=1/(N squared lambda_N), both conditional record covariances are

\[
 b_N^2\sum_i\rho_i^2g_ik_i/t_i
 =\alpha^{-1}N^{-2}\sum_i\rho_i g_i k_i.
\]

Both records have the same conditional mean T(g), and their noise is centered conditional on all spins. The mask is retained in the actual posterior. The Gaussian primitive observations leave the original couplings because their likelihood's spin-square term is constant.

For any k>=2, the Bernoulli cumulant is divisible by pi(1-pi); its remaining polynomial is bounded on [0,1]. Therefore its weighted sum is at most a fixed constant times the conditional variance multiplied by J_N to power k-2. In the proposed test class,

\[
 J_N\le C\left[\frac{\sqrt{\lambda_N}}{\alpha N}
                      +\frac1{N\sqrt{\lambda_N}}\right]
 \le C_\alpha N^{-1/2}.
\]

The last inequality uses both lambda_N<=C N and the positive patch lower bound lambda_N>=c. It is valid on all sufficiently large real scales, independently of the selected-scale susceptibility lower bound.

For a fixed list, conditional mixed cumulants are controlled by linear combinations or polarization of the same bound. The means and covariances match exactly; every other term in the finite moment-partition formula contains a higher noise cumulant and is O_alpha(N inverse square root). Multiplying by any polynomial of the common conditional means and by X, then applying Hölder to the already bounded spin moments, proves SO25. Its application to P_N squared has the same fixed-degree property.

This argument tolerates deterministic N,H dependence of the test arrays and of the polynomial coefficients, provided their number, degree and coefficient bound remain uniform. It does not establish a growing-complexity approximation or total variation equivalence. In particular the estimates supply no convergence of the complete likelihood or sigma algebra.

## 5. The full linear comparison has a selected-scale quantifier

The Gaussian noisy record has a finite Hilbert space containing every microscopic observed coordinate. Its linear optimum is SO26, not a restriction to fixed macroscopic tests. SO9 then identifies it with the deterministic reveal optimum exactly.

On the compact two-dimensional observed set, the square of the actual infrared kernel has total mass O(log(2+N)). Together with pi_max<=C alpha/lambda_N, the finite relative bound gives SO27 uniformly in H. The manuscript uses q<=C; the still valid smaller bound q<=C alpha is not needed for its claim.

The error in SO27 vanishes when lambda_N/log N tends to infinity. The previously established selected radii, with chi_R>=cR to the three-halves power, satisfy this condition through SO11. Neither SO11 nor the infrared bound proves the condition at every scale. SO28 correctly retains this limitation, while its independent polynomial error is valid at every sufficiently large real N.

The score identity relative to the full linear class is also correct. For each experiment separately, L is the orthogonal projection of the true posterior M onto that experiment's complete linear space. Therefore

\[
 2E[XP]-EP^2-EL^2
 =E|M-L|^2-E|M-P|^2.
\]

It is an exact finite identity. Neither term on the right is assigned a continuum limit individually.

## 6. Cubic coefficient and magnetic meaning

SO29 normal-orders the cubic at the actual finite Gaussian-record variance nu+n_N/alpha. Expanding into the four independent Gaussian degrees gives every coefficient in SO30, including the term 9(EY to the fourth power-nu squared)r. The residual fourth cumulant in SO31 keeps the correlated Gaussian terms until their cumulants vanish; it does not impose linear orthogonality on the cubic.

The two-term resolvent approximation leaves the exact squared linear cost
alpha to the fifth power times <C squared v,(I+alpha C) inverse C squared v>. Combining this with the optimized scalar cubic coefficient yields SO32. Uniform spin moments and n_N bounded away from zero give

\[
 B=-A_{N,H}+O(\alpha),\qquad
 \alpha^3 S=6n_N^3+O(\alpha),\qquad
 \alpha^{-3}\epsilon^2=O(\alpha^2),
\]

with constants independent of N,H. This proves the uniform error O(alpha) in SO33. The polynomial coefficients are bounded at each fixed alpha, since S>=6n_N cubed alpha inverse cubed. SO25 can therefore be applied to the identical polynomial in the reveal record. Multiplying the spatial comparison by alpha inverse cubed merely changes its allowed fixed-strength constant, giving SO34.

The order remains fixed N outer exhaustion, selected spatial limit at fixed alpha, and only then alpha decreasing to zero. The theorem does not supply a diagonal schedule alpha(N). A nonzero cubic coefficient is still an unresolved property of the critical model.

For SO35, DSS makes each scalar covariance maximal at zero in any signed field direction. Its second derivative is the indicated fourth cumulant. Contracting against a nonnegative source gives the Hessian of D(w)=-kappa_4(M_w), with the factor -12. Convexity and fourth-degree homogeneity make D to power one fourth a subadditive gauge on the positive source cone. Differentiation at Y proves

\[
 -\kappa_4(X,Y,Y,Y)\le D(X)^{1/4}D(Y)^{3/4}.
\]

The extension to zero defect follows by continuity. Cauchy gives EY to the fourth power>=(EY squared) squared, so D(Y)<=2(EY squared) squared<=2n_N squared. This yields precisely D(X)>=A to the fourth power/(8n_N to the sixth power). The upper bulk variance bound then proves the lower bound on delta in SO36. The Gamma normalization cancels exactly. After the Gaussian-width correction, the outer limit uses the same untruncated source as PB/GP.

Thus an actual uniform positive mixed amplitude would imply a positive original magnetic fourth deficit. A positive unseparated posterior energy, or an uncontrolled fixed-strength higher-order term, is not used as a replacement for that amplitude.

## 7. Dimension count and exact finite rerun

The shell sum in SO37 has three cases. For p<1 it grows as a to power -(2-2p); at p=1 it grows logarithmically; for p>1 it stays bounded. Multiplication by a to power 2-p gives respectively a to power p, a log(2/a), and a to power 2-p. All vanish for 0<p<2. This is a finite-support counting extension of the linear fluctuation estimate, not a proof of a two-point Riesz limit or a transfer of planar topology.

The full [sparse_observation_equivalence.py](../check/sparse_observation_equivalence.py) source was read, copied without changes to a scratch directory, and executed with uv run. Its analytic rational spin law, covariance matrices, normal equation, every positive-probability mask and each random inverse were checked. The checker covers positive, signed and zero sources, with mask probabilities including zero and one.

| Verification | Result |
| --- | --- |
| Graphs | 3 |
| Source/mask profile records | 36 |
| Positive-probability masks | 279 |
| Strict mask-optimization gaps | 12 |
| Exact assertions | 882, all PASS |
| Script SHA256 | 084f57d1ee86cdc6382bc2187758425d1272748798559714a5824a1e893c6999 |
| Result SHA256 | e0ee506862073bb651dd7a240b930d30428e3b351f84167073da2833af0948d4 |

The scratch result agrees byte for byte with [the recorded result](../check/sparse-observation-equivalence-result.json). The original result file was not rewritten. The finite examples use their own explicit coercivity constants from incident rational couplings; they are not claimed to be the critical cubic-lattice state. The check verifies SO3–SO9 and finite inequality arithmetic. The scale and polynomial results rest on the proofs above, not these small graphs.

The corrected manuscript passes. It advances a complete microscopic comparison while retaining the unresolved original non-Gaussian amplitude, pure-power normalization, full-sequence law and full conformal covariance.
