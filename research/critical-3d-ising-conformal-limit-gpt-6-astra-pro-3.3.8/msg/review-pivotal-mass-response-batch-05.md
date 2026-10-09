# Nonauthor review of pivotal interface mass and boundary precision

Unit **Ising 3.3.8**, batch 05. Reviewer: curvature05.
Review date: 2026-10-09 UTC.

**Verdict: PASS.** The complete author-frozen manuscript
[pivotal-mass-response-batch-05.md](../work/pivotal-mass-response-batch-05.md)
was read, and PM1--PM30 were independently reconstructed. Its verified
SHA256 is
c0dc4794d8c35ecfec486be63de5a403d401c1aa95454fe177ca104e507a1e04
(24,993 bytes, 517 LF lines). No mathematical repair is required.

The reviewer did not develop PM's cross-covariance, pivotal, matrix
regression, precision, or resolvent arguments. Root's contribution to PM27
and the author's subsequent PM28--PM29 are explicitly treated as authored
results requiring this review. Root's contributor check is not counted as
the independent review. The reviewer's separate two-point center manuscript
is not an input to PM.

The repository AGENTS.md and the unit's three complete input documents were
read for this batch. The full CL04 manuscript and its complete nonauthor
review were also read before PM. No other unit was modified.

## 1. Conditional means, invertibility, and the compensation matrix

For a fixed actual external boundary tau, revealing the local geometry
determines the spin of each component that reaches that boundary. An
interior component that avoids it has an independent fair color. Thus b
is exactly E[sigma_C | tau, omega], and beta is its conditional expectation
with all original spins fixed. Both have the generally nonzero mean
m^tau. This remains true with mixed boundary signs; incompatible observed
colors simply have zero joint probability.

With X=sigma_C-m^tau, U=b-m^tau and V=beta-m^tau,
\[
 V=E[U\mid\sigma],\qquad
 U=E[X\mid\tau,\omega].
\]
Consequently,
\[
 E[XV^{\mathsf T}]
 =E[XU^{\mathsf T}]
 =E[UU^{\mathsf T}]=J.
\]
The centering is essential and is included in PM5. No unconditional
zero-mean shortcut is used inside a fixed mixed boundary law.

The claimed finite-site invertibility in PM4 also has the stated proof.
For each bond configuration, the hidden-cluster matrix is a direct sum of
all-ones blocks. Subtracting the diagonal indicators of hidden singletons
leaves only the non-singleton all-ones blocks, hence a PSD matrix. Given
all spins, closing the edges incident to x has probability at least
the product of their 1-p_e factors, whether each edge is active or inactive.
It follows that
\[
 K^\tau\succeq\operatorname{diag}
 \left(\prod_{e\ni x}(1-p_e)\right)\succ0.
\]
This does not incorrectly infer a matrix lower bound just from its
diagonal entries: the singleton block decomposition supplies the matrix
order first. The nonempty cubic cells under discussion have r>=2.

Using Q=K+J and H=J-B, the two residual covariances are
\[
 \operatorname{Cov}(X-V)=Q-2J+H=K-B,
\]
\[
 \operatorname{Cov}(X-2V)=Q-4J+4H=Q-4B.
\]
Thus PM6--PM7 have the correct factors and directions. The stronger
regression residual gives
\[
 H-JQ^{-1}J\succeq0,\qquad
 B\preceq K-KQ^{-1}K.
\]
The expansion
\[
 (Q-K)Q^{-1}(Q-K)=Q-2K+KQ^{-1}K
\]
does not require commuting matrices. This checks PM8.

For a compressed source vector, a null direction of Q annihilates X
almost surely and therefore annihilates its conditional expectations U
and V. All relevant covariance ranges lie in ran Q. Restriction to that
range justifies Q^\dagger in PM9; a pseudoinverse has not been introduced
without its range condition.

The scalar bound PM10 follows from the same regression on a single
source:
\[
 b_a\le j_a-j_a^2/q_a=k_a j_a/(k_a+j_a).
\]
It is weaker than the full matrix regression in general, as stated.
All zero-source cases vanish and are excluded from divisions by q_a.

## 2. Unsigned interface vectors and the internal-edge color factor

On a frozen spin configuration, an active edge can change b only when
its two components are distinct and exactly one already reaches the
observed boundary. In that case the increment is the newly revealed
component's indicator vector times the common endpoint spin. This
verifies the complete case distinction preceding PM13, including the
zero cases when both components are hidden or both observed.

For an active Bernoulli p_e coordinate, its standardized centered
variable has unit variance, and these variables are mutually
orthogonal. The coefficient of b is
\[
 \sqrt{p_e(1-p_e)}\,\sigma_u\,i_e.
\]
Its matrix outer product removes the common sign. Bessel's inequality
therefore gives PM13 as a lower bound on B. No Efron--Stein inequality
is used with the wrong direction.

The next step is especially relevant for mixed tau. The vector i_e in
PM14 is the expected **unsigned** indicator vector M_e. It is not the
signed mean of Delta_e b. Requiring the actual edge coin to be closed
contributes 1-p_e while all spins are held fixed. Given the resulting
geometry and tau, one endpoint cluster is hidden and the other has an
observed color. The hidden color matches the latter with probability
one half, independently of the hidden-cluster membership vector.
Thus, coordinate by coordinate,
\[
 (1-p_e)E[{\bf1}_{\rm agree}i_e\mid\tau]
 =\tfrac12 z_e^\tau.
\]

If this calculation had instead averaged the signed edge coefficient,
a boundary edge would retain tau_v and could cancel after annealing.
PM14 avoids that error by removing the endpoint sign before the
weighted Cauchy--Schwarz step. The checker independently implements
exactly that removal by multiplying its signed coin coefficient by
sigma_u.

For an arbitrary real test vector a, weighted scalar
Cauchy--Schwarz gives
\[
 E[{\bf1}_{\rm agree}(a^{\mathsf T}i_e)^2\mid\tau]
 \ge
 \frac{(a^{\mathsf T}E[{\bf1}_{\rm agree}i_e\mid\tau])^2}
 {\pi_e^\tau}.
\]
Hence the matrix inequality in PM15 follows, with coefficient
p_e/[4(1-p_e)pi_e^tau]. The conditional agreement probability is
retained, and no bulk zero-field agreement probability is substituted
at this conditional stage.

For a boundary-crossing edge, its outer endpoint is observed already.
The hidden component next to it is exactly the one counted by the
column K^\tau(u,x), proving PM16. For an internal edge, PM11 correctly
retains whichever endpoint component is hidden. A connection through
the exterior cannot invalidate the local description: any path from
an interior point to the grid has a first hit in the external
nearest-neighbor boundary.

## 3. Precision and boundary response

The boundary-edge subset of the full Gram matrix is
K^\tau D^\tau K^\tau, with actual multiplicity at an inner edge or
corner vertex. Congruence by the now justified K^{-1} gives
\[
 (K^\tau)^{-1}-(Q^\tau)^{-1}\succeq D^\tau.
\]
This is PM18 and has the correct order. Inverting the positive matrices
reverses that order:
\[
 K^\tau\preceq((Q^\tau)^{-1}+D^\tau)^{-1}.
\]
Subtracting from Q^\tau gives the geometry lower bound in PM19.
No sign for individual entries of a precision matrix is needed.

The Woodbury expression PM20 is correct. It restricts the inverse of
the diagonal boundary penalty to the inner boundary I, where its
entries are positive. It does not invert the zero entries in the
deep cell interior. Pairing this expression with a and applying
Cauchy--Schwarz in the positive matrix
(D_I^\tau)^{-1}+Q^\tau_{I,I} gives PM21 for every w. The sole zero
denominator case is w=0, correctly interpreted as a zero contribution.

This provides a lower bound on geometry variance in terms of an
actual conditional boundary response involving Q. It is not already
a critical lower bound on that response.

## 4. Annealed matrices and the contact-mass inequality

The annealed argument uses the conditionally centered vectors
\[
 \sigma_C-E[\sigma_C\mid\mathcal F_r],\quad
 b-E[\sigma_C\mid\mathcal F_r],\quad
 \beta-E[\sigma_C\mid\mathcal F_r].
\]
Their covariances are exactly bar Q, bar J and bar H, and their
cross covariance is bar J. Thus the regression proof can be repeated
on the full original probability space. This establishes PM22 with
the inverse of bar Q. It does not average the conditional inverse
Q^{-1}.

Likewise, applying weighted Cauchy--Schwarz to the unsigned pivotal
vector on the full joint law gives PM23 using the actual annealed
agreement probability pi_e. At this stage the original homogeneous
critical cubic symmetry does give the common value pi_c. Boundary
columns are the annealed columns of bar K, yielding PM24 by a new
congruence argument. There is no exchange of expectation with
inversion, and no replacement of E[KDK] by a product of averages.

In PM25, all quantities use the same period-volume r^3. Dividing
the scalar regression bound by r^3 gives exactly
\[
 b_r\le
 \frac{\mathfrak m_r g_r}{\mathfrak m_r+g_r}.
\]
The all-edge Gram is precisely the displayed pivotal energy because
the sum of a vector z_e over interior sites is the expected mass of
the hidden component adjacent to an observed component. Hidden
components are entire original FK clusters confined to C_r; the
other component's first grid hit is the same event in the finite
local graph.

The arithmetic-geometric mean bound gives the further m_r/4
estimate. Finite energy supplies a strictly positive boundary term,
while the scalar harmonic bound is strictly below mathfrak m_r for
finite g_r. The denominator in PM26 is therefore positive. Its two
rearrangements are correct:
\[
 g_r\ge
 \frac{\mathcal E_r^{\rm piv}\mathfrak m_r}
 {\mathfrak m_r-\mathcal E_r^{\rm piv}},\qquad
 g_r/m_r\ge\mathcal E_r^{\rm piv}/\mathfrak m_r.
\]
They do not assert asymptotic positivity of the energy ratio. The
old boundary trace is recovered by discarding the nonnegative
internal-edge terms; the new scalar object retains those terms.

## 5. Original covariance and optimal linear boundary prediction

The complete PM27--PM30 corollaries were included in this review.
They are not certified only by the new finite checker.

In the original zero-field state,
\[
 \bar Q\preceq G_C
\]
is conditional total covariance. Combining its inverse-order
consequence with PM24 gives
\[
 \bar K^{-1}\succeq G_C^{-1}+D_r,
\]
and hence PM27. This is an upper bound on bar K. It cannot be
reversed to furnish a lower bound on confined mass.

For PM28, the finite spin marginal on C union O has full support
by finite energy. Its covariance is therefore positive definite:
a nonzero linear spin function cannot be constant on all finite
spin configurations. Thus G_{O,O} and the Schur complement T_C
are invertible.

For each real source on C, the conditional expectation given
sigma_O minimizes squared prediction error. Its error cannot exceed
that of the optimal linear predictor based on sigma_O. This gives
\[
 \bar Q\preceq
 T_C=G_{C,C}-G_{C,O}G_{O,O}^{-1}G_{O,C}.
\]
The nearest-neighbor DLR property identifies the full-grid
conditional mean on C with this finite-outer-boundary conditional
mean. The two inverse-order steps now give both inequalities in
PM29. Neither G_C nor T_C is a covariance in an isolated free cell.

Finally,
\[
 G_C-\bar K
 =\operatorname{Cov}(E[\sigma_C\mid\mathcal F_r])+\bar J.
\]
Equivalently, in the ordinary zero-field FK color representation it
is the covariance contribution of clusters hitting the grid.
Consequently PM30 bounds that total escaping-cluster contribution,
which includes prediction variance. It does not lower-bound bar J
or g_r alone. The manuscript states this distinction correctly.

## 6. Complete finite calibration read, with no rerun

The entire new checker and its entire saved result were read:

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| check_pivotal_precision.py | 10,850 | a2cc0687081fbb3f64023727e3dd33e50b82ccd63f755da4af43d89c5daa56e6 |
| pivotal-precision-result.json | 14,140 | 16dbd82a4beefe8a97318b49e51468f10e8ad7293c231df81d550f37371a5c6d |

The saved output records 2,234 exact rational assertions. Its
script hash matches the file read for this review.

For each compatible bond/color configuration, the enumerated joint
weight is the product of p_e on open edges and 1-p_e on closed
edges. Summing over independent cluster colors supplies the
correct factor 2 per cluster. Thus the spin marginal is the
ferromagnetic Ising marginal with p_e=1-exp(-2K_e), and conditioning
on all spins leaves the required independent active coins.

The code computes beta under the full spin configuration, then
constructs covariances separately for each observed boundary sign
pattern. This includes the nonzero mixed-boundary means. Its
unsigned i_e is recovered by multiplying the signed coin inner
product by sigma_u and dividing by p_e(1-p_e), which checks the
sign issue identified in Section 2 above. Conditional agreement
probabilities are computed from each actual record.

The code constructs the all-edge Gram and boundary diagonal from
those records, tests every principal minor of the new PSD
differences, and computes conditional and annealed inverses at
their respective stages. The annealed record explicitly averages
Q,K,B, z_e and pi_e before constructing its new Gram and inverses.
The homogeneous and inhomogeneous paths, inhomogeneous square and
inhomogeneous ladder provide 18 conditional or annealed records;
the saved strict comparison between full and boundary-only energy
holds in each. That finite strictness is not extrapolated to an
asymptotic critical statement.

No discrepancy requiring a new execution was found. The checker
was not rerun, and no old test suite was rerun. The proof of PM27--PM30
is the analytic regression and inverse-order argument reviewed in
Section 5, not a claim of additional numerical coverage.

## 7. Source scope, unchanged proof, and final judgment

The inherited CL04 proof read here is its final 17,823-byte body,
SHA256
b5a6eb0bf4ec7a0a7de7395bf0834b54f5129db01fcda5e60756bb923bf4c0cf.
Its complete 8,752-byte review has SHA256
29be5433ad3cb2be0eca574a647c3de54b651d59e6da587d0ca730d0a898287d.
The review records the previous one-byte typesetting correction
and its reverse-hash check; this review does not relabel that as
a new mathematical re-verification.

The fresh peer texts listed in PM Section 8 are author-read scope
comparisons, not premises of PM1--PM30. This reviewer did not repeat
their full ancestry. The finite Edwards--Sokal dictionary,
conditional expectations, weighted Cauchy--Schwarz, and matrix
steps actually used by PM have been reconstructed above. There
is no new primary-source critical exponent input to audit here.

No edit was made to the frozen PM proof, checker, or result.
There is consequently no revision hash chain for this review:
the PASS applies to the exact author hash stated at its beginning.

The new native claims are supported within their stated scope:
the two-stage color/coin compensation, internal-interface Gram
budget, boundary precision cost, separately annealed resolvent
comparison, and the nonlinear mass tradeoff. They give neither
critical contact-mass growth nor a physical-dilation contraction.
The manuscript correctly retains the fixed pure-power and full
conformal-limit problem as open.
