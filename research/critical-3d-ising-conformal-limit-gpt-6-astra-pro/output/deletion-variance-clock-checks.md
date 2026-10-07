# Independent exact audit: actual random-current deletion clock

Status: **PASS**. This is finite computational evidence, not a proof of the all-size theorem.

Peer baseline inspected at `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`. Script SHA-256: `5b51b52d8141bf9c909c486fbcba805edb17fad29abec52d615aaa64a1f9ffb8`.

## Independent construction

The checker imports no repository checker. It constructs each genuine induced Gibbs model by enumerating its spins with Boltzmann weight `product r_e^(sigma_u sigma_v)`, where `r_e=exp(K_e)` is a positive rational at least one. The second, fourth and sixth moments, covariance entries, and a mixed four-source cumulant are computed directly from those spin probabilities.

A separate current enumeration sums every integer multiplicity exactly into zero, positive-even and odd classes with weights `1`, `(r+1/r)/2-1`, `(r-1/r)/2`. No current cutoff is present. Ordered endpoints use the defining `w_u w_v G_uv/V` law; independent source and vacuum currents are normalized by their separately enumerated current partitions. The deleted set is the complete positive-support union component containing the marked first endpoint. Repeated endpoints keep their marked isolated root. The subsequent graph retains the original induced couplings and restricted weights.

The B2 and B4 activities are independently enumerated on each intrinsic induced set through connected unions. They are not defined from V, D, a moment identity, or the sampled kernel. The factorization and exchange formulas are then compared with the native kernel and independently computed spin moments.

## Scope and principal checks

Seven fixtures on 1–4 vertices cover a singleton, an edge, an unequal chain, a triangle, a four-cycle, a disconnected graph, and a complete four-vertex graph. All 70 induced states are checked. Deletion and observing weights differ, with zeros in both, and the disconnected fixture retains an observing source after deletion-source extinction.

For every native one-step transition the audit checks the exact drift `E Delta = D/(2V)`, exact sixth balance `T = 12 V E Delta^2 + 2 V (D-E D_next)`, nonnegative supermartingale contraction, the sixth squared-loss bound, and the Lee–Yang scalar bound. It also compares all even-boundary spin/current correlations and the mixed nonnegative four-source B2/B4 exchange.

### Main result under audit: the complete deletion lifetime

The main clock audit has no stopping cutoff. At every enumerated history it separately accumulates the actual squared jumps, the predictable conditional variances, and the squared predictable drifts. Exact expectations satisfy `E clock_m = E ell_m`, `E mart_m^2 = E bracket_m`, and `E real_QV_m = E bracket_m + E drift_QV_m`.

The local comparison `E Delta_j^2 <= [5/(3 sqrt(3))] sqrt(D_j) E Delta_j` is checked independently against native transitions. The conditional-expectation identity after weighting by sqrt(D_j) is checked by grouping each distinct D_j and comparing its exact rational coefficient on the conditional and realized sides. For `H=max_(j<=m) D_j`, the entire weighted layer-cake tail bound `E[ell_m 1_(sqrt(H)>t)] <= min(E ell_m,D_0/t^2)` is certified at every support jump of the finite H distribution; between jumps the tail is constant and the reciprocal bound is decreasing.

This gives the stronger direct, unstopped estimate `E real_QV_m <= 2 c0 sqrt(delta E ell_m) <= 2 c0 sqrt(delta B_m)`, with `c0=5 sqrt(2)/(3 sqrt(3))` and `B_m=min(1,2m delta)`. The same bound holds for the bracket expectation and martingale second moment. Each concrete consequence is compared by exact rational squaring, e.g. `27 (E real_QV_m)^2 <= 200 delta E ell_m`. Native whole-history error and actual jump probabilities are checked against their exact Doob/Markov bounds and `P <= min(1,2 c0 sqrt(delta B_m)/epsilon^2)`.

Every path is followed to the deterministic bound given by the number of positive source coordinates. The source is then extinct. The main complete-lifetime jump criterion is `delta >= (27/200) epsilon^4 p^2`. The audit also checks the predictable drift maximum bound `P(max a_j >= epsilon)<=delta/epsilon^2`. It computes the exact supremum of the inverse-clock error over all real `0<=t<=1`, including left endpoint limits and extinction before the clock reaches t. The deterministic comparison `sup_t |ell_(rho(t))-t| <= max_j |mart_j| + max_j a_j` and its event inclusion are checked path by path.

### Alternative regression: an upper fourth-defect stop

The earlier upper-stop route is preserved as a separate regression. For `tau_M = first j with D_j > M D_0`, the checker tests the sharper intermediate stopped budget `E real_QV_stop <= c0 sqrt(M delta) E ell_stop`, all optional mean/bracket identities, the tail `P(tau_M<=m)<=1/M`, the unoptimized tail decomposition, and the optimized cubic bound `P <= min(1,[25 delta B_m^2/(2 epsilon^4)]^(1/3))`. The cubic jump criterion is superseded here by the stronger direct square-root tail and quadratic probability criterion.

### Secondary regression: a lower variance cutoff

For every enumerated history at horizons 0 through n+1, and each v in {1/4,2/3,9/10} and M in {1,3/2,3}, define sigma as the first j with `V_j < v V_0` or `D_j > M D_0`. The stopped clock is `L_k = 1-V_(k wedge sigma)/V_0 - sum_(j<k wedge sigma) D_j/(2 V_0 V_j)`. The step crossing the lower variance threshold is included. The exact predictable bracket sums the native conditional variance of Delta divided by `V_0^2`.

The audit checks `E L_k=0`, `E L_k^2=E bracket_k`, the intermediate bracket estimate using the expected stopped sum of D_j, and `E L_k^2 <= [5 sqrt(2)/(3 sqrt(3))] sqrt(M)/v * k delta^(3/2)`. Square-root comparisons are squared only after nonnegativity is established. It also checks actual maximal-event probabilities against the Doob L2 bound, and optional mean/bracket identities at adapted clock hitting times. These are finite exact path probabilities, not Monte Carlo estimates.

The peer relative-D magnetic comparison, optional L1, downside and maximal-event bounds are retained as prerequisite regressions. They are already peer results, not claimed as new findings here. The heavy-source independent-spin example is evaluated separately by exact two-type current deletion and an independent product survival formula.

## Negative controls

An odd-support-only deletion kernel differs from the native full-support kernel on the edge fixture, so positive even currents are observably active in this audit. Deliberately omitting the step that crosses the variance threshold makes the supposed centered clock have strictly positive mean; the report records an exact witness for each fixture.

## Counts

| Check category | Exact comparisons |
|---|---:|
| B2/B4 exchange | 174 |
| D stopping tail | 96 |
| D-stopped bracket identity | 96 |
| D-stopped clock mean | 96 |
| D-stopped mean loss budget | 96 |
| D-stopped optional supermartingale | 96 |
| D-stopped real quadratic variation | 96 |
| Lee-Yang sixth bound | 70 |
| annealed supermartingale | 210 |
| bracket mass intermediate bound | 981 |
| clock Doob maximal concentration | 945 |
| clock optional bracket | 945 |
| clock optional mean | 945 |
| conditional bracket bound | 58 |
| conditional drift | 58 |
| conditional variance nonnegative | 58 |
| crossing last step included | 4635 |
| extinction absorption | 12 |
| full maximum Ville tail nodes | 24 |
| heavy source current DP | 6 |
| heavy source exact delta | 6 |
| heavy source half-defect tail | 6 |
| heavy source magnetic coefficient | 6 |
| induced variance monotonicity | 309 |
| intrinsic B2 identity | 70 |
| intrinsic B4 identity | 210 |
| inverse clock event inclusion | 28 |
| inverse clock uniform deterministic bound | 136 |
| lifecycle bracket identity | 24 |
| lifecycle clock L2 budget | 96 |
| lifecycle clock coarse L2 budget | 96 |
| lifecycle clock mean | 24 |
| lifecycle error exact tail decomposition | 384 |
| lifecycle error optimized cubic bound | 96 |
| lifecycle error unoptimized tail bound | 384 |
| lifecycle jump exact tail decomposition | 384 |
| lifecycle jump non-Gaussianity criterion | 28 |
| lifecycle jump optimized cubic bound | 96 |
| lifecycle jump unoptimized tail bound | 384 |
| lifecycle mean loss budget | 24 |
| lifecycle predictable maximum tail | 96 |
| lifecycle square-loss budget | 96 |
| native kernel normalization | 70 |
| native kernel positivity | 70 |
| native versus intrinsic Q | 232 |
| negative control odd-support kernel | 1 |
| negative control omitted crossing | 7 |
| nonnegative actual jump | 926 |
| nonnegative cumulants | 70 |
| path probability | 35 |
| peer magnetic comparison | 290 |
| peer mean loss budget | 35 |
| peer optional relative L1 | 315 |
| peer optional supermartingale | 315 |
| peer relative downside | 140 |
| peer relative maximal probability | 105 |
| predictable bracket identity | 981 |
| predictable drift square bound | 926 |
| radical-grouped conditional sum identity | 24 |
| real and predictable quadratic variation | 24 |
| sixth exact balance | 58 |
| sixth squared-loss bound | 58 |
| source-count lifetime bound | 136 |
| spin-current correlations | 158 |
| spin-current partition | 70 |
| squared-loss versus drift | 58 |
| stopped clock L2 bound | 981 |
| stopped clock mean | 981 |
| stopped source mass | 981 |
| stronger lifecycle jump criterion | 28 |
| unstopped clock coarse L2 budget | 24 |
| unstopped clock weighted L2 budget | 24 |
| unstopped error exact tail bound | 96 |
| unstopped error square-root tail bound | 96 |
| unstopped jump exact tail bound | 96 |
| unstopped jump square-root tail bound | 96 |
| unstopped square-loss weighted budget | 24 |
| weighted layer-cake tail nodes | 24 |

## Complete-lifetime clock samples

| Fixture | Lifetime bound | Histories | Expected bracket | Expected actual squared jumps |
|---|---:|---:|---:|---:|
| one marked spin | 1 | 1 | 0 | 1 |
| one unequal weighted edge | 2 | 3 | 0.035541643419 | 0.803036841034 |
| unequal chain, zero deletion coordinate | 2 | 7 | 0.0528520025819 | 0.703574054217 |
| unequal triangle | 3 | 13 | 0.0291106400845 | 0.862043798471 |
| unequal four-cycle | 3 | 34 | 0.0564412378284 | 0.694618136654 |
| disconnected, observing source survives extinction | 2 | 3 | 0.0304740860044 | 0.832543816765 |
| unequal complete four-vertex graph | 4 | 75 | 0.0491409945903 | 0.587509387042 |

These displayed decimals are only for readability; the checker compares exact fractions. Complete-lifetime expected loss and expected clock are both exactly one in these samples.

## Secondary cutoff clock samples

| Fixture | Horizon | Histories | Expected bracket (decimal display only) |
|---|---:|---:|---:|
| one marked spin | 1 | 1 | 0 |
| one unequal weighted edge | 2 | 3 | 0.035541643419 |
| unequal chain, zero deletion coordinate | 3 | 7 | 0.0528520025819 |
| unequal triangle | 3 | 13 | 0.0284481554953 |
| unequal four-cycle | 4 | 34 | 0.0553347987518 |
| disconnected, observing source survives extinction | 4 | 3 | 0.0304740860044 |
| unequal complete four-vertex graph | 4 | 75 | 0.0430087025801 |

The JSON companion preserves all displayed quantities as exact fractions, including every nonextinct native kernel and its conditional drift/variance.

## Heavy-source calibration already available in the peer route

There is one spin of weight k and k^3 unit-weight spins, all independent. Exactly `delta=1/[k(k+1)]` and `a=(6/5)(k-1+1/k)`. At m=k, the probability that the heavy spin is deleted equals one minus `product_(j=0)^(k-1) (k^3-j)/(k^3+k^2-j)`. It is also exactly the probability that the relative D deficit reaches 1/2 in this range.

| k | m | m delta | Heavy deletion probability |
|---:|---:|---:|---:|
| 2 | 2 | 1/3 | 0.575757576 |
| 3 | 3 | 1/4 | 0.590336134 |
| 5 | 5 | 1/6 | 0.603564464 |
| 8 | 8 | 1/9 | 0.612638651 |
| 16 | 16 | 1/17 | 0.621569002 |
| 32 | 32 | 1/33 | 0.626617552 |

For m=floor(c k), each conditional heavy-deletion hazard is `k^2/(k^3+k^2-j)=k^(-1)(1+O(k^(-1)))`, uniformly up to m. The product therefore tends to exp(-c), while `m delta` tends to zero and `m sqrt(delta)` tends to c. This explains the sharp relative-D horizon; it is a direct independent-spin argument, not an extrapolation of the numerical rows.

## Limits

Finite checks cannot prove all-size switching, Lee–Yang, supermartingale optional sampling, Doob's inequality, the asymptotic macrotime theorem, or any critical three-dimensional lower bound. The optimized universal bound is often capped at one for these small fixtures; the exact bracket identities, conditional bounds, pathwise inverse-clock comparison and uncoarsened tail decompositions carry the meaningful normalization and indexing checks. The selected fixtures exhibit no upward D transition, so their maximum-D distributions have a single support point. The layer-cake nodes are exact but do not exercise a rare upward excursion; no deterministic-domain monotonicity claim follows. The checker deliberately tests concrete finite consequences and catches parity, marking, induced-coupling, and stopping-index errors. It does not invoke CJN arXiv:2207.12247v2 Theorem 1(7) or auxiliary equation (43). No existing checker or repository file is imported or modified.
