# Self-review: quadratic overlap information

Research date: 2026-10-03. This is a derivation audit and separate finite implementation check, not independent-agent review or proof-assistant certification. The claim is an unconditional finite-model quadratic bound, not a full even spectral gap or the critical continuum theorem.

## Matrix proof

The lower GKS bound T>=G_ij G_kl and upper four-point pairing bound are applied before squaring. Consequently the ordered-pair covariance is entrywise nonnegative as well as PSD. The five positive diagrams bound it entrywise; they do not give an unjustified signed Wick-square comparison. Signed coefficients are handled by taking absolute values of the coefficient vector and then using operator norm bounds.

The b^2 and c^2 diagrams have norm B^2. The bc diagram uses weights p_i p_j and a weighted Cauchy--Schwarz estimate. The ab diagram requires the different weights G_ij sqrt(p_i p_j); using p_i p_j there would leave an uncontrolled susceptibility factor. The positive supersolution Cp<=(B+epsilon)p can be constructed even when C is reducible. Zero rows of the ab diagram are removed before division. The ac diagram is a permutation of ab. These facts make the final coefficient 1+1+2+2+2=8 independent of graph size.

All pair indices are ordered in the proof. The checker instead uses upper-triangular polynomial coefficients with Frobenius metric one on diagonal terms and one half on off-diagonal terms. This conversion was checked against full ordered matrix traces. Repeated spin labels, zero couplings and disconnected graphs are retained; diagonal overlap-pair variables are constant but output quadratic variables are not.

## Output gap and source projection

The exact variance decomposition uses independent Gaussian noise and includes three orthogonal terms. In particular the gradient energy is 4 tr H^2+4s tr H^2 C, while the variance has 2 tr H^2+4s tr H^2 C+s^2 Var(X^T H X). The minimization in the trace variable is valid in the stated t<=1/2 range. The 10/7 value applies at t<=1/4, not at every observation strength.

The source-pair covariance satisfies 0<=Cov(M^2,sigma_i sigma_j)<=2F_iF_j because the source weights are nonnegative. Replica independence supplies the extra G_ij factor for an overlap pair. Its Frobenius norm is bounded by the original observed-site covariance operator norm and A=sum F_i^4. Taking the variational supremum over the entire quadratic polynomial space gives a single optimal-regression bound; adding individual feature information would not be valid.

The orthogonal residual is exactly I_e-I_e,2. It is not information lost by conditioning on a quadratic sigma algebra: all entries of YY^T recover Y modulo global sign, so arbitrary nonlinear functions of them can retain all even information. The lower bound on the residual combines a genuine coordinate-readout FKG inequality with an odd linear-projection lower bound. Neither term's data-processing inequality alone would control their difference.

## Local quartic coefficient

The source cumulant Gamma contains six d2*C subtractions. Finite Gaussian density expansions show that the coefficient of s^2 in the nonquadratic posterior is Gamma contracted with the fourth probabilists' Hermite tensor, divided by 4!. The projected linear coefficient vanishes from the residual exactly because it already lies in the quadratic feature space. Gaussian Hermite isometry then gives the s^4 coefficient ||Gamma||_F^2/24. The actual output Gram matrix is used for projection and tends to the nonsingular Gaussian one. The fixed-volume lower bound on the mixture density justifies division, but grows badly with volume. No interchange of the s->0 and volume limits is asserted.

## Executed checks

The self-contained standard-library checker ran locally twice with identical reports. Eight finite models passed 2787 all-index pairing/diagram checks, six direct two-replica covariance-table comparisons, eight full symmetric-space covariance PSD tests, 64 signed quadratic tests, 32 restricted-gap PSD tests, 32 exact all-coordinate regressions, 12 regressions on proper observation marginals with sources left outside, eight heterogeneous-amplitude PSD tests, and 64 indexed-versus-trace Gaussian moment comparisons. Six further exact Hermite-series certificates compare the s^4 coefficient of full information minus optimal quadratic information with ||Gamma||_F^2/24; the s^2 and s^3 cancellations are also checked.

All acceptance uses Fraction arithmetic, rational Schur elimination and exact regression solves. The scalar B inserted in tested inequalities is an exact Rayleigh lower bound; passing with that smaller value proves a stronger finite test, rather than relying on a rounded spectral estimate. No Gaussian quadrature, Monte Carlo, numerical optimization, or unverified critical exponent is used.

## Evidence boundary

The complete written argument establishes the all-size quadratic statements. A lower bound for the full even spectral gap does not follow from restricting its infimum to quadratics. The new remainder criterion still requires an upper bound on the nonquadratic posterior at inverse-bubble strength. The quartic expansion only identifies its first fixed-volume coefficient. These are distinct open obligations; the source ratio and any limiting Gaussian branch remain assumptions in the asymptotic corollary. No literature-wide novelty claim is made.
