# Complete nonauthor review of the adaptive local-residual observation theorem

Unit **Ising 3.3.8**, batch 09. Date: 2026-10-09 UTC.
Reviewer: **scale09**. Manuscript author: **local09**.

**Decision: PASS for LE1--LE43 with their displayed original-state, query,
normalization, and subsequence hypotheses.** The new results are the
adaptive residual prediction budget, its field-valued comparison with
RQ08, and the actual finite-query contact projection and weak score
identity. Their proofs are complete within the reviewed native
susceptibility inputs. No mandatory mathematical correction was needed.
One nonmathematical control-character correction was reported to the
author and incorporated before the accepted freeze below.

This is a complete nonauthor review of the new local-equation manuscript.
The reviewer did not contribute a proof or estimate to it before its
freeze. This review is separate from the reviewer's authorship of
SC09, from the author's checks, and from the parent's aggregate reading.
It supplies no additional independent vote for SC09, RQ08, or the
previously published peer white-noise theorem.

## 1. Accepted object, read scope, and the single correction

The accepted object is
[local-equation-batch-09.md](../work/local-equation-batch-09.md):

- 26,039 bytes / 608 LF;
- SHA256 bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e;
- Git blob 28dbdff5e5ca509883d41c27b1940f7ea1fbed7e.

The complete manuscript was read, including all source and scope sections.
The initial frozen object had 26,038 bytes / 608 LF, SHA256
3941d7a5c6800e5e97b9c67b90a38709f466e5d358aa66da2b95656667956839,
blob 421d97635486232c451c075d42a6c1740cc6ad25.
Its LE38 second fraction contained a form-feed byte followed by the letters
rac where the literal TeX command \frac was intended. The author corrected
that one occurrence, a net increase of one byte, with no mathematical
change. The corrected LE38 was checked directly; the corrected manuscript
was covered completely by the subsequent reads.

The complete author attempt record
[local-attempts-batch-09.md](local-attempts-batch-09.md) was read at
12,616 bytes / 233 LF, SHA256
38ad4a14af85ed6bcc74543f39b5aed4df5b4a24fbb9fefbbfce7ec7f47c69a3,
blob f0258f16e45b64e64f5cbe911fde3d0fbc5cbb72.
Its complete 27-LF formatting-delta appendix was then read. The current
log is 14,116 bytes / 260 LF, SHA256
8eadb0e9a22a691dabf1b3f63f168ffc98fe26a0f4c8e4ae56d43696883e96a7,
blob 9fb1d5c2a6a417d768a2cb437f4d5212550e6e72.
The author log is provenance, not an independent proof certificate.
Later receipt metadata can be appended without changing the accepted
manuscript object.

Repository AGENTS.md, this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely earlier in this branch. AGENTS2.md
was not read. The unchanged complete target, including every real mesh
and the full finite-image Möbius requirement, was kept in view.

### Own-unit predecessor scope

The [complete RQ08 proof](../work/random-query-reconstruction-batch-08.md)
and its [complete nonauthor review](review-random-query-reconstruction-batch-08.md) had already been
read in this batch, including the field-valued approximation, uniform
moments, actual repeated-location sampler, and finite-noise scalar channel.
Those actual reads were reused rather than repeating an old audit.

For [CR08](../work/capacity-record-batch-08.md) the present audit read lines
1--75 and 251--357, including its
complete finite-block proof of CR19--CR23 and the explicit reference
comparison. The [complete 289-LF nonauthor review](review-capacity-record-batch-08.md)
was read. No full reread
of the unused pinned-source information theorem is claimed here.

| Adopted own source | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| RQ08 proof | 24,846 / 559 | 9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652 | 121f51176169b4e4bd2b71b1672325723e89450c |
| RQ08 complete review | 16,833 / 349 | 42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885 | 89774cf51d97af22068811a20d60e6d1f8289930 |
| CR08 proof, used passages above | 29,349 / 688, full-object identity | 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b | eac5731fcb202449c40567d92f5c63c61cf6dfb1 |
| CR08 complete review | 16,298 / 289 | f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f | 7848229f62b5ce264f88ea64b69c49f6167654e7 |

The susceptibility bounds in LE3 are the same reviewed original-model
inputs used by RQ08 and PR08. During the separate SC09 authorship, this
reviewer also freshly checked the complete relevant Section 5.3 and
Appendix A.3 passages of
[Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4).
That source reading is shared provenance, not another independent review
of either old manuscript. Its Fourier mass statement is not substituted
for the corrected spatial susceptibility argument. The entire older AM
ancestry was not reread for LE09.

### Peer-unit scope and exact objects

All four complete contents below were read from the exact source packet
/workspace/scratch/041f27e80169/peer-source/local09-source-intake.json.
They are pinned to commit
2b63a3ed6ada2947a7ee7d42574695effad34a52.
The returned bytes were used directly, and their independently recomputed
Git blobs agree with the advertised remote objects.

| Peer source | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| 3.3.2 dlr-score-structure.md | 18,737 / 425 | 11828d227c4c198dc8a5c1af1d5e0fcbefcf8fc05684aa9e8cf8713f380baf57 | a9fee930b54c4e04a7f174619f420dda6561327b |
| 3.3.2 dlr-score-white-noise.md | 16,271 / 291 | 83d49dd4163565ff5d71f4355d6b2dc9413106a1b0f5a20eeef8d3a6aa049ff0 | 3e7e16f890a3baf396425cba0a9539c63efc4f1d |
| 3.3.2 review-dlr-score-white-noise.md | 7,420 / 89 | b35e23f6acaefe46702491fa97bd77557c2bdc8f8c113ef18f39035d4d08844c | ccce48c3fb6078a64e8a94415b1344282461ae9a |
| 3.3.3 vector-contact-white-noise.md | 16,100 / 246 | 6e62b6f36fe67222c0b59cafe2d1d9607aa4f678aa85bf99d38b51a424d09dd7 | f96e24e86b742631483023cd25de897d3984d236 |

The complete scalar structure proof is adopted only for the explicitly
reconstructed LE8--LE13 input. The existing scalar white-noise theorem
and its review were checked for attribution and scope; LE-A and LE-B
do not need that CLT or its stronger even-window correlation premise.
The vector source was read for overlap. Its coercivity, CLT, and
ergodicity inputs are not premises of LE19. The three further prefixes
in the author's packet were not read by this reviewer and are not
adopted. This review does not certify unread peer ancestry by association.

## 2. Native DLR input, conditioning, and the inherited coercivity

All variables remain functions of the prescribed infinite critical free
state. The two-value conditional expectation at one site gives LE6 with
the factor \(1/2\) in the discrete derivative. In particular the contact
coefficient is exactly \(\kappa\), with no missing factor of two.
For \(y\ne x\), the observable \(\sigma_y\) is measurable off \(x\), so
the residual is orthogonal to it. At \(y=x\), the covariance is the
conditional variance averaged over the state. This pays LE7 directly.

The infinite-parity product assertion uses only finite-set DLR.
For a finite set of even sites there are no internal edges. Its
conditional law given the complement is a product whose parameters
depend only on the odd spins. Taking conditional expectation down to
the entire odd-spin sigma field preserves that product formula.
Every finite-dimensional conditional distribution therefore has the
stated product form. This does not require uniqueness after an infinite
set of pins, a phase selection in an auxiliary system, or a mixing
assumption at criticality.

The old residual covariance can also be checked directly. Away from the
origin and its six neighbors, \(D_y\) is measurable off the origin, so
the covariance vanishes. At a nearest neighbor,
\(E[D_0D_y]=-E[D_0m_y]<0\): LE6 differentiates the strictly increasing
neighbor contribution to \(m_y\), while \(v_0\) is uniformly positive.
Cubic symmetry gives the single coefficient \(a_D>0\).
Expanding the unordered edge squares in LE9 gives the diagonal
coefficient \(s_D+6a_D=\kappa\) and the ordered cross terms
\(-2a_D\sum_{\{x,y\}}a_xa_y\), exactly the covariance expression.
The unordered-edge convention is consistent.

The claimed strict positivity is not inferred just from
nonnegativity of a spectral density. The finite-star proof pays it.
Uniform Walsh expansion of the odd six-neighbor hyperbolic tangent
has the degree-five coefficient in LE10. Grouping configurations by
their number of plus signs gives
\[
 c_5=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}.
\]
Substitution of \(z=\tanh(2\beta)\) gives
\(c_5=z^5/[2(1+z^2)(1+3z^2)]>0\).
The identity was reconstructed analytically, without symbolic software.

After conditioning one parity, recentered products in the opposite
parity are orthogonal. A selected quintuple of neighbors contains an
opposite pair, so it cannot be the same quintuple of another cubic
star. Oddness excludes a raw degree-six monomial which could descend
to that quintuple after biased centering. Linear contributions from
the opposite-parity centers cannot enter it either.
The conditional squared coefficient is consequently bounded below by
the displayed \(a_x^2c_5^2\operatorname{sech}^{10}(6\beta_c)\).
Keeping one quintuple for each center of the larger weighted parity
accounts for the factor \(1/2\) in \(c_D\). Large-cube weights in LE9
make the edge contribution negligible per unit volume and give
\(s_D\ge c_D>0\).

Conditional Hoeffding on each parity sum and Cauchy--Schwarz at
parameter \(2t\) give the displayed exponential bound for finite
support. The bounded finite-range covariance form gives the
\(\ell^2\) extension; an almost surely convergent subsequence and
Fatou pass the exponential bound. Finally the real-scale Riemann sums
and sampled derivative estimate make the edge term for \(W_L(f)\)
of order \(L^{-2}\), so LE13 has precisely \(s_D\int f^2\).
These are existing results with verified hypotheses, correctly
removed from the claimed batch09 increment.

## 3. The adaptive residual information budget

The theorem's admissibility restriction is necessary and is stated
correctly. A next index or stopping decision depends only on the
independent seed and recorded history. Revealing the seed at time
zero does not reveal a spin-dependent advice variable. The actual
locations may be distant, repeated, or chosen adaptively.

For the even contribution, give the observer every odd spin at time
zero. Conditional expectation onto this larger information set can
only increase its squared norm. The original strategy can still be
run with its original decisions. The larger sigma field is used in
the proof, not fed into a new strategy that could query different
locations. Thus the distribution of the actual record and every
query charge is preserved.

Given this initial sigma field, an unqueried even spin has mean
\(m_x\), variance \(v_x\), and is independent of the previously
queried even spins. An odd answer or a repeated answer is already
known. A fresh even index is predictable before its answer arrives.
The conditional mean after a finite prefix is therefore exactly the
sum in LE16. Neither the choice of that index nor stopping imposes
an additional event on an unqueried even spin once the past is fixed.

The increments \(a_xD_x\) at fresh even queries have conditional mean
zero and conditional variance \(a_x^2v_x\). Their martingale
orthogonality gives equality LE17, including its expectation over
the seed and the actual configuration. In particular the right side
is not replaced by a bound on a different algorithm's queried set.

For infinite deterministic \(\ell^2\) coefficients, finite-support
approximation converges in \(L^2\). The enlarged martingale has
squared norm at most \(\sum_{x\in\mathcal E}a_x^2\), regardless of
its lifetime. The increasing-filtration limit gives the full
countable-record conditional expectation, and monotone convergence
passes the nonnegative weighted cost. A finite expected lifetime is
unnecessary. The weighted right side is finite even if every site
is eventually queried.

Projection back to the actual record proves LE18. Repeating with
the parities reversed and applying
\(\|u+v\|^2\le2\|u\|^2+2\|v\|^2\) proves LE14 with its factor two.
The vector Loewner version follows by testing all deterministic
linear directions; no covariance-sign assumption between the two
residual parity sums is being made.

For LE19, the multiplier \(g_x\) is known initially in the relevant
enlarged filtration. The same martingale proof then charges
\(a_x^2g_x^2v_x\). Uniform boundedness gives the necessary conditional
\(\ell^2\) convergence. The proposed translation multiplier is
bounded by \(2/\operatorname{sech}^2(6\beta_c)\), so it is admissible
without any vector white-noise theorem.

## 4. Volume prediction cost and the field-valued statement

The best \(L^2\) predictor is conditional expectation. Mean zero of
the residual makes total variance give LE21 as the exact optimal
mean-square error. Under \(E\tau_L=o(L^3)\), LE20 removes all
asymptotically captured variance, while LE13 supplies the strictly
positive limiting variance for each nonzero \(f\).
This applies to arbitrary nonlinear functions of the record. It
does not show that an arbitrary choice of order \(L^3\) sites
captures a positive fraction.

The weighted field argument also pays the stronger topology. For
\(m>3/2\), the sampled weight \(\rho(x/L)\) is summable at every
fixed scale. Since \(|D_x|\le2\), the weighted random measure has
an absolutely convergent coefficient sum. The finite-range
covariance and \(h>3/2\) give a uniformly bounded second moment in
the separable Hilbert space \(H^{-h}\). Its Bochner conditional
expectation is therefore well defined.

Apply LE14 to the real and imaginary Fourier coefficients
\(L^{-3/2}\rho(x/L)e^{-ip\cdot x/L}\). Their squared coefficients
sum to \(L^{-3}\rho(x/L)^2\), so the upper bound is uniform in
frequency. Integration against \((1+|p|^2)^{-h}\) is finite exactly
in the stated range. Absolute coefficient summability, finite
truncation, and Fubini identify this integral with the Hilbert norm
of the conditional mean. This proves LE23 for one entire field,
not merely one Fourier probe at a time.

For a bounded subset of Schwartz space, all norms
\(\|f/\rho\|_{H^h}\) are uniformly bounded. The resulting dual
bound shows that this weighted Hilbert control implies convergence
in probability for the strong \(\mathcal S'\) topology.
There is no unnoticed weak-to-strong topological upgrade.

The RQ08 record with \(N(L)=\lceil L^{5/3}\log(2+L)\rceil\)
retains the critical field in that same topology and in each fixed
mixed moment. Its number of distinct queried spins is at most
its number of draws. Substitution into LE23 gives
\(CL^{-4/3}\log(2+L)\) on the very same record.
Thus critical-field reconstruction and disappearance of the
conditional-mean local-noise field coexist in the unchanged model.
The manuscript correctly refrains from promoting a small
conditional mean to independence of the whole conditional law.

## 5. Finite-query contact projection and its exact constants

At each fixed real scale the optimized sampler is an actual law on
lattice locations, independent of the configuration. Its profile
depends on the fixed known source. The variables \(X,Z,T\) in LE27
are consequently well defined without introducing a new spin field
or external Gaussian perturbation.

The contact identity LE7 gives \(ETX=1\). Conditional sampling
unbiasedness gives \(ETZ=1\). The variance expression for \(T\)
is of order \(1/(b^2A)\asymp\chi_{\lfloor L\rfloor}\); smoothness
of the compact profile makes the extra edge term smaller by
\(L^{-2}\). Thus the unprojected contact normalization really
does diverge.

The projection upper bound uses LE14 on the full record and then
projects down to \(Z\). Charging repeated visits separately can
only enlarge the nonnegative cost. Since the complete location
sample is independent of the spins,
\[
 E\sum_{j=1}^Nw_{J_j}^2v_{J_j}=N\kappa C_3/M.
\]
This gives exactly the factor \(2NC_3/(\kappa b^2A^2M)\) in LE29,
with one, not two, powers of \(\kappa\) remaining. The lower bound
is covariance Cauchy--Schwarz using \(EQZ=1\) and the exact actual
sampling variance \(EZ^2=1+(B^2-1)/N\). Both bounds hold already
at finite scale, before a scalar limit is selected.

### Local fluctuation bound

For the bounded local functions in LE32, put
\(A_F=\sum_xl_x(F)\sigma_x\) and similarly \(A_H\).
Both \(A_F+F\) and \(A_F-F\) are increasing. Summing the FKG
inequalities for the two equal sign choices gives
\(\operatorname{Cov}(F,H)\ge-\operatorname{Cov}(A_F,A_H)\);
the two opposite choices give the reverse upper bound.
This pays the absolute covariance estimate, including overlapping
supports, with its stated constant.

For \(v_x\), only six neighboring oscillation coefficients occur
and all are uniformly bounded. Hence the numerator variance in
LE33 is bounded by a finite sum of
\[
 C\sum_{x,y}w_x^2w_y^2G(x-y+\delta),\qquad |\delta|\le2.
\]
CR22 bounds the inner sum uniformly in its translated center by
\(C_\psi\chi_{\lfloor L\rfloor}\), and the outer sum is
\(A\asymp L^3\). Division by \(\kappa^2A^2\) gives exactly
\(C_\psi\chi_{\lfloor L\rfloor}/L^3\).
The complete finite-block proof of the translated envelope was
checked; this step does not import a pointwise power law, even-field
clustering, or the stronger correlation input from the old CLT.

### Repeated locations and the weak insertion identity

For fixed sampled indices, a spin flip changes \(Z\) by
\(2d_x=2BK_x/N\). Writing the discrete derivative of \(h\) as
half the integral of \(h'\) over that interval proves LE34.
Comparing to the derivative at either actual endpoint gives
remainder \(d_x^2\|h''\|_\infty\), with no assumption of a small
maximum multiplicity.

After the exact DLR insertion the first-order coefficient is
the displayed \(H_{L,N}\). Its conditional mean is
\((\kappa A)^{-1}\sum_xw_x^2v_x\). Its conditional sampling
variance is at most \(MC_3/(\kappa^2NA^2)\), because it is an
average of independent sampled values \(w_Jv_J\) after the
configuration is fixed. The original spins themselves have not
been treated as independent. Total variance and LE33 therefore
give LE37.

The second-order count is crucial. The actual multiplicities
satisfy
\[
 E_JK_x^2=N\pi_x+(N^2-N)\pi_x^2.
\]
Independence of the location sample and the state permits the
factor \(Ev_x=\kappa\) in the Taylor bound. Summing the remaining
weights yields
\[
 \frac{B^2}{bAN^2}
 \left(\frac{NA}{M}+\frac{(N^2-N)C_3}{M^2}\right)
 =\frac BN+
 b\left(1-\frac1N\right)\frac{C_3}{A}.
\]
This both verifies the corrected LE38 and shows why replacing
\(K_x^2\) by \(K_x\) would lose a genuine term.
The displayed upper bound and Cauchy--Schwarz against \(h'\)
give LE30.

At \(N/B^2\to t\in(0,\infty)\), the comparisons
\[
 N^{-1/2}\asymp B^{-1}\asymp
 \sqrt{\chi_{\lfloor L\rfloor}/L^3},\qquad
 B/N\asymp B^{-1},\qquad
 b\le C\sqrt{\chi_{\lfloor L\rfloor}/L^3}
\]
have the stated direction. The last follows from
\(b\asymp(L^3\chi)^{-1/2}\) and \(\chi\ge1\).
The upper susceptibility bound then gives the \(O(L^{-1/2})\)
error in LE40. Only an eventual compact range of \(N/B^2\) is
used, so no rate of convergence of that ratio has been assumed.

## 6. Conditional score limits and the exact remaining boundary

RQ29 applies to this optimized actual sign sampler with the same
\(B\), \(N\), and variance-one \(X\). Along each convergent spin
subsequence it gives the independent Gaussian sampling noise in
LE41. Its uniform moment bounds, rather than weak convergence
alone, retain \(EX_\infty^2=1\).

The Gaussian convolution has a positive smooth density.
Differentiating its kernel gives
\(s_t(Z_\infty)=tE[Z_\infty-X_\infty\mid Z_\infty]\).
Conditional Jensen gives \(\int s_t^2p_t\le t\).
Independence and the two variances give
\(E[s_t(Z_\infty)Z_\infty]=1\) and
\(EZ_\infty^2=1+1/t\), so Cauchy--Schwarz gives
the lower bound \(t/(1+t)\). The signs agree with the convention
\(s_t=-p_t'/p_t\).

Uniform second moments make \((Z_L,Q_L)\) tight. They also give
uniform integrability of \(Q_L\) in first moment. For bounded
smooth compactly supported \(h\), joint weak convergence
therefore passes \(E[Q_Lh(Z_L)]\), and LE40 yields the
distributional integration-by-parts identity. The limit
\(Q_\infty\) is in \(L^2\) by lower semicontinuity, so its
conditional expectation is an \(L^2(p_t)\) function.
Equality against every such test function identifies it with
\(s_t\), proving LE43.

The further displayed liminf follows by taking a subsubsequence
realizing that liminf, using tightness, lower semicontinuity,
and conditional Jensen. No uniform integrability of \(Q_L^2\)
or strong score convergence is needed.
Conversely, the proof cannot identify \(Q_\infty\) itself with
the score: varying deterministic graphs may acquire conditional
variation after weak convergence. The explicit limitation in
LE43 is mathematically necessary and correctly retained.

The optimized sampler in LE26--LE43 is tied to the fixed known
profile and scale. Its score conclusion should not silently be
assigned to a different sampler shared over an unknown physical
scale interval. The theorem is nevertheless a native scalar
record statement: its eventual Gaussian noise comes from actual
location sampling, not an added continuous observation.

The new estimates do not prove that the possible \(X_\infty\)
are equal, that their scores converge along the full sequence,
or that a signed physical-scale primitive converges. The
conditional-mean contact interface is a genuine additional
original-model estimate with those precise limits.

## 7. Final gate and verification record

The claimed increment is accepted. The adaptive information set,
infinite coefficients, repetitions, stopping, strong distribution
topology, actual multinomial counts, and weak score limit have
all been checked. The earlier coercivity and white-noise work
are explicitly credited to the equal-status peer units after
complete relevant source reads; the author has not republished
them as a new batch09 theorem.

Fixed pure-power normalization and its centered signed scale
integral remain open. So do the full-sequence critical field,
non-Gaussianity, the complete scalar OS package, smooth
separated kernels, and finite-image Möbius covariance including
special conformal transformations. Nothing in this review
relaxes the complete original problem or promotes a subsequential
Gaussian-convolution score to its solution.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Verification consisted of analytic reconstruction, complete and
explicitly scoped source reads, and uv run python byte/LF/SHA256/
Git-blob metadata calculations. An initial apply-patch call failed
at JavaScript parsing before any edit; the subsequent call wrote
only this new review. No peer source, frozen author manuscript,
or old review was modified by this reviewer.
No staging, commit, or other git operation was performed.
This nonauthor PASS is bound to the exact accepted main object
in Section 1.
