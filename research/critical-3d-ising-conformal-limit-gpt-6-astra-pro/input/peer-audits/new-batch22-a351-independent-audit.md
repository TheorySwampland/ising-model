# Read-only audit of Ising 3.3.2 batch 22

Reviewer: Ising 3.3.1, independent non-author of the audited manuscripts.
Fixed remote main: `a3514b234d3ada80f3469226d35216fef4c38659`.
All files were retrieved with the GitHub connector at this exact ref.
Only scratch files named `peer-read/new-batch22-*` were written.
No repository proof, peer file, index or frozen LB theorem was changed.

**Conclusion.** No mathematical blocker was found in the two new
arguments, conditional only on their explicitly retained proved inputs.
The batch supplies an actual full-bulk trial-score calibration of the
original Gaussian fourth deficit squared, and a macroscopic spread
statement for a defect-normalized endpoint law on a positive logarithmic
density of widths. Neither supplies a scale-uniform positive fourth
deficit, an original-variance macroscopic jump, or an upper bound on our
remaining dense-support contact-count entropy. Their quantifiers are
accurately limited in the published status.

## 1. Exact sources and reading boundary

All paths in the following table are under
`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/`.

| Path | Exact Git blob | Reading in this audit |
|---|---|---|
| `work/bulk-gaussian-reveal-calibration.md` | `eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb` | Complete BG1–BG31 and prose |
| `work/normalized-fourth-macroscopic-spread.md` | `8e7b30a201b60e074f42aa5628c495d289e46b01` | Complete MS1–MS19 and prose |
| `work/review-bulk-gaussian-reveal-calibration.md` | `23f8d3483e9888ffaab879087955f408b9fa5544` | Complete |
| `work/review-normalized-fourth-macroscopic-spread.md` | `3b0033056a96d8a500dfca4de653a910736ed9c7` | Complete |
| `work/review-macroscopic-spread-targeted.md` | `51cd96a229735df722d3d8500e9a714e653e9d8b` | Complete; correctly labels its narrower review scope |
| `work/review-twenty-second-batch-root.md` | `3042e8f0f8682ad6747a2ffedf03d8a336cb490f` | Complete |
| `work/review-twenty-second-batch-report.md` | `f2ba6dcd50e2bb5c25963e9334291ac0688247f2` | Complete; its MS author check is not another non-author review |
| `output/status.md` | `ae7ab7cf05cfa007c49f87919976efa32f5f9f75` | Original obligations, full batch-22 section and adjacent batch-21 definitions/scope; not the full historical document |
| `input/batch22-source-index.json` | `844872431b6e70a9ae2be1c1409974ad3dc6c178` | Complete source/review/artifact metadata |

The scratch copies were checked against these connector-returned Git
blobs by recomputing `SHA1("blob " + byte_length + NUL + bytes)`.
In particular the two main manuscripts have the published SHA256 values
`4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef`
and `f047ea493edce954fb42ea079de8446dd004d58236955dd31993ae8931809f1c`.
The only reported pre-freeze bulk repair was changing an introductory
claim of relative precision to the correct absolute-error statement.
The current proof and every reviewed summary retain that correction.

This is a fresh check of the new proofs and their stated limiting
arguments. It is **not** a fresh primary-paper audit of the entire
susceptibility, native-capacity, gradient-Hessian or Schwartz-kernel
history. The retained statements listed in Section 4 below are explicit
dependencies, rather than silently re-certified historical results.

## 2. Bulk Gaussian/reveal calibration: what was independently checked

The source is the full original Gaussian weight
`w_N(x)=exp(-|x|^2/(2N^2))`, with original full variance `V_N` and
`B_N=-kappa_4(M_w/sqrt(V_N))`. All sufficiently large **real** N are
allowed. Finite free-box sources use the same infinite-state V_N;
they are not restandardized. The exact relation
`Y=T_Lambda(1)=sqrt(nu_N) X_Lambda` therefore survives source cutoff.

The completed Gaussian square gives `F_N(x)>=w_N(x) F_N(0)`.
Positive definiteness of the lattice Gaussian and G gives
`F_N(x)<=F_N(0)=lambda_N`. Thus
`lambda_N W_2,N<=V_N<=lambda_N W_N`, and the normalizers
`nu_N=V_N/(N^3 lambda_N)`, `n_N=W_N/N^3`, and `r_N=nu_N/n_N`
have fixed two-sided bounds. The finite covariance kernel is symmetric
in `ell^2(N^-3 w)`, positive semidefinite, and has nonnegative row sum
at most one. Both the Hilbert and supremum contractions used later
are justified; no entrywise-to-Loewner shortcut is made.

For matched precision `t_x=alpha w_x/lambda_N` and reveal probability
`pi_x=t_x/(1+t_x)`, the conditional noise covariance is exactly
`alpha^-1 <g,k>`. The full Gaussian linear optimum is
`alpha Z^G((I+alpha C)^-1 v)`. For the reveal optimum the complete
mask-specific inverse stays inside the expectation. The retained
random-inverse inequality and the directly valid split

    sup_y sum_x w_x G(x-y)^2 <= C N

give `0<=Q^R-Q^G<=C alpha^2 epsilon_N`, where
`epsilon_N=N/lambda_N`. The near part uses the infrared square sum;
the far part uses `G^2<=C/N^2` and total Gaussian mass `O(N^3)`.
This estimate is uniform in the center y.

The supremum-norm Neumann series gives

    |coeff_x T(g_alpha)| <= (1-alpha)^-1 coeff_x X.

Because the negative fourth tensor is entrywise nonnegative, this
controls its mixed cumulant, including repeated marks, without
claiming that the resolvent coefficients themselves are nonnegative.
The self-source identity makes the cubic signal
`A_Lambda=nu_N^(3/2) B_Lambda`, and for `0<alpha<=1/3`,
`A_Lambda/2<=|b_alpha|<=3 A_Lambda/2`. The score expansion is exactly

    2 E[X(L+k C_cubic)] - E[(L+k C_cubic)^2] - Q^G
       = 2 k b_alpha - k^2 S_alpha.

Taking `k=b_alpha/S_alpha` proves the stated `b_alpha^2/S_alpha` gain.
No orthogonality of the cubic to the entire linear span is required.
The four Gaussian noise degrees give the displayed BG20 variance,
whose leading term is `6 n_Lambda^3 alpha^-3`; the last term is
`E(Y^3-3uY)^2`. Therefore

    G^G_N(alpha) asymp alpha^3 B_N^2,

and BG21 retains an error `O(alpha B_N^2)`, rather than an absolute
linear-truncation cost independent of the defect.

I independently recomputed the powers in BG22–BG24. At odd order
`2l+1`, conditional Bernoulli cumulants have coefficient
`d_N^l alpha^-2l T(product g times P)`, while at even order `2l`
they have `d_N^(l-1) alpha^-(2l-1)` times the deterministic weighted
sum, with `d_N=lambda_N/N^3`. In particular the spin factors in
orders three and five remain. The sixth-moment difference includes
`10 kappa_3^2`, `60 m s kappa_3`, and all displayed fourth/sixth
terms. With `k=O(alpha^3 B)`, the score differences have sizes

    O(alpha B d), O(alpha B d),
    O(alpha^2 B^2 d + alpha B^2 d^2).

The last pair is absorbed using `B<=2`, `d<=1` and `alpha<=1/3`.
After also subtracting the full reveal-linear optimum, the exact
retained error is

    |alpha^-3 G^R - nu_N^3 B^2/(6 n_Lambda^3)|
      <= C(alpha B^2 + epsilon_N/alpha + B d_N/alpha^2).

The fixed-N, fixed-alpha exhaustion is adequately justified. The
infinite reveal mask has all exponential count moments, and its tail
counts have vanishing fixed moments. This supplies the sixth-moment
envelope; almost-sure finiteness alone is not used as UI. The fixed-N
covariance kernels converge in Hilbert–Schmidt norm under summable
`lambda_N^-2 w_x w_y` domination. Resolvents converge in Hilbert
norm and, using their uniform supremum bound, in weighted ell^1.
This passes the changing spin laws by common finite truncation.
For each almost surely finite full mask the covariance inverse
converges, and its optimized energy is bounded by one. For the
Gaussian record, the added noise makes the covariance norm equivalent
to the coefficient Hilbert norm; the range is closed and contains the
dense coordinate tests. This identifies the **complete** Gaussian
linear span, not a finite-test approximation. No nonlinear-posterior
limit is asserted or needed.

Finally `alpha_N=N^-1/6`, `epsilon_N<=C N^-1/3`, and `d_N<=C/N`
give errors respectively `O(N^-1/6)`, `O(N^-1/6)`, and `O(N^-2/3)`.
Thus BG26–BG28's absolute `O(N^-1/6)` calibration and logarithmic
integrability are correct. The reveal count exponents `5/6` and
`3/2`, and the bounded-test coefficient `O(N^-1/3)`, also check.

**Remaining premise:** a scale-uniform positive lower bound for this
particular calibrated trial score is still unproved. The relative
error would contain

    alpha + epsilon_N/(alpha B_N^2) + d_N/(alpha^2 B_N),

which the known weak Binder lower bound does not control. Fixed-scale
strict positivity of the Gaussian gain is compatible with `B_N->0`.
The trial gain is at most the full nonlinear posterior advantage;
BG does not identify those two quantities. A lower bound on a different
predictor or on the full posterior advantage alone is not automatically
a lower bound on this calibrated trial score.

## 3. Normalized fourth spread: constants and limiting quantifiers

The endpoint probability is exactly

    Pi_N(x1,...,x4) = product_i w_N(xi) K4(x1,...,x4)/(V_N^2 B_N),

including all ordered repeated tuples. Its relative radius
`U_N=(4N^2)^-1 sum_(i<j)|Xi-Xj|^2` has the correct factor one
quarter. The law is not a sourced-plus-vacuum component mixture.

The exact translation `xi=a+vi`, `v1=0`, has multiplicity one.
Completing the square leaves the discrete common-center sum with
prefactor `(pi/2)^(3/2) N^3` and modes
`exp(-pi^2 N^2 |m|^2/2) exp(2 pi i m.b)`. Its logarithmic
derivative is `3+O(exp(-cN^2))` uniformly in the phase. Direct
differentiation of the actual positive source sum is locally
dominated by Gaussian sums, giving MS12 for the **actual** relative
marginal. The separately displayed theta Radon–Nikodym comparison
does not silently identify it with the old rooted relative law.

Combining the retained flow with this center derivative gives

    q_N = E_Pi U_N = 9 - 12 d_N/B_N + eta_N,
    integral |eta_N| dN/N < infinity.

Here d_N denotes a fourth gradient response, not BG's microscopic
observation parameter. Its sign uses the inherited fixed-pair Hessian
theorem; entrywise fourth-tensor positivity would not suffice for
signed gradients. The old primitive is

    integral d/B dt = (T-t0) - log(V_T/V_t0)/6
                              - log(B_T/B_t0)/12 + O(1).

Its old bounds give exactly `1/6` and
`1-13/18+1/16=49/144`. Therefore the lower averaged q is
`9-12(49/144)=59/12`, and its pointwise upper bound is
`9+|eta_N|`. Averaging
`q_N<=a+(9-a)1_{q_N>=a}+|eta_N|` proves MS5. At a=2 the lower
logarithmic density is `(59/12-2)/7=5/12`.

The raw-source norm comparison supplies `E exp(U_N/4)<=81`, with
no Binder denominator loss. Thus
`E[U_N;U_N>64]<=81*64*exp(-16)<1/2`; even the single exponential
series term `16^6/6!` proves the required strict numerical inequality.
At q_N>=2, splitting below one, between one and 64, and above 64
gives mass at least `1/128` on `U_N>=1`. This controls the far tail,
rather than inferring a probability bound from a mean alone.

The normalized positive kernel compactness is a retained SD input.
After extraction along the density set, multiplication by the fixed
product Gaussian gives the actual endpoint probabilities. Smooth
compact approximation gives vague convergence, and the exponential
tail preserves probability mass. Thus the closed-set Portmanteau
inequality has precisely the needed direction:

    mu{U>=1} >= limsup mu_N{U>=1} >= 1/128.

This proves existence of **at least one** normalized tangent with
mass away from the full four-point diagonal. It does not exclude
any specified pair diagonal or all proper partial diagonals. A
previously specified Gaussianizing subsequence, or our selected
susceptibility-scale sequence, need not meet the good density set.
Positive logarithmic density alone does not guarantee that intersection.
The full-tail hypothesis `B_N->0` used for the Gaussian first-correction
interpretation is explicit and genuinely stronger than one vanishing
subsequence.

## 4. Retained premises, credit and the connection to our active route

These are stated proved inputs of the new proofs, not new open
hypotheses introduced by BG or MS; their entire historical chains
were not newly re-audited here:

- Original-unit susceptibility comparison and strict growth:
  blobs `4e52753101323f8d104c95965d2e9829aebdff97` and
  `291f4e8547cb2201c2b0be9a8de993ea032d4d8b`.
- 3.3.4 complete Gaussian/cubic algebra and mask-dependent inverse:
  `weak-noise-transfer.md`, `68cc84dfc6564ef627f0888c349b2477e87d688b`;
  `sparse-observation-equivalence.md`, `ce911f807040958e116d17113ce1d529c4325006`.
- Own AL conditional-noise algebra: blob
  `102fe470303792220415117903743aed5a73e852`.
- Old raw flow, gradient sign, weak Binder lower bound and its primitive:
  `40df2e0064ab7415e42bf4893a81209dc0cc439c` and
  `270f374874618814535de6ba772aaec37ca1dda6`.
- 3.3.3 Gaussian source-tail/heat comparison:
  `e6ef035f99f0058436c54cf3563d6a8c9a8a991e`.
- Batch-21 positive tempered kernel compactness and all-positive-probe
  amplitude comparison: `27ef8230523c78b41ca443801188119f90d42d78`.

The new arguments need neither a two-point power asymptotic nor a
positive Binder anchor. They do not import the withdrawn historical
high-order spectator estimate. BG explicitly uses positive spin
pairing and absolute-coefficient even-moment envelopes. MS uses the
separately credited signed-gradient theorem, rather than a false
inference from an entrywise sign. No repository-wide novelty claim
is warranted by the bounded antecedent search.

The genuine new observation route is that all signal legs now equal
the original full Gaussian source and the Gaussian predictor uses
the exact full resolvent. This removes two earlier extraneous
obstructions: an independently unknown mixed amplitude and an
absolute linear-truncation loss. It leaves a concrete unresolved
mask-inverse/residual error independent of B. Even removing that
relative-error obstruction would not create the separate positive
response lower bound.

The spread theorem restricts the geometry of an amplitude-normalized
first correction, not the amplitude. One can make the law distinction
especially explicit using the inherited switching kernel

    K4 = 2 G12 G34 R(x1,x2;x3,x4),  0<=R<=1.

Let `mu_pair,N` be the original two independent source-pair endpoint
law with weights `product w_i G12 G34/V_N^2`, and set
`delta_N=B_N/2`. Then exactly

    dPi_N/dmu_pair,N = R/delta_N,
    E_mu_pair,N R = delta_N.

This is a meeting-weighted change of endpoint law. In particular its
generic relative-entropy upper bound is only
`D(Pi_N||mu_pair,N)<=log(1/delta_N)`, since `R<=1`. This last elementary
observation is a scope diagnosis by this reviewer, not a new theorem
claimed by batch 22. It neither identifies that endpoint entropy with
our component/count entropy nor improves it to the needed little-o
rate. It explains why normalized spread alone cannot be used to remove
the rare-meeting normalization and produce a positive physical amplitude.

Our remaining `H_dense,count=o(log(1/delta_R))` concerns a different
likelihood: the original bulk component/count submeasure relative to
the original plane source law. BG observes throughout the bulk, while
MS uses the meeting-weighted four-endpoint law. Neither supplies a
Radon–Nikodym comparison to that plane reference, a bound on the dense
record entropy, or a positive full-lifetime surviving-pair covariance
jump. The retained batch-21 comparison can relate positive Schwartz
probe deficit scales once its hypotheses are adopted, but cannot
transfer observation sigma-fields or component laws.

All five original obligations therefore retain their open status.
The frozen own low-branching theorem and its all-tree-majorant
limitation require no amendment from this intake.
