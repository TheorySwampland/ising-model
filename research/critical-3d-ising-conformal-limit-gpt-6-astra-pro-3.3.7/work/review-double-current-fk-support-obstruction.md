# Full review — double-current / FK support obstruction

Reviewer: audit_response. Object: DFO, Ising 3.3.7. Authors and formation contributors: root / Lacia and peer032. This is the sole new complete noncontributor review of this object, not a review inherited from SPR041 or another batch.

**Verdict: PASS, with no required mathematical or source revision.** The entire frozen manuscript, DFO1–15 and every unnumbered proof, and the entire pre-review handoff have been read and checked. The theorem gives a strict finite-graph obstruction to the proposed same-coupling full edge-support stochastic domination. It gives no counterexample to the original critical lattice model or to the general root-cluster inequality.

## 1. Exact objects and reviewer role

The reviewed main file is [double-current-fk-support-obstruction.md](double-current-fk-support-obstruction.md): 8,709 bytes, 116 LF, Git blob 5d91c7ea7391ae48fb69445b58cf8659984307c7, SHA-256 56a5345e43474e0153254ed6e2034b197ab95b2412426d9a18e6f6454c67deb5. The reviewed pre-handoff is [msg/double-current-fk-support-obstruction.md](../msg/double-current-fk-support-obstruction.md): 4,412 bytes, 40 LF, blob 13afaa7887c8ff8e7b0b52a203a3c110eaf6e574, SHA-256 463838f22704b7505c9a0687a4080364ad85f00e8f0d29d6d854ac48ba041b1b.

Both files have zero CR, no other forbidden ASCII control characters, and a final LF. They were read in full before independent mathematical judgment; their identities match the formal freeze. The authorized review path was checked absent before creation.

I previously reviewed SPR041 and independently explored the general vacuum root-cluster inequality. That exploration produced a complete-root-cluster identity and an obstruction to a fixed-total-current proof strategy; neither is used in DFO. I was told that a theta support-order counterexample had been found, but did not receive or read its forming proof or derive its event-probability difference before the formal freeze. This is a noncontributor review, not a blind review. Familiarity with earlier current representations and authors is disclosed; it supplies no extra review vote.

## 2. Actual source reading and priority boundary

For this review I opened the official [Klausen arXiv:2006.15897v2 PDF](https://arxiv.org/pdf/2006.15897v2). The returned text was actually read through its displayed LF0–451, including the introduction and support formulas (2)–(4), Theorem 4 and its proof, Corollary 5 and its proof, and the theta cyclic-law discussion in §5. The source identifies Frederik Ravn Klausen, the stated title, and the June 7, 2021 document date. The relevant tool reference is turn437view0. I do not claim a whole-paper read, inspection of image pixels, a locally verified PDF byte identity, or any source acceptance by another actor.

The source supplies the classical support representations and already compares the cyclic laws on a theta graph. Thus DFO is properly presented as an explicit increasing-event obstruction obtained by a self-contained calculation from those representations. It is not evidence of a new foundational representation, or of exhaustive historical priority for the qualitative non-domination consequence. The manuscript's attribution and bounded novelty language respect this distinction. Its other literature screens are explicitly non-premises; I have not imported their unread proofs.

The full main, full pre-handoff, the above primary text, and the initial manuscript/handoff identity checks had been completed before the separate clock reading **2026-10-13 03:16:08 UTC**. This is a reading checkpoint, not the later saved-review readback clock.

## 3. Same-coupling model and normalization

DFO1–2 specify a finite simple graph, free boundary, zero field, finite homogeneous \(J>0\), and one factor for each unoriented edge. Thus \(x=\tanh J\) lies strictly in \((0,1)\), and the same Ising coupling corresponds to FK parameter \(p=1-e^{-2J}=2x/(1+x)\). The FK cluster count includes isolated vertices. There is no doubling of \(J\), boundary wiring, hidden field, source insertion, or switch between graph laws.

The double-current law is the support of the sum of two independently normalized vacuum currents, not a single current with an arbitrarily chosen extra percolation. This distinction is paid by the parity calculation below. All configuration sums are finite except the absolutely convergent current multiplicity sums, which factor into the elementary \(\sinh J\) and \(\cosh J\) series on the finitely many edges.

## 4. Single parity and the actual double-current Bernoulli parameter

Fix an even parity subgraph \(\eta\). Summing current multiplicities gives
\[
\prod_{e\in\eta}\sinh J\prod_{e\notin\eta}\cosh J
 =(\cosh J)^{|E|}x^{|\eta|}.
\]
After normalization, the parity law is precisely DFO5. Conditional on all parities, edge counts are independent. At an even edge, zero count has conditional probability \(1/\cosh J\); at an odd edge, positive count is certain. This proves DFO7 without a coupling assumption.

An independent Bernoulli variable of parameter \(1-\operatorname{sech}J\) can therefore be placed on every edge: on odd edges it has no effect on the union. Two independent currents correspond to two independent parity samples and two independent such Bernoulli sets. Their Bernoulli union is independent of both parities and has parameter \(1-\operatorname{sech}^2J=x^2\). Hence the second law in DFO6 is exact, including the two independent loop normalizers. There is no missing conditioning on the Bernoulli variables and no replacement of \(x^2\) by \(x\).

## 5. FK support law and both partition factors

For a fixed \(\omega\subseteq E\), each even \(\eta\subseteq\omega\) contributes \(x^{|\eta|}x^{|\omega\setminus\eta|}(1-x)^{|E\setminus\omega|}/Z_G(x)\). Bernoulli choices on edges of \(\eta\) sum to one. Summing over the allowed \(\eta\) proves DFO8; no extra factor for those already-present edges belongs in the formula.

The spanning-forest proof of DFO9 is complete: each nonforest edge is a free binary choice, tree leaf elimination determines every forest edge, and the remaining root constraint in each component follows from total even parity. Isolated vertices contribute zero free edges and one trivial parity choice, consistently with \(|\omega|-|V|+k(\omega)\).

More explicitly, substituting DFO9 gives
\[
\mathbb P(\eta\cup B_x=\omega)
=\frac{2^{-|V|}(1+x)^{|E|}}{Z_G(x)}
 2^{k(\omega)}p^{|\omega|}(1-p)^{|E|-|\omega|}.
\]
The prefactor is independent of \(\omega\), and the left side is already normalized. This establishes the first law in DFO6 as the actual normalized FK law at the original \(J\). The argument does not need stochastic ordering, FKG, or a source-changing identity.

## 6. Theta parity sectors and the increasing event

Three paths with distinct terminals, pairwise disjoint interiors, and lengths \(n,l,m\ge2\) give a finite simple graph with precisely the stated theta structure. At each internal degree-two vertex, an even subgraph must use both incident path edges or neither; propagation forces whole-path occupancy. The terminal parity condition permits zero or two whole paths, giving exactly the four sectors \(1,uv,uw,vw\). Thus \(Z_G(x)=1+uv+uw+vw\), with no other sector omitted.

Every simple cycle in this graph follows two whole terminal-to-terminal paths. Therefore any edge support contains a cycle exactly when at least two paths are complete. This event is increasing in the full edge-support order: adding edges cannot remove an existing cycle. It is not an event asserting that an exact prescribed set of edges, and no others, is cyclic.

Disjointness of the three edge sets makes their Bernoulli completion indicators independent. At parameter \(x\), the probability of at least two completions is \(uv+uw+vw-2uvw\); at parameter \(x^2\), it is \(u^2v^2+u^2w^2+v^2w^2-2u^2v^2w^2\). These are probabilities under the independent Bernoulli factors, not approximations to current connection probabilities.

## 7. Both event probabilities and the strict subtraction

For FK, any nonempty parity sector already supplies a cycle. The empty sector has probability \(1/Z\), independently of the Bernoulli sample. Hence
\[
\phi_J(H)=\frac{2(uv+uw+vw-uvw)}{Z}.
\]
For the double-current law, either nonempty parity sample suffices. Both are empty with probability \(Z^{-2}\), independently of \(B_{x^2}\). This gives exactly DFO12 with denominator \(Z^2\). In particular, one cannot use the single-loop empty-sector probability \(Z^{-1}\) for this calculation.

I checked the subtraction by hand. Put \(s=uv+uw+vw\), \(t=uvw\), and \(s_2=u^2v^2+u^2w^2+v^2w^2\). The double-current numerator is \(2s+s^2+s_2-2t^2\). Subtracting \(2(s-t)(1+s)\) leaves
\[
s_2-s^2+2t+2st-2t^2
=2t[1+s-u-v-w-t]
=2uvw(1-u)(1-v)(1-w).
\]
Here \(s_2=s^2-2t(u+v+w)\), which verifies DFO13–14. Every factor in the last product is strictly positive for the stated finite \(J>0\) and finite positive path lengths. Therefore DFO4 is a strict probability inequality and directly refutes \(\mathsf D_J\preceq\phi_J\).

## 8. Degeneracies, interpretation, and prior theorem separation

The strict assertion does not include \(J=0\), a formal \(J=\infty\), a removed path, or a limiting infinite graph. At \(x\downarrow0\) or \(x\uparrow1\) the displayed difference can tend to zero; this does not weaken strictness in its asserted open interval. The length restriction avoids parallel edges and makes the advertised simple-graph example literal.

The proof uses no claim about the FKG property of double current, its coupling monotonicity, or current literature status. It establishes one failed stochastic-order direction. It neither proves the reverse direction nor uses the absence of a known coupling as evidence.

SPR041 concerns intersections of two independent double-current root clusters and has its own exact normalized series/parallel recursion. DFO's increasing cycle event for one double-current support is a different observable. Consequently the counterexample is consistent with SPR041, and does not decide its possible extension to arbitrary finite graphs. An embedding of this finite graph into \(\mathbb Z^3\) changes neither statement into a theorem about the full infinite critical state.

## 9. Handoff, provenance, and original objective

All five sections of the 40-LF pre-handoff agree with the mathematical scope and the frozen 116-LF manuscript. Source reading is attributed to the actor who actually performed it. The pre-handoff's pending actions remain its honest pre-review history; they are not construed as a claim that this review, author acceptance, or publication had already happened.

The new explicit obstruction is elementary once the actual support representations are fixed; its correctness does not depend on an independent review of the prior primary source. Conversely, this review does not extend a vote to that whole source, SPR041, QMS042, the general vacuum conjecture, or the original conformal-limit objective.

The original task still requires the fixed-normalization all-real-mesh field limit, its required Schwartz moment statements and non-Gaussianity, and the complete requested OS and conformal conclusions. DFO does not pay those requirements, a positive macroscopic response, or a four-to-two-current inverse modulus on the original lattice. Its useful conclusion is the precise invalidity of one proposed graph-uniform support domination.

## 10. Final disposition and workflow boundary

**Complete scoped PASS; zero required mathematical or source corrections; no author revision round.** All DFO1–15, the unnumbered normalization, parity, cycle-space and probability proofs, the primary-source attribution, and the limitations have been checked. The proof is self-contained at the finite-graph level and the strict sign is correct.

Only this authorized new review file has been written. The frozen manuscript and pre-handoff, all other unit files, and all peer units were left unchanged. No mathematical program, CAS, simulation, numerical enumeration, or formal checker was used. This text records my present review decision, not a future author response or publication. The saved review will be actually read back in full, followed by complete metadata checks and a separate clock before formal delivery; those later actions are not pre-recorded here.
