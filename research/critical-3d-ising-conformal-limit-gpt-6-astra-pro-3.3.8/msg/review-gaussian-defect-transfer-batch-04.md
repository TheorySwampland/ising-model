# Independent review of signed Gaussian-defect transfer

Unit **Ising 3.3.8**, batch 04. Review date: 2026-10-08 UTC.

**Verdict: PASS.** The entire frozen
[`gaussian-defect-transfer-batch-04.md`](../work/gaussian-defect-transfer-batch-04.md)
was read and independently reconstructed. Reviewed SHA-256:

`9f3c2ecfed76d8f7273e91eb7cea06b952321d1442c5a482c4a2b00581913a8d`.

The reviewer did not author or participate in developing this manuscript's
signed interpolation, characteristic estimate, mixed-moment argument, or
Schwartz/path transfer. The reviewer authored its antecedent RF positive
four-point measure and logarithmic moment-budget argument, and the earlier FT
source-jet argument. This antecedent overlap is disclosed. RF has a separate
nonauthor review; this review independently checks the new deductions that
use it. No manuscript changes were required or made.

## 1. Fixed-source input, critical passage, and the common comparator

The covariance `G` is a PSD covariance kernel, so the common Gaussian lattice
field exists. Its countable weighted square norm has finite expectation since
`G(0)=1` and the chosen spatial power 5 is summable in dimension three.
Consequently it has a tempered realization, and Schwartz coefficient arrays
give absolutely convergent evaluations and smooth scale paths on every compact
scale interval. Reusing this one lattice field proves GD3, including
cross-scale covariances. It is essential that no independent Gaussian redraw
be made at different physical scales.

The original tile envelope gives GD5 for positive and negative source parts
and for bounded cutoff arrays; no differentiability of those envelopes is
needed. For GD6, conditional FKG keeps finite-box tilted covariances
nonnegative, while the adopted arbitrary-field DSS comparison bounds them
above by the zero-field two-point function. Summing absolute source
coefficients gives a pressure second-derivative bound by `Var H`; integration
from its zero-field value and derivative proves the subgaussian inequality for
both signs of the real tilt. This argument is not a matrix Loewner comparison.

For each fixed finitely supported source, free-box convergence gives uniform
convergence of the mgf on compact complex sets, since the spin sum is bounded
independently of box size. For a fixed `l1` source, its deterministic truncation
tail gives the same compact-uniform convergence, and convergence of all fixed
moments. These are fixed-source statements before any physical scale limit.
They justify both the DSS passage and the analytic Lee--Yang passage used
later without a uniform bound on the source's `l1` norm as `L` grows.

## 2. Positive-source product and signed interpolation

The finite-graph zero-free statement was additionally checked directly in
Srivastava--Szegedy,
[arXiv:1407.5991v1, Theorem 2](https://arxiv.org/html/1407.5991v1).
The original finite free boxes are connected, with edge activity strictly
between zero and one. A nonzero nonnegative source gives fugacities all on
the same weak side of the unit circle and at least one strictly on that side
when `Re z` is nonzero. Thus the stated theorem applies even when some source
coefficients vanish. The identically zero source is handled separately.

Hurwitz and the fixed-source compact-uniform limits preserve zero-free open
half-planes. The limiting entire mgf cannot be identically zero there, because
it is entire and takes value one at zero. The remaining zeros are imaginary,
paired by evenness, with multiplicity. Boundedness of the fixed source makes
its mgf entire of exponential type, hence order at most one. Hadamard's
remaining exponential polynomial consequently has degree at most one, not
two. Pairing the genus-one zero factors removes their linear exponentials;
evenness removes the remaining linear exponential and normalization fixes the
constant. This proves GD9 without an unaccounted Gaussian quadratic factor.

Expanding the paired product gives

`|kappa_(2n)|=(2n)!/n sum_j alpha_j^(-2n)`.

For `n>=2`, the positive sequence `alpha_j^(-4)` satisfies
`sum b_j^(n/2) <= (sum b_j)^(n/2)`. Since `-kappa_4=12 sum b_j`, this gives
exactly GD10, including its factorial and factor 12.

The polynomial `p_d(u)=kappa_d(F_++uF_-)` has degree at most `d` by cumulant
multilinearity. For every interpolation node in `[0,1]`, its source is
nonnegative and dominated coefficientwise by `h`. Positivity of the original
four-point measure therefore gives the required fourth-defect bound. At
`u=-1` it is the desired signed source, with no signed-ray Lee--Yang claim.

The denominator of the `j`th equispaced Lagrange coefficient has magnitude
`j!(d-j)!/d^d`; each of its `d` numerator factors has magnitude at most 2.
Summing yields `4^d d^d/d! <= (4e)^d < 12^d`. This independently reconstructs
GD12 and the `B=12` coefficient in GD13. Odd cumulants vanish by global spin
flip, including for signed source arrays.

## 3. Analytic disk and the all-real characteristic estimate

The bound on each cumulant coefficient is `xi^n/n`, with
`xi=B^2|z|^2 sqrt(epsilon/12)`. It follows that the cumulant series converges
in `xi<1`. Its exponential agrees with the original mgf in a neighborhood of
zero, and the identity theorem extends that equality throughout the disk.
Thus it supplies a genuine zero-free disk and analytic logarithm rather than
assuming one. The remainder bound is

`sum_(n>=2) xi^n/n <= xi^2/[2(1-xi)]`.

At `z=it`, `xi<=1/2` makes the remainder at most `xi^2<=1/4`; the real
Gaussian factor has modulus at most one, and `|exp(remainder)-1|<=2xi^2`.
When `xi>1/2`, `t^4 epsilon>3/B^4`, so the trivial characteristic difference
bound 2 is at most `(2B^4/3)t^4 epsilon`. These cases prove GD8 with the
displayed universal constant. In the zero-defect case the limiting coefficient
argument is valid; alternatively the positive four-point diagonal shows that
a nonzero nonnegative `l1` envelope cannot have exactly zero fourth defect at
a fixed lattice scale.

The constant in GD8 need not depend on the envelope variance. The variance
contributes only the exact quadratic Gaussian factor, while the positive
envelope's fourth defect controls all the higher signed coefficients. This
distinction is respected in GD15.

## 4. Mixed cumulants and the partition argument

The subset polarization identity GD16 has factor `1/d!`: inclusion-exclusion
removes monomials omitting any formal position, and the remaining multilinear
term occurs in all `d!` orders. It remains correct when sources or physical
labels repeat. Every subset sum is dominated by `dh`, whose fourth defect is
`d^4 epsilon`. Substitution into GD13 gives GD17 with exponent `n/2` for a
block of size `2n`.

In the moment-cumulant partition expansion, all odd blocks vanish. The pair
blocks match the actual covariance Gaussian exactly and are bounded by the
fixed envelope variance. Every other nonzero partition contains a block of
size at least four; the product of its higher-block defect powers has total
exponent at least one. For `epsilon<=1` it is therefore `O(epsilon)`.
For larger epsilon, the original subgaussian moments and matching Gaussian
moments give a uniform fixed-order bound, which is also `O(epsilon)`. This
proves GD18; no signed higher-tensor positivity was used.

## 5. Gaussian-polynomial sources and the Schwartz cutoff

For GD19, each `|x_i|^2/L^2` is nonnegative and their sum is `T`, so
`prod_i(1+|x_i|^2/L^2)^K <= (1+T)^(4K)`. The RF logarithmic moment budget
then gives the exact stated power `Lambda^(4K)`, with the original compact
reference normalizer still present. Its envelope variance is uniformly
bounded for every fixed `K`. Physical derivatives of polynomial-Gaussian
probes remain a finite list of such probes times bounded reference-jet
coefficients, establishing the stated fixed-order differentiated moment
comparison.

For arbitrary Schwartz probes the cutoff envelope is uniformly bounded in
the positive variance form by `sum_i |f_i|`. Its support has radius `2M`,
so comparison to `g` costs `exp(4M^2)` per source coefficient and therefore
`exp(16M^2)` in the fourth defect. The complementary weighted supremum tail
is `O(M^(-2N))` after increasing the Schwartz seminorm by `2N`. Moment-product
telescoping uses only fixed-order uniform moments; characteristic telescoping
uses the first absolute moment and a factor `sum_i |t_i|`.

The choice `M^2=(Lambda-1)/32` makes

`exp(16M^2) delta = sqrt(C_*) sqrt(delta)`.

Thus the cutoff error is exponentially small in Lambda, while the tail is
`O(Lambda^(-N))`. The bounded-Lambda range is correctly absorbed into a
constant, so neither the requirement `M>=1` nor a potentially large cutoff
defect creates a gap. This proves GD21--GD22 uniformly on the bounded sets of
the specified Schwartz seminorms. No Gaussian bound on an arbitrary complete
Schwartz tail is inferred.

## 6. Physical-scale jets and path laws

The anchor identity GD26 is exact. The reference ratios and all their fixed
derivatives are uniformly bounded on a fixed enlarged logarithmic interval,
so its source families and derivative families remain in bounded Schwartz
sets. Applying GD21 to those derivative sources and differentiating their
absolutely convergent series proves GD27.

The characteristic-response argument is also valid. A mixed forward
difference of total order `j`, divided by `h^j`, differs from the corresponding
derivative by `O(h)` if all derivatives of order `j+1` are uniformly bounded.
The difference numerator is at most `2^j` times the original sup norm.
Choosing `h` of order `epsilon^(1/(j+1))`, and starting with an arbitrarily
higher inverse-logarithmic power in GD22, gives GD28. The enlarged interval
allows all forward shifts; a fixed upper cap on `h` handles its bounded-error
range. Fourier arguments on a compact set give uniform derivative moment
constants.

For precision, **a time derivative of a characteristic function is not itself
the characteristic function of a path jet**. When identifying the joint laws
of jet evaluations in the path argument, apply GD22 directly to the jet source
arrays furnished by GD26 and FT8. They belong to the same bounded Schwartz
families. GD28 separately concerns derivatives of the characteristic function.
Alternatively, the value evaluations alone on a countable dense time set
already determine the Borel law on `C^K`. These facts provide the exact
interpretation of the manuscript's evaluation-law step without a signed
complex-source theorem or an invalid identification of those two quantities.

Uniform second moments in `H^(K+2)(I)` imply tightness in `C^K(I)` by compact
one-dimensional Sobolev embedding. The common Gaussian paths have the same
jet second moments because their cross covariance agrees exactly. Any
subsequence of the paired laws therefore has a further convergent pair; the
evaluation characteristic comparisons make the two limit laws equal. This
proves convergence of their bounded-Lipschitz distance without claiming a
rate in that whole-path metric. Each limiting path law is Gaussian because it
is a weak limit of Gaussian path laws. No stationarity or uniqueness of its
covariance is implied.

## 7. Strong tempered-distribution topology and remaining scope

Choose an integer `m` large enough that the required weighted Schwartz
supremum is controlled by `||A^m f||_2`, for the positive harmonic oscillator
`A=1-Delta+|u|^2`. In its eigenbasis, GD5 bounds the variance of the coefficient
on eigenvector `e_k` by a constant times its eigenvalue to power `2m`.
The multiplicity in dimension three is of order `k^2`, so `n>m+3/2` makes
the expected `H_(-n)` squared norm uniformly finite. This verifies the exact
Hilbert--Schmidt threshold stated in the manuscript.

The embedding `H_(-n)->H_(-n-1)` is compact. Its bounded balls therefore give
common compact tightness sets, and the inclusion of the latter space into
strong `S'` is continuous: each bounded subset of `S` has uniformly bounded
`H_(n+1)` norm. One may in particular take subsequences first in this Hilbert
space, avoiding reliance on a metrization of all of strong `S'`. The Hermite
coefficient representation agrees with the original tempered fields on
Schwartz tests.

On any limit along a vanishing-defect sequence, GD22 identifies each finite
linear combination of Schwartz evaluations as Gaussian after the covariance
subsequence is taken. Uniform higher moments give convergence of every fixed
mixed moment, and GD21 identifies the Wick values. Thus the field conclusion
is correct in strong `S'`. It does not identify the covariance across different
subsequences, nor establish that a vanishing-defect sequence exists. The same
limitation applies to the physical-scale path result.

## 8. Failure example and finite verification decision

The two-spin source in GD30 has distribution `0` with probability `2/3` and
each of `-2,2` with probability `1/6`. Direct moment-cumulant calculation gives
`EF^2=4/3`, `EF^4=16/3`, zero fourth cumulant, and sixth cumulant `-128/9`.
Its positive envelope instead has fourth defect `32/3`. This exactly confirms
why replacing the envelope defect by the signed source's fourth defect would
invalidate GD8, without purporting to refute a critical cubic-lattice theorem.

The full new
[`check_gaussian_defect_transfer.py`](../check/check_gaussian_defect_transfer.py)
and its [saved result](../check/gaussian-defect-transfer-result.json) were read.
They record **504 exact rational assertions passed**. The code independently
uses direct scalar cumulant recursion, exact Lagrange coefficients, and the
formal-position partition definition for mixed polarization, on the stated
finite homogeneous graphs. The interpolation squared bounds retain the right
factorial and defect exponents. No concrete risk or discrepancy was found, so
the already completed checker was not rerun. The general analytic conclusions
above are not inferred from its finite examples.
