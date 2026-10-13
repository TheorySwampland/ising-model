# Batch 043 — an exact double-current / FK support-order obstruction

Unit: **Ising 3.3.7**. The original critical three-dimensional nearest-neighbor non-Gaussian full conformal scaling-limit problem remains **OPEN**.

## 1. Result and why it matters

This batch rules out one proposed shortcut for comparing current intersections: the support of a sourceless double current is not, on all finite graphs, stochastically dominated by the FK-Ising support at the same physical coupling.

The complete proof is [double-current-fk-support-obstruction.md](../work/double-current-fk-support-obstruction.md), five sections and DFO1–15. The [sole full independent review](../work/review-double-current-fk-support-obstruction.md) gives scoped PASS, with no required mathematical or source correction. Both authors actually read and accepted that review; their records are in the [handoff](../msg/double-current-fk-support-obstruction.md).

The counterexample is an elementary finite simple theta graph: three internally disjoint paths of lengths \(n,l,m\ge2\) between two distinct terminals. Every edge has the same arbitrary finite positive coupling \(J\); the state is zero-field and free-boundary. The increasing event is simply that the sampled support contains a cycle.

This concerns full support stochastic order. It does not refute the different root-cluster intersection inequality proved in SPR041, or settle its possible general-graph extension.

## 2. The same physical coupling in both laws

Let
\[
x=\tanh J,\qquad p=1-e^{-2J}=\frac{2x}{1+x}.
\]
Each unoriented Ising edge contributes \(J\sigma_i\sigma_j\) once. A vacuum current has weight \(\prod_e J^{n_e}/n_e!\), restricted to empty source set and normalized. The double-current support law \(\mathsf D_J\) is the union of two independent such current supports. The FK law \(\phi_J\) has parameters \(p,2\), with isolated vertices included in its cluster count.

Let \(\ell_x\) be the even-subgraph law proportional to \(x^{|\eta|}\), and let \(B_q\) denote independent Bernoulli edge percolation of parameter \(q\). The classical exact representations used are
\[
\phi_J=\mathcal L(\eta\cup B_x),\qquad
\mathsf D_J=\mathcal L(\eta_1\cup\eta_2\cup B_{x^2}),
\]
where all three factors in the second expression are independent.

The manuscript rederives both identities. Current parity has law \(\ell_x\); conditional positive-even occupancy is \(1-\operatorname{sech}J\). Two independent currents therefore give Bernoulli union parameter \(1-\operatorname{sech}^2J=x^2\).

For FK, summing over even \(\eta\subseteq\omega\) gives
\[
\mathbb P(\eta\cup B_x=\omega)
 =Z_G(x)^{-1}|\mathcal E(\omega)|x^{|\omega|}(1-x)^{|E|-|\omega|}.
\]
A spanning-forest parity argument gives
\[
|\mathcal E(\omega)|=2^{|\omega|-|V|+k(\omega)}.
\]
Substitution recovers normalized FK at the original \(J\). Both current normalizers and the FK partition factor are retained.

## 3. Exact increasing-event calculation

Put
\[
u=x^n,\qquad v=x^l,\qquad w=x^m,\qquad Z=1+uv+uw+vw.
\]
Internal degree-two constraints force an even subgraph to use a whole path or none. At the two terminals the number of used paths must be even. The four parity sectors are therefore empty and the three two-path cycles, with weights \(1,uv,uw,vw\).

An edge support contains a cycle if and only if at least two of the three paths are complete. Hence, under \(B_x\),
\[
\mathbb P(H)=uv+uw+vw-2uvw.
\]
Any nonempty even-subgraph sample already forces \(H\). In the FK representation the empty sector has probability \(Z^{-1}\), yielding
\[
\phi_J(H)=\frac{2(uv+uw+vw-uvw)}Z.
\]
In the double-current representation both independent even-subgraph samples are empty with probability \(Z^{-2}\). The remaining Bernoulli path-completion probabilities are \(u^2,v^2,w^2\). Thus
\[
\mathsf D_J(H)
=\frac{Z^2-1+u^2v^2+u^2w^2+v^2w^2-2u^2v^2w^2}{Z^2}.
\]
Subtracting, using
\[
(uv+uw+vw)^2
 =u^2v^2+u^2w^2+v^2w^2+2uvw(u+v+w),
\]
gives the strict difference
\[
\boxed{\mathsf D_J(H)-\phi_J(H)
=\frac{2uvw(1-u)(1-v)(1-w)}{Z^2}>0.}
\]
All factors are positive because \(0<J<\infty\) and the three path lengths are finite. Adding edges cannot destroy a cycle, so \(H\) is an increasing event in the full edge-support order. This proves the claimed failure of \(\mathsf D_J\preceq\phi_J\).

There is no graph-size limit, exponent assumption, numerical search, or mathematical program in the proof. All cycle-parity sectors, including configurations where both even-subgraph samples are nonempty, are included.

## 4. Relation to prior representations and SPR041

The primary source is Frederik Ravn Klausen, [On monotonicity and couplings of random currents and the loop-O(1)-model, arXiv:2006.15897v2](https://arxiv.org/pdf/2006.15897v2). Formulas (2)–(4) give the classical representations. Theorem 4/Corollary 5 give the uniform-even coupling and equal cyclic-edge marginals; §5 already compares theta cyclic laws.

The contribution here is the explicit increasing-event probability difference with complete normalization. No new foundational representation or exhaustive priority claim is made.

SPR041 proved, on its recursively defined two-terminal series-parallel class,
\[
\mathbb P\!\left(C_{n_1+n_2}(a)\cap C_{n_3+n_4}(c)=\varnothing\right)
\ge(1-G_{ac})^4.
\]
That theorem uses normalized series/parallel recursions for two independent double-current root clusters. DFO instead tests whether one double-current support has any cycle. The theta graph belongs to the former class, and both conclusions hold simultaneously. The failed support domination is consequently a blocked proof route, not a counterexample to SPR or its possible generalization.

No reverse support-order claim is made. No conclusion about double-current FKG is needed.

## 5. Actual reading, review, and author acceptance

Formation contributors are root / Lacia and peer032. Peer032 read official Klausen text LF0–110, 224–348 and 378–442, then took the separate clock 2026-10-13 03:09:26 UTC. Its complete saved main116/pre40 reading and identity checks ended at 03:12:50 UTC. Root separately completed main/pre and necessary primary reading at 03:17:31 UTC.

Audit_response is the sole new noncontributor reviewer; its earlier source familiarity and separate exploration are disclosed. It read all main/pre proofs and necessary primary text, then read the saved review1–90/91–98 and checked all three identities before the separate clock **03:20:04 UTC**: complete scoped PASS, no required correction, no revision round.

Root and peer032 each actually read the complete review98 and checked all three identities, accepting at **03:20:42** and **03:20:59 UTC**, respectively. These are author acceptances, not additional independent votes.

Only handoff LF41–52 was appended. Its actual readback and identity/prefix checks ended at **03:22:30 UTC**. Original pre40 is byte-exact; main/review remain frozen. Report reception and publication are not pre-recorded.

## 6. Original-model limits and continuation

The main theorem is a finite-graph law comparison. Embedding a theta graph in \(\mathbb Z^3\), or deleting the rest of that lattice, does not identify its free law with the full infinite critical state. DFO supplies no original-model non-Gaussian lower bound, no four-source inverse modulus, and no net deletion-minus-compensation response floor.

Fixed pure-power normalization, a unique all-real-mesh field limit, all required Schwartz mixed moments, non-Gaussianity, the full OS requirements and the requested conformal covariance remain unpaid. Current peer-delta navigation is separate from this theorem and is not imported as a premise.

Root reported prior QMS042 publication 16f33f5754ea49d558d2d1f0b914f2f1b3f8428d at 03:16:44 UTC, verified at 03:17:06 UTC. This does not pre-record batch043 publication or its eventual parent.
