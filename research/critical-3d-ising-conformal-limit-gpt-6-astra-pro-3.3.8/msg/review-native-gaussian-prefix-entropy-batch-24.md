# Complete independent review of the native Gaussian prefix-entropy lower bound

Unit **Ising 3.3.8**, batch **24**, 2026-10-12 UTC.
Reviewer: **/root**, a nonauthor of this manuscript.

**Verdict: PASS for the complete frozen manuscript, NG1–NG30, all proofs,
source uses, limit passages and scope statements, under the stated
original-model hypotheses. Mandatory revisions: 0.**

The result establishes the existence of one legal history-dependent
observer with linear prefix entropy in the stated critical Gaussian
scale range. It does not establish a response lower bound or rule out
a useful low-entropy observer. The original field problem remains **OPEN**.

## 1. Exact object, independence and complete reading

The object is the complete
[NG manuscript](../work/native-gaussian-prefix-entropy-batch-24.md):

| Field | Frozen identity |
|---|---|
| Bytes | 30,948 |
| LF | 732 |
| SHA256 | 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c |
| Git blob | 40aa216ccb1204a75c02ac9e8e2ee65904be72ff |
| CR / other unexpected C0 bytes | 0 / 0 |

I read the full frozen text in continuous ranges **1–370 and 371–732**,
with complete displays, and the full initial
[formation record](formation-native-gaussian-prefix-entropy-batch-24.md),
173 LF / 9,791 bytes, SHA256
de1613ee4ff556d15b359e19f36bca9c0166110e126112f259ba396d4fa71c07,
blob eb4931f01a18cde2a09c3d320568e3e654c720ae.
Direct byte metadata matched these identities.

The sole NG author is /root/remote_intake. I assigned the research
question, requested the original-law scope and explicit existence
quantifier, and coordinated review. I did not supply the local
covariance construction, parity-cut argument, Gaussian estimates or
proof steps before this manuscript's formation. Earlier PB coauthorship
and EP/OF/CF review are disclosed dependencies, not additional NG
authorship or independent votes. I reviewed all of this new manuscript,
rather than inferring approval from its headline inequality.

## 2. Sources actually checked

For this review I read the following new sources.

- The entire 202-LF
  [susceptibility note](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md),
  at the displayed immutable commit, returned blob
  4e52753101323f8d104c95965d2e9829aebdff97. This includes its distinction
  between summing the infinite-state correlation over a box and using
  a finite-box Gibbs susceptibility. NG uses its weaker uniform
  \(cR^{4/3}\) bound, not the linked refinement or a guessed exponent.
- Ising 3.3.10
  [HC](https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-completion-response.md),
  continuous **55–425**, returned blob
  de235532c1b5d48235e7fd14d65fe9a983cb76ff. This covers HC3–HC19:
  finite FK/parity coupling, the critical finite-component gate, bounded
  source toggle, exact exploration completion and terminal mass.
  The initial combined tool display clipped part of this excerpt;
  I recovered and read the whole 55–425 excerpt in a separate display.
  I do not claim a complete HC manuscript or complete HC review read.
- The primary
  [Duminil-Copin–Panis v2 HTML](https://arxiv.org/html/2404.05700v2),
  whose header is dated **10 January 2025**. I read continuous retrieved
  lines **0–158**, including the model and free limit, MMS footnote 1,
  infrared equation (1.6), sharp length and its critical infinitude,
  Theorem 1.3 and its displayed proof through (1.19).
  Following the initial combined-display truncation, the whole
  0–158 retrieval was displayed again and read without truncation.
  I did not read the whole 696-line paper, the complete proof of
  Theorem 1.2, or rendered PDF pages.

I previously read the complete PB and EP main manuscripts and their
existing full reviews in the roles already recorded in those batches.
I also read the complete final B22 PG main, 826 LF, and its full
565-LF independent review, including the corrected-text provenance.
For MH I had already read its complete current 914-LF main in the B21
review intake; this review does not invent a fresh full EX read or
fresh full MH-review read. HC is now the directly inspected completion
argument used for NG5–NG6.

HC adopts zero critical magnetization from Aizenman–Duminil-Copin–
Sidoravicius for this nearest-neighbor three-dimensional model.
I checked the role of that premise in the HC argument, without newly
reading the complete external critical-magnetization paper.
No quantitative magnetization decay is used. The author's narrower
EX/MH reading remains its own disclosed reading; my later source
inspection is not assigned to the author.

## 3. Original experiment and proper terminal histories: NG4–NG8

**PASS.** All Gaussian sums are absolutely finite at fixed real N,
since the source is summable and \(0\le G_c\le1\).
The diagonal makes \(A_N>0\), and the exact normalization gives V=1.
The pair law is ordered, includes its diagonal, and is multiplied by
the actual conditional terminal-history law.

HC's finite coupling dominates occupied vacuum parity edges by FK.
The critical magnetization gate gives finite FK components.
A bounded local tilt followed by a finite edge toggle gives the
specified source-parity free limit and preserves finite occupied
components. In the EX procedure every active vertex lies in a finite
source component, every queried edge meets such a vertex, and each
edge is queried only once. The parity invariant supplies an available
odd continuation whenever a residual source remains. These facts
prove termination, not merely a bound on an already terminated path.

Consequently K is finite almost surely and includes every zero query;
the odd subset k has the two-source boundary. The countable terminal
cylinders have total mass one. No self-avoidance, uniform history tail
or history-length moment is needed. This is exactly the content used
in the new proof.

The original fresh upper FK law and genuinely K-deleted lower law
have the same observer after h and the seed are fixed. Ignoring the
independent seed leaves its original law intact. The observer does
not redraw a lower-law history. Positive finite energy ensures common
compatible bit prefixes. Adding K edges under a fixed common prefix
increases outside FK bits, so the conditional probabilities obey
\(t\le r_j\le s_j\le p\). Their labels are deterministic and add no
likelihood term. The KL chain is in the correct upper-to-lower
direction and is averaged under the actual upper law.
The bound \(H_{h,m}\le m\log2\) is sufficient for original averaging.

## 4. The local one-edge gap: NG9–NG15

**PASS.** The intermediate comparison deletes just g, and conditions
on exactly the same already observed outside bits.
Deleting the rest of K lowers its f-open probability. Fixed open
prefix bits can be contracted and closed bits deleted in both laws;
ordinary FK monotonicity still applies. This comparison pays no
probability cost depending on the size of K.

Summing the restored g-bit gives a relative FK factor 1 on an
already connected endpoint pair and \(1-p/2=1/(1+t)\) on a
disconnected pair. Removing the common constant yields the exact
normalized density \( (1+tI)/(1+tE_QI) \).
Because g is absent from the common prefix, the same calculation
holds conditionally. Thus the covariance in NG10 is under the correct
just-g-deleted conditional law, with the correct denominator.

NG11 checks both terms of total covariance separately. After all
noninternal edges are fixed, the three internal edges carry an FK
law with the induced boundary partition; its covariance of the two
increasing observables is nonnegative. Their conditional expectations
are increasing functions of the remaining exterior edges: adding
those edges coarsens the partition and increases the internal law,
and also enlarges the connectivity event itself. The exterior
marginal after the fixed prefix is associated. Its covariance of
these conditional means is therefore nonnegative.
Association of the original unconditioned law alone would not have
been a sufficient justification, and is not what this proof uses.

A lattice plaquette has four internal and sixteen distinct outgoing
edges. The prefix touches none of its four corners. All sixteen
outgoing edges are present in the just-g-deleted comparison, and
each conditional closing probability is at least \(1-p\).
The original conditional probability of their simultaneous closure
is therefore at least \((1-p)^{16}\).

On this event the four corners have no exterior identification.
The remaining three internal edges form a free tree, with independent
Bernoulli(t) bits. Its exact conditional covariance is
\(t^3(1-t)\). Keeping this event inside the already proved
nonnegative covariance decomposition yields
\[
 s_f-r_f\ge \frac{t^4(1-t)}{1+t}(1-p)^{16}
           =\delta_\beta>0 .
\]
The actual observation law has not been conditioned on the
isolation event. The second derivative of Bernoulli KL is at least
four, giving \(\operatorname{kl}(s_f\Vert r_f)\ge2\delta_\beta^2\)
with no missing factor or unproved small-gap approximation.

## 5. Full-history geometry and one fixed fair rule: NG16–NG19

**PASS.** Summing the finite odd set's degree parity in each
separating half-space forces an odd number of crossing odd edges.
This proves that the corresponding full K-crossing set is nonempty.
The maximum transverse coordinate is taken over that full finite K,
so its adjacent outward parallel edge f cannot belong to K,
including as a zero query. No bound on the transverse location is
assumed. Deterministic coordinate choices and tie breaks make the
selection a function of the observed history.

The layers are spaced by four. Corners on layer q have coordinate
q or q+1; every edge incident to them has coordinates in
\([q-1,q+2]\). Any earlier selected f has its endpoints on another
selected layer and therefore touches none of these corners.
This verifies the hypothesis of the local lemma at every protected
query and every possible earlier bit outcome. It does not rely on
mutual independence between protected queries.

There are \(\lceil |x-y|_\infty/4\rceil\) protected edges.
The rule queries the complete finite selected list and then follows
a fixed enumeration of all remaining outside lattice edges.
It is independent of N and of the requested horizon m and is fair.
The first \(\min(m,L_h)\) chain terms each pay \(\kappa_\beta\);
all later KL terms are nonnegative. Empty histories cause no exception.
The all-history bound NG19 is thus pointwise in every terminal h,
rather than conditional on a favorable path event.

## 6. Infinite-volume passage and Gaussian averaging: NG20–NG24

**PASS.** For fixed finite h and m the first m labels form a finite
list. Boxes can contain K, that list and the required plaquette stars.
Every bit cylinder has the uniform positive finite-energy lower
bound stated in the manuscript. Free-box convergence therefore gives
convergence of the finite transcript probabilities, their conditional
one-bit probabilities and their KL. The proof passes the previously
obtained finite inequality; it does not exchange an infinite
connectivity event with a limit without justification.

Only afterward are the proper infinite terminal histories averaged.
Their conditional probabilities sum to one for each pair, exactly
preserving the original \(g_N(x)g_N(y)G_c(y-x)/A_N^2\) weight.
The uniform entropy cap makes the average well defined.
One may then evaluate the resulting every-N,every-m inequality on
m(N); this requires no limit uniform in the history during the
preceding finite-volume argument.

Translation invariance gives the exact pair-distance expression with
the full convolution \(C_N(r)\). Its upper bound follows from
Cauchy–Schwarz and the discrete Gaussian integral estimate.
Completing the square gives its lower bound uniformly in every r,
including half-lattice shifts. For real \(N\ge4\), each centered
interval of length N contains at least \(N-1\ge3N/4\) integers.
The resulting product restriction gives precisely the displayed
positive constant \(c_0=e^{-3/2}(3/4)^3\).
Thus \(A_N^2\ge c_0N^3\Gamma_N\), with the original normalizer.

The near-pair probability is at most
\((c_1/c_0)\chi_{4m}/\Gamma_N\). The use of a closed susceptibility
box only enlarges the strictly smaller-distance event.
The positive part in NG1 handles a bound exceeding one and has the
correct direction. No source truncation or favorable-history
renormalization is present.

## 7. Susceptibility input and the joint scale: NG25–NG30, NG1–NG3

**PASS.** The primary theorem's d=3 specialization is NG27, and its
critical sharp length is infinite. The cited MMS and infrared
statements give NG26 for the specified infinite critical correlation.
This use of an existing theorem does not assert an exponent exists.

The manuscript reproduces the needed radial argument.
The \(\ell^1\) and \(\ell^\infty\) shells give
\(cF_R\le\chi_R\le CF_R\), and monotonicity gives
\(R^3q(R)\le C\chi_R\).
Splitting \(B_R\) at an integer r pays \(Cr+C\chi_R/r\).
The ceiling choice and the separate case when it exceeds R justify
\(B_R\le C\sqrt{\chi_R}\), also at small R after adjusting constants.
For \(X=\chi_{4n}\) the two bounds on q(n) then give
\(n^3\le C(X^2+nX^{3/2})\). The infrared upper bound
\(X\le Cn^2\) absorbs the first term, proving \(X\ge cn^{4/3}\).
Reindexing and finitely many small radii give the stated all-radius
bound. This is the inspected source's argument, credited as such.

On the box of radius \(\lfloor N\rfloor\), the Gaussian is at least
\(e^{-3}\), so \(\Gamma_N\ge cN^{4/3}\) for all real \(N\ge4\).
Substituting into the exact pair estimate proves NG1 and NG3.
In particular every integer horizon with \(m^2=o(\Gamma_N)\)
is allowed, including \(m=o(N^{2/3})\). The same observer is used
throughout; no N-dependent change of rule or coupling is hidden.

## 8. Scope, execution and disposition

**PASS.** The manuscript consistently asserts existence of an
observer. Its result excludes a rule-uniform sublinear entropy bound
in the displayed original-model scale range. It does not assert
large entropy for every observer. The earlier cactus family is
correctly identified as a different finite-model obstruction.

The response also contains the source-weighted lower posterior
difference \(U_{j,1}-U_{j,0}\). This proof has paid the probability
gap but has not paid a lower bound on that difference. The chosen
extremal plaquettes may be far from the source's main region.
Accordingly NG1 is not converted into an early-response or
macroscopic-response lower bound. Neither B22's upper entropy costs
nor its review is needed to prove the new local lower bound.

Mathematical program executions, numerical experiments and diagnostic
reruns in this review: **0**. The reasoning above is analytic.
Python was used only through uv for document hashes and control-byte
checks. Those are identity checks, not mathematical verification.
No other unit, shared file, frozen main manuscript or frozen review
was edited. This review writes only its own new unit file.

The two initial combined source displays were explicitly recovered
as described in Section 2. GitHub source reads then completed normally;
the separate B21 ref timeout and its successful state reconciliation
are recorded in that publication receipt, not concealed as a clean
write response. No cache-clearing capability or browser fallback
was used for this review.

All NG1–NG30 statements and the whole manuscript's proof and scope
therefore pass with no mandatory change. The author's subsequent
receipt and acceptance of this full review is not preasserted here.
A favorable rule or a source-weighted geometric response estimate
remains to be proved. Fixed pure-power normalization, the unique
all-real-mesh field and mixed moments, non-Gaussianity, full OS and
Möbius/SCT covariance remain open.
