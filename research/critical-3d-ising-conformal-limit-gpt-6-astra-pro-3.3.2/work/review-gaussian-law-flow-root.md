# Root review of the Gaussian law flow and its conditional responses

Reviewed on 2026-10-06. The root investigator read both complete drafts, independently recomputed their new formulas, requested the stronger numerical interval in the energy average, and read back the final versions. The independent source reviewer separately checked the same final versions. No unresolved mathematical correction was found within the stated scope.

| Repository proof | Original draft name | Reviewed SHA-256 |
|---|---|---|
| `work/gaussian-law-flow-entropy-and-score.md` | `batch10-law-flow-entropy-and-projected-score.md` | `34f23c1a8e2a190c2031664fe823b49af0acd100be3ec6b614793c651691a16a` |
| `work/gaussian-law-flow-gradient-energy.md` | `batch10-law-flow-gaussian-heat-energy.md` | `845dbb0c6dde2e4e49a926dd9c93d39a35b91643b578d0b2affc691463383058` |

The copies in this unit preserve those bytes. The mapping above also explains the original names in the separate independent review. Hash equality records the reviewed text; the mathematical verdict rests on the calculations below.

## 1. The finite-scale and all-real-scale scopes

The fixed Gaussian weights are absolutely summable at each positive real scale, as are every fixed derivative in scale or center. Each source and each derivative is therefore a bounded random variable on a compact positive scale interval, although its deterministic bound need not be uniform as the scale tends to infinity. This distinction is sufficient for differentiation of the Gaussian-mixture density and entropy. Uniform large-scale estimates are invoked separately where an integral extends to infinity.

The required even local average estimate also holds for the noncompact Gaussian source. With the established covariance envelope of order distance to the power minus two, completing the square gives an unnormalized double sum of order at most N to the fourth power. Its normalizing squared volume is of order N to the sixth power. Hence the normalized local coefficient differs from its mean by O(N inverse) in L2. This is the actual missing extension from the earlier compact reference probe, and it is explicitly supplied in the new proof.

The global projected-score bound is imported with its full weighted denominator calculation, not just its compact-uniform version. The root reread that complete calculation. At fixed positive noise its error is O(N inverse plus b_N), and b_N is at most C N to the power minus two. Its pairing with the dilation velocity is consequently integrable in log N because the Gaussian variance proof supplies a uniform L2 velocity bound. These facts justify the bounded endpoint error in the conditional-covariance integral.

## 2. Hermite and information constants

Write s=1+epsilon squared, B=3-EY to the fourth, and U=Y+epsilon G. The negative score convention is essential. The reviewed expansions give

\[
E(U^3-3sU)^2=6s^3-9sB+\kappa_6(Y),\qquad E[U(U^3-3sU)]=-B.
\]

The canonical coordinates imply kappa_6=30 sum p_j cubed and B=3 sum p_j squared. The elementary fourth-moment lower bound gives B at most two, hence kappa_6 at most 10 sqrt(2/3) B, strictly below 9B for B positive. This proves the Hermite norm bound by 6s cubed. A Gaussian canonical component is allowed and does not affect the calculation.

Integration by parts gives ESU=1 and ES(U cubed minus 3sU)=0. Cauchy--Schwarz then has denominator s squared times 6s cubed, giving the Fisher deficit B squared divided by 6s to the fifth. Integrating over added noise variance gives the entropy denominator 48s to the fourth. The upper endpoint of this integration is justified by the exact mixture upper bound one half log(1+1/noise variance), which tends to zero. No unsmoothed density or unsmoothed Fisher information is required.

The direct DLR cubic derivative contains the coefficients 3, minus 6, and 4. Expanding the source with its central spin removed reproduces all three, including the last repeated-spin contribution. After summation the error in ETY cubed minus three is O(N inverse), independently of the subsequently added Gaussian noise. The lower bound for the projected microscopic score is thus valid also at zero noise as a conditional-expectation statement. It is not a density assertion at zero noise.

The native bound B much larger than N to the power minus three quarters divided by log N dominates the cubic error. It supplies all claimed uniform lower rates over bounded noise ranges. Those lower bounds can vanish; none supplies a positive limiting non-Gaussian witness.

## 3. The conditional covariance in the entropy derivative

The continuity equation follows directly by differentiating the translated Gaussian density. With negative score S its entropy derivative is E[dot Y S(U)], with a positive sign. Total covariance gives

\[
E\operatorname{Cov}(T,\dot Y\mid U)=ET\dot Y-E[E(T\mid U)\dot Y].
\]

Substituting the projected score therefore subtracts this conditional covariance from the raw contact j minus k. The new proof retains it. Fixed-noise entropy lies between the entropy of the observation noise and that of the Gaussian with the total variance, a bounded interval independent of N. The raw contact integrates exactly to minus one half the logarithm of the variance-to-volume ratio. The projected-score error is integrable by Section 1 above. These facts yield the stated conditional-covariance integral with a bounded endpoint remainder and its divergence to minus infinity.

Discarding that covariance would incorrectly predict an unbounded decrease in an entropy already bounded below. The identity pinpoints that error without asserting a pointwise sign or convergence of the entropy.

## 4. Complex centers, spectral indices, and the heat equation

For a complex center u+iv, the modulus of the Gaussian coefficient is exactly its real-center coefficient times exp(|v| squared/(2N squared)). The proof bounds a real signed exponential by taking absolute coefficients before applying the Ising pairing inequality. The covariance of that positive majorant is uniformly bounded by the established fixed-factor variance comparison. Thus an imaginary strip of width N in each coordinate has an N-independent bound on every fixed complex source disk.

Integer stationarity makes the center dependence periodic. Contour shifts then give exp(-2 pi N times the Fourier index's l1 norm). Differentiating the absolutely convergent center series and using a larger complex source disk justifies the exponentially small Laplacian and every needed fixed moment coefficient. Exact continuous translation invariance at a fixed center is not assumed.

Poisson summation uses all frequency indices. The mean energy is the squared norm of the conditional mean frequency, while c_N is the conditional mean squared frequency. Their difference is the averaged vector frequency variance and is nonnegative. Every nonzero frequency index has energy at least pi squared on the chosen fundamental torus. The on-site contribution gives the polynomial denominator lower bound. These facts justify the exponentially small difference, including its sign.

The source heat identity has coefficient 3-k_N. Differentiating its MGF in the center gives the negative gradient-energy term. After canceling the quadratic coefficient, the error begins with the fourth power of the MGF variable. Extracting that coefficient gives

\[
\dot B=4(3-k)B+12\operatorname{Cov}(K,Y^2)+O(e^{-cN}).
\]

Coordinate reflection removes the Wick cross pairings of the gradient with the source. The remaining covariance is therefore the connected four-point contraction with two signed gradient weights. Entrywise fourth-cumulant negativity alone does not give its sign.

## 5. The numerical endpoints of the logarithmic average

Dividing by B is legitimate on the large-scale tail; the existing native lower bound makes the exponential error divided by B integrable. The resulting integral is

\[
\mathscr J(T)=(T-t_0)-\frac16\log\frac{V_{e^T}}{V_{e^{t_0}}}-\frac1{12}\log\frac{B_{e^T}}{B_{e^{t_0}}}+O(1).
\]

The variance upper bound C N to the fifth and B at most two give the lower limiting average one sixth. The credited strict susceptibility bound gives variance much larger than N to the power thirteen thirds. The native B lower bound gives logarithmic decay rate at most three quarters. The upper endpoint is therefore

\[
1-\frac{13}{18}+\frac1{16}=\frac{49}{144}.
\]

These are liminf and limsup bounds on an average, with no claim that the average has a limit. They force arbitrarily large scales of negative covariance of order B, and exclude an everywhere-large-scale conditional-energy error o(B). They do not force a positive limiting B or a pointwise covariance sign.

## 6. The phase family and entropy equation

Uniform lattice phase together with integer spin stationarity produces exact real translation stationarity. Averaging the variance removes only unequal Poisson-index cross terms, so its own normalizer and its logarithmic derivative differ from the original ones exponentially. The complete MGF comparison implies identical scalar subsequential limits and equivalent full real-scale scalar convergence. No Lee--Yang property of a mixture is assumed.

The exact phase-family weak heat equation has a negative second-derivative term. After fixed Gaussian observation noise it becomes

\[
\partial_t p=-\bar c\,\partial_u(up)-\partial_u^2((Q+\bar c\varepsilon^2)p).
\]

The noise term has this sign because E[Y phi'(U)]=E[U phi'(U)] minus epsilon squared E phi''(U). Two integrations by parts in entropy give the displayed positive Fisher term plus the conditional-energy/score-curvature covariance. All derivatives and boundary terms are controlled by bounded-center Gaussian mixtures at a fixed scale. A Gaussian with independent gradient energy makes both the normalized heat flow and the entropy derivative zero, an algebraic sign check only.

The remaining conditional-energy covariance has no adopted sign. The original fixed-power non-Gaussian conformal limit and full sequence remain unproved.



## Subsequent sign correction in the same batch

This review certifies the two original frozen proof files and their identities. The later [DSS Hessian and matrix theorem](fourth-cumulant-matrix-and-field-comparison.md) and [signed-energy continuation](gaussian-law-flow-signed-energy.md) now prove the native covariance sign and strict real-transform inequalities. Their [separate root review](review-dss-signed-energy-root.md) supersedes the earlier pointwise-sign status; the conditional covariance in the entropy identity remains a separate uncontrolled quantity. The frozen core proofs and the independent review retain their original bytes and proof-stage hashes.
