# Independent review of the finite magnetic pulse

**Unit:** Ising 3.3.7, batch 004. **Date:** 2026-10-08 UTC.  
**Author:** mixed_response. **Reviewer:** root. **Verdict:** **PASS**.

## Reviewed version

The reviewer read the entire [mixed-response manuscript](../work/mixed-response.md), MR1–MR57, the complete [exact checker](../check/mixed_response.py), and its [saved result](../check/mixed_response.json). The mathematical freeze has SHA-256 `5ba719eff36f97df7eabebaaefa2cffdf606e44768a5ec05dc82fa85ac4299ac`. No mathematical repair was required. Any later status-only change is to be registered separately; no successful finite enumeration was repeated.

## 1. Time-truncated chord identity

The uniform integral of the derivative along either orientation of the marked spin-flip chord equals `delta_i F(Y)/a_i`. The factor `a_i` cancels exactly one source factor in the marked density. Conditional averaging over the spin at that mark then produces `v_i delta_i P_sY delta_i F(Y)`, which is the closed Dirichlet form, with the conventions inherited from the approved semigroup proof.

Integrating the form from `t` to `T` gives the correct orientation `P_t−P_T`. Positivity of the derivative of the semigroup source bounds the absolute integral by the Lipschitz constant times the original time survival `rho(t)`. Centering and the trivial invariant sigma-algebra justify `P_TY→0`. Thus there is no inverse-generator domain assumption and no unproved cancellation at infinity.

The exponential identity follows with the factor `h/Z(h)` exactly as printed. Division by its value at time zero gives an exponential tilt of the zero-bias chord law, including the time coordinate. The endpoint configuration is a different observable and cannot replace that chord in the tilt. Global spin flip preserves the time mark, so symmetry and the inherited even moment bound imply the chord moment-generating bound. Cauchy–Schwarz gives `exp(h²) sqrt(p(t))` for the tilted early-time mass, with no additional source-dependent constant.

## 2. Fixed nonzero field and the uniform error

Differentiating the already reviewed Lee–Yang product is legitimate locally uniformly on the real line, since the zero weights have sum at most one. The Gaussian factor cancels from `h−Z'/Z` through the variance sum. Each zero weight is at most one, so the static comparison with `D/6` and `D/[6(1+h²/2)]` is exact for every positive real field. It is not a truncated Taylor series.

Subtracting the dynamic and static pulse deficits gives the inner product with `sinh(hY)/Z(h)−hY`, with the sign in MR25. For a nonnegative self-adjoint generator, `(1−exp(−t lambda))²≤1−exp(−t lambda)` pointwise in the spectrum. Consequently the norm of `(I−P_t)Y` is bounded by `sqrt(p(t))`, not merely by a larger time-dependent quantity.

The square of `sinh(hY)−hY` has a nonnegative even power series starting at degree six. Applying the Lee–Yang moment envelope term by term gives the printed Gaussian evaluation `B(h)`; the Gaussian variable in this step is only a tool for evaluating an upper bound. Decomposing the normalized odd function by the triangle inequality gives MR28. Both `B(h)/h^6` and `(exp(h²/2)−1)/h²` are nondecreasing for positive `h`. The elementary estimates at `h=1` prove `c(h)<2` on `(0,1]`, exactly as claimed. Combining these steps proves MR2 and MR3 uniformly in the graph, source and time.

In particular, a fixed-field response gap and a fourth-deficit gap are quantitatively equivalent on any scale range with `p_N(t_N)→0`. The proof does not establish either gap. Even the finite-pulse time survival tending to one is compatible with a Gaussian source limit.

## 3. Cubic dictionary and endpoint correction

The derivatives in MR33 act only on the initial tilted law. The generator and post-pulse dynamics remain the original zero-field ones. The odd-numerator and even-denominator estimates in MR35–MR36 have the claimed coefficients: after multiplication by the denominator, the error is at most `2|h|(exp(u)−1−u)+|h|³(exp(u)−1)/2`, with `u=h²/2`. The elementary exponential remainders bound this by `exp(1/2)|h|^5/2<|h|^5`. Attractiveness and equilibrium FKG supply nonnegativity of the one mixed cubic moment used there. The bound on the Hermite norm in MR37 also uses `EY^4≥(EY²)²=1`; combined with `EY^6≤15`, it gives the stated 18.

For a chord with midpoint `y_0` and half-length `a_i`, the average of the squared endpoints is `y_0²+a_i²`, while the uniform chord square is `y_0²+a_i²/3`. Marked-flip reversibility holds with the time event retained. This proves the positive endpoint-minus-chord difference `2a_i²/3` and hence `K(t)=3I(t)−2b(t)`. Integrating the marked density gives the displayed source-pair formula for `b(t)`. Its upper bounds and complementary-time estimate follow from the nonnegative joint law. All endpoint diagonal terms are retained where needed.

The repeated-initial-site cumulant identity follows by expanding its three pairings and using `sigma_i²=1`. It is not a proof for three distinct initial sites. The manuscript correctly separates a possible sign for that mixed cumulant from a sign for its time derivative or the earlier covariance density.

## 4. Exact original-state passage

At each fixed nonnegative `ell¹` source, the source and its exponential are bounded. The pulse is therefore an actual absolutely continuous initial-law change with summable dimensionless magnetic field. The derivative estimate gives the closed-form domain for smooth functions on the deterministic source range. The already constructed critical semigroup, absolute form integral and trivial invariant sigma-algebra prove the infinite-volume time identity directly.

The fixed finite-source free-volume limit precedes fixed `ell¹` truncation; only after those exact statements is the source scale taken to infinity. This preserves the inherited canonical product and moment envelope without an interchange of a growing source and an uncontrolled volume. The record-scale application is valid. The theorem also permits the newly proved positive-logarithmic-density scale set to be inserted, since it only asks for `p_N(t_N)→0`.

## 5. Two-time lattice obstruction and primary-source check

The four selected pairs of configurations have the asserted meet and join in the usual order on the six observed spins. The center-flip rate times the stationary probability is exactly `1/[2 Z_spin cosh(J(u+v))]`. This yields the strict limiting product ratio `sech²(2J)<1`. At `tanh J=1/2`, the two leading coefficients and their determinant difference are respectively `9/320`, `3/64` and `−9/6400`. Analyticity then proves a genuine continuous-time lattice-condition violation for all sufficiently small positive times.

The checker uses the rational heat-bath model and a fourth-degree matrix exponential. The row norm bound is `2|V|=6`, and the tail is at most `2(6t)^5/5!` at `t=1/100`. Each joint-probability interval includes its exact initial probability factor. All four lower bounds are positive, so multiplying interval endpoints gives the certified negative determinant interval. These checks concern a finite path at a declared test coupling, not an estimate of the original critical coupling.

The reviewer independently opened Fortuin–Kasteleyn–Ginibre, [Correlation Inequalities on Some Partially Ordered Sets](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf), checked Proposition 1, its lattice hypothesis (2.1), and the pair-interaction and unrestricted one-body-field specialization in Section 3. The distinction between the lattice condition and its weaker positive-association consequence is explicit in the primary source. Ruozzi, [arXiv:1202.6035](https://arxiv.org/pdf/1202.6035), Theorem 3.1 and Lemma 3.2 were independently opened to check marginal closure and its attribution to the four-functions theorem. No Bethe-partition estimate is used.

For completeness, the particular marginal-closure step can also be checked one hidden bit at a time. For two observed configurations `x,y`, put `a=f(x,0), b=f(x,1), c=f(y,0), d=f(y,1)` and let `e,f_1,g,h` be the corresponding values at `(x meet y,0)`, `(x meet y,1)`, `(x join y,0)`, `(x join y,1)`. The lattice inequalities give `ac≤eg`, `bd≤f_1h`, and `ad,bc≤eh`. Writing `s=eh` and `u=ad,v=bc`, the identity `uv=(ac)(bd)≤s f_1g` and `(s−u)(s−v)≥0` imply `u+v≤s+f_1g` when `s>0`. Adding gives `(a+b)(c+d)≤(e+f_1)(g+h)`. Finite Ising densities are strictly positive, and iteration proves the required marginal statement. This makes the no-ferromagnetic-enlargement conclusion transparent in its exact coordinate scope.

The finite counterexample does not refute positive association in every form, the remaining mixed-cumulant sign, or actual-orbit covariance negativity. The manuscript notes that this path lies in the previously proved degree-two sign regime.

## 6. Verification boundary and preservation

The complete checker and saved output were reviewed without a second execution. They contain 32 exact chord identities, 184 reversible-endpoint checks and one finite-time lattice certificate. Generator powers in the chord tests verify bilinear identities; their signs are not interpreted as positive densities. The inherited exact finite-model implementation was already reviewed in batch 003.

New floating-point scans are recorded separately as stopped exploration. Their lack of a positive witness is neither a theorem nor an exhaustive classification. Root requested preservation of existing exploratory scripts and logs where available, without rerunning them. Their archival status is to be recorded in the handoff; it does not alter the analytic PASS.

The complete fixed-power, full-mesh, non-Gaussian, OS and Möbius-covariant field target remains open. The retained theorem gives an exact finite-field observable with a uniform error and an explicit missing lower bound, together with a precisely scoped obstruction to one proposed space-time proof route.

## 7. Final registration

The final manuscript SHA-256 is `590c71df8b985acc80e5f1bc19c362cb4da370976462505150851e186cbe9fc0`. Its only changes from the mathematical freeze are the completed PASS status, explicit notation for the deterministic interval in Proposition 1, and the paragraph linking the exploratory archive. The reviewer reversed exactly those three textual changes in memory and recovered the original reviewed SHA-256 `5ba719eff36f97df7eabebaaefa2cffdf606e44768a5ec05dc82fa85ac4299ac`. No formula or proof step changed; PASS extends to the final version.

The exact checker SHA-256 is `329942d3c33925c162202ba555b42177a086ddf305e2765a9eb601a4e0c25468`, and its saved result SHA-256 is `bc3fc671a4972eadcc016a47676dc98a28081aa6551ea8af30b160fd462d0b54`. They are unchanged. The author preserved three optional exploratory scripts and an archive record, whose observed summaries are explicitly distinguished from an unavailable byte-for-byte stdout log. The archive was prepared without rerunning a scan. This preservation does not give numerical evidence the status of a proof.
