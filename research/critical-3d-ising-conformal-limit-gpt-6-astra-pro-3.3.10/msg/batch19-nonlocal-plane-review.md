# Complete independent review of the nonlocal plane covariance metric

**Unit:** Ising 3.3.10. **Date:** 2026-10-12 UTC.  
**Reviewer:** `/root/stress_route`.  
**Role:** complete independent noncontributor mathematical review.  
**Decision:** **PASS at the manuscript's stated scope; no mandatory mathematical revision.**

The reviewed object is the whole frozen
[`work/plane-nonlocal-response.md`](../work/plane-nonlocal-response.md):

| Identity | Value |
|---|---|
| Bytes | 24,195 |
| LF count | 608 |
| Git blob SHA-1 | `4520412c463c7b4dac6747efb1d3660e10107d3a` |
| SHA-256 | `e77f0ede5e8dd8aa22f2b3a3ab2febe0e93f5f8dbcd9d17ffbe0445d45866e93` |

Every line of this frozen body was read, including every proof,
unnumbered qualification, example, source attribution and formation
paragraph. The actual display labels are NP1 through NP26; a routing
message mentioned NP27, but there is no NP27 in these frozen bytes. This
review covers the entire object, not a guessed extra equation.

Before this assignment, the reviewer had worked on an unrelated
current-Gram/OS source intake. The reviewer had heard that a new
nonlocal-plane candidate retained `tr(A G A)`, but had not seen its proof,
supplied a step, discussed its mechanism with its author, or participated
in its formation. The assigned frozen manuscript was first read after
the independent-review request. This is one noncontributor review; it
does not count prior source reviews or later author/root reception as
additional votes. No author file or peer file was modified.

## 1. What is accepted

For every finite-degree real squarefree polynomial of finitely many
plane spins, in any Gibbs state of the specified finite zero-field NN
interaction, NP4 proves

\[
 \operatorname{Var}W\ge\frac{\operatorname{sech}^2(6\beta)}{2d}
            \sum_iE(D_iW)^2.
\tag{R1}
\]

The derivative square stays under the actual interacting spin law. In
the pure pair sector this proves the ordinary pair-Gram comparison

\[
 \Gamma_E\succeq\frac{v_\beta}{4}H_E,
 \qquad
 \alpha^TH_E\alpha=\operatorname{tr}(A_\alpha G_S A_\alpha),
 \qquad v_\beta=\operatorname{sech}^2(6\beta).
\tag{R2}
\]

The retained `G_S` is the actual raw second-moment matrix in the general
Gibbs-state theorem; in the original spin-flip symmetric critical free
state it is the covariance. The manuscript makes this distinction
explicit. R2 is a real Loewner comparison on the actual signed pair
coefficient space. It is not a Loewner comparison with a Gaussian
quadratic product covariance.

The resulting signed dual estimate NP22 and its exact physical
zero-diagonal correction NP25 are correct. They provide a stronger
finite ordinary-projection criterion and a susceptibility-sensitive
dense example. They supply neither a positive response nor the original
bulk OS stress bound. The original complete scaling-limit problem
remains open.

## 2. Source reading and the dependency boundary

All owned paths below are relative to the same Ising 3.3.10 directory.
The exact owned identities were recomputed from the full local bytes.
Only the new review was written.

| Source | Identity | Actual reading and use |
|---|---|---|
| `work/plane-local-polynomial-response.md` (PL) | blob `4cb8d1d89e65e82b48406d5a9f982c8592dd6166`, 22,188 bytes / 527 LF | Entire body, with the initially clipped source ending separately recovered. PL17–19 and PL21–22 are the response-example inputs. The full local variance proof is a scope comparison, not a premise of R1. |
| `work/plane-pair-coercivity.md` (QR) | blob `a9567a4a5df502e379255cda5002241024ddaebe`, 17,386 bytes / 449 LF | Entire body. Its arbitrary-range Euclidean coefficient bound and its scope are compared with NP12–15; no QR step is needed for the new derivative theorem. |
| `work/moment-transfer.md` (M) | blob `7bb8d3ce97680dc8e090ef863e077c9bf85d811e`, 10,791 bytes / 250 LF | Entire body, including the actual all-label finite-current proof M10–13. This supports the PL19 response inequality being invoked. |
| `work/gaussian-gram-response.md` (GG) | blob `c76f36b4690670c1ac5b336ea7e867b38ff65cb5`, 28,218 bytes / 626 LF | In this continuous work chain LF1–240, 320–396 and 430–618 were read. The needed GKS coloring argument, same-mesh GG10 platform/MMS proof, exact unordered pair convention and existing OS Loewner failure were checked. The omitted portions and all of its remote ancestors are not claimed as a new full audit. |
| peer 3.3.7 `work/conditional-cumulant.md` (CC) | blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`, fixed commit `19160e9dede421565ba20ad4490b228bbfda5ea0` | Entire 475-LF body via overlapping reads. CC25–30 supply the old ordinary witness and nonnegative-coefficient Wick upper-variance context. CC14–16's full-plane conditional-product ancestry was not imported into NP. |
| peer 3.3.6 `work/batch28-range-tracked-plane-projection.md` (PV) | blob `94cc6f3b3690d1b07eac4194900b875fa3f1c322`, fixed commit `f448e5b75fcc51c72009b23e40c09a26c3532a05` | Entire returned body, including PV1–18 and all qualifications. PV14–17 already contain the ordinary projection interpretation and exact predictor error; the manuscript credits this correctly. |

The new coercivity and matrix algebra do not require an external
critical-point estimate. The illustrative sampled-source bound uses
the already stated original M0/MMS input through PL22/GG10. Its full
external MMS proof was not newly reviewed here. The required source
normalization, actual sampled mesh and geometric gap were explicitly
checked below; no near-critical theorem or exponent estimate is being
smuggled in under that citation.

## 3. The finite DLR and degree proof: NP2–NP10

### 3.1 The conditioning really is a product

For a finite selected set `I=S intersect P_c`, every physical NN edge
changes the plane checkerboard parity. Thus there is no interaction
edge with both endpoints in I. Conditioning on **all** spins in
`Z^3 without I`, rather than on the other plane spins only, gives the
finite DLR product kernel displayed in NP5. Each of the six actual
neighbors is fixed. This pays `|h_i|<=6 beta` and
`v_i=sech^2 h_i>=v_beta` uniformly in the exterior, state, support,
range and observable pair degree.

The theorem does not regard the unconditioned plane marginal as a
two-dimensional finite-range Gibbs measure. It also does not condition
on an infinite half-plane whose factorization might require a tail or
uniqueness statement. I is finite at every use, even if the finite set
grows later with the mesh. The DLR assertion holds for every Gibbs state
of the specified interaction, including nonextremal states.

### 3.2 Biased centered products and the derivative identity

Fix one exterior realization. All `m_i` and `v_i`, for i in I, are
constants under its product kernel. Centering `sigma_i=m_i+xi_i`
does not increase a polynomial's degree. Distinct squarefree centered
products are orthogonal because a vertex belonging to exactly one of
two different sets supplies a centered independent factor. Their norm
is the product of the corresponding v_i.

The half-difference derivative satisfies `D_i xi_i=1`. It does not
differentiate an m_j: every m_j here is measurable in the fixed
exterior, and the absence of physical edges inside I also makes this
clear directly. Consequently

\[
 \sum_{i\in I}v_iE[(D_iW)^2\mid\mathcal F_I]
 =\sum_{A\ne\varnothing}|A|c_A^2\prod_{j\in A}v_j
 \le d\operatorname{Var}(W\mid\mathcal F_I).
\tag{R3}
\]

This is the direction needed for the variance lower bound. It retains
cross terms that have already combined inside each c_A; it does not
declare every pair product independent. Replacing each v_i by its
uniform lower bound and using total variance proves NP8 separately
for both colors. Adding those two inequalities has `2 Var W` on the
left. Division by two gives exactly `v_beta/(2d)`, with no factor lost
or an impermissible sum of variances of separate restrictions.

### 3.3 Counterterms and the induction

NP9 follows by setting d=1. For NP10, apply R1, replace each derivative
second moment by its variance, and use the induction hypothesis at
degree d-1. Each original degree-d coefficient occurs in exactly d
different derivative polynomials. Hence the d cancels and the
constant is `(v_beta/2)^d`.

This argument retains arbitrary lower-degree counterterms in the same
W. It controls the **highest specified degree** and does not add the
squared coefficients of every degree. The stronger row-covariance
formula NP12 is separately stated for a pure pair polynomial, with
optional deterministic constants. It is not asserted for adding an
arbitrary linear counterterm in a non-spin-flip-symmetric Gibbs state.
The different scopes are consistently maintained.

The edge cases d=1, a polynomial of degree strictly below d, empty
selected color, constant W, and beta=0 all have the correct meanings.
There is no constant claimed uniform in unbounded d.

## 4. The ordinary pair metric and dense example: NP11–NP19

The convention `W_alpha=one-half sigma^T A_alpha sigma` counts each
unordered off-diagonal pair exactly once. Repeated pair occurrences
are aggregated, and physical diagonal spin products become constants.
The derivative is exactly the corresponding row of A applied to the
spin vector. Summing its actual second moments is therefore
`tr(A G_S A)`, proving NP12 directly from d=2 in R1.

The raw second-moment matrix is strictly positive: for any signed t,
`t^T G_S t=E(sum t_i sigma_i)^2>=Var(sum t_i sigma_i)` and NP9 gives
`G_S >= (v_beta/2) Id`. The mean has not been accidentally discarded in
the general Gibbs-state statement.

For H_E, a single pair is present in two derivatives and supplies its
diagonal entry 2. Two different pairs with a common endpoint supply
one cross covariance `G_S(j,k)`, since the two symmetric terms in
`alpha^T H_E alpha` already account for the factor two. Disjoint pairs
have no shared derivative and give zero. This reconstructs NP14.
Since `tr(A^2)=2 sum_e alpha_e^2`, the subsequent constants are

\[
 H_E\succeq v_\beta I,
 \qquad \Gamma_E\succeq\frac{v_\beta^2}{4}I.
\tag{R4}
\]

The former QR constant is at most
`(4^8/5^10) v_beta^2`, which is strictly less than `v_beta^2/4`.
Thus the stated Euclidean improvement is correct, while the main
additional information is the full actual row covariance in H_E.

For the complete pair sum, `A=11^T-I` satisfies
`A^2=(n-2)11^T+I`. Taking the trace against G_S gives exactly
`(n-2)V_S+n`, including the n diagonal spin moments. Multiplying by
four to pass from W to `M_S^2` gives NP17. No asymptotic susceptibility
law has been assumed.

For NP18, PL18 gives the literal reflected-source difference without a
full-plane product theorem. PL14 places the two relevant bond
covariances in the same interval `[0,t]`; reflection fixes the plane
query vertices, so their attachment upper bound is identical. Their
absolute difference is at most t, not necessarily 2t. This yields the
two terms in NP18 for signed sources after taking absolute source
coefficients. Coincident bulk labels give zero covariance and are
already legal in the all-label M12 argument.

There are `n(n-1)/2` pairs and each NP18 right side is at most
`2 f_* g_*`. The numerator in NP19 is consequently at most
`n(n-1) f_* g_*`. The variance lower bound has square root
`sqrt(v_beta) sqrt((n-2)V_S+n)/2`. Division gives the stated factor 2
in NP19. For n growing, its displayed order
`f_* g_* n/sqrt(chi_S)` is correct. The n=2 case remains covered by
the exact formula and is not subjected to that asymptotic shorthand.

PL21–22/GG10 preserve the same original sampled mesh and b_a.
The platform pair count bounds the sampled susceptibility; the fixed
normal separation allows the same MMS distance bound at every plane
endpoint. The compact bulk source has `O(a^-3)` sampled absolute
mass, giving `f_* g_*<=C M^2(a^3/|b_a|)^2` with no change to the source
normalization. That bound is a conditional example; NP does not infer
that macroscopic dense responses vanish from it alone.

## 5. The signed dual, factors and physical diagonal: NP20–NP25

### 5.1 The exact ordinary projection

In the finite centered pair basis, the covariance of Z with W_alpha is
`r^T alpha` and the variance is `alpha^T Gamma_E alpha`. Strict
positivity from R4 makes Gamma_E invertible for a nonempty collection.
Euclidean Cauchy–Schwarz after multiplying by `Gamma_E^(1/2)` proves
the exact supremum `r^T Gamma_E^(-1) r`; its normal equations are also
the ordinary orthogonal projection equations. The empty collection
and zero response vector are handled explicitly. The universal
`Var Z` upper bound follows from ordinary projection contraction.

Inverting the genuine quadratic-form inequality R2 gives
`Gamma_E^(-1) <= (4/v_beta) H_E^(-1)`. This does not invert an
entrywise attachment estimate. All signs in the actual response r
remain present in the resulting covector norm.

### 5.2 The Frobenius conversion

The embedding from pair coefficients to symmetric matrices has norm
squared `||A_alpha||_F^2=2||alpha||_2^2`. On the actual allowed
off-diagonal matrix subspace,

\[
 \langle A,T_E A\rangle_F=\operatorname{tr}(A G_S A),
 \qquad r^T\alpha=\frac12\langle R,A_\alpha\rangle_F.
\tag{R5}
\]

Thus maximizing the squared second expression divided by the first
gives exactly

\[
 r^TH_E^{-1}r=\frac14\langle R,T_E^{-1}R\rangle_F.
\tag{R6}
\]

Combining the 4 in NP20 with this one-quarter produces the `1/v_beta`
coefficient in NP22. There is no missing ordered-pair factor.
The positivity of T_E is at least `v_beta/2` in Frobenius norm, so
every inverse used here is legitimate at its fixed finite S.

If the actual response is at least epsilon, NP22 indeed forces the
metric to be at least `v_beta epsilon^2`. The reverse implication is
not available from this one-sided Gram floor, as the manuscript says.
Small right side suffices for the whole variance-normalized quadratic
supremum on that finite collection, even when the collection varies
with the mesh.

### 5.3 The sum spectrum and exact constraint correction

In an eigenbasis of G_S, `T_G` multiplies a matrix entry by
`(lambda_k+lambda_l)/2`; its inverse is the stated factor
`2/(lambda_k+lambda_l)`. The Frobenius sum includes all ordered
entries in that auxiliary space. These are eigenvalue sums, not a
Gaussian product spectrum. The physical zero-diagonal condition does
not generally survive that eigenbasis change.

For its proper implementation, Q in NP24 is positive definite because
the diagonal embedding is injective and `T_G^(-1)` is strictly
positive. Put

\[
 A_*=T_G^{-1}(R-DQ^{-1}b).
\]

Then `diag(A_*)=b-QQ^(-1)b=0`, while applying the physical off-diagonal
projection to `T_G A_*` gives R. This proves that A_* is the inverse of
the compressed operator applied to R. Pairing with R gives the exact
nonnegative subtraction in NP25. The formula uses the physical
diagonal embedding, not the diagonal in the eigenbasis of G_S.

The two-site check also agrees: on a physical off-diagonal matrix,
the compressed operator is the identity. The exact metric is `2r^2`;
the unrestricted metric is `2r^2/(1-g^2)`; their difference is
`2g^2r^2/(1-g^2)`. Strict positivity of G_S ensures `|g|<1`.
For a smaller pair collection NP21 remains the exact compression;
dropping its additional support constraints only increases the
variational upper bound. Equality NP25 is correctly restricted to
the complete distinct-pair collection.

## 6. Infinite state, prediction and the OS limit

All coercivity arguments work directly with finite conditional sets in
the actual infinite Gibbs state. They require no new infinite-volume
current law. Every derivative, matrix and inverse is finite. There is
no asserted bounded inverse for a covariance operator on the entire
infinite plane.

For the plane conditional expectation v in NP26, existence and
`Pi_E v=Pi_E Z` are ordinary conditional-expectation facts. The finite
pair space is measurable in the full plane sigma-field, and Pythagoras
therefore proves the exact approximation error. This step does not
need reflection-conditionally independent open halves. It also does
not bound the full predictor norm from a bound on one projection.

The manuscript correctly declines to exchange fixed-mesh exhaustion
with a uniform approximation statement as a tends to zero. Higher
spin-degree nonlinear functions are not contained in the quadratic
supremum. An actual full-plane conditional-covariance interpretation
would still need CC's separately identified conditional-product input.

The original separated-cap OS form has different cross-reflection
moments. Although a site reflection fixes literal boundary-plane
functions, this fact alone supplies no isometry from arbitrary bulk
OS vectors to those functions. The finite conditional variance proof
cannot be used as a lower bound on a bulk OS norm. NP makes no such
claim and does not assert that its ordinary matrix is GG's reflected
matrix. The new right side also does not contain the original signed
stress vector or its source derivatives.

## 7. Overlap, decision and provenance

QR had already removed the observable's range and pair-degree
restriction from a Euclidean coefficient lower bound. PL had already
retained an entire mixed polynomial at fixed geometric range. PV had
already given the ordinary projection and exact predictor error; CC
had already given an ordinary variational witness and a Wick upper
variance for nonnegative coefficients. These are accurately credited.

The accepted increment is the two-color actual-derivative inequality,
the stronger row-covariance pair metric and its exact signed dual with
physical diagonal correction. NP does not claim arbitrary signed
Gaussian covariance domination, positivity of a fourth-deficit
matrix, a coefficient-square sum over all mixed degrees, or a
non-Gaussian/conformal limit.

No blocking error was found in the complete frozen manuscript. No
mandatory change to its proof or stated quantifiers is requested.
This PASS supplies one independent noncontributor mathematical review
of the exact object identified above. It does not independently
recertify every external or peer ancestor, or authorize converting a
conditional criterion into a solved original estimate.

All checking here was analytical. The only Python invocation used
`uv run` to read bytes, compute identities and list equation tags.
No simulation, mathematical search, enumerative test or rerun of an
old checker was needed. Only this assigned review file was written
after the review request. The author's entire frozen manuscript
remained untouched.
