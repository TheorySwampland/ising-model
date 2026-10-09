# Complete nonauthor review of the random-query reconstruction

Unit **Ising 3.3.8**, batch 08. Reviewer: **capacity08**.
Author of the reviewed proof: **root / Lacia**.
Date: 2026-10-09 UTC.

**Decision: PASS for RQ1--RQ31.** The countable weighted sampler, exact
conditional risk, all-real-parameter entropy loss, common zero-source
forward reconstruction, Fisher matrix budget, one-record strong
Schwartz-dual approximation, fixed-ratio source path, and finite-noise
scalar channel are valid with their displayed hypotheses.

Three small clarity requests were incorporated before this verdict:
\(N\) is a positive integer; ratios at zero sampling probability are
defined as zero, equivalently restricted to the sampling support; and
the sufficient scale is called the native query scale. They change no
estimate. No remaining mathematical correction is required.

## 1. Exact object and independence

The accepted complete manuscript is
[random-query-reconstruction-batch-08.md](../work/random-query-reconstruction-batch-08.md):

- 24,846 bytes / 559 LF;
- SHA256: 9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652;
- Git blob: 121f51176169b4e4bd2b71b1672325723e89450c.

The first draft through RQ26 was read completely. The added Section 6
through RQ31, the three clarity changes, and the revised ending were
then read directly. The final bytes and hash above were checked after
that read. This verdict binds that object, not an earlier unnamed draft.

Capacity08 is a joint author with root of the **separate adaptive-query
lower bound CR**. That work is not a premise of RQ1--RQ31 and is not
independently certified by this report. Before reviewing RQ, capacity08
supplied literature discovery and division of labor, but did not
contribute its random-sampling entropy, Hilbert, or binomial derivations.
Root supplied those constructions independently. This report is a
nonauthor review of the RQ proof, not an additional independent vote for
the jointly authored CR proof.

The repository rules and the unit's ENTRY.md, input/problem.md and
input/README.md were read completely at the beginning of this branch.
The required critical free state, original unit couplings, all-real
scales, fixed reference, and full target remain unchanged.

## 2. Countable importance sampling and exact risk

For each deterministic original spin configuration, the random variables
\[
 W_j=\left(\frac{a_i(J_j)}{\pi_{J_j}}\sigma_{J_j}\right)_{i=1}^m
\]
are independent because the locations \(J_j\) are independent. This
does not assert independence of the spins at fixed sites. Repeated
locations use the same spin; that is fully consistent with independent
sampling from a fixed marked population conditional on the configuration.

The ratio assumption and absolute summability pay
\[
 E_J W_j=X,\qquad
 E_JW_jW_j^{\mathsf T}
   =A,\quad A_{ik}=\sum_xa_i(x)a_k(x)/\pi_x.
\]
The second formula uses exactly \(\sigma_x^2=1\). Therefore the covariance
of the average is \((A-XX^{\mathsf T})/N\), as in RQ5. All entries
converge absolutely: a bounded \(|a_i|/\pi\) times \(\sum|a_k|\)
is sufficient. Positivity of \(A-XX^{\mathsf T}\) is an actual
conditional covariance, also verified by weighted Cauchy--Schwarz.

In direction \(v\), a one-sample value lies in
\([-B(v),B(v)]\). Every exponential tilt of a variable in an interval
of length \(2B(v)\) has variance at most \(B(v)^2\).
Integrating this second logarithmic derivative twice pays the centered
Hoeffding bound. Conditional independence of the \(N\) samples gives
the exact factor \(B(v)^2/(2N)\) in RQ6. The estimate is pointwise
in the full original configuration and thus survives any change of its
law.

For the single-source choice \(\pi_x=|a_x|/\|a\|_1\), \(A=B^2\);
hence the mean-square error is
\((B^2-E_\mu X^2)/N\) under every spin law. For the positive fixed
reference \(E_0X^2=1\), while its sampled \(\ell^1\) sum is comparable
to \(L^3\). The inherited normalizer comparison gives
\(B_L^2\asymp L^3/\chi_{\lfloor L\rfloor}\).
The inherited upper susceptibility bound makes this diverge, so
subtracting one does not change RQ8's order. This is a matching risk
for this estimator, not a universal lower bound for every observation.

## 3. Why the all-parameter entropy estimate is valid

This is the central new statistical step, and it was checked independently.
Let \(P_\eta\) be the full enlarged true law at the anchor parameter.
It includes the same conditional sampling kernel as every \(P_\theta\).
For \(d=\theta-\eta\), the auxiliary tilt by \(d\cdot Z\) has logarithmic
normalizer \(p_Z\); the true tilt by \(d\cdot X\) has normalizer \(p_X\).
Pointwise conditional unbiasedness and the residual Laplace bound imply
\[
 E[e^{d\cdot X}\mid\sigma]=e^{d\cdot X}
 \le E[e^{d\cdot Z}\mid\sigma]
 \le e^{d^{\mathsf T}Ed/2}e^{d\cdot X}.
\]
Integrating with the original marginal at \(\eta\), then taking logarithms,
gives \(0\le p_Z-p_X\le d^{\mathsf T}Ed/2\).

Under the actual law \(P_\theta\), sampling conditional on the
configuration is unchanged, so \(E_{P_\theta}(X-Z)=0\). Thus
\[
 D(P_\theta\Vert Q_{\theta;\eta})=p_Z-p_X.
\]
The auxiliary density relative to \(P_\eta\) is measurable in \(U\).
Its conditional law given \(U\) is consequently exactly \(K_\eta\).
The entropy chain rule decomposes this divergence into a nonnegative
record divergence and
\(E_{\pi_\theta^U}D(K_\theta\Vert K_\eta)\).
The latter is the lost divergence between the two **actual** experiments
and also \(D(P_\theta\Vert K_\eta\pi_\theta^U)\).
This proves RQ10 with its stated constant one half and without an
exponential factor depending on the signal variance.

The expectation in that conditional entropy is against the actual
\(\pi_\theta^U\); the auxiliary record law is not substituted for it.
The proof works for every finite pair of real parameters. All real
exponential moments of \(X\), together with the conditional residual
bound, make the exponential moments of \(Z\) and the relevant first
moments under every \(P_\theta\) finite. Standard Borel spaces supply
regular conditional kernels. Equivalence of the two true laws ensures
that a \(K_\eta\) version is valid also for the \(\pi_\theta^U\)-average.

At anchor zero this uses one fixed \(K_0\), independent of the unknown
parameter. Pinsker in the convention of supremum over events gives the
coefficient \(1/2\) in the square-root bound of RQ11. Projecting to the
original configuration can only reduce both divergence and total
variation. The theorem is valid with \(U=Z\) or with the larger record
of queried locations and spins, because either makes \(Z\) measurable.
It proves the forward reconstruction divergence; no reverse-divergence
claim is silently inferred.

## 4. The sharper Fisher matrix

For the true source family, the full score is \(X-E_{P_\theta}X\);
the record score is its conditional mean. Total covariance gives
\[
 I^{\rm full}(\theta)-I^U(\theta)
       =E_{P_\theta}\operatorname{Cov}(X\mid U).
\]
For every real \(v\), the conditional mean is the least-squares predictor
of \(v\cdot X\) among record-measurable functions. In particular it
performs at least as well as \(v\cdot Z\). Averaging the exact RQ5
conditional risk proves the positive-semidefinite order
\[
 0\preceq I^{\rm full}-I^U
 \preceq \{A-E_{P_\theta}XX^{\mathsf T}\}/N\preceq A/N.
\]
This reasoning does not invert any covariance matrix and remains valid
for linearly dependent or zero source directions. At each fixed lattice
scale the importance-sampled \(X,Z\) are bounded by their specified
coefficient ratios, so the score derivatives have no hidden regularity
or limit assumption.

## 5. One finite record for every Schwartz test

The weight \(w(u)=(1+|u|^2)^{-s}\) is summable after sampling when
\(s>3/2\), and the lattice unit-cube comparison gives
\(W_L\asymp L^3\) uniformly in every real \(L\ge2\).
For each Schwartz test, \(f/w\) is bounded. This gives RQ17 directly
from the pointwise sampling estimate.
The variance proxy \(W_L^2/(N\Gamma_L^2)\) is of order
\(n_*(L)/N\); Chernoff integration pays every fixed \(L^p\) bound,
under any spin law, as in RQ18.

For a finite vector of tests, Cauchy--Schwarz in the test index gives
the matrix majorant in RQ19. The exact matrix RQ20 follows by substituting
the coefficient arrays into \(A\). The polynomially weighted
\(\sum_x f_i(x/L)f_k(x/L)/w(x/L)\) is controlled by \(CL^3\)
using Schwartz decay. This pays the uniform matrix order there.
All-parameter KL loss follows from RQ10. On growing parameter balls,
\(A_L^2 n_*(L)/N\to0\) is exactly the stated sufficient condition;
no uniform convergence of the original tilted fields is asserted.

The Hilbert-valued argument in RQ21 was checked directly. Let
\[
 Y=\frac{W_L}{\Gamma_L}
   \frac{\sigma_J\rho(J/L)}{w(J/L)}\delta_{J/L}
\]
as an \(H^{-h}\)-valued variable, with \(h>3/2\).
Its mean, conditional on the original configuration, is
\(\rho\mathcal X_L\). This is a legitimate Bochner mean:
\(\rho\mathcal X_L\) has finite total variation when \(m>3/2\), and
the second moment of \(Y\) is finite because
\[
 \rho^2/w=(1+|u|^2)^{-(2m-s)},\qquad 2m-s>3/2.
\]
The norm of every point mass is \(b_h^{1/2}\), independent of its
location. Therefore
\[
 E_J\|Y\|_{H^{-h}}^2
 =b_h W_L\Gamma_L^{-2}\sum_x\rho(x/L)^2/w(x/L).
\]
The Hilbert variance identity for an independent average gives exactly
the displayed RQ21 subtraction, divided by \(N\). No positive term
has been omitted or assigned the wrong averaging law. The lattice tail
sum is \(O(L^3)\), proving the configuration-uniform bound.

Multiplication by \(\rho^{-1}\) is continuous from this weighted
Hilbert control into the strong dual of Schwartz space: the displayed
bounded-Schwartz-set seminorm estimate follows from Sobolev duality.
Noninteger \(m\) causes no problem; the multiplier is smooth and its
derivatives have polynomial growth. The point measures and their
Hilbert limits are measurable. Thus this is one random distribution
from one finite record, with strong-\(\mathcal S'\) error tending to zero,
rather than a different sample for each test.

The original fixed-moment envelope, RQ18, Hölder, and product telescoping
give the stated \(O(\sqrt\varepsilon)\) error for every fixed finite
mixed moment. No independence between test errors is required. These
facts transfer any established law and moment limit; they do not create
or select it.

## 6. The same sample across a physical scale interval

The sampling distribution in this section is fixed at \(R\). It is not
differentiated with \(t\). The true normalized source derivative is
\[
 \partial_t a_{i,t}=\Gamma_{L_t}^{-1}
 [\mathcal Df_i(\cdot/L_t)-k_{L_t}f_i(\cdot/L_t)],
 \qquad k_L=\partial_{\log L}\log\Gamma_L.
\]
The already reviewed RE28 source calculation bounds \(k_L\) using
the actual reference variance and its signed covariance envelope.
Its integral bounds normalizer ratios on a fixed physical ratio interval.
Schwartz decay then pays RQ23 against the fixed \(w(x/R)\).

The two endpoint decompositions of \(h-k\) give the minimum of the two
parameter norms in RQ24. Applying the scalar-source version of RQ10 to
this difference yields RQ25 in both orientations. In particular the
time difference remains squared and there is no endpoint floor. A
source tangent and its exact sampling risk give RQ26. The finite record
makes the smooth estimated source path and its derivatives measurable.
Only the fixed ratio enters the constants; no unbounded-ratio
contraction or cancellation of physical normalization drift is proved.

## 7. Conditional binomial channel and finite Gaussian noise

For the optimized positive sampler, conditional on the full configuration,
each sampled sign has probability \((1+X/B)/2\) of being \(+1\).
The entire product sign law depends on that configuration only through
\(X\). Taking conditional expectation given \(X\) therefore preserves
that product law. This proves RQ28 even though repeated queries return
the same fixed spin when their locations coincide. Fixed-location spins
are not made independent. Keeping the locations gives a richer
experiment than the sign record used in this section.

For \(N/B^2\to t\in(0,\infty)\), one has \(B\to\infty\),
\(N\to\infty\), and \(B/N\to0\). The exact conditional characteristic
function is
\[
 e^{-iuX}\{\cos(uB/N)+i(X/B)\sin(uB/N)\}^N.
\]
On \(|q|\le1/4\), \(|m|\le1\), the logarithm is taken in a common
zero-free neighborhood of one. Taylor's formula has a third derivative
bounded uniformly in \(m\), so its remainder is \(O(|q|^3)\).
Multiplication by \(N\) gives the configuration-uniform error
\(O_u(B^3/N^2)=o(1)\). The first-order term cancels \(iuX\);
the second-order term is \(-u^2(B^2-X^2)/(2N)\).
Both this exponent and \(-u^2B^2/(2N)\) are nonpositive, and the
exponential function is 1-Lipschitz on that real interval. Since
\(E_0X^2=1\), replacing the former by the latter costs at most
\(u^2/(2N)\) in expectation.

This proves the uniform bounded-test conditional-characteristic estimate
in the author text. It gives joint convergence along every subsequence
where \(X_L\) converges, with an independent \(N(0,t^{-1})\) error.
The source and the error have uniformly bounded subgaussian proxies, so
Hölder gives uniform integrability of every fixed joint monomial. All
mixed moments in RQ29 therefore converge.

The full-sequence scalar equivalence is also valid. Tightness of \(X_L\)
follows from its unit variance. If the \(Z_L\) laws converge, every
subsequential limit of \(X_L\) must produce that same limit after
convolution with \(N(0,t^{-1})\). Its characteristic function never
vanishes, making this convolution injective. Tightness and uniqueness of
all subsequential limits prove convergence of the full real-scale
family. This is an exact qualitative scalar criterion; it supplies no
quantitative inverse convolution modulus or full field selection.

## 8. Independent fourth-moment check

The index partitions in RQ30 were enumerated analytically. The all-distinct
case contributes \((N)_4 EX^4\). The \(2+1+1\) and \(3+1\) cases
contribute \([6(N)_3+4(N)_2]B^2 EX^2\). The \(2+2\) and \(4\)
cases contribute \((3N^2-2N)B^4\). Division by \(N^4\), with
\(EX^2=1\), gives exactly RQ30, including small \(N\).

For an additional explicit algebra check, put
\[
 A_N=(N)_4/N^4=1-6/N+11/N^2-6/N^3.
\]
Expanding the author formula yields
\[
 \begin{split}
 \kappa_4(Z)
 ={}&A_N\kappa_4(X)
       -12/N+30/N^2-18/N^3\\
    &-8(N-1)B^2/N^3-2B^4/N^3.
 \end{split}
\]
Since \(|\kappa_4(X)|\) is bounded and \(N/B^2\) stays in a compact
positive interval eventually, every difference from \(\kappa_4(X)\)
is \(O_t(B^{-2})\). This needs no rate for convergence of \(N/B^2\).
Also \(EZ^2\to1+1/t\); the defect is uniformly bounded, so the second
relation in RQ31 follows with its correct
\((t/(1+t))^2\) coefficient.
The noise attenuates an original fourth defect and does not prove a
positive limiting one. No numerical checker or finite Ising computation
was needed for this verification.

## 9. Sources, inherited inputs, and remaining limits

The full HG07 proof and full independent HG review, and the full SP07
proof and full independent SP review, were read earlier in this branch.
For this RQ application the relevant RE07 source-family, source-envelope,
and physical-derivative passages were read directly, together with their
formal review passages. The final RE proof hash is
37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8;
its independent review hash is
f877dc16023c671c3a36082dc014e4d7ac609aaffda22bff23d84fc74f62b4ea.
This branch does not claim a fresh full reread of all RE sections or a
new audit of the complete older susceptibility ancestry. The critical
normalizer and \(4/3,2\) susceptibility bounds remain inherited reviewed
inputs. RQ's statistical and Hilbert arguments were independently
reconstructed above.

The primary Galicza--Pete PDF returned version 2, 20 June 2025.
Its relevant definitions, complete Lemma 3.1 and Proposition 3.2 proofs,
and Corollary 3.3 were read for attribution. Their sampling threshold
is an antecedent, not a new discovery here; none of the paper's other
reconstruction or FK theorems is an unmentioned premise.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Only source reading, analytic reconstruction, and file identity/formatting
operations were used. This reviewer changed no RQ mathematical text and
made no commit.

The preserved conclusions are strong original-model approximations and
actual magnetic-information comparisons with finite observations.
They do not settle the pure-power amplitude, full-sequence critical law,
non-Gaussianity, OS reconstruction, or conformal covariance. The finite
noise scalar equivalence does not circumvent that gap: it shows that
the remaining unknown scalar law survives a known sampling channel.
