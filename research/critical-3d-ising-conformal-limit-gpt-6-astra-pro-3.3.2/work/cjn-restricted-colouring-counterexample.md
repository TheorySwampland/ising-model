# A finite obstruction to the unrestricted color-separation claim

Date: 2026-10-06. This is a source-audit result. It concerns Proposition 2, equation (43), of Camia–Jiang–Newman, arXiv:2207.12247v2, https://arxiv.org/html/2207.12247v2 . It does not refute their Theorem 1, Shlosman's alternating-sign theorem, or any critical cubic-lattice statement.

## 1. The exact finite quantity

Let the distinguished source labels be

\[
j_1=u,\quad j_2=x,\quad j_3=y,\quad j_4=z,\qquad
A=\{u,x,y,z\},\qquad k=2.
\tag{CR1}
\]

The distinguished interaction edge is \(uv\), where \(v\notin A\). The underlying simple graph \(G\) has vertices

\[
V=\{u,v,a,b,x,y,z\}
\]

and edges

\[
E=\{uv,ua,av,ub,bv,ux,uy,vz\}.
\tag{CR2}
\]

Choose the integer current \(\mathbf m\) with \(\mathbf m_{uv}=0\) and \(\mathbf m_e=1\) on the other seven edges. Its associated labelled multigraph \(\mathcal G\) has edge set

\[
\mathcal E=\{ua,av,ub,bv,ux,uy,vz\}.
\tag{CR3}
\]

Every edge in this example is distinct. Its odd-degree vertices are \(v,x,y,z\), hence

\[
\partial\mathcal G=\partial\mathbf m
=\{v,x,y,z\}=A\mathbin{\triangle}\{u,v\}.
\tag{CR4}
\]

The edge \(uv\) exists in the underlying interaction graph, as required by the source theorem, even though it has zero current multiplicity and is absent from \(\mathcal G\).

Here is the paper's partition definition specialized to \(k=2\). A partition first chooses an even-block partition of \(A\), with \(n\in\{1,2\}\) blocks, and one distinguished block \(Q\). It then assigns each of the seven labelled edges to one of three current colors \(\Gamma_1,\Gamma_2,\Gamma_3\).

* If \(n=1\), then \(Q=A\), the boundaries are
  \(\partial\Gamma_1=A\triangle\{u,v\}\) and \(\partial\Gamma_2=\partial\Gamma_3=\varnothing\), and \(u\) is disconnected from \(v\) in \(\Gamma_1\cup\Gamma_2\). Such a record has weight \(+1\).
* If \(n=2\), the other block is \(P=A\setminus Q\), the boundaries are
  \(\partial\Gamma_1=P\), \(\partial\Gamma_2=Q\triangle\{u,v\}\), and \(\partial\Gamma_3=\varnothing\), and \(u\) is disconnected from \(v\) in \(\Gamma_2\cup\Gamma_3\). Such a record has weight \(-1\).

The weight in both cases is \((-1)^{n-1}(n-1)!\). All colors after the sourced colors are ordered, exactly as in the paper. For \(k=2\) there is at most one ordinary sourced color, so there is no unresolved permutation convention.

For a list of unordered edge pairs, \(R(\mathcal G;\ldots)\) sums these weights over records for which each listed pair is assigned different colors. The two restrictions used here are

\[
\{ua,ux\},\qquad \{ub,uy\}.
\tag{CR5}
\]

Neither pair contains an edge between \(u\) and \(v\), and there is no self-loop. Thus this example satisfies the exclusions explicitly imposed in equation (43).

## 2. Exhaustive hand classification

Since \(a,b\) are unmarked and differ from \(u,v\), they belong to none of the three prescribed boundary sets. Each has degree two in \(\mathcal G\). Both edges incident on \(a\) must therefore have the same color; the same is true at \(b\). Every two-edge path \(u-a-v\) and \(u-b-v\) is monochromatic.

For \(n=1\), neither path can have color 1 or 2, because either would connect \(u\) to \(v\) in \(\Gamma_1\cup\Gamma_2\). Both paths must consequently have color 3. The boundary vertices \(x,y,z\) force their unique leaf edges \(ux,uy,vz\) to have color 1. These assignments have even color-3 degree at \(u,v\), and the color-1 boundary is exactly \(\{v,x,y,z\}\). There is one admissible \(n=1\) record, and it satisfies both restrictions (CR5):

\[
\Gamma_1=\{ux,uy,vz\},\qquad
\Gamma_2=\varnothing,\qquad
\Gamma_3=\{ua,av,ub,bv\}.
\tag{CR6}
\]

For \(n=2\), both monochromatic paths must have color 1: either color 2 or color 3 would violate the required \(u\)-to-\(v\) disconnection in \(\Gamma_2\cup\Gamma_3\). At \(v\), the two paths contribute even color-1 degree. Its sole remaining edge \(vz\) must have color 2, because \(v\) belongs to \(\partial\Gamma_2\) and to neither other boundary. Therefore \(z\in Q\).

There are exactly three possibilities for the two-element block \(Q\):

| Distinguished \(Q\) | Color 1 | Color 2 | Color 3 |
|---|---|---|---|
| \(\{y,z\}\) | Both paths and \(ux\) | \(uy,vz\) | Empty |
| \(\{x,z\}\) | Both paths and \(uy\) | \(ux,vz\) | Empty |
| \(\{u,z\}\) | Both paths and \(ux,uy\) | \(vz\) | Empty |

Each row has the stated boundary and disconnection. The first row violates \(\{ua,ux\}\), the second violates \(\{ub,uy\}\), and the third violates both. These are all \(n=2\) records, because all six pair partitions with a distinguished pair were covered by the forced condition \(z\in Q\). Thus no negative record survives the restrictions.

It follows exactly that

\[
\boxed{
R(\mathcal G;\{ua,ux\},\{ub,uy\})=1,\qquad
(-1)^{k-1}R(\mathcal G;\{ua,ux\},\{ub,uy\})=-1.
}
\tag{CR7}
\]

This contradicts the sign asserted in equation (43) under its displayed hypotheses.

Without the two restrictions, all four records above occur. The corresponding unrestricted value is

\[
R(\mathcal G)=1-1-1-1=-2.
\tag{CR8}
\]

It has the required unrestricted sign. The example therefore supplies no counterexample to the unrestricted coefficient statement, coupling monotonicity, or pointwise Ursell signs.

## 3. Location of the closure failure

The example is a subdivision of the finite obstruction already given in the paper's Remark 3. Subdivide each of the two parallel \(uv\) edges of that example once, using separate unmarked vertices \(a,b\). The parity condition at each subdivision vertex preserves the color of the whole original edge, including all disconnection events. The forbidden restriction involving a direct \(uv\) edge becomes an allowed restriction involving \(ua\) or \(ub\). This produces (CR7).

In the induction around equations (55)–(56), contracting a same-colored incident pair \(ua,av\) creates a \(uv\) edge. A restriction on \(ua\) is transported to the new \(uv\) edge. It then lies outside the very exclusions needed for the induction hypothesis. The present exact record demonstrates that these exclusions cannot simply be ignored after contraction.

The source's equation (90) also needs care for arbitrary non-symmetric restriction lists. For example, on the three-leaf graph \(\{ux,uy,vz\}\), imposing only \(\{ux,vz\}\) leaves two \(n=2\) records: \(Q=\{y,z\}\) and \(Q=\{u,z\}\), both of weight \(-1\). Its \(x\)-rooted sector is zero and its \(y\)-rooted sector is \(-1\), so the displayed two-sector symmetry does not hold with the same restriction list. In that later step the two sectors can instead be carried separately; this observation does not repair the earlier non-closure in (43).

## 4. Exact computational corroboration

The separate script batch12-law-cjn-partition-explore.py enumerates all \(3^7=2187\) edge-color assignments for each allowed sourced-block record. It checks parity, the exact disconnection channel, and the two color restrictions. The frozen report batch12-law-cjn-partition-explore-report.jsonl contains the unique surviving record (CR6), all four unrestricted records, the unsubdivided Remark 3 check, and the simple non-symmetric-sector check.

The enumeration uses sets and integers only; it has no random-current magnitude cutoff, numerical tolerance, graph simulation, or statistical inference. Its role is to corroborate the exhaustive classification in Section 2, which is already a proof without computation.

## 5. Source scope and research consequence

The complete mathematical text of Camia–Jiang–Newman v2 was read, including the coefficient representation, restricted induction, three terminal graph families, repeated-mark reduction, and final proof. The primary PDF at https://arxiv.org/pdf/2207.12247v2 and the HTML agree on the displayed proposition. The original Shlosman article was located, but its complete proof was not available through the checked primary endpoints in this session.

The new conclusion is confined to the explicitly unrestricted family of color restrictions in Proposition 2(43). A valid repair might restrict the auxiliary constraint family and prove its closure under the actual induction, or supply a different proof of the main unrestricted statement. None is supplied here. The branch consequently does not treat the examined full proof as an audited input for new higher-cumulant conclusions.

Scalar Lee–Yang formulas, the already retained four-point current identity, and batch-11 positive-field covariance results do not use this restricted-color assertion and are unaffected. The prescribed critical Ising scaling-limit problem remains open.
