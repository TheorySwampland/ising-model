# Independent review of the CJN restricted-partition obstruction

Adopted in Ising 3.3.3, batch 45. Root read this full 163-LF review and the full 181-LF author, independently reconstructed the seven-edge proof and the reviewer nine-edge extension, and preserved the [exact original review](../input/cjn/frozen-manuscripts.json). The later [six-edge result and independent review](review-cjn-generated-branch-obstruction.md) further limit the possible repair; they are not retroactively attributed to this earlier review.

Review date: 8 October 2026. Reviewer: unit Ising 3.3.3, audit-old branch. This reviewer did not author the seven-edge certificate, its checker, or the audited source memorandum. This is a new scratch review; all author and primary files remain unchanged.

## RJC1. Verdict and exact review object

The seven-edge example is a valid counterexample to the arbitrary-restriction assertion in Proposition 2(43) of the retrieved arXiv v2. Its source convention, zero distinguished current, empty vacuum edge set, allowed constraints, and combinatorial weight all agree with the primary definitions. I independently reconstruct the unique partition below, without relying on the author's enumeration. No mandatory mathematical correction to the audited memorandum was found.

The verdict is deliberately narrower than rejection of the paper's final theorem. The same example has the correct unrestricted coefficient, and therefore does not disprove Proposition 1, Proposition 2(42), or Theorem 1. The written proof invokes a genuinely false stronger statement; whether an alternative proof of the unrestricted claim works remains a separate question.

Audited author object: ../../audit-native/cjn-full-proof/full-proof-audit.md, 17,971 bytes / 181 LF, SHA256 00749ac2d3d9250c504c40b74326cc101ceb0ca0017bfe773f22805d9d30af0c, Git blob de46ae08b1a114a8aa5fce9de122e88fb9c709f3. Every line, including its conditional research-interface claims, was read.

## RJC2. Direct primary and implementation scope

The primary is Camia–Jiang–Newman, *Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2, dated 7 March 2023. I directly read §§1–4 of the saved 22-page PDF through its complete layout extraction, including all definitions in §2, all of §3's unrestricted/restricted inductions and special-graph lemmas, and the endpoint and repeated-label reductions in §4. I additionally opened the version-pinned primary PDF through the web tool and visually rendered its printed page 8 locally. Thus the decisive distinction between the underlying graph edge set and the current multigraph edge set was checked in the original typesetting.

| Object under ../../audit-native/cjn-full-proof/ | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| arxiv-2207.12247v2.pdf | 1,027,138 / binary | f7be579837700c8c15c72b6e38f443bd15a1048389d6e054a193ffedd9f983a2 | 0996542b280859a75b5ccf68eef7be5f35ca485e |
| arxiv-2207.12247v2-layout.txt | 84,836 / 1193 | 63adcc06704234e43d84f2d4cca78f4c7eb02eb440da66419cc22451aea6c39c | f70fe08a5e6768d1127fe91e00c3eb6878142004 |
| check_special_graph.py | 2,679 / 65 | f42d654862ba45b9f45ec036928af96045abfd7438452cc16f661f6ebe7db13b | 76cb3fbb729629c08b2609c613b5f2b87e1ba807 |
| special-graph-results.json | 5,051 / 392 | 74ab3ffdd9289b5f68dcb732112449ae31eb7136d93475bc0abb1331a035dc6c | 91739067dba582f96ddcc7782695938a3feeca55 |

The entire original checker, output JSON, and frozen manifest were inspected. The original checker writes its output path, so I did not run it against the author's frozen directory. An independently coded direct-color model is included beside this review.

Direct web reads: https://arxiv.org/pdf/2207.12247v2 (tool source turn394view0); https://arxiv.org/abs/2207.12247 (turn397view0); https://link.springer.com/article/10.1007/s00220-023-04693-x (turn397view1). The arXiv metadata identifies v2 as the latest listed revision; the publisher landing page identifies CMP 401, 2459–2482 (2023), publication on 1 April 2023, and presents a subscription preview. I did not obtain the published article body and do not assert its identity with v2. I did not independently repeat the author's historical erratum search; no assertion about the nonexistence of a correction is needed here.

## RJC3. What the finite coefficient counts

Write A for the 2k distinct marks and e=uv for the physical edge at which the coupling derivative is taken. Differentiating the moment-cumulant formula selects a nonempty even block Q from an even-block partition P of A. Switching converts its differentiated moment into two currents with sources Q symmetric-difference {u,v} and empty set, restricted to disconnection of u and v in their sum. Each other source block contributes its own current. Vacuum normalizations bring the total number of currents to k+1.

For a fixed total current m, the coefficient has weight

\[
(-1)^{p-1}(p-1)!,\qquad p=|P|,
\]

for each graph partition, with disconnection imposed only on colors p and p+1. This is the content of the primary's (26)–(33) and (38)–(40), reconstructed by multiplying the current weights. Labeled allocations of the m_e edge copies produce exactly the multinomial factor m_e! divided by the color multiplicity factorials.

The nondistinguished source blocks are not separately permuted and multiplied by an additional factorial. In §3.1 the source subgraphs are identified by their source sets, whereas the vacuum subgraphs are compared as an ordered tuple. Choosing a canonical bijection between nondistinguished blocks and colors implements this quotient. In the present k=2 certificate there is at most one nondistinguished source block, so even this potential general counting ambiguity cannot affect the answer.

The index p=n(T) counts source blocks; it is not the number of nonempty edge colors. A color with empty source set can contain a nonempty cycle. Conversely an empty edge color is allowed: §3.1 only asks that the edge sets form a disjoint union, and the paper explicitly exhibits E_2=empty in its own (44). The strict positivity condition concerns |P_j|, not |E_j|.

## RJC4. All hypotheses of Proposition 2(43)

Take the simple underlying graph with vertex set {0,1,2,3,4,5,6} and physical edge set

\[
\{01,02,43,05,54,06,64,04\}.
\]

Set A={0,1,2,3}, u=0, v=4, and k=2. Give the first seven edges current 1 and edge 04 current 0. The associated current graph has seven labeled edges

\[
a=01,\quad b=02,\quad c=43,\quad d=05,\quad e=54,\quad f=06,\quad g=64.
\]

Its odd-degree vertices are exactly {1,2,3,4}=A symmetric-difference {0,4}: degrees at 0 and 4 are respectively 4 and 3; at 1,2,3 they are 1; at 5,6 they are 2. In particular v=4 is unmarked, as required, and u=0 is allowed to be marked.

The physical distinguished edge 04 belongs to the underlying graph. Its zero current is explicitly permitted by m in N_0^E in both §2 and Proposition 2. The associated graph need not contain a copy of every physical edge. A positive coupling on edge 04 does not force its current to be positive; its factor in this fixed-current weight is J_04^0/0!=1. The distinction is also visible in the paper's (72), which discards edges of zero current when evaluating coefficients.

Impose the two different-color constraints (d,a) and (f,b). There are two pairs, so the positive integer requirement on the number of constraints is satisfied. None of the four constrained edges is 04 or a self-loop. No hypothesis requires the constraints to avoid the distinguished vertex itself, nor to arise from a previous reduction. In fact each of these pairs is incident at 0. The statement permits arbitrary pairs satisfying its two explicit edge exclusions. There are no additional coupling, lattice, or geometric hypotheses in this finite combinatorial proposition.

## RJC5. Hand enumeration independent of the checker

Vertices 5 and 6 are absent from every source block and from {u,v}. Every color must therefore have even degree there. Since each has degree two in the whole graph, d,e have one common color and f,g have one common color. Each such monochromatic two-edge path joins u to v.

No such path can have color p or p+1, since those colors are precisely the two colors in which u and v must be disconnected. For k=2 there are three colors, leaving a single available color for both paths. Edge c must have the distinguished color p: v occurs in its source set and cannot occur in any other source set, and no path is available in that color.

There are only two possible values of p, because A has four labels and every source block is even and nonempty.

If p=1, both paths have color 3, while c has color 1. The degree-one marked endpoints of a and b force these edges also to color 1. Thus there is exactly the partition

\[
E_1=\{a,b,c\},\quad E_2=\varnothing,\quad E_3=\{d,e,f,g\}.
\]

Its first source set is {1,2,3,4}, its third color is the sourceless four-cycle 0–5–4–6–0, and colors 1 and 2 do not join 0 to 4. Both constraints hold. Its nonempty source block is A, so p=1 and its weight is +1.

If p=2, the paths must have color 1, the only color outside {2,3}; c has color 2. The two constraints exclude a and b from color 1. Consequently color 1 contains only the sourceless four-cycle and has no source, contrary to its required nonempty block P_1. This proves that no p=2 partition survives.

It follows without enumeration software that

\[
R(\mathcal G;(d,a),(f,b))=1,\qquad (-1)^{k-1}R=-1.
\tag{RJC1}
\]

No ambiguity about labeling parallel copies enters this example: its current graph itself is simple. Contracting the two monochromatic paths gives two distinguishable parallel copies of 04 and precisely the primary Remark 3 example (44)–(45). This contraction is a bijection preserving each color's sources, the distinguished block, all constraints, the event, and the weight. It is a combinatorial contraction of a fixed current graph, not an integration or renormalization of an Ising coupling.

## RJC6. Unrestricted count and a positive-current variant

Let D={d,e,f,g}. Without the two constraints the complete list of partitions is:

| p | E_1 | E_2 | E_3 | Q | Weight |
|---:|---|---|---|---|---:|
| 1 | a,b,c | empty | D | 0,1,2,3 | +1 |
| 2 | a and D | b,c | empty | 2,3 | −1 |
| 2 | b and D | a,c | empty | 1,3 | −1 |
| 2 | a,b and D | c | empty | 0,3 | −1 |

Hence the unrestricted sum is −2, and its signed version is +2. The distinction between restricted and unrestricted claims is substantive, not merely a cautious disclaimer.

As an independent robustness check, give the physical edge 04 current 2 instead of 0, retaining the same two constraints. The graph now has nine labeled current edges, including two direct 04 copies. All four u–v paths must lie in the single color outside {p,p+1}. Their union is sourceless. The preceding p=1/p=2 argument therefore applies verbatim: the restricted sum is still +1. Thus even an additional positive-current condition on the distinguished edge would not repair the general assertion. This nine-edge variant is my supplementary verification, not a statement needed by the author's seven-edge proof.

The independent script check_direct_color_model.py does not generate set partitions. It scans three-color edge assignments and infers the only possible source blocks from their parity sets, separately for p=1 and p=2. It checks disconnection by graph traversal and tests the two constraints. Its exact integer output confirms: unrestricted seven-edge count 4 and R=−2; restricted seven-edge count 1 and R=+1; positive-distinguished-current nine-edge count 1 and R=+1; the asymmetric H_2 count below 2 and R=−2. This is secondary corroboration of the hand argument.

## RJC7. Exact location of the failed induction

In (55), choose the incident pair d,e at vertex 5. This vertex is not u or v. The pair is not already in the constraint list. Its different-color term is empty by the even-source condition at 5. In its same-color term smoothing creates a new direct edge 04 carrying the inherited restriction that it differ from a.

The smoothed graph has one fewer edge, but its restriction is now on an excluded edge type. The induction hypothesis (43) cannot be applied to it. Smoothing the second path reaches exactly the paper's own negative example for constraints on a direct u–v edge. Therefore (56) does not follow from the stated induction hypotheses.

This is not just the absence of a justification: RJC1 shows that the asserted induction conclusion is false for its declared range. On the other hand the seven-edge counterexample starts with restrictions at a distinguished endpoint, and this review does not show those initial restrictions occur in the narrower family generated by an unrestricted reduction. No claim of a complete repaired induction, or of the impossibility of such a repair, is made here.

## RJC8. Equation (90) and a valid local repair

For H_2 with a=01, b=02, c=43 impose only that a,c differ. Of the paper's four unrestricted partitions in Lemma 6, exactly two survive:

\[
(E_1,E_2,E_3)=(\{a\},\{b,c\},\varnothing),
\qquad(\{a,b\},\{c\},\varnothing).
\]

Both have p=2 and weight −1. Their distinguished blocks are respectively {2,3} and {0,3}. With the paper's j_2=1 and j_3=2, the branch j_2 in Q, j_3 outside Q is zero; its purported symmetric counterpart is −1. Thus (90) is false for arbitrary fixed constraints, although this restricted sum itself still has the correct sign.

The proposed local repair can be justified with the already established K-family result. Split into three branches, without equating them. In the j_1 in Q branch, a,b must have the same color. Merge their path into an edge between j_2 and j_3 and leave j_1=u isolated, as in Figure 9. If a constraint required a,b to differ this branch is empty; otherwise transfer each occurrence of a or b to the new edge. This gives the K-I restricted sum with the same weights.

In the branch j_2 in Q, j_3 outside, a has the distinguished color and b has a different source color. Split the original vertex j_1=u into a marked j_1 incident to b and an unmarked u incident to a, as in Figure 10. The resulting K-II instance has the extra condition that a,b differ; inherited restrictions transfer edge by edge. The reverse gluing recovers the original partition. Treat the branch j_3 in Q, j_2 outside in the same manner with the two leaf names exchanged. Each branch separately has the required sign by the K-II lemma. Their numerical equality is unnecessary.

For completeness, the K-family same-color deletion used by that lemma preserves the number of source blocks: the removed isolated marked-pair edge shares a color with a retained edge, so its source block does not disappear. Transfer constraints involving the removed edge to the retained one; any requirement that an edge differ from itself makes the contribution zero. The extra vacuum slot lost when k decreases is empty, since these special graphs are forests and have no nonempty sourceless subgraph. This verifies the local repair's input rather than merely invoking a PASS label. It does not remedy RJC7.

## RJC9. Remaining proof interfaces and scope

The unconditioned smoothing identity at a nondistinguished vertex is valid: equal colors preserve parity and connectivity after smoothing. An unrestricted self-loop supplies k+1 choices and hence the paper's factor k+1. After the endpoint reduction, 2L labeled direct u–v edges must occupy even numbers in k−1 colors outside the distinguished pair; this gives the nonnegative integer multiplier in Lemma 4. None of these valid observations cures the failure to preserve admissible restrictions.

Conditional on the needed distinct-label unrestricted result, the endpoint subdivision in §4 is valid for positive coupling beta: summing a new spin on two equal couplings h gives cosh(2h)=exp(2 beta), with dh/d beta positive. At beta=0 this derivative is singular, so extend the finite-volume coupling derivative inequality by continuity from beta>0. No singular chain-rule product at zero is needed.

For repeated formal labels, differentiating the Ising identity F_xx=1−F_x^2 gives, for order 2k at least four,

\[
\kappa(x,x,j_3,\ldots,j_{2k})
=-\sum_{I\subseteq\{3,\ldots,2k\}}\kappa(x,j_I)\kappa(x,j_{I^c}).
\]

Spin-flip symmetry removes odd factors. Each remaining factor has fewer coincident pairs. This transfers the alternating sign and, by a coupling derivative/product rule, monotonicity, provided the distinct-label input is available. A repeated order-two cumulant is 1 and has derivative zero. The author's warning about the literal zero-coupling remark is correct: a one-site fourth cumulant is −2 even at zero coupling. The derivative symbols remaining in (104),(108) do not furnish the intended cumulant sign; that sign can instead be recovered by the distinct baseline and the displayed recurrence.

I also independently checked the audit's conditional identity

\[
\partial_{J_{uv}}\kappa_A=\kappa_{A,u,v}
+\sum_{I\subseteq A}\kappa_{I,u}\kappa_{A\setminus I,v}.
\]

Under the final theorem and alternating signs it gives the stated product upper bound on the next signed cumulant. It does not by itself give monotonicity of the Wick-minus-moment deficit: at order six that deficit contains a negative signed-sixth-cumulant term. The six-label rooted identity in the audit follows directly by expanding the moment into 2-, 4-, and 6-cumulants; the root-free 4-block terms cancel, leaving the root-containing 4-block terms minus u_6. Higher orders introduce new positive terms. These checks validate the caution against importing an all-order labeled root-spectator estimate from this source.

## RJC10. Approved use and unapproved inferences

Approved: retain the native audit's finite restricted-statement obstruction and the exact source/version qualification; retain the separate (90) defect and its three-branch local repair; retain the explicit boundary between the unresolved proof interface and the final monotonicity theorem. The certificate is self-contained finite combinatorics and needs no scaling or thermodynamic limit.

Not supplied: a counterexample to the unrestricted coefficient statement or to the final theorem; a proof that the published version contains the identical issue; a proof that no later repair exists; a complete repair of §3; a new Ising non-Gaussian amplitude, conformal theorem, or all-order labeled Hermite bound.

If communicated externally, the precise proposition/equation, version-pinned primary link, explicit seven-edge data, and unrestricted R=−2 should accompany the finding. The forum or any author contact was not used by this reviewer.
