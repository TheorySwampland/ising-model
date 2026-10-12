# Full nonauthor review of critical source completion

**Unit:** Ising 3.3.10.  
**Batch:** 12, 2026-10-11.  
**Reviewer:** /root/frontier_transfer.  
**Author reviewed:** /root/history_stress.  
**Verdict:** **PASS for HC1--HC22 in the final frozen scope below.**
There are no unresolved mathematical objections to this version.
The qualitative EX completion gap is closed for each fixed finite
even source set in the original critical model. No conclusion about
the full conformal scaling-limit problem is inferred from this PASS.

## 0. Exact review target, reading, and contribution roles

The final reviewed main is
[source-completion-response.md](source-completion-response.md),
Git blob **196b3cffab9ada5d19e57c53da01db2d5173cc2f**,
**25,325 bytes, 595 lines**, containing HC1--HC22 and Sections 0--7.
Its exact checkpoint is
`/workspace/scratch/85835e247d5d/batch12-source-completion-proof-v3-freeze.md`.
The reviewer recomputed its Git blob identity and verified byte equality
with that checkpoint.

The complete 592-line v2 main was read without omitted sections.
Its Git blob is **fffa2a71c8c82d5e2be250bd9d556a972f224d12**,
25,132 bytes. The complete v2-to-v3 diff was then read and verified:
only the final paragraph of Section 6 changes, precisely as discussed
in Section 8 below. Thus every paragraph and formula of the final
main is covered by this review. The complete v2 and v3 handoffs were
also read. The older v1, Git blob
**897819a2cf5649b73407c715fb420e50db4dd9af**, 24,856 bytes, 587 lines,
was used to verify the complete two-hunk v1-to-v2 diff; it was not
represented as a separately completed full-manuscript read.

The parent assigned this review with a high-level candidate description:
vacuum even-subgraph/FK coupling, critical zero magnetization, and a
finite source toggle. The reviewer did not open the author's evolving
HC manuscript or supply HC derivation steps before the freeze.
The complete argument was received frozen and reconstructed independently.
This is a nonauthor review; it is not a claim of blindness to the route.

Two supplied audit leads are explicitly attributed. The parent identified
the HC20 multilinear-representative issue after reading v1. The author
identified the local-parameter constant versus moving-source tail
distinction after v2. The reviewer independently checked both corrections
and does not count them as personal blind discoveries. The correction
to the description of the reviewer's prior task brief is a provenance
correction, not a new proof contribution. This review is separate from
the earlier HS review; neither an author readback nor the parent's
integration reading creates an additional independent review vote.

The fixed remote baseline remains
`36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`.
Only this review file is written by the reviewer in the HC phase.
No other unit, navigation, commit, or forum entry is changed.

## 1. Finite graphical law and its full joint normalization: HC3--HC9

The finite graph keeps all vertices. Its couplings satisfy
\(0<\beta<\infty\), hence \(0<t=\tanh\beta<1\) and
\(0<p=1-e^{-2\beta}<1\). The HT weight in HC3 has no Bernoulli
factor on an absent edge. A fixed even source set is feasible on the
connected graph; a parity-reduced odd source set is excluded.

The elementary edge identity in Section 1 is correct for each of the
two values of \(\sigma_u\sigma_v\). Expanding over occupied FK edges
and summing spins leaves one independent sign per connected component.
This gives exactly \(2^{k(\omega)}\) in HC4, including isolated
vertices. Conditional independent cluster coloring recovers the finite
free spin law, so the subsequent use of a spin correlation as a source
normalizer has been proved, not assumed.

For a spanning forest of \(\omega\), there are
\(|V|-k(\omega)\) forest edges. Arbitrary bits on its remaining
edges determine the forest bits successively by leaf parity. The root
constraint is redundant in an even component. This proves the dimension
\(|\omega|-|V|+k(\omega)\) and HC5. An isolated vertex contributes
one component, no forest edges, and no free bit, as required.

Dividing the FK weight by this cardinality gives HC6 with a common
factor \(2^{|V|}\). For a fixed even \(\eta\), each edge already
in \(\eta\) contributes \(p/2\); each other edge contributes
\((p/2)+(1-p)=1-p/2\) when its FK occupation is summed. The odds
ratio of the resulting marginal is
\[
 \frac{p/2}{1-p/2}=\frac{p}{2-p}
 =\frac{1-e^{-2\beta}}{1+e^{-2\beta}}=\tanh\beta.
\]
Consequently the entire parity configuration has law
\(P^\varnothing\), not merely the correct one-edge marginal.
The joint support also gives \(\eta\subset\omega\) edge by edge.

For a finite \(B\), conditional cluster coloring makes the conditional
expectation of \(\sigma_B\) equal to one precisely when every FK
component contains an even number of sources, and zero otherwise.
Thus HC7 is the exact identity \(\varphi^f(A_B)=G_B\).
On \(A_B\), pairing sources along a forest gives one admissible
\(B\)-subgraph. Symmetric difference with that subgraph is a bijection
from the even cycle space onto all admissible \(B\)-subgraphs.
Their number is again HC5; it does not depend on the particular pairing.

It follows that conditioning the FK law on \(A_B\) and then choosing
uniformly among those subgraphs has joint mass
\[
 \frac{\varphi^f(\omega)}{G_B\,
       2^{|\omega|-|V|+k(\omega)}}
 1_{\{\eta\subset\omega,\ \partial\eta=B\}}.
\]
Summing over \(\omega\) therefore gives precisely HC3's sourced HT
law. For an increasing edge event \(\mathcal E\), inclusion of
configurations implies
\[
 G_B P^B(\mathcal E)
 \le \varphi^f(\mathcal E\cap A_B)
 \le \varphi^f(\mathcal E).
\]
This checks both the direction and the normalizing factor in HC9.
Every use of this source conditioning is finite dimensional. The proof
does not require any continuity of the infinite event \(A_B\).

## 2. Boundary comparison and the exact critical input: HC10--HC12

Conditioning the free FK law outside \(E(Q_R)\) induces a partition
of the shell \(\partial Q_R=Q_R\setminus Q_{R-1}\). Factoring
the cluster count proves the claimed conditional internal law: exterior
components that do not meet the shell contribute only a constant;
the others identify their boundary vertices. No interior vertex can
reach the exterior without first meeting this shell on the NN graph.

For a fixed boundary partition, the ratio of the two single-edge
weights yields open probability \(p\) if its endpoints are already
connected and \(p/(2-p)\) otherwise. Adding edges or coarsening the
partition can only change the second case to the first. Coupling
finite heat-bath chains with the same updates therefore proves the
comparison with the fully wired partition. Strictly positive finite
couplings make the finite chains irreducible, so the passage from
the coupled dynamics to their stationary laws is justified.

Fix the wired cluster sign to plus and color all other clusters
uniformly. Removing the factor two attached to the wired component
changes the total weight by a constant only. Boundary-to-boundary
edges also have constant spin weight. The spins in the interior
therefore have the usual plus state on exactly \(Q_{R-1}\),
including every interaction from that interior to its exterior NN
neighbors. The expected spin at \(x\) is the probability that its
cluster reaches the wired shell. This proves HC10 with the stated
box, without an off-by-one boundary replacement.

The critical theorem was checked directly in Aizenman,
Duminil-Copin and Sidoravicius,
[arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
29 June 2014, *Communications in Mathematical Physics* 334 (2015),
719--742, [DOI 10.1007/s00220-014-2093-y](https://doi.org/10.1007/s00220-014-2093-y).
The actual imported conclusion is \(m^*(\beta_c)=0\) for the
zero-field, unit NN interaction on \(\mathbb Z^3\).
Their Section 1.1 gives the free/plus conventions; Corollaries
1.4--1.5 and Section 3.3 give this NN application through the
transient, reflection-positive case. Their C4 means connectivity
through positive interactions, which NN couplings satisfy.
Thermodynamic plus convergence and translation invariance then give
\(m^+_{R,\beta_c}(x)\to0\) for fixed \(x\).
No magnetization exponent or convergence rate is imported.

It is the plus magnetization that is used in HC10--HC11. The
zero-field free one-point expectation alone would not establish
this boundary-connection estimate. Nor does the argument assume
that a free and wired infinite FK state have already been identified.

The construction of the infinite free FK state in Section 2 is
also valid. Restricting a larger free box induces a mixture of
boundary partitions, each above the smaller free partition. Thus
increasing cylinder probabilities have monotone limits. Inclusion-
exclusion recovers arbitrary finite patterns, giving consistent
limits on the countable edge product space. At fixed \(R\), HC10
passes through this cylinder convergence. The boundary-hit events
decrease, as \(R\) increases, to membership in an infinite component.
Here finite degree is essential. HC11 gives probability zero for
each fixed vertex, and a countable union gives HC12 for all vertices.
The infinite free FK assertion is therefore derived within the main
from finite couplings and the exact spin theorem.

## 3. Unique parity limit and the location of the RN tilt: HC13--HC16

In a finite free box, deletion of \(K\) from the spin partition
function changes its HT conversion factor by
\((\cosh\beta)^{-|K|}\). This gives
\[
 (\cosh\beta)^{|K|}\,
 \mu_\Lambda^f\!\left(e^{-\beta\sum_{e\in K}\tau_e}\right)
 =\frac{Z_\varnothing^{\rm HT}(E(\Lambda)\setminus K)}
        {Z_\varnothing^{\rm HT}(E(\Lambda))},
\]
which is exactly the probability of the all-zero pattern on \(K\).
This checks HC13, including the sign and the cosh exponent.

The exponent is a bounded function of finitely many spins. Its free
limit exists, so every all-zero cylinder has a limit. For disjoint
finite sets \(A,C\), the full pattern can be reconstructed as
\[
 P(\eta|_A=1,\eta|_C=0)
 =\sum_{D\subset A}(-1)^{|D|}
                  P(\eta|_{C\cup D}=0).
\]
This supplies all joint cylinders, not just separate edge marginals.
Their consistency gives the unique vacuum parity measure. Vertex
parity is a six-edge cylinder; applying it at each of the countably
many vertices gives empty boundary almost surely.

Passing only finite boundary-hit events from HC6 and HC10 gives
the vacuum parity analogue of HC10. Letting \(R\) grow then proves
that all vacuum parity components are finite. The optional joint-law
subsequence argument is legitimate because the product space is compact
and \(\{\eta\subset\omega\}\) is closed. Neither proof defines
an infinite uniform cycle-space selection.

Choose a finite edge set \(S\) with \(\partial S=B\), using
symmetric difference of finitely many NN pairing paths. In each
containing finite box, every vacuum configuration \(\xi\) satisfies
\[
 \frac{t^{|\xi\triangle S|}}{t^{|\xi|}}
       =t^{|S|-2|S\cap\xi|}=W_S(\xi).
\]
The finite-box change of variables is a bijection between the two
boundary sectors. Its denominator is therefore exactly
\(Z_B^{\rm HT}/Z_\varnothing^{\rm HT}=G_{B,\Lambda}\),
proving HC14. The bounds \(t^{|S|}\le W_S\le t^{-|S|}\)
give a box-independent positive denominator, so the local numerator
and denominator pass to their limits on every cylinder.

This proves HC15 as a measure identity: first tilt
\(P^\varnothing\) by \(W_S/G_B\), then apply \(\tau_S\).
The stated bounds \(t^{2|S|}\le W_S/G_B\le t^{-2|S|}\)
are valid. They are not claimed to be optimal. Independence of the
choice of \(S\) follows because every choice gives the same finite-
box cylinder limits. The limiting source correlation is the original
free spin correlation, with strictly positive lower bound
\(G_B\ge t^{|S|}\).

For nonempty \(B\), the two boundary sectors are disjoint. Accordingly,
HC15 is not a density of \(P^B\) directly relative to
\(P^\varnothing\) on unchanged configurations. The manuscript
states the necessary order correctly. Its bounded vacuum tilt preserves
almost-sure finiteness; deleting edges cannot create an infinite
component; adding the finitely many edges of \(S\) joins only
finitely many old finite components touching their endpoints.
The resulting union is finite. This proves all of HC16 without M0.

## 4. Actual query algorithm and source-weighted tail: HC1--HC2, HC17--HC19

The finite-prefix invariant
\(\partial(\eta|_{E\setminus K})=B\triangle\partial k=R\)
is vertexwise. Querying a zero edge leaves it unchanged; querying
an odd edge toggles precisely its two endpoints. An active vertex
in \(R\) has an odd, hence nonzero, number of unqueried odd edges.
Its finite search cannot fail, including after visits to an old vertex.
No self-avoiding-path property is needed.

Each active vertex is connected by already traversed occupied edges
to an original source. A newly chosen residual source is either an
original source or a previously visited endpoint, since only visited
endpoints have been toggled. Thus all active vertices belong to the
finite union \(C_B(\eta)\) supplied by HC16. A zero query can reach
an endpoint outside this set, but does not move the active vertex.
Every queried edge is consequently incident to \(C_B\), and each
edge is queried at most once. Counting incidences gives
\(\tau\le6|C_B|\), with all zero queries included.

This bound proves termination, not just bounded length of each
individual finite prefix. If a trajectory never stopped, the invariant
would force another available odd edge and additional queries at each
stage. That is impossible with only finitely many incident edges.
Its terminal residual set is empty. Empty \(B\) has the single empty
history from the start. These checks prove HC17 and the almost-sure
part of HC1 with no integrability premise.

The quantitative-in-radius HC18 has a separate finite-graph proof.
If all active vertices stay in \(Q_R\), at most \(6|Q_R|\)
distinct edges can be queried. Therefore more queries force a visit
beyond that box and hence an occupied path from some original source
to its shell. Because \(B\subset Q_{R-1}\), the initial segment
up to the first shell hit lies entirely in \(E(Q_R)\).
Applying HC9 to that increasing boundary event, then the union bound
over the distinct vertices of \(B\), and finally HC10 gives exactly
\[
 G_{B,\Lambda}P^B_\Lambda(\tau>6|Q_R|)
       \le \sum_{y\in B}m^+_{R,\beta_c}(y).
\]
There is no missing factor \(G_B^{-1}\) on the right and no hidden
source-conditioned FK measure there: that conditioning was removed
by the explicit factor on the left.

Completing within any fixed \(N\) queries is a finite union of
cylinder events. Only edges within a bounded distance of the fixed
source set can be inspected in that many queries. These same history
events stabilize in sufficiently large free boxes. Consequently the
left side passes to the free parity limit at fixed \(R\), proving
HC2. After that limit, fixed finite \(B\) and \(G_B>0\) allow
\(R\to\infty\). Since \(q_{B,N}\) decreases in \(N\),
convergence along \(N=6|Q_R|\) also proves convergence for all integer
query cutoffs. This independently checks the completion conclusion
without passing a nonlocal event \(A_B\) to infinite volume.

For a terminal finite history, fixing its queried parity pattern leaves
vacuum boundary on the unqueried graph. Its finite probability is
\(t^{L_h}Z_\varnothing^{\rm HT}(E\setminus K_h)/Z_B^{\rm HT}(E)\).
The same spin/HT conversion as in HC13 yields HC19, including
\((\cosh\beta_c)^{|K_h|}\) and deletion of the entire queried set.
Absent parity edges have not acquired a spurious Bernoulli factor.
The history event is a cylinder, so this is exactly EX22's free limit.
Terminal events are disjoint and countable; HC17 gives their union
probability one. Thus EX23's missing mass is precisely
\(P^B(\tau>N)\), and HC1's normalization follows.

## 5. Recorded polynomial and fresh mixture: HC20

The operative identity from EX13--EX15 is a linear identity for a
fixed multilinear representative in distinct edge variables. It is
not a pointwise homomorphism of the full spin-bond algebra. The v2
restriction retained in v3 is therefore material: reduce repeated
powers using \(\tau_e^2=1\), and choose coefficients and the edge
representative before seeing the history.

For each distinct queried edge, the record is either
\(t\) or \(t^{-1}\); for an unqueried edge, it is the spin bond
under the actual deleted state. Hence, for the fixed representative,
\[
 |\mathcal P(X_h)|
       \le M_{\mathcal P}
       :=\sum_S |c_S|(\coth\beta_c)^{|S|}<\infty,
\]
uniformly in every finite history and fresh spin configuration.
EX24's finite-history identity has remainder at most
\(M_{\mathcal P}q_{B,N}\). HC1 sends this to zero and gives
absolute convergence of the entire series in HC20. This argument
requires no moment of \(|K_H|\).

The parent-supplied single-edge example was independently recomputed.
When \(B=\partial e\), the source parity has its sole edge odd,
so directly recording the unreduced \(z_e^2\) gives
\((\coth\beta)^2\). The original insertion ratio for
\(\tau_e^2=1\) is one. Reducing the representative first gives
the constant one on both sides, resolving the issue. Distinct-edge
cycle identities do not license history-dependent changes of the
representative either; the fixed representative in EX's proof is
what is used here.

Each \(\mu_{K_h}\) is a genuine probability measure, defined by
its finite-deletion local RN density. The nonnegative coefficients
sum to one. Therefore the fresh-spin mixture in HC20 is a probability
on the original spin configuration space. It remains a separately
sampled experiment; the recorded observable is still inside each
conditional expectation. The signed functional with density
\(\sigma_B/G_B\) has not been identified with this positive law.

For the stated fallback mixture, subtracting the untruncated mixture
leaves \(q_{B,N}\) times the difference of two probability measures.
Thus \(\sup_A|\overline\mu_{B,N}(A)-\overline\mu_{B,\infty}(A)|
\le q_{B,N}\), exactly the probability-normalized TV convention
specified in the main. The alternative dual convention with
\(|f|\le1\) would have the usual factor two.

A compactly supported actual tensor at fixed mesh is a finite edge
polynomial with the indicated physical normalization. HC20 applies
after that mesh is fixed. The bound proportional to
\(\mathcal A(E)=O(a^{-3})\) is retained, so this is not an estimate
of a joint cutoff/mesh error or a source-summed continuum insertion.

## 6. Finite local parameters and the order of suprema: HC21--HC22

For a deterministic finite \(F\), the finite sourced HT law changes
by the positive local factor \(L_\kappa\) in HC21. The source set
is the same on both sides, so unlike HC15 this is a direct density
between two laws on the same boundary sector. Cylinder convergence
and the positive local denominator prove the infinite-volume identity.
There is no need to perturb the global critical inverse temperature
or to construct a signed spin reference probability.

Here is an explicit independent check of the derivative envelope.
If \(F\) is empty, \(R_\kappa=1\) and there are no nonzero
coordinate derivatives. Otherwise, on a compact positive parameter
set, let
\[
 m=\min_{\kappa\in\mathcal K,\zeta\in\{0,1\}^F}
               L_\kappa(\zeta)>0,\qquad
 A_j=\max_{|\gamma|=j,\kappa\in\mathcal K,\zeta}
               |\partial^\gamma L_\kappa(\zeta)|
 \quad(0\le j\le2).
\]
Write \(D_\kappa=E_{P^B_{\beta_c}}L_\kappa\). Then
\(D_\kappa\ge m\) and
\(|\partial^\gamma D_\kappa|\le A_{|\gamma|}\).
The quotient rule gives, for any two coordinates \(e,f\),
\[
 \partial_{ef}(L/D)=\frac{L_{ef}}D
 -\frac{L_eD_f+L_fD_e+LD_{ef}}{D^2}
 +\frac{2LD_eD_f}{D^3}.
\]
This applies also to repeated coordinates. It gives a bound, for
example, by
\(A_2/m+(2A_1^2+A_0A_2)/m^2+2A_0A_1^2/m^3\).
The zeroth and first derivatives have the corresponding simpler
bounds. Every constant is independent of which probability
\(P^B_{\beta_c}\) is used in the expectation, so it can be chosen
independently of \(B\) when \(F,\mathcal K\) are fixed.
Smoothness holds on the positive orthant; differentiation on a compact
subset is consequently unambiguous.

The query rule is fixed independently of the parameters. Its events
\(\{H=h\}\) therefore remain the same measurable events. Finite
history masses satisfy
\[
 \partial^\alpha\pi_{B,\kappa}(h)
 = E_{P^B_{\beta_c}}[
          (\partial^\alpha R_\kappa)1_{\{H=h\}}].
\]
Bound the integrand by its uniform finite-pattern envelope first.
Only then take the parameter supremum and sum over disjoint terminal
events with \(|K_h|>N\). This yields
\[
 \sum_{|K_h|>N}\sup_{\kappa\in\mathcal K}
        |\partial^\alpha\pi_{B,\kappa}(h)|
       \le C_{F,\mathcal K,\alpha}q_{B,N},
\]
which is the middle line of HC22, including the supremum inside
the sum. No exchange of an uncontrolled supremum with an expectation
has occurred. The zeroth-order bound also proves the first line.
Absolute continuity transfers completion to all these perturbed laws.
Summing the derivative expressions is justified by their absolute
envelopes and gives the derivative of the normalized density's mean,
hence the last line of HC22. First and second derivatives of bounded,
parameter-independent history observables follow by the same bound.

This removes a local history-normalization obstruction in HS1--HS8.
The operative HS formulas were checked directly: they retain the
source derivative in the mean score and the negative queried-odd
contact in the diagonal second response. HC22 does not change either
term. It also does not automatically control arbitrary unbounded
history observables or a number of varied bonds tending to infinity.

## 7. Operative sources actually checked by this reviewer

The following table distinguishes this reviewer's reads from the
author's broader source inventory. A prior PASS label is not used
as a replacement for any operative proof read.

| Source | Exact identity | Actual reviewer read and use |
| --- | --- | --- |
| Current remote repository guide | `0f0b092d419aeb62b1cccce22a8c66929b38e05a` | Complete at the start of this batch; unit scope and read/write constraints |
| ENTRY.md | initial read `3984b6adefee02935ebe9b234777453ba1474f63` | Complete 339-line initial snapshot; later parent navigation edits are not proof inputs |
| input/problem.md | `30a1064c0386821a8a3653fa52eb0e8791b92a76` | Complete 18 lines; full original-model target |
| input/README.md | `900acd4fa53f3bb5ce4c5524a1c43387a612e159` | Complete 23 lines; unit conventions |
| [EX](source-exterior-response.md) | `47926f3cab0b801b346a5d53af03e1f469566a99` | Complete 670 lines for this HC review; exact algorithm, distinct-edge insertion, EX22--EX28 limits and retained costs |
| [CF](current-fusion-response.md) | `bd902462ce68d91e63f4829f3084a753d159d99c` | Complete Section 6, lines 580--633; finite-cylinder parity and local deletion construction; no fresh full-CF review claimed |
| [DS](deletion-stability-response.md) | `385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353` | Operative Section 3, lines 171--230, re-read for finite FK/ES probabilities and monotone coupling; HC rederives these finite facts |
| [HS](history-stress-response.md) | status-only main `541a45753ca72db4e239b3e4250cdd1427b57f18`; mathematical freeze `b08be55edc29b20434f05d4d7bddc1b8bcefdd58` | Lines 1--240 read, including complete Sections 0--1 and HS1--HS8; used for the local score/contact interface, not as an HC completion premise |
| [HC handoff](../msg/source-completion-response.md) | Complete handoffs accompanying v2 and v3 | Full source and role inventory; distinguished from mathematical proof evidence |

For the primary cited in Section 2, the reviewer directly read the
versioned HTML's complete Sections 1.1--1.5, 2.1--2.3, 3.1--3.3,
and Appendices A and B, with overlapping reads covering the full
main mathematical text. The arXiv metadata was opened separately.
The proof chain and actual application were read, not only a search
snippet or theorem title. No complete PDF read or read of the full
bibliography is claimed. The sole imported critical conclusion is
the one specified in Section 2.

The author's unsuccessful versioned PDF request is not counted as
successful access by either participant. His older author-hosted PDF
is not needed for this review's exact-version evidence. Other units,
the FT or GR theorems, and forum claims supply no HC premise here.
No new numerical calculation was needed to verify these finite
identities and measure-theoretic limits.

## 8. Corrections, remaining scope, and final determination

**Resolved correction from the parent, v1 to v2:** HC20 now uses a
fixed multilinear edge-polynomial representative, reduced before
recording. Its citation is EX13--EX15. The finite single-edge
counterexample above shows why the original unrestricted wording
could not be retained. The author also completed the stated EX
readback range. All displayed HC formulas were unchanged.

**Resolved clarification from the author's self-check, v2 to v3:**
the local-parameter RN derivative constants can be independent of
\(B\). The bound nevertheless contains \(q_{B,N}\), whose
vanishing has been proved with \(B\) fixed. The final main and
handoff distinguish this from a uniform small-tail estimate for
moving sources. The reviewer independently checked the constants,
as exhibited in Section 6. The complete one-hunk main diff contains
no other mathematical change.

**Provenance correction requested by the reviewer:** the handoff now
acknowledges the high-level route supplied in the parent's task brief.
It accurately records no pre-freeze contribution of HC derivation
steps by this reviewer and does not call the review blind.

The final scope is exact. For each fixed finite even \(B\), HC1--HC2
prove almost-sure completion and a source-weighted plus-boundary tail
at the original critical NN model. HC13--HC16 construct the actual
infinite source parity law and prove all its components finite.
HC19--HC20 then make the fixed-polynomial EX series and fresh-spin
mixture complete. HC21--HC22 give uniform local-parameter and
twice-differentiated history tails for a fixed finite coupling set.

These results require no M0 and no normalization choice. Their
limitations remain mathematical rather than procedural:

- Almost-sure finiteness supplies no finite value of
  \(E|K_H|=\sum_{N\ge0}P(\tau>N)\). EX26's mean-dose estimate
  still needs its own integrability and scaling premises.
- The plus-boundary bound retains \(G_B\) and the actual finite
  source sum. Neither a decay exponent nor a completion tail at a
  specified mesh-dependent budget is proved for general moving sources.
- The finite-toggle bounds may deteriorate with the length of the
  paths joining sources. This is distinct from the \(B\)-independent
  local-parameter constants for fixed \(F,\mathcal K\).
- Compactly supported raw stress still has its actual volume factor,
  local means, and signed contacts. Fixed-mesh completion alone does
  not pay a joint mesh/cutoff limit or an expanding deformation support.
- No new physical conditional spin law, Ward amplitude, scalar conformal
  covariance, or special conformal transformation theorem is obtained.
  The quantitative hypotheses of HS21--HS25 remain in place.

The proof uses finite source sets and finite observations first,
then the free-box limit, then the query cutoff or radius limit.
Within that order and the corrected fixed-representative scope,
all HC1--HC22 assertions and all stated interfaces pass this full
nonauthor review. The original full Ising 3.3.10 problem remains open.
