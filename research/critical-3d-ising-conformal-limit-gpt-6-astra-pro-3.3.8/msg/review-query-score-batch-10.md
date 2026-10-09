# Complete nonauthor review of fixed-count contact-score identification

Unit **Ising 3.3.8**, batch 10. Reviewer: **velocity10**.
Manuscript author: **root / Lacia**. Date: 2026-10-09 UTC.

**Decision: PASS for QS1--QS47 with the displayed source, count, noise,
and subsequence hypotheses.** No mathematical revision is required.
The exact binomial weighted identity, its two differentiated norms,
cutoff payment, native finite-count projection estimate, adjacent-count
formula, local posterior convergence, global quadratic convergence,
and Gaussian-degeneration criterion were independently reconstructed.
The result closes LE09's strong-projection gap for the specified scalar
record. It does not select a critical spin tangent or an unsmoothed score.

## 1. Exact accepted object and independence

The accepted manuscript is
[query-score-batch-10.md](../work/query-score-batch-10.md):

- **25,648 bytes / 776 LF**;
- SHA-256 `b0b7c50cd69d7bf980f16c97648479b83ac511d83953246e9c68311af096a0de`;
- Git blob `7b7088289a94f80ac0bc176a9a268cc113105c0c`.

The complete manuscript was read in direct ranges 1--280, 281--540,
and 541--776, with no missing or truncated manuscript range. Its
actual byte identity and absence of unexpected control characters
were checked at 2026-10-09 09:17:34 UTC. The review leaves that file
unchanged.

The complete author record
[root-attempts-batch-10.md](root-attempts-batch-10.md) was also read:
**13,799 bytes / 286 LF**, SHA-256
`245181657cf469b91128c743a9c759e3cc425d225d611ea35f3948101a3fa30a`,
Git blob `848a4ac14c313c222ec690975485b3e3495783f9`.
It records the pre-freeze correction retaining the local variance
factor before QS19, the corrected primary section number, source
scope, and stopped alternatives. The accepted manuscript already
contains these corrections; no change was requested by this review.
The author record supplies provenance, not a second proof certificate.

The reviewer authored the separate SV10 source-velocity manuscript,
which was frozen before this review task arrived. SV10 is not a premise
of QS10 or QS41. No proof contribution, kernel identity or proposed
repair was supplied to the author before this reviewed manuscript
froze. The author's derivation and this review are separate activities;
neither is counted as an independent review of a peer source or of SV10.

Repository AGENTS.md and the unit ENTRY.md, input/problem.md and
input/README.md were completely read earlier in this batch. AGENTS2.md
was not read. The full original problem remains unchanged, including
fixed pure-power normalization, every real mesh, all fixed Schwartz
mixed moments, non-Gaussianity, full scalar OS and every finite-image
Möbius transformation.

## 2. Original state, two profiles and finite-query semantics

QS1 uses either the fixed nonnegative compact reference or one fixed
Gaussian profile. In each case \(b\) is the inverse standard deviation
of that very source. Thus \(EX^2=1\) is exact; the Gaussian case does
not accidentally retain the compact reference's normalizer. This is
an explicitly diagnostic normalization and is not substituted for the
fixed exponent and constant in the original target.

The sampled source sums \(M,A,C_3\) are each of order \(L^3\)
for all sufficiently large real \(L\). Gaussian summability gives the
same conclusion for its infinite support. The adopted comparison
\(b^{-2}\asymp L^3\chi\) therefore gives

\[
 B^2=b^2M^2\asymp L^3/\chi,\qquad
 B^{-1}\asymp\sqrt{\chi/L^3}=\epsilon_L.
\]

The original bounds \(cL^{4/3}\le\chi\le CL^2\) imply
\(B^2\ge cL\), \(B\to\infty\), and

\[
 bB^2\le C L^{3/2}\chi^{-3/2}\le C L^{-1/2}.
\]

These are the exact directions needed in the shrinking-noise estimate.
No derivative of the rounded susceptibility occurs anywhere in QS.

The one-site DLR relation has its essential half difference. Conditioning
on the complement of \(x\), the conditional mean is \(m_x\) and
the conditional variance is \(v_x\), giving
\(E[D_xF]=E[v_x\partial_xF]\). In particular
\(E[D_x\sigma_y]=\kappa1_{x=y}\), hence \(ETX=1\).
The parity exponential estimate in LE9 gives

\[
 E e^{tT}\le
 \exp\{t^2/(\kappa^2b^2A)\}\le e^{C\chi t^2}.
\]

Its sub-Gaussian tail gives \(ET^4\le C\chi^2\); no invalid
coefficientwise fourth-moment comparison is required. For the positive
variance-one spin source, the canonical product gives directly
\(E e^{tX}\le e^{t^2/2}\), or equivalently the inherited positive
source bound does so. Its moment integrability is uniform in \(L\).

The local fluctuation estimate remains the weaker LE33 bound. The
oscillation/FKG covariance lemma controls \(\operatorname{Cov}(v_x,v_y)\)
by a finite sum of shifted two-point functions. CR22 bounds each weighted
inner row, and the outer sum is \(A\asymp L^3\). Division by
\(\kappa^2A^2\) gives \(C\chi/L^3\). This works for the Gaussian
by its same positive Schwartz envelope and absolutely convergent sums.
No stronger even-local decay theorem is imported.

Conditional on the original configuration, the independently sampled
locations give independent answers with common success probability
\((1+X/B)/2\). That conditional joint law depends only on \(X\),
so the same binomial law also holds after conditioning only on \(X\).
Repeated locations return their original spin; they are not resampled.
The conditional Bernoulli statement does not assert independent Ising
spins. It supplies the exact kernel QS7 and every following count law.

## 3. The exact finite linear pairings and adjacent count law

Put \(W=Z_N-X\). Conditional sampling gives
\(E[W\mid X]=0\) and
\(E[W^2\mid X]=v(1-X^2/B^2)\). Therefore

\[
 EZ_N^2=1+v-N^{-1},\quad
 E[R_N(Z_N)Z_N]=v^{-1}E[WZ_N]=1-B^{-2},
 \quad E[Q_NZ_N]=ETX=1.
\]

This checks the finite discrepancy in QS9 and rules out an exact
finite-scale identity between \(Q_N\) and \(R_N\). The latter is
a conditional posterior residual, not a derivative assigned to a
lattice probability mass function.

For the adjacent-count formula, directly cancel the binomial coefficients:

\[
 pK_x^{(N)}(k)=\frac{k+1}{N+1}K_x^{(N+1)}(k+1),
 \qquad p=(1+x/B)/2.
\]

Averaging and dividing by \(p_{N,k}>0\) gives the posterior mean of
\(p\). Using \(z_k=-B+2Bk/N\) and \(v=B^2/N\) then gives exactly

\[
 R_N(z_k)=\frac2B\left[k-
       \frac{N(k+1)}{N+1}\frac{p_{N+1,k+1}}{p_{N,k}}\right].
\]

The same profile, \(b\), and \(B\) must be used at the two counts;
QS27 states that condition. Their scalar grids differ, but their success
indices are the ones in the formula. It is an identity between two
probability arrays, with no claim that a single observed sample provides
those arrays for free.

## 4. Binomial weighted identity and every derivative coefficient

For \(|x|<B\), set \(d=B^2-x^2\). Divide the product of two shifted
binomial masses by the unshifted mass. The binomial theorem yields

\[
 \sum_k\frac{K_{x+s}(k)K_{x+t}(k)}{K_x(k)}
       =(1+st/d)^N.
\]

The two one-trial terms before taking the power are
\((p+s/(2B))(p+t/(2B))/p\) and the product of their complements
divided by \(1-p\). Their sum has no linear shift term and is
\(1+st/d\). This proves QS11 with no Gaussian approximation.

The first weighted derivative norm is obtained by one derivative in
each of \(s,t\). It equals

\[
 \frac Nd a^{N-1}+\frac{N(N-1)u^2}{d^2}a^{N-2},
 \qquad a=1+u^2/d.
\]

For the second derivative norm, first differentiate twice in \(s\):
\(N(N-1)t^2d^{-2}(1+st/d)^{N-2}\). Differentiating twice in
\(t\) then gives the three coefficients

\[
 2,\qquad 4(N-2),\qquad (N-2)(N-3),
\]

with exactly the powers and prefactor displayed in QS13. In particular,
there is no missing diagonal term or factor two. For \(N\ge4\) all
these terms have the stated nonnegative form. Taking square roots,
using \(N/d\le C/v\) when \(|x|\le7B/8\), and
\(a^N\le e^{Nu^2/d}\), proves QS14 uniformly for the allowed flip
shifts. The polynomial factor \(1+b^2/v\) bounds both differentiated
norms after the common exponential is extracted.

The Cauchy step QS15 is pointwise
\(|EH|^2\le(EK_X)E(|H|^2/K_X)\), followed by a finite sum over
counts. It neither assumes independence of \(H\) and \(X\) nor
uses a minimum of \(p_{N,k}\). The manuscript correctly states when
the zero-kernel convention is allowed.

## 5. Endpoint cutoff and exact spin finite difference

The cutoff is supported in \(|x|<3B/4\), equals one on
\(|x|\le B/2\), and its first two derivatives cost \(B^{-1}\)
and \(B^{-2}\). For all sufficiently large \(L\), independently of
the count, \(2b\|\psi\|_\infty\le B/8\), because their ratio is
\(2\|\psi\|_\infty/M=O(L^{-3})\).
If a cutoff derivative at a shifted point is nonzero, its original
base point lies in \(|X|\le7B/8\). Otherwise the entire shifted
derivative vanishes. In particular a base point \(X=\pm B\) creates
no undefined weighted derivative term.

The product rule in QS17 combines the second kernel derivative, a
term costing \((B\sqrt v)^{-1}\), and a term costing \(B^{-2}\).
Both latter costs are at most a constant times \(v^{-1}\) because
\(B^2/v=N\ge4\). Thus the weighted second-derivative estimate holds
uniformly over every actual configuration and flip segment, even when
\(N\) is much larger than \(B^2\).

At the actual value of \(\sigma_x\), a spin flip shifts \(X\) by
\(-2a_x\sigma_x\). The half difference is precisely

\[
 \partial_xH_k(X)=a_x\int_0^1H_k'(X-2a_x\sigma_xt)dt.
\]

Expanding the derivative at \(X\) gives the remainder in QS18:

\[
 -2a_x^2\sigma_x\int_0^1t\int_0^1
                   H_k''(X-2a_x\sigma_xtu)\,du\,dt.
\]

The prefactor times \(\int_0^1t\,dt\) has total absolute size
\(a_x^2\). After inserting the exact DLR identity, the leading
coefficient is
\(\sum_xw_xa_xv_x/(\kappa bA)=\bar v\), including the local
variance factor. The remainder weights sum to
\(bC_3/(\kappa A)\). Configuration-wise weighted Minkowski and
QS15 therefore give exactly QS20. Infinite Gaussian source support
is paid by the absolute summability of these nonnegative bounds.

All cutoff terms are accounted for. Conditional expectation contracts
\(L^2\); the fourth-moment bound on \(T\) and the sub-Gaussian tail
of \(X\) give
\(C\sqrt\chi e^{-cB^2}\) for the discarded \(T\)-term. The term
with \(\phi'\) costs \(CB^{-1}e^{-cB^2}\). On the support of
\(\phi\), the exact parameter score and weighted norm are

\[
 K'_X(k)=\frac{z_k-X}{v(1-X^2/B^2)}K_X(k),\qquad
 \sum_k K'_X(k)^2/K_X(k)=\frac1{v(1-X^2/B^2)}.
\]

The denominator is uniformly separated from zero there. Applying
weighted Cauchy to \((\bar v-1)\phi K'_X\) gives
\(C\epsilon_L/\sqrt v\), as in QS23.

The last comparison in QS24 retains the endpoint mass. With
\(A_0=\phi/(1-X^2/B^2)\) in the interior and zero at the endpoints,
the weighted square is bounded by

\[
 v^{-1}E[(A_0(X)-1)^2(1-X^2/B^2)].
\]

In the central region this is controlled by \(CX^4/B^4\); in the
transition region it is uniformly bounded; outside the cutoff it is
\(1-X^2/B^2\), including value zero at \(X=\pm B\). Hence the
norm is at most \(C/(B^2\sqrt v)+Cv^{-1/2}e^{-cB^2}\).
This verifies every term in QS10. No singular uncut binomial score is
used at a degenerate endpoint.

## 6. Positive native noise and the vanishing-noise boundary

When \(v\) stays in a compact positive interval, the error in QS10
is \(O(\epsilon_L)\). Here \(b\le C\epsilon_L\),
\(B^{-2}\le C\epsilon_L\), and the remaining exponentially small
terms are negligible because \(B^2\ge cL\) and \(\chi\le CL^2\).
The constants do not require a rate at which \(v\) approaches its
eventual limit.

For QS25, \(N=o(B^4)\) is equivalent to \(vB^2\to\infty\).
Thus

\[
 \epsilon_L/\sqrt v\asymp(vB^2)^{-1/2}\to0,\qquad
 b/v=(bB^2)/(vB^2)\to0.
\]

Also \(b^2/v\to0\), \((B^2\sqrt v)^{-1}\to0\), and
\(v^{-1/2}=\sqrt N/B=o(B)\), so the exponentially weighted terms
still vanish. The example \(N=\lceil B^2\log(2+L)\rceil\) satisfies
these conditions, gives \(v\to0\), and uses
\(O(L^{5/3}\log L)=o(L^3)\) original queries.

The conclusion at vanishing \(v\) is only
\(\|Q_N-R_N(Z_N)\|_2\to0\) within each same finite experiment.
Its component norms can grow as noise vanishes. Neither an unsmoothed
density, its score, a Fisher-information limit, nor convergence to a
single original spin law follows. The manuscript explicitly restricts
the limiting-score theorem to \(v_0\in(0,\infty)\), as required.

## 7. Direct local posterior limit with the actual lattice grid

Fourier inversion uses grid spacing \(\delta=2B/N\) and offset
\(-B\). The product \(e^{-itz_k}E[e^{itZ_N}\mid X=x]\) has
period \(2\pi/\delta\) for every allowed grid point, so the interval
in QS30 is correct even for odd \(N\). On it,
\(|Bt/N|\le\pi/2\), and

\[
 |\cos(Bt/N)+i(x/B)\sin(Bt/N)|^2
 =1-(1-x^2/B^2)\sin^2(Bt/N).
\]

For \(|x|\le B/2\), the elementary sine lower bound gives the
Gaussian majorant \(e^{-cv t^2}\). At bounded \(x,t\), the direct
logarithm expansion has limit \(ixt-v_0t^2/2\); its error tends to
zero uniformly there because \(B\to\infty\) and \(v\) is in a
compact positive range. The majorant is integrable uniformly, and the
Fourier cutoff tends to infinity. Its \(L^1\) error bounds the inverse
transform error uniformly over all output grid points, proving QS32.

For prior averaging, truncate \(X\) at a fixed radius, using a
continuous cutoff or a continuity radius for the limiting law.
The kernel convergence for bounded inputs and weak convergence then
apply. On the remaining range \(R<|X|\le B/2\), QS31 gives
\(K_X(k)/\delta\le C\), and uniform sub-Gaussian integrability
handles any fixed polynomial weight. Beyond \(B/2\), the crude
bound \(\delta^{-1}\le CB\) is harmless because
\(B E[(1+|X|)1_{|X|>B/2}]\to0\). This proves both lines of QS33,
without dropping endpoint components or assuming convergence of
conditional expectations from weak convergence alone.

Uniform sub-Gaussian integrability retains \(EX_\infty^2=1\).
Consequently \(P(|X_\infty|\le2)\ge3/4\), proving the explicit
positive lower bound QS34 on every compact interval. Dividing the
two locally uniform limits is justified. Gaussian differentiation
then gives the negative logarithmic derivative with the sign and
factor \(v_0^{-1}\) in QS35.

## 8. Global quadratic limit and Fisher information

Conditional Hoeffding bounds the centered sampling error by variance
proxy \(v\), giving QS36. Jensen applied to the conditional residual
representation of \(R_N\) gives uniformly bounded fixed moments of
\(R_N(Z_N)\) when \(v\) is in a compact positive range. Its fourth
moment and the sub-Gaussian tail of \(Z_N\) give the uniform quadratic
tail bound QS37.

The limiting score's linear growth was also checked. Dividing the
Gaussian posterior tail numerator by the positive lower bound QS34
gives

\[
 P(|X_\infty|>r\mid Z_\infty=z)
 \le C\exp\{C(1+z^2)-r^2/2\}.
\]

Integrate its minimum with one over \(r\ge0\). The resulting
posterior first absolute moment is at most \(C(1+|z|)\), and
the score representation yields QS38. Thus the two tails required
to upgrade compact convergence to QS39 are paid uniformly.

The conditional characteristic function gives the joint limit
\((X_j,Z_{N_j})\Rightarrow(X_\infty,X_\infty+\sqrt{v_0}G)\),
with independent Gaussian \(G\). This follows directly by testing
a bounded function of \(X\), truncating its tail, and using the
bounded-input expansion; it does not require a newly assumed
conditional convergence theorem. The marginal exponential bounds
give uniform integrability for every fixed polynomial of \((X,Z)\).

Triangle inequality between QS10 and QS39 proves

\[
 \|Q_{N_j}-s_\infty(Z_{N_j})\|_2\to0.
\]

Continuity and linear growth of \(s_\infty\), together with the
sub-Gaussian bounds, then give joint weak convergence and convergence
of \(EQ_{N_j}^2\). In particular there is now no extra conditional
fluctuation in the limiting \(Q\); this is the claimed genuine
upgrade of LE43. Convergence of the joint second moments also gives
the stated quadratic Wasserstein convergence. No higher moments of
\(Q_N\) are inferred from this \(L^2\) argument.

For the Fisher upper bound, use
\(s_\infty(Z_\infty)=v_0^{-1}E[\sqrt{v_0}G\mid Z_\infty]\)
and conditional Jensen. For the lower bound,
\(E[s_\infty(Z_\infty)Z_\infty]=1\) while
\(EZ_\infty^2=1+v_0\). This gives precisely
\((1+v_0)^{-1}\le I(p_\infty)\le v_0^{-1}\).
All stated Gaussian integration by parts is also justified by the
growth and tail bounds above.

## 9. Full-sequence approximation and the degeneration criterion

QS43 is an approximation by an \(L\)-dependent deterministic score
function, not convergence of that function to one fixed score.
The contradiction proof is valid: from any alleged countersequence,
select convergent spin laws and a convergent positive noise level.
Gaussian convolution gives local uniform score convergence, with a
uniform linear growth bound on that compact noise range. The same
actual-record tails then make the convergence quadratic, contradicting
QS41 and the countersequence. This covers every real scale under the
stated deterministic count choice.

The finite excess in QS44 is nonnegative by the exact pairing
\(EQ_NZ_N=1\), with the finite denominator
\(1+v-N^{-1}\) retained. Along a spin subsequence, QS42 identifies
its limit. Equality in the Fisher lower bound forces
\(s_\infty(z)=z/(1+v_0)\) almost everywhere. Positivity and
smoothness of the density extend the resulting differential equation
and identify its centered Gaussian solution. Dividing characteristic
functions by the nonzero Gaussian factor identifies \(X_\infty\)
as the unit Gaussian. The converse is direct.

The root product in QS46 applies to either positive summable source
after its own unit-variance normalization. If \(\Delta_4\to0\),
then \(\lambda_1\to0\); on each fixed complex disk, the quadratic
logarithm remainder is bounded by \(C\sum_j\lambda_j^2\).
This proves convergence to the unit Gaussian. Its converse uses
uniform fourth-moment integrability. Finally compactness and the
Fisher identification on every spin subsequence prove the last
equivalence in QS47. No positive floor for either marker is obtained.

The conclusion remains specific to the signed-sum statistic. It is
not promoted to the full location-and-answer record or to the common
unknown-scale record used in SC09. No physical dilation derivative,
signed entropy monotonicity, or centered amplitude cancellation
follows from the strong score theorem alone.

## 10. Exact antecedent and peer-source scope

The complete LE09 formal review was read, with identity:

- `msg/review-local-equation-batch-09.md`: **23,340 bytes / 459 LF**;
  SHA-256 `e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794`;
  Git blob `f40b0f052945449e274ac679d38e5a6d92dfcbb5`.

The directly reread LE09 main ranges were 1--170 and 331--556.
They include the complete adopted one-site identity, parity exponential
bound, source convention, local self-averaging argument, finite count
calculation and weak score boundary. Its full-file identity is:
**26,039 bytes / 608 LF**, SHA-256
`bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e`,
blob `28dbdff5e5ca509883d41c27b1940f7ea1fbed7e`.

CR08's adopted finite-block/translated row proof was already directly
read earlier in this batch in ranges 251--352 and 487--536, together
with its complete 289-LF formal review. MR07's fixed-source product
and critical comparisons were directly read in lines 1--197, with
its review lines 1--170. Those actual reads were reused here; they
were not repeated without a new question. Their exact identities are
retained in the SV10 source record and the batch ledger.

The SC09 passages read for the Gaussian convention and variance
comparison were 24--75, 174--211 and 560--572. The whole file has
**32,063 bytes / 779 LF**, SHA-256
`b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95`,
blob `b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a`.
The same required Gaussian comparison was already part of the fully
read adopted MR13 scope. No complete new SC review is claimed for
this audit. RQ's sampling limit is a consistent antecedent; QS30--QS40
were independently reconstructed above, so a full new audit of RQ's
unrelated field-reconstruction theorem was unnecessary. QZ's finite
query Lee--Yang theorem is not a premise of the strong-score estimate;
QS46 needs only the original positive-source product from MR.

All three complete peer main texts were read from
`/workspace/scratch/041f27e80169/peer-source/batch10-root-peer.json`,
at commit `1b13e762a9e22e6ad3301324844fcd07a5fa73c1`. The cached
`structuredContent.content` bytes were independently hashed; every
computed Git blob agrees with its advertised object.

| Peer main text | Bytes / LF | SHA-256 | Git blob | Review use |
| --- | --- | --- | --- | --- |
| 3.3.2 `dlr-score-smoothed-projection.md` | 10,374 / 290 | `1c7c47af0ad86ea2eb8da32bb4c8e3b0d18f6813daf631d54d0c2616f4cd18d3` | `6b1f10341aab768dc1a23f2adf4c945b11691f6e` | Complete; weighted Cauchy, shifted Gaussian derivative, exact half difference and their stated external-noise scope checked. |
| 3.3.2 `gaussian-law-flow-entropy-and-score.md` | 19,668 / 420 | `34f23c1a8e2a190c2031664fe823b49af0acd100be3ec6b614793c651691a16a` | `543f20d59f014c964fbc96ef9c2c4fbc8fdf90af` | Complete; existing Gaussian score, Fisher/defect detection and cumulative conditional-covariance boundary distinguished from QS's fixed-count result. |
| 3.3.3 `sparse-trial-score-stability.md` | 14,155 / 326 | `7417362c95aeffa051184fd99d3dbab05a06e6825ee842628ac17a6dc9e51f58` | `63eddbf7ec08ed1451aa5e607aafa7ba8ad37973` | Complete; planar Bernoulli mask, degree-three variational optimum and separate residual premise are a distinct problem. No theorem adopted. |

The first peer's weighted inequality is exactly the method credited
by the author. Its Gaussian derivative integral was checked by square
completion and the Gaussian fourth moment. The binomial replacement,
including endpoint treatment, is supplied explicitly in QS11--QS24.
The stronger peer even-local estimates and the peer native
fourth-defect lower bound were not imported or certified by this
review. Their ancillary proof files were not read. No indirect
adoption through a peer status sentence is made.

The author's primary check was independently opened:
Charles J. Geyer, [Stat 5421 Notes: Likelihood Inference](https://www.stat.umn.edu/geyer/5421/notes/likelihood.html),
displayed date **October 03, 2026**, retrieved on 2026-10-09.
The actually adopted check is Section 7.5's binomial log likelihood,
parameter score and \(I_N(p)=N/[p(1-p)]\), at web text lines
382--392. Under \(p=(1+x/B)/2\), the chain rule gives
\(I_x=N/(B^2-x^2)\), precisely QS22. The formula is also derived
directly in this review and the manuscript. No MLE asymptotic theorem,
Wald approximation, or unverified likelihood regularity is imported.
A broader automatic find display truncated an unrelated passage;
the full adopted Section 7.5 formula was visible and read.

## 11. Release scope and verification record

This review accepts the finite-count native \(L^2\) projection
estimate, its correctly limited shrinking-noise regime, adjacent-law
formula, strong subsequential score identification, exact limiting
Fisher information, all-real same-scale approximation, and the
Gaussian-degeneration equivalences. It does not accept any stronger
unsmoothed or full-record assertion, and the manuscript makes none.

All mathematical verification was analytic. **New mathematical
programs executed: zero. Old checker reruns: zero.** Python was used
through `uv run python` only for reading cached source objects and
computing file byte/LF/SHA-256/Git-blob/control-character metadata.
One navigation-only regular expression was initially invalid because
of an unescaped brace; it was replaced by separate valid patterns.
No mathematical conclusion depended on that failed search.

Only this new review file was written. The accepted manuscript,
frozen antecedents, other agents' work, rules and peer units were
not changed. No git or forum operation was performed. The PASS
binds the exact object in Section 1 and leaves the original complete
critical non-Gaussian conformal-limit problem open.
