# Complete independent review of the B22 prefix-entropy geometry manuscript

Unit **Ising 3.3.8**. Date: **2026-10-12 UTC**.
Reviewer: **/root/b18_report**, a nonauthor of B22.

**Verdict: PASS for the complete corrected manuscript, PG1–PG34 and all
proof, source, limit, and scope statements, under its stated hypotheses.**
The first freeze contained one mandatory textual correction. That correction
has been made, disclosed, and independently checked as described below.
There is no outstanding mathematical or textual revision required by this
review. This is a complete B22 review, not a vote inferred from a few formulas.

The conclusions are three payable entropy bounds and an actual-history finite
obstruction to a universal sublinear entropy bound. They do not establish
small entropy for the original critical Gaussian experiment, a positive
macroscopic response, or the original non-Gaussian conformal scaling limit.
That original problem remains **OPEN**.

## 1. Object, independence, and completed reading

The object is the complete [B22 main manuscript](../work/prefix-entropy-geometry-batch-22.md).
The final identity accepted by this review is:

| Field | Corrected mathematical manuscript |
|---|---|
| LF | 826 |
| Bytes | 40,853 |
| SHA256 | 35abddb6c6f028f0f4fe8c7f12358c858a0ed286ecc59486fb82508f82790fa0 |
| Git blob | 221207ff8aeb52f5889da720c74f64e997e671a0 |
| CR bytes | 0 |
| Unexpected C0 control bytes other than tab/LF | 0 |

I read the initial 826-LF manuscript continuously in ranges 1–275,
276–550, and 551–826. After the textual correction I again read the entire
corrected manuscript continuously in ranges 1–285, 286–560, and 561–826.
All final displays were complete. The review covers Section 0 through
Section 8 and **PG1–PG34**; the initial task's shorthand ending at PG33
does not omit the EP interface PG34 from this review.

The two authors are /root/remote_intake and /root/linear_response.
The former developed the contact coupling, partition identity, cactus
construction, and integration; the latter supplied the mixed-pin route
before drafting, which the former checked and wrote into Section 6.
Neither author's checking is counted as an independent vote here.
Root supplied the research question, scope requirements, and coordination.
I wrote earlier reports and source ledgers for PB/SL/EP, but supplied no
B22 mathematical construction, formula, or proof before this review.

I also read the complete [formation record](formation-prefix-entropy-geometry-batch-22.md),
including the initial 124-LF version, the 143-LF coauthor-readback version,
and the final correction snapshot:
181 LF / 10,280 bytes,
SHA256 50b524631370874a417b2a67d105ec70b9ffd4e7f301cb08ecaa23afe7091fdf,
blob 2452823ec95e05e011ded8e909156d6c2143eb19.
Its historical statements and later additions are compatible: both authors
read the initial manuscript; /root/remote_intake separately completed the
corrected-manuscript readback disclosed in Section 8.
This review does not backdate that correction or claim a new complete
corrected-manuscript read by the other author that this snapshot does not record.
Acceptance of this independent review by the authors is a subsequent event,
not asserted in this frozen review.

## 2. One required textual correction, now resolved

The historical initial manuscript was 826 LF / 40,852 bytes,
SHA256 b2d0ae17cee73e50c09b5a9fe95d3310c2d309341c3cae5eddec22564c197721,
blob 2b09bbd10adcdbb97ecdcb5efcb2578360474f73.
At zero-based byte offset 12,421, on LF line 274, the iid subscript
in the definition of \(Z_K^0\) contained an actual CR followed by m.
The intended TeX command was the literal backslash-r-m command.
The control byte was found by /root/linear_response during later document
metadata work and reported through root; I do not claim to have discovered it.
Earlier visual readbacks, including mine, had not identified that byte.

It was a mandatory text repair because the exact frozen source did not
contain the intended TeX token. I did not issue a clean final PASS against
that old identity. The author performed the disclosed single replacement:

| Item | Old segment | New segment |
|---|---|---|
| Decimal bytes | 13, 109, 32, 105, 105, 100 | 92, 114, 109, 32, 105, 105, 100 |
| Unchanged prefix length | 12,421 bytes | 12,421 bytes |
| Unchanged suffix length | 28,425 bytes | 28,425 bytes |

No separately saved old file was available when I made the byte check.
I therefore reversed precisely this replacement in memory from the final
file and recomputed the complete old SHA256 and Git blob. Both reproduced
the historical identities above exactly. This is an explicit reconstruction
check, not a claim to possess an independently preserved old copy.
It verifies the complete one-segment difference and the unchanged mathematical
text. The final file has the intended iid-fair definition, one additional
byte, the same LF count, and no CR. My complete final readback then checked
that corrected source as the actual object of this review.

## 3. Sources actually read and the dependency gate

The following own-unit main texts and existing reviews were read completely.
PB, SL, EP, the handoff, and the finite counterexample review had already
been read during my report work; PT main and its review were newly read
in full for this B22 audit. Identities were rechecked against actual bytes.
Reading these sources and their reviews does not create additional
independent votes for their underlying results.

| Source | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| [PT main](../work/prefix-variance-localization-batch-16.md) | 512 / 23,260 | a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621 | ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072 |
| [PT existing review](review-prefix-variance-localization-batch-16.md) | 380 / 18,486 | 07a21139a824291c7b8d38bf38dfbe4c8adeb40bbbb8228f2645cfad15587f0c | 57cc7c34f1e96e3abbd315398d183d1a215fc2f5 |
| [PB main](../work/pinned-prefix-budget-batch-18.md) | 746 / 32,492 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 |
| [PB existing review](review-pinned-prefix-budget-batch-18.md) | 477 / 24,453 | a6ef50bf2d47cbd108d242024f3897509118a49fbc5a10943516fd294bf53766 | d76bb404546af5ab469fad98cb97e3ca756232e1 |
| [SL main](../work/spin-lifted-prefix-budget-batch-19.md) | 707 / 31,296 | 643f1323f8c5e0401879d0a300feea87eab5b1696d88c7b679536c5a1b199e7a | af513d9412833c5f0cb9fdd2cd2314482fc7936e |
| [SL existing review](review-spin-lifted-prefix-budget-batch-19.md) | 532 / 27,623 | 15ada325ceed10d7fdd3318e8d7acb7f5b47ac8f832ed0d12769c6cf37fd423a | a1f1e7853423b9c80fdbb5167d80a93bb214ef2d |
| [EP main](../work/entropy-paid-early-response-batch-20.md) | 519 / 23,504 | af0c39901bc15684b2a4c3fb1aac3f6cd8f3e720efa0a6d97a09fd96b8404428 | 934932fc5455aa6f951dc22812f95426f55f35b1 |
| [EP existing review](review-entropy-paid-early-response-batch-20.md) | 300 / 15,429 | f8b63960e0c7b9c032771a1e1a16f3b0b76f7030fd7942844423a0300f0a38f6 | c1e1952b0e11291263a689d88ff8cc2790089bc2 |
| [PB/SL handoff](author-handoff-batches-18-19.md) | 235 / 9,832 | c2bbd652c642d1f166aef96093bb7d3a06789c330be289072238abd68ccc91c1 | e37ae53d6bfb667373d8f39bb0eab4027e4d5fb7 |
| [Finite posterior-clue review](review-posterior-clue-counterexample-batch-19.md) | 131 / 5,530 | 5c567a57600cc53ef1ca79c391fa0d3b133d70bbb6a090f6ca8826f298e96a1b | 5e60a9bb7aff217f6a67c0f2858b906ccecc017a |

For the actual algorithm and original critical terminal law, I additionally
read **all four** following Ising 3.3.10 files through the GitHub plugin
at immutable commit f448e5b75fcc51c72009b23e40c09a26c3532a05.
Full returned texts were saved only as scratch reading copies; their
computed Git blobs matched the plugin's returned identities.

| Source in Ising 3.3.10 | Complete LF / bytes | SHA256 | Returned and recomputed Git blob |
|---|---:|---|---|
| [EX main](https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-exterior-response.md) | 670 / 27,957 | b9d2848bf3843dbf59b0d2733c5fd03ec7644e083fe18a92b5f9abbc439f87fb | 47926f3cab0b801b346a5d53af03e1f469566a99 |
| [EX existing review](https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-exterior-response-review.md) | 276 / 12,519 | 0e62bf9e4308c8d6889c72bc520dfaba8074d73694b31c78a3912195f763a33b | 869f063e0776dd3d2f98564595e0a074a68bf30f |
| [MH main](https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md) | 914 / 39,049 | 9cfd7015ea8631f0ff6c7232e0bfb1664b5821ce2f7641fd27d6bc7f39a94df7 | b6c3f672efa74661a22e5d0118b1b03fe135aea2 |
| [MH existing review](https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss-review.md) | 709 / 29,918 | 84365f582abea49537cf8af343f127c3e135272075bc95da6f322a6e8e8def4d | 50d392284cd4d9df9b257c3a17f9844662a659a0 |

The existing EX review identifies a 664-LF / 27,590-byte mathematical
freeze; the existing MH review identifies an 876-LF / 36,990-byte one.
The current main files include later status/provenance text as they state.
I read their complete current contents and complete existing reviews;
I did not fetch and byte-diff those older mathematical freezes.
No new independent vote for all of EX or MH is claimed.

This reading is wider than the B22 authors' disclosed direct EX 1–300,
MH 1–184 and 810–914, and PT 150–275 reading. Their limited reading
remains recorded as limited; my later full reading is not assigned to them.
EX supplies the cylinder law, zero-query convention, and finite completion.
It does not by itself prove infinite critical completion.
PT and MH, with their existing full reviews, supply the adopted fixed-mesh
free-state and proper finite-terminal-history gate. Their critical input
is zero critical magnetization through the documented HC argument, without
a decay rate. I have not newly read the complete HC file or the complete
external critical-magnetization paper for this review.

The primary DSS check used Ding, Song, and Sun,
[A new correlation inequality for Ising models with external fields](https://arxiv.org/pdf/2107.09243),
arXiv:2107.09243v3, header dated 28 March 2022.
I read its model/boundary interpretation, Theorem 1.1, Corollary 1.3,
Remark 1.4, and both Section 3 deductions of Corollary 1.3.
The adopted statement bounds a finite ferromagnet's covariance under
arbitrary signed fields by its zero-field two-point function.
Pins can be removed and represented by signed neighbor fields.
Theorem 1.1 yields the covariance bound by differentiation or by
conditioning on one spin. Signed-field-ray monotonicity is not supplied.
This was a text extraction read, not displayed PDF-page inspection,
and not a complete reread of the paper's induction. No high-temperature
decay corollary is applied at the critical point.

No P64, later history-amplitude candidate, report-only navigation, or
unreviewed later batch is a premise of the B22 proof. Unit names confer
no priority: the adopted content is judged by hypotheses, proof, and sources.

## 4. PG1–PG5: exact laws and the contact-supported coupling

**PASS.** The lower law is free FK after deleting K, on all retained
vertices. The upper law is the outside marginal of a fresh original FK
sample. Fixing the seed and the same predictable distinct-edge rule makes
query labels deterministic functions of the preceding record; they add
no likelihood factor. Deterministic padding covers exhaustion of a finite
graph. Positive finite couplings give compatible positive-probability
prefixes in both laws, with \(t_e\le r_j\le s_j\le p_e\).
An edge already a loop in the common open-prefix quotient has equal
conditional probabilities \(p_e\), so its KL term vanishes.

The construction in Section 2 proves the required stronger coupling,
including its marginals. Conditional lower and upper FK boundary
partitions remain ordered after each paired revelation: a lower-open
edge is upper-open, and an upper-closed edge is lower-closed.
An upper-open/lower-closed discrepancy adds only an upper contraction.
All initial boundary identifications are in the marked set.

Growing that set along upper-open edges and revealing every incident
edge leaves all edges to the complement closed under both laws.
The unqueried complement therefore has identical free conditional law.
All discrepancies lie inside upper open clusters meeting the initial marks.
The argument does not require the lower and upper clusters to coincide
or presume independence of their partial records.

The adaptive-marginal issue is handled by the manuscript's explicit
backward induction. At a fixed pair of partial records, couple the chosen
edge's correct two conditional Bernoulli laws and recursively couple the
remaining conditional measures. For a fixed value of one bit, every branch
of the other bit has the same required remaining marginal on that side.
Summing those branches preserves the correct marginal. This establishes
the construction even when the choice of next edge depends on the joint
exploration, rather than assuming an unjustified one-sided reveal process.

At an actual common outside prefix, closed edges are deleted and open
edges contracted. Given actual upper K-bits, open K-edges produce only
boundary identifications among their endpoints in this quotient.
The lower conditional law is the same free quotient law for every K-bit
value. Mixing the constructed couplings with the **actual conditional
upper K-bit distribution** thus restores both desired laws.
That distribution need not be independent of the outside prefix.

The contact support agrees with PG4 after restoring the common prefix.
A full open path from an outside edge to a K-edge reaches an endpoint
of its first K-edge using outside edges. Conversely such an outside
connection puts the queried edge in a full cluster containing that K-edge.
Original loops have constant spin interaction and are excluded from the marks;
marking an original nonloop that becomes a quotient loop only overcounts.
The open K-bits and completed clusters remain proof observables.
No additional information has been given to the actual observer.
These facts justify PG5 under the original, unenlarged FK filtration.

## 5. PG6–PG10: KL constants, stopping, and original averaging

**PASS.** The Bernoulli Jeffreys identity is used in the correct direction.
For \(p=2t/(1+t)\),
\[
 \frac{p(1-t)}{t(1-p)}=2.
\]
The odds ratio at \(t\le r\le s\le p\) is therefore at most two.
Discarding the nonnegative reverse KL gives
\(\operatorname{kl}(s\Vert r)\le(\log2)(s-r)\).
The chain rule and PG5's conditional probability then give exactly
\[
 H_{K,m}\le(\log2)E_\varphi N_{K,m}.
\]
No comparison of lower and upper posterior square norms is used.

For a common stopping time bounded by m, identical deterministic padding
turns the prefix chain into the sum over \(j<\tau\), proving PG8.
An unbounded stopping time is not covered merely by writing this formula.

The outer law is exactly
\(\nu(x,y,h)=w_xw_yG(x,y)\pi_{x\to y}(h)/V\), including ordered pairs,
the complete zero-query history K, and the diagonal empty history.
The seed and fresh ordinary original FK sample are independent of this
history. PG7 is a fixed-history, fixed-seed assertion before integration.
Since \(0\le N_{K,m}\le m\), PG10 requires no history-length moment.
Its contact average is a cost still to be estimated, not a paid
smallness conclusion or a newly conditioned history law.

## 6. PG11–PG17: the exact partition constant and endpoint rank

**PASS.** In the true lower FK coloring law, the fixed-K density is
\(D_K=E_\epsilon\prod_{e\in K}(1+t_e\epsilon_{C(u)}\epsilon_{C(v)})\).
Let A contain the distinct endpoints of K. For an outside partition
\(\Pi\) of A, independent vertex signs satisfy its equalities with
probability \(2^{-r}\), where \(r=|A|-|\Pi|\).
Conditioning those signs on the equalities gives independent fair
block signs. Weighting by the K-only Ising density therefore gives
\[
 D_K=Z_K^0\,2^r\mu_K^0(E_\Pi).
\]
The constant \(Z_K^0\) includes internal K cycles and cancels in the
normalized outside density. It is not incorrectly replaced by one.

Impose a spanning forest of the partition's equality constraints.
Conditioning on earlier equalities produces a zero-field ferromagnet
on the quotient, so each new equality has probability at least \(1/2\).
The positive high-temperature expansion supplies the needed nonnegative
two-point function, also with parallel edges. Loops are constants.
This proves \(2^{-r}\le\mu_K^0(E_\Pi)\le1\).

Consequently \(I_K=\log(D_K/Z_K^0)\) lies between zero and \(r\log2\).
The normalization term has the favorable sign:
\[
 D(P\Vert Q)=E_PI_K-\log E_Qe^{I_K}
             \le E_PI_K.
\]
Data processing to the actual prefix proves PG15 with the **original
upper** outside rank expectation. A deterministically discrete outside
partition makes \(D_K\) constant and P=Q even for cyclic K.
The statement does not claim that discreteness is necessary for P=Q.

Each outside cluster contributes its number of A-vertices minus one.
Ordering A therefore gives PG16's exact sum over nonfirst A-vertices
in their clusters. The following upper bound is a union bound, followed
by outside connectivity being contained in full original connectivity
and the free FK spin identity. It does not substitute a lower-law
two-point function. Taking the minimum with m in PG17 preserves a
bounded history integrand; dropping that minimum could require an
unproved moment. Empty K and single-vertex blocks cause no exception.

## 7. PG18–PG26: complete actual-history cactus obstruction

### 7.1. Fixed graph parameters and original source normalization

**PASS.** Each skeleton edge is replaced by a four-cycle, and different
blocks meet at one articulation vertex. An interior binary-tree vertex
belongs to at most three blocks, giving maximum degree six.
The same \(t=\sqrt{\sqrt2-1}\), hence the same finite J and incident
coupling bound \(6J\), works for every depth n.
The opposite-gate correlation equals \(T=2t^2/(1+t^4)=1/\sqrt2\).

At each new degree-two vertex, the two arc bits must agree. Their
exclusive-or on the skeleton has the source-pair boundary; on a tree
it is the unique skeleton path. Path blocks thus have patterns (1,0)
and (0,1), each with weight \(t^2\); off-path blocks have (0,0) and
(1,1), with weights 1 and \(t^4\).
This is a factorization of the actual source-parity law.
It yields PG20 and does not replace that law by a guessed path measure.

For ordered distinct leaf pairs whose lowest common ancestor has depth k,
the count is \(2^{2n-k-1}\), and the correlation is \(2^{-(n-k)}\).
Every k contributes \(2^{n-1}\) to V. The diagonal contributes \(2^n\).
Thus \(V=2^{n-1}(n+2)\), each k has probability \(1/(n+2)\),
and the diagonal has probability \(2/(n+2)\).
Rescaling the source by \(V^{-1/2}\) leaves \(\nu\) unchanged.
No source-pair probability or normalization denominator is omitted.

### 7.2. Every terminal parity history retains the needed outside edges

**PASS.** The chosen child-before-parent incident ordering is fixed
before the source pair or parity sample and is consistent across n.
The exploration queries actual incident bits, keeps every zero, moves
only along a fresh odd edge, toggles sources, and stops at y.
The finite residual-source parity invariant guarantees an available
odd continuation away from y and hence finite termination.

For a descending block toward y, the source-parity law gives exactly
one odd two-edge arc. The child subtree has no other route to x.
Its first entry consumes both odd arc edges; the zero arc cannot later
carry the odd trail back out. The child subtree was unvisited before
this entry. Both consumed edges are genuine members of K.

The protected edge f is at the child gate on the zero arc.
Its other endpoint has no odd incident edge and is not a source,
so it never becomes active and cannot query f.
If the child gate is y, exploration stops there immediately.
Otherwise the distinguished child block toward y has an available
odd incidence until departure along it. Because child incidences
precede parent incidences, the scan at that gate cannot reach f first.

Off-path full even cycles can produce excursions with many actual
queries and returns. They lie in different skeleton subtrees and
cannot remove the distinguished child's odd incidence without returning
to the gate. Finiteness and the parity invariant ensure continuation.
Once the trail departs down the distinguished child arc, the same
cut argument forbids a return to the gate. An earlier zero query at
the parent gate is allowed and remains in K; it does not query f.
This accounts for all histories, including off-path excursions,
without assuming vertex self-avoidance.

The pair and completed record identify the traversed odd arcs and hence
the descending list of f-edges. Selecting that list uses no unrevealed
bit and is allowed at the fixed-history outside experiment.

### 7.3. Exact block laws and nonvanishing original history mass

**PASS.** Attaching a block at one vertex merges exactly one component,
so \(k(\omega)=1+\sum_B(k_B(\omega|_B)-1)\). This identity remains
true when deletions disconnect a block because all vertices are retained.
The free FK weight factors by blocks under both the original upper
law and the genuinely K-deleted lower law at every fixed actual h.

The intact cycle's adjacent-spin correlation is
\((t+t^3)/(1+t^4)\), and Edwards–Sokal gives
\[
 s_4=\frac{t+t^4}{1+t^4},\qquad
 s_4-t=\frac{t^4(1-t)}{1+t^4}>0.
\]
After deleting the two odd-arc edges, the remaining block is a forest.
Its retained f-edge has the free Bernoulli(t) law; additional zero
deletions and other blocks do not change that conclusion.

For \(\ell=\min(m,d)\), the first \(\ell\) selected f-bits therefore
have laws \(\operatorname{Ber}(s_4)^{\otimes\ell}\) and
\(\operatorname{Ber}(t)^{\otimes\ell}\). Their labels are identical
deterministic functions of h in both experiments. Later padding or
further queries do not lower their entropy by data processing.
The exact positive constant \(\kappa=\operatorname{kl}(s_4\Vert t)\)
proves PG24 for **every** terminal h of the relevant pair.

Averaging all these histories retains total conditional mass one.
Using the exact LCA probabilities gives
\[
 \overline H_m\ge
 \frac{\kappa}{n+2}\sum_{d=1}^n\min(m,d)
 =\frac{\kappa m(2n-m+1)}{2(n+2)}
 \quad(1\le m\le n).
\]
For \(n\ge2m\), \((n-m+1)/(n+2)\ge1/2\), proving PG26.
The lower experiment keeps the **same original history marginal**;
it does not generate a new parity history on the deleted graph.

Taking n=2m supplies a genuine obstruction to a uniform o(m) entropy
claim from bounded degree, fixed finite coupling, and the original
source/history format alone. The family has exponential skeleton
growth and a leaf source. It is not the original critical lattice
or its full Gaussian source. Also a sufficient entropy criterion
for small response need not be necessary: linear entropy does not
disprove a linear early-response estimate.

## 8. PG27–PG33: mixed pins, interpolation, and the actual KL transcript

**PASS.** The potential uses the original upper zero-field G and actual
deleted couplings. Original loops may be omitted; retaining their
nonnegative potential contributions only overbounds.
For fixed mixed pins, differentiation with respect to K-couplings gives
PG28 including edges incident to pins. Their induced fields may have
both signs; the argument does not assume positive-field GHS.

Conditioning a ferromagnet with arbitrary fields on \(\sigma_z=\pm1\)
gives ordered conditional measures, hence a monotone coupling.
The pointwise product difference is bounded by the sum of the two
spin differences. Multiplication by
\(\operatorname{Var}(\sigma_z)/2\) is the exact binary covariance
identity, so PG29 has no missing factor of two.
It also covers z being an edge endpoint and pinned endpoints; a
pinned spin has zero difference and zero covariance.

The specified arbitrary-field comparison bounds these covariances
on the unpinned graph by its zero-field values. Zero-field ferromagnetic
monotonicity after adding vertices and restoring couplings bounds them
by the original G. Integrating over \(\lambda\in[0,1]\) proves PG30.
The difference of two spin means is also at most two.
In the lower model, the full conditional local field has modulus
at most b. Averaging over unpinned spins preserves
\(|a_-|\le\tanh b\), so \(1-a_-^2\ge s=\operatorname{sech}^2b\).

For Bernoulli probabilities \(p=(1+a_+)/2\), \(q=(1+a_-)/2\),
the chi-square bound is exactly
\[
 D(p\Vert q)\le\frac{(p-q)^2}{q(1-q)}
             =\frac{(a_+-a_-)^2}{1-a_-^2}.
\]
The lower denominator and upper-to-lower KL direction agree with
the prefix experiment. This proves the constant in PG31.

The enhanced observation argument is also in the correct law.
Both spin models use the same outside edge parameters and independent
uniforms. After fixing those uniforms and the seed, the FK rule is a
deterministic function of the previously exposed endpoint spins.
Every compatible enhanced record is exactly its displayed pin cylinder:
the earlier generated bits and query labels impose no additional
condition on unseen spins. This is true under both spin laws.

Each queried edge needs at most two fresh endpoint reveals, and each
vertex is exposed only once. One can pad the endpoint substeps to a
fixed length if necessary; padding is determined by the common record.
The two uniform laws coincide and contribute zero KL.
The chain rule then sums PG31 under the original upper spin/uniform
law, and forgetting added observations gives the original FK-prefix
KL by data processing. That proves PG32 without placing a lower
posterior square norm under a false upper optimal-prediction identity.

The bounded stopping extension uses the same common record and padding.
The source/history average PG33 retains all its displayed laws.
At most 2m summands, each bounded by four, give domination by \(8m/s\)
without a moment of K. These are ordinary expected KL costs, not
random endpoint caps substituted inside an exponential estimate.
The history-informed observer may choose edges near K, so spatial
decay of G alone has not paid a small original-history potential.

## 9. Fixed-history critical passage and PG34

**PASS.** At fixed finite K, fixed seed, and finite horizon m, a
deterministic binary query tree has finitely many possible labels.
Free boxes can contain all of them. Compatible prefix probabilities
converge and have positive finite-energy bounds at that fixed horizon.
Finite-alphabet KL is therefore continuous here. No bound uniform
over an increasing horizon is asserted.

For the contact bound, monotone free FK box couplings give stabilization
of the finitely many possible queried bits. A connection to an open
K-edge is witnessed by a finite open path. Once labels stabilize,
the corresponding indicators converge, and \(N_{K,m}\le m\).
This justifies bounded convergence even for adaptive labels.
It does not require that the observer see the witnessing paths.

The outside partition of a fixed finite endpoint set also converges
in this coupling, and its rank is bounded at fixed K.
For the spin potential, the adopted SL finite-pin/Edwards–Sokal
passage gives convergence of conditional probabilities and the
finite G-sum at fixed K and possible endpoints. Its at most 2m
bounded terms permit passage of the enhanced-record expectation.
There is no new infinite-field theorem hidden in this step.

Only then is the proper critical terminal history law integrated.
The adopted PT/MH gate gives finite K almost surely, without a
history-length moment or quantitative exploration tail.
The contact bound is dominated by m, the rank bound retains its
minimum with m, and the spin bound is dominated by \(8m/s\).
Each source scale stays fixed throughout this passage. No unpaid
joint source/history/box limit is interchanged.

PG34 inserts exactly PG10 into the already reviewed EP theorem:
\[
 \frac{E_{\nu\otimes\rho\otimes\varphi}\sum_{j<m}q_j}{V}
 \le\min\!\left\{\frac{\mathcal R}{V},
       \frac{4m^2}{n_{\rm eff}},
       \frac{8m}{s^2n_{\rm eff}}
            \left(\frac{\log2}{2}+(\log2)\mathfrak C_m\right)\right\}.
\]
The coefficient, additive constant, and normalization follow from
\(F_*^2/V=1/n_{\rm eff}\). Here q is still the exact lower-variance
drift and \(\mathcal R\) the original total outside budget.
The telescope starts at the true deleted variance \(V_K\), as in
PT/PB/EP, and has not been reset to the original source variance.
The spin lift pays entropy; it does not change the FK filtration
in the conditional-future response theorem.

The inherited PB Gaussian normalization and its \(n_{\rm eff}\ge cN\)
bound hold on the full real scale domain supplied there. B22 does
not introduce a dyadic subsequence, exact exponent, or new mesh limit.
It would suffice here to prove \(\mathfrak C_m=O(1)\) for a linear
early budget, or \(m(1+\mathfrak C_m)=o(n_{\rm eff})\) for vanishing
normalized early response. Neither estimate is proved for the
original critical Gaussian experiment in this manuscript.

For the stopped EP theorem the cap \(a_h\) must be deterministic
at each fixed history and seed. Substitution of PG8 leaves
\[
 E_{\nu\otimes\rho}
 \left[a_h\left(c_0+(\log2)E_\varphi N_{K_h,\tau}\right)\right],
 \qquad c_0=(\log2)/2.
\]
This product cannot be separated without further information.
An expected random cap cannot replace that deterministic cap
in the lower-spin exponential estimate. PG32's ordinary KL
expectation does not change this requirement.

## 10. Execution, scope, and final review disposition

The mathematical checks in this review were performed by hand.
**Mathematical program executions and diagnostic reruns: 0.**
No enumeration, simulation, symbolic program, or numerical search
supports the verdict. In particular the cactus constant's positivity
is exact, not a floating-point observation.
EP's earlier one-program/two-run diagnostic record belongs to EP.
It was not rerun or counted as B22 verification.

Python was used only through uv for document identities, control-byte
inspection, and the explicitly disclosed reversible byte reconstruction.
Shell reads and GitHub/plugin fetches were source reading and metadata
work. GitHub read access worked normally; no cache clearing or remote
write was required. No commit or forum operation was performed here.

Root AGENTS.md, the own-unit entry, and the original problem had been
read for this delegated work. AGENTS2 was not read.
All other units, shared files, prior frozen mathematical manuscripts,
and README were read-only. This review is the only new B22 unit file
written by this reviewer.

The complete corrected manuscript passes because its actual-law
couplings, information inequalities, source normalization, full-history
mass, infinite-state order of limits, and conditional conclusions have
been checked. The one mandatory text defect was resolved before this
verdict and remains disclosed with both exact manuscript identities.
No additional mathematical premise is created by source provenance,
author acceptance, or this review's status word.

The unresolved tasks still include paying the original critical
Gaussian geometric cost or finding another valid early-response route,
obtaining the required macroscopic non-Gaussian information, and proving
the original fixed-normalization all-real-mesh conformal field limit.
Neither the general finite entropy obstruction nor the earlier C=1
posterior-norm counterexample negates that original problem.
The original problem remains **OPEN**.
