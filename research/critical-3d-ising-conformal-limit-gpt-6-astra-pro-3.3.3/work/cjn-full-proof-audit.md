# CJN finite coupling monotonicity: complete primary-proof audit and a restricted-partition obstruction

Adopted in Ising 3.3.3, batch 45, after the [complete nonauthor review](review-cjn-full-proof-audit.md) and [coordinating reconstruction](review-cjn-coefficient-chain.md). The historical scratch-status text below is preserved. The possible narrower repair discussed in Sections 2 and 8 is now tested by the separately proved [reachable six-edge obstruction](cjn-generated-branch-obstruction.md); it does not affect this seven-edge proof. The primary claim is pinned to [arXiv v2](https://arxiv.org/pdf/2207.12247v2), not to an unseen journal proof. [Exact original and source scope](../input/cjn-source-manifest.json).

Status: independent source audit in scratch, 8 October 2026. No peer, repository, or previously frozen manuscript is changed. The conclusion below distinguishes a false auxiliary statement from the paper's final monotonicity theorem. It is not a claim that the final theorem is false or that an official correction or retraction exists.

## 1. Exact object and reading scope

The primary object is Camia–Jiang–Newman, *Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2, 7 March 2023, https://arxiv.org/html/2207.12247v2 and https://arxiv.org/pdf/2207.12247. The downloaded PDF's first-page version stamp is v2; its 22 pages contain equations (1)–(110). The local PDF is `arxiv-2207.12247v2.pdf`: 1,027,138 bytes, SHA256 `f7be579837700c8c15c72b6e38f443bd15a1048389d6e054a193ffedd9f983a2`. Its layout extraction is `arxiv-2207.12247v2-layout.txt`, 84,836 bytes, SHA256 `63adcc06704234e43d84f2d4cca78f4c7eb02eb440da66419cc22451aea6c39c`.

This audit directly reads §§1–4 in full, including all of §3's graph reductions, Lemmas 4–7, both restricted-partition inductions, and all three special-graph families. The old own `reflected-ursell-literature-audit.md` had not independently reconstructed §3; that earlier limited scope is not evidence against this paper. The relevant figures were also checked against the primary PDF, especially Figures 2, 9 and 10. The arXiv HTML now opens and agrees at the decisive equations (43), (55)–(56), and (89)–(90).

The arXiv abstract/version history lists v1 (25 July 2022) and v2 (7 March 2023). The official Springer landing page gives DOI `10.1007/s00220-023-04693-x`, CMP 401, 2459–2482 (2023), accepted 6 March and published 1 April 2023. Targeted searches by title, arXiv ID, DOI and correction/erratum/gap did not locate an official correction. The official article page shows no such notice in the retrieved view. Its PDF endpoint redirects to the subscription preview; the published proof itself was not obtained and is not claimed byte-identical to v2. Therefore the negative finding below is specifically about the retrieved arXiv v2 statement/proof. Absence of a search hit is not proof that no later clarification exists.

Local official-page captures: `springer-page.html`, 318,688 bytes, SHA256 `802bbdaac1a08f779ee1c71b1eed81e6cb0d5c99846842f77555a1a6ea7e40e3`; `arxiv-abstract.html`, 40,686 bytes, SHA256 `60a8898b5315073cebb17af898b2bcf2a10421624118fc5a056db350d48baa19`.

## 2. Result of the audit

Theorem 1 states, for every finite zero-field pair ferromagnet, every even list of formal spin labels, and every edge e,

\[
(-1)^{k-1}\partial_{J_e}\kappa_{2k}\geq0. \tag{CA1}
\]

Its written proof uses a stronger arbitrary-restriction partition statement, Proposition 2(43). That stronger statement has the explicit counterexample in §4 below. The obstruction is exactly the failure of the restrictions to remain admissible under the smoothing step preceding (56). Consequently this audit cannot certify the full proof of CA1 as written. This is stronger and more specific than saying that §3 has not been read; it is weaker than saying CA1 is false.

The counterexample has unrestricted coefficient R = −2, with the correct sign. It gives **no counterexample to Proposition 1, to unrestricted Proposition 2(42), or to Theorem 1**. A repair may be possible by restricting the induction to a smaller family of restrictions actually generated from an unrestricted graph, or by another argument. No such complete repair is supplied here.

There is also a separate asymmetry problem in (89)–(90). It has a local repair preserving the special-graph sign argument (§5). The repeated-label identities and endpoint-subdivision argument in §6 below are sound after the stated endpoint and sign clarifications; they do not repair the §3 obstruction.

## 3. Reconstructed finite coefficient mechanism

Let A consist of 2k distinct marks, and let e = uv. For each even nonempty block partition P of A, differentiating its moment product gives a sum over one distinguished block Q. The differentiated factor is

\[
\langle\sigma_Q\sigma_u\sigma_v\rangle
 -\langle\sigma_Q\rangle G_{uv}. \tag{CA2}
\]

Odd blocks contribute zero, also after a coupling derivative. Switching represents CA2 by currents with sources Q symmetric-difference {u,v} and empty sources, weighted by the event that u and v are disconnected in their sum. Multiplying the remaining moments and enough vacuum normalizations gives k+1 currents in all. Grouping by their total current m yields

\[
(Z/2^{|V|})^{k+1}\partial_{J_e}\kappa_A
 =\sum_m w(m)R(m). \tag{CA3}
\]

The coefficient R(m) is exactly the signed sum over edge-colourings of the labelled multigraph associated with m. For a partition with p source blocks, the weight is (−1)^(p−1)(p−1)!. The first p−1 source colours are attached to the nondistinguished blocks, the pth to Q symmetric-difference {u,v}; the remaining colours are ordered vacuum colours. Disconnection is required in colours p and p+1 only. The assignment of nondistinguished source blocks to their slots is fixed canonically, not counted an extra (p−1)! times. This convention is important both for CA3 and the checker below.

A self-loop that is not mentioned in restrictions can be placed in any one of k+1 colours, giving the factor k+1. For two edges incident at a nondistinguished vertex, the same-colour contribution can be smoothed to one edge without changing parity or the relevant connectivity. These unrestricted identities are valid.

The difficulty is the additional inherited different-colour restrictions. Smoothing can create a new u–v edge, or a self-loop, carrying such a restriction. Proposition 2(43) expressly excludes restrictions on those edges. Its induction nevertheless invokes that proposition on the smoothed object. Section 4 gives an admissible original object for which the smoothed object is precisely the paper's own forbidden-edge counterexample.

The endpoint reduction after all other vertices have degree at most one is consistent for the unconditioned terms: the three reduced families are the H family with two leaves at u, the K-I family with u isolated apart from parallel u–v edges, and the K-II family with one leaf at u. A total of 2L parallel u–v edges cannot lie in either of the two colours used by the disconnection event. They must be distributed with even occupancy among k−1 remaining boxes. This yields the nonnegative multiplier in Lemma 4; for k=1 and L>0 it is zero.

For the edge-free-between-endpoints representatives, the unrestricted values in Lemma 6 are independently consistent with the partition identity: R(K-I_p)=R(K-II_p)=1 for p=1 and zero for p>1; R(H_2)=−2 and R(H_p)=0 for p>2. The cancellation is the standard partition sum of p independent blocks, equal to zero unless p=1. The restricted K induction deletes one edge forced to share a colour with another and transfers its old restrictions to that other edge. Sourceless colours cannot carry an isolated single edge, so the lost vacuum slot is empty. A contradictory transferred self-restriction makes that term zero. These observations justify this special-family step; they do not extend it to arbitrary restricted graphs.

## 4. Exact counterexample to Proposition 2(43)

Use the distinct marks A={0,1,2,3}, with u=0 and v=4, so k=2 and v is unmarked. Add unmarked vertices 5 and 6. Let the seven labelled current edges be

\[
a=01,\ b=02,\ c=43,\ d=05,\ e=54,\ f=06,\ g=64. \tag{CA4}
\]

Every edge has current multiplicity one. The underlying graph also contains the distinguished edge 04 with current multiplicity zero, as allowed by the definition of m. The source set of the total current is {1,2,3,4}=A symmetric-difference {0,4}, exactly as required.

Impose the two restrictions

\[
\{d,a\},\qquad\{f,b\}, \tag{CA5}
\]

meaning that the two edges in each brace must have different colours. Every edge in CA5 is neither an edge 04 nor a self-loop. Thus all written hypotheses of Proposition 2(43) hold.

At each of vertices 5 and 6, every colour must have even degree: neither vertex is a source of any colour. Hence d and e have the same colour, and f and g have the same colour. Contracting each two-edge path to a single labelled edge therefore gives a bijection of legal partitions, preserving the disconnection event, source-block partition, number of source blocks, restrictions, and weight. The resulting graph is exactly H_{2,1} from the paper's Remark 3, with CA5 becoming the two restrictions in its displayed counterexample (44)–(45).

For completeness the unique partition can be checked without invoking that remark:

\[
p=1,\quad E_1=\{a,b,c\},\quad E_2=\varnothing,
\quad E_3=\{d,e,f,g\}. \tag{CA6}
\]

Its source set in colour 1 is A symmetric-difference {0,4}; colour 3 contains a cycle and is sourceless; colours 1 and 2 do not connect 0 to 4. Both restrictions hold. Its weight is +1.

Here is why there are no other partitions. Each of the two paths has the same colour on both its halves. Neither path can lie in the distinguished colour or the following vacuum colour, because either would connect u to v in their union. The distinguished colour must nevertheless have v as a source, so its only remaining edge at v, namely c, must lie in that colour. At v every other colour must have even degree. Consequently the two paths have the same colour as one another. If p=1 they must both be in colour 3, and both a and b must be in colour 1 by their marked endpoints. If p=2, the only remaining colour is the nondistinguished source colour; CA5 then forbids both a and b from it, while c is already in the distinguished colour. That supposedly nonempty source colour would consequently be sourceless, a contradiction.

Thus

\[
R(\mathcal G;\{d,a\},\{f,b\})=1,
\qquad (-1)^{k-1}R=-1. \tag{CA7}
\]

The graph is simple. Parallel edges are needed only after the harmless contraction, so this is not an issue about whether the original model allows multigraph couplings.

The failure of the induction can now be located exactly: smoothing d,e produces an edge 04 which inherits its different-colour restriction with a. The induction hypothesis (43) explicitly does not cover this object. Smoothing the second path leads to the paper's displayed forbidden-edge example.

The independent exhaustive checker `check_special_graph.py` enumerates all even source-block partitions, the distinguished block, and all three-colour assignments of these seven edges; it verifies sources, disconnection, and restrictions exactly with integer arithmetic. Its output is `special-graph-results.json`. For both the original parallel-edge graph and CA4, the unrestricted R is −2, while the restricted R is +1 with exactly the unique partition CA6. This supplies reproducibility; the hand proof above is the mathematical certificate.

## 5. A separate special-graph symmetry issue and its limited repair

For H_2 take a=01, b=02, c=43 and the single restriction {a,c}. Among the four partitions explicitly listed in the paper's Lemma 6, two survive: the partition with a separate and b,c together, and the partition with a,b together and c separate. Both have weight −1.

For the two branches claimed equal in (90), the branch with j2=1 in Q and j3=2 outside Q has weight zero, while the swapped branch has weight −1. The imposed restriction is not invariant under swapping j2 and j3. Thus the asserted equality of the two restricted sums need not hold.

The sign argument for H_p can nevertheless be repaired locally by keeping all three branches separately: j1 in Q; j2 in Q and j3 outside; and j3 in Q and j2 outside. The first maps to the K-I family as in Figure 9, or is empty if a restriction asks its two merged edges to differ. Each of the latter two maps separately to a relabelled K-II family as in Figure 10 with the additional necessary different-colour restriction. The already established K-II restricted sign applies to each, without equating their numerical values. This repair of (89)–(90) does not repair arbitrary-graph Proposition 2(43).

## 6. Endpoint, repeated-label, and sign bookkeeping

These are independently reconstructible conditional on the distinct-label unrestricted sign coefficient statement.

First, subdivide a distinguished edge with a new unmarked vertex w and equal positive couplings h. Summing out w gives the effective coupling β through cosh(2h)=exp(2β). For β>0, dh/dβ>0, so the derivative along the two-edge path is a positive combination of derivatives whose distinguished edge has an unmarked endpoint. At β=0 the displayed derivative dh/dβ is singular; continuity of the original finite-volume coupling derivative gives the endpoint after proving β>0. There is no need to multiply an undefined endpoint derivative directly.

Second, if two formal labels coincide at x, let F=log Z in the physical external fields. The Ising identity

\[
\partial_x^2F=1-(\partial_xF)^2 \tag{CA8}
\]

and differentiation in the remaining formal labels give Lemma 9:

\[
\kappa(x,x,j_3,\ldots,j_{2k})
=-\sum_{I\subseteq\{3,\ldots,2k\}}
\kappa(x,j_I)\kappa(x,j_{I^c}),\qquad k\geq2. \tag{CA9}
\]

Odd cumulants vanish. Each surviving factor has fewer coincident pairs than the original list, since the two selected copies of x are separated. Induction proves the alternating sign and, after a coupling derivative and the product rule, its monotonicity if the corresponding distinct-label inputs have been proved. At k=1 the repeated covariance is exactly 1 with zero coupling derivative.

The broad remark that all cumulants vanish at J=0 is literal only for lists containing more than one independent spin. A repeated single-site cumulant at J=0 is nonzero, for example κ4(σ,σ,σ,σ)=−2. This does not block a correct sign proof: use CA9 to transfer the sign from distinct labels, or the alternating Rademacher cumulants at the independent baseline. In applying the distinct-label monotonicity to sign, first extend the endpoint restriction by the subdivision argument just given, then integrate from J=0. The displays (104) and (108) in the retrieved text retain a derivative symbol where the surrounding sentence and subsequent product-rule use need the cumulant sign; that intended sign statement is reconstructible in this way.

Formal labels are not physically collapsed before taking a cumulant. All of CA8–CA9 remain valid with further repeated arguments, and the number-of-coincident-pairs induction terminates. These steps validate the paper's repeated-label extension mechanism; they are not an alternative proof of its unverified distinct-label combinatorial input.

## 7. Conditional consequences for the current research interface

Even if CA1 is used as an external theorem, it does not automatically prove the desired domain moment comparison

\[
S_B^J-S_B^{J'}\leq W_{G^J}(B)-W_{G^{J'}}(B),\qquad J\geq J'. \tag{CA10}
\]

Indeed, with u_{2r}=(-1)^(r-1)κ_{2r}, the six-label deficit has the exact expansion

\[
W_6-S_6=\sum_{|C|=4}u_4(C)G_{B\setminus C}-u_6(B). \tag{CA11}
\]

A coupling derivative of CA11 contains the negative term −∂u6. Nonnegativity of each signed cumulant derivative alone does not dominate it by the positive terms. Higher orders introduce further alternating combinations. Therefore neither the general JD domain comparison, the unequal-copy DC Wick comparison, nor the full labelled rooted Hermite hypothesis follows merely by asserting monotonicity of all u_{2r}.

There is an exact useful consequence worth isolating, conditional on CA1. For an even formal list A of length 2k and physical vertices u,v,

\[
\partial_{J_{uv}}\kappa_A
=\kappa_{A,u,v}
+\sum_{I\subseteq A}\kappa_{I,u}\kappa_{A\setminus I,v}. \tag{CA12}
\]

This follows by differentiating the physical-field identity ∂Je log Z = ∂u∂v log Z + (∂u log Z)(∂v log Z). At zero field only odd-cardinality I survive. Alternating signs plus CA1 therefore imply

\[
0\leq u_{2k+2}(A,u,v)
\leq\sum_{\substack{I\subseteq A\\|I|\text{ odd}}}
 u_{|I|+1}(I,u)u_{2k-|I|+1}(A\setminus I,v). \tag{CA13}
\]

This is a labelled product recursion, with every formal subset counted. It provides no dimension-free uniform root-spectator constant by itself.

At six labels, the cumulant sign alone does give the specific rooted inequality

\[
J_{\{0,1,\ldots,5\}}
=\sum_{\substack{C\ni0\\|C|=4}}u_4(C)G_{A\setminus C}-u_6(A)
\leq\sum_{\substack{C\ni0\\|C|=4}}u_4(C)G_{A\setminus C}. \tag{CA14}
\]

At eight labels there is an additional positive u8 term after the negative u6 terms; CA14 cannot simply be iterated. The existing positive-one-source Herglotz theorem remains independently proved and scalar. Neither CA1 nor that scalar theorem licenses differentiating a positive-direction inequality coefficientwise.

## 8. Precise next unresolved task

The specific original-proof task left by this audit is a valid replacement for the arbitrary-restriction induction at (56), sufficient to establish the unrestricted coefficient sign. One may try to track only restrictions generated in an unrestricted reduction. The counterexample here begins with restrictions at a distinguished endpoint; the first stage of the paper's unrestricted algorithm does not generate such restrictions at that endpoint before all other vertices have been reduced. This observation prevents using CA7 as a counterexample to the narrower reachable family. It is not yet a proof that the narrower family is stable or has the required sign.

For our Ising 3.3.3 route the separate quantitative task is still CA10, an equivalent ordered-copy mixed Wick domination, or another genuine labelled rooted-defect estimate with a summable uniform constant. No positive non-Gaussian amplitude, full posterior sufficiency, fixed-power full-mesh limit, or conformal conclusion is proved in this audit.
