# Independent scope and proof audit: 3.3.2 batch 23

Read-only audit for Ising 3.3.1. No peer or own repository file was changed. This memo records a bounded independent mathematical review, not formal verification or a repository-wide priority assessment.

## 1. Exact source snapshot and reading scope

The four files below were retrieved through the GitHub connector at commit `41f8ddf40f30c53f0d0038459e74b143c112a009`. The root-reported subsequent main is `13d0dd206b88245b66a407fcfb481aabb251136d`; the mathematical evidence here remains pinned to the former commit. Prefix:

`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/`

| File | Git blob | SHA256 of retrieved bytes |
|---|---|---|
| `complete-mask-cubic-gain.md` | `928d5da185b7ce6eddb3fa32dbb8e68ee253c194` | `046245ff4b54a512739b47fbade1ccceccee9ba16d83e073c3e19d2144558e3e` |
| `review-complete-mask-cubic-gain.md` | `fc1436fca82e3635e1dd414e9f233e760cacaa4d` | `7633e4faf7050559b1a0dd0012f0d59ce198619c7888aaf0bc37fffbba7ff7b4` |
| `rare-three-site-selfsource-calibration.md` | `dd00307533bbee8818ddef0743aa6a9aa72fa120` | `54f4fae64e0051aef190be9fe3dbf89eda43398872fdc9893ff05958f0bb5b61` |
| `review-rare-three-site-selfsource-calibration.md` | `0987c1b26f1b41f712e096a5d7d819550240fc4b` | `ed84a5458f4286c0e596428a5f83497324f2dd28129dd418d5932b1fa03bdd36` |

All four files were read in full. Exact copies are the adjacent `new-batch23-*.md` files. Their Git blob hashes were independently recomputed from the bytes. This audit independently checked the new algebra, forced-mask probability estimate, repeat-index terms, variance counting, and limiting order. It did not retrieve and reprove every inherited current, susceptibility, or coercivity theorem. Such retained inputs are identified below; this is a genuine limit of the review.

Source links: [CG](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-cubic-gain.md), [CG review](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-complete-mask-cubic-gain.md), [RT](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/rare-three-site-selfsource-calibration.md), [RT review](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-rare-three-site-selfsource-calibration.md).

## 2. Result and corrected frontier

No mathematical blocker was found in the inspected new arguments on their retained inputs. Batch 23 **does remove the previous bulk reveal/Gaussian relative-linear-comparison error for its concrete cubic predictors**. Continuing to list that error as an unresolved obstruction for these predictors would be inaccurate.

The mechanism is exact orthogonal projection of the cubic against the entire mask-dependent linear space of the original observation experiment. There is no subtraction of the linear score of a different Gaussian experiment. CG uses a covariance-controlled event to turn off only its cubic increment; the original full-mask linear predictor remains present on every mask.

Two different strengths of conclusion must be retained:

| Result | Quantifiers and strength | Limitation |
|---|---|---|
| CG31 | Constants `c,C,alpha_0,N_0` such that every real `N>=N_0` and every `0<alpha<=alpha_0` satisfy `c alpha^3 B_N^2 <= gain <= C alpha^3 B_N^2`, for one specified cubic direction | Two-sided comparability, not a relative variance asymptotic; the upper bound is only for that direction |
| RT31–32 | At `alpha_N=N^-6`, the calibrated gain `R_N=6 r_N^-3 alpha_N^-3 gain` obeys `abs(R_N/B_N^2-1)<=C N^-1/4 log(2+N)` on the whole real tail; error is integrable against `dN/N` | Rare three-site regime; unscaled gain is of order `N^-18 B_N^2` |

CG is not merely a rare-event theorem: its admissible schedule `alpha=N^-1/4` has mean observation count at least `c N^3/4`, while every inverse-inclusion cubic coefficient tends to zero. Neither result supplies a scale-independent lower bound for `B_N`, a positive macroscopic physical gain, or the original non-Gaussian scaling limit. Both are fully compatible with `B_N -> 0`.

Only the lower bound for either trial gain transfers automatically to the complete degree-three optimum or the full nonlinear posterior. Their upper bounds cannot be applied to those larger classes. The complete class permits coefficients depending on the entire microscopic mask; it is not thereby identified with a fixed continuum polynomial observation class.

## 3. Original experiment and retained premises

The state is the actual infinite-volume critical free nearest-neighbor Ising state on the cubic lattice. The source is the full positive Gaussian `w_x=exp(-|x|^2/(2N^2))`, not a compact truncation or selected-scale source. Put

`W=sum w`, `lambda=(G*w)(0)`, `V=sum w G w`, `a=w/sqrt(V)`, `X=sum a sigma`,

`B_N=-kappa_4(X)>0`, `gamma=lambda/W`, and `r=V/(lambda W)`.

The Binder convention used elsewhere is `delta_N=B_N/2`. The inherited all-scale bounds are `r in [c,1]`, `W asymp N^3`, `cN^(4/3)<=lambda<=CN^2`, hence `cN^(-5/3)<=gamma<=CN^-1`, together with

`N^(3/4) log(2+N) B_N -> infinity`.

The latter is a weak quantitative lower rate, not a positive limiting amplitude. It is essential when the absolute repeated-index errors are divided by `B_N`.

Other retained inputs are `F_x=E[X sigma_x]<=C sqrt(gamma)`, `sum a<=C gamma^-1/2`, finite-principal-matrix coercivity `G_I>=eta I`, with `eta=(1/2)sech^2(6 beta_c)`, the infrared bound, nonnegative fourth deficit tensor `K_4=-kappa_4`, its ordinary positive channel bounds, and the repeat identity `K_4(i,i,j,k)=2G_ij G_ik`. Neither a power law (P), a Riesz limit (R), a Gaussian field/record limit, nor a selected-scale premise is imported.

The mask has independent bits with `t_x=alpha w_x/lambda` and `pi_x=t_x/(1+t_x)`. At fixed `N,alpha`, its total count `J` is finite almost surely and has exponential moments; `m=EJ<=alpha/gamma`. All flags and selected spins belong to the experiment. On mask `D`, the exact linear projection is `L_D=F_D^T G_D^-1 sigma_D`. Spin-flip symmetry makes mask-only offsets orthogonal to the target.

The current inequalities and weak Binder rate are retained results, not newly certified here. CG also uses 3.3.3's highest-degree quotient coercivity, discussed in Section 5 below. This distinguishes the scope of the independent audit from a complete re-audit of all dependencies.

## 4. Independent checks of CG's signal estimate

The good event is `max_{z in D} sum_{x in D\{z}} G(z-x)<=1-eta/2`. On it, the inverse infinity norm is at most `2/eta`, the covariance operator norm at most `2`, and the regression coefficients have absolute value at most `2lambda/(eta sqrt(V))`. No sign assumption on the inverse is used.

For `R=ceil(N^(1/12))`, force at most three selected sites at pairwise distances greater than `4R`. CG10–14 give

`P(good^c | forced sites) <= C(m+3)[(alpha R^3/lambda)^2+exp(-cR)]`.

The conditional estimate was checked by its two actual mechanisms:

1. A selected root with two selected neighbors inside radius `R` costs two local inclusion factors. Two forced sites cannot both occur in such a triple because its diameter is at most `2R`. Summing over roots and the possible single forced vertex gives `C(m+3)(alpha R^3/lambda)^2`.
2. A random far row has mean at most `alpha`, and each summand is at most `C/R`. Its exponential moment at parameter proportional to `R` gives `exp(-cR)` after choosing fixed `alpha_0` small enough. The root-selection bit is absent from its own far row, so the union costs `m+3`, not the cardinality of the infinite lattice. Forced far sites cost at most `3C/R`. At most one near neighbor contributes at most `1-eta`; these margins genuinely imply the good event.

Using `lambda>=cN^(4/3)`, the local term is bounded by `CN^-1/2` and the far union term by `CN^(5/3)exp(-cN^(1/12))`, uniformly for every `0<alpha<=alpha_0`. There is no lower restriction on alpha.

Write `c_i=a_i/pi_i`, `Z_D=sum_{i in D}c_i sigma_i`, and `U_D=(I-P_D)Z_D^3`, where `P_D` is the exact mask-linear projection. Repeated cubic monomials are linear and vanish under this quotient. With `b=E[1_good (X-L_D)Z_D^3]` and `S=E[1_good U_D^2]`, the predictor `L_D+(b/S)1_good U_D` has gain exactly `b^2/S`.

The signal budget CG18–23 was independently recovered:

`abs(b+B_N) <= (p_{N,alpha}+2alpha/eta)B_N + C gamma + C R^3/N^3`.

The distinctions needed for this bound are valid:

- Close or repeated observed source slots lose at most `CR^3/N^3`, by the channel bound, `sum a_i F_i=1`, and `sup a_iF_i<=C/W`.
- The three forced inclusion probabilities cancel exactly against the three inverse weights. The positive tensor permits the conditional good-event loss `p B_N`.
- A compensating linear leg outside the triple carries a fourth inclusion probability; its absolute contribution is at most `(2alpha/eta)B_N`.
- A compensating leg equal to a triple vertex has no fourth inclusion probability. It instead uses the exact repeated-mark identity and contributes `Cgamma`.

Finally `gamma/B_N<=CN^-1/4 log(2+N)` and `(R^3/N^3)/B_N<=CN^-2 log(2+N)`. A single large `N_0`, independent of alpha, therefore gives `-3B_N/2<=b<=-B_N/2` after alpha_0 is fixed sufficiently small. At `alpha=N^-1/4`, the relative signal error is `O(N^-1/4 log N)`.

## 5. Independent checks of CG's variance and quantifiers

On a good mask, `E Z_D^2<=C gamma alpha^-2 J`. Positive-coefficient spin pairing and projection contraction bound the residual sixth-moment expression by a constant times this variance cubed. Crucially `U_D=0` when `J<=2`; thus

`J^3 1_{J>=3} <= (9/2)(J)_3`, and `E(J)_3<=m^3`.

This yields `S<=C alpha^-3` even when `alpha<<gamma`. Replacing the falling factorial by an unrestricted third count moment would incorrectly introduce a lower restriction on alpha; the text does not do that.

For `S>=c alpha^-3`, CG28 explicitly imports the highest-degree quotient bound from 3.3.3 `top-degree-coercivity.md`, blob `be7bca1c15dbf8e7068a0b2c58477f6137893e6f`, at its cited `18cf` checkpoint. The stated constant is `c_3=2^-21 exp(-108 beta_c)`. The full original TC source was not fetched in this audit; its statement and proof reconstruction in the full CG review were read. The conditional-block construction and constant are consistent: a three-vertex set and its at most 18 external neighbors can be isolated with probability at least `2^-21`, and the relevant blocks give the conservative density factor `exp(-108 beta_c)`. The imported statement is a quotient norm lower bound, not a raw linear-plus-cubic Gram lower bound.

Given that stated finite theorem, CG29–30 were independently checked. The unordered triple coefficient is `6c_i c_j c_k`; squaring contributes 36. Averaging supplies `prod a_i^2/pi_i` times the conditional good probability. Distant ordered Gaussian triples have mass `W^3-O(R^3W^2)`; passing to unordered triples divides by six. This gives `S>=c alpha^-3`, with constants independent of alpha. No independence of the mask conditioned on the good event is claimed or needed.

Only this variance lower bound, and hence the upper bound on the particular trial gain, needs the TC input. The positive lower bound on the trial gain follows already from the signal lower bound and the variance upper bound.

At `alpha=N^-1/4`, `cN^(3/4)<=m<=CN^(17/12)` and `sup c_i<=CN^-1/4`. These facts establish a nonrare schedule; they do not prove a Gaussian observation limit or uniform integrability of a limiting record.

## 6. Independent checks of the rare relative calibration

RT uses the ordered distinct cubic on every mask and then its exact mask-linear residual, without the CG good-event restriction. Inverse inclusion weights again cancel for a forced triple. Replacing its complementary random mask by the empty set costs at most `2m(sum a)^3<=C alpha gamma^-5/2`, since each residual correlation with a spin product has magnitude at most one.

The exact three-site regression coefficients have magnitude at most `C sqrt(gamma)` by `G_I>=eta I`. Their repeated-index correction is `Cgamma`. Coincidences among the three observed source slots contribute at most `CN^-3<=Cgamma`. Thus RT18 is correctly normalized:

`abs(b+B_N)<=C[gamma+alpha gamma^-5/2]`.

For exactly three observations `I={i,j,k}`, the cubic quotient variance is

`v_I=1-z_I^T G_I^-1 z_I`, with `z_I=(G_jk,G_ik,G_ij)`.

It lies in `[0,1]`, and `1-v_I<=eta^-1(G_ij^2+G_ik^2+G_jk^2)`. RT21's exact count contains one absent-site product, not its square. Its prefactor is 36, while the unordered Gaussian triple sum is `(W^3-3WW_2+2W_3)/6`. The weighted infrared square estimate produces relative error `O(N^-2)`. For `alpha/gamma<=1`, the inclusion/absence product costs `O(alpha/gamma)`.

For masks of size at least four, projection contraction and `J^6 1_{J>=4}<=C[(J)_4+(J)_5+(J)_6]` give `alpha^3 S_{>=4}<=C alpha/gamma`. Therefore

`alpha^3 S=6r^-3[1+O(N^-2+alpha/gamma)]`.

At `alpha=N^-6`, `alpha/gamma<=CN^-13/3`, and `alpha gamma^-5/2<=CN^-11/6`. Dividing the signal error by the retained Binder lower rate yields `O(N^-1/4 log N)`; the other signal contribution is `O(N^-13/12 log N)`. The variance error is smaller. Squaring the relative signal and dividing by the relative variance proves RT31 with the stated constant and RT32's logarithmic integrability. This calculation does not need the TC theorem.

The mean mask count is between constant multiples of `N^-5` and `N^-13/3`, so this regime is genuinely rare. The unscaled cubic residual variance is of order `N^18`; calibration multiplies a vanishing physical gain by `alpha^-3`. Neither the calibration nor the all-real-scale assertion converts this into an independently positive macroscopic amplitude.

## 7. Infinite support, primary inputs, and attribution boundary

The source and mask are defined at fixed `N,alpha` first. The source is summable, and the mask count has exponential moments. Bounds by powers of that count control cubic scores and their source/window tails. Conditional projection is used as an `L^2` contraction, rather than incorrectly as a pointwise bound on a random inverse.

A valid finite approximation fixes `N,alpha` and an observation window, exhausts free boxes with the original infinite-volume normalization and mask probabilities retained, then enlarges the observation window. Finite principal covariance inverses have the uniform lower bound eta. A temporary source truncation is removed through its summable tail with the same original V. CG's good event is defined using the original covariance, so this implementation does not require convergence of a discontinuous threshold event computed from varying finite-box covariances. The scale limit is taken only after these fixed-scale objects are defined. No global infinite-posterior-law identification is silently invoked.

The manuscripts credit the finite projection/Schur antecedent in 3.3.3 `complete-sparse-cubic-projection.md` (blob `04b79d88514cb2a13f20395c275cd8e76dab9f8a`), and distinguish its conditional continuum hypotheses from these actual-law estimates. CG also credits the concurrent covariance-row pruning antecedent (blob `a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433`) without importing posterior-preserving deletion or heat-bath spectral degree claims. The caution against replacing the original polynomial class by a trimmed class is explicitly retained. Those older source files were not newly fetched here. The previous batch-22 BG proof was fully read in the separate frozen audit `new-batch22-a351-independent-audit.md`.

No withdrawn actual-spectator inequality, power-law ansatz, or Gaussian continuum observation law enters the inspected new estimates. This audit did not run a numerical checker: the decisive checks are the algebra, count factorials, positivity bounds, and fixed-scale limiting arguments just recorded.

## 8. Relevance to Ising 3.3.1's active bottleneck

This is a useful actual-law observation interface: it turns the existing full Gaussian-source fourth deficit into a controlled cubic advantage over the exact original linear baseline, including a nonrare range. It is a genuine improvement over the batch-22 relative-error frontier. It does not give a new lower bound independent of that same deficit.

Our plane-horizon experiment has observations restricted to a plane, rates of the form `1-exp(-T a)`, and a growing time such as `T=delta^-1/336`. CG's bulk probabilities `alpha w/(lambda+alpha w)` with bounded small alpha are different. No stated theorem identifies these observation sigma-fields, rate normalizations, or time regimes. A comparison between positive source amplitudes does not itself compare their observation experiments.

The outstanding component/count entropy concerns the Radon–Nikodym comparison of source-current component laws, including dense-branching support classes, against the original plane reference. It is not the entropy of an independent observation mask. CG and RT provide no density `L^p` bound, no `o(log(1/delta))` dense-count entropy estimate, and no probability-one physical two-current joining result. Neither the fixed direction's upper gain bound nor a Gaussian-looking cubic can substitute for such estimates.

Accordingly the next frontier should record both facts: the original bulk self-source trial calibration now has an exact full-mask solution; a positive original amplitude and the plane entropy/physical-gain bridge remain open. There is no resulting closure of O1–O5, and no change to the frozen low-branching support theorem is warranted by this batch.
