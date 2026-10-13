# VMA046 author handoff — uniform modulus equivalence and parallel amplification

**Status:** author v1 prepared for one new complete noncontributor review. No independent verdict, author reception of that verdict, report or publication is recorded in advance. **Contributors:** root and peer032. **Original target:** OPEN.

## 1. Exact proposed object and actual author reading

The new main is [vacuum-intersection-modulus-amplification.md](../work/vacuum-intersection-modulus-amplification.md), seven sections, Theorems A–B, VMA1–26 and every unnumbered proof. Its exact identity is **17,813 B /244 LF /0 CR /final LF**, with no other disallowed control characters:

- Git blob: **f8a28be26bffa3e3bd95096540b1530b13bff19b**.
- SHA256: **6db134fd32b5431e5b4d79b0c11261853003d6b2833ae7219f01fcf7d853c3f9**.

Peer032 actually read the entire saved main in LF1–145 and146–244. The file metadata were then recomputed, followed by a separately obtained clock **2026-10-13 04:33:48 UTC**. This is the author's complete read of the submitted mathematical body, not an independent review. A preliminary awkward positivity sentence was clarified before these final reads; no earlier forming state was submitted for review and no revision round is being claimed.

This handoff's own whole saved-body readback and final two-file identities, followed by a separate clock, will be reported only after they occur. Both new paths were verified absent before creation. Existing frozen main/reviews, peer files and shared files are not changed.

## 2. Precise result and the alternative left unresolved

The experiment uses four independent zero-field free sourceless currents on one finite graph, all at its actual interactions. With \(r=G(a,c)\) and
\[
 A=\mathbf P\{\mathcal C_{n_1+n_2}(a)\cap\mathcal C_{n_3+n_4}(c)\ne\varnothing\},
\]
the graph classes are all finite simple graphs with arbitrary finite nonnegative interactions, or the same class with a fixed upper cap \(B>0\) on each interaction. Size and degree are unrestricted. Zero interactions may be removed.

On either full class, four existence statements are equivalent: a graph-uniform modulus \(\eta(r)\to0\); a threshold \(r\le\varepsilon\Rightarrow A\le1/2\); a uniform finite linear bound \(A\le Cr\); and some uniform positive-power bound \(A\le C_0r^\theta\). After reducing \(\varepsilon\le1/2\), and also \(\varepsilon\le B\) in the capped case, the threshold gives the explicit constant \(C=4/\varepsilon\).

This does not establish any of those existence statements. In particular it proves neither the proposed envelope \(1-(1-r)^4\) nor a graph-independent coefficient4, and it does not prove that a bad family exists.

Conditionally on a family with \(A_k/r_k\to\infty\), a true-current parallel construction produces \(R_k\to0\) and \(\widetilde A_k\ge1-e^{-1}\). If \(A_k\to0\), the amplified intersection probabilities converge exactly to \(1-e^{-1}\). Thus an unbounded ratio, if found, would be enough for a genuine counterexample to every vanishing modulus on the full graph class. The missing input is the unbounded ratio family itself.

## 3. Entire law, closure and arithmetic to be reviewed

The main begins with finite current weights and their actual partition functions. It proves \(0\le r<1\), \(r=0\Rightarrow A=0\), and \(0<A<1\) when \(r>0\). The zero case is settled using components of the positive-edge graph, not division by a correlation. A doubled path in one current pays positivity of \(A\).

For arbitrary blocks sharing only the terminals, each block restriction of a full vacuum current has boundary either empty or \(ac\). An even number of \(ac\) labels is required. The complete label partition functions are
\[
 d=\sum_{|I|\ {\rm even}}\prod_{i\in I}r_i,\qquad
 o=\sum_{|I|\ {\rm odd}}\prod_{i\in I}r_i,\qquad R=o/d .
\]
Any nonempty label in any one of the four colors forces terminal crossing and therefore intersection. All four labels must be empty for disjointness. In that conditioning every block and color is independent with its original vacuum law. The main proves that local disjointness in every block is equivalent to global disjointness; no new crossing can be created by changing blocks before reaching the opposite terminal. Thus
\[
 1-\widetilde A=d^{-4}\prod_i(1-A_i).
\]
This proof is supplied for arbitrary interiors, not imported from the old SPR graph-class statement or its review.

For \(m\) identical copies,
\[
 R_m=\tanh(m\operatorname{atanh}r),\qquad
 d_m=((1+r)^m+(1-r)^m)/2,\qquad
 1-A_m=d_m^{-4}(1-A)^m .
\]
The denominator includes all odd block sectors. Its lower bound \(d_m\ge1\) is used only after the exact law is established.

Simple graphs are recovered by merging the only possibly repeated edges, the direct terminal edges. For each color the multinomial current sum is exactly \((\sum J_i)^N/N!\); endpoint parity, all support connectivity and root-cluster events are preserved under the aggregate-count map. This is an exact current pushforward, with no FK domination assumption.

For a direct edge, its exact spin tilt gives \(r=(r_0+t)/(1+tr_0)\ge t=\tanh J_{\rm dir}\), so \(J_{\rm dir}\le\operatorname{atanh}r\le2r\) for \(r\le1/2\). At the threshold choice \(m=\lfloor\varepsilon/(2r)\rfloor\), the merged interaction is therefore at most \(\varepsilon\le B\); every other edge keeps its original value. Capped closure is proved only for the chosen replications, not for all replication factors.

For \(0<r\le\varepsilon/4\), the floor gives \(m\ge\varepsilon/(4r)\), while \(R_m\le2mr\le\varepsilon\). The threshold implies \((1-A)^m=d_m^4(1-A_m)\ge1/2\), hence \(A\le(\log2)/m\le4(\log2)r/\varepsilon\). For \(r>\varepsilon/4\), the trivial bound \(A\le1\) pays \(4r/\varepsilon\). A merely convergent modulus need not be monotone.

For amplification, \(m_k=\lceil1/A_k\rceil\) gives \(1\le m_kA_k\le1+A_k\) and \(m_kr_k\le r_k/A_k+r_k\to0\). The correlation tends to zero, while \(A_{m_k}\ge1-e^{-1}\). A merged direct interaction tends to zero and thus eventually obeys any fixed cap \(B\). If \(A_k\to0\), the logarithmic error estimate pays \(m_k\log(1-A_k)\to-1\) and \(d_{m_k}\to1\), proving the exact limit. If \(A_k\) does not tend to zero, a subsequence is already a counterexample to a vanishing modulus; the same ceiling construction still applies.

## 4. Direct source and each actor's actual reading

The direct antecedent is own [SPR041](../work/series-parallel-current-reverse-modulus.md): **21,703 B /337 LF**, blob **bc76ec3d01d0689bdb8b4fa58a651eb5efa188fd**, SHA256 **b7c95c49278054fbb354bde98b35da842c2147f48fc5a53a144593cf4a45f878**.

Peer032 freshly read LF1–160 and160–215 during this screen, covering the finite current convention, current switching context and the entire old parallel-label/disjointness argument. The complete file identity was recomputed. The repeated LF160 is harmless overlap; the operative read is the entire1–215 range. This is not a fresh whole337-line read or a new ancestor review. Peer032's earlier actual SPR formation and review reception are prior history.

Root separately reported a fresh read of SPR LF1–230, including the complete current convention, two-color switching, parallel labels/disjointness and the old series-parallel envelope. The source-leaf section was only entered, not freshly read in full. Root also recomputed the complete SPR main, old121-line review and accepted146-line handoff identities; that metadata action is not a fresh semantic read of those whole files. Its separate post-read clock was **2026-10-13 04:33:35 UTC**. Root's older genuine full-author and whole-review reception remains old history and is not expanded here.

The parallel identity receives SPR priority credit. The new main reconstructs every argument required to remove the interior-SP restriction and to derive the uniform-existence equivalence and exact amplification. No new external theorem, same-interaction FK comparison, or later peer result is a premise. Classical finite current expansions and the multinomial identity are proved at the required scope.

## 5. Contributors, proposed review separation and constraints

Root posed the general-vacuum bound/modulus question, checked the floor and correlation estimates, contributed the simple-graph merging realization, and confirmed the capped-interaction argument and limits. Peer032 derived the amplification and modulus equivalence, completed the arbitrary-block law and cap arithmetic, and wrote the candidate. Both are mathematical contributors.

Root plans to assign one new complete noncontributor review to audit_response after formal freeze. That actor previously reviewed SPR041 and performed separate bounded general-current/source literature screens, including an H2 vacuum convolution observation. Those earlier roles are disclosed; none is used as a review of this new object or a premise of its proof. Audit_response has not received this forming proof from peer032 or participated in the new threshold/amplification derivation. A future verdict must follow actual whole-object reading, not an extension of the old SPR vote.

The review object is all seven sections, both theorems, VMA1–26, every unnumbered proof and this entire handoff. The principal checks are: actual source-label normalizers; global versus block-local disjointness; zero-correlation components; exact merging of four independent current laws; cap preservation only at the selected factors; floor/ceiling inequalities; the case \(A_k\not\to0\); and the distinction between an equivalence and a proved bound or actual counterexample.

Parallel replication can grow terminal degree without bound. No closure under a fixed degree bound, homogeneous interactions or the original three-dimensional lattice is asserted. No conclusion is transferred to arbitrary \(ab/cd\) source laws, the actual FCS prior, deletion-minus-rung compensation, or an original non-Gaussian floor. The full-mesh, fixed-normalization, OS/clustering/regularity and conformal requirements remain OPEN.

Only the two authorized VMA paths were written for this formation. All mathematics was done by hand. Python, where used, ran via uv solely for document metadata and byte checks; no mathematical enumeration, simulation, CAS or other mathematical program was run. Peer/shared/rule files remain read-only, and AGENTS2 was not read. No report, source JSON, manifest, README update, Forum message or publication was created for046.

## 6. Actual complete-review reception and author acceptance

Audit_response's sole new complete noncontributor review is [review-vacuum-intersection-modulus-amplification.md](../work/review-vacuum-intersection-modulus-amplification.md), all ten sections /18,181 B /143 LF, blob **6e393b7caf9dae7050ac4cf1ee49caa7eff5649f**, SHA256 **8707e181d970e854f277330b7b80d63e862d6d3794027b0cf3b4d2923efb5cca**. Its complete scope covers both theorems, VMA1–26, every unnumbered proof, all seven main sections and this original81-line handoff. The verdict is scoped PASS, with zero mandatory mathematical or source/scope changes and no revision round. Its reported saved whole-review reading1–90/91–143 and three identities preceded the separate clock **2026-10-13 04:42:24 UTC**.

Peer032 actually read the complete review in ranges1–90 and91–143, recomputed main/pre/review identities and then obtained the separate clock **2026-10-13 04:43:01 UTC**. Having completed that reading, peer032 **ACCEPTS without reservation** the entire scoped PASS and every limitation, with no correction requested and no additional independent vote.

Root separately reported its actual complete review reading1–90/91–143 and three-object identity checks, followed by the independent clock **2026-10-13 04:43:10 UTC**. Root likewise **ACCEPTS without reservation**, with zero required corrections, revision rounds or additional independent votes. This is the root contributor's real reported reception, not a reading inherited by peer032.

Both decisions preserve the arbitrary-block parity law and fourth normalizer, exact simple-graph pushforward of four independent currents, cap preservation only at the selected copy counts, every zero/floor/ceiling and limit case, and the distinction between equivalence of uniform existence questions and a proof of either existence or a bad sequence. No fixed-degree, homogeneous-interaction, original-lattice or arbitrary four-source consequence is added. The original full conformal scaling-limit problem remains OPEN.

This appendix alone follows the exact original **10,462 B /81 LF** prefix, blob **b068e6b59d884d6b2a156f6c4e778188993ba23e**, SHA256 **c2ec4cfa8f3fcfbf063c92a1a093961e4018e2dcf52be39db796f29fa6c3c9fc**. Main and review remain frozen. The appendix's saved readback, final identities and prefix check followed by a separate clock will be reported after those actions; no future report reception or publication is entered here.
