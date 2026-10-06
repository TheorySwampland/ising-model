# Self-review: fixed-endpoint path capacity

Ising 3.3.1. Research date: 2026-10-06. Read baseline `e31752d27c01e6aeeb1c8fe7573df25caf94681d`. This is a self-review of the full argument in `fixed-endpoint-path-defect.md`, supplemented by independent exact spin/current calculations. It is not an independent-agent audit, external referee report or formal certification.

## Fixed endpoints and the contact direction

The previous theorem used rank-one source averages. Here a,b,c,d are fixed first, and the proof does not infer a coefficientwise statement by polarizing an inequality. Every fixed-pair current has normalizer G_H(a,b)Z_H or G_H(c,d)Z_H. Source-infeasible pairs are omitted in the finite conditional laws; on the critical full lattice all finite pair correlations are positive. Repeated marks remain in the finite formulas even when their boundaries cancel.

After the first native odd component S is exposed, its outside current is sourceless and its crossing counts are independent even counts. If either second mark is removed, or their free correlation on D=H minus S is zero, both physical and independent augmented contact are one. Otherwise the source-transfer normalizer is gamma=G_D(c,d)/G_H(c,d), not a surviving same-source variance. The physical avoidance integrand contains A(T)B(T); the independent full-H augmented avoidance contains A(T)^2. The inequality follows from B<=1, gamma<=1 and Cauchy--Schwarz. No stochastic order for complete current supports or unrestricted triangle theorem is used. The complete finite argument, not just the peer's source-averaged conclusion, is reconstructed.

The two-leg visit kernel is essential. On the fixed 0-to-3 source in a four-site path, both inner points are visited with probability one, but the geometric-mean replacement gives 10/13 at t=5/13. Both orientations in (13) are retained before the double sum is symmetrized. The scalar trial denominator need not be a new positive-semidefinite covariance kernel; it is positive when the numerator is positive, by its diagonal. Capacity is used only as the explicit supremum of these nonnegative trials.

The factors in (15) were tracked independently: physical D_4=2G_ab G_cd p; the comparison is theta<=2p; and the second-moment contact lower bound has denominator 2G_cd. The resulting coefficient is G_ab/2. No reversed comparison of two augmented clusters appears.

## Geometry and passage

The transversal is formed from a simple native a-to-b path stopped at its first exit face. Only one vertex from each signed coordinate level is used. It stays in a deterministic ball even when the rest of the path makes remote excursions. Level separation, not path-index separation, bounds correlations. The source-resolved theorem loses no probability factor for requiring a random pair to be far apart: the four marks were fixed to be separated from the start.

In finite outer boxes, the infinite critical axial function is an upper envelope for their two-point kernel, by free-volume GKS and infinite-lattice MMS. Lower bounds for the two legs are only used after fixing the four sites and radius and passing finite spin correlations to the infinite free state. Extrema over the finite ball converge. Neither current-record convergence nor random perforated-domain uniqueness is needed for this passage.

Under a two-sided power envelope, changing a point within n/8 of the anchor changes each distance to the other source marks by at most a fixed relative factor. This makes the two legs comparable without a gradient hypothesis. Summability along the transversal requires p>1. The p=1 calculation instead has a logarithmic denominator; the proof cannot produce a constant normalized defect there by suppressing this logarithm.

## Peer gradient and unconditional theorem

The used peer scope is Sections 1--4 of Ising 3.3.3's adaptive spectral note. Its exact commit/blob pin is in the source record. The argument is reproduced from its primary ingredients: axial MMS, the infrared upper bound, the Duminil-Copin--Panis critical lower bound, and the positive two-site transverse transfer representation. The latter is used for g(j)+G((j,x_perp)), never by declaring G off-axis itself a positive Laplace transform. Critical continuity supplies the beta-up-to-beta_c passage for each finite transverse vector.

With 0<lambda<a<1, log convexity between floor(lambda n), floor(an), and 3n gives a ratio exponent 1-theta_n. Dividing the additive gradient by g(3n) leaves n^-theta_n. Choose theta_n eventually strictly above the fixed kappa<1/3. The derivative is not claimed to be O(1/n), and kappa=1/3 is excluded. The fixed buffer radius a_kappa n^kappa makes the telescoped logarithmic ratio uniformly bounded, rather than tending to zero being necessary. Its constant can be chosen so both legs lie between one half and twice their anchored values.

The extrema ratio in (23) is at least u_a v_a/64. Together with the finite 1/2 factor, the transversal produces (r+1)/(128L_r) times the anchored star. The infrared estimate supplies L_r<=C(1+log n). Label permutations give the maximum of the four stars with uniform constants, including quadruples with no diameter bound.

## Macroscopic separation and the actual open target

Choose four separated cubes inside one fixed positive plateau of the original f. Every retained tuple satisfies a fixed continuum separation, and there are order N^12 such tuples. The pointwise lower bound contributes N^(1-3p), while V_N^2<=C N^(12-2p). The original masked defect is therefore at least cN^(1-p). Its denominator is never conditioned on the mask. This is stronger in separation than the preceding mesoscopic-mask statement, but it is still a vanishing lower bound.

The unconditional enhancement divides by THREE correlations. Non-Gaussianity is tested at the TWO-correlation/Wick scale. Confusing those scales would falsely turn a growing enhancement ratio into a positive limiting cumulant. Additional branching, tortuosity or separated strands need an actual source-law probability and correlation-energy estimate. The Aizenman--Burchard idea was not applied: its needed crossing hypotheses were not established here.

## Executed tests and scope

The new checker pins the old finite oracle and does not alter it. Six finite models provide 695 fixed endpoint channels, 695 independent spin/current identities, 1,005 conditional-hole checks, 1,178 one-/two-visit checks, 3,015 two-leg trial checks and 60 deterministic path checks. The direct physical sums involve 142,973 support-pair terms. They include repeated marks, zero couplings, disconnected graphs, unequal couplings and a cycle with a tail. Three exact current classes sum every integer multiplicity. Fixed endpoint source sums are normalized by the independently computed spin correlations.

Negative controls retain the false geometric-mean visit estimate and the non-equivalence between a prescribed source pair and its rank-one source mixture. Rational interpolation tests check parameter and floor arithmetic. Repeated outputs are checked byte by byte in the final manifest. These finite tests do not certify the critical spectral inputs or a uniform infinite-volume theorem.

Only Ising 3.3.1 files are published. Other units remain read-only equal-status sources. The ordinary Git transport attempt failed DNS; publication, when successful, uses the current remote parent and a non-forced expected-head update. A full checkout was not obtained. The full consistency checker and central generated-view regeneration are not claimed, and no fallback inventory or modified verification rule is used.
