# Nonauthor review of physical scale information, batch 08

Unit **Ising 3.3.8**. Reviewer: **zeros08**. Author: **response08**.
Date: 2026-10-09 UTC.

## 1. Present disposition and exact read object

**PASS for the complete final manuscript, including the finite-query
application reviewed in Section 11.** The new physical
scale-speed identity, amplitude-profiled Fisher lower bound, actual-record
preservation, two-scale Hellinger discrimination, and the full, grid-retained,
and finite-query amplitude-primitive equivalences are valid within their
stated original-model scope. No required
mathematical correction was found. One extraneous comma in the exponent in
PR3 was reported to the author and is corrected in the final object.

| Identity | Final accepted object |
| --- | --- |
| UTF-8 bytes / literal LF | 37,356 / 968 |
| SHA256 | 445df2f3ab415f840ccaee23afbb5f28ecc896a8b895c56a4c0eec1abbc1e42d |
| Git blob | b2de25f873cc30b9a17dbad17d9d94543deb0aff |
| Authorship | response08 for the core; response08 and root / Lacia for Section 7.2 |
| Review chain | Complete core read below, then the complete added Section 7.2, revised introduction, PR3 typo, source adoption and final scope passages |

This review initially covers the complete
[physical-response-batch-08.md](../work/physical-response-batch-08.md), including
PR1--PR43 and the subsequently supplied PR41a--PR41d:

| Identity | Core object read in full |
| --- | --- |
| UTF-8 bytes / literal LF | 31,608 / 845 |
| SHA256 | `485d6f8f7a82e10fef30ce873c30f858f103b28740fb5338e3479bfa242de98d` |
| Git blob | `b59f6315ca6649f69106649c68de6ac780afff26` |
| Reading | Consecutive ranges covering the whole file, then targeted rereads through its final source and scope sections |

The final finite-random-query application and its complete RQ predecessor
proof and nonauthor review were subsequently read. Section 11 records that
separate check and closes the final version gate. The old core identity is
retained as an honest read-version history, not as the final acceptance hash.

The reviewer did not author PR's speed identity, Fisher argument, Hellinger
comparison, or amplitude-primitive proof. The reviewer has not edited the
author's mathematical file. Questions about a typo and exact fetched-source
identities are audit comments, not contributions to its mathematical proof.
The review is nonblind and nonauthor. The reviewer authored the separate ZT08
moving-root work, which is not a premise of PR.

The repository AGENTS.md and this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely in this branch. AGENTS2.md was not read.
The target remains the entire prescribed critical free nearest-neighbor
three-dimensional Ising problem. Other units remained read-only.

## 2. Normalization, differentiability, and adopted two-point input

The probability throughout is the original critical free state. The auxiliary
quantity \(A(L)=\sqrt{E_0S_L^2}\) is defined before taking any asymptotic limit.
Thus \(Y_L=S_L/A(L)\) has variance exactly one. The theorem does not replace
the fixed compact reference normalizer or solve for an unknown power.
The comparisons \(A^2\asymp\Gamma^2\asymp L^3\chi_{\lfloor L\rfloor}\)
are already reviewed inputs. The exponents \(13/6\) and \(5/2\) are only the
resulting lower and upper growth bounds for \(A\).

At each fixed positive scale, the Gaussian source, its fixed-order scale
derivatives, and their normalized versions are in \(\ell^1\). Uniform
summability on compact scale intervals makes the derivatives actual uniform
derivatives of the spin sums. Differentiating \(E_0Y_L^2=1\) gives

\[
E_0Y_LZ_L=0,\qquad Z_L=\partial_{\log L}Y_L.
\]

This is the exact orthogonality used later. There is no differentiation of the
step function \(\chi_{\lfloor L\rfloor}\).

The adopted TP proof was read through TP28, including the exact two-width
Poisson formula and all its derivative estimates. Its full nonauthor review
was also read. The present \(A\) is exactly the square root of that proof's
\(V_g\), with \(g(u)=e^{-|u|^2}\). Its corrected-slope radius identities and
all fixed derivative budgets prove boundedness of \(k'=\partial_t^2\log A\).
The exact inequality \(k\le3\) is additionally justified by the source
Fourier formula: on a torus, every positive Gaussian alias in
\(\widehat g_{bL}/(bL)^3\) is at most the corresponding alias in
\(\widehat g_L/L^3\). Squaring and integrating against the positive
covariance spectrum gives \(V_g(bL)\le b^6V_g(L)\), and differentiating
at \(b=1\) gives the bound. The lower \(k\ge0\) follows directly from
the nonnegative original two-point entries and the nondecreasing Gaussian
source coefficients. No small center-error sign is needed for either bound.

### 2.1 The all-ratio Fourier conversion was independently checked

The peer's SG3 is correctly credited as prior work. The complete SG manuscript
and the complete variance-envelope review were read, with their exact
read-copy identities recorded in Section 10 below. The latter's fixed-domain
repair is the relevant proof, not a bare invocation of its verdict.

Fresh primary reading of [Aizenman--Duminil-Copin,
arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) covered the complete
Section 5.3 and Appendix A.3. The adopted properties are the subcritical
positive Fourier representation, axial and coordinate monotonicity, and the
small-domain vector comparison. The dimension in Theorem 5.6 is \(d>2\).
The printed final Fourier prefactor in (5.35) and the general mass bound
(A.21) are not used.

Here is the scale calculation checked independently. Let

\[
I(a)=\int_{[-\pi,\pi]^3}e^{-a^2|p|^2/4}F_\beta(p)\,dp,
\qquad a\ge b\ge1.
\]

The complete theta sum is uniformly comparable to its central summand on the
torus, including boundary points with more than one minimal alias. Hence

\[
\widetilde H_\beta(a)\asymp a^3I(a).
\]

For each fixed choice of the other coordinates, coordinate monotonicity
bounds the outer one-dimensional Gaussian integral by the boundary value
times its Gaussian mass, and bounds the inner integral below by that same
value times its inner mass. With cutoff \(r_0b/a\), \(r_0=\pi/12\), the
scaled cutoff is bounded below. Thus restricting to the small cube costs
one constant independent of \(a/b\). If the boundary value is zero, the
discarded integral is zero, so this argument does not divide by it.

On that cube, put \(q=(a/b)p\). Then \(\|q\|_1\le\pi/4\), and the
allowed comparisons give

\[
F_\beta(p)\le (3a/b)^2\,[F_\beta(q)+C/\beta].
\]

The Jacobian is \((b/a)^3\), so

\[
I(a)\le C(a/b)^{-1}
\big[I(b)+C\beta^{-1}b^{-3}\big].
\]

The additive term retains the Gaussian integral \(O(b^{-3})\). Multiplication
by \(a^3\), and then substitution of \(b^3I(b)\asymp\widetilde H_\beta(b)\),
produces \((a/b)^2\), not \((b/a)^{d-2}\). The onsite Ising term is one,
so the additive constant is absorbed uniformly on
\([\beta_c/2,\beta_c)\). Every axial argument stays in \([0,\pi]\), and
the vector argument stays in the proved small domain.

The transverse positive spectral measure used for these statements has
mass equal to the covariance quadratic form at longitudinal separation zero.
For finite Ising transverse sections, positivity also follows directly from
\(T=DBD\), with \(B\) a tensor product of the two-spin matrices whose
eigenvalues are \(2\cosh\beta\) and \(2\sinh\beta\). The corresponding
spectral weights of an observable \(\sum_xv_x\sigma_x\) are nonnegative,
but their sum need not be \(\|v\|_2^2\). The mass issue in (A.21) therefore
does not enter the adopted monotonicity argument or the preceding change of
variables.

Finally, the critical passage in PR9 is a legitimate interchange of two
suprema of finite free correlations, using GKS and finite-volume continuity.
At any fixed pair of sites it identifies the limit specifically with the
prescribed critical free state. Positive Gaussian summation then passes the
inequality. It needs no equality with a different critical-state prescription.

### 2.2 The overlap constants and widths

Completing the square in the unequal source product leaves the center width

\[
R=\frac{LM}{\sqrt{L^2+M^2}}\in[L/\sqrt2,L]
\quad(M\ge L),
\]

so its lattice sum is at most \(CL^3\), uniformly in its fractional center.
The displacement weight is bounded by that of \(H(M)\). Consequently

\[
\rho(L,M)\le C(L/M)^{3/2}\sqrt{H(M)/H(L)}
\le C_\rho(L/M)^{1/2}.
\]

Both actual variance denominators remain in this calculation. It is an
all-ratio bound with one fixed constant, not an iteration that loses a factor
at every scale. It is also only a bound on the common-spin overlap.

## 3. Independent calculation of the physical speed and its integral

The two-width TP identity is used only near the diagonal when differentiated.
For \(u=(t+v)/2\), \(d=t-v\), and \(f(t)=\log A(e^t)\), its normalized
log covariance is

\[
-3\log\cosh d
+2f\big(u+\tfrac12\log\cosh d\big)-f(t)-f(v)
+\log[1+\epsilon(e^t,e^v)].
\]

At \(d=0\), the covariance is exactly one and its first derivatives are
zero. Thus its mixed second derivative agrees with that of its logarithm.
Using \(\partial_t\partial_v=\tfrac14\partial_u^2-\partial_d^2\), the
first term contributes \(3\), the second contributes
\(\tfrac12f''-f'\), and the separate \(f(t),f(v)\) terms contribute zero.
This gives precisely

\[
s(t)=E_0Z_{e^t}^2=3-k(t)+\tfrac12k'(t)+e(t).
\]

The error is the actual mixed derivative of the TP remainder. Its exponential
bound is available from TP28; it is not deduced by differentiating a mere
value estimate. It is integrable on \([\log2,\infty)\).

The endpoint coefficient in PR14 must therefore be one half and is correctly
retained. The all-ratio upper growth \(A(M)/A(L)\le C(M/L)^{5/2}\)
gives the integrated speed lower bound \(\tfrac12\log(M/L)-C\).
Termwise growth of \(H\), with the center factor retained, gives the reverse
growth lower bound \(c(M/L)^{3/2}\), and hence the speed upper bound
\(\tfrac32\log(M/L)+C\). Bounded \(k\) and the integrable error cost a
single constant independent of both endpoints.

For a fixed initial scale only, \(A(L)\ge cL^{13/6}\) improves the
asymptotic speed upper average to \(3-13/6=5/6\). The author correctly
does not turn this anchored growth into a uniform all-interval susceptibility
lower ratio. PR15 is an integrated bound; it gives no pointwise positive
lower bound for \(s(t)\).

## 4. Genuine tilted covariance and profiling the magnetic amplitude

For an odd \(W\), independent base copies give

\[
\operatorname{Var}_{\mu_h}W
=\frac{E_0[(W-W')^2e^{S_h+S_h'}]}{2F(h)^2}.
\]

Simultaneous spin flip leaves the squared difference fixed and changes the
source sum's sign. Averaging therefore replaces the exponential by its
cosh, which is at least one. Since \(E_0W=0\), the numerator without that
factor is \(2E_0W^2\). This proves the stated lower bound with the exact
denominator \(F(h)^2\). Applying it to every real linear combination proves
the lower covariance matrix comparison; it is not an entrywise-to-Loewner
upper-bound inference.

The positive Gaussian source has \(F(\theta Y)\le e^{\theta^2/2}\).
The DSS arbitrary-field covariance bound and spin flip imply this by
integrating the scalar Hessian. It follows that

\[
\operatorname{Cov}_{\mu_{t,\theta}}(Y,Z)
\succeq e^{-\theta^2}\operatorname{diag}(1,s(t)).
\]

The true source tangent is \(\dot\theta Y+\theta\dot tZ\), including
the factor \(\theta\) in its physical component. Taking the infimum over
\(\dot\theta\) yields \(J^{\mathrm{full}}\ge\theta^2e^{-\theta^2}s\).
The amplitude denominator is strictly positive even at zero source. At
\(\theta=0\), the physical information is correctly zero.

For the upper bound, the absolute coefficient of \(Z\) is dominated by a
fixed multiple of the Gaussian of width \(\sqrt2L\), divided by \(A(L)\).
DSS is summed only after taking absolute coefficients. The fixed-width
variance comparison then gives \(\operatorname{Var}_{\mu_h}Z\le C\)
under every real summable tilt, so \(J^{\mathrm{full}}\le C\theta^2\).
These conclusions remain compatible with a Gaussian scaling limit.

## 5. Actual-record Fisher loss and the all-real-scale schedule

The full grid and the continuous predictor path are standard Borel records.
For each fixed interval the latter and its derivative are measurable limits
of countably many evaluations. The same record is held fixed as the unknown
physical scale and magnetic strength vary; the author never differentiates
the integer grid radius.

The required RE statements and their full formal review were checked as
recorded below. Their conditional covariance bound follows from finite-cell
DLR and DSS at the actual mixed-sign boundary fields. If

\[
B_r(v)=\chi_r\sum_{x\notin\Sigma_r}v_x^2,
\]

the sampled Gaussian square sums, exact \(A\), and bounded \(k\) give
\(B_r(a w_t+b\dot w_t)\le Cq(a^2+b^2)\). For a long fixed interval,
\(\chi_{\lfloor e^t\rfloor}\ge\chi_{\lfloor R\rfloor}\), so this
constant is independent of the interval length. This is the extra reason
PR25 can strengthen the earlier fixed-ratio formulation.

For a predictor subrecord, conditional total variance has both the cell
covariance and the covariance of the different tilted conditional means.
The latter is paid by \(B_r(h)B_r(v)\). Keeping it gives exactly the
factor \(1+CqA_0^2\) in PR26. The true observed score is the tilted
conditional expectation of the full score; it is not its zero-field
predictor at nonzero source.

Subtracting this upper loss from the full lower matrix bound gives the first
line of PR27. The amplitude coefficient is positive once
\(\varepsilon_q\le e^{-A_0^2}/2\). Taking its infimum gives the printed
Schur-complement lower bound; its positive part then follows from Fisher
nonnegativity. No inverse of a possibly singular source-budget matrix is used.

On geometric intervals with
\(r_j\le R_j^{2/3-\delta}\), the inherited susceptibility bounds give
\(q_j\le CR_j^{-2\delta}\). Each interval has fixed logarithmic length,
so the lost action has a finite total integral. To prove PR29 one integrates
the global speed lower bound and then subtracts that summable loss. One must
not pay PR15's endpoint constant separately on every interval; the manuscript
does not make that mistake. A final partial interval causes no difficulty.

The upper information bound and the positive average also imply positive
lower logarithmic density for a set with information exceeding a sufficiently
small fixed threshold (for each nonzero fixed magnetic strength). This is
stronger than simply saying that it is positive somewhere, while still
selecting no particular scale.

For the amplitude path in PR30, use \(s\ge0\) to replace its positive
coefficient by \(\theta_-^2\); replace the negative loss coefficient by
\(A_0^2\); discard the nonnegative amplitude-derivative term. These directions
are correct even when \(\theta'\) is large. The lower bound explicitly
requires the magnetic strength to stay away from zero. None of these
integrals is identified with Fisher information from independent samples.

## 6. Hellinger discrimination, common kernels, and the constants

The two source laws share the original spin space. On the straight source
segment, the absolute positive envelope has variance at most \(A_0^2\)
by covariance Cauchy--Schwarz and the two exact unit variances. The signed
segment itself need not be positive. Integrating DSS along its ray bounds
its partition function; the spin-flip lower bound then gives the segment
Hessian \(e^{-A_0^2}Q\).

Each oriented KL Taylor remainder integrates its corresponding linear
weight to one half, giving PR32. The midpoint convexity gap has coefficient
one eighth, so the exact exponential-family affinity formula gives

\[
h^2\ge1-\exp[-e^{-A_0^2}Q/8].
\]

Since \(Q\le4A_0^2\), \(1-e^{-x}\ge x/(1+x)\) implies the author's
slightly weaker convenient constant
\(\alpha_{A_0}=e^{-A_0^2}/(8+4A_0^2)\). No inequality direction is
lost here. Choosing \(b_*\) once so that \(\rho\le1/2\) gives
\(Q\ge(\theta^2+\eta^2)/2\), including opposite magnetic signs.

For the finite predictor pair, RE19 supplies the same zero-field
reconstruction kernel at both parameters. Its reverse KL is at most
\(Cq\theta^2/2\) at the first endpoint and \(Cq\eta^2/2\) at the
second. With the convention \(h^2=1-\mathcal A\), the inequality
\(h^2\le D/2\) therefore gives the endpoint errors
\(\tfrac12\sqrt{Cq}|\theta|\) and
\(\tfrac12\sqrt{Cq}|\eta|\). Hellinger contraction under the common
kernel is in the required direction:

\[
h(\pi_1,\pi_2)\ge h(K_0\pi_1,K_0\pi_2).
\]

The triangle inequality and \(|\theta|+|\eta|\le
\sqrt2\sqrt{\theta^2+\eta^2}\) leave

\[
\big[\sqrt{\alpha_{A_0}/2}-\sqrt{Cq/2}\big]
\sqrt{\theta^2+\eta^2}.
\]

Under \(q\le\alpha_{A_0}/(4C)\), the bracket is at least
\(\sqrt{\alpha_{A_0}/8}\). This proves exactly PR37's Hellinger
constant. The further inequalities \(\mathrm{TV}\ge h^2\) and
\(D\ge2h^2\) give its TV and both KL constants. There is no reversal
of Pinsker and no inference of a TV lower bound from KL alone.

Optimizing over bounded \(\eta\) preserves a positive multiple of
\(\theta^2\). This does not contradict convergence of field laws: these
are two different source functions applied on the same underlying spin
configuration space, observed through one common record.

## 7. The amplitude equivalence and its endpoint derivative

Let \(b(t)=\log A(e^t)-\kappa t\). The primitive identity is

\[
B_\kappa(T)=-[b(T)-b(t_0)]
+\tfrac12[b'(T)-b'(t_0)]+\int_{t_0}^Te(t)dt.
\]

If \(b\) converges, bounded \(b''\) forces \(b'\to0\): a subsequence
with \(|b'|\ge\epsilon\) would, by the common Lipschitz bound, produce
intervals of one fixed positive length with an increment of one fixed
nonzero magnitude. That contradicts the Cauchy property of \(b\). Thus the
forward implication does control the slope endpoint rather than dropping it.

Conversely, convergence of the primitive makes
\(F(t)=b(t)-b'(t)/2\) converge. The actual bounded slope gives \(b=O(t)\).
For \(b'-2b=-2F\), multiplication by \(e^{-2t}\), followed by integration
to infinity, therefore has zero boundary term and gives

\[
b(t)=2\int_t^\infty e^{-2(u-t)}F(u)\,du.
\]

Convergence and boundedness of \(F\) make this integral tend to its limit.
Then \(b'=2(b-F)\to0\) as well. Without the growth exclusion the
homogeneous term \(ce^{2t}\) would be a real obstruction; it is explicitly
excluded here. This verifies the converse without separately assuming an
effective exponent limit.

The equivalence determines neither whether the primitive converges nor what
\(\kappa\) should be. It is a necessary scalar amplitude condition for the
full target and does not identify a field law or a non-Gaussian defect.

## 8. The actual retained zero-strength Schur complement

For a fixed allowed record \(U\), define
\(W=E_0[Y\mid U]\), \(V=E_0[Z\mid U]\). The path contains the full-grid
predictors and is a function of that grid; the tower property therefore gives
\(W=P_rY\), \(V=P_rZ\). This equality is only a zero-field statement.

The integrated conditional covariance matrix
\(\begin{psmallmatrix}a&b\\b&d\end{psmallmatrix}\) is positive semidefinite.
Orthogonality of \(Y,Z\) gives the observed covariance matrix

\[
\begin{pmatrix}1-a&-b\\-b&s-d\end{pmatrix}.
\]

At each fixed scale the variables \(Y,Z\) are bounded. Conditional
expectations of their exponentially tilted densities and derivatives thus
converge uniformly as \(\theta\to0\), with denominators bounded away from
zero. In particular, the physical score divided by \(\theta\) converges
to \(V\), and the amplitude score converges to \(W\), in \(L^2\), also
when expectations are taken under the true varying record law. If \(a<1\),
the limiting amplitude variance is positive and Schur complementation gives

\[
j_U=s-d-\frac{b^2}{1-a}.
\]

This verifies PR41b as a limit of the actual profiled Fisher information.
Positive semidefiniteness of the residual matrix implies \(b^2\le ad\),
and that of the observed matrix implies \(j_U\ge0\). Hence

\[
0\le s-j_U=d+\frac{b^2}{1-a}
\le\frac{d}{1-a}\le\frac{Cq}{1-Cq}.
\]

The regression correction cannot in general be replaced by zero. Continuity
on a fixed interval follows from \(L^2\)-continuity and the conditional
expectation contraction. The geometric schedule makes this loss absolutely
integrable. Comparing the two primitives after a finite initial cutoff
therefore proves PR41d on every real terminal scale. No uniform-in-scale
interchange of the zero-strength limit and an infinite integral is needed.

## 9. Entropy response and the remaining task

For the genuine tilt, \(H=D(\mu_{t,\theta}\Vert\mu_0)\) equals
\(\theta p_\theta-p\). Differentiating at fixed magnetic strength gives

\[
\partial_tH=\theta^2\operatorname{Cov}_{\mu_{t,\theta}}(Y,Z).
\]

This covariance vanishes at zero source, and is even in \(\theta\) by
spin flip. Fixed-scale analyticity gives the \(O_t(\theta^4)\) entropy
derivative. The Schur complement has
\(J^{\mathrm{full}}=\theta^2s+O_t(\theta^4)\); its mixed covariance
vanishes at zero, while its amplitude variance starts at one. Thus PR43
does separate positive information from a signed entropy derivative.
Its remainder is not claimed uniform in \(t\).

The new estimates show where physical information remains after a controlled
loss. They do not prove cancellation of the centered primitive. They also
do not imply a non-Gaussian limiting source law, full-sequence uniqueness,
the complete OS package, or all finite-image Möbius covariance. No result
here licenses replacing true source experiments by independent free blocks
or by a canonical predictor tilt.

## 10. Exact dependency reads, source scope, and executed verification

The following retained own-unit identities were checked against their formal
reviews:

| Object | Exact identity and current read scope |
| --- | --- |
| TP05 main | 27,503 B / 741 LF; SHA256 `fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab`; read through TP28 and its complete derivations, physical lines 1--430 |
| TP05 nonauthor review | 14,150 B / 257 LF; SHA256 `0e90017178d728dd450e62df36a3dce38bc2ebb9ec47b28668027a1757f459a8`; read completely |
| RE07 main | 39,595 B / 957 LF; SHA256 `37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8`; Sections 1--4 and Section 6 through the source/score interface freshly read, physical lines 1--340 and 430--550 |
| RE07 nonauthor review | 24,297 B / 516 LF; SHA256 `f877dc16023c671c3a36082dc014e4d7ac609aaffda22bff23d84fc74f62b4ea`; read completely |

The first attempted combined read of RE and a long primary page was truncated
by the orchestration output. The affected RE passages were then reread in a
separate untruncated call. No completeness claim rests on that first output.
The older critical susceptibility lower-bound ancestor chain is an inherited
reviewed input, not a newly proved exponent result in this audit.

Both peer documents were read completely at the remote intake pin
`96ba7624f113684ccb593facf70e3261f019304d`. Their saved read copies contain
one extra terminal LF introduced by the text fetch. Removing precisely that
last byte makes each recomputed Git blob equal its recorded remote blob:

| Peer source | Local read copy | Exact remote object after removing that one terminal LF |
| --- | --- | --- |
| 3.3.2 `work/sequence-scale-germ.md` | 28,761 B / 568 LF; SHA256 `06ea5bb57650bf5041360dd5c69a280da88aa6d305f4f3fa3cc140c5c58a84b1` | 28,760 B / 567 LF; blob `dd9c09ba93a021e22f8db686d06c747068ec2876` |
| 3.3.2 `work/review-variance-density-envelope.md` | 16,372 B / 254 LF; SHA256 `1d0e55ab344de23020d0a5fc5f6f6a21a849448fc22a5d5a7f34f22fe78b42e4` | 16,371 B / 253 LF; blob `6b4be6a806115ad2a5baec4053527144ee73ea52` |

This is a checked terminal-byte conversion, not an assumption of content
equality based on similar names. The peer SG empirical concentration and
analytic scale-germ statements, and the peer variance-recurrence conclusion,
are not premises of PR. Only the overlap mechanism and fixed-domain Fourier
repair enter the present review.

Fresh primary reading of [Ding--Song--Sun,
arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) covered finite model
(1.1), Theorem 1.1, Corollary 1.3, the boundary interpretation, Remark 1.4,
and both full deductions of that corollary in Section 3. The finite theorem
covers arbitrary real fields, including the conditioned cell fields. Its
full two-parameter induction is an established inherited theorem, not a new
complete reconstruction here. The high-temperature mixing consequence is
not used at criticality. No monotonicity along an arbitrary signed field ray
or upper covariance Loewner order was adopted.

The primary ADC reading scope is stated in Section 2.1. No four-dimensional
current estimate, comparison-field example, finite graph experiment, or
numerical critical simulation supplies a premise of this review.

**New mathematical programs executed: zero. Old checkers rerun: zero.**
Python via `uv run python` was used only for exact byte/LF/hash metadata and
the terminal-byte source check. The same runtime also restored intended
inline-math delimiters in this reviewer-owned draft. All mathematical
verification above was analytic. The final finite-query extension is
covered next.

## 11. Final delta: finite original-spin queries retain the amplitude test

The final author object is the 968-LF manuscript bound in Section 1. The new
Section 7.2, PR41e--PR41h, was read completely, including its final
finite-strength information paragraph. The revised opening, PR3 typo,
renumbered entropy subsection, and all RQ source and limitation additions
were also read. No change in the core mathematical argument was identified.

The following RQ predecessor objects were each read completely:

| Object | Exact independently reviewed identity |
| --- | --- |
| RQ08 main, RQ1--RQ31 | 24,846 B / 559 LF; SHA256 9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652; blob 121f51176169b4e4bd2b71b1672325723e89450c |
| capacity08's complete nonauthor RQ review | 16,833 B / 349 LF; SHA256 42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885; blob 89774cf51d97af22068811a20d60e6d1f8289930 |

Root's RQ authorship and root's contribution to this PR application are kept
distinct from capacity08's nonauthor RQ audit and the present nonauthor PR
audit. The reviewer is not an author of either RQ or the PR application.
Only RQ's conditional sampling covariance and fixed-location-law source
estimates are premises here. RQ's separate strong Schwartz-dual approximation and
finite-Gaussian-noise scalar theorem have been read but are not newly
certified as additional premises of PR41e--PR41h. No new primary
Galicza--Pete reading is claimed in this audit; its attribution in RQ is not
an extra premise of the following explicit calculation.

### 11.1 Conditional sampling pays the full two-direction residual

The probability space is the original spin law times independent locations
with the same law at every magnetic parameter. The finite record
\(((J_i,\sigma_{J_i}))_{i=1}^N\) is standard Borel. Repeated sites return
the same spin; conditional on the entire spin configuration the sampled
values are still independent functions of independent locations. This is
the precise conditioning that justifies the sampling covariance.

For the two coefficient arrays \(a_t,\dot a_t\), write
\(X=(Y_{e^t},Z_{e^t})\). The record estimator \(\widehat X\) satisfies,
for every original configuration,

\[
E_J[\widehat X\mid\sigma]=X,\qquad
E_J[(\widehat X-X)(\widehat X-X)^{\mathsf T}\mid\sigma]
=\frac{\mathsf A_t-XX^{\mathsf T}}N,\qquad
(\mathsf A_t)_{ik}=\sum_x\frac{a_{i,t}(x)a_{k,t}(x)}{\pi_{R,x}}.
\]

The second moment before centering is exactly \(\mathsf A_t\) because
\(\sigma_x^2=1\). Positivity of the subtracted matrix is also the weighted
Cauchy--Schwarz inequality. The same formula holds under every spin law.

The sampling law is fixed at \(R\) throughout \([R,2R]\). On that interval
the actual normalized Gaussian and its physical derivative have a common
Schwartz envelope after division by \(A(R)\); bounded \(k\) pays the
derivative coefficient. Thus for every \((u,v)\),

\[
\frac1N(u,v)\mathsf A_t(u,v)^{\mathsf T}
\le C\frac{W_RR^3}{NA(R)^2}(u^2+v^2)
\le C\frac{n_*(R)}N(u^2+v^2).
\]

The two separate volume factors are necessary: \(W_R\asymp R^3\), and
the weighted lattice square sum costs another \(R^3\). The resulting
\(R^6/A(R)^2\asymp R^3/\chi_{\lfloor R\rfloor}\) is the claimed native
query scale. The polynomial sampling weight is integrable for \(s_0>3/2\);
Gaussian decay pays both inverse-weight square sums and bounded importance
ratios at each fixed \(R\). There is no spatial truncation or unobserved
boundary law.

The true conditional expectation of \(X\) given the record minimizes
squared error in every real direction. Averaging the displayed sampling
risk therefore bounds the full residual covariance by
\(\mathsf A_t/N\). This proves PR41f, with the actual original correlations
retained. It also proves the same bound under the genuine magnetic tilt:
the location kernel is unchanged by that tilt, and the pathwise
configuration calculation is unchanged.

### 11.2 Profiling, finite-strength information, and the summable schedule

The grid-predictor equalities from Section 7.1 are not used for the random
record. Its actual zero-field conditional means replace them. Orthogonality
\(E_0YZ=0\) and its positive residual covariance matrix still give the
same observed \(2\)-by-\(2\) covariance matrix. At each fixed scale the
original \(Y,Z\) are bounded, so the score limits and the positive amplitude
denominator pass to the Schur complement exactly as in Section 8. This gives

\[
j_{R,N}=s-d-\frac{b^2}{1-a},\qquad
0\le s-j_{R,N}\le
\frac{C\,n_*(R)/N}{1-C\,n_*(R)/N}.
\]

The denominator restriction is enforced by a finite initial cutoff.
The bounds are expectations over the independent location randomness,
as the author explicitly states. They do not assert that every fixed
configuration of query locations is informative.

For the finite-strength extension, the actual tangent is
\(\dot\theta Y+\theta\dot tZ\). The same configuration-uniform risk and
the optimal conditional predictor bound give

\[
0\le(I^{\mathrm{full}}-I^{U_{R,N}})[(\dot t,\dot\theta)]
\le C\frac{n_*(R)}N
(\dot\theta^2+\theta^2\dot t^2)
\]

at every real magnetic parameter. There is no nonlinear-grid mixture
factor in this sampling argument. Subtraction from the previously proved
full lower bound, followed by amplitude profiling, is therefore valid on
each bounded magnetic parameter interval once the amplitude coefficient
stays positive.

Finally, with \(R_j=2^jR_0\) and
\(N_j=\lceil R_j^{5/3}(1+j)^p\rceil\), \(p>1\), the inherited original
bound \(\chi_{\lfloor R_j\rfloor}\ge cR_j^{4/3}\) gives

\[
\varepsilon_j=\frac{n_*(R_j)}{N_j}
\le C(1+j)^{-p},\qquad
\sum_j\varepsilon_j<\infty,\qquad
\frac{N_j}{R_j^3}\longrightarrow0.
\]

Each interval has logarithmic length \(\log2\). The lost zero-strength
profiled action is thus absolutely integrable, including the final
partial interval and excluding only a fixed initial segment. Comparing
the finite-record primitive with PR39 proves PR41h. Integrating the
finite-strength lower bound proves the PR29--PR30 analogues as stated.
Neither operation exchanges the pointwise zero-strength limit with an
infinite integral or adds an independent-sample information interpretation.

The query count is finite and smaller than volume order, but the location
law has noncompact support. The author states this explicitly. The
criterion is consequently about finitely many actual spin queries per
physical scale interval, with their locations included; it is not a
deterministic finite-box sufficiency theorem.

### 11.3 Final acceptance

**PASS for the complete final 37,356-byte / 968-LF author object in Section
1.** The original core and the new finite-query application have distinct
author and predecessor-review roles recorded above. The only requested
typographical correction was incorporated. No mathematical correction
remains. The reviewer's draft formatting was repaired before freezing this
report; it changed no author proof and supplies no mathematical evidence.

The established new interface preserves the precise centered
amplitude-primitive question in a finite actual observation experiment.
It does not prove convergence of that primitive or select an exponent,
amplitude, non-Gaussian law, unique full sequence, OS reconstruction, or
conformal covariance. No mathematical program or old checker was run for
this delta.
