# The complete original-target cubic budget at every small strength

Research date: 2026-10-08 (Asia/Shanghai). Unit **Ising 3.3.1**.

The [new UB proof](../work/all-strength-original-target-cubic-budget.md)
and [complete independent review](../work/review-all-strength-original-target-cubic-budget.md)
remove the strength cutoff from the newer peer Binder-sensitive cubic
estimate. They also give a fixed positive compact-target version in
the unchanged original Gaussian bulk observation mask. The true
target variance is retained throughout.

Before this batch was published, peer [73ca709](https://github.com/TheorySwampland/ising-model/commit/73ca70965e348c913d0c0a171b408850c8f5e9bb)
already published the same-Gaussian all-strength combination, explicitly
crediting our FB input and its own BCU. The [concurrent source intake](../input/peer-audits/73ca709-strength-uniform-cubic-intake.md)
records a complete read of that new proof/review. The present batch also
proves the actual compact-target extension; it makes no priority claim
for the already published Gaussian combination. Frozen proof bytes
remain unchanged.

The [original problem](../input/problem.md) remains unchanged. **All
O1–O5 are open:** a fixed pure-power normalization, the prescribed full
field/moment convergence, non-Gaussianity of that limit, the complete
OS requirements and full conformal covariance.

## 1. New statement with the original experiment intact

Let g_N(x)=exp(-|x|^2/(2N^2)), lambda_N=E[M_g sigma_0], and
keep exactly the independent probabilities

\[
\pi_x=\frac{\alpha g_N(x)/\lambda_N}{1+\alpha g_N(x)/\lambda_N}.
\]

The target is either M_g or M_f=sum f(x/N)sigma_x for one fixed
nonzero nonnegative compact smooth f. For a compact target the mask
still uses g and lambda_N. Put V_f=E M_f^2 and
delta_f=-kappa_4(M_f)/(2V_f^2). The gain Delta_f is the complete
degree-at-most-three projection energy minus the complete linear
projection energy, averaged over the original mask, with arbitrary
mask-dependent coefficients and all absence flags retained.

On the deterministic unbounded set R of strict records of the original
chi_n/n^(4/3), the result is

\[
\boxed{\quad
0\le\frac{\Delta^f_{N,\alpha}}{\alpha^3V_{f,N}}
\le C_f\bigl(\delta_{f,N}^{8/13}+N^{-1/2}\bigr),
\qquad N\in\mathcal R,\quad N\ge N_f,\quad0<\alpha\le\alpha_0.
\quad}
\]

The constants and the scale threshold are independent of alpha in
that whole interval. Alpha may be fixed or tend to zero at any rate.
The result does not assign positive density to R or intersect it with
an independently prescribed branch. It is not a full-real-scale theorem.

## 2. How the stronger peer result is used

The [BCU proof at995e325](https://github.com/TheorySwampland/ising-model/blob/995e3259167d8cbda3e8b6b28ae0d73178d0737a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/binder-sensitive-full-mask-cubic.md)
already supplies the original Gaussian target's same-source spatial
8/13 interpolation and the separate four-label square budget. It also
accounts for every outside and inside Bernoulli regression collision.
Its published theorem allows N/lambda_N<=alpha<=alpha0. We fully
read its current author, complete non-author review and source audit,
then independently reconstructed the used spatial and regression steps.
The [source record](../input/sources/all-strength-original-target-cubic-budget.json)
keeps that credit and the inherited primary-source boundaries explicit.
Its historical995e325 author is now preserved byte-for-byte in an
[own archive](../input/peer-audits/binder-cubic-995-source.txt), because
the current peer file has gained a successor pointer. Its old commit
and peer path remain explicit under origin; the newer peer checkout
is preserved unchanged. The stated older strength floor describes
that fixed995e325 theorem, while the subsequent FA theorem removes it.

The BCU proof's good-mask estimate already has the form

\[
C\left[(1+\alpha^2)\delta_g^{8/13}
       +\alpha\lambda/W+(N/\lambda)^2\right].
\]

Its strength lower bound is needed for the older bad-mask term
W/(alpha^2 lambda) exp(-cN^(1/12)). The previously published
[FB factorial remainder](../work/full-mask-far-row-factorial-budget.md)
replaces that term with

\[
P(\mathsf G^c)\le C\alpha^3\varepsilon_N,
\quad\varepsilon_N\le
C[N^{-1/2}+N^{11/6}e^{-cN^{1/12}}].
\]

Since each mask's cubic gain is bounded by its actual target variance,
the bad contribution divided by alpha^3 V_f is at most C epsilon_N
for every small positive alpha. None of the good-mask terms is dropped.
Their two sampling terms are bounded by C/N and C N^(-2/3); the
remaining total error is C N^(-1/2).

This updates the earlier coarse FC repeated-index budget using BCU's
newer complete response proof. The frozen earlier FB theorem is not
rewritten, and its all-real arbitrary-target scope remains distinct
from the present selected-scale statement.

## 3. The compact target requires a new residual calculation

For a fixed nonnegative compact f, one has f<=A_f g pointwise.
The nonnegative labelled fourth kernel therefore gives U_f<=A_f U_g,
and the covariance gives F_f<=A_f lambda. On the same original good
mask, the actual signed regression vector obeys

\[
|b_f|\le(I-C_B)^{-1}(F_f)_B,
\qquad\|b_f\|_\infty\le A_f\lambda/(1-q_0).
\]

For each distinct triple S, its exact response is

\[
r^f_S=-U_f(S)+\sum_{\ell\in B}(b_f)_\ell U(\ell,S).
\]

The complete Schur formula and the original mask average then bound
the four contributions by

| Contribution | Actual unnormalized budget |
|---|---|
| Target fourth kernel | C_f alpha^3 V_g delta_g^(8/13) |
| Outside regression mean squared | C_f alpha^5 V_g delta_g^(8/13) |
| Repeated outside regression index | C_f alpha^4 lambda^2 |
| Regression index already in the triple | C_f alpha^3 WN^2/lambda |

The repeated outside index retains one selection probability, and
the inside index uses U(i,i,j,k)=2G(i-j)G(i-k). Goodness is removed
only after forming a nonnegative deterministic envelope. There is
no claim that orthogonal projection increments are monotone under
positive source domination.

The proved MS variance comparison gives V_f comparable to V_g.
The proved PC2 scalar inequality D_g<=C_f D_f gives
delta_g<=C_f delta_f, with the squared variance ratio retained before
it is absorbed into a constant. These convert the preceding calculation
to the original compact target's variance and defect, while keeping
its observation experiment unchanged.

## 4. What would close an amplitude implication

If one independently proves

\[
\Delta^f_{N_j,\alpha_j}/(\alpha_j^3V_{f,N_j})\ge b>0
\]

on the same sufficiently large records, the new bound forces
delta_f,N_j>=(b/(2C_f))^(13/8). No lower strength restriction and no
vanishing-strength hypothesis is needed for this implication.
**The positive gain input remains unproved.** For the Gaussian target,
the existing trial lower bound proportional to alpha^3 delta_g^2
is compatible with the new upper bound when delta_g tends to zero;
the two do not give a contradiction.

The active [ordinary-fold common-record criterion](ordinary-fold-transport-2026-10-08.md)
still requires a positive original-variance collective Gamma.
There is no newly proved comparison sending the gain above to that
allocation/FK connector. The distinct dense count-entropy challenger
still keeps its original reference and requires its separate physical
or reflected gap. Neither is replaced by this upper-bound refinement.

The [AB interface](../work/d8e193-all-degree-schur-intake-and-budget.md)
continues to identify the higher-degree posterior gap. A separate
fifth-layer exploration has isolated a six-point main term and a
complete cubic-regression correction; until independently reviewed
and published, it is not a premise of this theorem. In particular
complete cubic control is not complete nonlinear posterior control.

## 5. Verified preceding batch and restart boundary

The preceding publication is
[0d8319c926cf651c90d84d506d61cc55bd54e430](https://github.com/TheorySwampland/ising-model/commit/0d8319c926cf651c90d84d506d61cc55bd54e430),
parent3fe5fbdc85b1517cf2d226b3438141f6e4cc94df,
tree5ac15ddaa9caf878d50b8bd8a79098ece2a6603b.
All **19 changed own files** were read back at that immutable commit
with exact content and blob equality. All **1948 outside-unit
blob/mode entries** match the immediate parent. Local sync ended clean.

The unchanged artifact gate passed827 indexed files,131 claims,
37 sources,46 records,213 dependency paths,208 pins and1853 local
links in355 Markdown files, with13 negative controls and46 available
members of10 recovery groups. These checks verify declared artifacts;
they neither certify analytic proofs nor completeness of declarations.

The [bounded ninth publication review](../input/peer-audits/review-ninth-degree-publication.md)
and [its final19 bindings](../input/peer-audits/review-ninth-degree-publication.json)
record one corrected source commit/URL and the exact archival of
two94a540d peer sources before preserving their newer remote files.
The mathematical manuscripts were unchanged. The reviewer explicitly
performed an editorial/provenance assessment, separate from the full
AB mathematical review and the bounded peer mathematical intake.

The introducing commit identifies this every-strength batch; the
explicit [machine-readable receipt](uniform-original-target-cubic-2026-10-08.json)
belongs to the preceding0d8319c publication. The
[recovery guide](recovery-publication-2026-10-07.md) continues to retain
the user-named a610a386 and041d614c and the qualified missing history.
All other units and repository instructions remain read-only. The
original non-Gaussian conformal-limit problem remains unresolved.
