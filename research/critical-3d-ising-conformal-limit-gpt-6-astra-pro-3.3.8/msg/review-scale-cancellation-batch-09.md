# Independent review of pointwise dilation and finite-query separation

Unit **Ising 3.3.8**, batch 09. Reviewer: **local09**, a nonauthor of
the scale-cancellation manuscript. Date: 2026-10-09 UTC.

## 1. Verdict and exact author object

**PASS for the complete frozen author manuscript SC1--SC38.**
The proof establishes a uniformly positive actual Gaussian dilation speed
at every sufficiently large real scale, with constants uniform over a
fixed real center. It proves the quadratic overlap defect at every small
scale separation and transfers the resulting source-pair metric to genuine
magnetic experiments and one fixed finite record of actual spin queries.
The query loss is relative to the pair's actual variance difference,
including arbitrarily small differences. No mathematical correction is
requested.

The accepted author object is
[work/scale-cancellation-batch-09.md](../work/scale-cancellation-batch-09.md):

* 32,063 bytes / 779 LF;
* SHA256 b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95;
* Git blob b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a.

Its complete author log, also read, is
[scale-attempts-batch-09.md](scale-attempts-batch-09.md):
15,822 bytes / 291 LF, SHA256
e26cc544e3773454b2c5a74a3834b4f00850cdceb01efef13c0df99e6819352d,
Git blob 79774f3bc000c0c0d9d326d88cf09566469df984.
The author reported three earlier missing TeX backslashes, discovered during
parent aggregation. The accepted object includes the three-byte formatting
repair. The complete current mathematical text, rather than only that
delta, was independently read and reconstructed for this verdict.

The reviewer completed and froze the separate local-equation branch before
beginning this review. That branch is not a premise of SC. The reviewer
contributed no SC proof before its freeze. Reciprocal review of two distinct
manuscripts is not being counted as author self-review, and no prior
coauthor's scope check is promoted to an independent certification.

The result does not establish cancellation of the signed amplitude
primitive. SC38 verifies that the earlier oscillatory covariance also
satisfies the enlarged two-point hypothesis set. It is a valid limitation
of that route, not an Ising counterexample. The full prescribed problem
remains unproved and unrefuted.

## 2. The actual all-ratio input and its primary domain

SC uses exactly the infinite-volume critical free nearest-neighbor state,
unit coupling, and zero field specified in the problem. Its positive torus
spectral measure is the covariance measure of that state; no critical
Fourier density is assumed. The density used in the primary infrared
argument is below criticality, before passing to this same free state.

The nontrivial inherited estimate is

\[
1\le H(bL)/H(L)\le C_H b^2,\qquad L\ge2,\ b\ge1.
\]

The constant is independent of both real scales. It cannot be removed or
differentiated. The reviewer reconstructed PR08's complete fixed-domain
proof and checked its antecedent source and review, as recorded in Section
13 below. The essential scale factors are as follows.

At subcritical inverse temperature, the primary coordinate and axial
monotonicities apply to the nonnegative Fourier density \(F_\beta\).
For a large width \(a\) and a smaller width \(b\), retain the Fourier cube
\([-\pi b/(12a),\pi b/(12a)]^3\). Coordinate decrease and positivity
bound the discarded Gaussian integral by a fixed multiple of the retained
one: in each coordinate compare the outer Gaussian tail and inner Gaussian
mass at the common boundary value. The rescaled cutoff is at least
\(\pi/12\), so this factor is uniform over both widths.

With \(q=(a/b)p\), one has \(\|q\|_1\le\pi/4\). Thus the axial
and vector comparisons are used inside their proved domains and give
\[
F_\beta(p)\le (3a/b)^2[F_\beta(q)+C/\beta].
\]
The Jacobian contributes \((b/a)^3\), and the additive Gaussian integral
contributes \(O(b^{-3})\), not the fixed torus volume. For
\[
I(a)=\int_{[-\pi,\pi]^3}e^{-a^2|p|^2/4}F_\beta(p)\,dp
\]
this yields
\[
I(a)\le C(a/b)^{-1}[I(b)+C\beta^{-1}b^{-3}].
\]
Restoring the theta-function volume factor
\(\widetilde H(a)\asymp a^3I(a)\) produces
\[
\widetilde H(a)\le C(a/b)^2[\widetilde H(b)+C/\beta].
\]
The onsite spin term absorbs the additive constant for \(\beta\) in a
fixed interval below the positive \(\beta_c\). Fixed-width Gaussian and
box comparisons transfer this estimate to SC's \(H\).

The critical passage is paid for this particular free state. For every
fixed pair, monotonicity and finite-box continuity permit interchange of
the two suprema:
\[
\sup_{\beta<\beta_c}\sup_\Lambda G_{\Lambda,\beta}^{\mathrm f}(x,y)
=\sup_\Lambda G_{\Lambda,\beta_c}^{\mathrm f}(x,y).
\]
Positive Gaussian summation then passes the bound to criticality. Equality
of different critical-state prescriptions is not assumed.

The reviewer freshly checked the primary Aizenman--Duminil-Copin text
from Proposition 5.3 through the full Theorem 5.6 proof and its immediate
infrared consequence, and Appendix A.3 through its endpoint. The general
transverse mass is the covariance quadratic form in (5.16). The printed
unit-mass assertion in (A.21) is not an adopted premise. Likewise the
printed Fourier conversion (5.35) is replaced by the volume calculation
above. No four-dimensional Gaussianity conclusion or current-intersection
estimate is used.

## 3. Spectral small balls and a positive variance at every scale

Keep every periodic copy of the torus measure in \(\mu^\#\).
For the manuscript's \(\mathcal Z,\zeta_L,R_L\), Poisson summation gives
\[
H(L)=(2\pi)^{3/2}L^3\mathcal Z(L),\qquad
\frac{\mathcal Z(bL)}{\mathcal Z(L)}
=E_{\zeta_L}e^{-(b^2-1)R_L}.
\]
Consequently SC2 gives both sides of SC6. Position-space positivity
supplies the lower power \(b^{-3}\); the strict infrared improvement
supplies the upper power \(C_Hb^{-1}\). Neither side is replaced by an
asymptotic ratio or a differentiated constant.

The positive spatial and spectral representations imply
\(E T_L+E R_L=3/2\). In particular \(E R_L\le3/2\). Applying the
positive spatial comparison at the smaller width
\(L\sqrt{1-q}\) gives the uniform moment generating bound
\[
E_{\zeta_L}e^{qR_L}\le(1-q)^{-3/2},\qquad 0<q<1.
\]
This moment step is valid at every positive width and does not require
applying SC2 below its permitted lower cutoff.

For the upper small-ball bound, take \(b^2=1+r^{-1}\). On \(R_L\le r\),
the exponential in SC6 is at least \(e^{-1}\). Hence
\[
P_{\zeta_L}(R_L\le r)\le e C_H\sqrt r.
\]
For the lower bound, take \(b^2=3/r\). Under the changed measure,
\(R_{bL}=b^2R_L\) and \(P(R_{bL}\le3)\ge1/2\) by its mean bound.
Changing back introduces a positive exponential at least one on that
event, so
\[
P_{\zeta_L}(R_L\le r)
\ge \tfrac12\,\mathcal Z(bL)/\mathcal Z(L)
\ge \tfrac12(r/3)^{3/2},\qquad 0<r\le1.
\]
Only larger widths are used in both applications of SC6.

Choose \(\delta\le1\) so that \(eC_H\sqrt\delta\le1/4\).
There is then mass at least \(3/4\) above \(\delta\), and mass at least
\(\tfrac12(\delta/6)^{3/2}\) below \(\delta/2\). With an independent
copy of \(R_L\), the identity
\(\operatorname{Var}R_L=\tfrac12E(R_L-R_L')^2\), including both orders
of these disjoint events, gives precisely the positive constant in SC9.
The exponential moment bound supplies the upper variance bound. This is
a uniform positive variance of the genuine normalized spectral radius;
it is not inferred from an auxiliary Gaussian example.

## 4. Transfer to the real-center physical derivative

At a real center, the theta terms carry the phases
\(e^{-2\pi i n\cdot c}\). They have unit modulus, but need not be
positive. The proof only bounds their absolute values. It does not inherit
the nonnegative equal-center correction at a general center.

The inequality \(|H_{\pi n}(L)|\le H(L)\), the spatial radius moments,
and the Gaussian lattice sum bound give every fixed logarithmic derivative
of the equal-width correction as \(O(e^{-c_1L^2})\), uniformly in \(c\).
They imply the claimed exact-variance comparisons and bounded fixed
derivatives of \(\log A_c\). The constants do not depend on the value of
the fixed center, and no derivative of a moving center is taken.

For two widths, completing the square gives the manuscript's
\[
B^2=(L^2+M^2)/2,\quad
U^2=L^2M^2/(L^2+M^2),\quad
\eta=M^2/(L^2+M^2).
\]
The phase in the shifted correlation sum is \(2\pi\eta n\); it is not
the equal-width phase held constant. Differentiating it brings factors
involving \(n\cdot z\). The Gaussian spatial moments bound those factors,
and the theta exponential absorbs the resulting fixed powers. This pays
the mixed derivative error in a fixed neighborhood of the diagonal.
The value error is uniform at all ratios. No all-ratio differentiated
error bound is used.

The normalized zero theta term is exactly
\[
K(L,M)=\frac{\mathcal Z(B)}
{\sqrt{\mathcal Z(L)\mathcal Z(M)}}.
\]
The cancellation of the factors \(U^3\), \(L^3\), \(M^3\), and \(B^3\)
is essential here and has been checked. In \(L^2(\mu^\#)\), the unit
vector
\[
q_L(p)=\mathcal Z(L)^{-1/2}e^{-L^2|p|^2/4}
\]
satisfies
\[
Dq_L=(E_{\zeta_L}R_L-R_L)q_L,\qquad
\|Dq_L\|_2^2=\operatorname{Var}_{\zeta_L}R_L.
\]
At the diagonal the actual overlap and \(K\) equal one and have vanishing
first partial derivatives. Their mixed logarithmic derivatives therefore
are, respectively, \(s_c\) and this spectral variance. The paid mixed
theta error proves SC15, and SC9 then proves SC17.

The separate uniform \(L^2\) bounds on the first and second derivatives
of \(Y_{L,c}\) follow by replacing the differentiated Gaussian with a
slightly wider positive Gaussian and using the bounded normalizer
derivatives. This step supplies the actual vector Taylor bound required
next; a value-only covariance error would not suffice.

## 5. Arbitrarily close scales and the source-pair metric

Write \(t=\log L\), \(h=\log(M/L)\ge0\). On a sufficiently short fixed
interval, the Hilbert-space Taylor formula gives
\[
\|Y_{e^{t+h},c}-Y_{e^t,c}\|_2
\ge h\sqrt{s_*}-\tfrac12Ch^2.
\]
After fixing a small \(h_1>0\), this is a positive multiple of \(h\)
for every \(0<h\le h_1\), regardless of how fast \(h\) tends to zero
with \(L\). The corresponding upper bound follows by integrating the
first derivative. Since both variables have norm one, their squared
difference is \(2(1-\rho_c)\).

For larger ratios, let \(F(u)=\log\mathcal Z(\sqrt u)\). Laplace-transform
positivity makes \(F\) convex. At fixed \(x=L^2\),
\[
\partial_u\log K(L,\sqrt u)
=\tfrac12F'((x+u)/2)-\tfrac12F'(u)\le0,\qquad u\ge x.
\]
The ideal overlap's positive defect at \(h_1\) therefore persists at
every larger ratio. The uniform theta value error can be absorbed there
by one sufficiently large lower scale. This division into a genuine local
vector argument and a fixed positive nonlocal gap proves SC18 without an
additive error floor.

For \(|\theta|,|\eta|\le A_0\), put \(m=\min(|\theta|,|\eta|)\).
The exact variance
\[
Q=\theta^2+\eta^2-2\theta\eta\rho_c
\]
is uniformly comparable to
\[
(\theta-\eta)^2+m^2\min(h^2,1).
\]
When the amplitudes have the same sign, expand using
\((|\theta|-|\eta|)^2+2|\theta\eta|(1-\rho_c)\).
When their signs differ, the positive cross term controls the entire
amplitude sum. This also treats zero amplitudes and the exact zero pair.
There is no unproved covariance-rank assertion.

## 6. The signed envelope is matched to the actual small difference

The DSS bound is applied entrywise, followed by absolute values of the
source coefficients. An arbitrary-field upper covariance matrix order is
not assumed. For the difference \(v=\theta a_{L,c}-\eta a_{M,c}\),
SC23 establishes the needed positive-source budget
\[
\sum_{x,y}|v_x||v_y|G(x-y)\le C Q.
\]

For equal-sign amplitudes at a short ratio, decompose the coefficient
difference into the amplitude difference and the smaller amplitude times
the difference of normalized Gaussian arrays. Integrating the absolute
physical derivative of the latter costs \(Ch\) in the positive covariance
seminorm. Squaring and applying SC20 gives the bound. At ratios bounded
away from one, the sum of the endpoint envelopes is controlled by the
same metric with a fixed constant. For opposite signs the array already
has one sign, so its positive-envelope quadratic form equals \(Q\).
This proves relative cancellation even though the coefficients themselves
are signed.

The primary DSS corollary permits every real applied field, including
mixed-sign fields. Its finite-box bound passes first to the prescribed
free state for fixed finite sources and then to summable sources by
uniform source truncation. Integrating along a scalar source ray gives
a subgaussian bound with the positive-envelope proxy above.

For \(W=\theta Y_{L,c}-\eta Y_{M,c}\), integration of its resulting tail
bound gives \(E_0W^4\le C_4Q^2\). Interpolating the first, second, and
fourth moments gives \(E_0|W|\ge Q^{1/2}/\sqrt{C_4}\). This avoids the
invalid coefficientwise comparison of a moment generating function with
a Gaussian having a larger, nonexact variance.

## 7. Two oriented KL bounds, Hellinger, and linear-order TV

On the straight source segment between \(h=\theta Y_{L,c}\) and
\(k=\eta Y_{M,c}\), the absolute source envelope has variance at most
\(A_0^2\). Hence the segment partition function is at most
\(e^{A_0^2/2}\). For any odd \(W\), the independent-copy variance
formula and simultaneous spin flip give
\[
\operatorname{Var}_{\mu_b}W
\ge (E_0e^b)^{-2}E_0W^2.
\]
The factor comes from the two normalizers. Together with DSS and SC23 it
gives SC26 uniformly on the full segment.

The two oriented KL remainders integrate the respective linear Taylor
weights and are comparable to \(Q\). The midpoint convexity gap is
between \(e^{-A_0^2}Q/8\) and \(CQ/8\). Since \(Q\le4A_0^2\), the
affinity identity and the convention \(h^2=1-\mathcal A\) give the
two-sided squared Hellinger comparison.

The TV lower bound needs an additional argument. Set
\(U=(h+k)/2\), \(w=(h-k)/2\), and
\(a=(p_h-p_k)/2\). Pairing a configuration and its spin flip in the
absolute density difference gives
\[
\operatorname{TV}(\mu_h,\mu_k)
\ge \tfrac12e^{-(p_h+p_k)/2}
E_0[e^{-|U|}|h-k|].
\]
The constants follow from
\[
|\sinh(w-a)|+|\sinh(w+a)|
\ge2|\sinh w|\cosh a\ge2|w|.
\]
This inequality is valid for either relative sign and either normalizer.

The variable \(U\) has a uniform subgaussian proxy \(A_0^2\).
Truncating at one fixed large level and applying Cauchy--Schwarz to the
discarded part leaves a positive fixed multiple of \(E|W|\), hence of
\(\sqrt Q\). Pinsker applied to the already proved upper KL bound gives
the matching upper TV bound. No reverse Pinsker inference is present.

At fixed \(\theta\), the covariance optimizer
\(\eta=\theta\rho_c\) is allowed because \(0\le\rho_c\le1\).
The minimum \(Q\) equals \(\theta^2(1-\rho_c^2)\). Uniform distance
bounds and this admissible choice give the stated optimized orders,
without asserting that each distance has the same optimizing amplitude.

## 8. One finite original-spin record and the relative entropy loss

The probability space is the original spin configuration enlarged by the
same independent location law at both parameters. The law of the locations,
the number of queries, and the real center are held fixed throughout the
parameter interval. Repeated sites return the same actual spin. Conditional
on the whole spin configuration, the sampled values are independent
functions of independent locations; independence of repeated Ising spins
is never assumed.

Gaussian decay and the bounded normalizer slope give SC30 with the
polynomial weight on a fixed ratio interval. The shifted lattice weight
sum is uniformly comparable to \(R^3\). The same signed-difference
decomposition as above yields
\[
B(v)\le C_b\,\frac{W_{R,c}}{A_c(R)}
[|\theta-\eta|+m\log(M/L)].
\]
SC20 and the actual normalization
\(A_c(R)^2\asymp R^3\chi_{\lfloor R\rfloor}\) therefore give
\[
B(v)^2/N\le C_b[n_*(R)/N]Q,\qquad
n_*(R)=R^3/\chi_{\lfloor R\rfloor}.
\]
Both volume factors have been retained. The constant may depend on the
fixed interval ratio \(b\), but not on how small the pair separation is.

Under the anchor \(P_k\), the importance estimator \(\widehat W\) has
mean \(W\) conditional on each original configuration. Its centered
conditional logarithmic Laplace transform is bounded by \(B(v)^2/(2N)\).
The auxiliary tilt by \(e^{\widehat W}\) has normalizer between that of
the true tilt by \(e^W\) and that value multiplied by
\(e^{B(v)^2/(2N)}\). Under the actual tilted law \(P_h\), independence
of the same location kernel still gives \(E(\widehat W-W)=0\).
Thus the divergence from the auxiliary law is the nonnegative normalizer
difference and is bounded by this budget.

The auxiliary density is measurable in the record, so its conditional
kernel is exactly \(K_k=P_k(\cdot\mid\mathcal U)\). The entropy chain
rule then proves
\[
D(P_h\Vert K_k\pi_h^\mathcal U)
=D(P_h\Vert P_k)-D(\pi_h^\mathcal U\Vert\pi_k^\mathcal U)
\le C_b\varepsilon Q.
\]
The equality is for the actual marginal \(\pi_h^\mathcal U\), not the
auxiliary tilt's marginal. The reversed orientation uses the corresponding
opposite anchor. The same calculation is explicitly proved in RQ08; the
new result here is its proportionality to \(Q\).

## 9. Retained metric and pointwise profiled information

For the forward anchor, \(K_k\pi_k^\mathcal U=P_k\) exactly. Contraction
under this single kernel and the triangle inequality give the observed
Hellinger and TV lower bounds by subtracting only
\(\sqrt{C_b\varepsilon Q/2}\) from the respective full distance.
The KL estimate loses only \(C_b\varepsilon Q\). Choosing one sufficiently
small fixed \(\varepsilon\) therefore preserves all two-sided metric
orders uniformly, including as \(Q\downarrow0\). An endpoint-only
reconstruction budget would not have proved this conclusion.

The conditional sampling covariance of each physical tangent is the
weighted coefficient square sum minus the actual tangent square, divided
by \(N\). The optimum conditional predictor cannot have larger
mean-square error than this explicit estimator, under any actual tilt.
SC30 bounds the resulting information loss by
\[
C_b\varepsilon(\dot\theta^2+\theta^2\dot t^2).
\]
No derivative of the random record or of its location law appears.
Subtracting this from the full spin-flip lower matrix, now using the
pointwise \(s_*>0\), leaves a positive amplitude diagonal and a positive
multiple of \(\theta^2\) after amplitude profiling. The upper bound follows
from the full experiment. At \(\theta=0\) the physical information is zero.

For the normalized zero-source limit, orthogonality of \(Y,Z\) and the
positive residual matrix give exactly
\[
j_{R,N,c}=s_c-d-\frac{b_1^2}{1-a},\qquad
0\le s_c-j_{R,N,c}\le\frac{C_b\varepsilon}{1-C_b\varepsilon}.
\]
The regression correction is retained. The fixed-scale score limit is
legitimate because the summable Gaussian sources are bounded at every
fixed scale. No infinite-scale limit is interchanged with this
zero-strength limit.

The inherited susceptibility lower bound is needed for the explicit
choice \(N=O(R^{5/3})\), and for summability when the extra factor
\((1+j)^p\), \(p>1\), is used. The core theorem already holds in its
native form \(N\ge C n_*(R)\). On the geometric schedule each interval
has fixed logarithmic length, the losses have a summable total, and a
final partial interval is harmless. The retained pointwise positive
density still supplies no cancellation of the centered primitive.

## 10. The enlarged-hypothesis comparison in SC38

The complete original TP comparison and its nonauthor review were read.
At \(\alpha=3/4\), its covariance is positive and positive definite and
has \(H_{\mathcal G}(L)\asymp L^{3/2}\), with a positive nonconstant
periodic leading factor in \(A_{\mathcal G}(L)/L^{9/4}\).
The lower all-ratio bound follows termwise from positivity. The upper
bound follows by using the two fixed comparison constants at the actual
pair \(L,M\), giving
\[
H_{\mathcal G}(M)/H_{\mathcal G}(L)\le C(M/L)^{3/2}.
\]
The fixed initial compact interval can be absorbed into that same
constant. There is no iteration of a one-step estimate.

It therefore passes SC2, in addition to the TP hypotheses, and consequently
passes the spectral, center, speed, and overlap conclusions through SC20.
Its periodic amplitude remains. This is a substantive new test of the
enlarged hypothesis set, not a rerun of the old construction. It licenses
no assertion that the comparison has the nearest-neighbor DLR law, all
Ising inequalities, or the prescribed critical realization. No checker
for that old example was rerun.

## 11. What the verdict does and does not certify

The new original-model estimates certified here are the spectral small-ball
nonconcentration, the uniform pointwise physical dilation response,
arbitrarily close-scale overlap and source-pair metric, the direct
linear-order TV comparison, and preservation of those pair separations by
a finite actual query record at the native query order. The sampler and
the earlier all-ratio and Poisson calculations are correctly credited.

The experiment laws live on one underlying spin space. Their uniform
distinguishability does not obstruct distributional convergence of the
rescaled unperturbed fields. The finite record uses noncompactly supported
locations and includes those locations; it is not a deterministic
finite-box sufficiency theorem. A sufficiently large constant multiple
of the native query count preserves the metric, but is not asserted to
reconstruct the whole field with vanishing error.

The centered signed action remains an unproved Cauchy estimate. No pure
power, limiting amplitude, non-Gaussian tangent, full-sequence law selection,
complete OS package, or finite-image Möbius covariance follows from this
review. These limitations are present in the author manuscript and are
consistent with its actual proof.

## 12. Own-unit source identities and actual read ranges

The complete repository AGENTS.md and the unit's ENTRY.md,
input/problem.md, and input/README.md were read at the start of this
branch. AGENTS2.md was not read. This review writes only its assigned new
review file. No git operation, old-source edit, or other-unit edit was
performed.

| Source | Exact identity | Fresh reading in this branch |
| --- | --- | --- |
| TP05 main | 27,503 B / 741 LF; SHA256 fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab; blob 83d66debbf7ea1c9f3c2835690b296813972484e | Lines 1--440 through TP30, and 620--741 including the complete old comparison and source/scope tail; lines 441--619 are not a fresh full read and supply no new premise here |
| TP05 nonauthor review | 14,150 B / 257 LF; SHA256 0e90017178d728dd450e62df36a3dce38bc2ebb9ec47b28668027a1757f459a8; blob 7076a52f66bef8f772dba9abc27379502f26e54f | Complete |
| PR08 main | 37,356 B / 968 LF; SHA256 445df2f3ab415f840ccaee23afbb5f28ecc896a8b895c56a4c0eec1abbc1e42d; blob b2de25f873cc30b9a17dbad17d9d94543deb0aff | Complete, including the primary-domain repair, source segment, finite-query interface, and centered-primitive endpoint |
| PR08 nonauthor review | 32,636 B / 682 LF; SHA256 d644c33544c668170ebcad3770ac62b3e39b88e416a18e9a9d33a622b5e6878f; blob 1e11281f4fe2d4823b868a686889194a37dd641c | Complete, including its final finite-query delta |
| RQ08 main | 24,846 B / 559 LF; SHA256 9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652; blob 121f51176169b4e4bd2b71b1672325723e89450c | Complete before this review while finishing LE; the anchor entropy lemma and exact sampling covariance were independently reconstructed again for SC |
| RQ08 nonauthor review | 16,833 B / 349 LF; SHA256 42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885; blob 89774cf51d97af22068811a20d60e6d1f8289930 | Complete before this review in the same batch |

The lower susceptibility exponent behind the explicit query count is an
inherited reviewed input. This report does not claim a new complete reading
of every older ancestor in that chain. RQ's attribution to Galicza--Pete
is preserved, but no fresh primary Galicza--Pete read is claimed or needed
as an additional premise of the explicit sampler proof.

## 13. Peer and primary reading, execution boundary

The reviewer freshly read the entire cached peer SG main and variance
envelope review used in PR, both originally fetched at commit
96ba7624f113684ccb593facf70e3261f019304d. Only the all-ratio Gaussian
overlap mechanism and the small-domain Fourier repair are adopted.
The peer empirical concentration, exact scale germ, variance recurrence,
and their further ancestor conclusions are not new premises of SC.

The cached read copies have exactly one extra terminal LF. Recomputing
the Git object after omitting that one byte, without modifying either
copy, gives the recorded remote object:

| Peer source | Cached read identity | Remote identity |
| --- | --- | --- |
| 3.3.2 work/sequence-scale-germ.md | 28,761 B / 568 LF; SHA256 06ea5bb57650bf5041360dd5c69a280da88aa6d305f4f3fa3cc140c5c58a84b1 | 28,760 B / 567 LF; SHA256 d217fb10cd9da018be7db157e9c38117e4fe6f712b4819405e622b9850914c8a; blob dd9c09ba93a021e22f8db686d06c747068ec2876 |
| 3.3.2 work/review-variance-density-envelope.md | 16,372 B / 254 LF; SHA256 1d0e55ab344de23020d0a5fc5f6f6a21a849448fc22a5d5a7f34f22fe78b42e4 | 16,371 B / 253 LF; SHA256 e34422b6d49b1fb63927f22433711346ecc5d5f480f60e8412413c4507d0498b; blob 6b4be6a806115ad2a5baec4053527144ee73ea52 |

These peers have the same standing as the present unit. Their hypothesis
and proof ranges, rather than their unit numbers or an isolated verdict,
justify the use above. The extra-terminal-byte calculation checks exact
source identity; it is not a mathematical certificate.

Fresh primary reading used the official HTML versions:

* [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4):
  Proposition 5.3 and its covariance mass, Proposition 5.4 and its complete
  coordinate, axial, and diagonal proof, Corollary 5.5, Theorem 5.6 and
  its full Fourier proof through (5.36), and the complete Appendix A.3.
  The combined targeted reads covered the proof-bearing HTML ranges
  739--879 and 1475--1560. The full four-dimensional current argument
  was not read for this review and is not adopted.
* [Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3):
  finite model (1.1), Theorem 1.1, Corollary 1.3, the boundary
  interpretation, Remark 1.4, and both complete Section 3 deductions
  of Corollary 1.3. The full two-parameter induction remains an established
  primary theorem, not a freshly reconstructed complete proof here.
  Neither signed-field ray monotonicity nor high-temperature mixing is
  used at criticality.

Some initial combined tool outputs were truncated by orchestration.
The affected TP and PR source passages were subsequently read from the
stored complete output or by separate untruncated calls. All completeness
claims above refer to those completed reads, not the initial truncated
display. The exact current SC main and log identities were checked again
after the proof review and before this report was written.

**New mathematical programs executed: zero. Old checker reruns: zero.**
All mathematical verification above was analytic. Python via uv was used
only for source navigation and byte/LF/SHA256/Git-object metadata. No
simulation, symbolic experiment, numerical comparison model, or independent
spin approximation supplies evidence for this verdict.
