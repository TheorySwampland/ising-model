# Complete nonauthor review of the adaptive observation budget

Unit **Ising 3.3.8**, batch 08. Date: 2026-10-09 UTC.
Reviewer: **response08**. Manuscript authors: **capacity08 and root**.

**Decision: PASS for CR1--CR41 with the displayed source, algorithm,
and query-budget hypotheses.** No mandatory mathematical correction was
needed. This is a complete nonauthor review of the frozen new manuscript,
including its stopping-time passage, finite-block convolution argument,
nonlinear recovery obstruction, and actual physical-source response.
The reviewer did not contribute to that manuscript before its freeze.
Work by this reviewer on the separate PR08 physical-response manuscript
does not make this an independent review of PR08.

## 1. Frozen object and exact read scope

The accepted object is
[capacity-record-batch-08.md](../work/capacity-record-batch-08.md):

- 29,349 bytes / 688 LF;
- SHA256 `489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b`;
- Git blob `eac5731fcb202449c40567d92f5c63c61cf6dfb1`.

The complete manuscript and complete
[attempt record](capacity-attempts-batch-08.md) were read. The latter
was 12,638 bytes / 246 LF, SHA256
`737fa2c3d2b8fa5b2d974563d4ea6bd62690da8149cb4b4c00177df88a12cdb6`,
blob `18b465ce5c7f1adb6670ce4203cf9881b1775e0e` at this check.
The attempt record is author provenance, not another independent vote.
The root AGENTS.md and this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely earlier in this branch. AGENTS2.md
was not read. No peer unit or frozen source was changed.

For CR41 the complete SP07 proof and complete nonauthor review were read.
The complete HG07 proof had already been read in this batch, and its
complete nonauthor review was read for this audit. The inherited
reference-normalizer comparison is also an explicit premise of the
already completely read RE07 proof and review. The entire older ancestry
of that comparison was not audited again without a new issue.

| Local predecessor | Bytes / LF | SHA256 |
| --- | --- | --- |
| SP07 proof | 12,997 / 338 | `ac86b491206b0530d899ff1cd9659d9c8f38b9557ac8476be3a8bf64d22a56fe` |
| SP07 nonauthor review | 9,197 / 188 | `5331649b20d3b011363bc9c8773bb32cb58180c3f82b41557c78991469524fb6` |
| HG07 proof | 29,574 / 757 | `59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61` |
| HG07 nonauthor review | 22,007 / 445 | `c7c2903d8e8d23fda06909868b07a65f2adf64c0b125b5da06c056854cc6111f` |

The lower query bounds CR1--CR40 do not depend on HG's flow energy,
SP's particular predictor, an FK cluster comparison, or a conditional
Gaussian-domination assertion. This review does not adopt the author's
uncompleted periodic point-capacity or line-capacity candidates.

## 2. Mixed finite pins and the original critical law

The source is always a real summable function on the original infinite
lattice. Its spin sum is bounded, so its exponential tilt and directional
derivatives exist without an infinite uniform-field construction. At a
fixed finite pin event, free-box conditional expectations converge by
ratios of bounded cylinder expectations, since finite energy makes every
pin atom strictly positive in the limiting state.

In each finite box, conditioning on the pins preserves every crossing
interaction as a field on the unpinned endpoint. Those fields can have
either sign. The arbitrary-real-field form of Ding--Song--Sun applies
to that exact remaining finite graph. Its zero-field covariance is then
bounded by the zero-field covariance in the original lattice through
ferromagnetic domain monotonicity. Finite source truncations converge
uniformly in the spin configuration. This pays CR2 for the actual
conditional law, without identifying it with a free punctured-lattice
law or assuming positive-field matrix domination.

The primary source checked in this branch is
[Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3):
model (1.1), Theorem 1.1, Corollary 1.3, the boundary-field interpretation,
Remark 1.4, and both complete Section 3 deductions of Corollary 1.3.
The full two-parameter induction is cited theorem input rather than a
fresh proof by this reviewer. No high-temperature mixing conclusion is
used at criticality.

Applying the covariance inequality term by term to a signed direction
charges its absolute coefficients, giving exactly CR3--CR4. The DLR
single-site field is bounded by \(6\beta_c+\|h\|_\infty\), even after
conditioning on any smaller finite record. Averaging its conditional
mean therefore preserves the variance lower bound in CR5. This lower
bound concerns one Bernoulli variable; it is not a conditional block
susceptibility lower bound.

For Bernoulli parameters, \(\log t\le t-1\) gives
\(D(p\Vert q)\le(p-q)^2/[q(1-q)]\). The source-line mean increment
contributes a factor \(1/2\), and the Bernoulli variance denominator
contributes a factor \(1/4\). They cancel, leaving exactly the constant
\(\cosh^2(6\beta_c+H)\) in CR8. The one-query Fisher formula CR9 has
the same normalization. Both use the same pins under the two parameters.

## 3. Adaptive histories, stopping, and the complete information chain

The algorithm's rule is independent of the unknown source parameter and
sees only the seed and previously queried spins. At a fixed seed and
feasible finite history, the event is precisely the list of revealed
spin values; a selected location is already a function of that history.
No extra event concerning an unseen spin has entered its likelihood.
The stopping decision and repeated queries likewise supply no additional
source-dependent factor. The standard Borel transcript includes the
seed, so unrecorded algorithmic randomness cannot hide such a factor.

These facts make the finite chain rule a sum of CR8 costs at the actual
first-source history distribution. In particular the expectation in
CR10 is under \(\mu_h\), not under the comparison source or a zero-field
history distribution. Interchanging the two parameters changes that
expectation as it should.

For the passage to a whole countable transcript, the full spin-space
likelihood ratio is bounded between
\(e^{-2\|h-k\|_1}\) and \(e^{2\|h-k\|_1}\).
The finite-transcript likelihoods are its conditional expectations under
the second source. Their bounded martingale limit is the full transcript
likelihood, and dominated convergence applies to \(z\log z\). The
nonnegative query charges converge by monotone convergence. This pays
CR10 even when the stopping time can be infinite, with a possibly infinite
right side, and also permits a finite weighted cost with infinitely many
queries. No finite expected stopping time is needed for that identity.

For Fisher information, the derivative of the observed likelihood is
the conditional expectation of the centered full score. The score is
bounded at each fixed summable direction. Its conditional expectations
form an \(L^2\) martingale, starting at zero because the seed is
independent. On a fresh binary query the martingale increment is
exactly the centered spin times its conditional covariance with the
source, divided by its conditional variance. Orthogonality of these
martingale increments gives the equality in CR15 and its countable
limit. CR2 and CR5 then bound each term. This is orthogonality of the
actual score martingale, not independence of the queried Ising spins.

## 4. Uniform spatial response from original block covariances

The finite-block argument provides a self-contained uniform convolution
estimate and does not assume a pointwise radial power law for \(G\).
The block variance formula counts each displacement with its exact
overlap multiplicity. Its central \(\ell^\infty\) box therefore bounds
\((kn+1)^3\chi_{kn}\) from below. Containing the larger block in a cube
partitioned into \((2k)^3\) translates of a side-\(n+1\) block, then
using covariance Cauchy--Schwarz, gives the squared block-count factor
\((2k)^6\). Dividing the two bounds gives the stated safe constant
\(512 k^3\) in CR19. No finite-volume Ising law is substituted in this
partition: every block sum has the same infinite original law.

The autocorrelation of the cube indicator is nonnegative, at most one,
at least \(1/8\) on its central side box, and supported on the doubled
box. Its convolution with \(G\) is an original covariance between two
translated block sums divided by the block volume. Cauchy--Schwarz
bounds it uniformly over the translation by the zero-translation
variance. This proves CR21 without assuming that an arbitrary translated
box sum of \(G\) is maximized at the origin.

Decomposing a Schwartz envelope into dyadic boxes, using CR19 on the
integer-rounded radii and CR21 at every center, yields a series with
terms proportional to \(2^{(3-s)j}\). The explicit hypothesis \(s>3\)
is sufficient. Integer centers first and a bounded adjustment for a real
center pay the stated all-real-scale and translated versions of CR22.
Summing the source's absolute coefficients then gives CR23. With the
inherited fixed reference comparison, the response-square bound becomes
\(C\chi_{\lfloor L\rfloor}/L^3=C/\mathcal N_L\), exactly as required
for CR26. All query locations, including distant or adaptively selected
ones, are covered by this supremum estimate.

## 5. Nonlinear same-sample loss and common-kernel deficiency

At zero source, the reference variable has exactly unit variance.
Conditional expectation minimizes mean-square error among all
transcript-measurable functions, and its variance is the observed
one-direction Fisher information. Total variance therefore proves CR27
as an equality. CR28 bounds the best nonlinear predictor and includes
any additional independent randomization. It is stronger than a lower
bound for one selected linear point predictor.

The opposite-sign testing argument is also complete. For the positive
reference source, the DSS entrywise bound gives \(p_X''\le1\) and hence
\(F_L(\theta)\le e^{\theta^2/2}\). Spin flip makes the Laplace transform
even, and its matched second-order coefficient implies \(E X^4\le3\)
by comparison near zero. Interpolation then gives
\(E|X|\ge (E X^2)^{3/2}/(E X^4)^{1/2}\ge1/\sqrt3\).
Direct integration of the two exponential densities gives the total
variation expression in CR30. The bound
\(|\sinh(\theta X)|\ge|\theta X|\) supplies its positive lower constant.
Because those likelihood ratios are functions of \(X\), the same
distance holds for the scalar laws.

For the transcript, CR26 with source difference \(2\theta\), followed
by Pinsker, gives exactly the square-root budget in CR32. The triangle
inequality through one common Markov kernel and contraction of total
variation give CR33, including its factor \(1/2\). A kernel informed
of the unknown sign is expressly excluded; a kernel may use all the
listed deterministic source data and the known magnitude. This supplies
a genuine law-recovery obstruction without using a reverse Pinsker
inequality or interpreting a KL lower bound as total variation.

The conclusion excludes \(N=o(\mathcal N_L)\). It does not settle a
fixed multiple of \(\mathcal N_L\), and it does not prove that
\(N/\mathcal N_L\to\infty\) is necessary for every successful record.

## 6. Actual physical-source motion

The physical source is smooth in real \(L\), even though the comparison
susceptibility uses \(\lfloor L\rfloor\). Differentiating the exact
reference variance gives CR35. The bound on its logarithmic derivative
uses only covariance Cauchy--Schwarz, CR23, and the reference comparison.
It does not differentiate the step function \(\chi_{\lfloor L\rfloor}\).

On a fixed ratio interval, integration of that derivative bounds the
reference normalizer ratio. CR19 controls the susceptibility ratio,
and CR22 then controls both the normalized probe and its true physical
derivative. This proves CR37 uniformly over the interval. Decomposing
the source difference once with each endpoint coefficient and taking
the smaller bound yields the \(\min(|\theta|,|\eta|)|t-s|\) term in
CR38. Its square remains inside the relative-entropy estimate CR39.
The same source direction in CR15 proves CR40. The observation rule is
one rule for this full family, so no unknown scale or amplitude leaks
through its location selection.

These are bounds for an observed original magnetic experiment. When
the observation budget is small, the response can vanish because the
critical mode was discarded. CR30--CR33 show why that possibility must
be separated from physical-scale convergence of a retained mode.

## 7. The sufficient point construction and the finite-record boundary

For CR41, the adopted SP proof extends the zero-field torus
Gaussian-domination bound to an arbitrary finite edge flow by orthogonal
projection onto gradients. Its finite Neumann cube calculation gives
a uniformly bounded resistance in dimension three; block superposition
then gives original-state error variance at most
\(C r^3\|a\|_2^2\). Its full nonauthor review and the independent HG
Gaussian-domination review pay the convention and critical-state passage.
No field-tilted Gaussian-domination statement is imported.

For a compact probe, only blocks meeting its support have nonzero
weights, so at spacing \(r=o(L)\) this construction queries
\(O((L/r)^3)\) actual corner spins. Choosing
\(r=\lfloor(\chi_{\lfloor L\rfloor}/\omega_L)^{1/3}\rfloor\),
where \(\omega_L\to\infty\) and \(\omega_L=o(\chi_{\lfloor L\rfloor})\),
makes \(r\to\infty\), the error \(O(1/\omega_L)\), and the count
\(O(\mathcal N_L\omega_L)\). The elementary volume upper bound on
\(\chi\) ensures \(r=o(L)\); rounding does not change these estimates.
This is a sufficient construction, and its nonoptimal constant is harmless.

An entire infinite point record has infinite unweighted query count.
CR10 could handle it only after a separate finite response-square sum
is proved. No such premise is claimed. Likewise, SP's lower bound for
its particular weighted linear statistic has not been promoted to a
lower bound for every nonlinear function of an infinite record.

The attempt record's failure of a stronger *relative* per-query
contraction is correct: reveal all but one nonzero coefficient of a
compact source. The remaining source is a nonzero multiple of one
unseen spin plus a known value. Its last query removes all positive
conditional residual variance, contradicting a purported uniform
relative factor \(C\chi_L/L^3\to0\). The proved budget is absolute.

## 8. Literature attribution, source limits, and final scope

The reconstruction precedent was checked directly in
[Galicza--Pete, arXiv:2406.09232v2](https://arxiv.org/html/2406.09232v2).
The versioned PDF request failed in this review; the unversioned PDF
returned a 77-page document explicitly marked version 2, 20 June 2025,
and the version-2 HTML succeeded. Definitions 1.1--1.4, the opening
setup of Section 3.1, the complete Lemma 3.1 and Proposition 3.2 proofs,
the susceptibility identity, and Corollary 3.3 with its proof were read.
They justify crediting the random sparse reconstruction precedent and
its \(|V|/\chi\) observation order. Their finite-system construction
is not a premise of the new pinned-response chain or an identification
with the present infinite critical source experiment. No incomplete
FK clue claim or unread later section is adopted here.

The exact new content accepted is the original pinned covariance and
finite-energy response budget; its full adaptive, stopped, countable
KL and Fisher chain; a self-contained uniform spatial response; the
nonlinear low-query loss and common-kernel magnetic testing obstruction;
and the square of the actual physical-source increment. CR41 supplies
the correctly scoped existing sufficient construction for compact
sources. Fixed pure-power normalization, a full-sequence field law,
non-Gaussianity, OS, smooth separated kernels, and finite-image Möbius
covariance remain open.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Only analytic verification, source retrieval, file reads, and
`uv run python` file-identity checks were performed. No staging, commit,
or modification of another agent's manuscript was performed by this
reviewer. This pass is separate from both authors' checks and is bound
to the exact manuscript hash in Section 1.
