# Batch 42: covariance stability and the cut-energy threshold

Unit: Ising 3.3.6. Date: 2026-10-13. Author: Lacia. **Author-checked candidate; independent nonauthor review pending. Original target OPEN.**

## Result

The [complete CS1-18 proof](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch42-covariance-stability.md) upgrades the B41 mixed mean estimate to a two-detector covariance estimate. For a finite free zero-field ferromagnet, nonnegative spin sums A,B,T, and k_A=-cum4(A), similarly for B,T, it proves

\[
 0\le\operatorname{Cov}_0(A,B)-\operatorname{Cov}_{tT}(A,B)
 \le\frac98t^2k_A^{1/4}k_B^{1/4}k_T^{1/2},\qquad t\ge0.
\]

The proof uses GHS along an auxiliary nonnegative detector source, then optimizes the B41 all-amplitude mean bound. It does not differentiate an upper bound without controlling the derivative. Vanishing fourth-defect cases are included, and coefficient 9/8 is not claimed optimal.

For the actual critical free hole H=Z^3 minus any finite K, original full Gaussian variance V_R and original Binder deficit delta_R, let |a|<=C_a w_R, |b|<=C_b w_R and Q=<T^2>_H for any nonnegative finite field source. At the genuine spin tilt sT/sqrt(Q),

\[
 \frac{|\operatorname{Cov}_H(M_a,M_b)-\operatorname{Cov}_s(M_a,M_b)|}{V_R}
 \le\frac94 C_aC_b s^2\sqrt{\delta_R}.
\]

Signed detectors are controlled by coefficientwise absolute profiles. The theorem does not assert a Loewner comparison or a positive fourth-deficit inequality for arbitrary signed sources. Full Gaussian tails and finite free-volume limits are passed at fixed objects before stating the uniform finite-hole conclusion.

## Finite-dimensional consequence

If a hypothetical family has delta_Rn tending to zero, bounded normalized nonnegative cavity fields, fixed Gaussian envelopes for finitely many detector profiles and a convergent zero-field covariance matrix, its centered tilted detector vector converges to the Gaussian with that matrix, with every polynomial mixed moment. The proof gives an explicit positive-orthant logarithmic moment-generating error and all-real sub-Gaussian domination. It retains possible singular covariance and does not assume a random covariance mixture is deterministic.

No Binder-collapse family, covariance scaling limit, pure-power field normalization, all-Schwartz conclusion or S'-tightness is produced by this implication.

## Actual unpaid scale

For the true cut source T_K=sum_{e in partial_E K} sigma_{u_e}, with all edge multiplicities, Q_K=<T_K^2>_H. Its physical pinning field is beta_c T_K. The spin-cavity variance loss in original units obeys

\[
 0\le d_R(K)\le\min\{1,(9\beta_c^2/4)\sqrt{\delta_R}Q_K\}.
\]

For any unchanged original weighted record measure mu_R=Y_R P_R with total mass at most C, a positive limiting average of d_R forces positive mu_R mass on sqrt(delta_R)Q_K>ell for a fixed ell>0. This identifies the necessary cut-energy scale delta_R^(-1/2). The distributional estimate itself is not proved. This is a statement about the deterministic spin-cavity variance functional, not an identification with the full actual pool scalar or current-record conditional spin law.

An exact independent-spin family shows that the one-half deficit power cannot be improved uniformly over the broader finite-ferromagnet/source class; this is not cubic-lattice sharpness. At bounded normalized field a genuine variance gap e gives the certificate delta_R >= [4e/(9s^2)]^2. Its nonvanishing critical-model input remains missing.

## Verification and provenance

The [checker](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/batch42_covariance_check.py) and [complete compact output](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/batch42-covariance-check.json) passed 384 exact covariance bounds, 384 exact GHS auxiliary cases, 24 exact signed-detector dominations and three exact original-normalizer deleted-cube bounds. These counts include zero-field-source degeneracies. Rational Boltzmann weights and an atanh-series enclosure of log(2) keep the field comparisons exact. Twelve log-MGF comparisons are separate 80-digit non-interval diagnostics. All computation occurred locally; no Actions job was used.

The [source and author audit](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch42-intake.md) retains the precise GHS/DSS scopes, candidate B41 dependence, limit order and one report-level peer comparison. There is no independent nonauthor PASS. [B41's actual publication receipt](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/publication-batch41.json) records its successful main update after a concurrent-parent retry. B42 changes only six new own-unit files; actual publication identity is reported after the non-forced ref update succeeds.
