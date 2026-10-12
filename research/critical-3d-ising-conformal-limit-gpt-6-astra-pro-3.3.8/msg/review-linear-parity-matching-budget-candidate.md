# Complete nonauthor review: linear parity-cluster matching budget

**Unit:** Ising 3.3.8.
**Reviewer:** /root/b18_report.
**Mathematical author:** /root/linear_response.
**Date:** 2026-10-12 UTC.
**Verdict:** **PASS**, all PMB1--PMB16 and every unnumbered argument.
**Mandatory corrections:** **0**.
This is one complete nonauthor review of the PMB candidate.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Frozen target, actual reading and independence

The exact target is the frozen
[PMB main](../work/linear-parity-matching-budget-candidate.md).
The accompanying
[formation](formation-linear-parity-matching-budget-candidate.md)
records the actual author sequence and historical pending status.

| File | LF | Bytes | SHA256 | Git blob |
|---|---:|---:|---|---|
| Main | 312 | 12211 | d33ded7bd8394b2f50369a49c3a09094c648bceda65127ea0c42969a30f9a8eb | 47125f0d0acd297d0e5febdfe6ca5b62a0f1d8f9 |
| Submission formation | 186 | 9980 | 67a9c4dc8063f9bb4a75d799090648e1aaf699a89011106312ad090673735ca9 | c7bfff50ee24120cf9e680ea0b4fb4547b5685c1 |

The reviewer actually read the complete main312 in one unclipped
display and the complete formation186 in one unclipped display.
The reviewer then reconstructed every numbered inequality and its
unnumbered finite, source, limiting and original-law steps.
Both frozen identities were freshly checked after these reads.
No target, formation or predecessor byte was changed.

Before the new proof was supplied, the reviewer had completely read
the preceding LC225 and PM524 and had analytically checked LC1--LC4.
The reviewer's separate attempt at a general linear bound concerned
selection bias in a pending odd-cluster mass; it did not produce a
proof or a finite ferromagnetic counterexample. The reviewer explicitly
reported that status before receiving PMB's proof and did not supply
the coloring, finite-energy, reciprocal-count or fractional-mark steps.
The author had already sent the new scalar route to root after the
recorded 16:04:50 UTC clock. The mixed-source extension was also
formed by the author, not this reviewer.

The reviewer's hand calculation of the older four-vertex LC example
is not used in PMB. The informal LC check was not a formal vote,
and this PMB review does not retroactively turn it into one.
Root's runtime failure does not establish a GitHub fault, alter
authorship, or authorize this reviewer to supply root's own receipts.
This document gives no author acceptance, publication or batch
assignment that has not actually happened.

## 2. Finite setting and the mixed cost: PMB1--PMB4

The graph is loopless, with free zero-field FK law at q=2.
Parallel edges remain separate copies and count separately in
the incident coupling sum. A proper coloring makes the incident
edge sets of distinct vertices of one color disjoint, even when
those vertices have common neighbors. Edge or vertex deletion
preserves the coloring and the same upper bound b.

The definitions p_e=1-exp(-2J_e), c=exp(-2b)>0 and
C_0=chi/c are consistent. In particular C_0>=1.
For a subgraph of the original nearest-neighbor cubic lattice,
chi=2 and b=6 beta_c give C_0=2 exp(12 beta_c).
No uniform constant over unbounded incident coupling sums or
over arbitrary contractions is asserted.

For nonnegative f,g, cluster source masses and S_{f,g} are
well defined. Repeated source/mark positions and overlapping
probe supports cause no diagonal exception. Since A has even
cardinality, the number r of A-odd clusters is even.
Every odd cluster, including each zero-mass one, is retained
in the perfect-matching problem. The r=0 definition is explicit.

Each matching cross term is nonnegative, and all of its terms
are among the products in
(sum_C M_f(C))(sum_C M_g(C)).
Thus 0<=m_A(f,g)<=||f||_1 ||g||_1.
The mixed minimum is over finitely many matchings; no scalar
opposite-sorting formula is assumed for two different probes.
For f=g, the cost is exactly twice the minimum sum of products,
as required by PM36. Empty A has zero cost.

PMB4 follows from the two separately verified bounds in
Sections 3--4 below. Their minimum can be taken because they
bound the same expectation with the same deterministic field sum.
The final C_0 k factor uses exactly k(k-1) ordered mark pairs.

## 3. The reciprocal count: PMB5--PMB7

Fix any finite set T of m marks; its parity need not be even.
Choose a color with n>=m/chi marks and expose the incident
edge sets of those selected vertices successively.
For one FK edge, conditional on all other bits, its open
probability is p_e when its endpoints are already connected
and p_e/(2-p_e) when they are not. Both are at most p_e.

Consequently the probability of closing a selected vertex's
entire star, conditional on every bit outside that star, is
at least product_{e incident x}(1-p_e)>=c. This follows by
closing its edges successively; the same uniform one-edge
bound holds after any previously fixed bits of that star.
It then also holds after conditioning on an arbitrary
positive-probability event measurable outside that star,
by conditional averaging.

Earlier selected-star indicators are measurable outside the
next star because their edge sets are disjoint. Their actual
indicators need not be independent. Thus the conditional
probability of each next indicator being one is still at
least c after every earlier indicator history.
Every successful closed star produces a distinct odd
singleton cluster of T, including if its source mass is zero.
Writing X for the number of these successes gives r_T>=X.

For 0<=s<=1 the one-step conditional generating factor is
1-(1-s)P(I_j=1 | earlier indicators)<=1-c+cs.
Induction, multiplying by the nonnegative earlier factor,
proves E s^X <=(1-c+cs)^n. Integration gives exactly

\[
 E\frac1{1+r_T}
 \le \frac{1-(1-c)^{n+1}}{c(n+1)}
 \le \frac{1}{c(n+1)}
 \le \frac{\chi}{c(m+1)}.
\]

The last comparison follows from chi(n+1)>=m+chi>=m+1.
For m=0 take n=0; both the integration and the stated
inequality remain valid. Positive finite b and the zero-edge
case b=0 cause no limiting exception.
No probability that all m stars close simultaneously has
been dropped, and no independence assertion is needed.

## 4. Exact clusters and fractional marks: PMB8--PMB11

The one-cluster factorization is valid for the genuine
unconditioned free FK graph H. On C_a=C, every boundary
edge is closed and the connected interior contributes a
factor independent of the exterior. The exterior is free
FK on H with C removed. For b outside C,

\[
 E[M_g(C_b)\mid C_a=C]
 =F_{H\setminus C}^{g1_{C^c}}(b)
 \le F_H^g(b).
\]

The comparison follows from ordinary ferromagnetic graph
monotonicity and nonnegative source weights. Multiplication
by the fixed M_f(C), followed by the sum over exact C,
proves PMB8: the remaining expectation
E[M_f(C_a); b not in C_a] is at most F_H^f(a).
The restriction b not in C_a is discarded only through
nonnegativity, without conditioning away its probability.

For two exact disjoint clusters C,D, the finite FK cluster
count is the exterior count plus two. All edges between
either selected cluster and the exterior, and between C
and D, are closed. Summing the two connected interior
weights leaves a constant times the free exterior weight.
Thus the exterior on H minus C union D is again fresh
free FK. Exact-cluster events of zero probability are
never conditioned on. This argument requires neither
an upper marginal nor arbitrary prefix wiring.

For r>=2 odd clusters, a uniform perfect matching pairs
each fixed cluster i with each j!=i with probability
1/(r-1). Its expected mixed cost is therefore

\[
 \frac1{r-1}\sum_{i\ne j} M_f(C_i)M_g(C_j).
\]

The minimum is at most this mean. If d_i=|A intersect C_i|,
expansion over ordered a,b gives d_i d_j choices for the
ordered cluster pair i,j. The factors d_i d_j in PMB9
cancel these multiplicities exactly. This is a fractional
expansion of an actual cluster matching, not a fixed
matching of deterministic marks. At r=0 the manuscript
explicitly defines all displayed summands to be zero.

Now fix one deterministic ordered pair a,b and its exact
distinct odd clusters C,D. Let u,v be their odd positive
mark counts and m=k-u-v>=0. All remaining marks, including
ones which ultimately belong to even clusters, stay in the
free exterior. Its odd count satisfies r-1=1+r_out.
PMB5 applies there with the same inherited C_0.
The conditional source product and u,v are fixed, so the
conditional summand is at most
C_0 M_f(C)M_g(D)/(uv(m+1)).

The algebra in PMB10 is exact:

\[
 uv(m+1)-(k-1)
 =(u-1)(v-1)+m(uv-1)\ge0.
\]

Both factors u,v are at least one, so this supplies the
uniform denominator k-1 in PMB11. Averaging over the
exact C,D keeps their actual probabilities. Only then
may one drop the nonnegative oddness restriction and
apply PMB8 to this fixed deterministic pair a,b.
Summing the ordered pairs proves the C_0/(k-1) part.

For the coefficient-one part, compare any actual
cluster matching to all distinct-mark nonnegative cross
products with the indicator C_a!=C_b, and use PMB8
term by term. Equivalently, drop the denominator
d_i d_j(r-1)>=1 and oddness restriction in PMB9 while
retaining that distinct-cluster indicator.
This independently proves the other part of the minimum
in PMB4. In particular the random small value r=2 has
not been replaced by the deterministic cardinality k:
the missing factor is paid by the exterior estimate
together with the exact u,v multiplicities.

Two endpoint and degenerate checks agree with the formula.
For k=2 the coefficient-one estimate bounds the two
ordered disjoint-cluster products with no spurious factor
two. In an edgeless graph with chi=1 and b=0, every mark
is an odd singleton and PMB4's factor 1/(k-1) is precisely
the uniform-matching average bound. Zero-source odd
clusters remain in both checks and in the general proof.
These are algebraic checks, not executable enumerations.

## 5. Actual mixture and mixed response: PMB12--PMB15

PMB12 uses every B subset K with its modulo-two boundary,
its original t^{|B|} factor, and the true partition
normalizer Z_K. The exact density and the vacuum HT
marginal are the proved PM36 identities. In particular
q_K is a probability law, and infeasible parity labels
have q_K=0. A newly sampled lower FK graph is independent
of this label; no additional standard joint law is inferred.

The same-H parity event is increasing: merging clusters
which all have even A parity preserves that property.
The finite monotone coupling from PM36 therefore has
unconditioned lower marginal phi_H and parity-conditioned
upper marginal. Its construction uses association of the
unconditioned law, not association after parity conditioning.
PM36 and its complete review were read for this dependency.

If an upper cluster contains lower clusters indexed by J,
its mixed source-product increase is
sum_{i,j in J, i!=j} M_f(C_i)M_g(C_j).
It contains every paired odd-cluster cross term, together
with other nonnegative terms. Every upper cluster has an
even number of lower odd clusters; pairing within each
one produces a perfect matching of all lower odd clusters.
The resulting cost is at least their global mixed minimum.
This proves PMB13 after expectation and multiplication by
g_A. At g_A=0 the covariance and left side both vanish;
at g_A=1 there are no odd clusters almost surely.

Summing with t^{|B|}/Z_K gives M_K<=R_K. Here R_K compares
S_{f,g}^H under the actual restricted full-E FK sample
with S_{f,g}^H under fresh phi_H. These are the same two
laws and the same full-H observable as in PM36.
Restricting a full-E configuration can only decrease
S_{f,g}, so R_K<=V_E(f,g)-V_H(f,g)=L_K.
Finally V_H(f,g)>=0 gives L_K<=V_E(f,g).
Nonnegative connection differences pay these comparisons;
no positive-semidefinite mixed-kernel claim is necessary.

For every label with k=|partial B|<=m, PMB4 bounds its
fresh cost by C_0 m F_{*,E}^f F_{*,E}^g.
Graph monotonicity gives F_H<=F_E. Summing against the
unchanged q_K, whose total mass is one, proves PMB15.
At integer m=0 or 1 only empty boundaries can contribute,
and their cost is zero. Neither the number of labels,
|B|, |K| nor a moment of any of them enters this bound.

## 6. Free limits and the original history law

Fix finite A,K before exhausting the locally finite graph
by increasing free boxes. Use the inherited coloring and
coupling bound at every stage. In the increasing FK
coupling, a limiting connection between fixed vertices
has a finite path witness and hence is eventually present.
The partition of a finite marked/source vertex set
therefore stabilizes, including the nonmonotone parity
information. For finitely supported f,g this passes the
odd-cluster list, its masses and the finite matching minimum.

For summable probes, approximate by finite supports.
Every matching cost is bounded by the same fixed
||f||_1||g||_1; the finitely many candidate matching costs
converge, so their minima converge. Source products and
covariances have the analogous product domination.
This passes PMB4--PMB15, with field comparison to the
infinite graph if a finite-box supremum is used.
Two whole exact clusters were conditioned on only in
the finite proof. Infinite clusters cause no exception
to this finite-partition and fixed-source passage.

The upper restricted law must pass as well as the lower
law. PM36 supplies that passage from the original full-E
configurations, the fixed-K finite density sum, and its
limiting cylinder identification. Its consistent finite
vacuum marginals supply the canonical infinite label law.
The manuscript correctly adopts this complete step and
does not infer the upper law merely from lower convergence.

In the cubic critical application, the original nonzero
source w defines the same proper SP/HC history prior nu_w.
All zero queries remain in K_h and the diagonal history
is empty. Proper completion supplies finite K_h almost
surely. At each such history, the vacuum label and fresh
H=E minus K_h experiment have precisely the preceding
laws, independently as stated in PM36.

History-dependent 0<=f_h,g_h<=w remain summable.
Their fields are bounded by F_E^w and their full mixed
variance by V_E(w). Apply the fixed-history theorem and
then average under this unchanged nu_w. Countability,
nonnegativity and the finite V_E(w) bound justify this
step; no history-length or parity moment is assumed.
No fixed-source domination bound is asserted uniform
in a later growth of N.

## 7. Original Gaussian budget and nonimplications: PMB16

The fresh PB read covers PB25--PB31. The variance-one
source is exactly w_N=g_N/A_N with g_N(x)=exp(-|x|^2/N^2),
not an altered Gaussian or a renormalized history prior.
PB proves F_max,N=Gamma_N/A_N, the all-real-N convolution
lower bound A_N^2>=c_0 N^3 Gamma_N, and the infrared
upper bound Gamma_N<=C N^2. Thus F_max,N^2<=1/(c_eff N)
for every real N>=4. PMB adopts that established bound;
it needs no new susceptibility exponent.

The scalar normalizer A_N remains a research normalizer,
not the pure power required by the original full problem.
With V_E(w_N)=1 and C_0=2 exp(12 beta_c), PMB14 and
PMB15 give exactly the two bounds in PMB16's minimum.
The result applies to both nonnegative dominated probes
and all finite deleted sets before the original average.

For any integer-valued cutoff m_N=o(N), the low-parity
sector consequently tends to zero through all real N.
If the mean complete PM certificate has positive liminf,
its complementary cost-weighted sector has the same
positive liminf bound after subtracting this vanishing
part; the corresponding limsup statement is also valid.
This does not bound an unweighted label probability,
because its conditional source cost need not have a
bound uniform in N. Nor does a small lower certificate
bound R_K or L_K from above.

The parameter m counts parity marks. It is not a count
of observer queries, an upper-prefix clock, or a wired
quotient size. In particular PMB1 is not automatically
inherited by contracted prefixes. This result does not
solve a linear early-response budget or pay positive
macroscopic retained/far source mass.

## 8. Actual dependency reading and exact source identities

The following predecessor bindings were freshly recomputed.
That metadata check is distinct from the body reads recorded
below. It does not confer another predecessor review vote.

| Source | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| [PM36 main](../work/parity-cluster-matching-response-batch-36.md) | 524 / 19878 | 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389 | 4e3f9737daefded8f2596191bc3c884f931dbda1 |
| [PM36 full review](review-parity-cluster-matching-batch-36.md) | 274 / 14153 | 21ccd85e85029203ea8395d502d4f7092f6326d3d3a7110eadaca5967afa12e8 | f11717bb1fd0e488248a111ba080f7e5fec2729d |
| [PM36 final formation](formation-parity-cluster-matching-batch-36.md) | 290 / 16568 | d105ae24d112471843ccf0b2bccdf58793e7162516d285a63b8da04cf7f34dcf | 08a94e54f16f85fe01aeec6b0a74dbf1e1f777c1 |
| [FH34 main](../work/full-fk-cluster-response-batch-34.md) | 544 / 22559 | 176e5bdc9e65c1779b7d616dbcec8b2765816e9124611e2c3d13340444b5b549 | 7e2857636973a31d2dda42f9385ef59c10450a8f |
| [FH34 full review](review-full-fk-cluster-response-batch-34.md) | 278 / 14803 | 1a2eb9597b026acf1b174113603fc67cc929132499711c544276db19dbf14773 | ebf4570e5ee71ac90204bf24d65d6d4d8a0f7467 |
| [PB18 main](../work/pinned-prefix-budget-batch-18.md) | 746 / 32492 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 |
| [PB18 full review](review-pinned-prefix-budget-batch-18.md) | 477 / 24453 | a6ef50bf2d47cbd108d242024f3897509118a49fbc5a10943516fd294bf53766 | d76bb404546af5ab469fad98cb97e3ca756232e1 |
| [LC exploration](../work/exploration-low-parity-cost-after-batch-36.md) | 225 / 9740 | 901196fc98e78561fd19b010d2742fd1c5a8b7bb1c98e246fffc4774f535d885 | 7ab2122063871df03ba38496fb228c8465e65344 |

The reviewer freshly read full PM524 and LC225 in the
immediately preceding LC check. In this PMB review the
reviewer newly read full PM review274 and final formation290,
each in one unclipped display. The latter is an actual
read of the final file, including its author's acceptance
appendix; it is not a claim of having read the old independent
245-LF file before that append. PM's sole complete review
is root's recorded PASS, actually accepted by its author
after clock15:48:06 UTC. This reviewer adds no PM vote.

The reviewer previously read all FH544 and its full review278
during HI35 review. The fresh FH range here is 228--265,
including the exact-cluster free-exterior factorization.
Both the one- and two-cluster factorizations needed for
PMB were additionally reconstructed above from finite
FK weights. No retained-bypass lower bound is imported.

The reviewer previously read complete PB746 during B18
integration and complete review477 in the CC continuation.
The fresh PB range in this review is 410--590, completely
displayed. Only the original field estimate is needed;
PB's prefix-square budget and PT future-time identities
are not new ingredients of PMB's linear parity count.
The author's own fresh PB410--525 range is a separate
record and is not inherited as this reviewer's range.

Original proper history completion is adopted through the
explicit PM statement. The reviewer's own earlier direct
reads also include full SP677/review652 and full HC602/
review528 at immutable pin
63a39a234d604e289221b6c7de66893e6e23f8b2 in unit 3.3.10.
Those actual scopes and identities are preserved in the
[HI35 complete review](review-history-avoidance-cluster-budget-batch-35.md).
No new peer body or primary paper was fetched for PMB.
The old/current SP and HC freeze differences remain
limited as recorded there; a predecessor review bound to
an older freeze is not silently rebound to new bytes.

The prior primary finite-FK/GKS reading documented in HI35
also remains prior reading. No full primary proof, displayed
PDF inspection or another actor's wider source coverage
is newly claimed here. PMB's one-edge probability and
finite exact-cluster arguments were checked directly.
The source-credit chain and the critical completion
premise are retained, without an independent new vote
for all ancestors.

LC225 remains an exploration without a formal review
vote. PMB8 and PMB4's quadratic alternative are proved
again in the candidate, so LC's unreviewed status does
not replace a needed proof. Its failed pointwise fixed-
mark shortcut, the unrelated observer exploration, HI35,
and the CC completed-cluster attempt are not PMB premises.

## 9. Execution and final scope

All proof checks here were analytic. Mathematical programs,
model enumerations, numerical experiments, CAS, simulations
and executable theorem-checker runs: **0**. Python was used
only through uv run for document metadata and format checks.
No old diagnostic was rerun.

Only this own-unit review is written by the reviewer.
The main, formation, frozen predecessors, other units,
shared files and remote repository are not edited.
The author will separately read and accept or respond
to this complete review; that later action is not prefilled.
This PASS concerns the full fresh-law linear parity
matching budget, its mixed-source response certificate
and its all-real-N original-law consequence in the stated
scope. It pays no missing macroscopic positive mean,
pure-power scaling normalization, full continuum limit,
non-Gaussianity or conformal covariance of that limit.
