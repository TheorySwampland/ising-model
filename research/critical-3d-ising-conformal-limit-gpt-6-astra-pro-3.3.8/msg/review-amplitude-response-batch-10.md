# Complete nonauthor review of the joint scale response and historical amplitude criterion

Unit **Ising 3.3.8**, batch 10. Date: 2026-10-09 UTC.
Reviewer: **contact10**. Manuscript author: **amplitude10**.

**Decision: PASS for AR1--AR43 with their stated separation, bounded
amplitude, source, record and limit-order hypotheses.** No mathematical
revision is required. The proof gives uniform multi-scale response,
relative finite-query retention and an integrable loss after profiling
an increasing separated past. It does not prove the remaining centered
Cauchy estimate or the full critical conformal-limit conjecture.

This is a complete nonauthor review of the frozen manuscript. The
reviewer completed and froze the separate contact-response branch before
reading AR10. No AR10 proof step was supplied before its freeze.
The subsequent reciprocal review of that different manuscript is not an
extra independent certification of the reviewer's own proof.

## 1. Accepted object and actual reading

The accepted author object is
[amplitude-response-batch-10.md](../work/amplitude-response-batch-10.md):

- 33090 bytes / 906 LF;
- SHA256 5b910235a8cd0ea70b8bd33c7e6f67036c758f6d186e8676e32624d7e06c890e;
- Git blob 15b983207ac571bf6d91a312ae5fc3789bf74dfa.

The entire 906-LF manuscript, including its limitations and source
section, was read. The complete author record
[amplitude-attempts-batch-10.md](amplitude-attempts-batch-10.md) was also
read: 17967 bytes / 302 LF, SHA256
5831d5b53f79c7ca678ddd89e40817192509e521a59650e65fd2749091713bd4,
Git blob 56ea38b738a66a857fab615c01b4036c083cef22.
One combined output elided part of that record's middle; a separate
read of physical lines 115--190 restored the entire affected section.
The main's complete display was untruncated.
The author record is provenance, not an additional proof certificate.

Repository AGENTS.md and the unit's ENTRY.md, input/problem.md and
input/README.md were read completely at the beginning of this branch.
AGENTS2.md was not read. The exact original model and full target,
including all real meshes and special conformal transformations, were
retained. The author's frozen file and all old or peer files remained
unchanged during this review.

## 2. Source adoption and existing overlap

### Own-unit input

The SC09 main was read completely by joining the previously completed
contact-branch source ranges with the remaining opening, spectral
small-ball and finite-query sections. Its complete nonauthor review
had already been read in this batch. Those actual reads were reused;
the whole primary ancestry was not needlessly re-audited.
For PR08 the complete adopted amplitude-equivalence section and its
actual retained-response review scope were read. The identities are:

| Source | Bytes / LF | SHA256 | Git blob | Actual reading |
| --- | --- | --- | --- | --- |
| SC09 main | 32063 / 779 | b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95 | b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a | Complete |
| SC09 nonauthor review | 27547 / 558 | 1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5 | e21e6e6ba0987865bb6853e2dc95f31100c72895 | Complete |
| PR08 main | 37356 / 968 | 445df2f3ab415f840ccaee23afbb5f28ecc896a8b895c56a4c0eec1abbc1e42d | b2de25f873cc30b9a17dbad17d9d94543deb0aff | Lines 614--680, including all of Section 7 before 7.1 |
| PR08 nonauthor review | 32636 / 682 | d644c33544c668170ebcad3770ac62b3e39b88e416a18e9a9d33a622b5e6878f | 1e11281f4fe2d4823b868a686889194a37dd641c | Lines 375--444 and 530--682 |

The explicit conditional-unbiased entropy calculation and the sampling
covariance are fully given in the read SC09 interface and reconstructed
below for AR10. A complete new RQ08 ancestor audit is not claimed.
The Galicza--Pete sampling precedent remains credited through the
existing RQ/SC chain and is not an additional unverified premise.

### Peer source, priority and the returned ranges

The exact private packet
/workspace/scratch/041f27e80169/peer-source/amplitude10-peer-reading.json
was read. It contains current remote responses at commit
1b13e762a9e22e6ad3301324844fcd07a5fa73c1.
The two returned SG main ranges, requested 1--160 and 161--385, were
both read completely, covering Sections 1--5 and the opening of
Section 6. The requested review prefix 1--145 was also read completely.

The adopted overlap in SG3 is the already proved half-power Gaussian
width bound. Its native state, actual normalization and complete
Section 3 square-completion proof are within those ranges; the review
prefix contains its complete corresponding Section 3 check.
This verifies the author's priority attribution. SG's nonlinear
concentration, exact germ and sensitivity theorems are not additional
premises of AR10, even though parts of their exposition were returned.
The unread remainder is not claimed as a fresh complete SG audit.

| Source range | Full remote blob | Returned bytes / LF | Returned SHA256 | Returned Git blob |
| --- | --- | --- | --- | --- |
| 3.3.2 sequence-scale-germ.md, 1--160 | dd9c09ba93a021e22f8db686d06c747068ec2876 | 4738 / 159 | be1d49530d05b75e00b2acada00472b01600199cd7fe12ff0280d7469d0ccf4b | f31494c34ed34292ed76fecca2b19689d9f65051 |
| Same main, 161--385 | dd9c09ba93a021e22f8db686d06c747068ec2876 | 11460 / 224 | 6eb60b36268b71a1719503e1c0d68c4a2a8607357ea5354662ab91ec366f2631 | ba86e5a562f3e378fb344982142a2f5fedd6a65b |
| 3.3.2 review-sequence-scale-germ.md, 1--145 | c1899f068a0971af36bcd7fbc832fc85d313223e | 13413 / 144 | fbc0b27e8371e7d43faaddae17cb396bb60b43a52e1d2dbfd46cefa981de3fd8 | b85ae4502a9d8f5542d3afe3cc346be8e8b18966 |

The full remote files have 28760 and 16796 bytes respectively; the
returned-prefix blobs are not full-file identities. Raw response text
has no extra final LF at its requested endpoint. The reviewer recomputed
every returned byte identity in this table.

### Primary scope

Earlier in this same batch, the reviewer freshly opened
[Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)
and read the finite model (1.1), Theorem 1.1, Corollary 1.3, its
boundary interpretation, Remark 1.4 and both complete Section 3
deductions of the corollary. The actual retrieval references were
turn230view0 and turn231view0--turn231view1. These reads also served
the distinct contact branch; they do not supply another independent
vote for that branch or for SC09.

The full two-parameter induction is an established cited theorem,
rather than a new complete proof by this reviewer. The bound is
entrywise for arbitrary real fields. Signed-ray monotonicity and
high-temperature mixing at criticality are not inferred.
The finite free-box and summable-source passage in SC24 was read and
checked. The countable scale experiment later in AR10 is constructed
by an explicit density limit; a finite-graph theorem is not silently
applied to a nonsummable deterministic lattice field.

## 3. Distant widths, mixed derivatives and tiny contrasts

For \(M\ge L\), let \(B^2=(L^2+M^2)/2\).
The exact SC value formula expresses the normalized overlap by
\(\mathcal Z(B)/\sqrt{\mathcal Z(L)\mathcal Z(M)}\), multiplied
by a uniformly bounded center correction. The comparisons
\[
 \mathcal Z(B)/\mathcal Z(M)
     =(M/B)^3H(B)/H(M)\le2^{3/2},
 \qquad
 \mathcal Z(M)/\mathcal Z(L)\le C_H L/M
\]
prove the half-power bound in AR7. The width convention agrees with
the previously read SG result after the fixed Gaussian rescaling.
No derivative of an all-ratio alias error has been used.

The coefficient derivative is exactly
\[
 Da_L=(2|x-c|^2/L^2-D\log A_c(L))a_L.
\]
The slope bound and Gaussian widening give
\(|a_L|+|Da_L|\le C a_{\sqrt2L}\). The widening ratio of normalizers
is uniformly bounded by the native all-ratio comparison.
Applying the already proved overlap to both positive wider sources
therefore bounds every absolute mixed \(Y/Z\) covariance by
\(C(\min(L,M)/\max(L,M))^{1/2}\). This pays the derivative envelope
at arbitrary ratios without a hidden differentiated-error assertion.

Within one fixed ratio band, all those coefficients have one common
wider Gaussian envelope. For a finite contrast, decomposition with the
smaller endpoint amplitude bounds the coefficient by
\[
 C_b\bigl(|\theta-\eta|
       +\min(|\theta|,|\eta|)|\log(M/L)|\bigr)a_{2bR}.
\]
The already proved *actual* small-ratio variance lower bound pays that
coefficient by \(C_b\sqrt q\). Opposite signs are covered by the
amplitude sum and the zero contrast is exact. Thus AR11 is relative to
the contrast, even if its norm tends to zero faster than any lattice
alias. This step is necessary for all the later dimension-independent
small-difference statements.

## 4. Uniform scale synthesis and its countable density limit

The diagonal Gram block at each width is
\(\operatorname{diag}(1,s_c)\), with its uniform positive lower bound.
Every off-diagonal \(2\)-by-\(2\) block has norm at most a constant
times \(B^{-|j-k|/2}\). The fixed band-width factor is harmless.
Choosing the separation once makes its full row sum smaller than half
the least diagonal eigenvalue, uniformly in the number of indices.

The inequality
\(2|\xi_j||\xi_k|\le|\xi_j|^2+|\xi_k|^2\) bounds the entire
off-diagonal quadratic form by that same row sum. It proves both sides
of AR13, for arbitrary finite subsets and for arbitrary widths within
the bands. Applying the estimate to sums of absolute coefficient
envelopes proves AR14 as well. No independence, exact Toeplitz
structure or stationary law in logarithmic scale is assumed.

For an \(\ell^2\) coefficient vector, AR13 makes the finite source
partial sums Cauchy in \(L^2(\mu_0)\). They converge to an odd random
variable \(T\xi\); the lower bound passes and preserves injectivity.
DSS along a finite signed source ray, after the absolute envelope,
gives the exponential bound with proxy \(C\|\xi\|_2^2\).
The same bound for differences of partial sums gives uniform
exponential integrability and convergence in probability.
It therefore passes both exponential expectations and normalized
densities in \(L^1\), proving AR15's actual measure construction.

The absence of deterministic lattice \(\ell^1\) summability is
correctly stated. The limit is a random variable and a density on the
original spin probability space. No infinite-volume Gibbs
specification for an undefined source is needed.

For clarity about the Fréchet claim in AR16, the inherited subgaussian
bounds give, uniformly for \(\|\xi\|\le A_0\) and small \(\|\eta\|\),
\[
 E_0\bigl[|T\eta|^3 e^{T\xi+|T\eta|}\bigr]
       \le C_{A_0}\|\eta\|^3.
\]
This follows from Hölder and the polynomially weighted scalar
subgaussian moments. The second-order exponential Taylor remainder is
therefore uniform in direction, not merely a directional derivative.
The same estimates with one further small difference prove operator-
norm continuity of the Hessian. This supplies the stated Fréchet
differentiability and the covariance derivative formula.

## 5. Genuine magnetic Hessian and profiled physical information

For the odd variables \(S=T\xi\) and \(W=T\eta\), the exact
independent-copy variance formula is
\[
 \operatorname{Var}_{\mu_\xi}W
  =\frac{E[(W-W')^2e^{S+S'}]}{2(Ee^S)^2}.
\]
Simultaneously flipping both configurations leaves \((W-W')^2\)
unchanged and replaces the exponential by its hyperbolic cosine.
The resulting numerator is at least \(E(W-W')^2=2EW^2\).
Both normalizers are retained. AR13 and the exponential bound give
the lower Hessian bound on the whole bounded \(\ell^2\) ball.

The upper bound first uses finite actual magnetic fields and the
absolute coefficient envelope. Uniform exponential and polynomial
moments pass the corresponding tilted variance to the countable
limit. The DSS corollary is not applied directly to a hypothetical
nonsummable coefficient array.

For finite moving widths the exact physical tangent is
\(\sum_j(\dot\theta_jY_j+\theta_j\dot t_jZ_j)\).
Substitution into this full Hessian proves AR19. Minimizing over
all amplitude and other scale directions preserves a multiple of
the current \(\theta_j^2\), independently of their number.
At zero current amplitude there is no physical-scale score, and
the displayed conclusion correctly vanishes. A zero old amplitude
can only remove a nuisance direction; it is not supplied nonzero
information without a limiting construction.

## 6. Simultaneous finite differences and actual distance

For a contrast in band \(j\), AR11 gives an envelope proportional to
\(\sqrt{q_j}\). Applying the distant-scale estimate to its positive
envelope and that in band \(k\) bounds the cross covariance by
\(C_bB^{-|j-k|/2}\sqrt{q_jq_k}\). Another summable-row argument
then gives AR21 with the diagonal exactly \(q_j\). In particular,
the small contrast is normalized before combining many bands.

The positive envelope of each endpoint source is bounded by its
\(\ell^2\) amplitude norm, and so is the whole straight source
segment. The same spin-flip lower variance and the DSS upper variance
bound its Hessian in the actual direction \(h-k\) by constants
times \(Q\). The two oriented KL remainders and the midpoint
convexity gap prove the first three distance comparisons. The upper
bound \(Q\le C A_0^2\) pays conversion from that gap to squared
Hellinger with the manuscript's convention.

For TV, the explicit SC spin-flip pairing is essential. The signed
contrast has a subgaussian proxy \(CQ\), giving \(E(h-k)^4\le CQ^2\)
and hence \(E|h-k|\ge c\sqrt Q\). Its midpoint source has a
uniform proxy depending only on the amplitude ball. Truncating that
midpoint at a fixed level in the paired TV formula retains a positive
multiple of \(\sqrt Q\). The upper TV bound comes from Pinsker.
There is no reverse Pinsker use or dimension-dependent truncation.

These distances compare sources on one original spin space.
They do not compare the unperturbed field laws at different
absolute scales or infer independence of separated block variables.

## 7. A finite record, with contrast-relative error and no count loss

For each band, the polynomial location law is fixed for all widths
and amplitudes. Gaussian decay, the source envelope and
\(A_c(R)^2\asymp R^3H(R)\) give
\[
 \sup_x|v_j(x)|/\pi_j(x)
                \le C_b\sqrt{\nu(R_j)q_j}.
\]
The two volume factors are accounted for: the location normalizer is
of order \(R_j^3\), and its square divided by \(A_c(R_j)^2\)
is \(R_j^3/H(R_j)=\nu(R_j)\).

Given the one complete spin configuration, all location groups are
independent, even when some visits return the same spin. Their
importance estimates are conditionally unbiased. The centered
bounded-variable logarithmic Laplace bounds add, producing
\(C_b\sum_j\epsilon_jq_j\), with no cross-group term.
Independence of original Ising spins is not required.

Under the actual second source \(P_k\), the auxiliary tilt by
\(e^{\widehat W}\) has log normalizer between that of \(e^W\)
and that value plus the displayed budget. The true first-source
expectation of \(\widehat W-W\) is zero. Its divergence from that
auxiliary law is exactly the normalizer difference. Since the
auxiliary density is record-measurable, its conditional kernel is
\(K_k=P_k(\cdot\mid U)\). The chain rule proves AR27 for the
actual observed first-source marginal. The reverse orientation
requires its own corresponding anchor, as stated.

A common small upper bound on the \(\epsilon_j\) makes this loss
a small fraction of \(\sum q_j\). The same anchor, contraction and
triangle inequality give retained Hellinger and TV lower bounds,
while the retained KL lower bound follows directly by subtraction.
This remains true when every individual contrast becomes tiny;
no endpoint-only error is substituted.

The Fisher residual bound follows in each linear direction from the
same importance estimator. Conditional on the spins, its centered
covariance is the weighted coefficient square sum minus the true
tangent square, divided by the group count. The latter subtraction
is nonnegative in the matrix sense. Independent location groups
add these risks. Conditional expectation is the optimal predictor
under every actual tilted law, proving the diagonal majorant AR28.
The location law and the count are never differentiated with the
unknown physical parameter.

Finally the all-ratio comparison is used once at the actual two
endpoints:
\[
 \nu(L)/\nu(M)\le C_H L/M.
\]
Summing the geometric ratios bounds every earlier count by a fixed
multiple of the largest scale's count. Since \(\nu(R)\ge c>0\),
rounding each count upward costs another fixed multiple of the
same sum. This proves AR30--AR31 with no factor for the number
of scale bands. It retains the experiment metric at a large fixed
multiple of the native count; it does not promise vanishing error
reconstruction of every field component at that count.

## 8. Simultaneous past nuisance and the positive residual block

The old widths are separated and lie at least a logarithmic gap \(g\)
below the current width, all above the fixed lower cutoff \(L_0\).
Their nuisance Gram matrix, together with the current amplitude,
has a uniform positive lower bound by the already proved row estimate.
The covariance vector of current \(Z_L\) with that basis has zero
current-amplitude component and squared norm bounded by
\[
 C\sum_kM_k/L\le C e^{-g}.
\]
Its full lost variance is one quadratic form
\(c_L^{\mathsf T}A^{-1}c_L\), rather than a sum of independent
one-nuisance losses. This proves AR33 uniformly in cardinality.

Under a record, the residual matrix \(E\) is positive semidefinite.
The diagonal majorant makes \(E_{00}\le C\epsilon\) and
\(\|E_{NN}\|_{\rm op}\le C\epsilon_0\), and thus
\[
 \|E_{N0}\|_2^2\le E_{00}\|E_{NN}\|_{\rm op}
                         \le C\epsilon\epsilon_0.
\]
For example test the PSD Cauchy--Schwarz inequality against a
unit nuisance vector and maximize it. A small common cutoff
keeps \(A_U=A-E_{NN}\) uniformly invertible. The exact observed
Schur complement
\[
 j^U=s_c-E_{00}
 -(c_L-E_{N0})^{\mathsf T}A_U^{-1}(c_L-E_{N0})
\]
therefore loses at most \(C(e^{-g}+\epsilon)\).
This verifies AR35, including the absence of a separate accumulated
old-nuisance observation error. Its lower endpoint \(j^U\ge0\)
is a variance minimization, and \(j^U\le s_c\) follows by
using no nuisance and conditional contraction.

The actual zero-strength interpretation is also paid. At a fixed
finite past set, give every old physical mode a nonzero amplitude
\(\alpha b_k\), then let \(\alpha\to0\). Before the limit, its
score span contains the old \(Z\) directions; multiplying a
nonzero score by a scalar does not change that span. Divide the
current profiled Fisher information by \(\alpha^2\).
The bounded finite source sums give uniform convergence of tilted
conditional quotients and moments as \(\alpha\to0\); the limiting
observed nuisance matrix is positive. Its Schur complement is the
displayed zero-field one. This does not assign an identically
zero-amplitude physical score nonzero information.
No limit uniform in a growing past cardinality, and no exchange with
an infinite time integral, is used.

## 9. Nested records and the centered endpoint equivalence

With doubling bands, the past indices are a fixed separated residue
class after omitting at least \(r_j\) recent bands. Their largest
width is at most \(2^{1-r_j}R_j\), so the gap is at least
\((r_j-1)\log2\), uniformly over the whole current band.
Taking \(r_j\) of order \(p\log_2 j\), \(p>1\), makes
the past projection loss \(O((1+j)^{-p})\).

The query group for the current band has the same order of error.
Every past group only needs uniformly small accuracy. Extra groups
in the nested full record can only decrease the PSD residual, so
the diagonal bound for the current and selected past groups still
applies. AR35 therefore proves AR39 pointwise within each real
band. Each band has logarithmic length \(\log2\), making the
loss integrable, with final partial intervals paid. The conditional
means are continuous on each fixed-record band, and the resulting
piecewise density is measurable; continuity at changing records
is unnecessary.

The same endpoint ratio for \(\nu\), now with the increasing
polynomial count weight, gives the total count in AR40.
It is \(O((1+j)^pR_j^{5/3})=o(R_j^3)\).
The selected past is geometrically separated after a growing gap;
the proof does not profile a dense set of all previous widths.

The real-center remainder in AR41 has the stated sign and coefficient.
From SC10--SC11,
\[
 k_c=3-ER+a_c'/2,\qquad
 (ER)'=2ER-2\operatorname{Var}R,
\]
and SC15 gives \(s_c=\operatorname{Var}R\) up to its paid alias.
Consequently
\[
 s_c=3-k_c+k_c'/2+
       a_c'/2-a_c''/4+O(e^{-c_1e^{2t}}).
\]
The error is integrable, and the normalizer slope and its derivative
are bounded. This is the actual fixed-center extension of the
read PR08 amplitude identity.

For \(b(t)=\log A_c(e^t)-\kappa t\), integrating keeps
the endpoint \(k_c(T)/2\) exactly as in AR43. If \(b\) converges,
bounded \(b''\) forces \(b'\to0\); otherwise a derivative of
fixed size would keep its sign over a fixed-length interval and
violate the Cauchy property of \(b\). Conversely a convergent
primitive makes \(F=b-b'/2\) converge. Bounded slope gives
\(b=O(t)\), excluding the exponentially growing homogeneous
solution. The terminal integral
\[
 b(t)=2\int_t^\infty e^{-2(u-t)}F(u)\,du
\]
then proves convergence. Finally AR39 changes that primitive by
an absolutely convergent integral. This establishes both directions
of AR42 without dropping the slope endpoint or presupposing an
effective-exponent limit.

A fixed guard gap would leave a merely bounded small loss whose
infinite-time integral need not converge. The manuscript correctly
keeps the growing guard as a hypothesis of this equivalence.

## 10. Final scope and gate

The accepted increment is the joint \(Y/Z\) scale response with
dimension-independent Gram and genuine magnetic bounds; a
contrast-relative finite-query comparison whose total count has the
largest-scale order; and a growing-past profiling correction that
preserves the exact amplitude criterion with an integrable loss.

The half-power overlap exponent is correctly credited to the earlier
SG proof. The old oscillatory covariance remains a limitation on the
two-point hypothesis set, and no original-model counterexample is
claimed. The positive Hessian and the retained observations give no
sign for the centered primitive and do not prove equality of field
tangents. The compact reference, non-Gaussian witness, full scalar
OS package, smooth separated kernels and full finite-image Möbius
covariance all retain their original unresolved requirements.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Verification consisted of complete and explicitly scoped source
reads, analytic reconstruction and exact file metadata. No simulation,
symbolic test or repeated old checker supplies evidence for this pass.
Only this new review was written for the review task; the author's
main and log were not modified. The PASS is bound to the exact
33090-byte object in Section 1.

