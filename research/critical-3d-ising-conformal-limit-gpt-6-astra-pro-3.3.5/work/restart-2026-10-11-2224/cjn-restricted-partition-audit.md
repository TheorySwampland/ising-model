# A restricted-partition counterexample in the CJN v2 proof

2026-10-11 UTC. Ising **3.3.5**. Audit author: `/root/cjn8_independent_review`. Root read and handchecked the construction and both partition counts on the author side. This is an author checkpoint awaiting a separate complete nonauthor review of the audit. The audit author remains a nonauthor of the separately developed conditional sharp eighth-cumulant energy theorem; finding and documenting this external-source issue supplies no author credit for that theorem.

## 1. Exact finding and its limit

Under the definitions in Camia--Jiang--Newman, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), Proposition 2, equation (43), is too strong when quantified over the stated arbitrary pairs of restricted edges. The finite example below satisfies its stated restrictions, but gives
\[
 R_{\mathrm{restricted}}=1,
 \qquad (-1)^{k-1}R_{\mathrm{restricted}}=-1,
 \qquad k=2.                                      \tag{CA1}
\]
The same graph and current, without the two restrictions, give
\[
 R_{\mathrm{unrestricted}}=-2,
 \qquad (-1)^{k-1}R_{\mathrm{unrestricted}}=2>0.     \tag{CA2}
\]
Thus **this is not a counterexample to Theorem 1**. In particular, it does not exhibit a ferromagnetic coupling derivative with the wrong sign. Theorem 1 uses the unrestricted current coefficient. CA1 instead prevents a claim that the complete proof chain through Proposition 2 has been independently verified without a gap.

The construction subdivides the two root-to-root edges in the paper's own Remark 3, equations (44)--(45). The subdivision makes every edge used in a restriction satisfy equation (43), while preserving all admissible partitions. Sections 3--5 verify the resulting statement directly; they do not rely on the correctness of the asserted count in Remark 3.

## 2. Definitions needed from the source

Fix \(k=2\), four distinct physical pins \(j_1,j_2,j_3,j_4\), and distinct distinguished vertices \(u_0,v_0\), with \(v_0\) outside the pins. For a current multigraph \(\mathcal G=(V,\mathcal E)\), the source paper defines a partition using three edge-disjoint spanning subgraphs
\[
 \Gamma_1,\Gamma_2,\Gamma_3,
 \qquad \mathcal E=E(\Gamma_1)\sqcup E(\Gamma_2)\sqcup E(\Gamma_3).
\]
Its pin partition has \(n\ge1\) nonempty even blocks \(P_1,\ldots,P_n\), where here \(n\in\{1,2\}\). Their boundaries obey
\[
 \partial\Gamma_i=P_i\quad(i<n),\qquad
 \partial\Gamma_n=P_n\triangle\{u_0,v_0\},\qquad
 \partial\Gamma_i=\varnothing\quad(i>n).           \tag{CA3}
\]
The additional connectivity requirement is that \(u_0\) and \(v_0\) are not connected in
\[
 (V,E(\Gamma_n)\cup E(\Gamma_{n+1})).              \tag{CA4}
\]
All subgraphs retain the same vertex set, including isolated vertices. Source subgraphs are identified as in the paper's Section 3.1; the tail \((\Gamma_{n+1},\ldots,\Gamma_3)\) is ordered. A restriction \(\{e,e'\}\) requires the two labelled edges to belong to different subgraphs. Equations (39) and (43) sum over distinct admissible partitions, with weight
\[
 (-1)^{n-1}(n-1)!.                                \tag{CA5}
\]
These definitions determine the count below; no edge-current multinomial factor is inserted into CA5.

## 3. A simple finite graph and an allowed current

Take seven different vertices
\[
 V=\{u,a,b,c,v,x,y\},\qquad
 (j_1,j_2,j_3,j_4)=(u,a,b,c),\qquad
 (u_0,v_0)=(u,v).                                  \tag{CA6}
\]
In particular \(u_0=j_1\), while \(v_0\notin\{j_1,j_2,j_3,j_4\}\). The underlying graph \(G=(V,E)\) is finite, simple, and loopless, with
\[
 E=\{ua,ub,cv,ux,xv,uy,yv,uv\}.
\]
Define a current by
\[
 \mathbf m_e=1\quad(e\in E\setminus\{uv\}),
 \qquad \mathbf m_{uv}=0.                          \tag{CA7}
\]
The distinguished edge \(uv\in E\) is therefore present in the underlying graph, as required, but absent from its current multigraph. Zero current multiplicity is allowed; it is not a requirement that the corresponding coupling be zero. All seven current edges are distinct labelled edges with multiplicity one.

The current degrees of \(u,v,x,y\) are \(4,3,2,2\), respectively, and each of \(a,b,c\) has degree one. Hence
\[
 \partial\mathbf m=\{a,b,c,v\}
 =\{u,a,b,c\}\triangle\{u,v\}.                    \tag{CA8}
\]
This is exactly the source condition in Proposition 2.

Write
\[
 A=ua,\quad B=ub,\quad C=cv,
 \qquad E_*=(ux,xv),\quad F_*=(uy,yv),              \tag{CA9}
\]
where \(E_*,F_*\) denote two paths, not additional individual edges. Impose precisely the two edge-pair restrictions
\[
 \{ux,A\},\qquad \{uy,B\}.                         \tag{CA10}
\]
Each of their four edges is neither \(uv\) nor a self-loop. Repeated occurrence of the distinguished endpoint \(u\) in these edges is not excluded by Proposition 2. Thus CA6--CA10 satisfy all its displayed hypotheses.

### The subdivision constraint

Neither \(x\) nor \(y\) is a pin or distinguished endpoint. By CA3 each has even degree in every \(\Gamma_i\). The only current edges at \(x\) are \(ux,xv\), so they must belong to the same subgraph; otherwise \(x\) would have odd degree in two subgraphs. The same argument applies to \(uy,yv\).

Consequently each of \(E_*,F_*\) has a single subgraph assignment. If either path belongs to \(\Gamma_n\) or \(\Gamma_{n+1}\), it already connects \(u\) to \(v\) in the graph forbidden by CA4. Conversely, contracting the two paths to labelled parallel \(uv\) edges preserves all boundaries, the connectivity condition, \(n\), and the ordered zero-source tail. This also explains the correspondence with Remark 3, but the enumeration next is on the seven-vertex graph itself.

## 4. Complete restricted partition count

### Case \(n=1\)

The sole pin block is \(P_1=\{u,a,b,c\}\). Thus
\[
 \partial\Gamma_1=\{a,b,c,v\},\qquad
 \partial\Gamma_2=\partial\Gamma_3=\varnothing.
\]
CA4 forbids a root path in \(\Gamma_1\cup\Gamma_2\). The subdivision constraint therefore forces both \(E_*,F_*\) into \(\Gamma_3\). The degree-one pins \(a,b,c\) force \(A,B,C\) into \(\Gamma_1\). There are no other current edges. The unique candidate is
\[
 \begin{aligned}
 E(\Gamma_1)&=\{A,B,C\},\\
 E(\Gamma_2)&=\varnothing,\\
 E(\Gamma_3)&=\{ux,xv,uy,yv\}.
 \end{aligned}                                    \tag{CA11}
\]
It is admissible. Its first boundary is \(\{a,b,c,v\}\), its third subgraph is a cycle and has empty boundary, and in \(\Gamma_1\cup\Gamma_2\) the \(u\)-component \(\{u,a,b\}\) is disjoint from the \(v\)-component \(\{v,c\}\). Both restrictions hold because \(ux,uy\in\Gamma_3\), whereas \(A,B\in\Gamma_1\).

There is exactly one partition, not two: although \((\Gamma_2,\Gamma_3)\) is an ordered pair of zero-source subgraphs, exchanging them puts the root-connecting cycle into \(\Gamma_2\) and violates CA4. Exchanging the names of the two paths does not create another edge-set assignment, since all their labelled edges are already in \(\Gamma_3\). CA11 has weight \(+1\) under CA5.

### Case \(n=2\)

Both pin blocks must have size two. Here
\[
 \partial\Gamma_1=P_1,\qquad
 \partial\Gamma_2=P_2\triangle\{u,v\},\qquad
 \partial\Gamma_3=\varnothing.
\]
CA4 applies to \(\Gamma_2\cup\Gamma_3\). Therefore both complete paths \(E_*,F_*\) must be in \(\Gamma_1\).

The first restriction in CA10 now excludes \(A\in\Gamma_1\). Since \(a\) is a degree-one pin, \(A\) cannot be in the empty-boundary subgraph \(\Gamma_3\), either. Hence \(A\in\Gamma_2\). The second restriction similarly forces \(B\in\Gamma_2\).

The vertex \(v\), which is not a pin, belongs to \(\partial\Gamma_2\). Its two path edges are already in \(\Gamma_1\), giving even degree there. Its only remaining incident edge is \(C\), so \(C\in\Gamma_2\). These assignments would imply
\[
 E(\Gamma_2)=\{A,B,C\},\qquad
 \partial\Gamma_2=\{a,b,c,v\},\qquad
 P_2=\{u,a,b,c\},\qquad P_1=\varnothing.
\]
That contradicts the requirement of two nonempty even pin blocks. There are therefore **no** restricted partitions with \(n=2\).

There are no other cases: four pins cannot be divided into more than two nonempty even blocks. Summing CA5 proves CA1.

## 5. The unrestricted coefficient has the correct sign

Remove CA10 and retain the same graph, pins, root pair, current, and definition of partition. The \(n=1\) proof is unchanged and gives the single partition CA11.

For \(n=2\), CA4 still puts both paths in \(\Gamma_1\), and the odd-boundary requirement at \(v\) still puts \(C\in\Gamma_2\). Each of \(A,B\) is in \(\Gamma_1\) or \(\Gamma_2\), since its degree-one pin excludes \(\Gamma_3\). Exactly three assignments are valid:

|Assignment of \((A,B)\)|\(P_1\)|\(P_2\)|
|---|---|---|
|\((\Gamma_1,\Gamma_1)\)|\(\{a,b\}\)|\(\{u,c\}\)|
|\((\Gamma_1,\Gamma_2)\)|\(\{u,a\}\)|\(\{b,c\}\)|
|\((\Gamma_2,\Gamma_1)\)|\(\{u,b\}\)|\(\{a,c\}\)|

In each row \(\Gamma_3\) is empty; \(\Gamma_2\) contains \(C\) and at most one of \(A,B\), so it does not connect \(u\) to \(v\). The fourth assignment \((\Gamma_2,\Gamma_2)\) forces the invalid empty \(P_1\) from Section 4. The three displayed partitions are distinct under the source paper's definition, and there is no additional tail-ordering multiplicity. Each has weight \(-1\). Hence
\[
 R_{\mathrm{unrestricted}}=1-1-1-1=-2,
\]
which proves CA2.

The negative signed restricted contribution is therefore compensated by the excluded partitions. It cannot be used as a wrong-sign coefficient for the unrestricted current expansion in Lemma 2 and Theorem 1.

## 6. What the proof audit does and does not permit

The problematic step in the proposed induction is equation (56): contracting two adjacent same-subgraph edges can turn a previously permitted restricted edge into a distinguished-root edge or a self-loop. The induction hypothesis in equation (43) excludes those edges from the restriction list. In CA6--CA10, contraction of the two degree-two paths exposes precisely this issue. It is not valid to infer the unrestricted theorem is false from the failure of that stronger auxiliary assertion; a proof using weaker auxiliary assertions or a different method is not excluded.

There is also a separate bookkeeping issue in the fixed-list symmetry asserted in equations (89)--(90). An arbitrary list of restrictions need not be invariant under swapping \(j_2,j_3\). The list must be relabelled with the vertices, or the two branches must be kept separately. This observation is not used to establish CA1, and no claim is made here to have repaired the complete theorem proof.

The statement of Theorem 1 itself covers finite zero-field pair ferromagnets with nonnegative finite couplings and repeated physical pins. Its \(k=3\) consequence has the form \(\partial_J\kappa_6\ge0\), which is the proposed new external input for the separate eighth-energy development. **Its stated range fits that application; its complete proof chain has the audit issue above.** Until a satisfactory justification of that input is supplied, the new energy argument should retain its explicit monotonicity assumptions, rather than be promoted by this audit to an unconditional conclusion.

Two endpoint qualifications also remain necessary. At zero coupling, Lemma 8's change of coupling parameter should be used first at a positive coupling and then passed to zero by continuity of the finite-model derivative. For completely repeated pins, the independent-spin baseline is not zero: the needed lower cumulants are \(\kappa_2=1\), \(\kappa_4=-2\), and \(\kappa_6=16\). Thus the unqualified vanishing sentence in Remark 1 must not be used in that case. In a deletion comparison, all retained pins permit a coupling comparison, while a deleted argument is zero-extended and requires the original cumulant sign separately.

## 7. Source, observation, and review boundaries

The actual primary proof text read was the complete HTML body of [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), including the current definitions, all of Section 3, and the repeated-pin reduction in Section 4. The companion lists the overlapping returned line ranges. The PDF text was opened and its equations (56), (90), and relevant figure descriptions were checked against the HTML. Requested PDF screenshots yielded only textual image placeholders in the available response, so **no visual reading of those figures is claimed**. The construction above is specified entirely by its edge list and directly checked boundaries.

The [current arXiv abstract page](https://arxiv.org/abs/2207.12247), as read on 2026-10-11, lists v2 dated 2023-03-07 as its latest revision. The [publisher article page](https://link.springer.com/article/10.1007/s00220-023-04693-x) identifies the publication as *Communications in Mathematical Physics* 401, 2459--2482 (2023), published 2023-04-01. The available publisher page is a subscription-content preview. No publisher full-proof comparison is claimed. No correction notice was observed on that page or in the limited primary-source search; this is **not** a claim that no correction exists.

The earlier SE50 main manuscript and its existing independent review were read for dependency scope. They adopted the \(k=2\) theorem statement; their historical records do not claim a new complete reading of the CJN combinatorial proof. This audit does not retroactively alter those frozen records, and it does not add a review vote to SE50 or to any later energy result.

All partition counts and boundary checks here are by hand. Tool use was limited to source retrieval, text editing and display, and file metadata. No mathematical program, enumeration program, symbolic checker, simulation, or numerical test was used. The two new audit files are the only files authored in this task. No other unit, guide, frozen manuscript, or Git reference was modified. The original three-dimensional non-Gaussian conformal scaling-limit problem remains open within this research unit.
