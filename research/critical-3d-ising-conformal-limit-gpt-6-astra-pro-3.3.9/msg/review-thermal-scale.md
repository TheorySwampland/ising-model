# Independent review: the genuine thermal scale window

Unit Ising 3.3.9, batch 05. Reviewer: root, not the author of the thermal derivation. Object: the complete `work/thermal-scale.md`, final SHA-256 `192712da8707ab577a0678b07de2483dfd115b14bc0348a69c87216efd6e9c8a`, Git blob `34210a4a7908e7e5dfad04798e509d73ba1dbd36`. **PASS for TS1--TS33 with the stated conditional/transfer scope.** The initial full read was at SHA-256 `c11a5782fd3d3aa96c0acfd2d437419106b3ae5a68ade31443ca25c2d34e71b7`; the only ensuing thermal-manuscript change removed a stray comma in the two squared norms in TS17. The proof was not changed.

## The finite physical-temperature derivative

The parameter in this manuscript changes every actual nearest-neighbor edge coefficient from `beta_c` to `beta`. The magnetic coefficient `h w_x` is held fixed. It is distinct from a rank-one source-square tilt.

The reviewer independently expanded the product-cumulant identities TS7 and TS8. At zero field, the variance derivative is `2 F_u F_v + kappa_4(M,M,sigma_u,sigma_v)`. GKS and the ordinary four-spin sign put it between zero and `2 F_u F_v`. At nonnegative source field, the magnetization derivative is the third cumulant plus `m_u C_Mv + m_v C_Mu`. GHS bounds the third cumulant above by zero, and bounds `C_Mu<=F_u`, `m_u<=h F_u` along the same field ray. GKS supplies the lower derivative sign and monotonicity of each zero-field `F_u` along the edge interpolation. This proves all three inequalities TS6, including their factor two and the once-counted unordered-edge convention.

The resulting real magnetic estimates concern the actual tilted Ising laws at every `t>=0`. No fixed-edge FK approximation, separately normalized temperature-monotonicity assertion, general Loewner inequality, or higher-Ursell monotonicity is used.

## The linear radius cost

For a compact source, the inner convolution is bounded by a fixed-ratio susceptibility sum. Outside a fixed multiple of `N`, source separation is at least half the distance and at least `6 ceil(N)`, so the inherited pointwise critical estimate gives `F_N(u)<=C_f N chi_n/|u|`. The shell count then gives `sum_(Lambda_R) F_N(u)^2<=C_f N^2 R chi_n^2`. There is one power of `R`, not two; the crossover near `|u|=N` costs only `O(N^3 chi_n^2)`.

On the degree-six graph, `2 sum_edges F_u F_v <= 6 sum_vertices F_u^2`. Dividing by the original lower variance `c_f N^3 chi_n` yields the genuine thermal cost `C_f (beta_c-beta) chi_n R/N`. Adding the already proved critical free-boundary loss yields TS3. The constants in this step are independent of the outer radius.

For every fixed `N,beta`, the infinite subcritical free variance is above the variance in any admissible finite box. Consequently one optimizes the finite bound before attempting any infinite-temperature derivative. The rounded choice `R=ceil(N/sqrt(s_N))` is admissible for sufficiently small `s_N`, with `s_N R/N<=2 sqrt(s_N)`; the remaining range is absorbed by the trivial relative-variance bound. This checks TS4 and all-real-scale quantifiers.

## A single coupling of the field

The envelope proof TS19 was checked in all three far regions and in the near region. The decay `rho(x/N)<=C(1+|x|/N)^(-4)` gives a summable source; the far contribution has summand `C chi_n N^2 |x-u|^(-5)`. Its shell sum is of order `chi_n (N/|u|)^2`, below the required `N/|u|` tail. The resulting square sum has the same `N^2 R chi_n^2` cost uniformly in the envelope cutoff.

In the simultaneous coloring, a maximal-envelope small cluster provides the large cluster's sign. For signed/complex cluster masses `b_i`, with `|b_i|<=a_i`, the conditional second moment of the difference is bounded by

\[
(A-a_k)^2+\sum_{i\ne k}a_i^2\le A^2-\sum_i a_i^2.
\]

The last inequality is equivalent to `sum_(i!=k) a_i^2<=a_k sum_(i!=k) a_i`, which follows from maximality. The choice is made once from the envelope, independently of the Fourier frequency or test function. Thus the construction controls all Schwartz probes simultaneously. This is a coupling estimate, not an inference of matrix order from entrywise covariance order.

For the weaker law at `beta` on the full outer graph, its envelope variance is at least the variance at `beta` in the inner free cube. For the weaker law supported only on that cube, it equals that comparator. Hence TS21 applies to both. The inner Fourier bound is integrable against `(1+|xi|^2)^(-q)` exactly for `q>3/2`. Each outer dyadic shell has normalized envelope `L^2` norm `O(2^(-3j/2))`; Minkowski pays the tail, whose squared cost is `O((N/R)^3)` and is below the retained `N/R` budget.

The outer-volume passage first fixes `N,beta,R`. Coupled spin measures have subsequential product-space limits with the specified free marginals. At fixed `N`, the deterministic weighted tail `Gamma_N^(-1) sum_(outside H) rho(x/N)` tends to zero, so the map to weighted `H^(-q)` is continuous. This passes the bound without postulating an infinite FK coloring rule. The coupling may depend on `N,beta,R`; it need not be one coupling for all temperatures or meshes. That is sufficient for the stated Wasserstein comparison and convergence transfers.

## Mixed moments, true tilts, and sharper scalar response

For arbitrary real Schwartz probes, absolute source weights are used before positive-source Wick moment domination. Cauchy--Schwarz and a telescoping product then give the `s_N^(1/4)` mixed-moment rate. The exponential interpolation and the uniform marginal exponential bounds give the joint entire comparison. Cauchy's formula supplies fixed derivatives. At a fixed real localized tilt the normalizer is at least one, so division preserves the rate for actual tilted response moments. This checks TS23--TS25, including signed sources and common original normalization.

The reviewer also read and independently reconstructed the complete companion `complement-response.md` proof of CR23--CR28, which supplies TS27. Its call-function integral has total mass `d/2`; the chosen Gaussian-tail cutoff gives the stated constant two. The own-variance correction in TS28 uses `1-q_0^j<=j d` and the positive-source even-moment estimate, with coefficient `d |z|^2 exp(|z|^2/2)/2`. Combining the two gives the disk constant `5/2` in TS29. The zero-loss and pure-imaginary cases are correct.

The modulus `d exp(T sqrt(2 log(2/d)))` is not monotone over all of `(0,1]`. The asymptotic statement in TS29--TS32 uses its valid `O_(T,epsilon)(d^(1-epsilon))` envelope; it does not make an unrestricted substitution of an upper bound for `d` inside a nonmonotone function. TS32 follows from Cauchy's formula on the radius-one circle and `L>=1`, `L'/L<=t` at the actual real field. Higher fixed logarithmic derivatives are finite rational expressions with denominators bounded below by one.

Finally, TS33 combines a *hypothesized* finite normalized zero with the already proved fourth-moment transfer. Its source, temperature and radius are required to be the same ones in the thermal budget. No zero-coupling order or finite nonlinear amplitude is asserted by that formula.

## Remaining target and verification boundary

This is a genuine sufficient near-critical thermal window, and its whole-field statement serves the signed-Schwartz part of the full problem. It does not identify the optimal thermal exponent, compare `N` with a subcritical correlation length, prove existence of a critical limit, establish its pure-power normalization or produce a positive fourth amplitude. The peer source-square and dominant-source notes were read with those scope differences made explicit.

This review is analytic. The inherited critical spatial inequalities retain their earlier complete source audits; no unnecessary rerun of those audits or numerical tests was performed. The current review checks the new finite derivative, convolution, common coupling, limit order and response transfers.
