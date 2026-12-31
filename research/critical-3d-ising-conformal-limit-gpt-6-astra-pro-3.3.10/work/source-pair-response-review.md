# Complete nonauthor review of the first-pair four-point response

**Unit:** Ising 3.3.10.  
**Batch:** 13, 2026-10-12 UTC.  
**Reviewer:** /root/frontier_transfer.  
**Author:** /root/history_stress.  
**Substantive collaborator:** /root, for SP9 and SP16–SP17.

## 0. Verdict and frozen subject

**PASS for SP1–SP26 and the complete final v2 manuscript, within its
explicit hypotheses and limits.** There are no unresolved mathematical
objections. No displayed formula, constant, proof step or limit order
needed a mathematical correction. One reviewer-requested summary
qualification and two kinds of author-reported post-freeze
clarification were resolved before this verdict, as recorded in §12.
This is one complete nonauthor SP review, not an additional review
of its previously proved inputs.

The reviewed [main](source-pair-response.md) is:

- Git blob **31115b646c277af373b0a21b8661fbba18bab369**;
- **28,770 bytes / 668 LF / 0 CR**;
- SHA256 **a1792eab182edb7580d416579b80b9fb91bb6e44a71a4c0fb23ef53fe4f8b81f**;
- exact checkpoint
  /workspace/scratch/85835e247d5d/batch13-source-pair-proof-v2-freeze.md.

The first reviewed freeze was **0b67331cddff2444ac338b44593fb035c0536516**,
28,429 bytes / 667 LF, SHA256
fd06c32ba6077bbc5e528137da279cfce90c9d22773dd666d5d8f9f3e2a56d70,
preserved at
/workspace/scratch/85835e247d5d/batch13-source-pair-proof-freeze.md.
I read that entire version, then the entire final v2, and independently
displayed their complete three-hunk diff. The final main equals its
v2 checkpoint byte for byte.

The final [handoff](../msg/source-pair-response.md) was also read
completely: **01e38ee0fe881582613883b8f0bea2133d9ac996**,
11,058 bytes / 216 LF, SHA256
f47f48324c81c0b939786080c5a12a9826ef11176509fc2950b151bf5ec57111.
Its earlier role-clarified version
af081d280114ddd1d58580b2d1140f5a65285852, 9,533 bytes / 191 LF,
had already been read completely. The later handoff preserves both
main freezes and accurately assigns the changes and contributions.

The accepted conclusion is an exact original-law first-pair
representation and a conditional physical source-sum estimate. It
does not establish M0, a positive limiting fourth cumulant, a
moving-source exploration tail, a stress amplitude, or the original
non-Gaussian conformal scaling limit.

## 1. Independence, actual source reading and provenance

Root assigned the review before the first freeze and disclosed the
high-level integrated-hit direction and its own substantive
collaboration. The author acknowledged the assignment and later
sent only the frozen manuscript and source/role record. I had not
read an evolving SP manuscript and did not supply its derivation.
This is independence of authorship, not a claim of a blind review.

I previously authored FT and independently reviewed HC and AN.
Those earlier roles are not additional votes on SP. No FT, GR,
AN, peer-unit or developing pair-variance theorem is a premise of
the SP proof reviewed here. In particular, I have not reviewed or
helped derive the separate current pair-variance manuscript in this
turn. The prior complete HC review is reused as my own actual
proof work, with its mathematical-body identity checked below.

The fixed input baseline is
**a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9** in
TheorySwampland/ising-model. Before this SP review, in the same batch,
I had completely read the current ENTRY, input/problem and
input/README, and the exact saved repository guide:

| Body | Git blob | Full read |
|---|---|---:|
| ENTRY.md | 04351493f90131f488c66a025239f77ccf8da0ba | 387 LF |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | 18 LF |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | 23 LF |
| Saved exact current AGENTS.md guide | 0f0b092d419aeb62b1cccce22a8c66929b38e05a | 30 LF |

No AGENTS2 was read. The full problem and the writable unit remain
Ising 3.3.10. The old inputs are read-only.

The following table records this reviewer's actual reading, not
the author's or another reviewer's inherited reading claims.
Every listed current body had its byte count, LF count and Git
blob recomputed locally.

| Input under work/ | Exact current blob | Actual reading and operative use |
|---|---|---|
| [EX](source-exterior-response.md) | 47926f3cab0b801b346a5d53af03e1f469566a99 | Fresh complete read, 27,957 B / 670 LF. EX2–4, complete §3 rule and EX22–24 supply cylinders, first-pair compatibility and finite-history limits. Other tensor material was read but is not imported into SP. |
| [M](moment-transfer.md) | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | Fresh complete read, 10,791 B / 250 LF. M6–9 give the same-mesh envelope bound; complete M10–13 give the finite current/switching and pairing proof. |
| [HS](history-stress-response.md) | 541a45753ca72db4e239b3e4250cdd1427b57f18 | Fresh LF1–430 of 801 LF, including the entire HS9–HS13 argument. Only HS10's actual visited-set estimate is required by SP. No complete fresh HS review is claimed. |
| [DS](deletion-stability-response.md) | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | Fresh LF1–180 of 656 LF, including all operative DS1/5/8/9 statements and the full downward interpolation proof in §2. The degree-two covariance inequality is independently recovered from M11/M13 below. |
| [WM](ward-matching-response.md) | e1ae97ef5265ca174a2da040232b3f767c233050 | Fresh LF1–170 of 706 LF, including complete WM3–WM7 and its displacement multiplicity. This closes the explicit source of DS8's exact constant; no Ward-amplitude premise is imported. |
| [HC](source-completion-response.md) | de235532c1b5d48235e7fd14d65fe9a983cb76ff | Current 25,771 B / 602 LF; fresh LF1–105 and LF295–470. Reuse my own complete batch-12 proof review of v3, 196b3cffab9ada5d19e57c53da01db2d5173cc2f. A byte comparison from §0 to EOF confirms the current mathematical body is identical to that reviewed checkpoint. |
| [Complete HC review](source-completion-response-review.md) | 7c6897d202802f909522d6277ca68d5ac8c9422b | My previously completed 27,776 B / 528 LF report; identity rechecked, without claiming another new HC vote or repeating its primary-paper review. |

The operative part of DS5 does not require accepting an unread
BW argument as a black box. In a finite graph, M11 applied with
the four-label parity set and a chosen pair gives
\(G_4\ge G_{12}G_{34}\); M13 gives the upper bound by all three
pairings. Subtracting the internal pairing proves both bounds
in DS5, including repeated labels. Zero couplings follow by the
same nonnegative finite expansion or continuity. The remaining
SP use of DS is exactly the finite downward interpolation using
this inequality and WM's explicit source bound.

The author disclosed its post-freeze WM reading while I was tracing
DS8 to WM5; its message supplied the exact locator and its own
reading history. I then personally read the complete operative
proof. That communication is disclosed rather than labeled an
independent discovery of the locator. MD and the author's brief
post-freeze literature search are unused background, not new SP
premises; I did not turn those search records into adopted results.

For classical context I independently opened the author-hosted
[Duminil-Copin proceedings PDF](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf),
associated with [arXiv:1607.06933](https://arxiv.org/abs/1607.06933).
The actual PDF text reads covered extracted LF0–598 continuously
over successive opens, including the finite model, current and HT
expansions and complete backbone passage on printed pp.8–9;
LF844–975 included the four-point definition and formula (24) on
pp.14–15. A find display also exposed other fragments and was
partly truncated. Neither the whole paper nor those fragments'
proofs are claimed read. These passages support the classical
backbone/current attribution only; no high-dimensional, planar,
infrared or critical-completion theorem is imported from them.
The HC primary input remains precisely the one already fully
checked in my prior HC review. Its established original critical
NN scope has not been enlarged.

## 2. SP1–SP4: the finite first-pair experiment

**Pass.** The source set in this part has \(2n\) distinct vertices;
it is not a repeated-label list prematurely interpreted as a
positive source law. All vertices are retained after deletion,
so residual isolated sources have correlation zero rather than
being removed from the observable.

I checked the stopping-rule invariant directly. Before pairing
the active trail endpoint with another original source, the
boundary of the queried odd subgraph is the initial root
symmetric-differenced with that endpoint. Consequently the
unqueried boundary contains the active endpoint whenever a
further step is required. Its unqueried odd degree is odd, so
some next odd incident edge must exist. Zero queries preserve
this invariant and all queries consume distinct edges. Finiteness
of the graph then forces the first pair to terminate. Vertex
revisits, including a return to the initial root before pairing,
do not invalidate the boundary invariant.

The event of a particular first-pair history is exactly its
recorded parity cylinder. Once the recorded bits are fixed,
induction determines every next query and the stopping decision;
there is no condition on an unqueried edge. Its odd queried set
has boundary \(\{x_1,x_j\}\), so removing it from \(B\) leaves
\(R_j\). Factoring the HT weight proves SP2 with numerator
\(t^{L_h}Z_{R_j}(E\setminus K_h)\). A zero bit has weight one
and deletes its edge from that partition function. It does not
create a Bernoulli factor \(1-t\).

For the separate pair experiment the same factorization gives
SP3, with a vacuum residual numerator. This does not replace
the residual source \(R_j\) in the original \(B\)-experiment
by the empty set. The pair experiment is a different measure
whose weights are used in an exact change of normalization.

The event \(A_j(B)\) means that its odd trail visits no residual
source. Querying an incident edge with zero parity does not
count as a visit to the other endpoint. On that event, the
pair history is exactly a possible first-pair history for \(B\),
and every \(B\) first-pair history ending at \(x_j\) appears in
this way. The statement identifies histories and deterministic
rules, not equality of their two probability laws.

For each such history the three factors on the right of SP4
cancel as follows:
\[
 G(x_1,x_j)\,\pi_{x_1\to x_j}(h)\,G^{K_h}_{R_j}
 =\frac{t^{L_h}Z_{R_j}(E\setminus K_h)}{Z_\varnothing(E)}
 =G_B\,P^B(H_{\rm first}=h).
\]
An infeasible residual source gives zero on both sides. Distinct
terminal first-pair cylinders partition the original finite law,
which proves SP4 without omitted mass. The \(n=1\) case has an
empty avoidance condition and reduces to normalization of the
pair law. No expected length or self-avoiding vertex assumption
enters.

## 3. SP5–SP6: the original critical free limit

**Pass with exactly the fixed-source order stated.** For finite
\(K\), the density in SP5 is a bounded positive local function
divided by a strictly positive expectation. Passing finite free
boxes through this density identifies the actual free state with
those bonds at zero coupling. Thus it is a genuine finite
deletion, even if the selected \(K\) will later depend on a
separately drawn history.

The relation between spin and HT partition functions contributes
one \(\cosh\beta_c\) for every deleted edge. Therefore the pair
mass contains \((\cosh\beta_c)^{N_h}\), not
\((\cosh\beta_c)^{L_h}\). The explicit formula in §2 retains
the original \(G(x,y)\) denominator. A fixed finite path gives
the positive \(t^{|S_{xy}|}\) lower bound, by the existing HT
toggle argument or by pair monotonicity against the path graph.
No bound uniform in a growing endpoint separation is asserted.

HC applies to every fixed rooted pair and fixed neighbor order.
Its proof covers zero queries and has no M0 premise. I checked
that the current HC1/HC16–19 scopes are precisely these, and that
the current mathematical body is the already reviewed v3. The
empty-source rule also agrees with SP's diagonal convention:
there is no active root, no visited vertex and no query.

For fixed \(N\), there are finitely many terminal histories of at
most \(N\) queries; their involved edges lie in a finite region
around the fixed sources. In all sufficiently large boxes the
local query rule on those histories is unchanged. Every cylinder
weight and residual correlation has its finite-density free
limit. The omitted sum is nonnegative, and its factors satisfy
\(0\le G^{K_h}_{R_j}\le1\), giving exactly SP6.

Completion within \(N\) queries is a finite union of those
cylinders. Its probability therefore converges to the limiting
pair completion probability. Only after the free-box limit is
taken does HC let \(N\) increase, annihilating the finite sum of
pair tails. This proves the infinite version of SP4. It does not
pass a complete path event through bare weak convergence.

Later source summation is at fixed mesh over already constructed
pair laws. There is no exchange of the fixed-endpoint HC limit
with a moving-source mesh limit and no assumed finite mean query
count. This is the correct use of the older qualitative theorem.

## 4. SP7–SP9 and both finite NN examples

**Pass.** Subtract the \(n=2\) recursion from the three original
Wick pairings. For one \(j\), the resulting bracket is
\[
 G_{kl}-E_\pi[1_{A_j}G^{K_H}_{kl}]
 =G_{kl}\pi(A_j^c)
   +E_\pi[1_{A_j}(G_{kl}-G^{K_H}_{kl})].
\]
Both terms are nonnegative by pair monotonicity in the actual
deleted graph. This proves SP8 and the required four-distinct
sign, rather than presupposing that sign from a limiting field.

Removing the avoidance restriction from the deletion term adds
\(E_\pi[1_{A_j^c}(G_{kl}-G^{K_H}_{kl})]\) to that term.
Subtracting this quantity from the original hit term leaves
exactly \(E_\pi[1_{A_j^c}G^{K_H}_{kl}]\). This proves SP9,
including its sign and upper bound. The residual uses the
deleted correlation; replacing it by the original correlation
would be an upper bound only.

I recomputed the three-arm star from its unique tree parity.
The four-source configuration has all three arms odd and
correlation \(t^3\). The pair from \(u\) to the center stops
after its first arm and contributes \(t^3\). The pair from
\(u\) to \(v\) passes through the center source before its target
and would contribute another \(t^3\) if avoidance were dropped.
The pair to \(w\) first queries \(ov=0\), so its actual deleted
residual \(o,v\) correlation is zero. Thus the proposed shortcut
indeed gives \(2t^3\) instead of \(t^3\).

For the four-arm star, the source leaves are distinct and the
center is not a source. Each pair trail visits only its initial
leaf, the center and its target, so all avoidance indicators
equal one. The earliest target in the center order leaves the
other two arms unqueried and contributes \(t^4\). Every later
target has queried an earlier target arm as zero, disconnecting
a residual source. Those contributions are zero. Keeping only
odd deletions instead would leave all three residual pairs
connected and produce \(3t^4\). Hence the actual \(2t^4\) Wick
deficit here is entirely a zero-query deletion loss.

These are finite connected NN graphs embedded in the stated
lattice, with positive couplings. Assigning their common
coupling the number \(\beta_c(\mathbb Z^3)\) is legitimate.
Neither example is a claimed infinite critical configuration
with positive macroscopic frequency. No numerical enumeration
was needed for these exact checks.

## 5. SP10–SP11: every collision pattern

**Pass.** If labels \(i,j\) coincide at \(z\), the Wick product
pairing them is \(G(z,z)G(x_k,x_l)=G(x_k,x_l)\), exactly the
four-spin expectation after \(\sigma_z^2=1\). The two remaining
Wick products each equal \(G(z,x_k)G(z,x_l)\). This proves SP10
without restricting the other labels.

In the corresponding term of \(L_4\), either the history endpoints
are the coincident pair containing label 1, so its history is
empty, or the residual pair is diagonal, so both correlations
are one. That deletion term vanishes. Each of the other two
terms lies between zero and its Wick product, proving SP11.
This covers a single pair, two pairs, a triple and the all-equal
tuple. In the last case \(D_4=2\) and all histories are empty,
so \(L_4=0\), consistently.

The proof does not apply the distinct-source avoidance event to
a repeated-label list. Physical labels remain in the Wick sums;
only the spin/current source sets are reduced by parity. This
separate argument is necessary for the unrestricted source sums
and correctly supplies their pointwise nonnegative remainder.

## 6. SP12–SP15: exact original-mesh constants and positive laws

**Pass under M0.** The normalization is the real original
\(b_a\ne0\); its sign causes no difficulty because every measure
weight has \(b_a^2\) and every four-source sum has \(b_a^4\).
The mesh set remains the arbitrary original
\(\mathcal A\subset(0,1/4]\). M0 is an assumption, not a result
of the new exploration.

M6–9 uses exact integer translates of a unit source box and the
nonnegative two-point function to prove
\(\|\Phi_a(g_i)\|_2\le\sqrt{\mathfrak M}W_i\).
Cauchy–Schwarz then gives
\(C_{a,ij}\le\mathfrak M W_iW_j\). Downward pair monotonicity
gives \(0\le C^K_{a,ij}\le C_{a,ij}\) for these nonnegative
weights. Smoothness is not used in this argument: finite
\(\mathcal W\) is sufficient.

I separately checked the sharper one-leg constant behind DS8.
Put \(n=\lfloor1/a\rfloor\) and \(I=[-n,n]^3\cap\mathbb Z^3\).
M0 bounds the second moment of the box spin sum. Exact lattice
translation and Cauchy–Schwarz bound its covariance with every
integer translate by the same \(\mathfrak M\). Each displacement
in a radius-\(n\) cube occurs at least
\((n+1)^3\ge a^{-3}\) times. Positivity therefore gives
\[
 \sum_{\|u-w\|_\infty\le n}G(u)
 \le \mathfrak M\,a^3/b_a^2
 \quad\text{for every integer }w.
\]
The lattice points in each physical unit cube lie in one such
displacement cube: the needed radius is at most
\(1/(2a)+1/2\le\lfloor1/a\rfloor\).
Summing its local envelope weights gives precisely
\(h_i(u)\le\mathfrak M q_a W_i\), without an extra constant,
without smoothness of \(g_i\), and without adding any rescaled
mesh to M0.

The number of \(a\mathbb Z^3\) sites in a unit half-open cube is
at most \((1+a^{-1})^3\le8a^{-3}\). Multiplication by \(|b_a|\)
gives the last bound \(8q_a^{-1}W_i\) in SP13. Products
\(g_i g_j\) also have finite \(\mathcal W\), since their local
supremum sum is bounded by \(W_iW_j\).

Each pair history law in SP14 is proper by HC. Hence its
nonnegative endpoint/current mixture has total mass exactly
\[
 b_a^2\sum_{x,y}g_i(ax)g_j(ay)G(x,y)=C_{a,ij}.
\]
The diagonal pair retains its physical weight and its empty
history. A zero mass contributes zero without dividing by it.
No source denominator was discarded; it is included in the
pair law and precisely canceled where SP4 requires it.

At a fixed mesh, all the source sums are absolutely convergent,
even though their elementary configurationwise upper bounds
need not be uniform as the mesh shrinks. Tonelli for positive
terms and the finite fourth-power coefficient bound justify
SP15 and subsequent rearrangements. The law in SP14 is a
positive parity experiment. The fresh covariance in SP15
comes from the partition-function identity, not from a claim
that a signed source insertion is a positive spin posterior.

## 7. SP16–SP17: actual visited vertices and three attachments

**Pass.** I recovered HS10 using the complete finite switching
argument in M11/HS9. Lift the sourced parity configuration to
its sourced integer current and add an independent vacuum
current. A visited vertex of the rooted odd trail is connected
to its root in the first current, hence in their union. Switching
the root-to-vertex path gives
\[
 G(x,y)P^{\{x,y\},\varnothing}(x\leftrightarrow z)
 =G(x,z)G(z,y).
\]
Containment yields the claimed inequality for the original
trail. It is independent of the chosen deterministic neighbor
order and permits vertex revisits. It is not a statement about
the other endpoint of a zero query, and SP does not use it for
that purpose.

For the infinite free law, the event of visiting \(z\) and
completing within \(N\) queries is a finite union of cylinders.
Its finite-box bound passes first; increasing \(N\) then
recovers the complete visit event by HC. Thus neither an
infinite-current connectivity limit nor a finite mean length
has entered. With coincident pair endpoints, the empty-history
left side is zero, so the extension used in unrestricted sums
is also valid.

For fixed \(j\) and forbidden label \(k\), set \(x_k=z\). Applying
HS10 turns the three remaining independent source sums into
\[
 b_a^4\sum_z g_k(az)
 \prod_{i\in\{1,j,l\}}\left(\sum_xg_i(ax)G(z,x)\right)
 =|b_a|\sum_zg_k(az)h_1(z)h_j(z)h_l(z).
\]
This independently checks the leftover single power of
\(|b_a|\). Three one-leg bounds cost
\(\mathfrak M^3q_a^3 W_1W_jW_l\), and the remaining weighted
site sum costs \(8q_a^{-1}W_k\). The result is exactly
\(8\mathfrak M^3q_a^2\prod_iW_i\).

For each of the three \(j\)'s, avoidance can fail by either of
the two remaining physical labels being visited. The union
bound thus gives six terms and the coefficient \(48\) in SP17.
Overlap is harmless because the estimate is an upper bound.
Enlarging the distinct-quadruple sum to all tuples is legitimate
by nonnegativity, including its diagonal zero-history cases.
No count of queried edges or optional stopping estimate is used.

This is the exact collaborative calculation credited to root
in SP16–17. My reconstruction is its nonauthor verification,
not a claim that I discovered it or that root supplies a second
independent vote.

## 8. SP18–SP21: collisions, signed tests and the common variance loss

**Pass.** On one collision \(x_i=x_j=z\), SP10 and the other
two source sums give exactly
\[
 2b_a^2\sum_zg_i(az)g_j(az)h_k(z)h_l(z).
\]
The two attachments and the site count bound this by
\[
 16\mathfrak M^2 b_a^2q_a^2a^{-3}
       \mathcal W(g_i g_j)W_kW_l
 =16\mathfrak M^2a^3
       \mathcal W(g_i g_j)W_kW_l.
\]
There are six collision events. Their union is bounded by their
sum; double or higher collisions are not asserted to be
disjoint. The cancellation \(b_a^2q_a^2=a^6\) verifies the
normalization-independent \(a^3\) error in SP18.

The smeared negative fourth cumulant is the full source sum
of \(D_4\). The same source sum of \(L_4\) is exactly SP15.
On distinct tuples their difference is the SP9 residual; on
collisions it is bounded by SP11. Combining SP17 and SP18
therefore gives both sides of SP19 with the displayed constants.
No source cutoff or repeated-label contribution has been lost.

For signed real Schwartz functions, expand the same coefficient
sum and take its absolute value only after applying the
pointwise nonnegative remainder bound. This gives the first
SP20 inequality with \(g_i=|f_i|\). The kernel defining the
deletion loss is itself nonnegative, so the same triangle
inequality gives \(|\mathcal L_a(\mathbf f)|
\le\mathcal L_a(\mathbf g)\). The signed expression is
multilinear but is not a positive probability law. The updated
opening summary now explicitly reserves its positive-average
wording for nonnegative source weights.

For the common nonnegative \(g\), the three pair measures and
three residual covariances agree after relabeling the source
slots. Their common mass is \(C_a\), which supplies the factor
\(3C_a\) in SP21. The six identical collision bounds give
\(96\mathfrak M^2a^3\mathcal W(g^2)\mathcal W(g)^2\).
This verifies the exact unnormalized variance-loss identity
and its nonnegative error.

If \(C_a=0\), nonnegative covariance and diagonal contributions
force every sampled coefficient \(g(ax)\) to vanish; the field,
pair measure and actual deficit are zero. The zero convention
is therefore consistent. No uniform positive lower bound on
\(C_a\) is required for the unnormalized identity. Conversely,
the text does not divide its error by \(C_a^2\) and claim
vanishing of a dimensionless deficit without such a bound.

## 9. SP22–SP24: bounded dose, not a mean-length assumption

**Pass.** At a fixed finite queried set \(K_h\), interpolate its
actual couplings from \(\beta_c\) to zero. Every intermediate
state is a finite nonnegative perturbation dominated in
two-point correlations by the original state. The covariance
derivative bound from M11/M13 gives two terms for each edge.
After smearing, each is a product of two one-leg bounds, at
most \(\mathfrak M^2q_a^2W_kW_l\). Integration costs the
actual dose \(\beta_c N_h\), proving the second entry of the
minimum in SP22. The first entry follows from nonnegativity
of the deleted covariance.

This argument concerns the genuine free state on the given
deleted graph. Its pointwise bound can be integrated against
any of the actual measures SP14 without identifying a spin
posterior. This proves SP23 and keeps the cap by \(C_{a,kl}\).
It remains meaningful if the source-pair mean of \(N_H\) is
infinite.

For clarity, put \(Y_a=q_a^2N_H\) under the relevant normalized
pair law and \(K_{kl}=2\beta_c\mathfrak M^2W_kW_l\).
For every fixed \(\eta>0\),
\[
 E\min\{C_{a,kl},K_{kl}Y_a\}
 \le K_{kl}\eta
    +\mathfrak M W_kW_l\,P(Y_a>\eta).
\]
The multiplying source-pair masses are uniformly bounded by
SP13. If SP24 holds on the positive-mass meshes, first taking
the mesh limit and then \(\eta\downarrow0\) makes the deletion
loss vanish. Zero-mass meshes contribute zero and need no
arbitrary normalized law.

The additional \(q_a\to0\), together with \(a\to0\), removes
the SP19 error. For real signed tests, apply the hypotheses to
the corresponding nonnegative envelope pair laws and then use
SP20. This gives exactly the stated mixed fourth-cumulant
conclusion. It is not convergence of second moments, convergence
of every higher cumulant, or a full Gaussian-field law.

## 10. SP25–SP26: quantitative converse and target power

**Pass.** In the common-test case the preceding split gives
\[
 \delta_a(g)
 \le R_a+3C_aK_g\eta
       +3C_a^2\nu_a(q_a^2N_H>\eta),
\]
which is SP25. No random density or source normalization was
replaced in deriving it.

If \(\delta_a(g)\ge\delta_0>0\) along the stated sequence,
then \(C_a>0\), and the fixed bounds \(C_0,K_g\) are positive.
Because \(a,q_a\to0\), eventually \(R_a\le\delta_0/4\).
With
\(\eta=\delta_0/(12C_0K_g)\), the middle term is at most
\(\delta_0/4\), since \(C_a\le C_0\). Rearranging gives
\[
 3C_a^2\nu_a(q_a^2N_H>\eta)\ge\delta_0/2,
 \qquad
 \nu_a(q_a^2N_H>\eta)
 \ge\frac{\delta_0}{6C_a^2}
 \ge\frac{\delta_0}{6C_0^2}.
\]
The strict event and both constants agree with SP26. This is a
positive probability under the actual normalized moving-source
pair law, not a pointwise statement about each fixed endpoint
pair or a mean-query lower bound.

For \(b_a=ca^{3-\Delta}\) with \(c\ne0\),
\(q_a^{-2}=c^2a^{-2\Delta}\) and
\[
 q_a^2N_H=c^{-2}a^{2\Delta-1}(aN_H).
\]
For \(\Delta>1/2\), tightness of \(aN_H\) under the relevant
pair laws therefore implies SP24 in probability. It cannot
be inserted as an unproved path-length heuristic while also
seeking a positive limiting common-test fourth deficit.
The count is all queries, including zero parities and repeated
vertex visits; it is not merely endpoint separation or the
length of a chosen simple path.

The converse is correctly restricted to non-Gaussianity
witnessed by a persistent fourth-cumulant deficit for the
specified nonnegative test. It does not classify all possible
non-Gaussian laws with vanishing fourth cumulants.

## 11. Complete coverage and retained limits

| Covered labels/body | Review location | Result |
|---|---|---|
| SP1–SP4, root choice, cylinders, all normalizers | §2 | Pass |
| SP5–SP6, original critical free limit and history truncation | §3 | Pass |
| SP7–SP9 and both unnumbered NN examples | §4 | Pass |
| SP10–SP11, all repeated-label configurations | §5 | Pass |
| SP12–SP15, M0, actual source measures and finite sums | §6 | Pass |
| SP16–SP17, HS10 and six integrated hits | §7 | Pass |
| SP18–SP21, collisions, signed envelopes and variance identity | §8 | Pass |
| SP22–SP24, bounded minimum and moving-source convergence | §9 | Pass |
| SP25–SP26 and the pure-power/tightness discussion | §10 | Pass |
| Full §§0/7/8, handoff, contributions, sources and limitations | §§0/1/12 and this section | Pass |

The finite identities require the specified positive-coupling
finite NN model and rooted deterministic rule. The infinite
identities use its actual critical free state and the proven
fixed-source HC completion. The analytic field estimates add
M0 on the original mesh set. The four-point disappearance
conclusion further adds \(q_a\to0\) and SP24; the quantitative
opposite conclusion adds a positive fourth deficit. These
premises are not silently identified with one another.

Every limit in the actual construction keeps its stated order:
fixed finite sources and finite history cutoff, free-box limit,
history cutoff removal using HC, absolutely summable source
mixture at a fixed mesh, then the explicitly hypothesized mesh
limit. No uniform source denominator, finite expected lifetime,
macroscopic root-size estimate or continuation of an invalid
conditional law was assumed.

The source-summed early-hit error is now controlled conditionally
on M0 and \(q_a\to0\), while the actual deleted-state covariance
loss remains the four-point quantity to estimate. This is a
specific gain in the original model. It supplies neither a
positive value of that loss nor a reason that it must vanish.
The exact field limit, its nonzero normalization and exponent,
all required Schwartz moments, scalar OS including clustering,
smooth separated kernels and full Möbius/SCT covariance remain
open. SP also leaves the actual raw stress record and its
normalization intact; it adds no volume factor to alter that
problem.

## 12. Resolved changes, execution and final disposition

I requested one opening-summary qualification: its positive
average statement must explicitly concern nonnegative physical
source weights, matching SP19; arbitrary signed tests instead
use SP20. The author inserted that qualification in v2.
This clarified the summary's scope and did not change any
formal theorem or proof.

Before receiving my complete mathematical findings, the author
had separately reported two multi-column displays using split
where aligned was intended, and later its additional read of
WM1–170 behind DS8. Those are author-reported post-freeze
checks, not my independent discoveries. V2 changes the two
display environments and records that WM reading. The complete
diff has exactly these three groups of changes: summary scope,
display alignment and the WM source-table row. It has no
additional formula, coefficient, proof or limit-order edit.

The original v1 remains preserved. I read the complete revised
v2 and final handoff after the edits, not merely their change
summary. All requests are resolved. Root's SP9 and SP16–SP17
collaboration, its separate collision check after the author's
own calculation, and the author's derivation roles remain
explicit. Neither author's checks nor root's integration
readback is counted as a nonauthor review.

No mathematical program, numerical enumeration, simulation,
received helper or old checker was run. Analytical checks
above reconstruct the proof. Local commands read exact
sources and performed byte/hash/diff comparisons; Python was
used through uv only for that bookkeeping. The web reads
were the specified primary-context accesses. Only this
reviewer's owned review file was written. No old manuscript,
other-unit file, shared instruction, navigation, commit or
Forum message was changed.

**Final disposition: accept the exact v2 SP manuscript in its
stated scope. One complete nonauthor SP review; zero new
ancestor votes; zero unresolved mathematical or textual
requests.** Author readback of this complete review remains
the next provenance action and will not create another vote.
