# Independent review of the fixed-fraction scale theorem

Ising 3.3.9, 2026-10-09, Asia/Shanghai. Reviewer: `zero_mechanism`. The full draft [magnetic-scale.md](../work/magnetic-scale.md) was read after an independent derivation of its gain-counting argument and the real-interval extension. The reviewed final file, after the opening-domain clarification below, has SHA-256 `9bae62b5c869115732bcb8f5a3746b87d127b05913b95d12783b03a1cf0fa818`. The earlier independent derivation and source comparison are retained in [the handoff](zero-mechanism.md#follow-up-fixed-fraction-radius-on-many-scales).

**Verdict:** the theorem, proof, constants, and conditional transfer pass. The only requested opening-domain clarification has been applied with the author's authorization: a compact nonnegative probe away from the origin may have no sampled lattice point at some coarse N. Consequently the opening now explicitly defines normalized quantities only when `V_N>0`, in particular for every sufficiently large N by the positive plateau. The theorem already concerns this tail, so its conclusion does not change. This reviewer made only that textual correction; no proof, constant, or mathematical formula was altered.

## Constant and count

The source comparison is uniform on the real tail:

\[
r_R(N)=C_R(N)/V_N\le A_f\chi_R/\chi_N,
\qquad A_f\ge1.
\]

The prescribed gain is `2A_f`, with logarithm `L_f=log(2A_f)>0`. The all-ratio sliding estimate has one fixed constant `C_IR>=1`. At the integer mesh `N_j=2^(mj)`, it gives

\[
0\le d_j=\log(\chi_{N_j}/\chi_{N_{j-1}})
\le U_m=2m\log2+\log C_{\rm IR}.
\]

The constant lower susceptibility bound, valid for the actual critical free state, gives

\[
\sum_{j=1}^n d_j\ge a_mn+O(1),\qquad a_m=\tfrac43m\log2.
\]

Choose `a_m>L_f` strictly. If good means `d_j>=L_f`, then the complement has `d_j<L_f`, so replacing that inequality by `<=L_f` is legitimate. The bound

\[
g_nU_m+(n-g_n)L_f\ge a_mn+O(1)
\]

therefore gives exactly

\[
\liminf g_n/n\ge\delta_m
=\frac{a_m-L_f}{U_m-L_f}>0.
\]

Both numerator and denominator have the correct sign. Equality at the good threshold is harmless. Finite initial exclusions, including those needed for nonzero source and the source-comparison cutoff, do not alter this density. The lower-bound constant c only enters `O(1)`, not the limiting density.

The expression `delta_m` tends to `2/3` from below as m grows. Thus any requested `0<eta<2/3` is available. No assertion at `eta=2/3` for a finite m is made. The strict refinement `chi_N/N^(4/3)->infinity` contributes a divergent additive term to `log chi_N` but need not contribute a positive fraction of `log N`; it does not automatically improve this endpoint.

The main response theorem was updated to the rational constant `1/8`. This is correct independently of the earlier `1/9` cutoff: at `s=1/sqrt(3)` and `r<=1/2`,

\[
\frac{s}{1+s^2}-rs\ge\frac1{4\sqrt3},
\qquad 6H(r)^2\ge\frac18.
\]

Thus the first inequality of the scale theorem's (4) follows from `C_R<=V_N/2`; its second follows from `V_N>=c_fN^3chi_N` and `W_N<=C_fN^3`. No unknown normalization constant is set to one.

## Real scale and floor

At a good j, the count proves `chi_Nj/chi_N(j-1)>=2A_f`. For `q=2^m`, the choice `lambda=q^(-2)` and interval `N in [N_j,N_(j+1))` give

\[
\lfloor\lambda N\rfloor\le N_{j-1},\qquad
\chi_N\ge\chi_{N_j}.
\]

Because `N_(j-1)` is an integer, the floor presents no additional factor. The source comparison then implies the claimed half-variance slope bound for each real N in the interval. The source `f(x/N)` itself need not be monotone in N; monotonicity is used only for the original covariance sum chi. This distinction is essential for a general nonnegative compact smooth probe.

The union of these intervals is measurable, with each interval having logarithmic length `log q`. At a geometric cutoff, omitting or adding one interval changes the count by at most one. At an arbitrary real cutoff T, the last incomplete interval changes logarithmic measure by at most `log q`. Dividing by `log T` proves the claimed lower logarithmic density. The shift from `g_n` to `g_(n-1)` at a particular endpoint is asymptotically negligible.

This argument proves a set of many real scales without interpolation of field laws. It gives no eventual all-scale bound and no upper bound on logarithmic gap length. The sentence about possible long gaps is understood as a limitation of density information, not as a theorem that the actual Ising good set necessarily has such gaps.

## Source and prior scope

The primary passage [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) was reopened. Its equation (5.24) is explicitly an all-ratio inequality for nearest-neighbor models in dimensions d>2 and beta<=beta_c, with its factor `C/beta`. At fixed beta_c this gives the constant used here. The three-dimensional applicability is valid; the paper's four-dimensional main conclusion is not imported.

The complete local peer proofs of `chi_N>=c N^(4/3)` and its strict refinement were read. Their primary reflected lower bound was reopened in [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3](https://arxiv.org/html/2404.05700v2), equation (1.13). The susceptibility sums in this argument are from the infinite critical covariance, not finite free-box susceptibilities. The separate `Q_R` in the magnetic slope remains a valid finite-box upper-comparison coefficient.

The prior-method qualification is appropriate. [Aizenman–Duminil-Copin, Section 5.6, Theorem 5.12](https://arxiv.org/html/1912.07973v4#S5.SS6) already obtains abundant regular scales from susceptibility growth. Its proof's (5.52)–(5.53) and property P4 were read directly. The root note correctly describes the present count as a source-dependent prescribed-gain specialization of that framework. No new general regular-scale principle or literature priority is claimed.

Repository searches were limited to the downloaded snapshot and three connector queries, as recorded in the handoff; their failure to locate the precise magnetic formulation is not treated as exhaustive duplicate detection. All critical quantitative inputs retain their existing provenance.

## Boundary scale and conditional transfer

The power-counting diagnostic is exact under its explicitly hypothetical assumptions. If

\[
\chi_N\asymp N^{3-2\Delta},\qquad b_R\asymp R^{-\Delta},
\]

then `R_N~sqrt(chi_N)` is of order `N^(3/2-Delta)` and

\[
\frac{N^3b_{R_N}^2}{\chi_N}
\asymp N^{2\Delta^2-\Delta}.
\]

The exponent is positive for `Delta>1/2`. The same ratio at `R=lambda N` is of order `lambda^(-2Delta)`, independent of N. Thus the note correctly identifies the adaptive-radius uniform boundary bound as stronger than these expected matching powers permit, and the fixed-fraction version as scale-matched. It does not assert either power law for the original model.

If the boundary estimate (17) holds on an unbounded subset of the good set, (4) gives a uniform strictly positive normalized fourth defect on that subset. Uniform sub-Gaussian exponential moments for the variance-one positive source provide tightness and uniform integrability of its fourth moment. Every scalar subsequential limit obtained along that subset therefore has variance one and strictly negative fourth cumulant, hence is non-Gaussian. This passage uses the actual positive-source Lee–Yang/GHS envelope, not a finite-volume surrogate.

For a separately established full field and moment limit, the same argument requires the limiting variance of this probe to be positive. The note states that condition. Multiplying by the field's deterministic normalization leaves `-kappa_4/V^2` unchanged, and moment convergence then transfers the lower bound from any unbounded good subsequence to the common limit. Without such a field limit, the note claims only a scalar subsequential result, which is the justified scope.

The outstanding boundary comparison remains visible. Neither critical continuity nor the positive logarithmic density theorem proves it. The scale theorem therefore supplies independent susceptibility-scale control and a better-matched conditional input; it does not solve non-Gaussianity, pure-power amplitude, full-sequence convergence, or Möbius covariance.
